// brew.js의 $, stage, startBrew, finish를 함께 쓴다
const MIN_MS = 3000; // 답이 빨리 와도 물약 끓이는 모습은 보여 준다
const box = $("worry");
let request = crypto.randomUUID();
let brewing = false;

function show(id) {
  $("desk").hidden = id === "brewing";
  $("brewing").hidden = id !== "brewing";
  $("form").hidden = id !== "form";
  $("ask").hidden = id !== "ask";
  scrollTo(0, 0);
}

function back(message) {
  show("form");
  $("message").textContent = message;
}

const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function ask(answer) {
  const body = JSON.stringify({ text: box.value, answer, request_id: request });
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
    $("ask").querySelector("h1").focus();
  } else if (result.status === "limit") {
    back("오늘 처방이 마감됐어요. 내일 다시 오거나 물약 찬장에서 골라 보세요.");
  } else if (result.status === "short") {
    back("조금만 더 자세히 적어 주세요. 10자부터 500자까지 쓸 수 있어요.");
  } else {
    back("처방을 만들지 못했어요. 쓴 글은 그대로 있으니 잠시 뒤 다시 눌러 주세요.");
  }
}

$("form").addEventListener("submit", (event) => {
  event.preventDefault();
  $("message").textContent = "";
  if (box.value.trim().length < 10) return back("조금만 더 자세히 적어 주세요. 10자부터 쓸 수 있어요.");
  send();
});
$("ask").querySelectorAll("button").forEach((button) => button.addEventListener("click", () => send(button.dataset.answer)));
// 처방전에서 뒤로 오면 끝난 조제 화면이 남아 있어 새로 연다
addEventListener("pageshow", (event) => event.persisted && location.reload());
