import { useEffect, useRef, useState, type ComponentRef, type ReactNode, type RefObject } from "react";
import { Animated, Image, ScrollView, useWindowDimensions, View } from "react-native";
import { useSafeAreaInsets } from "react-native-safe-area-context";
import { groups, type GroupKey } from "@/lib/cabinet";
import { images } from "@/made/images";
import { Box, Dot, INK, Pic, Sprite, steps, useStill, Words } from "./look";
import { Opening } from "./Opening";

const ROOM_MS = { warmth: 900, wisdom: 1300, adventure: 800, courage: 600 }; // 방 그림이 한 칸 넘어가는 시간
const FOLLOW = ["여기까지 쫓아왔다냥", "나도 옆에서 같이 읽었다냥", "다음에도 따라갈 거다냥"];
export const HEAD = 192; // 방 그림의 높이. 위쪽 안전 영역은 따로 더한다
type Props = {
  group: GroupKey;
  potion: string;
  cover: string;
  fresh: boolean; // 막 마셨으면 물약 여는 장면부터 보여 준다
  turn?: string; // 바뀌면 맨 위로 올라가 새 처방전을 보여 준다
  scroller?: RefObject<ComponentRef<typeof ScrollView> | null>; // 화면이 직접 움직일 때 넘긴다
  children: ReactNode;
};

/** 처방전이 걸린 방. 위에는 처방별 방과 깃발, 맨 아래에는 따라온 까미가 있다 */
export function Room({ group, potion, cover, fresh, turn, scroller, children }: Props) {
  const still = useStill();
  const inset = useSafeAreaInsets();
  const { width } = useWindowDimensions();
  const [opening, setOpening] = useState(fresh);
  const [frame, setFrame] = useState(0);
  const [near, setNear] = useState(false);
  const [bye] = useState(() => FOLLOW[Math.floor(Math.random() * FOLLOW.length)]);
  const arrive = useRef(new Animated.Value(1)).current;
  const peek = useRef(new Animated.Value(0)).current;
  const own = useRef<ComponentRef<typeof ScrollView>>(null);
  const scroll = scroller ?? own;
  const shown = useRef(turn);
  const g = groups[group];

  useEffect(() => {
    if (still) return;
    const next = setInterval(() => setFrame((n) => (n + 1) % 4), ROOM_MS[group]);
    return () => clearInterval(next);
  }, [group, still]);
  useEffect(() => {
    if (near) Animated.timing(peek, { toValue: 1, duration: still ? 1 : 700, easing: steps(10), useNativeDriver: true }).start();
  }, [near, peek, still]);
  useEffect(() => {
    if (shown.current === turn) return;
    shown.current = turn;
    scroll.current?.scrollTo({ y: 0, animated: !still });
    arrive.setValue(0);
    Animated.timing(arrive, { toValue: 1, duration: still ? 1 : 350, easing: steps(6), useNativeDriver: true }).start();
  }, [arrive, scroll, still, turn]);

  return (
    <View style={{ flex: 1, backgroundColor: g.dark }}>
      <Image source={images[`tile-${group}`]} resizeMode="repeat" style={{ position: "absolute", width: "100%", height: "100%" }} />
      <ScrollView
        ref={scroll}
        contentContainerStyle={{ paddingBottom: inset.bottom }}
        scrollEventThrottle={100}
        onScroll={({ nativeEvent: { contentOffset, layoutMeasurement, contentSize } }) => contentOffset.y + layoutMeasurement.height > contentSize.height - 60 && setNear(true)}
      >
        <View style={{ height: inset.top + HEAD, overflow: "hidden", borderBottomWidth: 4, borderColor: INK }}>
          <Sprite name={`room-${group}`} cell={frame} cells={4} across={2} w={Math.max(width, (inset.top + 192) * 1.625)} h={Math.max(width / 1.625, inset.top + 192)} style={{ position: "absolute", bottom: 0, left: 0 }} />
          <View style={{ position: "absolute", top: inset.top, left: Math.max(0, (width - 390) / 2), width: 390, height: 192 }}>
            <Pic name={`flag-${group}`} w={128} h={160} style={{ position: "absolute", left: 20, top: 0 }} />
            <View style={{ position: "absolute", left: 162, top: 30 }}>
              <Words style={{ color: "#fff", fontSize: 16, fontWeight: "700", textShadowColor: INK, textShadowRadius: 1, textShadowOffset: { width: 2, height: 2 } }}>지금 필요한 건</Words>
              <Dot style={{ fontSize: 48, lineHeight: 60, textShadowColor: INK, textShadowRadius: 1, textShadowOffset: { width: 3, height: 3 } }}>{g.name}</Dot>
            </View>
            <Pic name={`open-${potion}`} w={88} h={96} style={{ position: "absolute", left: 146, top: 112 }} />
          </View>
        </View>

        <Animated.View style={{ width: "100%", maxWidth: 480, alignSelf: "center", padding: 20, paddingTop: 28, gap: 20, opacity: arrive, transform: [{ translateY: arrive.interpolate({ inputRange: [0, 1], outputRange: [24, 0] }) }] }}>
          {children}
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
      {opening && !still && <Opening slug={potion} cover={cover} group={group} done={() => setOpening(false)} />}
    </View>
  );
}
