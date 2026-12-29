const root = document.querySelector("main");
const status = document.getElementById("shared");

// 공유
const share = document.getElementById("share");
share?.addEventListener("click", async () => {
  const link = `/v1/prescriptions/${root.dataset.id}/share`;
  const { url, text } = share.dataset;
  try {
    // 공유 창은 누른 직후에만 열 수 있어 링크 열기와 동시에 띄운다
    const opened = fetch(link, { method: "POST", keepalive: true }).then((response) => {
      if (!response.ok) throw new Error("closed");
      document.getElementById("unshare").hidden = false;
    });
    if (navigator.share) {
      await Promise.all([opened, navigator.share({ text, url })]);
    } else {
      await opened;
      await navigator.clipboard.writeText(url);
      status.textContent = "링크를 복사했어요. 친구에게 붙여 넣어 보내 주세요.";
    }
  } catch (error) {
    if (error.name === "AbortError") return;
    if (error.message === "closed" || error instanceof TypeError) status.textContent = "링크를 열지 못했어요. 잠시 뒤 다시 눌러 주세요.";
    else window.prompt("이 링크를 복사해 주세요.", url);
  }
});
document.getElementById("unshare")?.addEventListener("click", async (event) => {
  const response = await fetch(`/v1/prescriptions/${root.dataset.id}/share`, { method: "DELETE" }).catch(() => ({}));
  if (response.ok) event.target.hidden = true;
  status.textContent = response.ok ? "이제 링크를 열어도 처방전이 보이지 않아요." : "공유를 끄지 못했어요. 다시 눌러 주세요.";
});

// 책장에 꽂힌 책을 누르면 아래에 처방이 펼쳐진다
const books = document.querySelectorAll("[data-card]");
function open(id) {
  books.forEach((book) => {
    const on = book.dataset.card === id && book.getAttribute("aria-expanded") === "false";
    book.setAttribute("aria-expanded", String(on));
    document.getElementById(book.dataset.card).classList.toggle("on", on);
  });
}
books.forEach((book) => book.addEventListener("click", () => open(book.dataset.card)));
open(location.hash.slice(1)); // 책을 바꾸고 돌아오면 바꾼 책을 펼쳐 둔다

// 책 바꾸기
document.querySelectorAll(".swap").forEach((button) => {
  const box = button.closest(".card").querySelector(".reasons");
  button.addEventListener("click", () => {
    box.hidden = !box.hidden;
    button.setAttribute("aria-expanded", String(!box.hidden));
  });
  box.querySelectorAll("button").forEach((choice) =>
    choice.addEventListener("click", async () => {
      document.querySelectorAll(".reasons button, .swap").forEach((other) => (other.disabled = true));
      box.querySelector("p").textContent = "다른 책을 찾는 중이에요...";
      const options = { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ reason: choice.dataset.reason }) };
      const result = await fetch(`/v1/items/${button.dataset.item}/replace`, options).then((r) => r.json()).catch(() => ({}));
      if (result.status === "ready") {
        location.hash = `item-${button.dataset.item}`;
        location.reload();
        return;
      }
      box.querySelector("p").textContent = result.status === "limit" ? "오늘은 책을 더 바꿀 수 없어요." : "책을 바꾸지 못했어요. 새로고침한 뒤 다시 해 주세요.";
    }),
  );
});
