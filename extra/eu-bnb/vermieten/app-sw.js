/* Vermieter-App: App-Hülle offline verfügbar machen. Daten laufen nicht über den Cache. */
var C = "vm-app-v1", SHELL = ["app.html", "app.webmanifest", "app-icon-192.png", "app-icon-512.png"];
self.addEventListener("install", function (e) { e.waitUntil(caches.open(C).then(function (c) { return c.addAll(SHELL) })); self.skipWaiting() });
self.addEventListener("activate", function (e) { e.waitUntil(caches.keys().then(function (k) { return Promise.all(k.filter(function (x) { return x !== C && x.indexOf("vm-app-") === 0 }).map(function (x) { return caches.delete(x) })) })); self.clients.claim() });
self.addEventListener("fetch", function (e) {
  var u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin) return;
  var name = u.pathname.split("/").pop();
  if (SHELL.indexOf(name) < 0) return;            // nur die App selbst, nicht die übrige Website
  /* erst Netz (immer die neueste Fassung), ohne Netz aus dem Speicher */
  e.respondWith(fetch(e.request).then(function (r) { var k = r.clone(); caches.open(C).then(function (c) { c.put(e.request, k) }); return r })
    .catch(function () { return caches.match(e.request, { ignoreSearch: true }) }));
});
