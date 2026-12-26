const button = document.getElementById("share");
const status = document.getElementById("shared");

button.addEventListener("click", async () => {
  const { url, text, beacon } = button.dataset;
  try {
    if (navigator.share) {
      await navigator.share({ text, url });
    } else {
      await navigator.clipboard.writeText(url);
      status.textContent = "링크를 복사했어요. 친구에게 붙여 넣어 보내 주세요.";
    }
  } catch (error) {
    if (error.name === "AbortError") return; // 공유 창을 그냥 닫은 경우
    window.prompt("이 링크를 복사해 주세요.", url);
  }
  navigator.sendBeacon(beacon);
});
