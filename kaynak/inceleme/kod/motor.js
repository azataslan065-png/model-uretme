// Telefonda çalışan fotoğraf -> 3B motoru (TripoSR, MIT). Ayrı iş parçacığında çalışır.
import * as ort from "./ort/ort.webgpu.min.mjs";
import { bol, oku } from "./onnxbol.js";
ort.env.wasm.wasmPaths = new URL("./ort/", import.meta.url).href;
const CEK =
  +(/[?&]c=(\d)/.exec(location.search) || [])[1] || 0
    ? +/[?&]c=(\d)/.exec(location.search)[1]
    : self.crossOriginIsolated && !/tek=1/.test(location.search)
      ? Math.max(1, Math.min(4, (navigator.hardwareConcurrency || 2) >> 1 || 1))
      : 1;
ort.env.wasm.numThreads = CEK;
ort.env.logLevel = "error";
let kaynak = "",
  S = null,
  D = null,
  uc = null,
  gpu = false;
const kisa = (e) =>
  String(e?.message || e)
    .replace(/\s+/g, " ")
    .slice(0, 160);
const bilgi = { kart: "", bolunen: 0, not: "", cek: CEK };
const de = (m, v) => postMessage({ t: "is", m, v, b: bilgi });
class Hata extends Error {
  constructor(kul) {
    super(kul);
    this.kul = kul;
  }
}
// dosyayı telefona parça parça indirir; yarıda kalırsa kaldığı yerden sürer
async function dosya(ad, bas, pay) {
  const k = await (await navigator.storage.getDirectory()).getDirectoryHandle("motor", { create: true });
  const tm = await k.getFileHandle(ad + ".tamam", { create: false }).then(
      () => true,
      () => false,
    ),
    h = await k.getFileHandle(ad, { create: true });
  if (tm) {
    const f = await h.getFile();
    if (f.size) return new Uint8Array(await f.arrayBuffer());
  }
  const w = await h.createSyncAccessHandle();
  try {
    let n = w.getSize(),
      top = 0,
      dn = 0;
    for (;;) {
      try {
        const r = await fetch(kaynak + ad, n ? { headers: { Range: `bytes=${n}-` } } : {});
        if (r.status === 416) {
          break;
        }
        if (!r.ok) throw new Error("http " + r.status);
        if (n && r.status === 200) n = 0;
        top = n + (+r.headers.get("content-length") || 0);
        const o = r.body.getReader();
        for (;;) {
          const { done, value } = await o.read();
          if (done) break;
          if (w.write(value, { at: n }) < value.length)
            throw new Hata("Telefonda yeterli boş alan yok. En az 1 GB yer açıp yeniden dene.");
          n += value.length;
          dn = 0;
          if (top)
            de(
              `Motor indiriliyor: ${Math.round(n / 1048576)} / ${Math.round(top / 1048576)} MB`,
              bas + (pay * n) / top,
            );
        }
        if (top && n < top) throw new Error("eksik");
        w.truncate(n);
        break;
      } catch (e) {
        w.flush();
        if (e.kul) throw e;
        if (e.name === "QuotaExceededError")
          throw new Hata("Telefonda yeterli boş alan yok. En az 1 GB yer açıp yeniden dene.");
        if (++dn > 4) throw new Hata("Motor indirilemedi. Bağlantını kontrol et; kaldığı yerden sürer.");
        await new Promise((r) => setTimeout(r, 1200 * dn));
      }
    }
    w.flush();
  } finally {
    w.close();
  }
  await k.getFileHandle(ad + ".tamam", { create: true });
  return new Uint8Array(await (await h.getFile()).arrayBuffer());
}
// inen ağ dosyası kesik ya da bozuksa silip bir kez yeniden indir
async function saglam(ad, bas, pay) {
  const d = await dosya(ad, bas, pay);
  try {
    if (oku(d).some((x) => x.f === 7)) return d;
  } catch {}
  const k = await (await navigator.storage.getDirectory()).getDirectoryHandle("motor");
  for (const a of [ad + ".tamam", ad]) await k.removeEntry(a).catch(() => {});
  const y = await dosya(ad, bas, pay);
  try {
    if (oku(y).some((x) => x.f === 7)) return y;
  } catch {}
  throw new Hata("Motor dosyası bozuk indi. Bağlantını kontrol edip yeniden dene.");
}
async function yukle(islemci = false) {
  if (S) return;
  const d = await saglam("decoder.onnx", 0, 0.005),
    g0 = await saglam("triplane_q8.onnx", 0.005, 0.005);
  let g = g0;
  try {
    const r = bol(g0, 8);
    g = r.b;
    bilgi.bolunen = r.n;
    if (!r.n)
      bilgi.not =
        "bölünemedi " +
        Object.entries(r.is)
          .sort((a, b) => b[1] - a[1])
          .slice(0, 8)
          .map((x) => x.join(":"))
          .join(" ");
  } catch (e) {
    bilgi.not = "bölme hatası " + kisa(e);
  }
  let v = await dosya("triplane_q8.onnx.data", 0.01, 0.44);
  gpu = false;
  if (!islemci) {
    if (!navigator.gpu) bilgi.kart = "tarayıcı desteklemiyor";
    else
      try {
        const a =
          (await navigator.gpu.requestAdapter({ powerPreference: "high-performance" })) ||
          (await navigator.gpu.requestAdapter());
        if (a) {
          gpu = true;
          const q = a.info || {};
          bilgi.kart = [q.vendor, q.architecture].filter(Boolean).join(" ") || "var";
        } else bilgi.kart = "tarayıcı vermedi";
      } catch (e) {
        bilgi.kart = kisa(e);
      }
  }
  de(gpu ? "Motor başlatılıyor (ekran kartı)" : "Motor başlatılıyor (işlemci)", 0.47);
  D ||= await ort.InferenceSession.create(d, { executionProviders: ["wasm"] });
  const kur = (ep, g) =>
      ort.InferenceSession.create(g, {
        executionProviders: ep,
        externalData: [{ path: "triplane_q8.onnx.data", data: v }],
        graphOptimizationLevel: "all",
        enableCpuMemArena: false,
        enableMemPattern: false,
      }),
    ac = async (ep) => {
      try {
        return await kur(ep, g);
      } catch (e) {
        if (g === g0 || /alloc|memory/i.test(e.message)) throw e;
        bilgi.not = "bölünmüş hâli açılmadı: " + kisa(e);
        bilgi.bolunen = 0;
        g = g0;
        return kur(ep, g);
      }
    };
  try {
    S = await ac(gpu ? ["webgpu", "wasm"] : ["wasm"]);
  } catch (e) {
    console.warn("motor", e);
    if (!gpu) {
      bilgi.not = kisa(e);
      throw new Hata("Motor bu tarayıcıda başlatılamadı. Açık uygulamaları kapatıp yeniden dene.");
    }
    bilgi.kart += " başlamadı: " + kisa(e);
    gpu = false;
    de("Motor başlatılıyor (işlemci)", 0.47);
    try {
      S = await ac(["wasm"]);
    } catch (e) {
      bilgi.not = kisa(e);
      throw new Hata("Motor bu tarayıcıda başlatılamadı. Açık uygulamaları kapatıp yeniden dene.");
    }
  } finally {
    v = null;
  }
}
async function hesapla(g) {
  const calis = async () => {
    const r = await S.run({ image: new ort.Tensor("float32", g.slice(), [1, 3, 512, 512]) }),
      a = await r.triplane.getData();
    r.triplane.dispose?.();
    for (let i = 0; i < a.length; i += 997) if (!Number.isFinite(a[i])) throw new Error("geçersiz sonuç");
    return a;
  };
  const m = "Fotoğraf inceleniyor (işlemciyle 2-10 dakika sürebilir, sayfayı açık tut)";
  de(gpu ? "Fotoğraf inceleniyor" : m, 0.52);
  if (!gpu) return calis();
  try {
    return await calis();
  } catch (e) {
    bilgi.kart += " hesapta durdu: " + kisa(e);
    try {
      await S.release();
    } catch {}
    S = null;
    await yukle(true);
    de(m, 0.52);
    return calis();
  }
}
// üç düzlemden özellik okuma: grid_sample, bilinear, align_corners=false, dışı sıfır
const C = 40,
  W = 64,
  PL = [
    [0, 1],
    [0, 2],
    [1, 2],
  ];
function ozellik(P, a, n) {
  const F = new Float32Array(n * 120);
  for (let i = 0; i < n; i++)
    for (let p = 0; p < 3; p++) {
      const u = P[(a + i) * 3 + PL[p][0]],
        v = P[(a + i) * 3 + PL[p][1]],
        x = ((u + 1) * W - 1) / 2,
        y = ((v + 1) * W - 1) / 2,
        x0 = Math.floor(x),
        y0 = Math.floor(y),
        fx = x - x0,
        fy = y - y0,
        o = i * 120 + p * C;
      for (let k = 0; k < 4; k++) {
        const X = x0 + (k & 1),
          Y = y0 + (k >> 1);
        if (X < 0 || Y < 0 || X >= W || Y >= W) continue;
        const w = (k & 1 ? fx : 1 - fx) * (k >> 1 ? fy : 1 - fy),
          q = p * C * W * W + Y * W + X;
        for (let c = 0; c < C; c++) F[o + c] += uc[q + c * W * W] * w;
      }
    }
  return F;
}
async function coz(P, ne, cb) {
  const N = P.length / 3,
    R = new Float32Array(N * (ne === "color" ? 3 : 1)),
    B = 32768;
  for (let a = 0; a < N; a += B) {
    const n = Math.min(B, N - a),
      r = await D.run({ features: new ort.Tensor("float32", ozellik(P, a, n), [n, 120]) });
    R.set(r[ne].data, a * (ne === "color" ? 3 : 1));
    for (const k in r) r[k].dispose?.();
    cb?.((a + n) / N);
  }
  return R;
}
const ES = Math.log(25);
const lg = (d) => {
  for (let i = 0; i < d.length; i++) d[i] = ES - Math.log(Math.max(1e-9, d[i]));
  return d;
}; // <0 içerisi
async function yuzey(N) {
  const K = 4,
    G = N / K + 1,
    M = N + 1,
    at = (i, n) => (i / (n - 1)) * 2 - 1;
  let P = new Float32Array(G ** 3 * 3),
    j = 0;
  for (let z = 0; z < G; z++)
    for (let y = 0; y < G; y++)
      for (let x = 0; x < G; x++) {
        P[j++] = at(x, G);
        P[j++] = at(y, G);
        P[j++] = at(z, G);
      }
  const A = lg(await coz(P, "density", (v) => de("Biçim çıkarılıyor", 0.62 + 0.06 * v))),
    ga = (x, y, z) => A[x + G * (y + G * z)],
    F = new Float32Array(M ** 3),
    ak = new Uint8Array((G - 1) ** 3);
  for (let z = 0; z < G - 1; z++)
    for (let y = 0; y < G - 1; y++)
      for (let x = 0; x < G - 1; x++) {
        let a = 1e9,
          b = -1e9;
        for (let c = 0; c < 8; c++) {
          const v = ga(x + (c & 1), y + ((c >> 1) & 1), z + (c >> 2));
          a = Math.min(a, v);
          b = Math.max(b, v);
        }
        if (a < 1.6 && b > -1.6)
          for (let k = -1; k < 2; k++)
            for (let l = -1; l < 2; l++)
              for (let m = -1; m < 2; m++) {
                const X = x + m,
                  Y = y + l,
                  Z = z + k;
                if (X >= 0 && Y >= 0 && Z >= 0 && X < G - 1 && Y < G - 1 && Z < G - 1)
                  ak[X + (G - 1) * (Y + (G - 1) * Z)] = 1;
              }
      }
  const id = [],
    pt = [];
  for (let z = 0; z < M; z++)
    for (let y = 0; y < M; y++)
      for (let x = 0; x < M; x++) {
        const X = Math.min(G - 2, (x / K) | 0),
          Y = Math.min(G - 2, (y / K) | 0),
          Z = Math.min(G - 2, (z / K) | 0),
          i = x + M * (y + M * z);
        if (ak[X + (G - 1) * (Y + (G - 1) * Z)]) {
          id.push(i);
          pt.push(at(x, M), at(y, M), at(z, M));
        } else F[i] = ga(X, Y, Z);
      }
  if (id.length) {
    const v = lg(await coz(Float32Array.from(pt), "density", (v) => de("Ayrıntılar işleniyor", 0.68 + 0.14 * v)));
    for (let i = 0; i < id.length; i++) F[id[i]] = v[i];
  }
  for (let z = 0; z < M; z++)
    for (let y = 0; y < M; y++)
      for (let x = 0; x < M; x++)
        if (!x || !y || !z || x === N || y === N || z === N)
          F[x + M * (y + M * z)] = Math.max(0.5, F[x + M * (y + M * z)]);
  const nx = new Int32Array(M ** 3).fill(-1),
    Vx = [],
    co = [0, 1, M, M + 1, M * M, M * M + 1, M * M + M, M * M + M + 1],
    ed = [
      [0, 1],
      [2, 3],
      [4, 5],
      [6, 7],
      [0, 2],
      [1, 3],
      [4, 6],
      [5, 7],
      [0, 4],
      [1, 5],
      [2, 6],
      [3, 7],
    ];
  for (let z = 0; z < N; z++)
    for (let y = 0; y < N; y++)
      for (let x = 0; x < N; x++) {
        const c = x + M * (y + M * z);
        let m = 0;
        for (let q = 0; q < 8; q++) if (F[c + co[q]] < 0) m |= 1 << q;
        if (!m || m === 255) continue;
        let sx = 0,
          sy = 0,
          sz = 0,
          n = 0;
        for (const [a, b] of ed)
          if (((m >> a) & 1) !== ((m >> b) & 1)) {
            const t = F[c + co[a]] / (F[c + co[a]] - F[c + co[b]]);
            sx += (a & 1) + ((b & 1) - (a & 1)) * t;
            sy += ((a >> 1) & 1) + (((b >> 1) & 1) - ((a >> 1) & 1)) * t;
            sz += (a >> 2) + ((b >> 2) - (a >> 2)) * t;
            n++;
          }
        nx[c] = Vx.length / 3;
        Vx.push(((x + sx / n) / N) * 2 - 1, ((y + sy / n) / N) * 2 - 1, ((z + sz / n) / N) * 2 - 1);
      }
  const I = [],
    MM = M * M,
    ek = (a, b, c, d, t) => {
      if (a < 0 || b < 0 || c < 0 || d < 0) return;
      t ? I.push(a, b, c, a, c, d) : I.push(a, c, b, a, d, c);
    };
  for (let z = 1; z < N; z++)
    for (let y = 1; y < N; y++)
      for (let x = 1; x < N; x++) {
        const c = x + M * (y + M * z),
          a = F[c] < 0;
        if (a !== F[c + 1] < 0) ek(nx[c - M - MM], nx[c - MM], nx[c], nx[c - M], a);
        if (a !== F[c + M] < 0) ek(nx[c - 1 - MM], nx[c - 1], nx[c], nx[c - MM], a);
        if (a !== F[c + MM] < 0) ek(nx[c - 1 - M], nx[c - M], nx[c], nx[c - 1], a);
      }
  if (!I.length)
    throw new Hata("Fotoğraftan biçim çıkmadı. Nesnenin tamamı görünen, arka planı sade bir fotoğraf dene.");
  // küçük kopuk parçaları at
  const n = Vx.length / 3,
    u = Int32Array.from({ length: n }, (_, i) => i),
    bul = (i) => {
      while (u[i] !== i) i = u[i] = u[u[i]];
      return i;
    };
  for (let i = 0; i < I.length; i += 3) {
    u[bul(I[i])] = bul(I[i + 1]);
    u[bul(I[i + 2])] = bul(I[i + 1]);
  }
  const s = new Map();
  for (let i = 0; i < n; i++) {
    const r = bul(i);
    s.set(r, (s.get(r) || 0) + 1);
  }
  const en = Math.max(...s.values()),
    J = I.filter((_, i) => s.get(bul(I[i - (i % 3)])) > en * 0.03);
  const mp = new Int32Array(n).fill(-1),
    Q = [];
  for (let i = 0; i < J.length; i++) {
    const v = J[i];
    if (mp[v] < 0) {
      mp[v] = Q.length / 3;
      Q.push(Vx[v * 3], Vx[v * 3 + 1], Vx[v * 3 + 2]);
    }
    J[i] = mp[v];
  }
  return { P: Float32Array.from(Q), I: Uint32Array.from(J) };
}
onmessage = async ({ data: m }) => {
  try {
    kaynak = m.kaynak || kaynak;
    if (m.t === "kes") {
      const b = new Uint8Array(await (await fetch(new URL("./ort/u2netp.onnx", import.meta.url))).arrayBuffer()),
        k = await ort.InferenceSession.create(b, { executionProviders: ["wasm"] }),
        r = await k.run({ [k.inputNames[0]]: new ort.Tensor("float32", m.g, [1, 3, 320, 320]) }),
        d = Float32Array.from(r[k.outputNames[0]].data.subarray(0, 102400));
      postMessage({ t: "kes", d }, [d.buffer]);
    } else if (m.t === "uret") {
      const t0 = performance.now();
      await yukle();
      const t1 = performance.now();
      uc = await hesapla(m.g);
      const t2 = performance.now();
      const y = await yuzey(m.N || 160);
      const t3 = performance.now();
      postMessage({ t: "ag", ...y, gpu, bilgi, sure: [t1 - t0, t2 - t1, t3 - t2].map(Math.round) }, [
        y.P.buffer,
        y.I.buffer,
      ]);
    } else if (m.t === "renk") {
      const c = await coz(m.P, "color", (v) => de("Renkler işleniyor", 0.85 + 0.14 * v));
      postMessage({ t: "renk", c }, [c.buffer]);
    }
  } catch (e) {
    console.error(e);
    postMessage({
      t: "hata",
      kul:
        e.kul ||
        (/memory|alloc|lost|OOM/i.test(e.message)
          ? "Telefonun belleği yetmedi. Açık uygulamaları kapatıp yeniden dene."
          : "Motor bu telefonda çalışmadı."),
      bilgi,
      ayr: e.kul ? "" : kisa(e),
    });
  }
};
