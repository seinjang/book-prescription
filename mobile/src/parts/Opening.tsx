import { useEffect, useRef } from "react";
import { Animated, Pressable, useWindowDimensions, View } from "react-native";
import { groups, type GroupKey } from "@/lib/cabinet";
import { INK, linear, Pic, thud } from "./look";

const MS = 3300; // 아래 장면의 시간표 길이
const FAST = 0.65; // 시간표를 이만큼으로 줄여 보여 준다
// 연기: 퍼지는 가로, 세로, 크기, 늦게 나오는 정도
const SMOKE = [[-60, -60, 44, 0], [30, -80, 36, 50], [-20, -120, 56, 100], [60, -130, 40, 150], [-80, -150, 36, 200], [0, -190, 48, 250], [48, -210, 32, 300], [-44, -220, 32, 300]];

/** 물약을 열면 책이 튀어나오는 장면. 누르면 건너뛴다 */
export function Opening({ slug, cover, group, done }: { slug: string; cover: string; group: GroupKey; done: () => void }) {
  const { width, height } = useWindowDimensions();
  const t = useRef(new Animated.Value(0)).current;
  const end = useRef(done);
  useEffect(() => {
    const pop = setTimeout(thud, 800 * FAST); // 마개가 튀는 순간
    const go = Animated.timing(t, { toValue: MS, duration: MS * FAST, easing: linear, useNativeDriver: true });
    go.start(({ finished }) => finished && end.current());
    return () => {
      clearTimeout(pop);
      go.stop();
    };
  }, [t]);

  const { base, light } = groups[group];
  const at = (times: number[], values: number[]) => t.interpolate({ inputRange: times, outputRange: values, extrapolate: "clamp" });
  const x = width / 2;
  const y = height * 0.55;
  return (
    <Pressable accessibilityLabel="장면 건너뛰기" onPress={done} style={{ position: "absolute", top: 0, right: 0, bottom: 0, left: 0 }}>
      <Animated.View style={{ flex: 1, overflow: "hidden", backgroundColor: "#191430", opacity: at([3000, MS], [1, 0]) }}>
        {[[220, 0.3], [150, 0.4], [90, 1]].map(([r, opacity]) => <View key={r} style={{ position: "absolute", left: x - r, top: y - r, width: r * 2, height: r * 2, borderRadius: r, backgroundColor: base, opacity }} />)}
        <Animated.View style={{ position: "absolute", left: x - 66, top: y - 72, opacity: at([800, 801], [1, 0]), transform: [{ rotate: t.interpolate({ inputRange: [0, 200, 360, 520, 680, 800], outputRange: ["0deg", "-7deg", "7deg", "-7deg", "7deg", "0deg"], extrapolate: "clamp" }) }] }}>
          <Pic name={`potion-${slug}`} w={132} h={144} />
        </Animated.View>
        <Animated.View style={{ position: "absolute", left: x - 66, top: y - 72, opacity: at([800, 801], [0, 1]) }}>
          <Pic name={`open-${slug}`} w={132} h={144} />
        </Animated.View>
        {slug !== "from-tomorrow" && ( // 이 병에는 마개가 없다
          <Animated.View
            style={{
              position: "absolute", left: x - 13, top: y - 72, width: 26, height: 20, backgroundColor: "#b9794f", borderWidth: 3, borderColor: INK,
              opacity: at([799, 800, 1400, 2000], [0, 1, 1, 0]),
              transform: [{ translateX: at([800, 1400, 2000], [0, 70, 120]) }, { translateY: at([800, 1400, 2000], [0, -170, -20]) }, { rotate: t.interpolate({ inputRange: [800, 2000], outputRange: ["0deg", "400deg"], extrapolate: "clamp" }) }],
            }}
          />
        )}
        {SMOKE.map(([dx, dy, size, late], i) => {
          const from = 800 + late;
          return (
            <Animated.View
              key={i}
              style={{
                position: "absolute", left: x - 20, top: y - 80, width: size, height: size, backgroundColor: light,
                opacity: at([from - 1, from, from + 780, from + 1300], [0, 1, 0.9, 0]),
                transform: [{ translateX: at([from, from + 1300], [0, dx]) }, { translateY: at([from, from + 1300], [0, dy]) }, { scale: at([from, from + 1300], [0.3, 1.2]) }],
              }}
            />
          );
        })}
        <Animated.View
          style={{
            position: "absolute", left: x - 86, top: y - 106,
            opacity: at([1149, 1150], [0, 1]),
            transform: [{ translateY: at([1150, 1755, 2030], [0, -190, -120]) }, { scale: at([1150, 1755, 2030], [0.2, 1, 1.15]) }],
          }}
        >
          <Pic name={`book-${cover}`} w={172} h={212} />
        </Animated.View>
      </Animated.View>
    </Pressable>
  );
}
