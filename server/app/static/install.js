const card = document.getElementById("install");
const yes = document.getElementById("install-yes");
const no = document.getElementById("install-no");
const iPhone = /iPhone|iPad|iPod/.test(navigator.userAgent);
const insideApp = /KAKAOTALK|Instagram|NAVER|FBAN|FBAV|Line\//i.test(navigator.userAgent); // 다른 앱 안의 창에서는 추가할 수 없다
const installed = navigator.standalone || matchMedia("(display-mode: standalone)").matches;
let offer;

// 저장소를 막아 둔 브라우저에서는 읽고 쓸 때 오류가 난다
const closed = () => { try { return localStorage.getItem("install"); } catch { return null; } };
function close() {
  card.hidden = true;
  try { localStorage.setItem("install", "closed"); } catch { /* 다음에 한 번 더 보일 뿐이다 */ }
}

if (!installed && !insideApp && !closed()) {
  if (iPhone) {
    card.hidden = document.getElementById("install-how").hidden = false;
    yes.hidden = true;
    no.textContent = "알겠어";
  }
  addEventListener("beforeinstallprompt", (event) => {
    event.preventDefault();
    offer = event;
    card.hidden = false;
  });
}
yes.addEventListener("click", () => {
  offer.prompt(); // 같은 제안은 한 번만 띄울 수 있다
  close();
});
no.addEventListener("click", close);
addEventListener("appinstalled", close);
