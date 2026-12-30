import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { hasRisk } from "./risk.ts";

const { risk } = JSON.parse(readFileSync(new URL("../made/cabinet.json", import.meta.url), "utf8"));

test("위험한 표현은 띄어쓰기와 기호가 섞여도 찾는다", () => {
  for (const text of ["요즘 자꾸 죽고 싶다는 생각이 들어", "그냥 사라지고.. 싶 어", "살 이유 1도 없다"]) assert.ok(hasRisk(risk, text), text);
  for (const text of ["회사 일이 많아서 너무 지쳤어", "웃겨 죽는 줄 알았는데 지금은 심심해"]) assert.ok(!hasRisk(risk, text), text);
});
