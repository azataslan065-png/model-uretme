// Claude'un yazdığı tasarım tarifini (JSON) 3B modele çeviren motor
import * as THREE from "three";
import {
  Kit,
  V,
  T,
  mix,
  cl,
  rng,
  kutu,
  torna,
  sil,
  kure,
  simit,
  cek,
  kirik,
  yuzey,
  kart,
  yaprakDoku,
} from "./kit.js";
import { ARAC } from "./g_arac.js";
import { DOGA, kayaGeo } from "./g_doga.js";
import { guessJoints, isaretle, autoSkin, storeRest } from "./rig.js";
export const HAZIR = { ...ARAC, ...DOGA };
const PI = Math.PI,
  D = PI / 180;
export function varsayilan(id, o = {}) {
  const g = HAZIR[id],
    p = {};
  for (const k in g.s || {}) p[k] = g.s[k].d;
  for (const k in g.b || {}) p[k] = g.b[k][1];
  for (const k in g.c || {}) p[k] = g.c[k][1];
  if (g.tip) p.tip = g.tip[2];
  for (const k in o || {}) {
    if (k === "tip" && !g.tip?.[1][o.tip]) continue;
    if (g.s?.[k]) p[k] = cl(+o[k] || g.s[k].d, g.s[k].a, g.s[k].b);
    else if (k in p) p[k] = o[k];
  }
  return p;
}
const say = (x, d = 0) => (Number.isFinite(+x) && x !== null && x !== "" ? +x : d),
  uc = (a, d = [0, 0, 0]) =>
    Array.isArray(a)
      ? [say(a[0], d[0]), say(a[1], d[1]), say(a[2], d[2])]
      : typeof a === "number"
        ? [a, a, a]
        : d,
  poz = (x) => Math.max(1e-4, Math.abs(say(x, 0.1)));
const nokta = (l, n) =>
  (Array.isArray(l) ? l : [])
    .filter(Array.isArray)
    .map((q) => Array.from({ length: n }, (_, i) => say(q[i])))
    .filter((q, i, a) => !i || Math.hypot(...q.map((x, j) => x - a[i - 1][j])) > 1e-6);
const RENK = (c) =>
  typeof c === "string" && /^#[0-9a-f]{6}$/i.test(c)
    ? c
    : typeof c === "string" && /^#[0-9a-f]{3}$/i.test(c)
      ? "#" + [...c.slice(1)].map((x) => x + x).join("")
      : null;
const TURLER = new Set([
  "duz",
  "mat",
  "boya",
  "krom",
  "celik",
  "metal",
  "cam",
  "koyucam",
  "isik",
  "ahsap",
  "parke",
  "tugla",
  "beton",
  "kabuk",
  "kaya",
  "kiremit",
  "cim",
  "eskimetal",
  "kumas",
  "lastik",
  "asfalt",
  "siva",
  "pul",
  "panel",
  "deri",
  "oluk",
  "fayans",
  "tuy",
]);
const IKI = {
  ahsap: 0.6,
  parke: 0.6,
  tugla: 1.7,
  kaya: 0.65,
  kiremit: 0.75,
  cim: 1.35,
  kumas: 0.85,
  pul: 1.4,
  panel: 0.7,
  fayans: 0.6,
  tuy: 0.6,
  kabuk: 0.45,
  eskimetal: 0.4,
};
function malz(o) {
  o = o && typeof o === "object" ? o : {};
  const t = TURLER.has(o.tur) ? o.tur : "duz",
    c = RENK(o.renk) || "#b8b4ac";
  let c2 = RENK(o.renk2);
  if (!c2) {
    const q = new THREE.Color(c);
    q.multiplyScalar(IKI[t] || 0.7);
    q.r = Math.min(1, q.r);
    q.g = Math.min(1, q.g);
    q.b = Math.min(1, q.b);
    c2 = "#" + q.getHexString();
  }
  return [
    t,
    c,
    c2,
    {
      r: o.puruz != null ? cl(say(o.puruz, 0.5), 0.03, 1) : undefined,
      m: o.metal != null ? cl(say(o.metal)) : undefined,
      o: o.saydam != null ? cl(1 - say(o.saydam), 0.08, 1) : undefined,
      e: o.guc != null ? cl(say(o.guc), 0, 6) : undefined,
    },
  ];
}
// --- organik: yumuşak birleşen kapsüller ---
function organik(k, s, varsay) {
  const L = (s.t || []).slice(0, 140).map((b) => {
    const a = uc(b.a),
      e = b.b ? uc(b.b) : a,
      r = poz(b.r ?? 0.1),
      r2 = b.r2 != null ? poz(b.r2) : r,
      o = b.o ? uc(b.o, [1, 1, 1]).map(poz) : null;
    return { a: V(...a), b: V(...e), r, r2, o, cik: !!b.cik, m: b.m || varsay };
  });
  if (!L.length) return;
  const y = Math.max(1e-5, say(s.yumusak, 0.03));
  const bb = new THREE.Box3();
  let kr = 1e9;
  for (const b of L) {
    if (b.cik) continue;
    const R = Math.max(b.r, b.r2) * (b.o ? Math.max(...b.o) : 1) + y;
    for (const q of [b.a, b.b]) {
      bb.expandByPoint(q.clone().subScalar(R));
      bb.expandByPoint(q.clone().addScalar(R));
    }
    kr = Math.min(kr, Math.min(b.r, b.r2) * (b.o ? Math.min(...b.o) : 1));
  }
  const S = bb.getSize(V(0, 0, 0)),
    N = 56 * Math.pow(k.q, 0.6) + 28,
    mx = Math.max(S.x, S.y, S.z);
  let h = Math.max(mx / 150, Math.min(mx / N, Math.max(kr * 0.55, mx / 140)));
  while ((S.x * S.y * S.z) / h ** 3 > 2.6e6) h *= 1.12;
  const P = 2,
    X = Math.ceil(S.x / h) + 2 * P + 1,
    Y = Math.ceil(S.y / h) + 2 * P + 1,
    Z = Math.ceil(S.z / h) + 2 * P + 1,
    o = bb.min.clone().subScalar(h * P),
    F = new Float32Array(X * Y * Z).fill(1e3),
    W = new Uint8Array(X * Y * Z);
  const d1 = (b, x, y0, z) => {
    const O = b.o || [1, 1, 1];
    let ax = (x - b.a.x) / O[0],
      ay = (y0 - b.a.y) / O[1],
      az = (z - b.a.z) / O[2];
    const bx = (b.b.x - b.a.x) / O[0],
      by = (b.b.y - b.a.y) / O[1],
      bz = (b.b.z - b.a.z) / O[2],
      q = bx * bx + by * by + bz * bz,
      t = q > 1e-12 ? cl((ax * bx + ay * by + az * bz) / q) : 0,
      r = mix(b.r, b.r2, t);
    ax -= bx * t;
    ay -= by * t;
    az -= bz * t;
    const n = Math.hypot(ax, ay, az);
    if (!b.o) return n - r;
    const g = Math.hypot(ax / O[0], ay / O[1], az / O[2]);
    return g < 1e-9 ? -r * Math.min(...O) : (n * (n - r)) / g;
  };
  const alan = (b, f) => {
    const R = Math.max(b.r, b.r2) * (b.o ? Math.max(...b.o) : 1) + y + h * 2.5,
      q = (v, m, M) => cl(v, m, M) | 0;
    const x0 = q((Math.min(b.a.x, b.b.x) - R - o.x) / h, 0, X - 1),
      x1 = q((Math.max(b.a.x, b.b.x) + R - o.x) / h + 1, 0, X - 1),
      y0 = q((Math.min(b.a.y, b.b.y) - R - o.y) / h, 0, Y - 1),
      y1 = q((Math.max(b.a.y, b.b.y) + R - o.y) / h + 1, 0, Y - 1),
      z0 = q((Math.min(b.a.z, b.b.z) - R - o.z) / h, 0, Z - 1),
      z1 = q((Math.max(b.a.z, b.b.z) + R - o.z) / h + 1, 0, Z - 1);
    for (let z = z0; z <= z1; z++)
      for (let j = y0; j <= y1; j++)
        for (let i = x0; i <= x1; i++) f(i + X * (j + Y * z), d1(b, o.x + i * h, o.y + j * h, o.z + z * h));
  };
  const near = new Float32Array(F.length).fill(1e3);
  L.forEach((b, bi) => {
    if (b.cik) return;
    alan(b, (i, d) => {
      const a = F[i];
      if (d < near[i]) {
        near[i] = d;
        W[i] = bi;
      }
      if (a > 999) {
        F[i] = d;
        return;
      }
      const g = Math.max(y - Math.abs(a - d), 0) / y;
      F[i] = Math.min(a, d) - g * g * y * 0.25;
    });
  });
  for (const b of L)
    if (b.cik)
      alan(b, (i, d) => {
        const a = F[i],
          e = -d,
          g = Math.max(y - Math.abs(a - e), 0) / y;
        F[i] = Math.max(a, e) + g * g * y * 0.25;
      });
  // yüzey ağı
  const id = new Int32Array(F.length).fill(-1),
    Vx = [],
    co = [0, 1, X, X + 1, X * Y, X * Y + 1, X * Y + X, X * Y + X + 1],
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
    ],
    vm = [];
  for (let z = 0; z < Z - 1; z++)
    for (let j = 0; j < Y - 1; j++)
      for (let i = 0; i < X - 1; i++) {
        const c = i + X * (j + Y * z);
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
        id[c] = Vx.length / 3;
        Vx.push(o.x + (i + sx / n) * h, o.y + (j + sy / n) * h, o.z + (z + sz / n) * h);
        vm.push(W[c]);
      }
  const by = {},
    ek = (a, b, c, d, t) => {
      if (a < 0 || b < 0 || c < 0 || d < 0) return;
      const m = L[vm[a]].m;
      (by[m] ||= []).push(...(t ? [a, b, c, a, c, d] : [a, c, b, a, d, c]));
    },
    XY = X * Y;
  for (let z = 1; z < Z - 1; z++)
    for (let j = 1; j < Y - 1; j++)
      for (let i = 1; i < X - 1; i++) {
        const c = i + X * (j + Y * z),
          a = F[c] < 0;
        if (a !== F[c + 1] < 0) ek(id[c - X - XY], id[c - XY], id[c], id[c - X], a);
        if (a !== F[c + X] < 0) ek(id[c - 1 - XY], id[c - 1], id[c], id[c - XY], a);
        if (a !== F[c + XY] < 0) ek(id[c - 1 - X], id[c - X], id[c], id[c - 1], a);
      }
  const all = Object.values(by).flat();
  if (!all.length) return;
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(Vx, 3));
  g.setIndex(all);
  g.computeVertexNormals();
  for (const m in by) {
    const q = new THREE.BufferGeometry();
    q.setAttribute("position", g.attributes.position);
    q.setAttribute("normal", g.attributes.normal);
    q.setIndex(by[m]);
    k.add(m, q);
  }
}
// --- kesitlerden pürüzsüz gövde ---
function loft(k, s, m) {
  let K = (s.kesit || []).filter((q) => q && Array.isArray(q.p)).slice(0, 60);
  if (K.length < 2) return;
  const C = K.map((q) => V(...uc(q.p))),
    n = k.n(Math.min(140, K.length * 9)),
    nv = k.n(36, 16),
    ks = !!s.koseli;
  const crv = ks ? null : new THREE.CatmullRomCurve3(C, !!s.kapali, "centripetal");
  const val = (f, t) => {
    const u = t * (K.length - 1),
      i = Math.min(K.length - 2, Math.floor(u)),
      w = u - i;
    const a = f(K[Math.max(0, i - 1)]),
      b = f(K[i]),
      c = f(K[i + 1]),
      d = f(K[Math.min(K.length - 1, i + 2)]);
    if (ks) return mix(b, c, w);
    const r = b + 0.5 * w * (c - a + w * (2 * a - 5 * b + 4 * c - d + w * (3 * (b - c) + d - a)));
    return cl(r, Math.min(b, c) - Math.abs(c - b) * 0.15, Math.max(b, c) + Math.abs(c - b) * 0.15);
  };
  const pt = (t) =>
    ks
      ? (() => {
          const u = t * (K.length - 1),
            i = Math.min(K.length - 2, Math.floor(u));
          return C[i].clone().lerp(C[i + 1], u - i);
        })()
      : crv.getPoint(t);
  const tg = (t) =>
    pt(Math.min(1, t + 0.004))
      .sub(pt(Math.max(0, t - 0.004)))
      .normalize();
  const ust = V(...uc(s.ust, [0, 1, 0])).normalize(),
    t0 = tg(0.5);
  if (Math.abs(t0.dot(ust)) > 0.9) ust.set(0, 0, 1);
  let on = null;
  const cer = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n,
      d = tg(t);
    let x = ust.clone().cross(d);
    if (x.lengthSq() < 1e-4) x = on ? on.clone() : V(1, 0, 0);
    x.normalize();
    if (on && x.dot(on) < 0) x.negate();
    on = x;
    const yy = d.clone().cross(x).normalize();
    cer.push([pt(t), x, yy]);
  }
  const f = (u, v, i) => {
    const [c, x, y] = cer[i],
      t = i / n,
      w =
        Math.max(
          1e-4,
          val((q) => say(q.b?.[0], 0.1), t),
        ) / 2,
      hh =
        Math.max(
          1e-4,
          val((q) => say(q.b?.[1] ?? q.b?.[0], 0.1), t),
        ) / 2,
      us = cl(
        val((q) => say(q.us, 2), t),
        0.6,
        12,
      ),
      dn = val((q) => say(q.don), t) * D,
      a = v * 2 * PI,
      C0 = Math.cos(a),
      S0 = Math.sin(a),
      px = Math.sign(C0) * Math.pow(Math.abs(C0), 2 / us) * w,
      py = Math.sign(S0) * Math.pow(Math.abs(S0), 2 / us) * hh;
    const X = px * Math.cos(dn) - py * Math.sin(dn),
      Yy = px * Math.sin(dn) + py * Math.cos(dn);
    return c.clone().addScaledVector(x, X).addScaledVector(y, Yy).toArray();
  };
  const orta = C.reduce((a, b) => a.add(b), V(0, 0, 0)).multiplyScalar(1 / C.length);
  yuzey(k, n, nv, f, m, { mer: orta.toArray() });
  if (!s.acik && !s.kapali)
    for (const i of [0, n]) {
      const H = Array.from({ length: nv }, (_, j) => V(...f(0, j / nv, i))),
        g = new THREE.BufferGeometry(),
        q = [],
        c = cer[i][0],
        dd = tg(i / n).multiplyScalar(i ? 1 : -1);
      for (let j = 0; j < nv; j++) {
        const a = H[j],
          b = H[(j + 1) % nv],
          nn = a.clone().sub(c).cross(b.clone().sub(c));
        q.push(
          ...c.toArray(),
          ...(nn.dot(dd) > 0 ? [...a.toArray(), ...b.toArray()] : [...b.toArray(), ...a.toArray()]),
        );
      }
      g.setAttribute("position", new THREE.Float32BufferAttribute(q, 3));
      g.computeVertexNormals();
      k.add(m, g);
    }
}
function yazi(k, s, ek) {
  const t = String(s.t ?? "").slice(0, 60),
    [w, h] = [poz(s.b?.[0] ?? 1), poz(s.b?.[1] ?? 0.3)],
    c = document.createElement("canvas");
  const W = (c.width = Math.round(cl(1024 * Math.min(1, w / h), 128, 1024))),
    Hh = (c.height = Math.round(cl((W * h) / w, 32, 1024))),
    x = c.getContext("2d");
  x.fillStyle = RENK(s.zemin) || "#ffffff";
  x.fillRect(0, 0, W, Hh);
  x.fillStyle = RENK(s.renk) || "#111111";
  let f = Hh * 0.72;
  x.font = `${s.kalin === false ? 500 : 800} ${f}px system-ui,sans-serif`;
  const o = x.measureText(t).width;
  if (o > W * 0.92) {
    f *= (W * 0.92) / o;
    x.font = `800 ${f}px system-ui,sans-serif`;
  }
  x.textAlign = "center";
  x.textBaseline = "middle";
  x.fillText(t, W / 2, Hh * 0.53);
  const m = new THREE.CanvasTexture(c);
  m.colorSpace = THREE.SRGBColorSpace;
  m.flipY = false;
  const ad = "Yazi_" + (ek.y = (ek.y || 0) + 1);
  ek.def[ad] = ["doku", "#ffffff", 0, { map: m, r: 0.5 }];
  const g = new THREE.PlaneGeometry(w, h),
    u = g.attributes.uv;
  for (let i = 0; i < u.count; i++) u.setY(i, 1 - u.getY(i));
  k.add(ad, g, null, { uv: true });
}
function yaprak(k, s, ek) {
  const c1 = RENK(s.renk) || "#4f7a2c",
    c2 = RENK(s.renk2) || c1,
    tur = ["genis", "igne", "palmiye", "tek", "cicek"].includes(s.tur) ? s.tur : "genis",
    ad = "Yaprak_" + tur + c1.slice(1) + c2.slice(1);
  ek.def[ad] ||= ["doku", "#ffffff", 0, { map: yaprakDoku(tur, c1, c2, 3), a: 0.4, cift: 1 }];
  const n = Math.min(3000, Math.round(say(s.n, 120) * Math.min(1.6, k.q))),
    b = uc(s.b, [1, 1, 1]),
    y = poz(s.boy ?? Math.min(...b.map(poz)) * 0.35),
    r = k.r;
  for (let i = 0; i < n; i++) {
    const v = V(r.s(1), r.s(1), r.s(1)).normalize().multiplyScalar(Math.pow(r(), 0.45));
    k.add(
      ad,
      kart(y * r.r(0.8, 1.2), y * r.r(0.9, 1.3)),
      T((v.x * b[0]) / 2, (v.y * b[1]) / 2, (v.z * b[2]) / 2, r.r(-0.4, 1.6), r() * 6.28, r.s(0.9)),
      { uv: true },
    );
  }
}
const kon = (p, r, o) =>
  new THREE.Matrix4().compose(
    V(...uc(p)),
    new THREE.Quaternion().setFromEuler(new THREE.Euler(...uc(r).map((x) => x * D), "YXZ")),
    V(...uc(o, [1, 1, 1]).map((x) => x || 1e-3)),
  );
// aynalanan parçalar kendi eklemini alır; simetri düzlemindeki eklem ortaktır
function eklemBul(k, ek, ad, ekk, M) {
  const t = ek.r.eklemler?.[ad],
    p = Array.isArray(t?.p) ? V(...uc(t.p)) : null;
  if (ekk && p && p.clone().applyMatrix4(M).distanceTo(p) < ek.boy * 0.002) ekk = "";
  const key = ad + "|" + ekk;
  if (ek.ej.has(key)) return ek.ej.get(key).i;
  const ust =
    t?.ust && t.ust !== ad && (ek.der = (ek.der || 0) + 1) < 12 ? eklemBul(k, ek, String(t.ust), ekk, M) : 0;
  ek.der = 0;
  const i = k.E.length;
  k.E.push({
    ad: (ad.normalize("NFD").replace(/[^\w]/g, "") || "eklem") + (ekk ? "_" + ekk : ""),
    p: p ? p.applyMatrix4(M) : null,
    ust,
  });
  ek.ej.set(key, { i, ad, M: ekk ? M.clone() : new THREE.Matrix4() });
  return i;
}
function parca(k, q, ek, dr = 0) {
  if (!q || typeof q !== "object" || dr > 6) return;
  if (++ek.n > 6000) return;
  const m = ek.def[q.m] ? q.m : ek.ilk;
  const eb = k.bone;
  if (q.e) k.bone = eklemBul(k, ek, String(q.e), ek.ek, ek.M);
  if (!dr) ek.ust = ek.si;
  const ciz = () => {
    k.pi = ek.ust + ":" + (ek.yp = (ek.yp || 0) + 1) + (q.s === "yaprak" ? ":y" : "");
    try {
      switch (q.s) {
        case "kutu": {
          const b = uc(q.b, [1, 1, 1]).map(poz);
          k.add(
            m,
            kutu(
              ...b,
              q.yuvarla === 0 ? 0 : poz(q.yuvarla ?? Math.min(...b) * 0.06),
              say(q.yuvarla) > Math.min(...b) * 0.2 ? 4 : 2,
            ),
          );
          break;
        }
        case "silindir": {
          const r = q.r == null ? 0.1 : Math.max(0, say(q.r)),
            r2 = q.r2 == null ? r : Math.max(0, say(q.r2)),
            h = poz(q.h ?? 1),
            kn = Math.max(3, say(q.kenar) || k.n(Math.max(r, r2) / ek.boy > 0.15 ? 48 : 24, 10));
          k.add(
            m,
            kn < 12 || r < 1e-4 || r2 < 1e-4
              ? kirik(new THREE.CylinderGeometry(r2, r, h, kn), 0.7)
              : sil(r, r2, h, kn, q.pah === 0 ? 0 : poz(q.pah ?? Math.min(r, r2, h) * 0.08)),
          );
          break;
        }
        case "kure": {
          const b = q.b ? uc(q.b, [1, 1, 1]).map(poz) : [2, 2, 2].map((x) => x * poz(q.r ?? 0.5));
          const g = kure(
            0.5,
            k.n(40, 16),
            k.n(26, 12),
            0,
            PI * 2,
            say(q.ust) * D,
            cl(say(q.alt, 180) - say(q.ust), 1, 180) * D,
          );
          k.add(m, g, new THREE.Matrix4().makeScale(...b));
          break;
        }
        case "torna": {
          const n = nokta(q.n, 2);
          if (n.length > 1) {
            let P = n;
            if (q.duz === false && n.length > 2) {
              const c = new THREE.SplineCurve(n.map((a) => new THREE.Vector2(...a)));
              P = c.getPoints(Math.min(160, k.n(n.length * 7))).map((a) => [a.x, a.y]);
            }
            const y0 = P[0][1],
              y1 = P[P.length - 1][1];
            if (y1 < y0) P = [...P].reverse();
            k.add(m, torna(P, Math.max(3, say(q.kenar) || k.n(52, 18)), cl(say(q.aci, 360), 1, 360) * D));
          }
          break;
        }
        case "cek": {
          let n = nokta(q.n, 2);
          if (n.length > 2) {
            if (q.egri) {
              const c = new THREE.SplineCurve([...n, n[0]].map((a) => new THREE.Vector2(...a)));
              n = c
                .getPoints(Math.min(200, n.length * 8))
                .map((a) => [a.x, a.y])
                .slice(0, -1);
            }
            const d = poz(q.d ?? 0.1);
            k.add(
              m,
              cek(
                n,
                d,
                q.pah === 0 ? 0 : Math.min(d * 0.4, poz(q.pah ?? d * 0.06)),
                (q.delik || []).map((h) => nokta(h, 2)).filter((h) => h.length > 2),
              ),
            );
          }
          break;
        }
        case "boru": {
          const n = nokta(q.n, 3).map((a) => V(...a));
          if (n.length > 1) {
            const r = poz(q.r ?? 0.02),
              r2 = q.r2 == null ? r : Math.max(1e-4, say(q.r2)),
              dz = q.duz || n.length === 2,
              c = dz
                ? (() => {
                    const p = new THREE.CurvePath();
                    for (let i = 0; i < n.length - 1; i++) p.add(new THREE.LineCurve3(n[i], n[i + 1]));
                    if (q.kapali) p.add(new THREE.LineCurve3(n[n.length - 1], n[0]));
                    return p;
                  })()
                : new THREE.CatmullRomCurve3(n, !!q.kapali, "centripetal"),
              ns = n.length === 2 ? 1 : k.n(Math.min(160, n.length * 9)),
              nr = k.n(r / ek.boy > 0.03 ? 20 : 10, 6);
            const g = new THREE.TubeGeometry(c, Math.max(1, ns), 1, nr, !!q.kapali && !dz),
              p = g.attributes.position,
              N = g.attributes.normal;
            for (let i = 0; i < p.count; i++) {
              const t = Math.floor(i / (nr + 1)) / Math.max(1, ns),
                w = mix(r, r2, t);
              p.setXYZ(
                i,
                p.getX(i) + N.getX(i) * (w - 1),
                p.getY(i) + N.getY(i) * (w - 1),
                p.getZ(i) + N.getZ(i) * (w - 1),
              );
            }
            k.add(m, g);
            if (!q.kapali)
              for (const [a, w] of [
                [n[0], r],
                [n[n.length - 1], r2],
              ])
                k.add(m, kure(w, nr, 8), T(a.x, a.y, a.z));
          }
          break;
        }
        case "simit":
          k.add(
            m,
            simit(poz(q.R ?? 0.5), poz(q.r ?? 0.1), k.n(56, 20), k.n(18, 8), cl(say(q.aci, 360), 1, 360) * D),
          );
          break;
        case "loft":
          loft(k, q, m);
          break;
        case "organik":
          organik(k, q, m);
          break;
        case "kaya":
          k.add(
            m,
            kayaGeo(
              uc(q.b, [1, 1, 1]).map(poz),
              cl(say(q.puruz, 1), 0, 2),
              say(q.tohum, ek.n),
              Math.min(1, k.q * 0.6),
            ),
          );
          break;
        case "yaprak":
          yaprak(k, q, ek);
          break;
        case "yazi":
          yazi(k, q, ek);
          break;
        case "hazir": {
          const id = q.ad;
          if (HAZIR[id]) {
            const p = varsayilan(id, q.p),
              on = "h" + ++ek.h + "_",
              a = k.add.bind(k),
              d0 = k.def;
            const def = {};
            const tmp = k.add;
            k.def = null;
            k.add = function (ad, g, mm, o) {
              return Kit.prototype.add.call(k, on + ad, g, mm, o);
            };
            try {
              Object.assign(def, HAZIR[id].f(k, p));
            } finally {
              k.add = tmp;
              k.def = d0;
            }
            for (const x in def) ek.def[on + x] = def[x];
          }
          break;
        }
        case "grup":
          break;
        default:
          if (q.s) ek.hata.push("bilinmeyen şekil: " + String(q.s).slice(0, 20));
      }
    } catch (e) {
      ek.hata.push(String(q.s) + ": " + e.message);
    }
    for (const a of Array.isArray(q.alt) && q.s !== "kure" ? q.alt : []) parca(k, a, ek, dr + 1);
  };
  const yer = () => k.it(kon(q.p, q.r_ || q.don, q.o), ciz);
  const tek = (f) => {
    const a = String(q.ayna || "");
    const y = [[1, 1]];
    if (a.includes("x")) y.push([-1, 1]);
    if (a.includes("z")) y.push(...y.map(([x, z]) => [x, -z]));
    for (const [x, z] of y) {
      if (x === 1 && z === 1) f();
      else {
        const A = k.P.clone(),
          S = new THREE.Matrix4().makeScale(x, 1, z),
          M0 = ek.M,
          e0 = ek.ek,
          b0 = k.bone;
        ek.M = A.clone().multiply(S).multiply(A.invert()).multiply(M0);
        ek.ek = e0 + (x < 0 ? "x" : "") + (z < 0 ? "z" : "");
        if (q.e) k.bone = eklemBul(k, ek, String(q.e), ek.ek, ek.M);
        k.it(S, f);
        ek.M = M0;
        ek.ek = e0;
        k.bone = b0;
      }
    }
  };
  const t = q.tekrar;
  let L = [null];
  const cok = (t) => {
    const n = cl(Math.round(say(t.n, 1)), 1, 400);
    if (t.cevre) {
      const e = String(t.cevre)[0],
        a = say(t.aci, 360),
        tam = Math.abs(a) >= 359.9;
      return Array.from({ length: n }, (_, i) => {
        const d = (tam ? i / n : n > 1 ? i / (n - 1) : 0) * a * D + say(t.bas) * D;
        return kon(uc(t.adim).map((x) => x * i)).multiply(
          new THREE.Matrix4()["makeRotation" + (e === "x" ? "X" : e === "z" ? "Z" : "Y")](d),
        );
      });
    }
    const d = uc(t.adim),
      dn = uc(t.don);
    return Array.from({ length: n }, (_, i) =>
      kon(
        d.map((x) => x * i),
        dn.map((x) => x * i),
      ),
    );
  };
  if (t) {
    const l = Array.isArray(t) ? t : [t];
    L = l
      .reduce(
        (a, x) => {
          const c = cok(x);
          return a.flatMap((m) => c.map((q) => (m ? m.clone().multiply(q) : q)));
        },
        [null],
      )
      .slice(0, 1500);
  }
  tek(() => {
    for (const m of L) m ? k.it(m, yer) : yer();
  });
  k.bone = eb;
}
const CANLI = {
  insansi: "human",
  dortayak: "dort",
  kus: "kus",
  ejderha: "dort",
  dinozor: "dino",
  balik: "balik",
  orumcek: "orumcek",
  yilan: "yilan",
};
const EKS = { x: [1, 0, 0], y: [0, 1, 0], z: [0, 0, 1] };
export async function uretRecete(
  r,
  { kalite = "high", tex = 1024, seed = 7, olcek = 1 } = {},
  ilerle = () => {},
  denet = null,
) {
  const q = { low: 0.45, medium: 0.8, high: 1.15, ultra: 1.9, film: 2.6 }[kalite] || 1,
    k = new Kit(q, seed, tex);
  const def = {};
  for (const a in r.malzemeler || {}) def[a] = malz(r.malzemeler[a]);
  if (!Object.keys(def).length) def.Malzeme = malz({});
  k.def = def;
  const L = Array.isArray(r.parcalar) ? r.parcalar : [];
  const boy = Math.max(0.01, ...uc(r.olcu, [1, 1, 1]));
  const ek = {
    def,
    r,
    ilk: Object.keys(def)[0],
    hata: [],
    n: 0,
    h: 0,
    boy,
    ek: "",
    M: new THREE.Matrix4(),
    ej: new Map(),
  };
  if (denet) k.log = [];
  for (let i = 0; i < L.length; i++) {
    ek.si = i;
    parca(k, L[i], ek);
    if (i % 12 === 11) {
      ilerle("Parçalar birleştiriliyor", (i / L.length) * 0.6);
      await new Promise((r) => setTimeout(r));
    }
  }
  if (!k.k.size)
    throw Object.assign(new Error("bos"), {
      kul: "Tasarımdan çizilebilir parça çıkmadı. Tarifi biraz daha açık yazıp yeniden dene.",
    });
  if (denet) Object.assign(denet, denetle(k.log, L));
  const rg = CANLI[r.canli];
  if (rg) k.E.length = 1;
  // konumu verilmeyen eklem: bağlı parçaların ortası
  if (k.E.some((e) => !e.p)) {
    const bb = k.E.map(() => new THREE.Box3());
    for (const l of k.k.values())
      for (const g of l) {
        const i = g.attributes.skinIndex?.getX(0) || 0;
        if (k.E[i] && !k.E[i].p) {
          g.computeBoundingBox();
          bb[i].union(g.boundingBox);
        }
      }
    k.E.forEach((e, i) => {
      if (!e.p) e.p = bb[i].isEmpty() ? V(0, 0, 0) : bb[i].getCenter(V(0, 0, 0));
    });
  }
  const G = await k.bitir(def, (a, v) => ilerle("Malzemeler hazırlanıyor", 0.6 + v * (rg ? 0.2 : 0.4)));
  const s = say(olcek, 1);
  const b = new THREE.Box3();
  for (const m of G.children) {
    m.geometry.computeBoundingBox();
    b.union(m.geometry.boundingBox);
  }
  for (const m of G.children) {
    m.geometry.translate(0, -b.min.y, 0);
    if (s !== 1) m.geometry.scale(s, s, s);
    m.geometry.computeBoundingBox();
    m.geometry.computeBoundingSphere();
  }
  const ud = { recete: r, rp: { kalite, tex, seed, olcek: s }, hata: ek.hata };
  G.userData = ud;
  if (rg && kalite !== "low") {
    const kn = ["kanat_1_l", "kanat_2_l", "kanat_3_l", "kanat_uc_l"],
      va = new Set(Object.keys(r.isaret || {}).concat(r.canli === "ejderha" ? kn : []));
    for (const x of ["kanat_1_l", "kulak_l", "hortum_1"])
      if (va.has(x))
        (x[1] === "a" ? kn : x[0] === "k" ? ["kulak_uc_l"] : ["hortum_2", "hortum_3", "hortum_uc"]).forEach(
          (y) => va.add(y),
        );
    const J = guessJoints(rg, G, va),
      M = {};
    for (const n in r.isaret || {}) {
      const v = uc(r.isaret[n]);
      if (Array.isArray(r.isaret[n])) M[n] = [v[0] * s, (v[1] - b.min.y) * s, v[2] * s];
    }
    isaretle(J, rg, M);
    const g = await autoSkin(G, rg, J, (m, v) => ilerle(m, 0.8 + v * 0.2));
    g.userData = { ...g.userData, ...ud };
    return g;
  }
  if (k.E.length > 1) {
    const P = k.E.map((e) =>
        e.p
          .clone()
          .setY(e.p.y - b.min.y)
          .multiplyScalar(s),
      ),
      ad = new Set(),
      B = k.E.map((e, i) => {
        const x = new THREE.Bone();
        let n = e.ad,
          z = 2;
        while (ad.has(n)) n = e.ad + "_" + z++;
        ad.add(n);
        x.name = n;
        x.position.copy(P[i]);
        if (e.ust >= 0) {
          x.position.sub(P[e.ust]);
        }
        return x;
      });
    k.E.forEach((e, i) => e.ust >= 0 && B[e.ust].add(B[i]));
    const N = k.E.map((e, i) => B[i].name),
      es = new Map(k.E.map((e, i) => [e.ad, i]));
    const kl = Object.values(k.K).map((c) => ({
      ...c,
      kanal: c.kanal.map((h) => ({ ...h, k: N[es.get(h.k)] })),
    }));
    for (const h of (Array.isArray(r.hareketler) ? r.hareketler : []).slice(0, 16)) {
      const kn = [];
      for (const c of (h.kanallar || h.kanal || []).slice(0, 40))
        for (const [, j] of ek.ej)
          if (j.ad === String(c.e)) {
            const l = new THREE.Matrix3().setFromMatrix4(j.M),
              dt = l.determinant() < 0 ? -1 : 1,
              A = V(...(EKS[c.eksen] || uc(c.eksen, [0, 1, 0])));
            if (!A.lengthSq()) A.set(0, 1, 0);
            const y = V(...uc(c.yol)).applyMatrix3(l);
            kn.push({
              k: N[j.i],
              tip: ["don", "salla", "kay"].includes(c.tip) ? c.tip : "don",
              eksen: A.applyMatrix3(l).multiplyScalar(dt).toArray(),
              aci: cl(say(c.aci, c.tip === "salla" ? 25 : 360), -7200, 7200),
              yol: y.toArray(),
              tur: cl(say(c.tur, 1), 0.1, 60),
              faz: say(c.faz) * D,
            });
          }
      if (kn.length)
        kl.push({
          ad: String(h.ad || "Hareket").slice(0, 40),
          sure: cl(say(h.sure, 2), 0.1, 30),
          dongu: h.dongu !== false,
          kanal: kn,
        });
    }
    const gr = new Set();
    const klipler = kl.filter((c) => !gr.has(c.ad) && gr.add(c.ad));
    if (klipler.length) {
      G.add(B[0]);
      G.updateMatrixWorld(true);
      const sk = new THREE.Skeleton(B);
      for (const m of G.children)
        if (m.isSkinnedMesh) {
          m.bind(sk, new THREE.Matrix4());
          m.frustumCulled = false;
        }
      storeRest(B[0]);
      G.userData = { ...ud, rig: "ozel", skeleton: sk, klipler, hs: [s, s, s] };
    } else
      for (const m of [...G.children]) {
        const x = new THREE.Mesh(m.geometry, m.material);
        x.name = m.name;
        m.geometry.deleteAttribute("skinIndex");
        m.geometry.deleteAttribute("skinWeight");
        G.remove(m);
        G.add(x);
      }
  }
  return G;
}
// --- otomatik denetim: boşta duran ve gömülü kalan parçalar ---
function denetle(log, L) {
  const P = new Map();
  for (const [pi, , g] of log) {
    let p = P.get(pi);
    if (!p)
      P.set(pi, (p = { pi, i: +pi.split(":")[0], y: /:y$/.test(pi), g: [], bb: new THREE.Box3(), n: 0 }));
    p.g.push(g);
    g.computeBoundingBox();
    p.bb.union(g.boundingBox);
    p.n += g.attributes.position.count / 3;
  }
  const A = [...P.values()].slice(0, 900),
    all = new THREE.Box3();
  for (const p of A) all.union(p.bb);
  const S = all.getSize(V(0, 0, 0)),
    mx = Math.max(S.x, S.y, S.z) || 1,
    h = mx / 130,
    o = all.min,
    hc = new Map(),
    a = V(0, 0, 0),
    b = V(0, 0, 0),
    c = V(0, 0, 0),
    up = A.map((_, i) => i),
    bul = (i) => {
      while (up[i] !== i) i = up[i] = up[up[i]];
      return i;
    };
  A.forEach((p, pi) => {
    p.s = [];
    const dz = new Set();
    for (const g of p.g) {
      const q = g.attributes.position;
      for (let i = 0; i < q.count; i += 3) {
        a.fromBufferAttribute(q, i);
        b.fromBufferAttribute(q, i + 1);
        c.fromBufferAttribute(q, i + 2);
        const n = Math.min(60, Math.ceil(Math.max(a.distanceTo(b), b.distanceTo(c), a.distanceTo(c)) / h));
        for (let s = 0; s <= n; s++)
          for (let t = 0; t <= n - s; t++) {
            const u = n ? s / n : 0,
              w = n ? t / n : 0,
              z = 1 - u - w,
              x = a.x * z + b.x * u + c.x * w,
              y = a.y * z + b.y * u + c.y * w,
              k = a.z * z + b.z * u + c.z * w,
              id = (((x - o.x) / h) | 0) + 1024 * (((y - o.y) / h) | 0) + 1048576 * (((k - o.z) / h) | 0);
            if (dz.has(id)) continue;
            dz.add(id);
            p.s.push(x, y, k);
            (hc.get(id) || hc.set(id, new Set()).get(id)).add(pi);
          }
      }
    }
  });
  for (const [id, s] of hc) {
    const l = [...s];
    for (let i = 1; i < l.length; i++) up[bul(l[i])] = bul(l[0]);
    for (const d of [1, 1024, 1048576, 1025, 1023, 1048577, 1048575, 1049600, 1047552]) {
      const t = hc.get(id + d);
      if (t) up[bul([...t][0])] = bul(l[0]);
    }
  }
  const gr = {};
  A.forEach((p, i) => (gr[bul(i)] = (gr[bul(i)] || 0) + p.s.length));
  const ana = +Object.entries(gr).sort((x, y) => y[1] - x[1])[0]?.[0],
    AP = [];
  A.forEach((p, i) => {
    if (bul(i) === ana) for (let j = 0; j < p.s.length; j += 3) AP.push(p.s[j], p.s[j + 1], p.s[j + 2]);
  });
  const bosta = new Map();
  A.forEach((p, i) => {
    if (bul(i) === ana || p.y) return;
    let e = 1e9,
      d = null;
    const s1 = 3 * Math.max(1, (p.s.length / 3 / 60) | 0),
      s2 = 3 * Math.max(1, (AP.length / 3 / 2500) | 0);
    for (let x = 0; x < p.s.length; x += s1)
      for (let y = 0; y < AP.length; y += s2) {
        const u = AP[y] - p.s[x],
          v = AP[y + 1] - p.s[x + 1],
          w = AP[y + 2] - p.s[x + 2],
          q = u * u + v * v + w * w;
        if (q < e) {
          e = q;
          d = [u, v, w];
        }
      }
    if (d && !bosta.has(p.i))
      bosta.set(p.i, { i: p.i, gap: Math.sqrt(e), d, mn: Math.min(...p.bb.getSize(V(0, 0, 0)).toArray()) });
  });
  // gömülü
  const gom = new Map();
  let is = 0;
  const ic = (q, x, y, z) => {
    let n = 0;
    for (const g of q.g) {
      const t = g.attributes.position.array;
      is += t.length / 9;
      for (let i = 0; i < t.length; i += 9) {
        const ay = t[i + 1],
          az = t[i + 2],
          by = t[i + 4],
          bz = t[i + 5],
          cy = t[i + 7],
          cz = t[i + 8];
        const d = (by - ay) * (cz - az) - (cy - ay) * (bz - az);
        if (Math.abs(d) < 1e-14) continue;
        const u = ((y - ay) * (cz - az) - (cy - ay) * (z - az)) / d,
          v = ((by - ay) * (z - az) - (y - ay) * (bz - az)) / d;
        if (u < 0 || v < 0 || u + v > 1) continue;
        if (t[i] + u * (t[i + 3] - t[i]) + v * (t[i + 6] - t[i]) > x) n++;
      }
    }
    return n & 1;
  };
  A.forEach((p, pi) => {
    if (p.y || is > 6e7 || /hazir|kaya/.test(L[p.i]?.s)) return;
    const N = p.s.length / 3,
      st = Math.max(1, (N / 14) | 0);
    let t = 0,
      n = 0,
      kim = -1;
    for (let j = 0; j < N; j += st) {
      const x = p.s[j * 3] + 1.3e-5,
        y = p.s[j * 3 + 1] + 1.7e-5,
        z = p.s[j * 3 + 2] + 1.1e-5;
      t++;
      a.set(x, y, z);
      for (let k = 0; k < A.length; k++) {
        const q = A[k];
        if (
          k === pi ||
          (q.i === p.i && L[p.i]?.s !== "grup") ||
          q.y ||
          q.n > 9000 ||
          L[q.i]?.s === "hazir" ||
          !q.bb.containsPoint(a)
        )
          continue;
        if (ic(q, x, y, z)) {
          n++;
          kim = q.i;
          break;
        }
      }
    }
    const f = n / t;
    if (f > 0.6) {
      const e = gom.get(p.i);
      if (!e || e.f < f) gom.set(p.i, { i: p.i, f, kim });
    }
  });
  return { bosta: [...bosta.values()], gomulu: [...gom.values()], mx };
}
// küçük boşlukları motor kapatır: parça en yakın yüzeye oturtulur
export function oturt(r, d) {
  let n = 0;
  const say2 = new Set(d.bosta.map((x) => x.i));
  for (const x of d.bosta) {
    const q = r.parcalar[x.i];
    if (!q || q.tekrar || x.gap > d.mx * 0.05 || (!Array.isArray(q.p) && q.p != null)) continue;
    const u = 1 + Math.min(d.mx * 0.0008, x.mn * 0.25) / Math.max(1e-6, x.gap);
    const p = uc(q.p);
    q.p = p.map((v, i) => +(v + x.d[i] * u).toFixed(4));
    n++;
  }
  return n;
}
export const raporMetni = (r, d) => {
  const ad = (i) => {
      const q = r.parcalar[i] || {};
      return `#${i} (${q.s || "grup"}${q.m ? ", " + q.m : ""})`;
    },
    f = (x) => +x.toFixed(3);
  return (
    [
      ...d.bosta
        .slice(0, 25)
        .map((x) => `${ad(x.i)} gövdeye değmiyor; en yakın yüzey [${x.d.map(f)}] m ötede.`),
      ...d.gomulu
        .slice(0, 25)
        .map((x) => `${ad(x.i)} yüzeyinin %${Math.round(x.f * 100)}'i ${ad(x.kim)} içinde gömülü.`),
    ].join("\n") || "Boşta duran ya da gömülü parça yok."
  );
};
export const numarali = (r) => {
  const { parcalar, ...b } = r;
  return (
    JSON.stringify(b) +
    "\nPARÇALAR:\n" +
    (parcalar || []).map((p, i) => `#${i} ${JSON.stringify(p)}`).join("\n")
  );
};
// yalnızca değişen parçaları uygula
export function yama(r, y) {
  if (!y || typeof y !== "object") return null;
  if (Array.isArray(y.parcalar) && y.parcalar.length > 2) return y;
  const n = structuredClone(r);
  let d = 0;
  for (const a of ["ad", "olcu", "canli", "isaret", "hareketler"])
    if (y[a] !== undefined) {
      n[a] = y[a];
      d++;
    }
  for (const a of ["malzemeler", "eklemler"])
    if (y[a] && typeof y[a] === "object") {
      n[a] = { ...n[a], ...y[a] };
      d++;
    }
  for (const i in y.degis || {}) {
    const x = +String(i).replace("#", "");
    if (n.parcalar[x] && y.degis[i] && typeof y.degis[i] === "object") {
      n.parcalar[x] = y.degis[i];
      d++;
    }
  }
  const sil = new Set((y.sil || []).map((x) => +String(x).replace("#", "")));
  if (sil.size && sil.size < n.parcalar.length) {
    n.parcalar = n.parcalar.filter((_, i) => !sil.has(i));
    d += sil.size;
  }
  if (Array.isArray(y.ekle)) {
    n.parcalar.push(...y.ekle.filter((x) => x && typeof x === "object"));
    d += y.ekle.length;
  }
  return d ? n : null;
}
// yarıda kesilen JSON'u son tam parçada kapat
export function kurtar(t) {
  let a = t.indexOf("{");
  if (a < 0) return null;
  t = t.slice(a);
  const e = t.lastIndexOf("}");
  try {
    return JSON.parse(t.slice(0, e + 1));
  } catch {}
  for (let i = t.length; i > 20;) {
    i = t.lastIndexOf("}", i - 1);
    if (i < 0) return null;
    let s = t.slice(0, i + 1),
      st = [],
      q = false,
      es = false;
    for (const c of s) {
      if (es) {
        es = false;
        continue;
      }
      if (c === "\\") {
        es = q;
        continue;
      }
      if (c === '"') {
        q = !q;
        continue;
      }
      if (q) continue;
      if (c === "{" || c === "[") st.push(c);
      else if (c === "}" || c === "]") st.pop();
    }
    if (q) continue;
    try {
      const r = JSON.parse(
        s +
          st
            .reverse()
            .map((c) => (c === "{" ? "}" : "]"))
            .join(""),
      );
      if (r.parcalar?.length || r.insan || r.degis || r.ekle || r.sil) return r;
    } catch {}
  }
  return null;
}
// ---- Claude'a verilen yönerge ----
const hz = () =>
  Object.entries(HAZIR)
    .map(
      ([id, g]) =>
        `${id}(${[g.tip ? "tip:" + Object.keys(g.tip[1]).join("|") : "", ...Object.entries(g.s || {}).map(([k, s]) => `${k}:${s.a}..${s.b}=${s.d}`), ...Object.keys(g.b || {}).map((k) => k + ":bool"), ...Object.keys(g.c || {}).map((k) => k + ":#hex")].filter(Boolean).join(", ")})`,
    )
    .join("\n");
export const YONERGE =
  () => `Sen usta bir 3B modelleme sanatçısısın. İstenen nesneyi, aşağıdaki JSON tarif diliyle parça parça, gerçekçi oran ve gerçek ölçülerle (metre) tasarlarsın. Tarifi bir motor ağa çevirir. Yalnızca tek bir JSON nesnesi yaz, açıklama yazma, sayıları en çok 3-4 ondalıkla yaz.

Eksenler: +y yukarı, +z nesnenin ÖNÜ, +x nesnenin soluna bakan izleyiciye göre sağ. Zemin y=0. Açılar derece.
{"ad":"kısa Türkçe ad","olcu":[en,boy,derinlik],"malzemeler":{"Ad":{"tur":"...","renk":"#rrggbb","renk2":"#rrggbb","puruz":0..1,"metal":0..1,"saydam":0..1,"guc":0..6}},"parcalar":[...]}
Malzeme türleri: duz(plastik/boya, puruz ve metal ayarlı) mat boya(parlak araç boyası) krom celik metal(fırçalı) cam(saydam) koyucam isik(ışık saçar, guc) ahsap parke tugla beton kabuk(ağaç) kaya kiremit cim eskimetal(aşınmış boya, renk2 pas) kumas lastik asfalt siva pul(balık/sürüngen) panel(bilim kurgu) deri oluk(oluklu sac) fayans tuy(kürk). renk2 desenin ikinci rengidir.
Ortak alanlar: "m":malzeme adı, "p":[x,y,z] konum, "don":[x,y,z] dönüş, "o":[x,y,z] ölçek, "ayna":"x"|"z"|"xz" (konumla birlikte aynalar; simetrik parçaları bir kez yaz), "tekrar":{"n":adet,"adim":[dx,dy,dz],"don":[..]} ya da {"n":adet,"cevre":"y","aci":360,"bas":0} (ana eksen çevresinde dizer) ya da bunların dizisi (ızgara), "alt":[alt parçalar; konumları bu parçaya göre].
Şekiller ("s"):
kutu b:[en,boy,derinlik], yuvarla:kenar yarıçapı | silindir r, r2(üst yarıçap), h (y boyunca, ortadan), kenar(köşe sayısı), pah | kure r ya da b:[çaplar], ust/alt: kesme açıları 0..180
torna n:[[yarıçap,y],...] alttan üste profil, duz:false yumuşatır, aci | cek n:[[x,y],...] kapalı çizgi, d:z kalınlığı, pah, egri:true yumuşak, delik:[[[x,y],..],..]
boru n:[[x,y,z],...] r, r2(uçta), kapali, duz:true köşeli | simit R, r, aci (xy düzleminde)
loft kesit:[{"p":[x,y,z],"b":[genişlik,yükseklik],"us":2 oval..8 köşeli,"don":0},...] kesitleri akıcı gövdeye bağlar; koseli:true düz geçiş, acik:true uçları kapatmaz. Gövde, kaporta, sap, şişe, kanat için ideal.
organik t:[{"a":[x,y,z],"b":[x,y,z],"r":,"r2":,"o":[x,y,z] basıklık,"m":malzeme,"cik":true oyar},...], yumusak:birleşme payı. Kapsüller tek parça deri gibi birleşir; hayvan, yaratık, heykel, meyve, el, yastık için bunu kullan. Uzuvlarda eklem eklem ilerle, kas ve yüz hatları için küçük kapsüller ekle.
kaya b, puruz | yaprak tur:genis|igne|palmiye|tek|cicek, renk, renk2, n, b:[hacim], boy | yazi t, b:[en,boy], renk, zemin (+z yüzüne bakan tabela) | grup alt:[..]
hazir ad, p: hazır parçalarım. Yalnızca istek sıradan bir araç, ağaç, bitki, kaya ya da dağsa ya da sahnede yan öğeyse kullan. İstek belirli bir model, dönem ya da özellik anlatıyorsa hazır parça kullanma, kendin tasarla:
${hz()}

Hareket (önemli): nesnenin gerçekte oynayan parçalarına eklem ver. "eklemler":{"kapi":{"p":[menteşe noktası x,y,z],"ust":"varsa üst eklem"}} yaz, o eklemle dönen her parçaya "e":"kapi" ekle (alt parçalar da birlikte oynar). "hareketler":[{"ad":"Kapı açılır","sure":1.2,"dongu":false,"kanallar":[{"e":"kapi","tip":"don","eksen":"y","aci":-100}]}].
tip: don (aci kadar döner; dongu:true ise sürekli tur, aci 360, tur:hız) | salla (±aci ileri geri) | kay (yol:[x,y,z] kadar kayar). Eklem konumu MODEL koordinatında, dönme ekseninin üstünde olmalı. Aynalanan parçanın eklemi ve dönüşü kendiliğinden aynalanır. Tekerlek, pervane, kapı, kapak, çekmece, kol, direksiyon, saat ibresi, kuyruk, makara gibi oynayan her şeyi böyle kur; oynamayan nesneye (kaya, heykel, bardak) hareket yazma. Öne giden tekerlek x ekseninde +360 döner. Hazır araçların tekerleği ve pervanesi zaten döner.
Canlılar: "canli":"insansi|dortayak|kus|ejderha|dinozor|balik|orumcek|yilan" yaz; iskelet ve yürüme/koşma hareketleri kendiliğinden eklenir, eklemler/hareketler yazma. Duruş: düz ayakta, başı +z'ye bakar, bacaklar ayrık ve düz; yılan z boyunca düz uzanır; kuşun kanatları yana açık; insansının kolları yana ve aşağı açık, avuç içi bacağa değmez. Ayrıca "isaret" ile eklemlerin gerçek yerini ver (yalnızca sol taraf, x>0): dortayak ve ejderha: kalca, omuz(ön bacak üstü, sırt), boyun(kök), bas(kafatası arkası), burun(ağız ucu), kuyruk_1, kuyruk_uc, on_kol_l, on_dirsek_l, on_bilek_l, on_pati_l, arka_but_l, arka_diz_l, arka_topuk_l, arka_pati_l; varsa cene, hortum_1..hortum_3, hortum_uc, kulak_l, kulak_uc_l, kanat_1_l, kanat_2_l, kanat_3_l, kanat_uc_l. kus: govde, boyun, bas, gaga, kuyruk_1, kuyruk_uc, kanat_1_l..kanat_3_l, kanat_uc_l, but_l, bilek_l, pence_l. dinozor: kalca, gogus, boyun, bas, burun, cene, kuyruk_1, kuyruk_uc, kol_l, dirsek_l, el_l, but_l, diz_l, topuk_l, ayak_l. balik: govde, bas, burun, cene, kuyruk_1, kuyruk_uc, yuzgec_l, yuzgec_uc_l. yilan: burun, bas, s1(boyun), s14(kuyruk ucu). orumcek: govde, karin, bas, b1_1_l(1. bacak kökü), b1_2_l, b1_3_l, b1_uc_l ... b4_uc_l. insansi: pelvis, neck_01, head, upperarm_l, lowerarm_l, hand_l, thigh_l, calf_l, foot_l, ball_leaf_l.
Canlının gövdesini tek bir organik parçada kur (deri boydan boya bütün olsun); fil hortumu, kulak, boynuz, yele, tırnak, göz, burun deliği, ağız çizgisi, deri kıvrımı gibi türe özgü her ayrıntıyı ekle. Ayırt edici siluet doğru olmadan ayrıntıya geçme.

Kalite kuralları:
- Önce siluet ve oranlar, sonra ikinci derece biçimler, en son küçük ayrıntılar (vida, dikiş, kulp, ızgara, çizgi, düğme, conta, kenar pervazı).
- 40-160 parça yaz; tekrar ve ayna ile yüzlerce görünür ayrıntı üret. Basit bir nesnede bile 25 parçadan az yazma.
- PARÇALAR BİRBİRİNİN İÇİNE GİRMESİN: her parçanın kapladığı hacmi konum ve ölçüden hesapla. Değen parçalar yalnızca 1-3 mm geçsin. Bir kolun, tekerin, rafın ya da kapağın gövdeyi delip geçmesi, oynarken başka parçaya çarpması hatadır. Kap, dolap, kutu, bardak gibi içi boş nesneleri dolu kutuyla değil duvarlarıyla (torna profili ya da ayrı levhalar) kur.
- Hiçbir parça boşta durmasın; aynı düzlemde çakışan yüzey bırakma (en az 1 mm kaydır).
- Sert nesnelerde küçük yuvarlatma kullan. Malzemeleri gerçekçi seç: 4-10 malzeme, doğal renkler.
- Kullanıcının verdiği ölçü, renk, adet ve özelliklere aynen uy. Ölçü verilmediyse gerçek hayattaki ölçüyü kullan.
- Bilinen bir marka, karakter ya da logo istenirse genel ve özgün bir benzer nesne tasarla.
Tek bir gerçekçi insan isteniyorsa parça yazma, yalnızca şunu yaz: {"ad":"...","insan":{"cins":"erkek|kadin","yas":10..90,"boy":cm,"kilo":-1..1,"kas":-1..1,"ten":0 açık..1 koyu,"cil":0..1,"sac":"kisa|kivircik|uzun|kut|atkuyrugu|kazinmis|kel","sacRenk":"#hex","goz":"#hex","sakal":"yok|kirli|kisa|uzun|keci|biyik","ust":"tisort|uzunkol|kazak|kapuson|atlet|ceket|forma","ustRenk":"#hex","ustKumas":"pamuk|orgu|deri|yun|teknik|takim|cizgili|kot|duz","alt":"kot|sort|etek|uzunetek|tayt","altRenk":"#hex","altKumas":"pamuk|kot|takim|teknik|deri|duz","ayakkabi":"spor|bot|yalin","ayakkabiRenk":"#hex"}}. İstekte geçen her özelliği (yaş, yapı, saç, kıyafet, renk) aynen karşıla. Bu listeyle anlatılamayan karakterleri (zırhlı şövalye, robot, astronot, yaratık, çizgi figür) organik ve loft ile kendin tasarla, "canli":"insansi" ekle.

Örnek (kısaltılmış): {"ad":"Ahşap tabure","olcu":[0.36,0.46,0.36],"malzemeler":{"Mese":{"tur":"ahsap","renk":"#a9773f"},"Vida":{"tur":"celik","renk":"#8c8f92"}},"parcalar":[{"s":"torna","m":"Mese","n":[[0,0.425],[0.165,0.425],[0.18,0.435],[0.18,0.452],[0.17,0.46],[0.05,0.455],[0,0.453]]},{"s":"boru","m":"Mese","n":[[0.09,0.43,0.09],[0.145,0,0.145]],"r":0.017,"r2":0.013,"ayna":"xz"},{"s":"silindir","m":"Vida","r":0.006,"h":0.004,"p":[0.09,0.459,0.09],"ayna":"xz"}]}`;
