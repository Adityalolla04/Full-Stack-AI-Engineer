import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.drafting import OfflineDrafter  # noqa: E402
from app.main import create_app  # noqa: E402


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch):
    for name in ("CUSTOMERS", "WEBHOOK_URL", "DRAFTER", "DATA_DIR"):
        monkeypatch.delenv(name, raising=False)


@pytest.fixture
def client(tmp_path):
    return TestClient(create_app(data_dir=tmp_path, drafter=OfflineDrafter()))
