// Çizimden 3B: tamamı cihazda. Çizginin içi bulunur, hacim denklemle şişirilir (ya da kalınlaştırılır / döndürülür), renkler modele geçer.
import * as THREE from "three";
import { simplify } from "./mesh.js";
export const DELIK = "#7fd4ff"; // "delik" kovasının rengi
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const bulanik = (a, W, H, r, t = 2) => {
  let s = Float32Array.from(a),
    d = new Float32Array(a.length);
  for (let k = 0; k < t; k++) {
    for (let y = 0; y < H; y++) {
      let q = 0;
      for (let x = -r; x <= r; x++) q += s[y * W + cl(x, 0, W - 1)];
      for (let x = 0; x < W; x++) {
        d[y * W + x] = q / (2 * r + 1);
        q += s[y * W + Math.min(W - 1, x + r + 1)] - s[y * W + Math.max(0, x - r)];
      }
    }
    for (let x = 0; x < W; x++) {
      let q = 0;
      for (let y = -r; y <= r; y++) q += d[cl(y, 0, H - 1) * W + x];
      for (let y = 0; y < H; y++) {
        s[y * W + x] = q / (2 * r + 1);
        q += d[Math.min(H - 1, y + r + 1) * W + x] - d[Math.max(0, y - r) * W + x];
      }
    }
  }
  return s;
};
const genis = (m, W, H, r) => {
  let a = m;
  for (let k = 0; k < r; k++) {
    const b = a.slice();
    for (let y = 1; y < H - 1; y++)
      for (let x = 1; x < W - 1; x++) {
        const i = y * W + x;
        if (
          !a[i] &&
          (a[i - 1] ||
            a[i + 1] ||
            a[i - W] ||
            a[i + W] ||
            (k & 1 && (a[i - W - 1] || a[i - W + 1] || a[i + W - 1] || a[i + W + 1])))
        )
          b[i] = 1;
      }
    a = b;
  }
  return a;
};
const daral = (m, W, H, r) => {
  const t = m.map((v) => (v ? 0 : 1)),
    g = genis(t, W, H, r);
  return g.map((v) => (v ? 0 : 1));
};
const sel = (dolu, W, H, bas) => {
  const g = new Uint8Array(W * H),
    st = [];
  for (const i of bas)
    if (!dolu[i] && !g[i]) {
      g[i] = 1;
      st.push(i);
    }
  while (st.length) {
    const i = st.pop(),
      x = i % W,
      y = (i / W) | 0;
    if (x && !g[i - 1] && !dolu[i - 1]) {
      g[i - 1] = 1;
      st.push(i - 1);
    }
    if (x < W - 1 && !g[i + 1] && !dolu[i + 1]) {
      g[i + 1] = 1;
      st.push(i + 1);
    }
    if (y && !g[i - W] && !dolu[i - W]) {
      g[i - W] = 1;
      st.push(i - W);
    }
    if (y < H - 1 && !g[i + W] && !dolu[i + W]) {
      g[i + W] = 1;
      st.push(i + W);
    }
  }
  return g;
};
// ∇²h = -1, kenarda 0
const poisson = (m, W, H, t) => {
  const h = new Float32Array(W * H),
    w = 1.92;
  for (let k = 0; k < t; k++)
    for (let c = 0; c < 2; c++)
      for (let y = 1; y < H - 1; y++)
        for (let x = 1 + ((y + c) & 1); x < W - 1; x += 2) {
          const i = y * W + x;
          if (m[i]) h[i] += w * ((h[i - 1] + h[i + 1] + h[i - W] + h[i + W] + 1) * 0.25 - h[i]);
        }
  return h;
};
const uzak = (m, W, H) => {
  const d = new Float32Array(W * H).fill(1e6),
    D = Math.SQRT2;
  for (let i = 0; i < d.length; i++) if (m[i]) d[i] = 0;
  for (let y = 1; y < H - 1; y++)
    for (let x = 1; x < W - 1; x++) {
      const i = y * W + x;
      d[i] = Math.min(d[i], d[i - 1] + 1, d[i - W] + 1, d[i - W - 1] + D, d[i - W + 1] + D);
    }
  for (let y = H - 2; y > 0; y--)
    for (let x = W - 2; x > 0; x--) {
      const i = y * W + x;
      d[i] = Math.min(d[i], d[i + 1] + 1, d[i + W] + 1, d[i + W + 1] + D, d[i + W - 1] + D);
    }
  return d;
};
// çizimi oku: çizgi, dolu alan, delik, renkler
export function oku(kn, { foto = false, G = 250 } = {}) {
  const k0 = Math.min(1, 900 / Math.max(kn.width, kn.height)),
    TW = Math.round(kn.width * k0),
    TH = Math.round(kn.height * k0),
    c = document.createElement("canvas");
  c.width = TW;
  c.height = TH;
  const x = c.getContext("2d", { willReadFrequently: true });
  x.fillStyle = "#fff";
  x.fillRect(0, 0, TW, TH);
  x.imageSmoothingQuality = "high";
  x.drawImage(kn, 0, 0, TW, TH);
  const p = x.getImageData(0, 0, TW, TH).data,
    L = new Float32Array(TW * TH),
    n = TW * TH;
  for (let i = 0; i < n; i++) L[i] = p[i * 4] * 0.3 + p[i * 4 + 1] * 0.59 + p[i * 4 + 2] * 0.11;
  const yer = foto ? bulanik(L, TW, TH, Math.round(TW / 14), 2) : null;
  const ink = new Uint8Array(n),
    kagit = new Uint8Array(n),
    dl = new Uint8Array(n),
    [d0, d1, d2] = [127, 212, 255];
  for (let i = 0; i < n; i++) {
    const r = p[i * 4],
      g = p[i * 4 + 1],
      b = p[i * 4 + 2],
      s = Math.max(r, g, b) - Math.min(r, g, b);
    if (!foto && Math.abs(r - d0) + Math.abs(g - d1) + Math.abs(b - d2) < 26) {
      dl[i] = 1;
      continue;
    }
    const ref = foto ? yer[i] : 255;
    if (foto ? L[i] > ref - 14 && s < 46 : L[i] > 232 && s < 20) kagit[i] = 1;
    else if (foto ? L[i] < ref - 22 && s < 70 : L[i] < 70 && s < 40) ink[i] = 1;
  }
  // bölge ızgarası
  const k = G / Math.max(TW, TH),
    W = Math.round(TW * k) + 8,
    H = Math.round(TH * k) + 8,
    A = W * H,
    I = new Uint8Array(A),
    D = new Uint8Array(A),
    K = new Uint8Array(A),
    NK = new Uint8Array(A);
  for (let y = 0; y < H; y++)
    for (let q = 0; q < W; q++) {
      const x0 = cl(Math.floor((q - 4) / k), 0, TW - 1),
        x1 = cl(Math.ceil((q - 3) / k), 1, TW),
        y0 = cl(Math.floor((y - 4) / k), 0, TH - 1),
        y1 = cl(Math.ceil((y - 3) / k), 1, TH),
        i = y * W + q;
      if (q < 4 || y < 4 || q >= W - 4 || y >= H - 4) {
        K[i] = 1;
        continue;
      }
      let a = 0,
        b = 0,
        e = 0,
        t = 0;
      for (let v = y0; v < y1; v++)
        for (let u = x0; u < x1; u++) {
          const j = v * TW + u;
          a += ink[j];
          b += dl[j];
          e += kagit[j];
          t++;
        }
      D[i] = b > t * 0.5 ? 1 : 0;
      NK[i] = a > t * 0.35 ? 1 : 0;
      K[i] = e > t * 0.62 ? 1 : 0;
      I[i] = !K[i] && !D[i] ? 1 : 0;
    }
  // küçük kopuklukları kapatıp dışı doldur
  const kenar = [];
  for (let q = 0; q < W; q++) kenar.push(q, (H - 1) * W + q);
  for (let y = 0; y < H; y++) kenar.push(y * W, y * W + W - 1);
  let en = null;
  for (const r of [0, 2, 4, 6]) {
    const g = r ? genis(I, W, H, r) : I,
      dis = sel(g, W, H, kenar);
    let ic = dis.map((v) => (v ? 0 : 1));
    if (r) ic = daral(ic, W, H, r);
    for (let i = 0; i < A; i++) if (I[i]) ic[i] = 1;
    const say = ic.reduce((a, v) => a + v, 0);
    if (!en || say > en.say * 1.25 + 40) en = { ic, say };
  }
  let M = en.ic;
  for (let i = 0; i < A; i++) if (D[i]) M[i] = 0;
  let dolu = 0;
  for (let y = 2; y < H - 2; y++)
    for (let q = 2; q < W - 2; q++) {
      const i = y * W + q;
      if (!M[i]) continue;
      if (K[i]) {
        dolu++;
        continue;
      }
      if (NK[i]) continue;
      let u = 0;
      for (let b = -2; b < 3 && !u; b++)
        for (let a = -2; a < 3; a++)
          if (NK[i + b * W + a]) {
            u = 1;
            break;
          }
      if (!u) dolu++;
    }
  if (en.say < 30) throw { kul: "Çizim bulunamadı. Nesnenin dış çizgisini kapalı bir şekil olarak çiz." };
  const ince = dolu < en.say * 0.12;
  if (ince) M = genis(M, W, H, 1);
  // çok küçük lekeleri at
  {
    const g = new Uint8Array(A);
    let enb = 0;
    const L2 = [];
    for (let s = 0; s < A; s++) {
      if (!M[s] || g[s]) continue;
      const st = [s],
        l = [];
      g[s] = 1;
      while (st.length) {
        const i = st.pop();
        l.push(i);
        for (const j of [i - 1, i + 1, i - W, i + W])
          if (j >= 0 && j < A && M[j] && !g[j]) {
            g[j] = 1;
            st.push(j);
          }
      }
      L2.push(l);
      enb = Math.max(enb, l.length);
    }
    for (const l of L2) if (l.length < Math.max(8, enb * 0.004)) for (const i of l) M[i] = 0;
  }
  if (M.reduce((a, v) => a + v, 0) < 12 || (dolu < 12 && !NK.some((v) => v)))
    throw { kul: "Çizimde dolu alan kalmamış. Delik boyasını azalt ya da nesnenin dış çizgisini çiz." };
  // iç çizgi: dış kenardan içeride kalan mürekkep
  const du = uzak(
      M.map((v) => (v ? 0 : 1)),
      W,
      H,
    ),
    icC = new Uint8Array(A);
  for (let i = 0; i < A; i++) {
    const u = (((i % W) - 4) / k) | 0,
      v = ((((i / W) | 0) - 4) / k) | 0;
    if (M[i] && du[i] > 3 && I[i] && u >= 0 && v >= 0 && u < TW && v < TH) {
      let a = 0,
        t = 0;
      const s = Math.ceil(1 / k);
      for (let y = v; y < Math.min(TH, v + s); y++)
        for (let q = u; q < Math.min(TW, u + s); q++) {
          a += ink[y * TW + q];
          t++;
        }
      if (a > t * 0.4) icC[i] = 1;
    }
  }
  // çizgi kalınlığı (hücre): mürekkebin kendi iç uzaklığının ortancası
  const ku = uzak(
      NK.map((v) => (v ? 0 : 1)),
      W,
      H,
    ),
    kl = [];
  for (let i = 0; i < A; i++)
    if (NK[i] && M[i] && ku[i] >= ku[i - 1] && ku[i] >= ku[i + 1] && ku[i] >= ku[i - W] && ku[i] >= ku[i + W])
      kl.push(ku[i]);
  kl.sort((a, b) => a - b);
  const kal = Math.min(6, Math.max(1.5, (kl[kl.length >> 1] || 1) * 2));
  return { c, p, TW, TH, k, W, H, M, icC, ink, kagit, dl, du, ince, kal };
}
// renkler: ön yüz çizimin kendisi, arka yüz çizgisiz hâli
function dokular(o, ana, cizgi) {
  const { TW, TH, p, ink, kagit, dl } = o,
    n = TW * TH,
    R = new THREE.Color(ana),
    an = [R.r, R.g, R.b].map((v) => Math.round((v <= 0.0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - 0.055) * 255)),
    F = new Uint8ClampedArray(n * 4),
    B = new Uint8ClampedArray(n * 4),
    bos = new Uint8Array(n);
  for (let i = 0; i < n; i++) {
    const kg = kagit[i] || dl[i];
    for (let q = 0; q < 3; q++) F[i * 4 + q] = B[i * 4 + q] = kg ? an[q] : p[i * 4 + q];
    F[i * 4 + 3] = B[i * 4 + 3] = 255;
    if (ink[i]) bos[i] = 1;
  }
  // yumuşak çizgi kenarları da boş say
  let g = genis(bos, TW, TH, 2);
  for (let t = 0; t < 60; t++) {
    let kaldi = 0;
    const y = g.slice();
    for (let i = TW; i < n - TW; i++) {
      if (!g[i]) continue;
      let r = 0,
        e = 0,
        b = 0,
        w = 0;
      for (const j of [i - 1, i + 1, i - TW, i + TW])
        if (!g[j]) {
          r += B[j * 4];
          e += B[j * 4 + 1];
          b += B[j * 4 + 2];
          w++;
        }
      if (w) {
        B[i * 4] = r / w;
        B[i * 4 + 1] = e / w;
        B[i * 4 + 2] = b / w;
        y[i] = 0;
      } else kaldi++;
    }
    g = y;
    if (!kaldi) break;
  }
  if (!cizgi) F.set(B);
  else if (!o.ince) {
    const cizK = genis(bos, TW, TH, 2);
    for (let y = 0; y < TH; y++)
      for (let q = 0; q < TW; q++) {
        const i = y * TW + q;
        if (!cizK[i]) continue;
        const a = (q * o.k + 4) | 0,
          b = (y * o.k + 4) | 0;
        if (o.du[b * o.W + a] < o.kal * 1.7 + 1.2) for (let e = 0; e < 3; e++) F[i * 4 + e] = B[i * 4 + e];
      }
  }
  const c = document.createElement("canvas");
  c.width = TW * 2;
  c.height = TH;
  const x = c.getContext("2d");
  x.putImageData(new ImageData(F, TW, TH), 0, 0);
  x.putImageData(new ImageData(B, TW, TH), TW, 0);
  return c;
}
// f(ızgara) → yüzey ağı
function ag(X, Y, Z, f) {
  const F = new Float32Array(X * Y * Z);
  for (let z = 0, i = 0; z < Z; z++) for (let y = 0; y < Y; y++) for (let x = 0; x < X; x++, i++) F[i] = f(x, y, z);
  const XY = X * Y,
    id = new Int32Array(F.length).fill(-1),
    V = [],
    T = [],
    co = [0, 1, X, X + 1, XY, XY + 1, XY + X, XY + X + 1],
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
  for (let z = 0; z < Z - 1; z++)
    for (let y = 0; y < Y - 1; y++)
      for (let x = 0; x < X - 1; x++) {
        const c = x + X * y + XY * z;
        let m = 0;
        for (let q = 0; q < 8; q++) if (F[c + co[q]] > 0) m |= 1 << q;
        if (!m || m === 255) continue;
        let a = 0,
          b = 0,
          d = 0,
          n = 0;
        for (const [u, v] of ed)
          if (((m >> u) & 1) !== ((m >> v) & 1)) {
            const p = F[c + co[u]],
              q = F[c + co[v]],
              t = p / (p - q);
            a += (u & 1) + ((v & 1) - (u & 1)) * t;
            b += ((u >> 1) & 1) + (((v >> 1) & 1) - ((u >> 1) & 1)) * t;
            d += (u >> 2) + ((v >> 2) - (u >> 2)) * t;
            n++;
          }
        id[c] = V.length / 3;
        V.push(x + a / n, y + b / n, z + d / n);
      }
  const e = (a, b, c, d, t) => {
    if (a < 0 || b < 0 || c < 0 || d < 0) return;
    T.push(...(t ? [a, b, c, a, c, d] : [a, c, b, a, d, c]));
  };
  for (let z = 1; z < Z - 1; z++)
    for (let y = 1; y < Y - 1; y++)
      for (let x = 1; x < X - 1; x++) {
        const c = x + X * y + XY * z,
          a = F[c] > 0;
        if (a !== F[c + 1] > 0) e(id[c - X - XY], id[c - XY], id[c], id[c - X], a);
        if (a !== F[c + X] > 0) e(id[c - 1 - XY], id[c - 1], id[c], id[c - XY], a);
        if (a !== F[c + XY] > 0) e(id[c - 1 - X], id[c - X], id[c], id[c - 1], a);
      }
  return [V, T];
}
const TAVAN = 5e6;
// biçim: 'sis' (yumuşak hacim) | 'duz' (levha) | 'don' (eksen çevresinde)
export async function cizimden(
  kn,
  { bicim = "sis", kalin = 0.5, ana = "#c9c2b6", cizgi = true, foto = false, G = 250, ucgen = 26000 } = {},
  is = () => {},
) {
  is("Çizim okunuyor", 0.1);
  await new Promise((r) => setTimeout(r, 20));
  const o = oku(kn, { foto, G }),
    { W, H, M, icC, du, k, TW, TH } = o;
  let x0 = W,
    y0 = H,
    x1 = 0,
    y1 = 0,
    mx = 0;
  for (let i = 0; i < M.length; i++)
    if (M[i]) {
      const x = i % W,
        y = (i / W) | 0;
      x0 = Math.min(x0, x);
      x1 = Math.max(x1, x);
      y0 = Math.min(y0, y);
      y1 = Math.max(y1, y);
      mx = Math.max(mx, du[i]);
    }
  const X = x1 - x0 + 7,
    Y = y1 - y0 + 7,
    ox = x0 - 3,
    oy = y0 - 3;
  is("Hacim hesaplanıyor", 0.35);
  await new Promise((r) => setTimeout(r, 20));
  // dışarıda eksi, içeride artı uzaklık
  const dd = uzak(M, W, H),
    sd = bulanik(
      Float32Array.from(M, (m, i) => (m ? Math.min(du[i], 40) - 0.5 : -(Math.min(dd[i], 8) - 0.5))),
      W,
      H,
      1,
      2,
    );
  let f, Z, zc;
  const S = (a, x, y) => a[(y + oy) * W + x + ox];
  if (bicim === "don") {
    // her satırın eksenden uzaklığı
    let cx = 0,
      n = 0;
    for (let y = y0; y <= y1; y++) {
      let a = 1e9,
        b = -1;
      for (let x = x0; x <= x1; x++)
        if (M[y * W + x]) {
          a = Math.min(a, x);
          b = x;
        }
      if (b >= 0) {
        const w = b - a + 1;
        cx += ((a + b) / 2) * w;
        n += w;
      }
    }
    cx = cx / n - ox;
    // yarısı çizilmişse eksen düz kenardır: satır uçları bir yanda hizalı, öbür yanda değişken
    const uc = [];
    for (let y = 0; y < Y; y++) {
      let a = -1,
        b = -1;
      for (let x = 0; x < X; x++)
        if (S(M, x, y)) {
          if (a < 0) a = x;
          b = x;
        }
      if (a >= 0) uc.push([a, b]);
    }
    const ort = (q) => uc.reduce((t, u) => t + u[q], 0) / uc.length,
      sap = (q) => {
        const m = ort(q);
        return Math.sqrt(uc.reduce((t, u) => t + (u[q] - m) ** 2, 0) / uc.length);
      },
      sa = sap(0),
      sb = sap(1),
      gen = Math.max(...uc.map((u) => u[1])) - Math.min(...uc.map((u) => u[0])) + 1;
    let yan = 0;
    if (o.ince) {
      const u0 =
          [...uc.slice(0, 3), ...uc.slice(-3)].reduce((t, u) => t + (u[0] + u[1]) / 2, 0) / Math.min(6, uc.length * 2),
        m = (ort(0) + ort(1)) / 2;
      if (gen > 12 && Math.abs(u0 - m) > gen * 0.12) yan = u0 < m ? 1 : -1;
    } else if (sb > gen * 0.05 && sa < Math.min(sb * 0.3, gen * 0.05)) yan = 1;
    else if (sa > gen * 0.05 && sb < Math.min(sa * 0.3, gen * 0.05)) yan = -1;
    if (yan) cx = yan > 0 ? Math.min(...uc.map((u) => u[0])) - 0.5 : Math.max(...uc.map((u) => u[1])) + 0.5;
    const R = new Float32Array(Y).fill(-1);
    for (let y = 0; y < Y; y++) {
      let a = 0,
        b = 0;
      for (let x = 0; x < X; x++)
        if (S(M, x, y)) {
          const d = x - cx;
          if (d > 0) a = Math.max(a, d + 0.5);
          else b = Math.max(b, 0.5 - d);
        }
      R[y] = a || b ? (a && b && !yan ? (a + b) / 2 : Math.max(a, b)) : -1.5;
    }
    {
      // kenarı çizimin kendi çözünürlüğünde ölç: ızgara basamakları halka yapmasın
      const cT = (cx + ox - 4 + 0.5) / k;
      for (let y = 0; y < Y; y++) {
        if (R[y] <= 0) continue;
        let t = 0,
          n = 0;
        const v0 = Math.max(0, Math.round((y + oy - 4) / k)),
          v1 = Math.min(TH, Math.round((y + oy - 3) / k));
        for (let v = v0; v < v1; v++) {
          let a = -1,
            b = -1;
          for (let q = 0; q < TW; q++) {
            const i = v * TW + q;
            if (!o.kagit[i] && !o.dl[i] && M[(y + oy) * W + cl(Math.floor(q * k + 4), 0, W - 1)]) {
              if (a < 0) a = q;
              b = q;
            }
          }
          if (a < 0) continue;
          const l = (cT - a) * k,
            r = (b + 1 - cT) * k;
          t += l > 1 && r > 1 && !yan ? (l + r) / 2 : Math.max(l, r);
          n++;
        }
        if (n && Math.abs(t / n - R[y]) < 2.5) R[y] = t / n;
      }
    }
    const R2 = R.map((v, y) => {
        let s = 0,
          w = 0;
        if (v <= 0) return v;
        for (let d = -6; d <= 6; d++) {
          const q = R[y + d];
          if (q === undefined || q <= 0 || Math.abs(q - v) > 7) continue;
          const g = Math.exp((-d * d) / 11);
          s += q * g;
          w += g;
        }
        return s / w;
      }),
      rm = Math.max(...R2);
    Z = Math.ceil(rm) * 2 + 7;
    zc = (Z - 1) / 2;
    f = (x, y, z) => (R2[y] <= 0 ? -1 : R2[y] - Math.hypot(x - cx, z - zc));
    o.don = { cx, yan, X2: Math.ceil(rm) * 2 + 7 };
  } else if (bicim === "duz") {
    const D = Math.max(2, (kalin * 0.42 + 0.03) * Math.min(X, Y) * 0.5),
      pah = Math.min(3, D * 0.4);
    Z = Math.ceil(D) * 2 + 7;
    zc = (Z - 1) / 2;
    f = (x, y, z) => {
      const a = S(sd, x, y) - pah,
        b = D - pah - Math.abs(z - zc);
      return a > 0 && b > 0 ? pah + Math.min(a, b) : pah - Math.hypot(Math.min(a, 0), Math.min(b, 0));
    };
  } else {
    const h = poisson(M, W, H, 420),
      ic = M.map((m, i) => (m && !icC[i] ? 1 : 0)),
      h2 = icC.some((v) => v) ? poisson(ic, W, H, 160) : null;
    let hm = 0,
      h2m = 1e-6;
    for (let i = 0; i < h.length; i++) {
      hm = Math.max(hm, h[i]);
      if (h2) h2m = Math.max(h2m, h2[i]);
    }
    const D = mx * (0.35 + kalin * 1.5),
      q = new Float32Array(W * H);
    for (let i = 0; i < q.length; i++)
      q[i] = M[i] ? Math.pow(h[i] / hm, 0.92) * D * D * (h2 ? 0.72 + 0.28 * Math.sqrt(h2[i] / h2m) : 1) : 0;
    const qs = bulanik(q, W, H, 1, 1); // kenarda işaretli geçiş
    for (let i = 0; i < q.length; i++) {
      const s = sd[i];
      qs[i] =
        s > 1.5 ? qs[i] : s > 0 ? Math.min(qs[i], Math.max((qs[i] * s) / 1.5, s * 0.5)) : s * Math.max(1, D * 0.4);
    }
    Z = Math.ceil(D) * 2 + 7;
    zc = (Z - 1) / 2;
    f = (x, y, z) => S(qs, x, y) - (z - zc) * (z - zc);
  }
  // telefon belleği için hücre tavanı: aşılırsa daha seyrek ızgarayla yeniden
  const hucre = (o.don ? o.don.X2 : X) * Y * Z;
  if (hucre > TAVAN && G > 70)
    return cizimden(
      kn,
      { bicim, kalin, ana, cizgi, foto, ucgen, G: Math.max(70, Math.floor(G * Math.cbrt(TAVAN / hucre) * 0.97)) },
      is,
    );
  is("Yüzey kuruluyor", 0.55);
  await new Promise((r) => setTimeout(r, 20));
  let kx = 0,
    XX = X;
  if (o.don) {
    XX = o.don.X2;
    kx = Math.round(o.don.cx - (XX - 1) / 2);
    const ff = f;
    f = (x, y, z) => ff(x + kx, y, z);
  }
  const [V, T] = ag(XX, Y, Z, f);
  if (!T.length) throw { kul: "Bu çizimden hacim çıkmadı. Daha dolgun, kapalı bir şekil çiz." };
  let g0;
  const n = V.length / 3;
  g0 = new THREE.BufferGeometry();
  for (let i = 0; i < n; i++) V[i * 3] += kx;
  // hafif yumuşatma (hacmi koruyarak)
  {
    const nb = Array.from({ length: n }, () => new Set());
    for (let i = 0; i < T.length; i += 3)
      for (let q = 0; q < 3; q++) {
        nb[T[i + q]].add(T[i + ((q + 1) % 3)]);
        nb[T[i + ((q + 1) % 3)]].add(T[i + q]);
      }
    for (const w of bicim === "duz" ? [0.4, -0.42] : [0.5, -0.52, 0.5, -0.52, 0.5, -0.52]) {
      const U = V.slice();
      for (let i = 0; i < n; i++) {
        let a = 0,
          b = 0,
          c = 0;
        for (const j of nb[i]) {
          a += U[j * 3];
          b += U[j * 3 + 1];
          c += U[j * 3 + 2];
        }
        const m = nb[i].size;
        V[i * 3] += w * (a / m - U[i * 3]);
        V[i * 3 + 1] += w * (b / m - U[i * 3 + 1]);
        V[i * 3 + 2] += w * (c / m - U[i * 3 + 2]);
      }
    }
  }
  g0.setAttribute(
    "position",
    new THREE.Float32BufferAttribute(
      V.map((v, i) => (i % 3 === 1 ? -v : i % 3 === 2 ? v - zc : v)),
      3,
    ),
  );
  for (let i = 0; i < T.length; i += 3) [T[i], T[i + 1]] = [T[i + 1], T[i]];
  g0.setIndex(T);
  g0.computeVertexNormals();
  if (T.length / 3 > ucgen) {
    const sm = new THREE.Mesh(g0);
    await simplify(sm, (ucgen * 3) / T.length);
    g0 = sm.geometry;
    g0.computeVertexNormals();
  }
  is("Renkler işleniyor", 0.8);
  await new Promise((r) => setTimeout(r, 20));
  // ön ve arka üçgenler dokunun iki yarısını kullanır
  const g = g0.toNonIndexed(),
    P = g.attributes.position,
    uv = new Float32Array(P.count * 2),
    kay = o.don?.cx;
  for (let i = 0; i < P.count; i += 3) {
    const z = (P.getZ(i) + P.getZ(i + 1) + P.getZ(i + 2)) / 3,
      ar = z < -0.01;
    for (let j = i; j < i + 3; j++) {
      let gx = P.getX(j) + ox,
        gy = -P.getY(j) + oy;
      if (o.don?.yan) gx = kay + ox + o.don.yan * Math.abs(gx - ox - kay); // silüet kenarında bir tık içeri bak
      const cxx = cl(Math.round(gx), 1, W - 2),
        cyy = cl(Math.round(gy), 1, H - 2);
      if (du[cyy * W + cxx] < 2.2) {
        let en = -1,
          ex = 0,
          ey = 0;
        for (let a = -3; a <= 3; a++)
          for (let b = -3; b <= 3; b++) {
            const u = cxx + a,
              v = cyy + b;
            if (u < 0 || v < 0 || u >= W || v >= H) continue;
            const d = du[v * W + u] - 0.35 * Math.hypot(a, b);
            if (d > en && M[v * W + u]) {
              en = d;
              ex = a;
              ey = b;
            }
          }
        gx += ex;
        gy += ey;
      }
      uv[j * 2] = (ar ? 0.5 : 0) + cl((gx - 4 + 0.5) / k / TW, 0.002, 0.998) / 2;
      uv[j * 2 + 1] = cl((gy - 4 + 0.5) / k / TH, 0.002, 0.998);
    }
  }
  g.setAttribute("uv", new THREE.BufferAttribute(uv, 2));
  const t = new THREE.CanvasTexture(dokular(o, ana, cizgi));
  t.colorSpace = THREE.SRGBColorSpace;
  t.flipY = false;
  t.anisotropy = 8;
  g.computeBoundingBox();
  const b = g.boundingBox,
    s = 1 / Math.max(1e-6, b.max.x - b.min.x, b.max.y - b.min.y);
  g.translate(-(b.min.x + b.max.x) / 2, -b.min.y, -(b.min.z + b.max.z) / 2);
  g.scale(s, s, s);
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: t, roughness: 0.62, metalness: 0 }));
  m.material.name = "Cizim";
  m.name = "Model";
  const r = new THREE.Group();
  r.add(m);
  r.userData = { bulut: 1 };
  return r;
}
// yapay zekâ motoru için: çizimin gölgeli, arka plansız görüntüsü
export function golgeli(kn, { ana = "#c9c2b6", foto = false, cizgi = true } = {}) {
  const o = oku(kn, { foto }),
    { W, H, M, k, TW, TH } = o,
    d = dokular(o, ana, cizgi),
    h = poisson(M, W, H, 420);
  let hm = 1e-6;
  for (const v of h) hm = Math.max(hm, v);
  let mx = 0;
  for (const v of o.du) if (v < 1e5) mx = Math.max(mx, v);
  const z = bulanik(
      h.map((v) => Math.sqrt(v / hm) * mx),
      W,
      H,
      1,
      2,
    ),
    c = document.createElement("canvas");
  c.width = TW;
  c.height = TH;
  const x = c.getContext("2d", { willReadFrequently: true });
  x.drawImage(d, 0, 0, TW, TH, 0, 0, TW, TH);
  const im = x.getImageData(0, 0, TW, TH),
    p = im.data,
    m2 = bulanik(M, W, H, 1, 1),
    or = (a, u, v) => {
      const i = cl(u | 0, 0, W - 2),
        j = cl(v | 0, 0, H - 2),
        f = u - i,
        g = v - j;
      return (
        (a[j * W + i] * (1 - f) + a[j * W + i + 1] * f) * (1 - g) +
        (a[j * W + W + i] * (1 - f) + a[j * W + W + i + 1] * f) * g
      );
    };
  for (let y = 0; y < TH; y++)
    for (let q = 0; q < TW; q++) {
      const u = q * k + 4,
        v = y * k + 4,
        i = (y * TW + q) * 4,
        A = or(m2, u, v);
      p[i + 3] = cl((A - 0.35) / 0.3) * 255;
      if (A < 0.2) continue;
      const a = (or(z, u - 1, v) - or(z, u + 1, v)) / 2,
        b = (or(z, u, v - 1) - or(z, u, v + 1)) / 2,
        l = 1 / Math.hypot(a, b, 1),
        s = 0.5 + 0.62 * Math.max(0, (0.76 - a * 0.35 - b * 0.55) * l);
      for (let e = 0; e < 3; e++) p[i + e] = Math.min(255, p[i + e] * s);
    }
  x.putImageData(im, 0, 0);
  return c;
}
