const status = document.getElementById("shared");

async function send(method, path, body) {
  const options = { method, headers: { "Content-Type": "application/json" }, body: body && JSON.stringify(body) };
  const answer = await fetch(path, options).catch(() => ({}));
  if (!answer.ok) status.textContent = "저장하지 못했어요. 잠시 뒤 다시 해 주세요.";
  return answer.ok;
}
// 새로 연 화면에서 약봉투(bag)나 서재(shelf), 또는 방금 읽은 책을 보여 준다
function again(where) {
  location.hash = where;
  location.reload();
}
const path = (isbn) => `/v1/my/${isbn}`;

document.querySelectorAll(".read").forEach((button) =>
  button.addEventListener("click", async () => {
    button.disabled = true;
    if (!(await send("PUT", path(button.dataset.book), { state: "done" }))) return (button.disabled = false);
    again(`b${button.dataset.book}`); // 서재로 옮겨 꽂고 바로 별점을 묻는다
  }),
);
document.querySelectorAll(".remove").forEach((button) =>
  button.addEventListener("click", async () => (await send("DELETE", path(button.dataset.book))) && again("bag")),
);

document.querySelectorAll("[data-open]").forEach((spine) =>
  spine.addEventListener("click", () => document.getElementById(spine.dataset.open).showModal()),
);
document.querySelectorAll("dialog").forEach((box) => {
  const form = box.querySelector("form");
  box.addEventListener("click", (event) => event.target === box && box.close(""));
  box.addEventListener("close", async () => {
    const isbn = form.dataset.book;
    const data = new FormData(form);
    const kept = { state: "done", stars: Number(data.get("stars") || 0), note: data.get("note") };
    if (box.returnValue === "save") (await send("PUT", path(isbn), kept)) && again("shelf");
    if (box.returnValue === "want") (await send("PUT", path(isbn), { ...kept, state: "want" })) && again("bag");
    if (box.returnValue === "drop") (await send("DELETE", path(isbn))) && again("shelf");
  });
});

const just = location.hash.slice(1);
if (just) {
  history.replaceState(null, "", location.pathname);
  document.getElementById(just === "bag" ? "bag" : "shelf").checked = true;
  document.querySelector(`dialog[id="${CSS.escape(just)}"]`)?.showModal();
}

document.querySelector(".kakao")?.addEventListener("click", async (event) => {
  event.preventDefault();
  const link = event.currentTarget;
  const age = await askAge();
  if (age === "child") status.textContent = "카카오 로그인은 만 14세부터 쓸 수 있어요.";
  else if (age) location.assign(link.href);
});

const forget = document.getElementById("forget");
forget.addEventListener("click", async () => {
  if (!forget.dataset.sure) {
    forget.dataset.sure = "1";
    forget.textContent = "처방전, 약봉투, 서재가 모두 사라지고 되돌릴 수 없어요. 한 번 더 누르면 지워요";
    return;
  }
  if (!(await send("DELETE", "/v1/me"))) return;
  try {
    localStorage.removeItem(AGE); // 나이도 다음에 다시 묻는다
  } catch {}
  // 카카오로 로그인했으면 카카오에 들러 연결까지 끊고 첫 화면으로 온다
  location.assign(forget.dataset.next || "/");
});
