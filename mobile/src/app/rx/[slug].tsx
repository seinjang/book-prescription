import { Redirect, useLocalSearchParams, useRouter } from "expo-router";
import { useEffect, useRef, useState, type ComponentRef } from "react";
import { Animated, Image, ScrollView, Share, useWindowDimensions, View } from "react-native";
import { useSafeAreaInsets } from "react-native-safe-area-context";
import { images } from "@/made/images";
import { booksOf, findSymptom, groups, type Symptom } from "@/lib/cabinet";
import { swap, type Reason } from "@/lib/shelf";
import { Box, Button, Dot, INK, Pic, Sprite, steps, useStill, Words } from "@/parts/look";
import { Opening } from "@/parts/Opening";

const SITE = "https://maycausereading.com";
const REASONS: [Reason, string][] = [["read", "이미 읽었어요"], ["heavy", "너무 무거워요"], ["light", "너무 가벼워요"], ["other", "마음이 안 가요"]];
const ROOM_MS = { warmth: 900, wisdom: 1300, adventure: 800, courage: 600 }; // 방 그림이 한 칸 넘어가는 시간
const FOLLOW = ["여기까지 쫓아왔다냥", "나도 옆에서 같이 읽었다냥", "다음에도 따라갈 거다냥"];

export default function Page() {
  const { slug } = useLocalSearchParams<{ slug: string }>();
  const symptom = findSymptom(slug);
  return symptom ? <Prescription symptom={symptom} /> : <Redirect href="/" />;
}

function Prescription({ symptom }: { symptom: Symptom }) {
  const router = useRouter();
  const still = useStill();
  const inset = useSafeAreaInsets();
  const { width } = useWindowDimensions();
  const params = useLocalSearchParams<{ book?: string; fresh?: string }>();
  const books = booksOf(symptom.slug);
  const [book, setBook] = useState(() => books.find((b) => b.isbn === params.book) ?? books[0]);
  const [opening, setOpening] = useState(params.fresh === "1");
  const [asking, setAsking] = useState(false);
  const [frame, setFrame] = useState(0);
  const [near, setNear] = useState(false);
  const [bye] = useState(() => FOLLOW[Math.floor(Math.random() * FOLLOW.length)]);
  const arrive = useRef(new Animated.Value(1)).current;
  const peek = useRef(new Animated.Value(0)).current;
  const scroll = useRef<ComponentRef<typeof ScrollView>>(null);
  const key = symptom.group;
  const g = groups[key];

  useEffect(() => {
    if (still) return;
    const turn = setInterval(() => setFrame((n) => (n + 1) % 4), ROOM_MS[key]);
    return () => clearInterval(turn);
  }, [key, still]);
  useEffect(() => {
    if (near) Animated.timing(peek, { toValue: 1, duration: still ? 1 : 700, easing: steps(10), useNativeDriver: true }).start();
  }, [near, peek, still]);

  function change(reason: Reason) {
    setAsking(false);
    setBook(swap(books, book, reason));
    scroll.current?.scrollTo({ y: 0, animated: !still });
    arrive.setValue(0);
    Animated.timing(arrive, { toValue: 1, duration: still ? 1 : 350, easing: steps(6), useNativeDriver: true }).start();
  }

  const share = () =>
    Share.share({
      message: `${symptom.name}, 지금 필요한 건 ${g.name}. 너는 지금 뭐가 필요하냥?`,
      url: `${SITE}/symptoms/${symptom.slug}?book=${book.isbn}&from=share`,
    }).catch(() => {}); // 공유 창을 닫으면 오류로 알려 주는 기기가 있다

  const line = { fontSize: 16, lineHeight: 26, color: INK } as const;
  return (
    <View style={{ flex: 1, backgroundColor: g.dark }}>
      <Image source={images[`tile-${key}`]} resizeMode="repeat" style={{ position: "absolute", width: "100%", height: "100%" }} />
      <ScrollView
        ref={scroll}
        contentContainerStyle={{ paddingBottom: inset.bottom }}
        scrollEventThrottle={100}
        onScroll={({ nativeEvent: { contentOffset, layoutMeasurement, contentSize } }) => contentOffset.y + layoutMeasurement.height > contentSize.height - 60 && setNear(true)}
      >
        <View style={{ height: inset.top + 192, overflow: "hidden", borderBottomWidth: 4, borderColor: INK }}>
          <Sprite name={`room-${key}`} cell={frame} cells={4} across={2} w={Math.max(width, (inset.top + 192) * 1.625)} h={Math.max(width / 1.625, inset.top + 192)} style={{ position: "absolute", bottom: 0, left: 0 }} />
          <View style={{ position: "absolute", top: inset.top, left: Math.max(0, (width - 390) / 2), width: 390, height: 192 }}>
            <Pic name={`flag-${key}`} w={128} h={160} style={{ position: "absolute", left: 20, top: 0 }} />
            <View style={{ position: "absolute", left: 162, top: 30 }}>
              <Words style={{ color: "#fff", fontSize: 16, fontWeight: "700", textShadowColor: INK, textShadowRadius: 1, textShadowOffset: { width: 2, height: 2 } }}>지금 필요한 건</Words>
              <Dot style={{ fontSize: 48, lineHeight: 60, textShadowColor: INK, textShadowRadius: 1, textShadowOffset: { width: 3, height: 3 } }}>{g.name}</Dot>
            </View>
            <Pic name={`open-${symptom.slug}`} w={88} h={96} style={{ position: "absolute", left: 146, top: 112 }} />
          </View>
        </View>

        <Animated.View style={{ width: "100%", maxWidth: 480, alignSelf: "center", padding: 20, paddingTop: 28, gap: 20, opacity: arrive, transform: [{ translateY: arrive.interpolate({ inputRange: [0, 1], outputRange: [24, 0] }) }] }}>
          <Box style={{ padding: 18, gap: 16 }}>
            <Dot accessibilityRole="header" style={{ fontSize: 24, lineHeight: 34, color: INK }}>{symptom.name}</Dot>
            <View style={{ flexDirection: "row", gap: 14, alignItems: "center" }}>
              <Pic name={`book-${book.cover}`} w={172} h={212} />
              <View style={{ flex: 1, gap: 6 }}>
                <Words style={{ fontSize: 18, lineHeight: 25, fontWeight: "700", color: INK }}>{book.title}</Words>
                <Words style={{ fontSize: 15, lineHeight: 22, color: "#46516b" }}>{book.author}</Words>
              </View>
            </View>
            <Words style={line}>{book.why}</Words>
            {[["복용법", book.dose], ["부작용", book.side]].map(([name, text]) => (
              <View key={name} style={{ flexDirection: "row", gap: 12 }}>
                <Words style={[line, { width: 52, fontWeight: "700", color: g.dark }]}>{name}</Words>
                <Words style={[line, { flex: 1 }]}>{text}</Words>
              </View>
            ))}
            {books.length > 1 && <Button kind="paper" label="이건 아니에요" onPress={() => setAsking(!asking)} />}
            {asking && (
              <View style={{ flexDirection: "row", flexWrap: "wrap", gap: 8 }}>
                {REASONS.map(([reason, text]) => <Button key={reason} kind="paper" label={text} onPress={() => change(reason)} style={{ flexBasis: "45%", flexGrow: 1 }} />)}
              </View>
            )}
          </Box>
          <Button label="처방전 공유하기" onPress={share} />
          <Button kind="line" label="물약 찬장으로 돌아가기" onPress={() => router.dismissTo("/")} style={{ marginHorizontal: 4 }} />
        </Animated.View>

        <View style={{ height: 102, width: "100%", maxWidth: 480, alignSelf: "center", overflow: "hidden" }}>
          <Animated.View style={{ position: "absolute", left: 24, top: 26, opacity: peek }}>
            <Box line={3} style={{ paddingVertical: 8, paddingHorizontal: 12 }}>
              <Words style={{ fontSize: 15, fontWeight: "700", color: INK }}>{bye}</Words>
            </Box>
          </Animated.View>
          <Animated.View style={{ position: "absolute", right: 20, bottom: 0, transform: [{ translateY: peek.interpolate({ inputRange: [0, 1], outputRange: [102, 0] }) }] }}>
            <Sprite name="kkami-peek" cell={frame % 2} cells={2} across={2} w={144} h={102} />
          </Animated.View>
        </View>
      </ScrollView>
      {opening && !still && <Opening slug={symptom.slug} cover={book.cover} group={key} done={() => setOpening(false)} />}
    </View>
  );
}
