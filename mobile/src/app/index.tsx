import { useFocusEffect, useRouter } from "expo-router";
import { useCallback, useRef, useState } from "react";
import { Pressable, useWindowDimensions, View } from "react-native";
import { useSafeAreaInsets } from "react-native-safe-area-context";
import { groups, symptoms, type Symptom } from "@/lib/cabinet";
import { draw } from "@/lib/shelf";
import { Bubble } from "@/parts/Bubbles";
import { AegiCat, KkamiCat, type Kkami } from "@/parts/cats";
import { Button, Dot, Pic, thud, Words } from "@/parts/look";

const ON_SHELF = 6;
const HELLO = "내 이야기 같은 물약은?";
const seen = new Set<Symptom>();

export default function Cabinet() {
  const router = useRouter();
  const inset = useSafeAreaInsets();
  const { width, height } = useWindowDimensions();
  const z = Math.min(width, 480) / 390;
  const left = height - inset.top - 471 * z; // 물약 아래로 남는 높이
  const roomy = left > 114 * z + inset.bottom + 148; // 작은 휴대폰에서는 책 칸을 뺀다
  const [jars, setJars] = useState(() => draw(symptoms, seen, ON_SHELF));
  const [words, setWords] = useState(HELLO);
  const [here, setHere] = useState(true);
  const quiet = useRef<ReturnType<typeof setTimeout>>(undefined);
  const kkami = useRef<Kkami>(null);

  const say = useCallback((text: string) => {
    setWords(text);
    clearTimeout(quiet.current);
    quiet.current = setTimeout(() => setWords(HELLO), 4200);
  }, []);
  // 다른 화면에 가 있는 동안은 고양이도 쉰다
  useFocusEffect(
    useCallback(() => {
      setHere(true);
      setWords(HELLO);
      return () => {
        clearTimeout(quiet.current);
        setHere(false);
      };
    }, []),
  );

  return (
    <View style={{ flex: 1, backgroundColor: "#191430" }} onTouchStart={(event) => kkami.current?.follow(event.nativeEvent.pageX)}>
      <View style={{ height: inset.top, backgroundColor: "#231b3d" }} />
      <View style={{ width: 390 * z, height: 471 * z, alignSelf: "center" }}>
        <Pic name="cabinet" w={390 * z} h={471 * z} style={{ position: "absolute" }} />
        {here && <KkamiCat ref={kkami} sheet="cabinet" x={24 * z} y={0} w={144 * z} h={126 * z} say={say} chat />}
        {here && [48, 96, 132].map((x, i) => <Bubble key={x} x={x * z} y={90 * z} size={9 * z} color="#7be06a" delay={i * 700} />)}
        <View style={{ position: "absolute", left: 174 * z, top: 28 * z, width: 204 * z }} pointerEvents="none">
          <Dot accessibilityRole="header" style={{ fontSize: 24 * z, lineHeight: 34 * z }}>{"어디가\n불편하냥?"}</Dot>
          <Words maxFontSizeMultiplier={1.2} style={{ marginTop: 2, fontSize: 15 * z, lineHeight: 22 * z, color: "#e4dcf7" }}>{words}</Words>
        </View>
        {jars.map((s, i) => (
          <Jar key={s.slug} s={s} z={z} x={(15 + (i % 3) * 120) * z} y={(177 + Math.floor(i / 3) * 144) * z} order={i} moving={here}
            onPress={() => {
              thud();
              router.push({ pathname: "/brew/[slug]", params: { slug: s.slug } });
            }}
          />
        ))}
        {here && <AegiCat sheet="shelf" z={z} friend={kkami} />}
      </View>
      {roomy && <Pic name="shelf-books" w={390 * z} h={114 * z} style={{ alignSelf: "center" }} />}
      <View style={{ flex: 1, width: 390 * z, alignSelf: "center", overflow: "hidden", justifyContent: "center", gap: 10, paddingHorizontal: 28 * z, paddingBottom: inset.bottom }}>
        <Pic name="shelf-doors" w={390 * z} h={390 * z} style={{ position: "absolute", left: 0, top: 0 }} />
        <Button label="내 고민 직접 쓰기" onPress={() => router.push("/worry")} />
        <View style={{ flexDirection: "row", gap: 10 }}>
          <Button kind="paper" label="다른 물약 보기" onPress={() => setJars(draw(symptoms, seen, ON_SHELF))} style={{ flex: 1 }} />
          <Button kind="paper" label="약봉투와 서재" onPress={() => router.push("/my")} style={{ flex: 1 }} />
        </View>
      </View>
    </View>
  );
}

function Jar({ s, z, x, y, order, moving, onPress }: { s: Symptom; z: number; x: number; y: number; order: number; moving: boolean; onPress: () => void }) {
  const { base, light } = groups[s.group];
  return (
    <Pressable accessibilityRole="button" accessibilityLabel={`${s.name} 물약`} onPress={onPress} style={{ position: "absolute", left: x, top: y, width: 120 * z, height: 144 * z }}>
      {({ pressed }) => (
        <>
          {[[54, 0.1], [39, 0.1], [24, 0.12]].map(([r, opacity]) => (
            <View key={r} style={{ position: "absolute", left: (60 - r) * z, top: (58 - r) * z, width: r * 2 * z, height: r * 2 * z, borderRadius: r * z, backgroundColor: base, opacity }} />
          ))}
          <View style={{ position: "absolute", left: 16 * z, top: pressed ? -6 * z : 0 }}>
            <Pic name={`potion-${s.slug}`} w={88 * z} h={96 * z} />
            {moving && <Bubble x={30 * z} y={84 * z} size={3 * z} color={light} rise={36 * z} ms={3000} delay={(order * 700) % 3000} />}
            {moving && <Bubble x={56 * z} y={82 * z} size={6 * z} color={light} rise={36 * z} ms={3000} delay={(order * 1100 + 1400) % 3000} />}
          </View>
          <View style={{ position: "absolute", left: 4 * z, top: 102 * z, width: 112 * z, height: 36 * z, backgroundColor: "#f3dfb4", borderWidth: 3 * z, borderColor: "#17203a", justifyContent: "center", paddingHorizontal: 2 }}>
            <Words maxFontSizeMultiplier={1.1} numberOfLines={2} adjustsFontSizeToFit style={{ fontSize: 13 * z, lineHeight: 15 * z, fontWeight: "700", letterSpacing: -0.3, textAlign: "center", color: "#17203a" }}>{s.name}</Words>
          </View>
        </>
      )}
    </Pressable>
  );
}
