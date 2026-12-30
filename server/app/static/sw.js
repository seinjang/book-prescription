// 인터넷이 끊겼을 때 보여 줄 화면만 담아 둔다. 처방전과 서재는 기기에 남기지 않는다.
// 아래 파일이나 도움받을 곳(/help)의 내용을 바꾸면 번호를 올린다
const CACHE = "offline-1";
const OFFLINE = "/static/offline.html";
const FILES = [OFFLINE, "/static/img/offline.png", "/static/fonts/Galmuri11-Bold.woff2", "/static/help.css"];

addEventListener("install", (event) => {
  skipWaiting();
  event.waitUntil(caches.open(CACHE).then((cache) => cache.addAll([...FILES, "/help"])));
});

addEventListener("activate", (event) => {
  event.waitUntil(caches.keys().then((names) => Promise.all(names.filter((name) => name !== CACHE).map((name) => caches.delete(name)))));
});

addEventListener("fetch", (event) => {
  const { request } = event;
  const { origin, pathname } = new URL(request.url);
  if (origin !== location.origin) return;
  if (request.mode === "navigate") {
    event.respondWith(fetch(request).catch(() => caches.match(pathname === "/help" ? "/help" : OFFLINE)));
  } else if (FILES.includes(pathname)) {
    event.respondWith(fetch(request).catch(() => caches.match(pathname)));
  }
});
