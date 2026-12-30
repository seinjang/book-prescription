import { useState, type ReactNode } from "react";
import { View } from "react-native";
import type { Reason } from "@/lib/shelf";
import { Box, Button, DOT, INK, Pic, Words } from "./look";

const REASONS: [Reason, string][] = [["read", "이미 읽었어요"], ["heavy", "너무 무거워요"], ["light", "너무 가벼워요"], ["other", "마음이 안 가요"]];
const line = { fontSize: 16, lineHeight: 26, color: INK } as const;
export type Prescribed = { title: string; author: string; cover: string; text: string; dose: string; side: string };

/** 장면을 그리지 않은 책은 빈 표지에 제목을 적는다 */
function Cover({ cover, title }: { cover: string; title: string }) {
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
export function BookCard({ book, dark, swap, note, busy, children }: { book: Prescribed; dark: string; swap?: (reason: Reason) => void; note?: string; busy?: boolean; children?: ReactNode }) {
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
      {swap && !busy && <Button kind="paper" label="이건 아니에요" onPress={() => setAsking(!asking)} />}
      {swap && !busy && asking && (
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
      {!!note && <Words accessibilityLiveRegion="polite" style={[line, { color: "#46516b" }]}>{note}</Words>}
    </Box>
  );
}
