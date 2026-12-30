import { useEffect, useRef } from "react";
import { Animated } from "react-native";
import { linear, steps } from "./look";

/** 되풀이해 떠오르는 방울 하나 */
export function Bubble({ x, y, size, color, rise = 60, ms = 2000, delay = 0 }: { x: number; y: number; size: number; color: string; rise?: number; ms?: number; delay?: number }) {
  const t = useRef(new Animated.Value(0)).current;
  useEffect(() => {
    let loop: Animated.CompositeAnimation | undefined;
    const wait = setTimeout(() => {
      loop = Animated.loop(Animated.timing(t, { toValue: 1, duration: ms, easing: steps(12), useNativeDriver: true }));
      loop.start();
    }, delay);
    return () => {
      clearTimeout(wait);
      loop?.stop();
    };
  }, [t, ms, delay]);
  return (
    <Animated.View
      pointerEvents="none"
      style={{
        position: "absolute", left: x, top: y, width: size, height: size, backgroundColor: color,
        opacity: t.interpolate({ inputRange: [0, 0.15, 0.8, 1], outputRange: [0, 1, 1, 0] }),
        transform: [{ translateY: t.interpolate({ inputRange: [0, 1], outputRange: [0, -rise] }) }],
      }}
    />
  );
}

/** 쓰다듬을 때 떠오르는 하트. 다 떠오르면 done을 부른다 */
export function Heart({ x, y, size, done }: { x: number; y: number; size: number; done: () => void }) {
  const t = useRef(new Animated.Value(0)).current;
  useEffect(() => {
    const go = Animated.timing(t, { toValue: 1, duration: 1800, easing: linear, useNativeDriver: true });
    go.start(({ finished }) => finished && done());
    return () => go.stop();
    // done은 매번 새로 만들어지지만 처음 것만 있으면 된다
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  const bit = (left: number, top: number, width: number, height: number) => <Animated.View key={`${left}-${top}`} style={{ position: "absolute", left: left * size, top: top * size, width: width * size, height: height * size, backgroundColor: "#e8475f" }} />;
  return (
    <Animated.View
      pointerEvents="none"
      style={{
        position: "absolute", left: x, top: y, width: 5 * size, height: 5 * size,
        opacity: t.interpolate({ inputRange: [0, 0.7, 1], outputRange: [1, 1, 0] }),
        transform: [{ translateY: t.interpolate({ inputRange: [0, 1], outputRange: [0, -36] }) }],
      }}
    >
      {bit(1, 0, 1, 1)}
      {bit(3, 0, 1, 1)}
      {bit(0, 1, 5, 2)}
      {bit(1, 3, 3, 1)}
      {bit(2, 4, 1, 1)}
    </Animated.View>
  );
}
