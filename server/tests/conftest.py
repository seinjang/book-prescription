import json
from pathlib import Path

import pgserver
import psycopg
import pytest
from app.engine import GROUPS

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
        connection.execute("truncate books, prescriptions, prescription_items, usage_daily, visits_daily, requests, library_cache")
        yield connection


@pytest.fixture
def books(db):
    profile = {"states": ["지침"], "needs": ["쉼"], "audience": "누구나", "weight": 1, "difficulty": 1, "cautions": []}
    for n, group in enumerate(GROUPS):
        db.execute(
            """insert into books (isbn13, title, author, kdc, active, "group", profile, profile_text, embedding)
            values (%s, %s, '저자', '800', true, %s, %s, '', %s::vector)""",
            (str(n), f"책 {group}", group, json.dumps(profile), str([1.0] + [0.0] * 767)),
        )
