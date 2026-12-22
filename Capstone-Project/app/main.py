"""HTTP API and review screen."""

from __future__ import annotations

import logging
import os
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException, Response
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field, field_validator

from .customers import CUSTOMERS_DIR, load_all
from .delivery import deliver
from .drafting import Drafter, get_drafter
from .pipeline import PolicySearch, process
from .store import Store

log = logging.getLogger("frontdesk")
ROOT = Path(__file__).resolve().parents[1]


class NewRequest(BaseModel):
    text: str = Field(max_length=4000)
    contact: str = Field(default="", max_length=200)
    # The sender's own ticket or message id. Makes retries safe.
    external_id: str | None = Field(default=None, min_length=1, max_length=200)

    @field_validator("text")
    @classmethod
    def not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Write a request first.")
        return value.strip()


class Review(BaseModel):
    decision: Literal["approve", "reject"]
    reply: str = Field(default="", max_length=4000)


def create_app(data_dir: Path | None = None, customers_dir: Path = CUSTOMERS_DIR,
               drafter: Drafter | None = None) -> FastAPI:
    data_dir = data_dir or Path(os.getenv("DATA_DIR") or ROOT / "data")
    customers = load_all(customers_dir)
    searches = {cid: PolicySearch(c) for cid, c in customers.items()}
    drafter = drafter or get_drafter()
    store = Store(data_dir / "frontdesk.sqlite3")
    store.recover_interrupted()
    app = FastAPI(title="FrontDesk", description="Routes requests and drafts cited replies for human review.")

    def known(customer_id: str):
        if customer_id not in customers:
            raise HTTPException(404, "Unknown customer")
        return customers[customer_id]

    def send(customer_id: str, request_id: int) -> dict:
        try:
            deliver(store.get(customer_id, request_id), data_dir)
            store.set_delivery(request_id, "sent")
        except Exception as error:
            log.warning("Delivery failed for request %s (%s)", request_id, type(error).__name__)
            store.set_delivery(request_id, "failed")
        return store.get(customer_id, request_id)

    @app.get("/", include_in_schema=False)
    def home():
        return FileResponse(Path(__file__).parent / "static" / "index.html")

    @app.get("/health")
    def health():
        return {"status": "ok", "drafter": drafter.name, "customers": list(customers)}

    @app.get("/api/customers")
    def list_customers():
        return [{"id": c.id, "name": c.config.name, "industry": c.config.industry,
                 "samples": c.config.samples, "sections": {s.id: {"title": s.title, "text": s.text}
                                                            for s in c.sections}}
                for c in customers.values()]

    @app.post("/api/{customer_id}/requests", status_code=201)
    def create_request(customer_id: str, body: NewRequest, response: Response):
        customer = known(customer_id)
        if body.external_id and (existing := store.find_external(customer_id, body.external_id)):
            response.status_code = 200
            return existing
        result = process(customer, searches[customer_id], drafter, body.text)
        request, created = store.add(customer_id, body.contact, body.external_id, result)
        if not created:
            response.status_code = 200
        return request

    @app.get("/api/{customer_id}/requests")
    def list_requests(customer_id: str, status: Literal["pending", "approved", "rejected"] = "pending"):
        known(customer_id)
        return store.queue(customer_id, status)

    @app.post("/api/{customer_id}/requests/{request_id}/review")
    def review_request(customer_id: str, request_id: int, body: Review):
        known(customer_id)
        if store.get(customer_id, request_id) is None:
            raise HTTPException(404, "Unknown request")
        approve = body.decision == "approve"
        if approve and not body.reply.strip():
            raise HTTPException(422, "Write a reply before approving.")
        if not store.review(customer_id, request_id, "approved" if approve else "rejected",
                            body.reply if approve else None):
            raise HTTPException(409, "This request was already reviewed.")
        return send(customer_id, request_id) if approve else store.get(customer_id, request_id)

    @app.post("/api/{customer_id}/requests/{request_id}/retry")
    def retry_delivery(customer_id: str, request_id: int):
        known(customer_id)
        if not store.claim_retry(customer_id, request_id):
            raise HTTPException(409, "Only a failed delivery can be retried.")
        return send(customer_id, request_id)

    @app.get("/api/{customer_id}/metrics")
    def metrics(customer_id: str):
        known(customer_id)
        return store.metrics(customer_id)

    return app


def __getattr__(name: str):
    """Build the app only when uvicorn asks for it, so tests can import this file freely."""
    if name == "app":
        globals()["app"] = create_app()
        return globals()["app"]
    raise AttributeError(name)
