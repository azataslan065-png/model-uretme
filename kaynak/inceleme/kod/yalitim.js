// Sayfayı yalıtılmış duruma getirir (çok çekirdekli hesap için gereken başlıklar). Hiçbir şeyi önbelleğe almaz.
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(self.clients.claim()));
self.addEventListener("fetch", (e) => {
  const r = e.request;
  if (new URL(r.url).origin !== location.origin || (r.cache === "only-if-cached" && r.mode !== "same-origin")) return;
  e.respondWith(
    fetch(r).then((c) => {
      if (c.status === 0 || c.type === "opaqueredirect") return c;
      const h = new Headers(c.headers);
      h.set("Cross-Origin-Embedder-Policy", "credentialless");
      h.set("Cross-Origin-Opener-Policy", "same-origin");
      h.set("Cross-Origin-Resource-Policy", "cross-origin");
      return new Response([101, 204, 205, 304].includes(c.status) ? null : c.body, {
        status: c.status,
        statusText: c.statusText,
        headers: h,
      });
    }),
  );
});
