import { forwardRef, useCallback, useEffect, useImperativeHandle, useRef, useState, type ComponentRef } from "react";
import { View } from "react-native";
import { Heart } from "./Bubbles";
import { Dot, Sprite, tap, thud, useStill } from "./look";

// 이름 순서가 그림의 칸 번호다. art/kitty.py의 POSES, CALM과 같다
const POSES = ["idle", "blink", "left", "right", "down", "listen", "nod", "happy", "rub", "sleep", "snore", "wow", "yawn", "sulk", "lick"] as const;
const CALM = ["idle", "blink", "look", "sleep", "breathe", "happy", "purr", "bite", "lick"] as const;
export type Pose = (typeof POSES)[number];
type Calm = (typeof CALM)[number];
type Step<P> = [P, number]; // 표정과 보여 줄 시간

const pick = <T,>(list: readonly T[]) => list[Math.floor(Math.random() * list.length)];

const HABITS: Step<Pose>[][] = [
  [["blink", 170]],
  [["blink", 170]],
  [["blink", 150], ["idle", 180], ["blink", 150]],
  [["left", 1700]],
  [["right", 1700]],
  [["left", 1200], ["right", 1400]],
  [["listen", 1900]],
  [["lick", 450], ["blink", 350], ["lick", 450], ["blink", 350], ["lick", 450]],
  [["yawn", 1700], ["blink", 300]],
];
const PURRS = ["거기, 거기다냥", "골골골골...", "더, 더 만져 달라냥", "사람이 제일 좋다냥", "손이 따뜻하다냥"];
const CHATS = ["왔냥? 기다렸다냥", "나는 까미다냥", "선반에 하얀 애는 애기다냥", "오늘 뭐 했냥? 궁금하다냥", "어디 가냥? 같이 가자냥", "심심했는데 잘 왔다냥", "저 물약은 내가 끓였다냥"];

/** 표정을 차례로 보여 주고, 끝나면 then을 부른다 */
function usePoses<P extends string>(first: P) {
  const [pose, setPose] = useState<P>(first);
  const timer = useRef<ReturnType<typeof setTimeout>>(undefined);
  const play = useCallback((list: Step<P>[], then: () => void) => {
    clearTimeout(timer.current);
    if (!list.length) return then();
    setPose(list[0][0]);
    timer.current = setTimeout(() => play(list.slice(1), then), list[0][1]);
  }, []);
  const wait = useCallback((ms: number, then: () => void) => {
    clearTimeout(timer.current);
    timer.current = setTimeout(then, ms);
  }, []);
  useEffect(() => () => clearTimeout(timer.current), []);
  return { pose, setPose, play, wait };
}

export type Kkami = { look: (pose: Pose, ms: number) => void; dance: () => void; follow: (pageX: number) => void; busy: () => boolean; say: (text: string) => void };
type KkamiProps = { sheet: "cabinet" | "brew"; w: number; h: number; x: number; y: number; say: (text: string) => void; chat?: boolean };

/** 까미. 수다쟁이고 사람을 졸졸 쫓아다닌다. 약장(chat)에서는 혼잣말을 하고 졸기도 한다 */
export const KkamiCat = forwardRef<Kkami, KkamiProps>(function KkamiCat({ sheet, w, h, x, y, say, chat }, ref) {
  const still = useStill();
  const { pose, setPose, play, wait } = usePoses<Pose>("idle");
  const [step, setStep] = useState(0);
  const [hearts, setHearts] = useState<{ id: number; x: number }[]>([]);
  const me = useRef({ strokes: 0, spoken: 0, awake: Date.now(), asleep: false, busy: false, rubbed: 0, left: 0 }).current;
  const box = useRef<ComponentRef<typeof View>>(null);

  const rest = useCallback(() => {
    me.busy = false;
    setPose("idle");
    if (still) return wait(1e9, () => {});
    const night = new Date().getHours() < 6;
    if (chat && Date.now() - me.spoken > 11000 && Math.random() < 0.4) {
      me.spoken = Date.now();
      say(pick(CHATS));
      return play([["listen", 2200]], rest);
    }
    if (chat && Date.now() - me.awake > (night ? 20000 : 45000)) {
      me.asleep = true;
      const breathe = () => play([["sleep", 1500], ["snore", 1500]], breathe);
      return play([["yawn", 1600]], breathe);
    }
    wait(2200 + Math.random() * 3000, () => play(pick(HABITS), rest));
  }, [chat, me, play, say, setPose, still, wait]);

  const react = useCallback(
    (list: Step<Pose>[]) => {
      me.busy = true;
      play(list, rest);
    },
    [me, play, rest],
  );
  const wake = () => {
    me.awake = Date.now();
    const was = me.asleep;
    me.asleep = false;
    return was;
  };

  useEffect(rest, [rest]);
  useEffect(() => {
    if (still) return;
    const swing = setInterval(() => setStep((n) => (n + 1) % 4), 650);
    return () => clearInterval(swing);
  }, [still]);

  function pet() {
    tap();
    if (wake()) {
      me.strokes = 0;
      me.spoken = Date.now();
      say("아, 안 잤다냥!");
      return react([["wow", 2600], ["blink", 200], ["idle", 600]]);
    }
    me.strokes += 1;
    if (!still) setHearts((all) => [...all.slice(-6), { id: Date.now() + Math.random(), x: (0.2 + Math.random() * 0.55) * w }]);
    if (me.strokes % 12 === 0) {
      me.spoken = Date.now();
      say("일은 언제 하냥... 더 하라냥");
      return react([["sulk", 4000], ["happy", 1200]]);
    }
    if (Date.now() - me.spoken > 2600) {
      me.spoken = Date.now();
      say(pick(PURRS));
    }
    react([["happy", 420], ["rub", 420], ["happy", 420], ["rub", 420], ["happy", 1500]]);
  }

  useImperativeHandle(ref, () => ({
    say,
    look: (next, ms) => (wake(), react([[next, ms]])),
    dance: () => react([1, 2, 3, 4].flatMap((): Step<Pose>[] => [["happy", 420], ["rub", 420]])),
    busy: () => me.busy || me.asleep,
    // 손이 닿은 곳을 쳐다본다
    follow: (pageX) => {
      if (wake()) return react([["wow", 2200], ["blink", 200]]);
      if (me.busy || still) return;
      const gap = pageX - me.left - w * 0.45;
      play([[Math.abs(gap) < 50 ? "down" : gap < 0 ? "left" : "right", 1700]], rest);
    },
  }));

  return (
    <View
      ref={box}
      onLayout={() => box.current?.measureInWindow((left) => (me.left = left))}
      accessible
      accessibilityRole="button"
      accessibilityLabel="고양이 사서 까미 쓰다듬기"
      accessibilityActions={[{ name: "activate" }]}
      onAccessibilityAction={pet}
      style={{ position: "absolute", left: x, top: y, width: w, height: h }}
      onStartShouldSetResponder={() => true}
      onResponderGrant={pet}
      // 문지르면 하트가 계속 나온다
      onResponderMove={() => {
        if (Date.now() - me.rubbed < 260) return;
        me.rubbed = Date.now();
        pet();
      }}
    >
      <Sprite name={`cat-${sheet}`} cell={POSES.indexOf(pose)} cells={15} across={4} w={w} h={h} style={{ position: "absolute" }} />
      <Sprite name={`tail-${sheet}`} cell={step} cells={4} across={2} w={w} h={h} style={{ position: "absolute" }} />
      {hearts.map((heart) => (
        <Heart key={heart.id} x={heart.x} y={h * 0.18} size={3} done={() => setHearts((all) => all.filter((other) => other.id !== heart.id))} />
      ))}
      {(pose === "sleep" || pose === "snore") && (
        <Dot style={{ position: "absolute", left: w * 0.78, top: h * 0.02, fontSize: pose === "sleep" ? 12 : 24 }}>Z</Dot>
      )}
    </View>
  );
});

const QUIET: Step<Calm>[][] = [
  [["blink", 200]],
  [["blink", 200]],
  [["look", 2200], ["blink", 200]],
  [["lick", 500], ["blink", 400], ["lick", 500]],
  [1, 2, 3, 4].flatMap((): Step<Calm>[] => [["sleep", 1500], ["breathe", 1500]]),
];

// 애기가 있는 자리: 누르는 곳 [x, y, 너비, 높이], 그림 [x, y, 너비, 높이]. 그림은 꼬리까지라 누르는 곳보다 크다
const SPOT = { shelf: [276, 117, 102, 60, 0, 0, 102, 138], floor: [268, 450, 120, 120, -40, -10, 170, 230] };

/** 애기. 얌전하고 말이 없다. 기분이 좋아지면 살짝 문다. z는 장면을 줄이거나 키운 비율 */
export function AegiCat({ sheet, z, friend, sleepy }: { sheet: keyof typeof SPOT; z: number; sleepy?: boolean; friend: React.RefObject<Kkami | null> }) {
  const still = useStill();
  const { pose, setPose, play, wait } = usePoses<Calm>("idle");
  const strokes = useRef(0);
  const [x, y, w, h, artX, artY, artW, artH] = SPOT[sheet].map((n) => n * z);

  const rest = useCallback(() => {
    setPose("idle");
    if (still) return wait(1e9, () => {});
    if (sleepy) return play([["sleep", 1500], ["breathe", 1500]], rest);
    // 둘이 한꺼번에 움직이면 정신없어서 까미가 쉴 때 움직인다
    wait(3000 + Math.random() * 4000, () => (friend.current?.busy() ? rest() : play(pick(QUIET), rest)));
  }, [friend, play, setPose, sleepy, still, wait]);
  useEffect(rest, [rest]);

  function pet() {
    strokes.current += 1;
    if (strokes.current % 5 === 0) {
      thud();
      friend.current?.say("애기는 좋으면 꼭 문다냥");
      return play([["bite", 2000], ["lick", 700], ["blink", 300], ["lick", 700], ["happy", 1600]], rest);
    }
    tap();
    if (strokes.current % 5 === 2) friend.current?.say("나도, 나도 만져 달라냥!");
    play([["happy", 700], ["purr", 700], ["happy", 700], ["purr", 700], ["happy", 1200]], rest);
  }

  return (
    <View
      accessible
      accessibilityRole="button"
      accessibilityLabel="고양이 조수 애기 쓰다듬기"
      accessibilityActions={[{ name: "activate" }]}
      onAccessibilityAction={pet}
      onStartShouldSetResponder={() => true}
      onResponderGrant={pet}
      style={{ position: "absolute", left: x, top: y, width: w, height: h }}
    >
      <Sprite name={`aegi-${sheet}`} cell={CALM.indexOf(pose)} cells={9} across={3} w={artW} h={artH} style={{ position: "absolute", left: artX, top: artY }} />
      {pose === "bite" && (
        <View style={{ position: "absolute", left: w * 0.4, top: -20, backgroundColor: "#f0f4ea", borderWidth: 3, borderColor: "#17203a", paddingHorizontal: 6 }}>
          <Dot style={{ fontSize: 16, lineHeight: 22, color: "#17203a" }}>앙!</Dot>
        </View>
      )}
    </View>
  );
}
