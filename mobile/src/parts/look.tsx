import { useEffect, useState, type ReactNode } from "react";
import { AccessibilityInfo, Easing, Image, Pressable, Text, View, type StyleProp, type TextProps, type TextStyle, type ViewStyle } from "react-native";
import * as Haptics from "expo-haptics";
import { images } from "@/made/images";

export const INK = "#17203a";
export const PAPER = "#f0f4ea";
export const DOT = "Galmuri";

/** 도트 그림에 맞춰 움직임도 계단처럼 끊는다 */
export const steps = (count: number) => (t: number) => (t >= 1 ? 1 : Math.floor(t * count) / count);
export const linear = Easing.linear;

const quiet = () => {}; // 진동이 없는 기기에서는 그냥 넘어간다
export const tap = () => void Haptics.selectionAsync().catch(quiet);
export const thud = () => void Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Medium).catch(quiet);
export const cheer = () => void Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success).catch(quiet);

/** 기기에서 움직임 줄이기를 켰는지 */
export function useStill() {
  const [still, setStill] = useState(false);
  useEffect(() => {
    AccessibilityInfo.isReduceMotionEnabled().then(setStill);
    const watch = AccessibilityInfo.addEventListener("reduceMotionChanged", setStill);
    return () => watch.remove();
  }, []);
  return still;
}

/** 한글이 낱말 중간에서 끊기지 않는 글 */
export function Words(props: TextProps) {
  return <Text lineBreakStrategyIOS="hangul-word" {...props} />;
}

export function Dot({ style, ...rest }: TextProps) {
  return <Words maxFontSizeMultiplier={1.2} {...rest} style={[{ fontFamily: DOT, color: "#fff" }, style]} />;
}

export function Pic({ name, w, h, style }: { name: string; w: number; h: number; style?: StyleProp<ViewStyle> }) {
  return (
    <View style={[{ width: w, height: h }, style]} pointerEvents="none">
      <Image source={images[name]} style={{ width: w, height: h }} fadeDuration={0} />
    </View>
  );
}

/** 여러 칸이 접혀 있는 그림에서 한 칸만 보여 준다 */
export function Sprite({ name, cell, cells, across, w, h, style }: { name: string; cell: number; cells: number; across: number; w: number; h: number; style?: StyleProp<ViewStyle> }) {
  return (
    <View style={[{ width: w, height: h, overflow: "hidden" }, style]} pointerEvents="none">
      <Image
        source={images[name]}
        fadeDuration={0}
        style={{ position: "absolute", left: -(cell % across) * w, top: -Math.floor(cell / across) * h, width: w * across, height: h * Math.ceil(cells / across) }}
      />
    </View>
  );
}

/** 모서리가 한 칸씩 빠진 도트 테두리 */
export function Box({ children, style, line = 4, color = PAPER }: { children?: ReactNode; style?: StyleProp<ViewStyle>; line?: number; color?: string }) {
  const edge = { position: "absolute", backgroundColor: INK } as const;
  return (
    <View style={[{ backgroundColor: color, margin: line }, style]}>
      <View style={[edge, { left: 0, right: 0, top: -line, height: line }]} />
      <View style={[edge, { left: 0, right: 0, bottom: -line, height: line }]} />
      <View style={[edge, { top: 0, bottom: 0, left: -line, width: line }]} />
      <View style={[edge, { top: 0, bottom: 0, right: -line, width: line }]} />
      {children}
    </View>
  );
}

const small: TextStyle = { fontSize: 16, fontWeight: "600", textAlign: "center" };

export function Button({ label, onPress, kind = "main", style }: { label: string; onPress: () => void; kind?: "main" | "line" | "paper"; style?: StyleProp<ViewStyle> }) {
  const press = () => {
    tap();
    onPress();
  };
  if (kind === "main")
    return (
      <Pressable accessibilityRole="button" onPress={press} style={style}>
        {({ pressed }) => (
          <Box color={pressed ? "#ffdc84" : "#f6c453"} style={{ minHeight: 52, justifyContent: "center", paddingHorizontal: 12, transform: [{ translateY: pressed ? 3 : 0 }] }}>
            <Dot style={{ fontSize: 24, lineHeight: 32, color: INK, textAlign: "center" }}>{label}</Dot>
          </Box>
        )}
      </Pressable>
    );
  const light = kind === "line";
  return (
    <Pressable
      accessibilityRole="button"
      onPress={press}
      style={({ pressed }) => [
        { minHeight: 48, justifyContent: "center", paddingHorizontal: 10, borderWidth: 2, borderColor: light ? "#fff" : INK, backgroundColor: light ? undefined : "#fff", opacity: pressed ? 0.6 : 1 },
        style,
      ]}
    >
      <Words style={[small, { color: light ? "#fff" : INK }]}>{label}</Words>
    </Pressable>
  );
}
