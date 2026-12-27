import psycopg

from app.config import get_settings


def get_connection() -> psycopg.Connection:
    settings = get_settings()

    return psycopg.connect(
        settings.database_url.get_secret_value(),
        connect_timeout=10,
    )