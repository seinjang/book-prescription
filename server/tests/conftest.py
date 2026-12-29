from pathlib import Path

import pgserver
import psycopg
import pytest

SCHEMA = Path(__file__).parents[1] / "schema.sql"


@pytest.fixture(scope="session")
def database_url(tmp_path_factory):
    """시험할 때만 잠깐 켜는 진짜 PostgreSQL."""
    server = pgserver.get_server(tmp_path_factory.mktemp("pg"))
    with psycopg.connect(server.get_uri(), autocommit=True) as db:
        db.execute("create database test encoding 'UTF8' locale 'C' template template0")
    url = server.get_uri(database="test")
    with psycopg.connect(url, autocommit=True) as db:
        db.execute(SCHEMA.read_text(encoding="utf-8"))
    yield url
    server.cleanup()


@pytest.fixture
def db(database_url):
    with psycopg.connect(database_url, autocommit=True) as connection:
        connection.execute("truncate books, prescriptions, prescription_items, usage_daily, visits_daily")
        yield connection
