import { useRouter } from "expo-router";
import { useState, type ReactNode } from "react";
import { View } from "react-native";
import { keepBook } from "@/lib/api";
import type { GroupKey } from "@/lib/cabinet";
import type { Reason } from "@/lib/shelf";
import { images } from "@/made/images";
import { Libraries } from "./Libraries";
import { Box, Button, cheer, DOT, INK, Pic, Words } from "./look";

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

const KEEP = { "": "내 서재에 꽂기", busy: "꽂는 중이에요...", ready: "서재에 꽂았어요. 보러 가기", full: "서재가 가득 찼어요", error: "꽂지 못했어요. 다시 눌러 주세요" };

function Keep({ isbn }: { isbn: string }) {
  const router = useRouter();
  const [state, setState] = useState<keyof typeof KEEP>("");
  async function press() {
    if (state === "ready") return router.push("/my");
    if (state === "busy") return;
    setState("busy");
    const done = await keepBook(isbn).catch(() => "error" as const);
    if (done === "ready") cheer();
    setState(done);
  }
  return <Button kind="paper" label={KEEP[state]} onPress={press} style={state === "ready" && { backgroundColor: "#ffe7a8" }} />;
}
