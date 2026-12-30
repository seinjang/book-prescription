import { Redirect, useLocalSearchParams, useRouter } from "expo-router";
import { useCallback, useEffect, useRef, useState } from "react";
import { Animated, Pressable, useWindowDimensions, View } from "react-native";
import { useSafeAreaInsets } from "react-native-safe-area-context";
import { booksOf, findSymptom, groups, type Symptom } from "@/lib/cabinet";
import { INGREDIENTS } from "@/lib/ingredients";
import { shuffle } from "@/lib/shelf";
import { Bubble } from "@/parts/Bubbles";
import { AegiCat, KkamiCat, type Kkami } from "@/parts/cats";
import { Box, Button, cheer, Dot, INK, Pic, steps, thud, useStill, Words } from "@/parts/look";

const COLORS = ["#f49aa8", "#c0a8f8", "#96e4ee", "#ffdf8a", "#7be06a"];
const BREW_MS = 5000;
const MAX_MS = 12000; // 재료를 계속 넣어도 이때는 완성한다
const TRAY = 214; // 재료 칸이 차지하는 높이
const FROM = [-137, -46, 46, 137]; // 재료 칸에서 솥까지의 가로 거리

export default function Page() {
  const { slug } = useLocalSearchParams<{ slug: string }>();
  const symptom = findSymptom(slug);
  return symptom ? <Brew symptom={symptom} /> : <Redirect href="/" />;
}

/** 보이거나 이미 넣은 재료를 빼고 고른다. 다 넣었으면 넣었던 재료도 다시 나온다 */
function pick(count: number, shown: number[], added: number[]) {
  const ids = INGREDIENTS.map((_, i) => i).filter((i) => !shown.includes(i));
  const fresh = ids.filter((i) => !added.includes(i));
  return shuffle(fresh.length >= count ? fresh : ids).slice(0, count);
}

function Brew({ symptom }: { symptom: Symptom }) {
  const router = useRouter();
  const still = useStill();
  const inset = useSafeAreaInsets();
  const { width, height } = useWindowDimensions();
  const room = height - inset.top - inset.bottom - TRAY;
  const z = Math.max(width / 590, Math.min(room / 590, width / 390));
  const g = groups[symptom.group];

  const [slots, setSlots] = useState(() => pick(4, [], []));
  const [added, setAdded] = useState<number[]>([]);
  const [liquid, setLiquid] = useState(4);
  const [words, setWords] = useState("고른 물약을 데우는 중이다냥");
  const [done, setDone] = useState(false);
  const [flame, setFlame] = useState(0);
  const [flying, setFlying] = useState<number | null>(null);
  const kkami = useRef<Kkami>(null);
  const me = useRef({ hold: 0, done: false, started: Date.now(), timers: [] as ReturnType<typeof setTimeout>[] }).current;
  const fly = useRef(new Animated.Value(0)).current;
  const from = useRef(0);
  const stir = useRef(new Animated.Value(0)).current;
  const rise = useRef(new Animated.Value(0)).current;

  const later = useCallback((ms: number, run: () => void) => void me.timers.push(setTimeout(run, ms)), [me]);
  // 재료에 반응하는 동안은 다른 말을 하지 않는다
  const say = useCallback((text: string) => {
    if (!me.done && Date.now() >= me.hold) setWords(text);
  }, [me]);
  const shout = useCallback((text: string) => {
    me.hold = 0;
    say(text);
    me.hold = Date.now() + 2600;
  }, [me, say]);

  useEffect(() => {
    const finish = () => {
      const now = Date.now();
      if (now < me.hold && now - me.started < MAX_MS) return later(me.hold - now, finish);
      me.done = true;
      setDone(true);
      setLiquid(g.liquid);
      setFlying(null);
      setWords("다 됐다냥! 쭉 마셔 봐라냥");
      cheer();
      kkami.current?.dance();
      Animated.timing(rise, { toValue: 1, duration: 900, easing: steps(10), useNativeDriver: true }).start();
    };
    me.started = Date.now();
    later(1800, () => say("재료를 넣으면 더 맛있다냥"));
    later(3400, () => say("오, 색이 변한다냥...!"));
    later(9000, () => say("조금만 더 끓이면 된다냥"));
    [1, 2, 3, 0].forEach((color, i) => later(3400 + i * 400, () => !me.done && Date.now() >= me.hold && setLiquid(color)));
    later(BREW_MS, finish);
    return () => {
      me.timers.forEach(clearTimeout);
      me.timers = [];
    };
  }, [g.liquid, later, me, rise, say]);

  useEffect(() => {
    if (still) return;
    const flick = setInterval(() => setFlame((n) => 1 - n), 250);
    const loop = Animated.loop(Animated.timing(stir, { toValue: 1, duration: 1600, easing: steps(12), useNativeDriver: true }));
    loop.start();
    return () => {
      clearInterval(flick);
      loop.stop();
    };
  }, [still, stir]);

  function toss(place: number) {
    const id = slots[place];
    const [, color, reaction, mood] = INGREDIENTS[id];
    thud();
    shout(reaction);
    const all = added.includes(id) ? added : [...added, id];
    setAdded(all);
    setSlots((now) => now.map((old, i) => (i === place ? pick(1, now, all)[0] : old)));
    from.current = FROM[place] * (width / 390);
    setFlying(id);
    fly.setValue(0);
    Animated.timing(fly, { toValue: 1, duration: still ? 1 : 700, easing: steps(16), useNativeDriver: true }).start(({ finished }) => finished && setFlying(null));
    kkami.current?.look("down", 620);
    later(620, () => {
      if (me.done) return;
      setLiquid(color);
      kkami.current?.look(mood, 2400);
    });
  }

  function drink() {
    const books = booksOf(symptom.slug);
    const book = books[Math.floor(Math.random() * books.length)]; // 같은 물약이라도 마실 때마다 다른 책이 나온다
    // 뒤로 가면 조제 화면이 아니라 약장으로 돌아간다
    router.replace({ pathname: "/rx/[slug]", params: { slug: symptom.slug, book: book.isbn, fresh: done ? "1" : "" } });
  }

  const at = (x: number, y: number) => ({ position: "absolute" as const, left: x * z, top: y * z });
  const names = added.slice(0, 3).map((id) => INGREDIENTS[id][0]).join(", ");
  const recipe = added.length ? `고른 물약에 ${names}${added.length > 3 ? ` 외 ${added.length - 3}가지` : ""} 추가` : "딱 맞게 데운 오늘의 물약";

  return (
    <View style={{ flex: 1, backgroundColor: "#191430" }} onTouchStart={(event) => kkami.current?.follow(event.nativeEvent.pageX)}>
      <View style={{ height: inset.top, backgroundColor: "#231b3d" }} />
      <View style={{ height: 590 * z, overflow: "hidden" }}>
        <View style={{ width: 390 * z, height: 590 * z, alignSelf: "center" }}>
          <Pic name="brew-scene" w={590 * z} h={590 * z} style={at(-100, 0)} />
          <KkamiCat ref={kkami} sheet="brew" x={90 * z} y={175 * z} w={240 * z} h={210 * z} say={shout} />
          <Pic name={`brew-liq${liquid}`} w={270 * z} h={60 * z} style={at(60, 340)} />
          <Pic name={`brew-fire${flame}`} w={170 * z} h={70 * z} style={at(110, 495)} />
          {[[96, 9, 0], [138, 6, 500], [190, 12, 1100], [236, 6, 1600], [290, 9, 800]].map(([x, size, delay]) => (
            <Bubble key={x} x={x * z} y={355 * z} size={size * z} color={COLORS[liquid]} rise={60 * z} delay={delay} />
          ))}
          {!done && (
            <Animated.View
              pointerEvents="none"
              style={[at(265, 190), {
                transform: [
                  { translateX: stir.interpolate({ inputRange: [0, 0.25, 0.5, 0.75, 1], outputRange: [0, 20 * z, 40 * z, 20 * z, 0] }) },
                  { translateY: stir.interpolate({ inputRange: [0, 0.25, 0.5, 0.75, 1], outputRange: [0, 6 * z, 0, -5 * z, 0] }) },
                ],
              }]}
            >
              <Pic name="brew-ladle" w={45 * z} h={190 * z} />
            </Animated.View>
          )}
          {flying !== null && (
            <Animated.View
              pointerEvents="none"
              style={[at(171, 330), {
                opacity: fly.interpolate({ inputRange: [0, 0.9, 1], outputRange: [1, 1, 0] }),
                transform: [
                  { translateX: fly.interpolate({ inputRange: [0, 0.55, 0.9, 1], outputRange: [from.current, from.current / 2, 0, 0] }) },
                  { translateY: fly.interpolate({ inputRange: [0, 0.55, 0.9, 1], outputRange: [350 * z, -90 * z, 0, 14 * z] }) },
                ],
              }]}
            >
              <Pic name={`ing${flying}`} w={48 * z} h={48 * z} />
            </Animated.View>
          )}
          {done && (
            <Animated.View pointerEvents="none" style={[at(250, 212), { opacity: rise, transform: [{ translateY: rise.interpolate({ inputRange: [0, 1], outputRange: [130 * z, 0] }) }] }]}>
              <Pic name={`potion-${symptom.slug}`} w={132 * z} h={144 * z} />
            </Animated.View>
          )}
          {done && [[244, 222, 0], [376, 250, 300], [262, 326, 600], [362, 206, 800]].map(([x, y, delay]) => <Bubble key={x} x={x * z} y={y * z} size={8 * z} color="#ffe7a8" rise={0} ms={1000} delay={delay} />)}
          <AegiCat sheet="floor" z={z} friend={kkami} />
          <Box style={{ ...at(20, 24), width: 342 * z, minHeight: 104 * z, padding: 12 * z, justifyContent: "center" }}>
            <Dot accessibilityLiveRegion="polite" style={{ fontSize: 24 * z, lineHeight: 35 * z, color: INK, textAlign: "center" }}>{words}</Dot>
          </Box>
        </View>
      </View>
      <View style={{ flex: 1, borderTopWidth: 4, borderColor: INK, paddingTop: 12, paddingHorizontal: 16, paddingBottom: inset.bottom + 6 }}>
        {done ? (
          <View style={{ flex: 1, justifyContent: "center", gap: 14 }}>
            <Words style={{ color: "#d5cbee", fontSize: 16, lineHeight: 24, textAlign: "center" }}>{recipe}</Words>
            <Button label="물약 마시기" onPress={drink} />
          </View>
        ) : (
          <>
            <Words maxFontSizeMultiplier={1.2} style={{ color: "#fff", fontSize: 15, fontWeight: "600", lineHeight: 22 }}>재미로 재료를 넣어 보세요. 처방은 그대로예요.</Words>
            <View style={{ flexDirection: "row", gap: 8, marginTop: 8 }}>
              {slots.map((id, place) => (
                <Pressable
                  key={place}
                  accessibilityRole="button"
                  accessibilityLabel={`${INGREDIENTS[id][0]} 넣기`}
                  onPress={() => toss(place)}
                  style={{ flex: 1, height: 92, alignItems: "center", justifyContent: "center", gap: 4, backgroundColor: "#2f2553", borderBottomWidth: 5, borderColor: "#94604a" }}
                >
                  {({ pressed }) => (
                    <>
                      <Pic name={`ing${id}`} w={48} h={48} style={{ transform: [{ translateY: pressed ? -4 : 0 }] }} />
                      <Words maxFontSizeMultiplier={1.1} numberOfLines={1} adjustsFontSizeToFit style={{ color: "#fff", fontSize: 14, fontWeight: "500", paddingHorizontal: 2 }}>{INGREDIENTS[id][0]}</Words>
                    </>
                  )}
                </Pressable>
              ))}
            </View>
            <Pressable accessibilityRole="button" onPress={drink} style={{ height: 44, justifyContent: "center" }}>
              <Words style={{ color: "#d5cbee", fontSize: 14, textAlign: "center", textDecorationLine: "underline" }}>기다리지 않고 바로 마시기</Words>
            </Pressable>
          </>
        )}
      </View>
    </View>
  );
}
