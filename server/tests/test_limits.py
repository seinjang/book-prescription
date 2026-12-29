from concurrent.futures import ThreadPoolExecutor

import psycopg
from app import limits


def test_eleventh_visit_blocked(db):
    assert [limits.count_visit(db, "a") for _ in range(11)] == [True] * 10 + [False]
    assert limits.count_visit(db, "b")


def test_parallel_reservations_never_exceed_cap(db, database_url):
    def reserve(_):
        with psycopg.connect(database_url, autocommit=True) as own:
            return limits.reserve_cost(own, 1000)

    with ThreadPoolExecutor(10) as pool:
        assert sum(pool.map(reserve, range(10))) == 5


def test_yesterday_does_not_count(db):
    db.execute(f"insert into usage_daily values ({limits.TODAY} - 1, 5000)")
    db.execute(f"insert into visits_daily values ({limits.TODAY} - 1, 'a', 10)")
    assert limits.reserve_cost(db, 1000) and limits.count_visit(db, "a")


def test_settle_keeps_actual_cost(db):
    limits.reserve_cost(db, 30)
    limits.settle_cost(db, 30, 8)
    assert db.execute("select cost_krw from usage_daily").fetchone()[0] == 8
