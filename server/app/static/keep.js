// 처방전의 책을 약봉투에 담는다
document.querySelectorAll(".keep").forEach((button) =>
  button.addEventListener("click", async () => {
    if (button.dataset.kept) return location.assign("/my#bag");
    const age = await askAge();
    if (!age) return;
    if (age === "child") return (button.textContent = "약봉투는 만 14세부터 쓸 수 있어요");
    button.disabled = true;
    const answer = await fetch(`/v1/my/${button.dataset.book}`, { method: "POST" }).catch(() => ({}));
    button.disabled = false;
    if (answer.ok) button.dataset.kept = "1";
    button.textContent = answer.ok ? "약봉투에 담았어요. 보러 가기" : answer.status === 409 ? "약봉투가 가득 찼어요" : "담지 못했어요. 다시 눌러 주세요";
  }),
);
