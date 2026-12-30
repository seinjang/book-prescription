import assert from "node:assert/strict";
import { test } from "node:test";
import { draw, swap, type Book } from "./shelf.ts";

const book = (isbn: string, weight: number) => ({ isbn, weight }) as Book;

test("책 바꾸기", () => {
  const books = [book("a", 3), book("b", 5), book("c", 1)];
  assert.equal(swap(books, books[0], "other").isbn, "b");
  assert.equal(swap(books, books[0], "heavy").isbn, "c");
  assert.equal(swap(books, books[2], "other").isbn, "a");
  assert.equal(swap(books, books[1], "light").isbn, "c"); // 더 무거운 책이 없으면 다음 책
  assert.equal(swap([books[0]], books[0], "read").isbn, "a");
});

test("못 본 물약부터 나온다", () => {
  const all = [...Array(40).keys()];
  const seen = new Set<number>();
  const first = Array.from({ length: 6 }, () => draw(all, seen, 6)).flat();
  assert.equal(new Set(first).size, 36);
  const last = draw(all, seen, 6);
  assert.equal(last.length, 6);
  assert.ok(all.filter((n) => !first.includes(n)).every((n) => last.includes(n)));
  draw(all, seen, 6);
  assert.equal(seen.size, 6); // 다 봤으니 처음부터
});
