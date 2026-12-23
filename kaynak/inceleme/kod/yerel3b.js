// Telefondaki motorun sayfa tarafı: görseli hazırlar, ağı alır, dokuyu yazar
import * as THREE from "three";
import { cutout, simplify } from "./mesh.js";
import { benekSil } from "./benek.js";
let w = null,
  kilit = null;
const IZ = "motor.iz",
  izY = (v) => {
    try {
      v ? localStorage.setItem(IZ, v) : localStorage.removeItem(IZ);
    } catch {}
  };
export let sonIz = (() => {
  try {
    const v = localStorage.getItem(IZ);
    localStorage.removeItem(IZ);
    return v;
  } catch {
    return null;
  }
})();
export const bilgiMetni = (b) =>
  b
    ? [b.cek + " çekirdek", b.kart && "ekran kartı: " + b.kart, "bölünen adım: " + b.bolunen, b.not]
        .filter(Boolean)
        .join(" · ")
    : "";
const adres = () => window.MODEL_MOTOR + (tekCek() ? "&tek=1" : "");
const tekCek = () => {
  try {
    return localStorage.getItem("motor.tek") === "1";
  } catch {
    return false;
  }
};
// çok çekirdekle çalışırken sayfa kapandıysa bir daha tek çekirdekle dene
if (sonIz && /inceleniyor|başlatılıyor/.test(sonIz) && /[2-9] çekirdek/.test(sonIz))
  try {
    localStorage.setItem("motor.tek", "1");
  } catch {}
// çok çekirdek için sayfayı yalıt: ilk açılışta bir kez kendini yeniler
export function yalit() {
  if (self.crossOriginIsolated || !window.MODEL_YALITIM || !navigator.serviceWorker || !isSecureContext) return;
  let k = false;
  try {
    k = sessionStorage.getItem("yalit") === "1";
  } catch {
    return;
  }
  if (k) return;
  let dok = false;
  addEventListener("pointerdown", () => (dok = true), { once: true });
  navigator.serviceWorker
    .register(window.MODEL_YALITIM)
    .then(() => navigator.serviceWorker.ready)
    .then(() => {
      const git = () => {
        if (dok) return;
        if (document.documentElement.classList.contains("umk-bekle") || document.getElementById("umkTekrar")) {
          setTimeout(git, 700);
          return;
        }
        try {
          sessionStorage.setItem("yalit", "1");
        } catch {
          return;
        }
        location.reload();
      };
      setTimeout(git, 1200);
    })
    .catch(() => {});
}
export const motorVar = () =>
  !!window.MODEL_MOTOR && typeof Worker !== "undefined" && !!navigator.storage?.getDirectory;
export const indi = async () => {
  try {
    const k = await (await navigator.storage.getDirectory()).getDirectoryHandle("motor");
    await k.getFileHandle("triplane_q8.onnx.data.tamam");
    return true;
  } catch {
    return false;
  }
};
export async function motorSil() {
  w?.terminate();
  w = null;
  try {
    await (await navigator.storage.getDirectory()).removeEntry("motor", { recursive: true });
  } catch {}
}
// arka planı siler: saydam görsel varsa dokunmaz, yoksa küçük motor (U²-Net), olmazsa renk benzerliği
let kesW = null;
export async function arkaSil(blob) {
  kesW?.terminate();
  const b = await createImageBitmap(blob),
    k = Math.min(1, 1280 / Math.max(b.width, b.height)),
    c = document.createElement("canvas");
  c.width = Math.max(1, Math.round(b.width * k));
  c.height = Math.max(1, Math.round(b.height * k));
  const x = c.getContext("2d", { willReadFrequently: true });
  x.imageSmoothingQuality = "high";
  x.drawImage(b, 0, 0, c.width, c.height);
  const W = c.width,
    H = c.height,
    im = x.getImageData(0, 0, W, H),
    p = im.data;
  let sy = 0;
  for (let i = 3; i < p.length; i += 4 * 31) if (p[i] < 20) sy++;
  if (sy > (p.length / 124) * 0.03) return { c, yol: "saydam" };
  const q = document.createElement("canvas");
  q.width = q.height = 320;
  const y = q.getContext("2d", { willReadFrequently: true });
  y.imageSmoothingQuality = "high";
  y.drawImage(c, 0, 0, 320, 320);
  const d = y.getImageData(0, 0, 320, 320).data,
    g = new Float32Array(307200);
  let mx = 1;
  for (let i = 0; i < d.length; i++) if (i % 4 < 3 && d[i] > mx) mx = d[i];
  const O = [0.485, 0.456, 0.406],
    S = [0.229, 0.224, 0.225];
  for (let i = 0; i < 102400; i++) for (let j = 0; j < 3; j++) g[j * 102400 + i] = (d[i * 4 + j] / mx - O[j]) / S[j];
  let m = null;
  try {
    const w = (kesW = new Worker(adres(), { type: "module" }));
    try {
      m = (
        await new Promise((ok, no) => {
          const z = setTimeout(() => no(new Error("sure")), 60000);
          w.onmessage = ({ data: e }) => {
            clearTimeout(z);
            e.t === "kes" ? ok(e) : no(e);
          };
          w.onerror = (e) => {
            clearTimeout(z);
            no(e);
          };
          w.postMessage({ t: "kes", g }, [g.buffer]);
        })
      ).d;
    } finally {
      w.terminate();
      if (kesW === w) kesW = null;
    }
  } catch (e) {
    console.warn("kes", e);
  }
  if (!m) {
    const r = await cutout(blob, 1280);
    return { c: r.canvas, yol: "renk" };
  }
  let a = 1e9,
    e = -1e9;
  for (const v of m) {
    if (v < a) a = v;
    if (v > e) e = v;
  }
  const mk = y.createImageData(320, 320);
  for (let i = 0; i < 102400; i++) {
    let v = (m[i] - a) / (e - a || 1);
    v = Math.max(0, Math.min(1, (v - 0.25) / 0.5));
    mk.data[i * 4 + 3] = v * 255;
  }
  y.putImageData(mk, 0, 0);
  x.globalCompositeOperation = "destination-in";
  x.drawImage(q, 0, 0, W, H);
  x.globalCompositeOperation = "source-over";
  return { c, yol: "motor" };
}
// özne karenin %85'i, gri zemin
export function hazirla(c) {
  const x = c.getContext("2d", { willReadFrequently: true }),
    W = c.width,
    H = c.height,
    p = x.getImageData(0, 0, W, H).data;
  let a = W,
    b = H,
    e = -1,
    f = -1,
    n = 0;
  for (let y = 0; y < H; y++)
    for (let i = 0; i < W; i++)
      if (p[(y * W + i) * 4 + 3] > 100) {
        n++;
        if (i < a) a = i;
        if (i > e) e = i;
        if (y < b) b = y;
        if (y > f) f = y;
      }
  if (n < W * H * 0.004)
    throw { kul: "Fotoğrafta nesne ayırt edilemedi. Nesnenin tamamı görünen başka bir fotoğraf dene." };
  const w_ = e - a + 1,
    h = f - b + 1,
    s = Math.max(w_, h) / 0.85,
    o = document.createElement("canvas");
  o.width = o.height = 512;
  const g = o.getContext("2d", { willReadFrequently: true }),
    k = 512 / s;
  g.imageSmoothingQuality = "high";
  g.drawImage(c, a, b, w_, h, 256 - (w_ * k) / 2, 256 - (h * k) / 2, w_ * k, h * k);
  const q = g.getImageData(0, 0, 512, 512).data,
    t = new Float32Array(3 * 512 * 512),
    ma = new Uint8Array(262144);
  for (let i = 0; i < 262144; i++) {
    const A = q[i * 4 + 3] / 255;
    ma[i] = A > 0.5 ? 1 : 0;
    for (let j = 0; j < 3; j++) t[j * 262144 + i] = (q[i * 4 + j] / 255) * A + 0.5 * (1 - A);
  }
  return {
    t,
    ma,
    src: { p, W, H },
    al: (X, Y) => [a + (X - (256 - (w_ * k) / 2)) / k, b + (Y - (256 - (h * k) / 2)) / k],
  };
}
// motorun ön kamerası: uzaklık 1.9, görüş açısı 40°, yarıçap 0.87
const FK = 1 / Math.tan((20 * Math.PI) / 180),
  RK = 0.87,
  CK = 1.9;
const bak = (x, y, z) => {
  const d = CK - x * RK;
  return [((FK * y * RK) / d + 1) * 256, (1 - (FK * z * RK) / d) * 256, d];
};
function fotoYansit(p, no, ix, H) {
  const Z = new Float32Array(262144).fill(1e9),
    V = new Float32Array(p.count * 3);
  for (let i = 0; i < p.count; i++) V.set(bak(p.getX(i), p.getY(i), p.getZ(i)), i * 3);
  for (let f = 0; f < ix.length; f += 3) {
    const [a, b, c] = [ix[f] * 3, ix[f + 1] * 3, ix[f + 2] * 3],
      x0 = Math.max(0, Math.floor(Math.min(V[a], V[b], V[c]))),
      x1 = Math.min(511, Math.ceil(Math.max(V[a], V[b], V[c]))),
      y0 = Math.max(0, Math.floor(Math.min(V[a + 1], V[b + 1], V[c + 1]))),
      y1 = Math.min(511, Math.ceil(Math.max(V[a + 1], V[b + 1], V[c + 1]))),
      D = (V[b] - V[a]) * (V[c + 1] - V[a + 1]) - (V[c] - V[a]) * (V[b + 1] - V[a + 1]);
    if (Math.abs(D) < 1e-9) continue;
    for (let y = y0; y <= y1; y++)
      for (let x = x0; x <= x1; x++) {
        const u = ((x + 0.5 - V[a]) * (V[c + 1] - V[a + 1]) - (V[c] - V[a]) * (y + 0.5 - V[a + 1])) / D,
          v = ((V[b] - V[a]) * (y + 0.5 - V[a + 1]) - (x + 0.5 - V[a]) * (V[b + 1] - V[a + 1])) / D;
        if (u < -0.001 || v < -0.001 || u + v > 1.001) continue;
        const z = V[a + 2] + u * (V[b + 2] - V[a + 2]) + v * (V[c + 2] - V[a + 2]);
        if (z < Z[y * 512 + x]) Z[y * 512 + x] = z;
      }
  }
  const kut = (t) => {
      let a = 512,
        b = 512,
        c = -1,
        d = -1;
      for (let i = 0; i < 262144; i++)
        if (t(i)) {
          const x = i & 511,
            y = i >> 9;
          if (x < a) a = x;
          if (x > c) c = x;
          if (y < b) b = y;
          if (y > d) d = y;
        }
      return [a, b, c + 1, d + 1];
    },
    A = kut((i) => Z[i] < 1e8),
    B = kut((i) => H.ma[i]),
    sx = (B[2] - B[0]) / (A[2] - A[0]),
    sy = (B[3] - B[1]) / (A[3] - A[1]),
    es = (X, Y) => [B[0] + (X - A[0]) * sx, B[1] + (Y - A[1]) * sy];
  let ke = 0,
    bi = 0;
  for (let i = 0; i < 262144; i++) {
    const [x, y] = es((i & 511) + 0.5, (i >> 9) + 0.5),
      m = x >= 0 && y >= 0 && x < 512 && y < 512 && H.ma[(y | 0) * 512 + (x | 0)],
      z = Z[i] < 1e8;
    if (m && z) ke++;
    if (m || z) bi++;
  }
  const uy = ke / (bi || 1);
  if (uy < 0.82 || sx < 0.7 || sx > 1.4 || sy < 0.7 || sy > 1.4) return { uy, f: null };
  // kenardan içeride kalan bölge
  let M = H.ma;
  for (let t = 0; t < 5; t++) {
    const N = new Uint8Array(262144);
    for (let y = 1; y < 511; y++)
      for (let x = 1; x < 511; x++) {
        const i = y * 512 + x;
        N[i] = M[i] & M[i - 1] & M[i + 1] & M[i - 512] & M[i + 512];
      }
    M = N;
  }
  const { p: P, W, H: h } = H.src,
    ss = (a, b, x) => {
      x = Math.max(0, Math.min(1, (x - a) / (b - a)));
      return x * x * (3 - 2 * x);
    };
  return {
    uy,
    f: (x, y, z, nx, ny, nz) => {
      const [X, Y, d] = bak(x, y, z);
      const c = (nx * (CK - x * RK) - ny * y * RK - nz * z * RK) / Math.hypot(CK - x * RK, y * RK, z * RK),
        w = ss(0.22, 0.6, c);
      if (w <= 0) return null;
      const i = (Y | 0) * 512 + (X | 0);
      if (X < 1 || Y < 1 || X >= 511 || Y >= 511) return null;
      let en = 1e9;
      for (const o of [0, -1, 1, -512, 512]) if (Z[i + o] < en) en = Z[i + o];
      if (d > en + 0.03) return null;
      const [U, T] = es(X, Y);
      if (U < 0 || T < 0 || U >= 512 || T >= 512 || !M[(T | 0) * 512 + (U | 0)]) return null;
      const [a, b] = H.al(U, T),
        A = Math.max(0, Math.min(W - 1.001, a - 0.5)),
        B_ = Math.max(0, Math.min(h - 1.001, b - 0.5)),
        k = A | 0,
        l = B_ | 0,
        fx = A - k,
        fy = B_ - l,
        r = [0, 0, 0, w];
      for (let q = 0; q < 3; q++) {
        const o = (l * W + k) * 4 + q;
        r[q] = (P[o] * (1 - fx) + P[o + 4] * fx) * (1 - fy) + (P[o + W * 4] * (1 - fx) + P[o + W * 4 + 4] * fx) * fy;
      }
      return r;
    },
  };
}
const iste = (m, ak, sig, is) =>
  new Promise((ok, no) => {
    w ||= new Worker(adres(), { type: "module" });
    const bit = () => {
        w && (w.onmessage = w.onerror = null);
        sig?.removeEventListener("abort", ip);
      },
      ip = () => {
        w.terminate();
        bit();
        w = null;
        no(new DOMException("iptal", "AbortError"));
      };
    sig?.addEventListener("abort", ip);
    w.onerror = (e) => {
      bit();
      w?.terminate();
      w = null;
      no({ kul: "Motor açılamadı. Sayfayı yenileyip yeniden dene.", ayr: e.message });
    };
    w.onmessage = ({ data: d }) => {
      if (d.t === "is") {
        izY([d.m, bilgiMetni(d.b)].filter(Boolean).join(" · "));
        is(d.m, d.v);
      } else {
        bit();
        if (d.t === "hata") {
          w?.terminate();
          w = null;
          no(d);
        } else ok(d);
      }
    };
    w.postMessage(m, ak);
  });
export async function fotodan3b(blob, { N = 160, ucgen = 24000, tex = 1024, sig } = {}, is = () => {}) {
  is("Fotoğraf hazırlanıyor", 0.01);
  sonIz = null;
  try {
    kilit = await navigator.wakeLock?.request("screen");
  } catch {}
  try {
    return await uret_(blob, { N, ucgen, tex, sig }, is);
  } finally {
    izY("");
    kilit?.release?.();
    kilit = null;
  }
}
async function uret_(blob, { N, ucgen, tex, sig }, is) {
  navigator.storage.persist?.();
  const kes = blob instanceof HTMLCanvasElement ? blob : (await arkaSil(blob)).c,
    H = hazirla(kes),
    t = H.t;
  const r = await iste({ t: "uret", g: t, N, kaynak: window.MODEL_KAYNAK }, [t.buffer], sig, is);
  const zr = performance.now();
  is("Ağ sadeleştiriliyor", 0.83);
  let g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.BufferAttribute(r.P, 3));
  g.setIndex(new THREE.BufferAttribute(r.I, 1));
  const m = new THREE.Mesh(g);
  if (r.I.length / 3 > ucgen) await simplify(m, ucgen / (r.I.length / 3));
  g = m.geometry;
  g.computeVertexNormals();
  // her üçgen çifti dokuda bir kare alır
  const p = g.attributes.position,
    no = g.attributes.normal,
    ix = g.index.array,
    T = ix.length / 3,
    k = Math.ceil(Math.sqrt(Math.ceil(T / 2))),
    s = Math.floor(tex / k),
    Q = new Float32Array(tex * tex * 3).fill(9),
    QN = new Float32Array(tex * tex * 3),
    YN = fotoYansit(p, no, ix, H),
    P = new Float32Array(T * 9),
    Nn = new Float32Array(T * 9),
    U = new Float32Array(T * 6);
  const at = (i, o) => {
      o[0] = p.getX(i);
      o[1] = p.getY(i);
      o[2] = p.getZ(i);
    },
    A = [0, 0, 0],
    B = [0, 0, 0],
    C = [0, 0, 0];
  for (let f = 0; f < T; f++) {
    const c = f >> 1,
      X = (c % k) * s,
      Y = ((c / k) | 0) * s,
      ust = f & 1,
      z = s - 6;
    at(ix[f * 3], A);
    at(ix[f * 3 + 1], B);
    at(ix[f * 3 + 2], C);
    const kr = ust
      ? [
          [s - 1.5, s - 1.5],
          [s - 1.5 - z, s - 1.5],
          [s - 1.5, s - 1.5 - z],
        ]
      : [
          [1.5, 1.5],
          [1.5 + z, 1.5],
          [1.5, 1.5 + z],
        ];
    for (let q = 0; q < 3; q++) {
      const v = ix[f * 3 + q];
      P[f * 9 + q * 3] = p.getX(v);
      P[f * 9 + q * 3 + 1] = p.getY(v);
      P[f * 9 + q * 3 + 2] = p.getZ(v);
      Nn[f * 9 + q * 3] = no.getX(v);
      Nn[f * 9 + q * 3 + 1] = no.getY(v);
      Nn[f * 9 + q * 3 + 2] = no.getZ(v);
      U[f * 6 + q * 2] = (X + kr[q][0]) / tex;
      U[f * 6 + q * 2 + 1] = (Y + kr[q][1]) / tex;
    }
    for (let y = 0; y < s; y++)
      for (let x = 0; x < s; x++) {
        if (x + y >= s - 1 !== !!ust) continue;
        let u = (x + 0.5 - kr[0][0]) / (kr[1][0] - kr[0][0]),
          v = (y + 0.5 - kr[0][1]) / (kr[2][1] - kr[0][1]);
        u = Math.max(0, Math.min(1, u));
        v = Math.max(0, Math.min(1 - u, v));
        const i = ((Y + y) * tex + X + x) * 3;
        for (let q = 0; q < 3; q++) {
          Q[i + q] = A[q] + (B[q] - A[q]) * u + (C[q] - A[q]) * v;
          QN[i + q] = Nn[f * 9 + q] * (1 - u - v) + Nn[f * 9 + 3 + q] * u + Nn[f * 9 + 6 + q] * v;
        }
      }
  }
  // rengi her üçgende 15 noktada sor, arayı doldur: motorun renk ızgarası bundan çok daha kaba
  const n4 = 4,
    NK = 15,
    D = new Float32Array(T * NK * 3);
  for (let f = 0; f < T; f++) {
    let j = f * NK * 3;
    for (let b = 0; b <= n4; b++)
      for (let a = 0; a <= n4 - b; a++)
        for (let q = 0; q < 3; q++)
          D[j++] =
            P[f * 9 + q] + ((P[f * 9 + 3 + q] - P[f * 9 + q]) * a) / n4 + ((P[f * 9 + 6 + q] - P[f * 9 + q]) * b) / n4;
  }
  const ko = D.slice(),
    z1 = performance.now(),
    { c } = await iste({ t: "renk", P: D }, [D.buffer], sig, is),
    z2 = performance.now(),
    ben = benekSil(ko, c),
    z3 = performance.now();
  const nk = (a, b) => b * (n4 + 1) - (b * (b - 1)) / 2 + a;
  const cv = document.createElement("canvas");
  cv.width = cv.height = tex;
  const x = cv.getContext("2d"),
    im = x.createImageData(tex, tex);
  for (let f = 0; f < T; f++) {
    const cc = f >> 1,
      X0 = (cc % k) * s,
      Y0 = ((cc / k) | 0) * s,
      ust = f & 1,
      z = s - 6;
    for (let yy = 0; yy < s; yy++)
      for (let xx = 0; xx < s; xx++) {
        if (xx + yy >= s - 1 !== !!ust) continue;
        const i = (Y0 + yy) * tex + X0 + xx;
        let u = (ust ? s - 1.5 - xx - 0.5 : xx + 0.5 - 1.5) / z,
          v = (ust ? s - 1.5 - yy - 0.5 : yy + 0.5 - 1.5) / z;
        u = Math.max(0, Math.min(1, u));
        v = Math.max(0, Math.min(1 - u, v));
        const uu = u * n4,
          vv = v * n4,
          a = Math.min(n4 - 1, uu | 0),
          b = Math.min(n4 - 1 - a, vv | 0),
          fu = uu - a,
          fv = vv - b,
          te = fu + fv > 1 && a + b < n4 - 1,
          j0 = (f * NK + (te ? nk(a + 1, b + 1) : nk(a, b))) * 3,
          j1 = (f * NK + (te ? nk(a, b + 1) : nk(a + 1, b))) * 3,
          j2 = (f * NK + (te ? nk(a + 1, b) : nk(a, b + 1))) * 3,
          w1 = te ? 1 - fu : fu,
          w2 = te ? 1 - fv : fv;
        const y = YN.f?.(Q[i * 3], Q[i * 3 + 1], Q[i * 3 + 2], QN[i * 3], QN[i * 3 + 1], QN[i * 3 + 2]);
        for (let q = 0; q < 3; q++) {
          let v = (c[j0 + q] * (1 - w1 - w2) + c[j1 + q] * w1 + c[j2 + q] * w2) * 255;
          if (y) v += (y[q] - v) * y[3];
          im.data[i * 4 + q] = Math.max(0, Math.min(255, v));
        }
      }
  }
  for (let i = 3; i < im.data.length; i += 4) im.data[i] = 255;
  x.putImageData(im, 0, 0);
  const tx = new THREE.CanvasTexture(cv);
  tx.colorSpace = THREE.SRGBColorSpace;
  tx.flipY = false;
  tx.generateMipmaps = false;
  tx.minFilter = THREE.LinearFilter;
  const yer = (a) => {
    for (let i = 0; i < a.length; i += 3) {
      const X = a[i],
        Y = a[i + 1],
        Z = a[i + 2];
      a[i] = Y;
      a[i + 1] = Z;
      a[i + 2] = X;
    }
    return a;
  }; // motor: ön +x, yukarı +z
  const y = new THREE.BufferGeometry();
  y.setAttribute("position", new THREE.BufferAttribute(yer(P), 3));
  y.setAttribute("normal", new THREE.BufferAttribute(yer(Nn), 3));
  y.setAttribute("uv", new THREE.BufferAttribute(U, 2));
  y.setIndex(Array.from({ length: T * 3 }, (_, i) => i));
  y.computeBoundingBox();
  const b = y.boundingBox,
    S = b.getSize(new THREE.Vector3()),
    O = b.getCenter(new THREE.Vector3());
  y.translate(-O.x, -b.min.y, -O.z);
  y.scale(1 / Math.max(S.x, S.y, S.z), 1 / Math.max(S.x, S.y, S.z), 1 / Math.max(S.x, S.y, S.z));
  const mt = new THREE.MeshStandardMaterial({ map: tx, roughness: 0.75, metalness: 0 });
  mt.name = "Foto";
  const M = new THREE.Mesh(y, mt);
  M.name = "Model";
  const G = new THREE.Group();
  G.add(M);
  G.userData = {
    bulut: 1,
    motor: {
      gpu: r.gpu,
      sure: r.sure,
      son: [z1 - zr, z2 - z1, z3 - z2, performance.now() - z3],
      benek: ben,
      bilgi: r.bilgi,
      uyum: YN.uy,
      foto: !!YN.f,
    },
  };
  return G;
}
