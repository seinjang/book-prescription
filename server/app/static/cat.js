// 까미(샴, 사서)와 애기(터키시앙고라, 조수). 이름 순서가 그림의 칸 번호다.
const POSES = ["idle", "blink", "left", "right", "down", "listen", "nod", "happy", "rub", "sleep", "snore", "wow", "yawn", "sulk", "lick"];
const CALM = ["idle", "blink", "look", "sleep", "breathe", "happy", "purr", "bite", "lick"];

// 까미: 수다쟁이고 사람을 졸졸 쫓아다닌다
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
  const PURRS = ["거기, 거기다냥", "골골골골...", "더, 더 만져 달라냥", "사람이 제일 좋다냥", "손이 따뜻하다냥"];
  const CHATS = ["왔냥? 기다렸다냥", "나는 까미다냥", "선반에 하얀 애는 애기다냥", "오늘 뭐 했냥? 궁금하다냥", "어디 가냥? 같이 가자냥", "심심했는데 잘 왔다냥", "저 물약은 내가 끓였다냥"];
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
    if ("chat" in box.dataset && Date.now() - spoken > 11000 && Math.random() < 0.4) {
      spoken = Date.now();
      speak(CHATS[Math.floor(Math.random() * CHATS.length)], "off"); // 혼잣말은 화면 읽기 프로그램이 읽지 않게 한다
      return play([["listen", 2200]], false);
    }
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

  function speak(text, live = "polite") {
    if (!talk) return;
    talk.setAttribute("aria-live", live);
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
    busy: () => busy || asleep,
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

// 애기: 얌전하고 말이 없다. 기분이 좋아지면 살짝 문다
function calm(box, friend) {
  if (!box) return;
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const sleepy = "sleepy" in box.dataset;
  const HABITS = [
    [["blink", 200]],
    [["blink", 200]],
    [["look", 2200], ["blink", 200]],
    [["lick", 500], ["blink", 400], ["lick", 500]],
    [1, 2, 3, 4].flatMap(() => [["sleep", 1500], ["breathe", 1500]]),
  ];
  let timer = 0;
  let strokes = 0;

  const show = (pose) => box.style.setProperty("--pose", CALM.indexOf(pose));
  function play(steps) {
    clearTimeout(timer);
    if (!steps.length) return rest();
    show(steps[0][0]);
    timer = setTimeout(() => play(steps.slice(1)), steps[0][1]);
  }
  function rest() {
    show(sleepy ? "sleep" : "idle");
    if (still) return;
    if (sleepy) return void (timer = setTimeout(() => play([["breathe", 1700]]), 1700));
    // 둘이 한꺼번에 움직이면 정신없어서 까미가 쉴 때 움직인다
    timer = setTimeout(() => (friend.busy() ? rest() : play(HABITS[Math.floor(Math.random() * HABITS.length)])), 3000 + Math.random() * 4000);
  }

  box.addEventListener("click", () => {
    strokes += 1;
    if (strokes % 5 === 0) {
      box.classList.remove("bite");
      box.offsetWidth; // 연달아 물 때도 글자가 다시 나오게 한다
      box.classList.add("bite");
      friend.speak("애기는 좋으면 꼭 문다냥");
      return play([["bite", 2000], ["lick", 700], ["blink", 300], ["lick", 700], ["happy", 1600]]);
    }
    if (strokes % 5 === 2) friend.speak("나도, 나도 만져 달라냥!");
    play([["happy", 700], ["purr", 700], ["happy", 700], ["purr", 700], ["happy", 1200]]);
  });
  rest();
}

const desk = adopt(document.querySelector(".cat:not(.brewer)")); // 약장과 편지 쓰는 화면
const kitty = adopt(document.querySelector(".brewer")); // 솥을 젓는 화면
calm(document.querySelector(".aegi:not(.on-floor)"), desk);
calm(document.querySelector(".aegi.on-floor"), kitty);
