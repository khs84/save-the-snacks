// 오프라인 지원: 한 번 열면 게임 파일을 저장해 두고, 인터넷이 끊겨도 실행합니다.
// 게임 파일을 고친 뒤에는 VERSION 숫자를 올려 주세요.
const VERSION = "snacks-v3";
const FILES = [
  "./", "./index.html", "./manifest.json", "./icon-192.png", "./icon-512.png",
  "./audio/ask.mp3",
  "./audio/ask_no.mp3",
  "./audio/ask_ok.mp3",
  "./audio/crash.mp3",
  "./audio/end.mp3",
  "./audio/intro.mp3",
  "./audio/pump_more.mp3",
  "./audio/pumped.mp3",
  "./audio/q1.mp3",
  "./audio/q2.mp3",
  "./audio/q_no.mp3",
  "./audio/q_ok.mp3",
  "./audio/safe.mp3",
];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  const url = new URL(e.request.url);
  // 게임 화면(HTML)은 인터넷이 되면 최신본, 안 되면 저장본
  if (e.request.mode === "navigate") {
    e.respondWith(fetch(e.request).then(r => { const c = r.clone(); caches.open(VERSION).then(k => k.put("./index.html", c)); return r; })
      .catch(() => caches.match("./index.html")));
    return;
  }
  // 음성·그림·글꼴은 저장본 먼저(빠르고 오프라인에서도 됨)
  e.respondWith(caches.match(e.request, { ignoreSearch: url.origin === location.origin }).then(hit => hit || fetch(e.request).then(r => {
    if (r.ok || r.type === "opaque") { const c = r.clone(); caches.open(VERSION).then(k => k.put(e.request, c)); }
    return r;
  })));
});
