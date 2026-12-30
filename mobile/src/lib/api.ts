import type { GroupKey } from "@/lib/cabinet";
import type { Reason } from "@/lib/shelf";

export const SITE = "https://maycausereading.com";
const API = process.env.EXPO_PUBLIC_API ?? SITE; // 시험할 때만 다른 서버로 바꾼다
const WAIT_MS = 45000;

export type Item = { id: number; group: GroupKey; reason: string; dose: string; side: string; title: string; author: string; cover: string };
export type Rx = { id: string; group: GroupKey; symptom: string; summary: string; shared: boolean; left: number; potion: string; items: Item[] };
export type Answer = GroupKey | "skip" | "";
export type Result = { status: "ready"; rx: Rx } | { status: "crisis" | "ask" | "limit" | "short" | "error" | "offline" };

/** 서버는 쿠키로 내 처방전을 알아본다. 쿠키는 휴대폰이 알아서 보관하고 보낸다. 연결이 끊기면 오류를 던진다 */
async function call(path: string, method = "GET", body?: object): Promise<{ code: number; data: any }> {
  const stop = new AbortController();
  const timer = setTimeout(() => stop.abort(), WAIT_MS);
  try {
    const headers = body && { "Content-Type": "application/json" };
    const response = await fetch(API + path, { method, headers, body: body && JSON.stringify(body), signal: stop.signal });
    const text = await response.text();
    const json = response.headers.get("content-type")?.includes("json");
    return { code: response.status, data: json ? JSON.parse(text) : null };
  } finally {
    clearTimeout(timer);
  }
}

const uuid = () => "xxxxxxxx-xxxx-4xxx-8xxx-xxxxxxxxxxxx".replace(/x/g, () => Math.floor(Math.random() * 16).toString(16));
const sleep = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms));

/** 내 처방전을 읽는다. 없으면 null */
export async function readRx(id: string): Promise<Rx | null> {
  const { code, data } = await call(`/v1/prescriptions/${id}`);
  if (code !== 200 && code !== 404) throw new Error(`rx ${code}`);
  return code === 200 ? data : null;
}

// 답을 받기 전에 끊기면 같은 번호로 다시 물어, 이미 만든 처방전을 받는다
let sent = { text: "", answer: "" as Answer, id: "" };

export async function prescribe(text: string, answer: Answer): Promise<Result> {
  if (!sent.id || sent.text !== text || sent.answer !== answer) sent = { text, answer, id: uuid() };
  const mine = sent;
  const since = Date.now();
  try {
    for (;;) {
      const { code, data } = await call("/v1/prescriptions", "POST", { text, answer, request_id: mine.id });
      if (data?.status === "busy" && Date.now() - since < 40000) {
        await sleep(2000);
        continue;
      }
      if (data?.status === "ready") {
        const rx = await readRx(data.url.slice("/p/".length));
        if (rx) {
          sent = { text: "", answer: "", id: "" };
          return { status: "ready", rx };
        }
      }
      sent = { text: "", answer: "", id: "" };
      if (code === 422) return { status: "short" };
      return { status: ["crisis", "ask", "limit"].includes(data?.status) ? data.status : "error" };
    }
  } catch {
    return { status: "offline" };
  }
}

export async function replaceItem(id: number, reason: Reason): Promise<"ready" | "limit" | "error"> {
  const { data } = await call(`/v1/items/${id}/replace`, "POST", { reason });
  return data?.status === "ready" || data?.status === "limit" ? data.status : "error";
}

/** 링크를 연 사람이 처방전을 볼 수 있게 하거나 막는다 */
export async function setShared(id: string, on: boolean) {
  const { code } = await call(`/v1/prescriptions/${id}/share`, on ? "POST" : "DELETE");
  if (code !== 204) throw new Error(`share ${code}`);
}
