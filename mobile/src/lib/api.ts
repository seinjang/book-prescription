import type { GroupKey } from "@/lib/cabinet";
import type { Library } from "@/lib/places";
import type { Reason } from "@/lib/shelf";

export const SITE = "https://maycausereading.com";
const API = process.env.EXPO_PUBLIC_API ?? SITE; // 시험할 때만 다른 서버로 바꾼다
/** 소개와 개인정보 안내. 웹과 같은 글을 앱 안의 창으로 연다 */
export const ABOUT = `${SITE}/about?app=1`;
const WAIT_MS = 45000;

export type Item = { id: number; group: GroupKey; reason: string; dose: string; side: string; isbn: string; title: string; author: string; cover: string };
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

/** 만 18세 이상이라고 답한 사람만 부른다 */
export async function prescribe(text: string, answer: Answer): Promise<Result> {
  if (!sent.id || sent.text !== text || sent.answer !== answer) sent = { text, answer, id: uuid() };
  const mine = sent;
  const since = Date.now();
  try {
    for (;;) {
      const { code, data } = await call("/v1/prescriptions", "POST", { text, answer, request_id: mine.id, adult: true });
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

export type Kept = { isbn: string; title: string; author: string; group: GroupKey; cover: string; stars: number; note: string };
export type Shelf = { want: Kept[]; done: Kept[]; title: string; left: number; login: boolean; linked: boolean; prescriptions: { id: string; symptom: string; group: GroupKey; day: string }[] };

async function must(path: string, method = "GET", body?: object) {
  const { code, data } = await call(path, method, body);
  if (code >= 300) throw new Error(`${method} ${code}`);
  return data;
}
export const readShelf = (): Promise<Shelf> => must("/v1/my");
export const changeBook = (isbn: string, change: { state: "want" | "done"; stars?: number; note?: string }) => must(`/v1/my/${isbn}`, "PUT", change);
export const dropBook = (isbn: string) => must(`/v1/my/${isbn}`, "DELETE");
export const forgetMe = () => must("/v1/me", "DELETE");
export const startKakao = (): Promise<{ url: string }> => must("/v1/login/kakao/start", "POST");
export const finishKakao = (ticket: string) => must("/v1/login/kakao", "POST", { ticket });
export const logout = () => must("/logout", "POST");
/** 약봉투에 담는다. 이미 다 읽은 책이면 읽은 기록을 건드리지 않는다 */
export async function keepBook(isbn: string): Promise<"ready" | "full" | "error"> {
  const { data } = await call(`/v1/my/${isbn}`, "POST");
  return data?.status === "ready" || data?.status === "full" ? data.status : "error";
}

export const readPlaces = (): Promise<[number, number, string][]> => must("/v1/places");
export const readLibraries = (isbn: string, region: string): Promise<Library[]> => must(`/v1/books/${isbn}/libraries?region=${region}`);
export const readLoan = (isbn: string, code: string): Promise<{ available: boolean }> => must(`/v1/books/${isbn}/libraries/${code}/loan`);

/** 링크를 연 사람이 처방전을 볼 수 있게 하거나 막는다 */
export async function setShared(id: string, on: boolean) {
  const { code } = await call(`/v1/prescriptions/${id}/share`, on ? "POST" : "DELETE");
  if (code !== 204) throw new Error(`share ${code}`);
}
