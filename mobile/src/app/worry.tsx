import AsyncStorage from "@react-native-async-storage/async-storage";
import { useRouter } from "expo-router";
import { openBrowserAsync } from "expo-web-browser";
import { useCallback, useEffect, useRef, useState, type ReactNode } from "react";
import { AccessibilityInfo, Image, Keyboard, KeyboardAvoidingView, Linking, Platform, Pressable, ScrollView, TextInput, useWindowDimensions, View } from "react-native";
import { useSafeAreaInsets } from "react-native-safe-area-context";
import { ABOUT, prescribe, type Answer, type Result, type Rx } from "@/lib/api";
import { groups, risk, type GroupKey } from "@/lib/cabinet";
import { readAge, type Age } from "@/lib/age";
import { hasRisk } from "@/lib/risk";
import { images } from "@/made/images";
import { AgeAsk } from "@/parts/AgeAsk";
import { Brew } from "@/parts/Brew";
import { AegiCat, KkamiCat, type Kkami } from "@/parts/cats";
import { Box, Button, Dot, INK, Pic, tap, Words } from "@/parts/look";

const MIN_MS = 3000; // 답이 빨리 와도 물약 끓이는 모습은 보여 준다
const AGREED = "ai-consent-1"; // 보내는 곳이나 내용이 바뀌면 번호를 올려 다시 묻는다
const SHORT = "조금만 더 자세히 적어 주세요. 10자부터 500자까지 쓸 수 있어요.";
const SORRY = {
  short: SHORT,
  limit: "오늘 받을 수 있는 처방이 끝났어요. 내일 다시 오거나 물약 찬장에서 골라 보세요.",
  error: "처방을 만들지 못했어요. 쓴 글은 그대로 있으니 잠시 뒤 다시 눌러 주세요.",
  offline: "인터넷 연결이 불안정해요. 쓴 글은 그대로 있으니 다시 눌러 주세요.",
};
const CHOICES: [GroupKey, string, string][] = [
  ["warmth", "위로와 공감", "내 마음을 알아주는 이야기"],
  ["wisdom", "이유를 알고 싶어요", "왜 이런지 이해하고 싶은 마음"],
  ["adventure", "새로운 시야", "다른 세상을 보며 환기하기"],
  ["courage", "바꿀 방법", "당장 해볼 수 있는 행동"],
];
const HELLO = {
  write: ["요즘 어떤\n마음이냥?", "천천히 적어도 괜찮다냥"],
  age: ["잠깐,\n궁금하다냥", "한 번만 물어본다냥"],
  young: ["조금만 더\n크면 만나자냥", "물약은 지금도 고를 수 있다냥"],
  agree: ["잠깐,\n확인해 달라냥", "처음 한 번만 물어본다냥"],
  ask: ["지금 뭐가\n더 필요하냥?", "딱 하나만 골라 봐라냥"],
};

export default function Worry() {
  const router = useRouter();
  const [phase, setPhase] = useState<keyof typeof HELLO | "brew">("write");
  const [text, setText] = useState("");
  const [message, setMessage] = useState("");
  const [rx, setRx] = useState<Rx | null>(null);
  const agreed = useRef(false);
  const here = useRef(true);
  useEffect(() => {
    here.current = true;
    AsyncStorage.getItem(AGREED).then((value) => value && (agreed.current = true)).catch(() => {}); // 못 읽으면 한 번 더 묻는다
    return () => {
      here.current = false;
    };
  }, []);

  function back(why: keyof typeof SORRY) {
    setMessage(SORRY[why]);
    AccessibilityInfo.announceForAccessibility(SORRY[why]);
    setPhase("write");
  }

  async function send(answer: Answer) {
    setPhase("brew");
    const [result] = await Promise.all([prescribe(text.trim(), answer), new Promise((resolve) => setTimeout(resolve, MIN_MS))]) as [Result, unknown];
    if (result.status === "crisis") return router.replace("/help"); // 그사이 다른 화면으로 갔어도 안내는 보여 준다
    if (!here.current) return;
    if (result.status === "ready") setRx(result.rx);
    else if (result.status === "ask") setPhase("ask");
    else back(result.status);
  }

  /** 나이를 확인한 뒤 AI로 보내도 되는지 묻는다 */
  function next(age: Age) {
    if (age !== "adult") return setPhase("young");
    if (!agreed.current) return setPhase("agree");
    send("");
  }

  async function submit() {
    Keyboard.dismiss();
    setMessage("");
    if (hasRisk(risk, text)) return router.replace("/help"); // 인터넷이 끊겨도, 보내기에 동의하지 않아도 안내는 나온다
    if (text.trim().length < 10) return back("short");
    const age = await readAge();
    if (age) next(age);
    else setPhase("age");
  }

  function agree() {
    agreed.current = true;
    AsyncStorage.setItem(AGREED, "1").catch(() => {});
    send("");
  }

  if (phase === "brew")
    return (
      <Brew
        hello="이야기를 솥에 넣는 중이다냥"
        base="내 이야기"
        plain="내 이야기로 끓인 오늘의 물약"
        potion={rx && { slug: rx.potion, liquid: groups[rx.group].liquid }}
        drink={() => rx && router.replace({ pathname: "/p/[id]", params: { id: rx.id, fresh: "1" } })}
      />
    );
  return (
    <Desk key={phase} phase={phase}>
      {phase === "write" && <Letter text={text} setText={setText} message={message} submit={submit} />}
      {phase === "age" && (
        <Panel>
          <AgeAsk done={next} />
          <Button kind="line" label="돌아가기" onPress={() => setPhase("write")} style={{ marginHorizontal: 4 }} />
        </Panel>
      )}
      {phase === "young" && (
        <Panel>
          <Box style={{ padding: 18, gap: 12 }}>
            <Words accessibilityRole="header" style={{ fontSize: 19, lineHeight: 28, fontWeight: "700", color: INK }}>고민 쓰기는 만 18세부터 쓸 수 있어요.</Words>
            <Words style={{ fontSize: 16, lineHeight: 26, color: INK }}>글을 읽는 AI를 18세 미만에게는 쓸 수 없어서예요. 쓴 글은 보내지 않았고 저장하지도 않았어요.</Words>
            <Words style={{ fontSize: 16, lineHeight: 26, color: INK }}>
              누군가와 이야기하고 싶다면 청소년상담 <Words accessibilityRole="link" onPress={() => void Linking.openURL("sms:1388").catch(() => {})} style={{ fontWeight: "700", color: "#1c5d75", textDecorationLine: "underline" }}>1388</Words>에 언제든 문자를 보낼 수 있어요. 휴대폰으로 전화할 때는 지역번호와 1388을 누르면 돼요.
            </Words>
          </Box>
          <Button label="물약 찬장에서 고르기" onPress={() => router.dismissTo("/")} />
        </Panel>
      )}
      {phase === "agree" && (
        <Panel>
          <Box style={{ padding: 18, gap: 12 }}>
            <Words accessibilityRole="header" style={{ fontSize: 19, lineHeight: 28, fontWeight: "700", color: INK }}>쓴 글을 Google AI로 보내도 될까요?</Words>
            <Words style={{ fontSize: 16, lineHeight: 26, color: INK }}>글에 맞는 책을 고르려고 책 처방전 서버를 거쳐 Google의 Gemini API(해외 서버)로 보내요. 쓴 글은 우리 서버에 저장하지 않고, 짧은 요약과 처방받은 책만 1년 동안 보관해요.</Words>
            <Words style={{ fontSize: 16, lineHeight: 26, color: INK }}>이름이나 연락처처럼 누구인지 알 수 있는 내용은 적지 마세요.</Words>
            <Words accessibilityRole="link" onPress={() => void openBrowserAsync(`${ABOUT}#privacy`).catch(() => {})} style={{ fontSize: 15, lineHeight: 30, color: "#1c5d75", textDecorationLine: "underline" }}>개인정보 안내 보기</Words>
          </Box>
          <Button label="동의하고 처방 받기" onPress={agree} />
          <Button kind="line" label="보내지 않고 돌아가기" onPress={() => setPhase("write")} style={{ marginHorizontal: 4 }} />
        </Panel>
      )}
      {phase === "ask" && (
        <Panel>
          {CHOICES.map(([group, title, more]) => (
            <Pressable
              key={group}
              accessibilityRole="button"
              onPress={() => {
                tap();
                send(group);
              }}
            >
              {({ pressed }) => (
                <Box color={pressed ? "#ffe7a8" : "#fff6de"} style={{ flexDirection: "row", alignItems: "center", gap: 14, paddingHorizontal: 14, minHeight: 72 }}>
                  <Pic name={`flag-${group}`} w={48} h={60} />
                  <View style={{ flex: 1 }}>
                    <Dot style={{ fontSize: 20, lineHeight: 28, color: INK }}>{title}</Dot>
                    <Words style={{ fontSize: 15, lineHeight: 22, color: "#46516b" }}>{more}</Words>
                  </View>
                </Box>
              )}
            </Pressable>
          ))}
          <Button kind="line" label="건너뛰고 바로 처방 받기" onPress={() => send("skip")} style={{ marginHorizontal: 4 }} />
        </Panel>
      )}
    </Desk>
  );
}

/** 까미가 솥 옆에서 기다리는 책상. 고민을 쓰는 동안 애기는 잔다 */
function Desk({ phase, children }: { phase: keyof typeof HELLO; children: ReactNode }) {
  const inset = useSafeAreaInsets();
  const { width } = useWindowDimensions();
  const z = Math.min(width, 480) / 390;
  const kkami = useRef<Kkami>(null);
  const [title, hum] = HELLO[phase];
  const [words, setWords] = useState(hum);
  const quiet = useRef<ReturnType<typeof setTimeout>>(undefined);
  const say = useCallback((line: string) => {
    setWords(line);
    clearTimeout(quiet.current);
    quiet.current = setTimeout(() => setWords(hum), 4200);
  }, [hum]);
  useEffect(() => () => clearTimeout(quiet.current), []);

  return (
    <KeyboardAvoidingView behavior="padding" style={{ flex: 1, backgroundColor: "#4b2736" }}>
      <Image source={images["tile-warmth"]} resizeMode="repeat" style={{ position: "absolute", width: "100%", height: "100%" }} />
      <View style={{ height: inset.top, backgroundColor: "#231b3d" }} />
      <View style={{ backgroundColor: "#231b3d", borderBottomWidth: 3, borderColor: INK }} onTouchStart={Keyboard.dismiss}>
        <View style={{ width: 390 * z, height: 177 * z, alignSelf: "center", overflow: "hidden" }}>
          <Pic name="cabinet" w={390 * z} h={471 * z} style={{ position: "absolute" }} />
          <KkamiCat ref={kkami} sheet="cabinet" x={24 * z} y={0} w={144 * z} h={126 * z} say={say} />
          <View style={{ position: "absolute", left: 174 * z, top: 28 * z, width: 204 * z }} pointerEvents="none">
            <Dot accessibilityRole="header" style={{ fontSize: 24 * z, lineHeight: 34 * z }}>{title}</Dot>
            <Words maxFontSizeMultiplier={1.2} style={{ marginTop: 2, fontSize: 15 * z, lineHeight: 22 * z, color: "#e4dcf7" }}>{words}</Words>
          </View>
          <AegiCat sheet="shelf" z={z} friend={kkami} sleepy />
        </View>
      </View>
      {children}
    </KeyboardAvoidingView>
  );
}

function Panel({ children }: { children: ReactNode }) {
  const inset = useSafeAreaInsets();
  return <ScrollView contentContainerStyle={{ width: "100%", maxWidth: 480, alignSelf: "center", padding: 16, paddingBottom: inset.bottom + 16, gap: 10 }}>{children}</ScrollView>;
}

function Letter({ text, setText, message, submit }: { text: string; setText: (text: string) => void; message: string; submit: () => void }) {
  const router = useRouter();
  const inset = useSafeAreaInsets();
  const [typing, setTyping] = useState(false); // 자판이 올라오면 편지와 단추만 남긴다
  useEffect(() => {
    const when = Platform.OS === "ios" ? "Will" : "Did";
    const show = Keyboard.addListener(`keyboard${when}Show`, () => setTyping(true));
    const hide = Keyboard.addListener(`keyboard${when}Hide`, () => setTyping(false));
    return () => {
      show.remove();
      hide.remove();
    };
  }, []);
  const small = { fontSize: 14, lineHeight: 21, color: "#f3e4ea" } as const;
  return (
    <View style={{ flex: 1, width: "100%", maxWidth: 480, alignSelf: "center", padding: 12, paddingBottom: typing ? 8 : inset.bottom + 8, gap: 8 }}>
      <Box color="#fff6de" style={{ flex: 1, maxHeight: 380, paddingHorizontal: 16, paddingTop: 12, paddingBottom: 8 }}>
        {!typing && (
          <>
            <Dot style={{ fontSize: 20, lineHeight: 28, color: "#8b2f4c" }}>까미 사서에게</Dot>
            <Words maxFontSizeMultiplier={1.4} style={{ fontSize: 15, lineHeight: 22, color: "#46516b" }}>고민이든, 채우고 싶은 마음이든 편하게 적어 주세요.</Words>
          </>
        )}
        <TextInput
          accessibilityLabel="까미 사서에게 쓰는 고민"
          value={text}
          onChangeText={setText}
          multiline
          maxLength={500}
          autoComplete="off"
          textAlignVertical="top"
          placeholder="예) 열심히 사는데 자꾸 텅 빈 느낌이 들어"
          placeholderTextColor="#75684f"
          maxFontSizeMultiplier={1.6}
          style={{ flex: 1, marginTop: 8, padding: 0, fontSize: 17, lineHeight: 27, color: INK }}
        />
        <Words maxFontSizeMultiplier={1.4} style={{ fontSize: 13, lineHeight: 20, textAlign: "right", color: "#75684f" }}>{text.length}/500</Words>
      </Box>
      {!!message && !typing && (
        <Box line={2} style={{ paddingVertical: 8, paddingHorizontal: 12 }}>
          <Words accessibilityRole="alert" style={{ fontSize: 15, lineHeight: 22, fontWeight: "600", color: "#8b2f4c" }}>{message}</Words>
        </Box>
      )}
      <Button label="처방 받기" onPress={submit} />
      {!typing && (
        <>
          <Words maxFontSizeMultiplier={1.4} style={[small, { paddingHorizontal: 4 }]}>만 18세부터, 하루 3번까지 받을 수 있어요. 쓴 글은 책을 고르려고 Google AI로 보내고, 저장하지 않아요. 이름이나 연락처는 적지 마세요.</Words>
          <Pressable accessibilityRole="button" onPress={() => router.dismissTo("/")} style={{ minHeight: 44, justifyContent: "center" }}>
            <Words style={[small, { textAlign: "center", textDecorationLine: "underline" }]}>물약 찬장에서 고르기</Words>
          </Pressable>
        </>
      )}
    </View>
  );
}
