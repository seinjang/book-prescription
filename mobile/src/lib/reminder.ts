import AsyncStorage from "@react-native-async-storage/async-storage";
import { bells, match, notYet, toAsk, type Asks } from "@/lib/asks";
import { allowed, askAllowed, ring } from "@/lib/bell";

// on: 물어봐도 되는지. 아직 대답하지 않았으면 null
type Saved = { on: boolean | null; asks: Asks };
const KEY = "asks-1";

let queue: Promise<unknown> = Promise.resolve(); // 두 화면이 함께 고쳐도 서로 덮어쓰지 않게 차례로 한다
function change(make: (saved: Saved) => Saved): Promise<Saved> {
  const next = queue.then(async () => {
    const saved = await read();
    const now = make(saved);
    if (now === saved) return saved;
    await AsyncStorage.setItem(KEY, JSON.stringify(now));
    await ring(now.on ? bells(now.asks, Date.now()) : []);
    return now;
  });
  queue = next.catch(() => {});
  return next;
}

async function read(): Promise<Saved> {
  const text = await AsyncStorage.getItem(KEY);
  return text ? JSON.parse(text) : { on: null, asks: {} };
}

export const answered = async () => (await read()).on;

/** 알림을 켠다. 휴대폰이 알림을 막아 두었으면 false */
export async function turnOn(): Promise<boolean> {
  if (!(await askAllowed())) return false;
  await change((saved) => ({ ...saved, on: true }));
  return true;
}
/** 끈다. 로그아웃이나 기록 지우기 뒤에는 다음에 다시 물어볼 수 있게 대답도 지운다 */
export const turnOff = (on: false | null = false) => change(() => ({ on, asks: {} }));

/** 처방전에서 꽂은 책 하나를 더한다 */
export const addAsk = (isbn: string) => change((saved) => (saved.on ? { ...saved, asks: match(saved.asks, [...Object.keys(saved.asks), isbn], Date.now()) } : saved));
export const stillReading = (isbn: string) => change((saved) => ({ ...saved, asks: notYet(saved.asks, isbn, Date.now()) }));

/** 서재를 열 때마다 맞춘다. 켜져 있는지와 지금 물어볼 책을 준다 */
export async function syncAsks(want: string[]) {
  const { on, asks } = await change((saved) => (saved.on ? { ...saved, asks: match(saved.asks, want, Date.now()) } : saved));
  return { on: !!on && (await allowed()), due: on ? toAsk(asks, Date.now()) : [] };
}

/** 개발용. 2주를 기다리지 않고 1분 뒤에 묻게 한다 */
export const soon = () => change((saved) => ({ ...saved, asks: Object.fromEntries(Object.keys(saved.asks).map((isbn) => [isbn, { due: Date.now() + 60000, times: 1 }])) }));
