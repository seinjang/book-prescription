// 이름과 한마디는 주소의 # 뒤에만 담는다. 이 부분은 서버로 가지 않는다
const form = document.getElementById("give");
const NAME = 10;

const letter = new URLSearchParams(location.hash.slice(1));
const nameOf = (key) => (letter.get(key) || "").trim().slice(0, NAME);
const title = document.getElementById("gift-title");
if (title) {
  const [to, by] = [nameOf("to"), nameOf("by")];
  title.textContent = `${to || "너"}에게 ${by ? `${by}님이` : "친구가"} 보낸 책`;
  const cover = document.getElementById("present-title");
  if (to && cover) cover.textContent = `${to}님, 책 선물이 도착했다냥!`;
  const says = [...form.elements.say.options].map((option) => option.text);
  const say = says[Number(letter.get("say"))];
  if (say && letter.has("say")) {
    const line = document.getElementById("gift-say");
    line.textContent = `“${say}”`;
    line.hidden = false;
  }
  form.elements.to.value = by; // 답례는 보낸 사람에게
  form.elements.by.value = to;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const words = new URLSearchParams();
  for (const [key, value] of new FormData(form)) if (value.trim()) words.set(key, value.trim());
  const url = `${form.dataset.url}#${words}`;
  const status = form.querySelector('[role="status"]');
  try {
    if (navigator.share) {
      await navigator.share({ text: "너에게 책 한 권 처방해 봤어", url });
    } else {
      await navigator.clipboard.writeText(url);
      status.textContent = "선물 링크를 복사했어요. 친구에게 붙여 넣어 보내 주세요.";
    }
  } catch (error) {
    if (error.name === "AbortError") return;
    window.prompt("이 링크를 복사해 주세요.", url);
  }
  navigator.sendBeacon(form.dataset.beacon);
});
