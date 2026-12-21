"""Local connection settings shared by the database lessons."""

from dataclasses import dataclass
import os
from pathlib import Path

from dotenv import load_dotenv


DATABASES_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(DATABASES_ROOT / ".env")


@dataclass(frozen=True)
class PostgresSettings:
    host: str
    port: int
    database: str
    user: str
    password: str

    def connect_kwargs(self) -> dict[str, object]:
        """Return psycopg keyword arguments without constructing a URI."""
        return {
            "host": self.host,
            "port": self.port,
            "dbname": self.database,
            "user": self.user,
            "password": self.password,
        }


def postgres_settings() -> PostgresSettings:
    """Read the demo PostgreSQL settings, with local-only defaults."""
    return PostgresSettings(
        host=os.getenv("POSTGRES_HOST", "127.0.0.1"),
        port=int(os.getenv("POSTGRES_PORT", "55432")),
        database=os.getenv("POSTGRES_DB", "food_delivery_demo"),
        user=os.getenv("POSTGRES_USER", "food_delivery_demo"),
        password=os.getenv("POSTGRES_PASSWORD", "local-demo-change-me"),
    )
