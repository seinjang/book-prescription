create extension if not exists vector;

create table if not exists books (
    id bigint generated always as identity primary key,
    isbn13 varchar(13) not null unique,
    title text not null,
    author text not null,
    kdc varchar(20) not null,
    -- 추천 후보인지. 나중에 뺀 책도 이미 받은 처방전에는 남아야 해서 지우지 않는다
    active boolean not null,
    "group" varchar(10) not null check ("group" in ('warmth', 'wisdom', 'adventure', 'courage')),
    profile jsonb not null,
    profile_text text not null,
    embedding vector(768) not null
);

-- 고민 원문은 저장하지 않는다. need에는 이름을 뺀 해석만 들어간다
create table if not exists prescriptions (
    id uuid primary key default gen_random_uuid(),
    request_id uuid not null unique,
    owner_hash text not null,
    "group" varchar(10) not null check ("group" in ('warmth', 'wisdom', 'adventure', 'courage')),
    symptom text not null,
    summary text not null,
    need jsonb not null,
    created_at timestamptz not null default now(),
    shared_at timestamptz
);

create table if not exists prescription_items (
    id bigint generated always as identity primary key,
    prescription_id uuid not null references prescriptions on delete cascade,
    book_id bigint not null references books,
    "group" varchar(10) not null,
    reason text not null,
    dose text not null,
    side text not null,
    unique (prescription_id, "group")
);

create table if not exists usage_daily (
    day date primary key,
    cost_krw numeric not null default 0
);

create table if not exists visits_daily (
    day date not null,
    owner_hash text not null,
    count int not null,
    primary key (day, owner_hash)
);

-- 다시 뽑으면서 이미 보여 준 책
alter table prescriptions add column if not exists seen bigint[] not null default '{}';

-- 같은 요청이 두 번 와도 AI를 한 번만 부르게 한다
create table if not exists requests (
    request_id uuid primary key,
    created_at timestamptz not null default now()
);

alter table usage_daily add column if not exists library_calls int not null default 0;

-- 정보나루 답. 대출 여부가 전날 기준이라 하루 동안만 다시 쓴다
create table if not exists library_cache (
    key text primary key,
    day date not null,
    body jsonb not null
);

-- 내 서재. 책 목록이 바뀌어도 꽂아 둔 책은 남도록 제목을 함께 적는다
create table if not exists my_books (
    owner_hash text not null,
    isbn13 varchar(13) not null,
    title text not null,
    author text not null,
    "group" varchar(10) not null,
    state varchar(4) not null check (state in ('want', 'done')),
    stars smallint not null check (stars between 0 and 5),
    note varchar(100) not null,
    added_at timestamptz not null default now(),
    done_at timestamptz,
    primary key (owner_hash, isbn13)
);
