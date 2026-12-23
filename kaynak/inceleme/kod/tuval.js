// Tam ekran çizim düzenleyicisi: kalemler, şekiller, boya, silgi, seç/taşı, geri/ileri al, yakınlaştırma
import { DELIK } from "./cizim3b.js";
export const CW = 1000,
  CH = 1000;
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)),
  kop = (o) => structuredClone(o);
const TAS = "model.cizim";
// düzenleyicinin durumu ekran kapanınca da yaşar
export const D = {
  ops: [],
  foto: null,
  altlik: false,
  geri: [],
  ileri: [],
  arac: "kalem",
  kalem: "kalem",
  sekil: "cizgi",
  renk: "#17191b",
  w: 10,
  sw: 46,
  ayna: false,
  duzelt: true,
};
try {
  const t = JSON.parse(localStorage.getItem(TAS) || "null");
  if (Array.isArray(t)) D.ops = t;
} catch {}
const sakla = () => {
  try {
    const s = JSON.stringify(D.ops);
    s.length < 9e5 ? localStorage.setItem(TAS, s) : localStorage.removeItem(TAS);
  } catch {}
};
export const bosMu = () => !D.ops.some((o) => o.t !== "sil") && !D.foto;
export function kur(ops) {
  D.ops = ops;
  D.geri = [];
  D.ileri = [];
  sakla();
}
const degis = (ops) => {
  D.geri.push(D.ops);
  if (D.geri.length > 120) D.geri.shift();
  D.ileri = [];
  D.ops = ops;
  sakla();
};
export const fotoKutu = () => {
  const f = D.foto,
    k = Math.min(CW / f.width, CH / f.height);
  return [(CW - f.width * k) / 2, (CH - f.height * k) / 2, f.width * k, f.height * k].map(Math.round);
};
const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
// --- boya kovası --- dönüş: 1 boyandı, 0 dışarı taştı
export function kova(x, X, Y, renk) {
  const W = CW,
    H = CH,
    im = x.getImageData(0, 0, W, H),
    p = im.data,
    i0 = cl(Y | 0, 0, H - 1) * W + cl(X | 0, 0, W - 1),
    b = [p[i0 * 4], p[i0 * 4 + 1], p[i0 * 4 + 2]],
    n = hex(renk),
    B32 = (i) => Math.abs(p[i * 4] - b[0]) + Math.abs(p[i * 4 + 1] - b[1]) + Math.abs(p[i * 4 + 2] - b[2]) < 110;
  let ben = null;
  const yay = (izin) => {
    if (!izin(i0)) return null;
    const g = new Uint8Array(W * H),
      s = [i0];
    g[i0] = 1;
    let tas = false;
    while (s.length) {
      const i = s.pop(),
        q = i % W;
      if (!q || q === W - 1 || i < W || i >= W * (H - 1)) {
        tas = true;
        break;
      }
      for (const j of [i - 1, i + 1, i - W, i + W])
        if (!g[j] && izin(j)) {
          g[j] = 1;
          s.push(j);
        }
    }
    return tas ? 0 : g;
  };
  const gen = (a, r) => {
    // kutu biçiminde genişletme (ayrık)
    let s = a;
    for (const d of [1, W]) {
      const o = new Uint8Array(W * H);
      for (let i = 0; i < W * H; i++)
        if (s[i])
          for (let k = -r; k <= r; k++) {
            const j = i + k * d;
            if (j >= 0 && j < W * H && (d === W || ((j / W) | 0) === ((i / W) | 0))) o[j] = 1;
          }
      s = o;
    }
    return s;
  };
  let g = yay(B32);
  if (g === 0)
    for (const r of [4, 8, 14]) {
      ben ||= Uint8Array.from({ length: W * H }, (_, i) => (B32(i) ? 1 : 0)); // küçük açıklık varsa çizgileri kalınlaştırıp dene
      const dol = gen(
          ben.map((v) => (v ? 0 : 1)),
          r,
        ),
        y = yay((i) => !dol[i]);
      if (y) {
        const z = gen(y, r + 1);
        g = z.map((v, i) => (v && ben[i] ? 1 : 0));
        break;
      }
    }
  if (!g) return 0; // çizginin yumuşak kenarına bir tık taş
  const ek = [];
  for (let i = W; i < W * (H - 1); i++)
    if (!g[i] && (g[i - 1] || g[i + 1] || g[i - W] || g[i + W]) && p[i * 4] + p[i * 4 + 1] + p[i * 4 + 2] > 260)
      ek.push(i);
  for (const i of ek) g[i] = 1;
  for (let i = 0; i < W * H; i++)
    if (g[i]) {
      p[i * 4] = n[0];
      p[i * 4 + 1] = n[1];
      p[i * 4 + 2] = n[2];
    }
  x.putImageData(im, 0, 0);
  return 1;
}
// --- tek işlem çizimi ---
function yol(x, p, kapali) {
  x.beginPath();
  x.moveTo(p[0][0], p[0][1]);
  if (p.length < 3) p.forEach((q) => x.lineTo(q[0] + 0.1, q[1]));
  else {
    for (let i = 1; i < p.length - 1; i++)
      x.quadraticCurveTo(p[i][0], p[i][1], (p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2);
    x.lineTo(p[p.length - 1][0], p[p.length - 1][1]);
  }
  if (kapali) x.closePath();
}
function koseli(x, p, kapali) {
  x.beginPath();
  p.forEach((q, i) => (i ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1])));
  if (kapali) x.closePath();
}
export function yaz(x, o) {
  if (o.t === "dol" || o.dol) {
    const q = o.q || o.p[0];
    return kova(x, q[0], q[1], o.r);
  }
  x.strokeStyle = x.fillStyle = o.t === "sil" ? "#ffffff" : o.r;
  x.lineCap = x.lineJoin = "round";
  x.lineWidth = o.w;
  const p = o.p;
  if (!p.length) return 1;
  if (p.length === 1) {
    x.beginPath();
    x.arc(p[0][0], p[0][1], o.w / 2, 0, 7);
    x.fill();
    return 1;
  }
  if (o.k === "firca") {
    for (let i = 1; i < p.length; i++) {
      const a = p[i - 1],
        b = p[i];
      x.lineWidth = (o.w * ((a[2] ?? 1) + (b[2] ?? 1))) / 2;
      x.beginPath();
      x.moveTo(a[0], a[1]);
      x.lineTo(b[0], b[1]);
      x.stroke();
    }
    return 1;
  }
  if (o.k === "keceli") {
    const d = o.w * 0.36;
    x.lineWidth = o.w * 0.34;
    for (let k = -1; k <= 1.01; k += 0.25) {
      x.save();
      x.translate(d * k, -d * k);
      yol(x, p, o.kap);
      x.stroke();
      x.restore();
    }
    return 1;
  }
  if (o.kose) koseli(x, p, o.kap);
  else yol(x, p, o.kap);
  if (o.ic) {
    x.fill();
  }
  x.stroke();
  return 1;
}
// son hâllerin görüntüsü saklanır: yeni çizgi ve geri alma baştan çizmeyi gerektirmez
const ON = [];
export function resmet(c, { ops = D.ops, altlik = false, haric = null } = {}) {
  const x = c.getContext("2d", { willReadFrequently: true }),
    an = D.altlik ? (altlik ? 1 : 0) : 2,
    ayni = (q) => q.an === an && q.foto === D.foto && q.ops.length <= ops.length && q.ops.every((o, i) => o === ops[i]);
  if (!haric) {
    const en = ON.filter(ayni).sort((a, b) => b.ops.length - a.ops.length)[0];
    if (en && (en.ops.length || !D.foto)) {
      x.globalAlpha = 1;
      x.drawImage(en.c, 0, 0);
      for (const o of ops.slice(en.ops.length)) yaz(x, o);
      if (en.ops.length !== ops.length) hatirla(c, ops, an);
      return c;
    }
  }
  cizHep(x, ops, altlik, haric);
  if (!haric && ops.length) hatirla(c, ops, an);
  return c;
}
function hatirla(c, ops, an) {
  const e =
    ON.length < 4 ? { c: Object.assign(document.createElement("canvas"), { width: CW, height: CH }) } : ON.shift();
  e.c.getContext("2d").drawImage(c, 0, 0);
  Object.assign(e, { ops, an, foto: D.foto });
  ON.push(e);
}
function cizHep(x, ops, altlik, haric) {
  x.fillStyle = "#fff";
  x.fillRect(0, 0, CW, CH);
  if (D.foto && (!D.altlik || altlik)) {
    const f = D.foto,
      k = Math.min(CW / f.width, CH / f.height);
    x.globalAlpha = D.altlik ? 0.4 : 1;
    x.drawImage(f, (CW - f.width * k) / 2, (CH - f.height * k) / 2, f.width * k, f.height * k);
    x.globalAlpha = 1;
  }
  for (const o of ops) if (!haric || !haric.has(o)) yaz(x, o);
}
// --- geometri ---
const kutuB = (p) => {
  let a = 1e9,
    b = 1e9,
    c = -1e9,
    d = -1e9;
  for (const q of p) {
    a = Math.min(a, q[0]);
    b = Math.min(b, q[1]);
    c = Math.max(c, q[0]);
    d = Math.max(d, q[1]);
  }
  return [a, b, c, d];
};
const icinde = (x, y, P) => {
  let c = false;
  for (let i = 0, j = P.length - 1; i < P.length; j = i++)
    if (P[i][1] > y !== P[j][1] > y && x < ((P[j][0] - P[i][0]) * (y - P[i][1])) / (P[j][1] - P[i][1]) + P[i][0])
      c = !c;
  return c;
};
const uzakP = (x, y, P, k) => {
  let e = 1e9;
  const n = P.length;
  if (n === 1) return Math.hypot(x - P[0][0], y - P[0][1]);
  for (let i = 0; i < n - (k ? 0 : 1); i++) {
    const a = P[i],
      b = P[(i + 1) % n],
      dx = b[0] - a[0],
      dy = b[1] - a[1],
      t = cl(((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy || 1));
    e = Math.min(e, Math.hypot(x - a[0] - dx * t, y - a[1] - dy * t));
  }
  return e;
};
const kapaliMi = (o) =>
  o.kap || (o.p?.length > 8 && Math.hypot(o.p[0][0] - o.p[o.p.length - 1][0], o.p[0][1] - o.p[o.p.length - 1][1]) < 30);
// titreklik giderme + başı sonu birbirine yakınsa kapatma
export function duzgun(p, { duzelt = true, kapat = true } = {}) {
  let q = [p[0]];
  for (const a of p) if (Math.hypot(a[0] - q[q.length - 1][0], a[1] - q[q.length - 1][1]) >= 3) q.push(a);
  if (q.length < 3) return { p: q, kap: false };
  let uz = 0;
  for (let i = 1; i < q.length; i++) uz += Math.hypot(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1]);
  const kap =
    kapat &&
    uz > 140 &&
    Math.hypot(q[0][0] - q[q.length - 1][0], q[0][1] - q[q.length - 1][1]) < Math.min(38, uz * 0.09);
  if (duzelt)
    for (let t = 0; t < 3; t++) {
      const n = q.length;
      q = q.map((a, i) => {
        if (!kap && (!i || i === n - 1)) return a;
        const b = q[(i - 1 + n) % n],
          c = q[(i + 1) % n],
          r = [(b[0] + 2 * a[0] + c[0]) / 4, (b[1] + 2 * a[1] + c[1]) / 4];
        if (a.length > 2) r.push((b[2] + 2 * a[2] + c[2]) / 4);
        return r;
      });
    }
  return { p: q.map((a) => a.map((v, i) => +v.toFixed(i > 1 ? 2 : 1))), kap };
}
const sekilP = (t, a, b) => {
  const [x0, y0] = a,
    [x1, y1] = b,
    X0 = Math.min(x0, x1),
    X1 = Math.max(x0, x1),
    Y0 = Math.min(y0, y1),
    Y1 = Math.max(y0, y1),
    cx = (X0 + X1) / 2,
    cy = (Y0 + Y1) / 2,
    rx = (X1 - X0) / 2,
    ry = (Y1 - Y0) / 2,
    cok = (n, r = 1, b0 = -90) =>
      Array.from({ length: n }, (_, i) => {
        const A = ((b0 + (i * 360) / n) * Math.PI) / 180,
          k = typeof r === "function" ? r(i) : r;
        return [cx + rx * k * Math.cos(A), cy + ry * k * Math.sin(A)];
      });
  return t === "cizgi"
    ? { p: [a, b], kose: 1 }
    : t === "kutu"
      ? {
          p: [
            [X0, Y0],
            [X1, Y0],
            [X1, Y1],
            [X0, Y1],
          ],
          kap: 1,
          kose: 1,
        }
      : t === "daire"
        ? { p: cok(56), kap: 1, kose: 1 }
        : t === "ucgen"
          ? {
              p: [
                [cx, Y0],
                [X1, Y1],
                [X0, Y1],
              ],
              kap: 1,
              kose: 1,
            }
          : t === "yildiz"
            ? { p: cok(10, (i) => (i % 2 ? 0.42 : 1)), kap: 1, kose: 1 }
            : t === "kalp"
              ? {
                  p: Array.from({ length: 48 }, (_, i) => {
                    const A = (i / 48) * 2 * Math.PI,
                      s = Math.sin(A);
                    return [
                      cx + rx * s * s * s,
                      cy -
                        ry *
                          ((13 * Math.cos(A) - 5 * Math.cos(2 * A) - 2 * Math.cos(3 * A) - Math.cos(4 * A)) / 14.4 +
                            0.155),
                    ];
                  }),
                  kap: 1,
                  kose: 1,
                }
              : { p: cok(6), kap: 1, kose: 1 };
};
// --- ekran ---
const RENK = [
  "#17191b",
  "#5b6166",
  "#a9afb3",
  "#f4f1ea",
  "#7a1f1f",
  "#b3231d",
  "#e0852a",
  "#e8c22e",
  "#f3e2a0",
  "#2e5d3a",
  "#3f8f4f",
  "#9cc46a",
  "#1f3b63",
  "#2f6fb5",
  "#7db7dc",
  "#2b8e93",
  "#6b4a9c",
  "#d98aa6",
  "#f0c8b0",
  "#c98d64",
  "#7a4b2a",
  "#3e2616",
];
const IK = {
  kalem: '<path d="M4 20l1-4L16 5l3 3L8 19zM14 7l3 3"/>',
  sekil: '<circle cx="8.500" cy="8.500" r="5"/><rect x="11" y="11" width="9" height="9" rx="1"/>',
  doldur:
    '<path d="M5 11l7-7 7 7-7 7zM5 11h14M20 15c1.200 1.800 1.800 2.700 1.800 3.500a1.800 1.800 0 0 1-3.600 0c0-.8.6-1.700 1.800-3.500z"/>',
  delik: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3" stroke-dasharray="2 2"/>',
  silgi: '<path d="M8 20h12M5 15l9-10 6 6-8 9H9z"/>',
  parca: '<path d="M5 5l14 14M19 5L5 19"/>',
  sec: '<path d="M5 3l14 8-6 2-3 6z"/>',
  geri: '<path d="M9 7L4 12l5 5M4 12h10a5 5 0 0 1 0 10h-2" transform="translate(0 -3)"/>',
  ileri: '<path d="M15 7l5 5-5 5M20 12H10a5 5 0 0 0 0 10h2" transform="translate(0 -3)"/>',
  sigdir: '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
  cop: '<path d="M5 7h14M10 7V4h4v3M7 7l1 13h8l1-13"/>',
  damla: '<path d="M14 4l6 6-3 1-7 7-4 1-1 1 1-1 1-4 7-7z"/>',
};
const svg = (k) => `<svg viewBox="0 0 24 24">${IK[k]}</svg>`;
export function ac({ kapanis, tost, fotoSec }) {
  if (document.querySelector(".tve")) return;
  const k = document.createElement("div");
  k.className = "tve";
  k.setAttribute("role", "dialog");
  k.setAttribute("aria-label", "Çizim düzenleyicisi");
  k.innerHTML = `<header><button data-b="kapat" class="bit">Bitti</button><span></span><button data-b="geri" aria-label="Geri al">${svg("geri")}</button><button data-b="ileri" aria-label="İleri al">${svg("ileri")}</button><button data-b="sigdir" aria-label="Ekrana sığdır">${svg("sigdir")}</button><button data-b="temizle" aria-label="Hepsini temizle">${svg("cop")}</button></header><main><div class="tvs"><canvas width="${CW}" height="${CH}"></canvas><svg class="tvu" viewBox="0 0 ${CW} ${CH}"></svg></div></main><footer></footer>`;
  document.body.append(k);
  const c = k.querySelector("canvas"),
    x = c.getContext("2d", { willReadFrequently: true }),
    s = k.querySelector(".tvs"),
    u = k.querySelector(".tvu"),
    M = k.querySelector("main"),
    F = k.querySelector("footer");
  let z = 1,
    tx = 0,
    ty = 0,
    taban = 1,
    sec = null,
    P = new Map(),
    is = null,
    kis = null,
    oncekiArac = "kalem";
  const alt = document.createElement("canvas");
  alt.width = CW;
  alt.height = CH;
  const yer = () => {
      s.style.transform = `translate(${tx}px,${ty}px) scale(${z * taban})`;
    },
    sigdir = () => {
      const b = M.getBoundingClientRect();
      taban = Math.min((b.width - 16) / CW, (b.height - 16) / CH);
      z = 1;
      tx = (b.width - CW * taban) / 2;
      ty = (b.height - CH * taban) / 2;
      yer();
    };
  const nok = (e) => {
      const b = c.getBoundingClientRect();
      return [((e.clientX - b.left) / b.width) * CW, ((e.clientY - b.top) / b.height) * CH];
    },
    px = (v) => v / (z * taban);
  const bas = () => {
    resmet(c, { altlik: true });
    ust();
    dug();
  };
  // üst katman: ayna çizgisi, seçim
  function ust() {
    let h = D.ayna
      ? `<path d="M${CW / 2} 0V${CH}" stroke="#ef7d4a" stroke-width="${px(1.5)}" stroke-dasharray="${px(7)} ${px(6)}"/>`
      : "";
    if (sec) {
      const b = kutuB(sec.o.p),
        g = sec.o.w / 2 + px(8),
        [a, d, e, f] = [b[0] - g, b[1] - g, b[2] + g, b[3] + g];
      sec.b = [a, d, e, f];
      h += `<rect x="${a}" y="${d}" width="${e - a}" height="${f - d}" fill="none" stroke="#ef7d4a" stroke-width="${px(2)}" stroke-dasharray="${px(6)} ${px(4)}"/><circle cx="${e}" cy="${f}" r="${px(11)}" fill="#fff" stroke="#ef7d4a" stroke-width="${px(3)}"/><circle cx="${e}" cy="${d}" r="${px(11)}" fill="#ef7d4a" stroke="#fff" stroke-width="${px(3)}"/>`;
    }
    u.innerHTML = h;
  }
  function dug() {
    k.querySelector("[data-b=geri]").disabled = !D.geri.length;
    k.querySelector("[data-b=ileri]").disabled = !D.ileri.length;
  }
  const A = [
      ["kalem", "Kalem"],
      ["sekil", "Şekil"],
      ["doldur", "Boya"],
      ["delik", "Delik"],
      ["silgi", "Silgi"],
      ["parca", "Çizgi sil"],
      ["sec", "Seç, taşı"],
    ],
    KL = [
      ["kalem", "Kalem"],
      ["firca", "Fırça"],
      ["keceli", "Keçeli"],
    ],
    SL = [
      ["cizgi", "Çizgi"],
      ["daire", "Daire"],
      ["kutu", "Kare"],
      ["ucgen", "Üçgen"],
      ["altigen", "Altıgen"],
      ["yildiz", "Yıldız"],
      ["kalp", "Kalp"],
    ];
  const NOT = {
    doldur: "Kapalı bir alanın içine dokun.",
    delik: "Modelde boş kalacak alanın içine dokun.",
    parca: "Silmek istediğin çizgiye ya da boyaya dokun.",
    sec: "Bir çizgiye dokun; sürükleyip taşı, köşelerinden büyüt ya da döndür.",
    damla: "Rengini almak istediğin yere dokun.",
  };
  function alt_() {
    const a = D.arac,
      bu = (l, at, v) =>
        `<div class="tvb">${l.map(([i, n]) => `<button data-${at}="${i}" aria-pressed="${v === i}">${n}</button>`).join("")}</div>`,
      kal = a === "silgi" ? D.sw : sec ? sec.o.w : D.w;
    let h = `<div class="tva">${A.map(([i, n]) => `<button data-a="${i}" aria-pressed="${a === i}">${svg(i)}<span>${n}</span></button>`).join("")}</div>`;
    if (a === "kalem") h += bu(KL, "k", D.kalem);
    if (a === "sekil") h += bu(SL, "s", D.sekil);
    if (sec)
      h += `<div class="tvb"><button data-b="kopya">Kopyala</button><button data-b="aynala">Ters çevir</button><button data-b="sil">Sil</button></div>`;
    else if (NOT[a]) h += `<p>${NOT[a]}</p>`;
    if (["kalem", "sekil", "silgi"].includes(a) || (sec && sec.o.t !== "dol"))
      h += `<label class="tvk"><span>Kalınlık</span><input type="range" min="3" max="${a === "silgi" ? 160 : 80}" value="${kal}" aria-label="Kalınlık"><i style="width:${Math.min(34, kal * taban * z)}px;height:${Math.min(34, kal * taban * z)}px;background:${a === "silgi" ? "#fff" : sec ? sec.o.r : D.renk}"></i></label>`;
    if (!["silgi", "parca", "delik"].includes(a) && (a !== "sec" || sec))
      h += `<div class="tvr"><button data-b="damla" aria-pressed="${a === "damla"}" aria-label="Damlalık: çizimden renk al">${svg("damla")}</button><label style="background:${D.renk}" aria-label="Başka renk"><input type="color" value="${D.renk}"></label>${RENK.map((r) => `<button data-r="${r}" style="background:${r}" aria-label="Renk ${r}" aria-pressed="${(sec ? sec.o.r : D.renk) === r}"></button>`).join("")}</div>`;
    h += `<div class="tvo"><label><input type="checkbox" data-o="ayna"${D.ayna ? " checked" : ""}>Ayna</label><label><input type="checkbox" data-o="duzelt"${D.duzelt ? " checked" : ""}>Çizgiyi düzelt</label>${D.foto ? `<label><input type="checkbox" data-o="altlik"${D.altlik ? " checked" : ""}>Fotoğraf altlık</label><button data-b="fotosil">Fotoğrafı kaldır</button>` : '<label class="fo">Fotoğraf ekle<input type="file" accept="image/*" hidden></label>'}</div>`;
    const kx = F.querySelector(".tvr")?.scrollLeft || 0,
      ka = F.querySelector(".tva")?.scrollLeft || 0;
    F.innerHTML = h;
    if (F.querySelector(".tvr")) F.querySelector(".tvr").scrollLeft = kx;
    F.querySelector(".tva").scrollLeft = ka;
    F.querySelectorAll("[data-a]").forEach(
      (b) =>
        (b.onclick = () => {
          D.arac = b.dataset.a;
          sec = null;
          alt_();
          ust();
        }),
    );
    F.querySelectorAll("[data-k]").forEach(
      (b) =>
        (b.onclick = () => {
          D.kalem = b.dataset.k;
          alt_();
        }),
    );
    F.querySelectorAll("[data-s]").forEach(
      (b) =>
        (b.onclick = () => {
          D.sekil = b.dataset.s;
          alt_();
        }),
    );
    F.querySelectorAll("[data-r]").forEach((b) => (b.onclick = () => renkVer(b.dataset.r)));
    const r = F.querySelector("[type=color]");
    if (r) r.onchange = () => renkVer(r.value);
    const g = F.querySelector("[type=range]");
    if (g) {
      g.oninput = () => {
        const v = +g.value,
          i = g.nextElementSibling;
        i.style.width = i.style.height = Math.min(34, v * taban * z) + "px";
        if (D.arac === "silgi") D.sw = v;
        else if (!sec) D.w = v;
      };
      g.onchange = () => {
        if (sec) secDegis((o) => ({ ...o, w: +g.value }));
      };
    }
    F.querySelectorAll("[data-o]").forEach(
      (i) =>
        (i.onchange = () => {
          D[i.dataset.o] = i.checked;
          i.dataset.o === "altlik" ? bas() : ust();
        }),
    );
    const f = F.querySelector("[type=file]");
    if (f)
      f.onchange = async () => {
        if (f.files[0] && (await fotoSec(f.files[0]))) {
          alt_();
          bas();
        }
      };
    F.querySelectorAll("[data-b]").forEach((b) => (b.onclick = () => dugme(b.dataset.b)));
    const yk = M.clientHeight;
    requestAnimationFrame(() => {
      if (M.clientHeight !== yk && z === 1) sigdir();
    });
  }
  function renkVer(r) {
    D.renk = r;
    if (D.arac === "damla") {
      D.arac = oncekiArac;
    }
    if (sec) secDegis((o) => ({ ...o, r }));
    alt_();
  }
  // seçili işlem ve ona bağlı boyalar
  const bagli = (o) =>
    o.t === "dol" ? [] : D.ops.filter((q) => q.t === "dol" && (kapaliMi(o) ? icinde(...q.q, o.p) : false));
  function secDegis(f, b = null) {
    const y = f(sec.o),
      m = new Map([[sec.o, y]]);
    if (b)
      for (const q of sec.bag) {
        m.set(q, b(q));
      }
    degis(D.ops.map((o) => m.get(o) || o));
    sec.o = y;
    sec.bag = sec.bag.map((q) => m.get(q) || q);
    bas();
  }
  function bul(p) {
    const r = Math.max(px(16), 6);
    for (let i = D.ops.length - 1; i >= 0; i--) {
      const o = D.ops[i];
      if (o.t === "dol" || o.t === "sil") continue;
      if (uzakP(p[0], p[1], o.p, o.kap) < o.w / 2 + r) return o;
    }
    for (let i = D.ops.length - 1; i >= 0; i--) {
      const o = D.ops[i];
      if (o.t !== "dol" && o.t !== "sil" && kapaliMi(o) && icinde(p[0], p[1], o.p)) return o;
    }
    return null;
  }
  const merkez = () => {
    const b = kutuB(sec.o.p);
    return [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2];
  };
  const esle = (o) => {
    const f = (q) => [CW - q[0], q[1], ...(q.length > 2 ? [q[2]] : [])];
    return o.t === "dol" ? { ...o, q: f(o.q) } : { ...o, p: o.p.map(f) };
  };
  function ekle(o) {
    const l = [o];
    if (D.ayna && !sec) {
      const ortada = o.t !== "dol" && o.kap && Math.abs(kutuB(o.p)[0] + kutuB(o.p)[2] - CW) < 8;
      if (!ortada) l.push(esle(o));
    }
    degis([...D.ops, ...l]);
  }
  function dugme(b) {
    if (b === "kapat") return kapat();
    if (b === "geri" && D.geri.length) {
      D.ileri.push(D.ops);
      D.ops = D.geri.pop();
      sec = null;
    }
    if (b === "ileri" && D.ileri.length) {
      D.geri.push(D.ops);
      D.ops = D.ileri.pop();
      sec = null;
    }
    if (b === "temizle" && D.ops.length) {
      degis([]);
      sec = null;
      tost("Temizlendi. Geri al ile dönebilirsin.");
    }
    if (b === "sigdir") {
      sigdir();
      ust();
      return;
    }
    if (b === "fotosil") {
      D.foto = null;
      D.altlik = false;
    }
    if (b === "sil" && sec) {
      const x_ = new Set([sec.o, ...sec.bag]);
      degis(D.ops.filter((o) => !x_.has(o)));
      sec = null;
    }
    if ((b === "kopya" || b === "aynala") && sec) {
      const m = merkez(),
        f =
          b === "kopya" ? (q) => [q[0] + 40, q[1] + 40, ...q.slice(2)] : (q) => [2 * m[0] - q[0], q[1], ...q.slice(2)],
        d = (o) => (o.t === "dol" ? { ...o, q: f(o.q) } : { ...o, p: o.p.map(f) });
      if (b === "kopya") {
        const y = d(sec.o),
          bg = sec.bag.map(d);
        degis([...D.ops, y, ...bg]);
        sec = { o: y, bag: bg };
      } else secDegis(d, d);
    }
    if (b === "damla") {
      oncekiArac = D.arac === "damla" ? oncekiArac : D.arac;
      D.arac = D.arac === "damla" ? oncekiArac : "damla";
    }
    sakla();
    alt_();
    bas();
  }
  k.querySelectorAll("header [data-b]").forEach((b) => (b.onclick = () => dugme(b.dataset.b)));
  // --- dokunma ---
  const kisKur = () => {
    const [a, b] = [...P.values()];
    kis = { d: Math.max(1, Math.hypot(a.x - b.x, a.y - b.y)), x: (a.x + b.x) / 2, y: (a.y + b.y) / 2, z, tx, ty };
  };
  const iptal = () => {
    if (is && is.t !== "bitti") {
      is = null;
      bas();
    }
  };
  M.onpointerdown = (e) => {
    e.preventDefault();
    if (e.pointerType === "touch" && [...P.values()].some((q) => q.kalem)) return;
    M.setPointerCapture(e.pointerId);
    P.set(e.pointerId, { x: e.clientX, y: e.clientY, kalem: e.pointerType === "pen" });
    if (P.size === 2) {
      iptal();
      kisKur();
      is = null;
      return;
    }
    if (P.size > 2) return;
    const p = nok(e),
      a = D.arac;
    if (a === "kalem" || a === "silgi") {
      is = {
        t: "ciz",
        o:
          a === "silgi"
            ? { t: "sil", r: "#ffffff", w: D.sw, p: [p] }
            : { t: "c", k: D.kalem, r: D.renk, w: D.w, p: [D.kalem === "firca" ? [...p, 0.55] : p] },
        z: performance.now(),
        h: 0.55,
      };
      yaz(x, is.o);
    } else if (a === "sekil") {
      alt.getContext("2d").drawImage(c, 0, 0);
      is = { t: "sekil", a: p, o: null };
    } else if (a === "doldur" || a === "delik") {
      is = { t: "dol", p, e: [e.clientX, e.clientY] };
    } else if (a === "damla") {
      const d = x.getImageData(cl(p[0] | 0, 0, CW - 1), cl(p[1] | 0, 0, CH - 1), 1, 1).data;
      renkVer("#" + [0, 1, 2].map((i) => d[i].toString(16).padStart(2, "0")).join(""));
      is = { t: "bitti" };
    } else if (a === "parca") {
      let o = bul(p);
      if (!o) {
        // boyalı alana dokunulduysa son boyayı kaldır
        const d = x.getImageData(cl(p[0] | 0, 0, CW - 1), cl(p[1] | 0, 0, CH - 1), 1, 1).data;
        o = [...D.ops].reverse().find((q) => q.t === "dol" && hex(q.r).every((v, i) => Math.abs(v - d[i]) < 6));
      } else if (uzakP(p[0], p[1], o.p, o.kap) > o.w / 2 + px(16)) {
        const f = [...D.ops].reverse().find((q) => q.t === "dol" && icinde(...q.q, o.p));
        if (f) o = f;
      }
      if (o) {
        degis(D.ops.filter((q) => q !== o));
        bas();
      }
      is = { t: "bitti" };
    } else if (a === "sec") {
      if (sec) {
        const [A0, B0, C0, D0] = sec.b,
          r = px(26),
          m = merkez();
        if (Math.hypot(p[0] - C0, p[1] - D0) < r) {
          hazirla("buyut", p, m);
          return;
        }
        if (Math.hypot(p[0] - C0, p[1] - B0) < r) {
          hazirla("dondur", p, m);
          return;
        }
        if (p[0] > A0 && p[0] < C0 && p[1] > B0 && p[1] < D0) {
          hazirla("tasi", p, m);
          return;
        }
      }
      const o = bul(p);
      sec = o ? { o, bag: bagli(o) } : null;
      alt_();
      ust();
      if (o) hazirla("tasi", p, merkez());
    }
  };
  function hazirla(t, p, m) {
    resmet(alt, { altlik: true, haric: new Set([sec.o, ...sec.bag]) });
    is = { t: "sec", s: t, a: p, m, o: sec.o, f: null };
  }
  M.onpointermove = (e) => {
    const q = P.get(e.pointerId);
    if (!q) return;
    q.x = e.clientX;
    q.y = e.clientY;
    if (kis && P.size >= 2) {
      const [a, b] = [...P.values()],
        d = Math.hypot(a.x - b.x, a.y - b.y),
        mx = (a.x + b.x) / 2,
        my = (a.y + b.y) / 2,
        n = cl((kis.z * d) / kis.d, 0.6, 10),
        B = M.getBoundingClientRect(),
        ox = kis.x - B.left,
        oy = kis.y - B.top;
      z = n;
      tx = mx - B.left - ((ox - kis.tx) * n) / kis.z;
      ty = my - B.top - ((oy - kis.ty) * n) / kis.z;
      yer();
      ust();
      return;
    }
    if (!is) return;
    if (is.t === "ciz") {
      for (const v of e.getCoalescedEvents?.().length ? e.getCoalescedEvents() : [e]) {
        const p = nok(v),
          L = is.o.p,
          s_ = L[L.length - 1],
          d = Math.hypot(p[0] - s_[0], p[1] - s_[1]);
        if (d < 1.5) continue;
        if (is.o.k === "firca") {
          const n = performance.now(),
            h =
              v.pointerType === "pen" && v.pressure
                ? v.pressure * 1.5
                : cl(1.25 - ((d * z * taban) / Math.max(6, n - is.z)) * 0.45, 0.3, 1.2);
          is.h = is.h * 0.75 + h * 0.25;
          is.z = n;
          p.push(+is.h.toFixed(2));
        }
        L.push(p);
        yaz(x, { ...is.o, p: L.slice(-2), kap: false, ...(is.o.k === "keceli" ? {} : { kose: 1 }) });
      }
    } else if (is.t === "sekil") {
      let p = nok(e);
      if (e.shiftKey) {
        const d = Math.max(Math.abs(p[0] - is.a[0]), Math.abs(p[1] - is.a[1]));
        p = [is.a[0] + Math.sign(p[0] - is.a[0]) * d, is.a[1] + Math.sign(p[1] - is.a[1]) * d];
      }
      const S = D.sekil; // kareye ve daireye yaklaşınca tam olsun
      if (S !== "cizgi" && D.duzelt) {
        const dx = p[0] - is.a[0],
          dy = p[1] - is.a[1];
        if (Math.abs(Math.abs(dx) - Math.abs(dy)) < Math.max(Math.abs(dx), Math.abs(dy)) * 0.08)
          p = [p[0], is.a[1] + Math.sign(dy) * Math.abs(dx)];
      } else if (S === "cizgi" && D.duzelt) {
        if (Math.abs(p[0] - is.a[0]) < 12) p = [is.a[0], p[1]];
        if (Math.abs(p[1] - is.a[1]) < 12) p = [p[0], is.a[1]];
      }
      is.o = { t: "c", k: "kalem", r: D.renk, w: D.w, ...sekilP(S, is.a, p) };
      is.b = p;
      x.drawImage(alt, 0, 0);
      yaz(x, is.o);
      if (D.ayna) yaz(x, esle(is.o));
    } else if (is.t === "sec") {
      const p = nok(e),
        m = is.m,
        dx = p[0] - is.a[0],
        dy = p[1] - is.a[1];
      if (!is.f && Math.hypot(dx, dy) < px(5)) return;
      if (is.s === "tasi") is.f = (q) => [q[0] + dx, q[1] + dy, ...q.slice(2)];
      else if (is.s === "buyut") {
        const s0 = Math.hypot(is.a[0] - m[0], is.a[1] - m[1]),
          k_ = cl(Math.hypot(p[0] - m[0], p[1] - m[1]) / (s0 || 1), 0.08, 12);
        is.f = (q) => [m[0] + (q[0] - m[0]) * k_, m[1] + (q[1] - m[1]) * k_, ...q.slice(2)];
      } else {
        let g = Math.atan2(p[1] - m[1], p[0] - m[0]) - Math.atan2(is.a[1] - m[1], is.a[0] - m[0]);
        const C = Math.cos(g),
          S_ = Math.sin(g);
        is.f = (q) => [
          m[0] + (q[0] - m[0]) * C - (q[1] - m[1]) * S_,
          m[1] + (q[0] - m[0]) * S_ + (q[1] - m[1]) * C,
          ...q.slice(2),
        ];
      }
      x.drawImage(alt, 0, 0);
      const y = { ...is.o, p: is.o.p.map(is.f) };
      yaz(x, y);
      const es = sec.o;
      sec.o = y;
      ust();
      sec.o = es;
    }
  };
  const bitir = (e) => {
    if (!P.delete(e.pointerId)) return;
    if (kis) {
      P.size < 2 ? (kis = null) : kisKur();
      is = null;
      return;
    }
    const i = is;
    is = null;
    if (!i || i.t === "bitti") return;
    if (e.type !== "pointerup") {
      bas();
      return;
    }
    if (i.t === "ciz") {
      const o = i.o,
        r = duzgun(o.p, { duzelt: D.duzelt, kapat: o.t !== "sil" && D.duzelt });
      let p = r.p;
      if (D.ayna && o.t !== "sil" && p.length > 2) {
        // uçlar ayna çizgisine yakınsa birleştir
        for (const j of [0, p.length - 1]) if (Math.abs(p[j][0] - CW / 2) < 22) p[j] = [CW / 2, ...p[j].slice(1)];
      }
      ekle({ ...o, p, ...(r.kap ? { kap: 1 } : {}) });
      bas();
    } else if (i.t === "sekil") {
      if (i.o && Math.hypot(i.b[0] - i.a[0], i.b[1] - i.a[1]) > 12)
        ekle({ ...i.o, p: i.o.p.map((q) => q.map((v) => +v.toFixed(1))) });
      bas();
    } else if (i.t === "dol") {
      const o = { t: "dol", q: i.p.map((v) => +v.toFixed(1)), r: D.arac === "delik" ? DELIK : D.renk };
      if (kova(x, ...o.q, o.r)) ekle(o);
      else tost("Bu alan kapalı değil, boya dışarı taşar. Açık kalan yeri çizgiyle kapat.");
      bas();
    } else if (i.t === "sec" && i.f) {
      const f = i.f,
        d = (o) =>
          o.t === "dol"
            ? { ...o, q: f(o.q) }
            : { ...o, p: o.p.map((q) => f(q).map((v, j) => +v.toFixed(j > 1 ? 2 : 1))) };
      secDegis(d, d);
    }
  };
  M.onpointerup = M.onpointercancel = M.onlostpointercapture = bitir;
  M.onwheel = (e) => {
    e.preventDefault();
    const b = M.getBoundingClientRect(),
      n = cl(z * Math.exp(-e.deltaY * 0.0015), 0.6, 10),
      ox = e.clientX - b.left,
      oy = e.clientY - b.top;
    tx = ox - ((ox - tx) * n) / z;
    ty = oy - ((oy - ty) * n) / z;
    z = n;
    yer();
    ust();
  };
  const tus = (e) => {
    if (/^(INPUT|TEXTAREA)$/.test(e.target.tagName) && e.target.type !== "range") return;
    const q = e.key.toLowerCase();
    if ((e.ctrlKey || e.metaKey) && q === "z") {
      e.preventDefault();
      dugme(e.shiftKey ? "ileri" : "geri");
    } else if ((e.ctrlKey || e.metaKey) && q === "y") {
      e.preventDefault();
      dugme("ileri");
    } else if ((q === "delete" || q === "backspace") && sec) dugme("sil");
    else if (q === "escape") kapat();
  };
  addEventListener("keydown", tus);
  let bitti = false;
  const gercek = () => {
      if (bitti) return;
      bitti = true;
      removeEventListener("keydown", tus);
      removeEventListener("popstate", gercek);
      ro.disconnect();
      k.remove();
      sakla();
      ON.length = 0;
      kapanis();
    },
    kapat = () => {
      if (history.state?.tuval) history.back();
      else gercek();
      setTimeout(gercek, 350);
    };
  history.pushState({ tuval: 1 }, "");
  addEventListener("popstate", gercek);
  const ro = new ResizeObserver(() => {
    if (z === 1) sigdir();
  });
  ro.observe(M);
  alt_();
  sigdir();
  bas();
}
