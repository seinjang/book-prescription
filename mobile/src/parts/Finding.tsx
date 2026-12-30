import { useEffect, useRef, useState } from "react";
import { AccessibilityInfo, Animated, View } from "react-native";
import { groups, type GroupKey } from "@/lib/cabinet";
import { Cover } from "./BookCard";
import { Box, Button, cheer, Dot, INK, linear, Pic, Sprite, useStill, Words } from "./look";

const LINES = ["다른 책을\n찾는 중이다냥", "책장 위쪽도\n보고 온다냥", "이 책은 어떨까냥...", "거의 다 찾았다냥"];
const BOOKS = Object.keys(groups) as GroupKey[];
const GAP = 110; // 지나가는 책 사이의 거리

/** 책을 바꾸는 몇 초 동안 화면을 덮고, 찾으면 새 책을 먼저 보여 준다 */
export function Finding({ found, close }: { found: { title: string; author: string; cover: string } | null; close: () => void }) {
  const still = useStill();
  const [tick, setTick] = useState(0);
  const pass = useRef(new Animated.Value(0)).current;
  const pop = useRef(new Animated.Value(0)).current;

  useEffect(() => {
    if (found) {
      cheer();
      AccessibilityInfo.announceForAccessibility(`새로 처방한 책, ${found.title}`);
      Animated.spring(pop, { toValue: 1, friction: 5, useNativeDriver: true }).start();
      return;
    }
    AccessibilityInfo.announceForAccessibility("다른 책을 찾는 중이에요");
    const next = setInterval(() => setTick((n) => n + 1), 600);
    const loop = Animated.loop(Animated.timing(pass, { toValue: 1, duration: 2800, easing: linear, useNativeDriver: true }));
    if (!still) loop.start();
    return () => {
      clearInterval(next);
      loop.stop();
    };
  }, [found, pass, pop, still]);

  return (
    <View accessibilityViewIsModal style={{ position: "absolute", top: 0, right: 0, bottom: 0, left: 0, alignItems: "center", justifyContent: "center", padding: 24, overflow: "hidden", backgroundColor: "#191430" }}>
      {found ? (
        <Animated.View style={{ width: "100%", maxWidth: 360, alignItems: "center", gap: 14, transform: [{ scale: still ? 1 : pop.interpolate({ inputRange: [0, 1], outputRange: [0.6, 1] }) }] }}>
          <Dot accessibilityRole="header" style={{ fontSize: 24, lineHeight: 34 }}>이 책은 어떠냥?</Dot>
          <Cover cover={found.cover} title={found.title} />
          <Words numberOfLines={3} style={{ fontSize: 18, lineHeight: 26, fontWeight: "700", color: "#fff", textAlign: "center" }}>{found.title}</Words>
          <Words numberOfLines={2} style={{ fontSize: 15, lineHeight: 22, color: "#d5cbee", textAlign: "center" }}>{found.author}</Words>
          <Button label="처방 읽기" onPress={close} style={{ alignSelf: "stretch", marginTop: 6 }} />
        </Animated.View>
      ) : (
        <>
          <View style={{ width: GAP * 4, height: 106, overflow: "hidden" }}>
            <Animated.View style={{ flexDirection: "row", width: GAP * 8, transform: [{ translateX: pass.interpolate({ inputRange: [0, 1], outputRange: [0, -GAP * 4] }) }] }}>
              {[...BOOKS, ...BOOKS].map((group, i) => <Pic key={i} name={`book-blank-${group}`} w={86} h={106} style={{ marginHorizontal: 12 }} />)}
            </Animated.View>
          </View>
          <Sprite name="kkami-peek" cell={still ? 0 : tick % 2} cells={2} across={2} w={144} h={102} style={{ marginTop: 14 }} />
          <Box style={{ width: 280, minHeight: 100, padding: 12, justifyContent: "center" }}>
            <Dot style={{ fontSize: 24, lineHeight: 34, color: INK, textAlign: "center" }}>{LINES[Math.floor(tick / 4) % LINES.length]}</Dot>
          </Box>
        </>
      )}
    </View>
  );
}
