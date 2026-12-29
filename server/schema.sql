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
