// 재료: 이름, 솥 색 번호, 사서의 반응과 표정. 순서가 그림 번호(ing0.png...)다.
const INGREDIENTS = [
  ["별가루", 3, "반짝반짝, 좋은 재료다냥", "happy"],
  ["고양이 털", 3, "잠깐, 그거 내 털이다냥!", "wow"],
  ["달빛", 1, "은은하게 우러난다냥", "happy"],
  ["책갈피", 2, "읽던 데는 기억하고 있냥?", "listen"],
  ["불씨", 3, "앗 뜨거, 조심하라냥!", "wow"],
  ["낡은 열쇠", 1, "뭐가 열릴지 궁금하다냥", "listen"],
  ["돛단배", 2, "어디로 떠나는 거냥?", "listen"],
  ["따뜻한 차", 0, "향이 좋다냥, 한 모금만...", "happy"],
  ["등대 불빛", 1, "길 잃을 일은 없겠다냥", "nod"],
  ["망원경", 2, "먼 데까지 보인다냥", "listen"],
  ["깃털", 2, "에, 에취! 간지럽다냥", "yawn"],
  ["수정 조각", 1, "오, 귀한 걸 넣었다냥", "wow"],
  ["네잎클로버", 4, "행운 네 장 추가다냥", "happy"],
  ["눈송이", 2, "앗 차가워! 금방 녹았다냥", "wow"],
  ["꿀 한 단지", 3, "꿀은 못 참는다냥", "happy"],
  ["쿠키", 3, "반쪽은 내가 먹었다냥", "lick"],
  ["생선", 2, "그건 내 간식이다냥...", "sulk"],
  ["구름 한 스푼", 1, "폭신폭신해진다냥", "nod"],
  ["발자국", 0, "누가 솥을 밟았냥?", "sulk"],
  ["노래 한 소절", 1, "꼬리가 들썩인다냥", "rub"],
  ["꽃잎", 0, "봄 냄새가 난다냥", "happy"],
  ["버섯", 0, "숲 냄새가 난다냥", "nod"],
];
const BUBBLES = ["#f49aa8", "#c0a8f8", "#96e4ee", "#ffdf8a", "#7be06a"];
const BREW_MS = 5000;
const MAX_MS = 12000; // 재료를 계속 넣어도 이때는 완성한다
const X = [-137, -46, 46, 137]; // 재료 칸에서 솥까지의 가로 거리. 장면을 줄인 화면에서는 줄인 만큼 늘린다

const $ = (id) => document.getElementById(id);
const stage = $("stage");
const img = (name) => `${stage.dataset.static}${name}.png`;
let started = 0;
const added = [];
let slots = pick(4);
let hold = 0; // 사서가 재료에 반응하는 동안은 다른 말을 하지 않는다
let done = false;

// 보이거나 이미 넣은 재료를 빼고 고른다. 다 넣었으면 넣었던 재료도 다시 나온다.
function pick(count, shown = []) {
  const ids = INGREDIENTS.map((_, i) => i).filter((i) => !shown.includes(i));
  const fresh = ids.filter((i) => !added.includes(i));
  const pool = fresh.length >= count ? fresh : ids;
  for (let i = pool.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [pool[i], pool[j]] = [pool[j], pool[i]];
  }
  return pool.slice(0, count);
}

function setLiquid(color) {
  $("liquid").src = img(`brew-liq${color}`);
  stage.style.setProperty("--bubble", BUBBLES[color]);
}

function say(text) {
  if (!done && Date.now() >= hold) $("say").textContent = text;
}

function toss(position, button) {
  const id = slots[position];
  const [, color, reaction, mood] = INGREDIENTS[id];
  if (!added.includes(id)) added.push(id);
  hold = 0;
  say(reaction);
  hold = Date.now() + 2600;

  const drop = $("toss");
  drop.src = img(`ing${id}`);
  drop.hidden = false;
  drop.getAnimations().forEach((animation) => animation.cancel());
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
    const x = (X[position] * 590) / stage.offsetHeight;
    drop.animate(
      [
        { transform: `translate(${x}px, 350px)`, opacity: 1 },
        { transform: `translate(${x / 2}px, -90px)`, opacity: 1, offset: 0.55 },
        { transform: "translate(0, 0)", opacity: 1, offset: 0.9 },
        { transform: "translate(0, 14px)", opacity: 0 },
      ],
      { duration: 700, easing: "steps(16, end)", fill: "forwards" },
    );
  }
  kitty.look("down", 620);
  setTimeout(() => {
    if (done) return;
    setLiquid(color);
    kitty.look(mood, 2400);
  }, 620);

  slots[position] = pick(1, slots)[0];
  fill(button, slots[position]);
}

function fill(button, id) {
  button.querySelector("img").src = img(`ing${id}`);
  button.querySelector("span").textContent = INGREDIENTS[id][0];
}

function finish() {
  const now = Date.now();
  if (now < hold && now - started < MAX_MS) {
    setTimeout(finish, hold - now);
    return;
  }
  $("say").textContent = "다 됐다냥! 쭉 마셔 봐라냥";
  done = true;
  kitty.dance();
  setLiquid(stage.dataset.liquid);
  $("toss").hidden = true;
  const names = added.slice(0, 3).map((id) => INGREDIENTS[id][0]).join(", ");
  const more = added.length > 3 ? ` 외 ${added.length - 3}가지` : "";
  $("recipe").textContent = added.length ? `${stage.dataset.base}에 ${names}${more} 추가` : stage.dataset.plain;
  document.querySelectorAll(".while-brewing").forEach((el) => (el.hidden = true));
  document.querySelectorAll(".when-done").forEach((el) => (el.hidden = false));
}

kitty.speak = (text) => {
  hold = 0;
  say(text);
  hold = Date.now() + 2600;
};
// 처방전 화면이 물약 여는 장면을 한 번 보여 준다. 기다리지 않고 넘어간 사람에게는 보여 주지 않는다
$("drink").addEventListener("click", () => {
  try {
    sessionStorage.setItem("opening", "1");
  } catch {}
});

function startBrew() {
  started = Date.now();
  slots.forEach((id, position) => {
    const button = document.createElement("button");
    button.type = "button";
    const icon = Object.assign(new Image(48, 48), { alt: "", className: "px" });
    button.append(icon, document.createElement("span"));
    fill(button, id);
    button.addEventListener("click", () => toss(position, button));
    $("slots").append(button);
  });

  setTimeout(() => say("재료를 넣으면 더 맛있다냥"), 1800);
  setTimeout(() => say("오, 색이 변한다냥...!"), 3400);
  setTimeout(() => say("조금만 더 끓이면 된다냥"), 9000);
  [1, 2, 3, 0].forEach((color, i) => setTimeout(() => !done && Date.now() >= hold && setLiquid(color), 3400 + i * 400));
}
