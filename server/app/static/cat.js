// 고양이 사서의 표정과 버릇. 순서가 그림(cat-*.png)의 칸 번호다.
const POSES = ["idle", "blink", "left", "right", "down", "listen", "nod", "happy", "rub", "sleep", "snore", "wow", "yawn", "sulk", "lick"];

function adopt(box) {
  if (!box) return null;
  const talk = document.getElementById(box.dataset.say);
  let words = talk?.textContent;
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const night = new Date().getHours() < 6;
  const HABITS = [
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
  const PURRS = ["거기, 거기다냥", "골골골골...", "조금만 더 하라냥", "손이 따뜻하다냥", "나쁘지 않다냥"];
  let timer = 0;
  let quiet = 0; // 말풍선을 원래 말로 돌리는 타이머
  let strokes = 0;
  let spoken = 0; // 쓰다듬는 동안 말이 읽기도 전에 바뀌지 않게 한다
  let asleep = false;
  let busy = false; // 쓰다듬거나 재료에 반응하는 동안은 눈길을 돌리지 않는다
  let base = "idle";
  let awake = Date.now(); // 마지막으로 사람이 무언가 한 때

  const show = (pose) => box.style.setProperty("--pose", POSES.indexOf(pose));

  // [표정, 보여 줄 시간]을 차례로 보여 준 뒤 다시 버릇으로 돌아간다
  function play(steps, react = true) {
    clearTimeout(timer);
    busy = react;
    if (!steps.length) return rest();
    show(steps[0][0]);
    timer = setTimeout(() => play(steps.slice(1), react), steps[0][1]);
  }

  function rest() {
    clearTimeout(timer);
    busy = false;
    show(base);
    if (still) return;
    if ("nap" in box.dataset && Date.now() - awake > (night ? 20000 : 45000)) return doze();
    timer = setTimeout(() => play(HABITS[Math.floor(Math.random() * HABITS.length)], false), 2200 + Math.random() * 3000);
  }

  function doze() {
    asleep = true;
    box.classList.add("asleep");
    const breathe = (pose) => {
      show(pose);
      timer = setTimeout(() => breathe(pose === "sleep" ? "snore" : "sleep"), 1500);
    };
    timer = setTimeout(() => breathe("sleep"), 1600);
    show("yawn");
  }

  function wake() {
    awake = Date.now();
    if (!asleep) return false;
    asleep = false;
    box.classList.remove("asleep");
    clearTimeout(timer);
    return true;
  }

  function speak(text) {
    if (!talk) return;
    talk.textContent = text;
    clearTimeout(quiet);
    quiet = setTimeout(() => (talk.textContent = words), 4200);
  }

  function heart() {
    if (still) return;
    const mark = document.createElement("b");
    mark.style.left = `${20 + Math.random() * 55}%`;
    box.append(mark);
    mark.addEventListener("animationend", () => mark.remove());
  }

  function pet() {
    if (wake()) {
      strokes = 0;
      spoken = Date.now();
      api.speak("아, 안 잤다냥!");
      return play([["wow", 2600], ["blink", 200], ["idle", 600]]);
    }
    strokes += 1;
    heart();
    if (strokes % 12 === 0) {
      spoken = Date.now();
      api.speak("일은 언제 하냥... 더 하라냥");
      return play([["sulk", 4000], ["happy", 1200]]);
    }
    if (Date.now() - spoken > 2600) {
      spoken = Date.now();
      api.speak(PURRS[Math.floor(Math.random() * PURRS.length)]);
    }
    play([["happy", 420], ["rub", 420], ["happy", 420], ["rub", 420], ["happy", 1500]]);
  }

  const api = {
    speak,
    // 평소에 하는 말을 바꾼다
    hum: (text) => ((words = text), clearTimeout(quiet), (talk.textContent = text)),
    // 잠깐 이 표정을 짓는다
    look: (pose, ms) => (wake(), play([[pose, ms]])),
    dance: () => play([1, 2, 3, 4].flatMap(() => [["happy", 420], ["rub", 420]])),
    // 가만히 있을 때의 얼굴을 바꾼다
    settle: (pose) => ((base = pose), wake(), !busy && rest()),
  };

  box.addEventListener("click", pet);
  // 손가락이나 마우스로 문지르면 하트가 계속 나온다
  let rubbed = 0;
  box.addEventListener("pointermove", (event) => {
    if (!event.buttons || Date.now() - rubbed < 260) return;
    rubbed = Date.now();
    pet();
  });

  // 손이 닿는 곳을 쳐다본다
  function follow(event) {
    if (box.contains(event.target) || !box.getClientRects().length) return;
    if (wake()) return play([["wow", 2200], ["blink", 200]]);
    if (busy || still) return;
    const { left, width } = box.getBoundingClientRect();
    const gap = event.clientX - left - width * 0.45;
    clearTimeout(timer);
    show(Math.abs(gap) < 50 ? "down" : gap < 0 ? "left" : "right");
    timer = setTimeout(rest, 1700);
  }
  addEventListener("pointerdown", follow);
  let moved = 0;
  addEventListener("pointermove", (event) => {
    if (event.pointerType !== "mouse" || Date.now() - moved < 120) return;
    moved = Date.now();
    follow(event);
  });
  addEventListener("scroll", () => wake() && play([["wow", 2200], ["blink", 200]]), { passive: true });

  if (night && "nap" in box.dataset && !still) {
    // 새벽에 온 손님에게는 졸다가 깬다
    show("sleep");
    play([["sleep", 900], ["snore", 1100], ["sleep", 900], ["wow", 2200], ["blink", 250], ["yawn", 1500]], false);
  } else {
    rest();
  }
  return api;
}

const desk = adopt(document.querySelector(".cat:not(.brewer)")); // 약장과 편지 쓰는 화면
const kitty = adopt(document.querySelector(".brewer")); // 솥을 젓는 화면
