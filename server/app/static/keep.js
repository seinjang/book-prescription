// 처방전의 책을 내 서재에 꽂는다
document.querySelectorAll(".keep").forEach((button) =>
  button.addEventListener("click", async () => {
    if (button.dataset.kept) return location.assign("/my");
    button.disabled = true;
    const answer = await fetch(`/v1/my/${button.dataset.book}`, { method: "POST" }).catch(() => ({}));
    button.disabled = false;
    if (answer.ok) button.dataset.kept = "1";
    button.textContent = answer.ok ? "서재에 꽂았어요. 보러 가기" : answer.status === 409 ? "서재가 가득 찼어요" : "꽂지 못했어요. 다시 눌러 주세요";
  }),
);
