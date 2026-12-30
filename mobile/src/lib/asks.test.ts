import assert from "node:assert/strict";
import { test } from "node:test";
import { bells, match, notYet, plan, toAsk, twoWeeks } from "./asks.ts";

const morning = new Date(2026, 11, 31, 9, 0).getTime();
const night = new Date(2026, 11, 31, 23, 50).getTime();
const day = 86400000;

test("같은 날 꽂은 책은 2주 뒤 저녁 7시에 하나로 묶어 묻는다", () => {
  assert.equal(twoWeeks(morning), new Date(2027, 0, 14, 19, 0).getTime());
  let asks = match({}, ["가"], morning);
  asks = match(asks, ["나", "가"], night);
  asks = match(asks, ["다", "나", "가"], night + day);
  assert.deepEqual(bells(asks, night), [new Date(2027, 0, 14, 19).getTime(), new Date(2027, 0, 15, 19).getTime()]);
  assert.deepEqual(toAsk(asks, twoWeeks(morning) - 1), []);
  assert.deepEqual(toAsk(asks, twoWeeks(morning)).sort(), ["가", "나"]);
  assert.deepEqual(bells(asks, twoWeeks(morning)).length, 1); // 이미 보낸 알림은 다시 예약하지 않는다
});

test("서재를 다시 열어도 날짜는 그대로이고, 다 읽거나 뺀 책은 잊는다", () => {
  const asks = match({}, ["가", "나"], morning);
  assert.deepEqual(match(asks, ["가"], morning + 5 * day), { 가: asks.가 });
  assert.deepEqual(match(asks, [], morning), {});
});

test("아직 읽는 중이면 한 번만 더 묻는다", () => {
  const first = twoWeeks(morning);
  const again = notYet(match({}, ["가"], morning), "가", first);
  assert.deepEqual(toAsk(again, first), []);
  assert.deepEqual(bells(again, first), [twoWeeks(first)]);
  const end = notYet(again, "가", twoWeeks(first));
  assert.deepEqual([toAsk(end, first + 90 * day), bells(end, first)], [[], []]);
  assert.deepEqual(match(end, ["가"], first + 90 * day), end); // 끝난 물음은 되살아나지 않는다
});

test("이미 있는 예약은 두고 달라진 것만 고친다", () => {
  assert.deepEqual(plan([10, 20], ["ask-10", "예전 예약"]), { add: [{ id: "ask-20", time: 20 }], drop: ["예전 예약"] });
  assert.deepEqual(plan([10], ["ask-10"]), { add: [], drop: [] });
  assert.deepEqual(plan([], ["ask-10"]), { add: [], drop: ["ask-10"] });
});
