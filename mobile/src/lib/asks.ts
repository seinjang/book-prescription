/** 재진 알림의 규칙. 언제, 어떤 책을 물을지만 정하고 저장과 예약은 reminder.ts가 한다 */
export type Ask = { due: number; times: number }; // 물을 시각(0이면 더 묻지 않음)과 몇 번째 물음인지
export type Asks = Record<string, Ask>;

/** 2주 뒤 저녁 7시 */
export function twoWeeks(now: number) {
  const day = new Date(now);
  day.setDate(day.getDate() + 14);
  return day.setHours(19, 0, 0, 0);
}

/** 읽고 싶은 책에 맞춘다. 새 책은 2주 뒤에 묻고, 서재에 없는 책은 잊는다 */
export const match = (asks: Asks, want: string[], now: number): Asks =>
  Object.fromEntries(want.map((isbn) => [isbn, asks[isbn] ?? { due: twoWeeks(now), times: 1 }]));

/** "아직 읽는 중"이면 2주 뒤 한 번만 더 묻는다 */
export const notYet = (asks: Asks, isbn: string, now: number): Asks => ({
  ...asks,
  [isbn]: asks[isbn]?.times === 1 ? { due: twoWeeks(now), times: 2 } : { due: 0, times: 2 },
});

/** 지금 물어볼 책 */
export const toAsk = (asks: Asks, now: number) => Object.keys(asks).filter((isbn) => asks[isbn].due > 0 && asks[isbn].due <= now);

/** 새로 예약할 것과 지울 예약. 이미 있는 예약은 건드리지 않는다 */
export function plan(times: number[], booked: string[]) {
  const want = times.map((time) => ({ id: `ask-${time}`, time }));
  return { add: want.filter(({ id }) => !booked.includes(id)), drop: booked.filter((id) => !want.some((one) => one.id === id)) };
}

/** 알림을 보낼 시각. 같은 날 물을 책은 알림 하나로 묶인다. 아이폰은 64개까지만 예약할 수 있다 */
export const bells = (asks: Asks, now: number) => [...new Set(Object.values(asks).map((ask) => ask.due))].filter((due) => due > now).sort((a, b) => a - b).slice(0, 60);
