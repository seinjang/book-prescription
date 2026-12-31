// brew.js의 $, stage, startBrew, finish를 함께 쓴다
const MIN_MS = 3000; // 답이 빨리 와도 물약 끓이는 모습은 보여 준다
const box = $("worry");
let request = crypto.randomUUID();
let brewing = false;
let adult = false; // 저장을 막아 둔 브라우저에서도 이번에는 이어 간다

function show(id) {
  $("desk").hidden = id === "brewing";
  $("brewing").hidden = id !== "brewing";
  $("form").hidden = id !== "form";
  $("ask").hidden = id !== "ask";
  $("young").hidden = id !== "young";
  $("hello").innerHTML = id === "ask" ? "지금 뭐가 더<br>필요하냥?" : "요즘 어떤<br>마음이냥?";
  desk.hum(id === "ask" ? "딱 하나만 골라 봐라냥" : "천천히 적어도 괜찮다냥");
  scrollTo(0, 0);
}

function back(message) {
  show("form");
  $("message").textContent = message;
  desk.look("listen", 1500);
}

const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function ask(answer) {
  const body = JSON.stringify({ text: box.value, answer, request_id: request, adult: savedAge() === "adult" || adult });
  const options = { method: "POST", headers: { "Content-Type": "application/json" }, body, signal: AbortSignal.timeout(45000) };
  const response = await fetch("/v1/prescriptions", options);
  if (response.status === 422) return { status: "short" };
  return response.json();
}

async function send(answer = "") {
  show("brewing");
  if (!brewing) startBrew();
  brewing = true;
  const since = Date.now();
  let result = { status: "error" };
  try {
    do {
      if (result.status === "busy") await wait(2000);
      result = await ask(answer);
    } while (result.status === "busy" && Date.now() - since < 40000);
  } catch {
    // 인터넷이 끊겼을 때는 요청 번호를 그대로 둔다. 다시 눌러도 이미 만든 처방전을 받는다
    back("인터넷 연결이 불안정해요. 쓴 글은 그대로 있으니 다시 눌러 주세요.");
    return;
  }
  request = crypto.randomUUID();
  if (result.status === "crisis") {
    $("brewing").remove();
    location.replace("/help");
  } else if (result.status === "ready") {
    await wait(MIN_MS - (Date.now() - since));
    stage.dataset.liquid = result.liquid;
    $("potion").src = result.potion;
    $("drink").href = result.url;
    finish();
  } else if (result.status === "ask") {
    show("ask");
    $("hello").focus();
  } else if (result.status === "limit") {
    back("오늘 받을 수 있는 처방이 끝났어요. 내일 다시 오거나 물약 찬장에서 골라 보세요.");
  } else if (result.status === "short") {
    back("조금만 더 자세히 적어 주세요. 10자부터 500자까지 쓸 수 있어요.");
  } else {
    back("처방을 만들지 못했어요. 쓴 글은 그대로 있으니 잠시 뒤 다시 눌러 주세요.");
  }
}

// 쓰는 동안 고양이가 편지를 내려다보며 가끔 고개를 끄덕인다
let written = 0;
let pause = 0;
box.addEventListener("focus", () => desk.look("listen", 1700));
box.addEventListener("input", () => {
  desk.settle("down");
  if (Math.abs(box.value.length - written) >= 15 || /[.?!\n]$/.test(box.value)) {
    written = box.value.length;
    desk.look("nod", 750);
  }
  clearTimeout(pause);
  pause = setTimeout(() => box.value.trim().length >= 10 && desk.speak("응, 잘 듣고 있다냥"), 2500);
});
box.addEventListener("blur", () => desk.settle("idle"));

$("form").addEventListener("submit", (event) => {
  event.preventDefault();
  $("message").textContent = "";
  if (box.value.trim().length < 10) return back("조금만 더 자세히 적어 주세요. 10자부터 쓸 수 있어요.");
  submit();
});

// 나이를 모르면 서버가 위험한 표현만 먼저 확인한다. AI로는 보내지 않는다
async function submit() {
  if (savedAge() !== "adult" && !adult) {
    const button = $("form").querySelector(".btn");
    button.disabled = true;
    const result = await ask("").catch(() => ({ status: "offline" }));
    button.disabled = false;
    if (result.status === "crisis") return location.replace("/help");
    if (result.status === "offline") return back("인터넷 연결이 불안정해요. 쓴 글은 그대로 있으니 다시 눌러 주세요.");
    if (result.status !== "age") return back("처방을 만들지 못했어요. 쓴 글은 그대로 있으니 잠시 뒤 다시 눌러 주세요.");
    const age = await askAge();
    if (!age) return;
    if (age !== "adult") return show("young");
    adult = true;
  }
  send();
}
$("ask").querySelectorAll("button").forEach((button) => button.addEventListener("click", () => send(button.dataset.answer)));
// 처방전에서 뒤로 오면 끝난 조제 화면이 남아 있어 새로 연다
addEventListener("pageshow", (event) => event.persisted && location.reload());
