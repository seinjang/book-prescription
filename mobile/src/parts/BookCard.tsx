import { useRouter } from "expo-router";
import { useState, type ReactNode } from "react";
import { Linking, View } from "react-native";
import { readAge, type Age } from "@/lib/age";
import { keepBook } from "@/lib/api";
import type { GroupKey } from "@/lib/cabinet";
import { addAsk, answered, turnOff, turnOn } from "@/lib/reminder";
import type { Reason } from "@/lib/shelf";
import { images } from "@/made/images";
import { AgeAsk } from "./AgeAsk";
import { Libraries } from "./Libraries";
import { Box, Button, cheer, Dot, DOT, INK, Pic, Words } from "./look";

const REASONS: [Reason, string][] = [["read", "이미 읽었어요"], ["heavy", "너무 무거워요"], ["light", "너무 가벼워요"], ["other", "마음이 안 가요"]];
const line = { fontSize: 16, lineHeight: 26, color: INK } as const;
export type Prescribed = { isbn: string; title: string; author: string; cover: string; text: string; dose: string; side: string };

// 앱에 아직 없는 새 표지는 빈 표지로 보여 준다
export const coverOf = (book: { cover: string; group: GroupKey }) => (images[`book-${book.cover}`] ? book.cover : `blank-${book.group}`);

/** 장면을 그리지 않은 책은 빈 표지에 제목을 적는다 */
export function Cover({ cover, title }: { cover: string; title: string }) {
  const short = title.split(" : ")[0];
  const long = short.length > 11;
  return (
    <View>
      <Pic name={`book-${cover}`} w={172} h={212} />
      {cover.startsWith("blank") && (
        <Words
          accessible={false}
          maxFontSizeMultiplier={1}
          numberOfLines={long ? 4 : 3}
          style={{ position: "absolute", left: 30, top: 16, width: 118, fontFamily: DOT, color: "#fff4dc", textAlign: "center", fontSize: long ? 17 : 23, lineHeight: long ? 20 : 26 }}
        >
          {short}
        </Words>
      )}
    </View>
  );
}

/** 책 한 권의 처방. swap이 있으면 "이건 아니에요"로 다른 책을 받을 수 있다 */
export function BookCard({ book, dark, swap, note, children }: { book: Prescribed; dark: string; swap?: (reason: Reason) => void; note?: string; children?: ReactNode }) {
  const [asking, setAsking] = useState(false);
  return (
    <Box style={{ padding: 18, gap: 16 }}>
      {children}
      <View style={{ flexDirection: "row", gap: 14, alignItems: "center" }}>
        <Cover cover={book.cover} title={book.title} />
        <View style={{ flex: 1, gap: 6 }}>
          <Words style={{ fontSize: 18, lineHeight: 25, fontWeight: "700", color: INK }}>{book.title}</Words>
          <Words style={{ fontSize: 15, lineHeight: 22, color: "#46516b" }}>{book.author}</Words>
        </View>
      </View>
      <Words style={line}>{book.text}</Words>
      {[["복용법", book.dose], ["부작용", book.side]].map(([name, text]) => (
        <View key={name} style={{ flexDirection: "row", gap: 12 }}>
          <Words style={[line, { width: 52, fontWeight: "700", color: dark }]}>{name}</Words>
          <Words style={[line, { flex: 1 }]}>{text}</Words>
        </View>
      ))}
      <Keep isbn={book.isbn} />
      <Libraries isbn={book.isbn} />
      {swap && <Button kind="paper" label="이건 아니에요" onPress={() => setAsking(!asking)} />}
      {swap && asking && (
        <View style={{ flexDirection: "row", flexWrap: "wrap", gap: 8 }}>
          {REASONS.map(([reason, text]) => (
            <Button key={reason} kind="paper" label={text} style={{ flexBasis: "45%", flexGrow: 1 }}
              onPress={() => {
                setAsking(false);
                swap(reason);
              }}
            />
          ))}
        </View>
      )}
      {!!note && <Words accessibilityRole="alert" style={[line, { fontWeight: "600", color: "#8b2f4c" }]}>{note}</Words>}
    </Box>
  );
}

const KEEP = { child: "약봉투는 만 14세부터 쓸 수 있어요", "": "약봉투에 담기", busy: "담는 중이에요...", ready: "약봉투에 담았어요. 보러 가기", full: "약봉투가 가득 찼어요", error: "담지 못했어요. 다시 눌러 주세요" };

function Keep({ isbn }: { isbn: string }) {
  const router = useRouter();
  const [state, setState] = useState<keyof typeof KEEP>("");
  const [ask, setAsk] = useState<"" | "ask" | "on" | "denied">("");
  const [aging, setAging] = useState(false); // 나이를 묻는 중
  async function press() {
    if (state === "ready") return router.push({ pathname: "/my", params: { tab: "bag" } });
    if (state === "busy" || state === "child") return;
    const age = await readAge();
    if (age) keep(age);
    else setAging(true);
  }
  async function keep(age: Age) {
    setAging(false);
    if (age === "child") return setState("child");
    setState("busy");
    const done = await keepBook(isbn).catch(() => "error" as const);
    setState(done);
    if (done !== "ready") return;
    cheer();
    // 알림을 준비하지 못해도 책은 이미 담겼다
    const on = await answered().catch(() => false);
    if (on === null) setAsk("ask");
    if (on) addAsk(isbn).catch(() => {});
  }
  async function yes() {
    try {
      if (!(await turnOn())) return setAsk("denied");
      await addAsk(isbn);
      setAsk("on");
    } catch {
      setAsk("denied");
    }
  }
  return (
    <>
      <Button kind="paper" label={KEEP[state]} onPress={press} style={state === "ready" && { backgroundColor: "#ffe7a8" }} />
      {aging && <AgeAsk done={keep} />}
      {!!ask && (
        <View accessibilityLiveRegion="polite" style={{ padding: 14, gap: 10, borderWidth: 3, borderColor: INK, backgroundColor: "#fff6de" }}>
          {ask === "ask" && (
            <>
              <Dot style={{ fontSize: 20, lineHeight: 28, color: INK, textAlign: "center" }}>2주 뒤에 물어봐도 되냥?</Dot>
              <Words style={{ fontSize: 15, lineHeight: 23, color: INK }}>저녁 7시에 "약은 잘 들었냥?" 하고 알림을 보내요. 책 제목이나 고민은 알림에 나오지 않아요.</Words>
              <View style={{ flexDirection: "row", gap: 8 }}>
                <Button kind="paper" label="물어봐 줘" onPress={yes} style={{ flex: 1, backgroundColor: "#ffe7a8" }} />
                <Button
                  kind="paper"
                  label="괜찮아"
                  onPress={() => {
                    setAsk("");
                    turnOff().catch(() => {});
                  }}
                  style={{ flex: 1 }}
                />
              </View>
            </>
          )}
          {ask === "on" && <Dot style={{ fontSize: 18, lineHeight: 27, color: INK, textAlign: "center" }}>2주 뒤 저녁 7시에 보자냥!</Dot>}
          {ask === "denied" && (
            <>
              <Words style={{ fontSize: 15, lineHeight: 23, color: INK }}>휴대폰에서 알림이 꺼져 있어요. 설정에서 알림을 허용한 뒤 약봉투에서 켤 수 있어요.</Words>
              <Button kind="paper" label="휴대폰 설정 열기" onPress={() => void Linking.openSettings().catch(() => {})} />
            </>
          )}
        </View>
      )}
    </>
  );
}
