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
