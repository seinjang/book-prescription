"""방문자 하루 횟수와 서비스 전체 하루 AI 비용. 날짜는 한국 시간 기준이다."""

import psycopg

VISITS_PER_DAY = 3
KRW_PER_DAY = 1000
TODAY = "(now() at time zone interval '9 hours')::date"


def count_visit(db: psycopg.Connection, owner_hash: str) -> bool:
    row = db.execute(
        f"""insert into visits_daily values ({TODAY}, %s, 1)
        on conflict (day, owner_hash) do update set count = visits_daily.count + 1
        where visits_daily.count < {VISITS_PER_DAY} returning count""",
        (owner_hash,),
    ).fetchone()
    return row is not None


def return_visit(db: psycopg.Connection, owner_hash: str) -> None:
    """처방을 주지 못했으면 횟수를 돌려준다."""
    db.execute(f"update visits_daily set count = count - 1 where day = {TODAY} and owner_hash = %s", (owner_hash,))


def reserve_cost(db: psycopg.Connection, krw: float) -> bool:
    """AI를 부르기 전에 예상 비용을 잡아 둔다. 동시에 불러도 상한을 넘지 않게 SQL 한 번으로 확인하고 더한다."""
    db.execute(f"insert into usage_daily (day) values ({TODAY}) on conflict do nothing")
    row = db.execute(
        f"update usage_daily set cost_krw = cost_krw + %(krw)s where day = {TODAY} and cost_krw + %(krw)s <= {KRW_PER_DAY} returning day",
        {"krw": krw},
    ).fetchone()
    return row is not None


def settle_cost(db: psycopg.Connection, reserved: float, actual: float) -> None:
    db.execute(f"update usage_daily set cost_krw = cost_krw + %s where day = {TODAY}", (actual - reserved,))
