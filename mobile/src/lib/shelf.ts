export type Book = { isbn: string; title: string; author: string; why: string; dose: string; side: string; weight: number; cover: string };
export type Reason = "read" | "heavy" | "light" | "other";

/** 바꿔 줄 책. 진열 순서대로 다음 책을 주되, 무겁거나 가볍다고 하면 그에 맞는 책을 먼저 찾는다. 서버의 symptoms.swap과 같다 */
export function swap(books: Book[], current: Book, reason: Reason): Book {
  const at = books.indexOf(current);
  const others = [...books.slice(at + 1), ...books.slice(0, at)];
  const fit = others.filter((b) => (reason === "heavy" ? b.weight < current.weight : reason === "light" ? b.weight > current.weight : true));
  return fit[0] ?? others[0] ?? current;
}

export function shuffle<T>(list: readonly T[]): T[] {
  const out = [...list];
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

/** 아직 못 본 것부터 count개를 고르고, 본 것으로 적어 둔다. 다 봤으면 처음부터 다시 고른다 */
export function draw<T>(all: readonly T[], seen: Set<T>, count: number): T[] {
  if (seen.size >= all.length) seen.clear();
  const picked = shuffle(all).sort((a, b) => Number(seen.has(a)) - Number(seen.has(b))).slice(0, count);
  picked.forEach((item) => seen.add(item));
  return picked;
}
