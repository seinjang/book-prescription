import { useLocalSearchParams, useRouter } from "expo-router";
import { useCallback, useEffect, useRef, useState, type ComponentRef } from "react";
import { ActivityIndicator, Pressable, ScrollView, Share, View } from "react-native";
import { readRx, replaceItem, setShared, SITE, type Item, type Rx } from "@/lib/api";
import { groups, type GroupKey } from "@/lib/cabinet";
import type { Reason } from "@/lib/shelf";
import { images } from "@/made/images";
import { BookCard } from "@/parts/BookCard";
import { Finding } from "@/parts/Finding";
import { Box, Button, Dot, INK, Pic, tap, Words } from "@/parts/look";
import { HEAD, Room } from "@/parts/Room";

const ROLES: Record<GroupKey, string> = { warmth: "마음을 알아주는 이야기", wisdom: "이유를 알려 주는 책", adventure: "시야를 넓혀 주는 책", courage: "해 볼 방법이 있는 책" };
const white = { fontSize: 15, lineHeight: 23, color: "#fff", textAlign: "center" } as const;
// 앱에 아직 없는 새 표지는 빈 표지로 보여 준다
const coverOf = (item: Item) => (images[`book-${item.cover}`] ? item.cover : `blank-${item.group}`);

export default function Page() {
  const router = useRouter();
  const { id, fresh } = useLocalSearchParams<{ id: string; fresh?: string }>();
  const [rx, setRx] = useState<Rx | null>(null);
  const [failed, setFailed] = useState("");
  const load = useCallback(() => {
    setFailed("");
    readRx(id).then(
      (found) => (found ? setRx(found) : setFailed("처방전을 찾지 못했어요.")),
      () => setFailed("인터넷 연결이 불안정해요."),
    );
  }, [id]);
  useEffect(load, [load]);

  if (rx) return <Prescription rx={rx} setRx={setRx} fresh={fresh === "1"} />;
  return (
    <View style={{ flex: 1, justifyContent: "center", padding: 24, gap: 14, backgroundColor: "#191430" }}>
      {failed ? (
        <>
          <Words accessibilityRole="alert" style={[white, { fontSize: 17 }]}>{failed}</Words>
          <Button label="다시 열기" onPress={load} />
          <Button kind="line" label="물약 찬장으로 돌아가기" onPress={() => router.dismissTo("/")} style={{ marginHorizontal: 4 }} />
        </>
      ) : (
        <ActivityIndicator color="#f6c453" accessibilityLabel="처방전을 여는 중" />
      )}
    </View>
  );
}

function Prescription({ rx, setRx, fresh }: { rx: Rx; setRx: (rx: Rx) => void; fresh: boolean }) {
  const router = useRouter();
  const [open, setOpen] = useState<number | null>(null); // 책장에서 꺼내 본 책
  const [finding, setFinding] = useState<number | null>(null); // 바꾸는 중인 책
  const [found, setFound] = useState<Item | null>(null);
  const scroller = useRef<ComponentRef<typeof ScrollView>>(null);
  const tops = useRef<Record<number, number>>({}); // 책 카드가 있는 높이
  const [note, setNote] = useState<{ id: number; text: string } | null>(null);
  const [status, setStatus] = useState("");
  const main = rx.items.find((item) => item.group === rx.group) ?? rx.items[0];
  const others = rx.items.filter((item) => item !== main);
  const opened = others.find((item) => item.id === open);

  async function change(item: Item, reason: Reason) {
    const tell = (text: string) => setNote({ id: item.id, text });
    setNote(null);
    setFound(null);
    setFinding(item.id);
    try {
      const done = await replaceItem(item.id, reason);
      const now = done === "ready" && (await readRx(rx.id));
      if (now) {
        setRx(now);
        return setFound(now.items.find((other) => other.id === item.id) ?? now.items[0]);
      }
      tell(done === "limit" ? "오늘은 책을 더 바꿀 수 없어요." : "책을 바꾸지 못했어요. 잠시 뒤 다시 해 주세요.");
    } catch {
      tell("인터넷 연결이 불안정해요. 다시 눌러 주세요.");
    }
    setFinding(null);
  }

  function read() {
    scroller.current?.scrollTo({ y: HEAD + (tops.current[finding!] ?? 0) - 12, animated: false }); // 카드가 시계 바로 아래에 오게
    setFinding(null);
  }

  async function share() {
    setStatus("");
    try {
      await setShared(rx.id, true);
    } catch {
      return setStatus("링크를 열지 못했어요. 잠시 뒤 다시 눌러 주세요.");
    }
    setRx({ ...rx, shared: true });
    Share.share({ message: `${rx.symptom}, 지금 필요한 건 ${groups[rx.group].name}. 너는 지금 뭐가 필요하냥?`, url: `${SITE}/p/${rx.id}` }).catch(() => {}); // 공유 창을 닫으면 오류로 알려 주는 기기가 있다
  }

  async function unshare() {
    try {
      await setShared(rx.id, false);
      setRx({ ...rx, shared: false });
      setStatus("이제 링크를 열어도 처방전이 보이지 않아요.");
    } catch {
      setStatus("공유를 끄지 못했어요. 다시 눌러 주세요.");
    }
  }

  const card = (item: Item) => (
    <View key={item.id} onLayout={(event) => (tops.current[item.id] = event.nativeEvent.layout.y)}>
      <BookCard
        book={{ ...item, text: item.reason, cover: coverOf(item) }}
        dark={groups[item.group].dark}
        swap={rx.left > 0 ? (reason) => change(item, reason) : undefined}
        note={note?.id === item.id ? note.text : ""}
      >
        <Words style={{ fontSize: 15, lineHeight: 22, fontWeight: "700", color: groups[item.group].dark }}>{groups[item.group].name}, {ROLES[item.group]}</Words>
      </BookCard>
    </View>
  );
  return (
    <>
      <Room group={rx.group} potion={rx.potion} cover={coverOf(main)} fresh={fresh} scroller={scroller}>
        <Box color="#fff6de" style={{ padding: 18, gap: 8 }}>
          <Dot accessibilityRole="header" style={{ fontSize: 24, lineHeight: 34, color: INK }}>{rx.symptom}</Dot>
          <Words style={{ fontSize: 16, lineHeight: 26, color: INK }}>{rx.summary}</Words>
        </Box>
        {card(main)}
        {others.length > 0 && (
          <View style={{ gap: 10 }}>
            <Dot accessibilityRole="header" style={{ fontSize: 20, lineHeight: 28 }}>같이 처방한 책</Dot>
            <View style={{ flexDirection: "row", gap: 8 }}>
              {others.map((item) => (
                <Pressable
                  key={item.id}
                  accessibilityRole="button"
                  accessibilityState={{ expanded: item.id === open }}
                  accessibilityLabel={`${groups[item.group].name}, ${item.title}`}
                  onPress={() => {
                    tap();
                    setOpen(item.id === open ? null : item.id);
                  }}
                  style={{ flex: 1, maxWidth: 130, alignItems: "center", gap: 4, paddingVertical: 10, paddingHorizontal: 4, backgroundColor: item.id === open ? "#5a4a8c" : "#2f2553", borderBottomWidth: 6, borderColor: "#94604a" }}
                >
                  <Pic name={`book-${coverOf(item)}`} w={86} h={106} />
                  <Words style={{ fontSize: 14, lineHeight: 20, fontWeight: "700", color: groups[item.group].light }}>{groups[item.group].name}</Words>
                  <Words numberOfLines={2} style={{ fontSize: 14, lineHeight: 20, color: "#fff", textAlign: "center" }}>{item.title.split(" : ")[0]}</Words>
                </Pressable>
              ))}
            </View>
          </View>
        )}
        {opened && card(opened)}
        <Words style={white}>{rx.left > 0 ? `책은 ${rx.left}번 더 바꿀 수 있어요.` : "책 바꾸기를 모두 썼어요."}</Words>
        <Button label="처방전 공유하기" onPress={share} />
        <Words style={white}>공유하면 증상 이름과 책, 복용법, 부작용만 보여요. 내가 쓴 고민과 추천 이유는 보이지 않아요.</Words>
        {rx.shared && <Button kind="line" label="공유 그만하기" onPress={unshare} style={{ marginHorizontal: 4 }} />}
        {!!status && <Words accessibilityLiveRegion="polite" style={white}>{status}</Words>}
        <Button kind="line" label="다른 고민 쓰기" onPress={() => router.replace("/worry")} style={{ marginHorizontal: 4 }} />
        <Button kind="line" label="물약 찬장으로 돌아가기" onPress={() => router.dismissTo("/")} style={{ marginHorizontal: 4 }} />
      </Room>
      {finding !== null && <Finding found={found && { ...found, cover: coverOf(found) }} close={read} />}
    </>
  );
}
