import json

from fastapi.testclient import TestClient

from app.main import create_app

CLINIC = "/api/sunrise-clinic"


def add(client, text="Can I reschedule my appointment?", base=CLINIC, **extra):
    response = client.post(f"{base}/requests", json={"text": text, **extra})
    assert response.status_code == 201, response.text
    return response.json()


def approve(client, request, reply=None):
    return client.post(f"{CLINIC}/requests/{request['id']}/review",
                       json={"decision": "approve", "reply": reply or request["draft"]})


def test_nothing_is_sent_until_a_person_approves(client, tmp_path):
    request = add(client, contact="ana@example.com")
    assert not (tmp_path / "outbox.jsonl").exists()
    assert approve(client, request).json()["delivery"] == "sent"
    sent = json.loads((tmp_path / "outbox.jsonl").read_text())
    assert sent["contact"] == "ana@example.com" and sent["reply"] == request["draft"]


def test_second_approval_does_not_send_twice(client, tmp_path):
    request = add(client)
    assert approve(client, request).status_code == 200
    assert approve(client, request).status_code == 409
    assert len((tmp_path / "outbox.jsonl").read_text().splitlines()) == 1


def test_same_external_id_creates_one_request(client):
    first = add(client, external_id="ticket-1")
    again = client.post(f"{CLINIC}/requests", json={"text": "retry", "external_id": "ticket-1"})
    assert again.status_code == 200 and again.json()["id"] == first["id"]
    other = add(client, base="/api/riverbend-city", external_id="ticket-1")
    assert other["id"] != first["id"]


def test_customers_cannot_see_or_review_each_other(client):
    request = add(client)
    assert client.get("/api/riverbend-city/requests").json() == []
    response = client.post(f"/api/riverbend-city/requests/{request['id']}/review", json={"decision": "reject"})
    assert response.status_code == 404


def test_queue_puts_urgent_then_undrafted_first(client):
    add(client)
    add(client, "Do you offer acupuncture?")
    add(client, "I have chest pain")
    order = [r["outcome"] for r in client.get(f"{CLINIC}/requests").json()]
    assert order == ["urgent", "needs_human", "drafted"]


def test_failed_delivery_can_be_retried(client, monkeypatch):
    monkeypatch.setenv("WEBHOOK_URL", "http://127.0.0.1:9/closed")
    request = add(client)
    assert approve(client, request).json()["delivery"] == "failed"
    monkeypatch.delenv("WEBHOOK_URL")
    retry = f"{CLINIC}/requests/{request['id']}/retry"
    assert client.post(retry).json()["delivery"] == "sent"
    assert client.post(retry).status_code == 409


def test_metrics_count_unchanged_and_edited_drafts(client):
    approve(client, add(client))
    approve(client, add(client), "My own words")
    metrics = client.get(f"{CLINIC}/metrics").json()
    assert (metrics["drafts_reviewed"], metrics["drafts_unchanged"]) == (2, 1)


def test_bad_input(client):
    assert client.post(f"{CLINIC}/requests", json={"text": "   "}).status_code == 422
    assert client.post("/api/nobody/requests", json={"text": "hi"}).status_code == 404
    request = add(client, "Do you offer acupuncture?")
    assert approve(client, request, " ").status_code == 422


def test_data_survives_restart_and_customer_filter(tmp_path, monkeypatch):
    add(TestClient(create_app(data_dir=tmp_path)))
    monkeypatch.setenv("CUSTOMERS", "sunrise-clinic")
    restarted = TestClient(create_app(data_dir=tmp_path))
    assert len(restarted.get(f"{CLINIC}/requests").json()) == 1
    assert restarted.get("/health").json()["customers"] == ["sunrise-clinic"]
    assert "FrontDesk" in restarted.get("/").text
