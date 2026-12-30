import * as WebBrowser from "expo-web-browser";
import { finishKakao, startKakao } from "@/lib/api";

const BACK = "bookrx://login"; // 서버의 login.py와 같다

/** 카카오에 다녀온다. 기록을 지운 직후라면 로그인 대신 카카오 연결을 끊는다. 창을 닫으면 false, 실패하면 오류 */
export async function goKakao(): Promise<boolean> {
  const { url } = await startKakao();
  const result = await WebBrowser.openAuthSessionAsync(url, BACK);
  if (result.type !== "success") return false;
  if (/[?&]left=1/.test(result.url)) return true;
  const ticket = /[?&]ticket=([^&#]+)/.exec(result.url)?.[1];
  if (!ticket) throw new Error("kakao");
  await finishKakao(decodeURIComponent(ticket));
  return true;
}
