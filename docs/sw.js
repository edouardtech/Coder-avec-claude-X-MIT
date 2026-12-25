// Garde l'appli dans l'iPad pour qu'elle marche sans internet (mode avion).
const CACHE = "python-voyage-v2";
const FICHIERS = ["./", "index.html", "cours.js", "manifest.webmanifest", "icon-180.png", "icon-512.png",
  "vendor/marked.min.js", "vendor/skulpt.min.js", "vendor/skulpt-stdlib.js"];
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FICHIERS)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  e.respondWith(
    caches.match(e.request, { ignoreSearch: true }).then((r) => r || fetch(e.request).then((rep) => {
      const copie = rep.clone();
      caches.open(CACHE).then((c) => c.put(e.request, copie));
      return rep;
    }).catch(() => caches.match("index.html")))
  );
});
