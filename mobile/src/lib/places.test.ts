import assert from "node:assert/strict";
import { test } from "node:test";
import { byDistance, distance, farText, kmTo, regionNear, townOf, type Library, type Spot } from "./places.ts";

const here: Spot = [37.322, 127.095];
const library = (code: string, lat: number, lng: number, address = "경기도 용인시 수지구") => ({ code, lat, lng, address }) as Library;

test("가까운 도서관부터, 위치를 모르는 곳은 맨 뒤", () => {
  const list = [library("모름", 0, 0), library("멂", 37.5, 127.03), library("가까움", 37.323, 127.096)];
  assert.deepEqual(byDistance(here, list).map((one) => one.code), ["가까움", "멂", "모름"]);
  assert.ok(Math.abs(distance([37.5665, 126.978], [35.1796, 129.0756]) - 325) < 3); // 서울과 부산
  assert.equal(farText(kmTo(here, list[0])), "");
  assert.equal(farText(0.153), "150m");
  assert.equal(farText(2.34), "2.3km");
});

test("시·도와 시·군·구", () => {
  assert.equal(regionNear(here, [[37.5, 127.03, "11"], [37.3, 127.1, "31"], [35.1, 129, "21"]]), "31");
  assert.equal(townOf("31", library("", 0, 0)), "용인시");
  assert.equal(townOf("29", library("", 0, 0, "세종특별자치시 다솜로")), "세종시");
  assert.equal(townOf("11", library("", 0, 0, "")), "기타");
});
