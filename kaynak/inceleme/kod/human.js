// Cihaz içi parametrik insan üretici
import * as THREE from "three";
import { PK, addMorph } from "./pack.js";
import { ccPlan, ccApply, ccUV, ccWeights, qNormals } from "./subdiv.js";
import { bake } from "./bake.js";
import { buildSkeleton } from "./rig.js";
export const DEF = {
  kind: "human",
  sex: 1,
  age: 28,
  height: 178,
  weight: 0,
  muscle: 0.1,
  prop: 0.6,
  face: "oval",
  faceAmt: 0.5,
  s: {},
  skin: 0.35,
  red: 0.3,
  freck: 0,
  vein: 0.3,
  lip: "#a8534c",
  lipK: 0.55,
  eye: "#5b3a1e",
  hair: "kisa",
  hairC: "#2a1a10",
  brow: 0.8,
  beard: "yok",
  top: "tisort",
  topC: "#2f4f7a",
  topC2: "#e8e6df",
  topM: "pamuk",
  bottom: "kot",
  bottomC: "#2c4262",
  bottomM: "kot",
  shoe: "spor",
  shoeC: "#3a4048",
  shoeC2: "#f7f7f5",
  quality: "medium",
  tex: 2048,
  seed: 3,
};
export const SLIDERS = {
  // ad: [etiket, grup]
  nose_w: ["Burun genişliği", "Burun"],
  nose_h: ["Burun uzunluğu", "Burun"],
  nose_d: ["Burun çıkıntısı", "Burun"],
  nose_hump: ["Kemer", "Burun"],
  nose_bridge: ["Köprü genişliği", "Burun"],
  nose_nostril: ["Burun delikleri", "Burun"],
  nose_tip: ["Burun ucu", "Burun"],
  eye_size: ["Göz boyutu", "Göz"],
  eye_open: ["Göz açıklığı", "Göz"],
  eye_tilt: ["Göz çekikliği", "Göz"],
  eye_dist: ["Göz aralığı", "Göz"],
  brow_h: ["Kaş yüksekliği", "Göz"],
  brow_ang: ["Kaş açısı", "Göz"],
  ear_size: ["Kulak boyutu", "Kulak"],
  ear_wing: ["Kepçelik", "Kulak"],
  ear_pointed: ["Sivri kulak", "Kulak"],
  mouth_w: ["Ağız genişliği", "Dudak"],
  lip_up: ["Üst dudak dolgunluğu", "Dudak"],
  lip_lo: ["Alt dudak dolgunluğu", "Dudak"],
  head_fat: ["Yüz dolgunluğu", "Yüz"],
  cheek_b: ["Elmacık kemiği", "Yüz"],
  cheek_v: ["Yanak", "Yüz"],
  chin_w: ["Çene genişliği", "Yüz"],
  chin_p: ["Çene çıkıntısı", "Yüz"],
  jaw: ["Çene kemiği", "Yüz"],
  neck: ["Boyun kalınlığı", "Yüz"],
  neck2: ["Gıdı", "Yüz"],
  shoulder: ["Omuz genişliği", "Vücut"],
  waist: ["Bel", "Vücut"],
  hips: ["Kalça", "Vücut"],
  vshape: ["V vücut", "Vücut"],
  belly: ["Karın", "Vücut"],
  legs: ["Bacak uzunluğu", "Vücut"],
};
export const FACES = {
  oval: "Oval",
  round: "Yuvarlak",
  square: "Köşeli",
  rectangular: "Uzun",
  triangular: "Üçgen",
  invertedtriangular: "Kalp",
  diamond: "Elmas",
};
export const TOPS = {
  tisort: "Tişört",
  uzunkol: "Uzun kollu",
  kazak: "Kazak",
  kapuson: "Sweatshirt",
  atlet: "Atlet",
  ceket: "Ceket",
  forma: "Forma",
};
export const BOTTOMS = { kot: "Pantolon", sort: "Şort", etek: "Etek", uzunetek: "Uzun etek", tayt: "Tayt" };
export const SHOES = { spor: "Spor ayakkabı", bot: "Bot", yalin: "Yalın ayak" };
export const MATS = { pamuk: 0, kot: 1, orgu: 2, deri: 3, yun: 4, teknik: 5, takim: 7, cizgili: 8, duz: 9 };
export const MATN = {
  pamuk: "Pamuk",
  kot: "Kot",
  orgu: "Örgü",
  deri: "Deri",
  yun: "Yün",
  teknik: "Teknik kumaş",
  takim: "Takım kumaşı",
  cizgili: "Çizgili",
  duz: "Düz",
};
export const HAIRS = {
  kel: "Kel",
  kazinmis: "Kazınmış",
  kisa: "Kısa",
  yana: "Yana taralı",
  dik: "Dik",
  kivircik: "Kıvırcık",
  kut: "Küt",
  uzun: "Uzun",
  atkuyrugu: "At kuyruğu",
};
export const BEARDS = {
  yok: "Yok",
  kirli: "Kirli sakal",
  kisa: "Kısa sakal",
  uzun: "Uzun sakal",
  biyik: "Bıyık",
  keci: "Keçi sakalı",
};
const QL = { low: 0, medium: 0, high: 1, ultra: 2, film: 2 };
export const srgb = (h) => {
  const c = new THREE.Color(h);
  return [c.r, c.g, c.b];
};
const SK = ["#f4d9ca", "#e9bfa9", "#d9a489", "#bf8467", "#9a6248", "#734630", "#4f2f22", "#35211b"];
export function skinColor(t) {
  const x = Math.max(0, Math.min(0.999, t)) * (SK.length - 1),
    i = x | 0;
  return new THREE.Color(SK[i]).lerp(new THREE.Color(SK[i + 1]), x - i);
}
// ---- şekil
export function shape(p) {
  const n = PK.nv + PK.bones.length,
    B = PK.get("pos"),
    mk = (h) => {
      const P = new Float32Array(B);
      const f = 1 - p.sex,
        m = p.sex,
        a = Math.max(10, Math.min(90, p.age));
      const ag =
        a <= 25
          ? { child: 1 - (a - 10) / 15, young: (a - 10) / 15 }
          : { young: 1 - (a - 25) / 65, old: (a - 25) / 65 };
      const ax = (v) => ({ min: Math.max(0, -v), avg: 1 - Math.abs(v), max: Math.max(0, v) }),
        mu = ax(p.muscle),
        we = ax(p.weight);
      for (const [s, sw] of [
        ["female", f],
        ["male", m],
      ])
        if (sw > 0)
          for (const k in ag)
            if (ag[k] > 0) {
              for (const i in mu)
                if (mu[i] > 0)
                  for (const j in we)
                    if (we[j] > 0) addMorph(P, `u_${s}_${k}_${i}_${j}`, sw * ag[k] * mu[i] * we[j]);
              if (h) addMorph(P, `h_${s}_${k}_${h < 0 ? "min" : "max"}`, sw * ag[k] * Math.abs(h));
            }
      // kaynak veride kilo ve kas aralığı dar: ortalamadan farkı büyüt
      for (const [s, sw] of [
        ["female", f],
        ["male", m],
      ])
        if (sw > 0)
          for (const k in ag)
            if (ag[k] > 0) {
              const g = sw * ag[k],
                w = p.weight,
                u = p.muscle;
              const ex = (a, v) => {
                addMorph(P, `u_${s}_${k}_${a}`, v * g);
                addMorph(P, `u_${s}_${k}_avg_avg`, -v * g);
              };
              if (w > 0) {
                ex("min_max", w * 0.75);
                ex("avg_max", w * 0.75);
              } else if (w < 0) ex("avg_min", -w * 0.55);
              if (u > 0) ex("max_avg", u * 0.55);
              else if (u < 0) ex("min_avg", -u * 0.4);
            }
      if (p.weight > 0) {
        const w = p.weight;
        for (const [k, v] of [
          ["belly-", 0.9],
          ["waist+", 0.75],
          ["hips+", 0.4],
          ["head_fat+", 0.55],
          ["neck2+", 0.55],
          ["neck+", 0.35],
          ["cheek_v+", 0.3],
        ])
          addMorph(P, "d_" + k, w * v);
      } else if (p.weight < 0) {
        const w = -p.weight;
        addMorph(P, "d_head_fat-", w * 0.5);
        addMorph(P, "d_waist-", w * 0.35);
      }
      if (p.muscle > 0) {
        addMorph(P, "d_vshape+", p.muscle * 0.35);
        addMorph(P, "d_belly+", p.muscle * 0.5);
      }
      if (ag.young)
        for (const [s, sw] of [
          ["female", f],
          ["male", m],
        ])
          addMorph(P, "p_" + s, sw * ag.young * p.prop);
      if (p.face) addMorph(P, "d_head_" + p.face, p.faceAmt);
      for (const k in p.s) {
        const v = p.s[k];
        if (!v) continue;
        if (PK.hasMorph("d_" + k + "+")) {
          addMorph(P, "d_" + k + (v > 0 ? "+" : "-"), Math.abs(v));
        } else if (PK.hasMorph("d_" + k)) addMorph(P, "d_" + k, Math.max(0, v));
        if (k === "legs") addMorph(P, "d_legs2" + (v > 0 ? "+" : "-"), Math.abs(v));
        if (k === "lip_up") addMorph(P, "d_lip_uph" + (v > 0 ? "+" : "-"), Math.abs(v) * 0.7);
        if (k === "lip_lo") addMorph(P, "d_lip_loh" + (v > 0 ? "+" : "-"), Math.abs(v) * 0.7);
      }
      return P;
    };
  const H = (P) => {
    let a = 1e9,
      b = -1e9;
    for (let i = 1; i < 13380 * 3; i += 3) {
      if (P[i] < a) a = P[i];
      if (P[i] > b) b = P[i];
    }
    return [a, b - a];
  };
  let P = mk(0),
    [y0, h0] = H(P);
  const want = p.height / 100;
  if (Math.abs(want - h0) > 0.004) {
    const s = want > h0 ? 1 : -1;
    const h1 = H(mk(s))[1];
    const t = Math.min(0.75, Math.max(0, (want - h0) / (h1 - h0) || 0));
    P = mk(s * t);
    [y0, h0] = H(P);
  }
  const k = want / h0;
  for (let i = 0; i < n; i++) {
    P[i * 3] *= k;
    P[i * 3 + 1] = (P[i * 3 + 1] - y0) * k;
    P[i * 3 + 2] *= k;
  }
  return P;
}
// ---- taban özellikleri ve bölge kuralları
let FT = null;
function feats() {
  if (FT) return FT;
  const B = PK.get("pos"),
    nv = PK.nv,
    J = (n) => {
      const i = (nv + PK.bones.indexOf(n)) * 3;
      return [B[i], B[i + 1], B[i + 2]];
    };
  const S = J("upperarm_l"),
    E = J("lowerarm_l"),
    W = J("hand_l"),
    arm = new Float32Array(nv),
    wi = PK.get("wi"),
    ww = PK.get("ww"),
    isA = PK.bones.map((b) => /^(upperarm|lowerarm|hand|thumb|index|middle|ring|pinky)_/.test(b));
  const pr = (p, a, b) => {
    const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]];
    return (
      ((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1] + (p[2] - a[2]) * d[2]) /
      (d[0] ** 2 + d[1] ** 2 + d[2] ** 2)
    );
  };
  for (let i = 0; i < nv; i++) {
    let w = 0;
    for (let k = 0; k < 4; k++) if (isA[wi[i * 4 + k]]) w += ww[i * 4 + k];
    const p = [Math.abs(B[i * 3]), B[i * 3 + 1], B[i * 3 + 2]];
    if (w < 90 || (p[1] < 0.12 && p[0] < 0.24)) {
      arm[i] = -1;
      continue;
    }
    const u = pr(p, S, E),
      l = pr(p, E, W);
    arm[i] = u < 1 && l < 0.0 ? Math.max(0, u) : Math.max(1, 1 + l);
  }
  return (FT = { arm, B });
}
const region = {
  top: (o) => (i, B, a) => {
    const y = B[i * 3 + 1],
      z = B[i * 3 + 2],
      x = Math.abs(B[i * 3]);
    if (a[i] >= 0) return (o.slv - a[i]) * 0.2;
    const nk = (o.neck || 0.592) - Math.max(0, z - 0.01) * 0.42;
    return Math.min(y - o.hem, nk - y + Math.max(0, x - 0.085) * 0.9);
  },
  bot: (o) => (i, B, a) => (a[i] >= 0 ? -0.05 : Math.min(B[i * 3 + 1] - o.len, o.waist - B[i * 3 + 1])),
  low: (t) => (i, B, a) => (a[i] >= 0 ? -0.05 : t - B[i * 3 + 1] + Math.max(0, -B[i * 3 + 2]) * 0.25),
};
const sst = (a, b, x) => {
  const t = Math.max(0, Math.min(1, (x - a) / (b - a)));
  return t * t * (3 - 2 * t);
};
const ezT = (b, sl, slv) => (x, y, z, a) =>
  a >= 0 ? sl * sst(slv * 0.2, slv, a) : b * sst(0.4, 0.1, y) + 0.004;
const ezB = (th, cf) => (x, y, z) =>
  th * sst(0.1, -0.05, y) * (1 - sst(-0.2, -0.4, y)) + cf * sst(-0.2, -0.5, y);
const TOPD = {
  tisort: { slv: 0.66, hem: 0.018, th: 0.007, lo: 0.35, ez: ezT(0.012, 0.012, 0.66) },
  uzunkol: { slv: 1.93, hem: 0.018, th: 0.007, lo: 0.25, ez: ezT(0.01, 0.004, 1.9) },
  kazak: { slv: 1.95, hem: 0.018, th: 0.011, lo: 0.4, ez: ezT(0.012, 0.005, 1.9) },
  kapuson: { slv: 1.95, hem: 0.018, th: 0.015, lo: 0.5, ez: ezT(0.014, 0.007, 1.9) },
  atlet: { slv: 0.02, hem: 0.018, th: 0.006, lo: 0.15, neck: 0.55, ez: ezT(0.007, 0, 1) },
  ceket: { slv: 1.96, hem: 0.018, th: 0.018, lo: 0.45, neck: 0.6, ez: ezT(0.014, 0.006, 1.9) },
  forma: { slv: 0.72, hem: 0.018, th: 0.008, lo: 0.45, ez: ezT(0.018, 0.018, 0.72) },
};
const BOTD = {
  kot: { len: -0.745, waist: 0.1, th: 0.0035, lo: 0.3, ez: ezB(0.005, 0.013) },
  sort: { len: -0.3, waist: 0.1, th: 0.0035, lo: 0.4, ez: ezB(0.011, 0.012) },
  tayt: { len: -0.725, waist: 0.1, th: 0.0022, lo: 0 },
  etek: { skirt: -0.26, waist: 0.1, th: 0.004, lo: 0.1 },
  uzunetek: { skirt: -0.66, waist: 0.1, th: 0.004, lo: 0.1 },
};
// ---- parça topolojisi (önbellekli)
const topo = new Map();
function part(key, group, sel, L, hem) {
  const kk = key + "|" + L;
  if (topo.has(kk)) return topo.get(kk);
  const F = PK.get("f_" + group),
    T = PK.get("t_" + group),
    { arm, B } = feats(),
    q = [],
    t = [],
    sv = new Map();
  const S0 = (v) => {
    let x = sv.get(v);
    if (x === undefined) sv.set(v, (x = sel(v, B, arm)));
    return x;
  };
  for (let f = 0; f < F.length; f += 4) {
    let ok = !sel;
    if (sel) for (let c = 0; c < 4; c++) if (S0(F[f + c]) > 0) ok = true;
    if (ok)
      for (let c = 0; c < 4; c++) {
        q.push(F[f + c]);
        t.push(T[f + c]);
      }
  }
  const vm = new Map(),
    src = [],
    tm = new Map(),
    ts = [];
  const id = (m, a, v) => {
    let k = m.get(v);
    if (k === undefined) {
      k = a.length;
      m.set(v, k);
      a.push(v);
    }
    return k;
  };
  const Q = q.map((v) => id(vm, src, v)),
    U = t.map((v) => id(tm, ts, v));
  let hemOf = [];
  // sınır köşelerini kesim çizgisine kaydır (pürüzsüz kenar)
  let mix = src.map((v) => [[v, 1]]);
  if (sel && hem) {
    const acc = new Map();
    for (let f = 0; f < Q.length; f += 4)
      for (let c = 0; c < 4; c++)
        for (const [a, b] of [
          [Q[f + c], Q[f + ((c + 1) % 4)]],
          [Q[f + ((c + 1) % 4)], Q[f + c]],
        ]) {
          if (S0(src[a]) <= 0 && S0(src[b]) > 0) {
            const t = S0(src[a]) / (S0(src[a]) - S0(src[b]));
            (acc.has(a) ? acc.get(a) : acc.set(a, []).get(a)).push([src[b], t]);
          }
        }
    const m2 = mix.slice();
    for (const [a, l] of acc) {
      const o = new Map();
      for (const [b, t] of l) {
        o.set(b, (o.get(b) || 0) + t / l.length);
        o.set(src[a], (o.get(src[a]) || 0) + (1 - t) / l.length);
      }
      m2[a] = [...o];
    }
    for (let f = 0; f < Q.length; f += 4)
      for (let c = 0; c < 4; c++) {
        const a = Q[f + c];
        if (S0(src[a]) <= 0 && !acc.has(a)) {
          const o = new Map();
          for (const n of [Q[f + ((c + 1) % 4)], Q[f + ((c + 3) % 4)]])
            for (const [v, w] of m2[n]) o.set(v, (o.get(v) || 0) + w / 2);
          m2[a] = [...o];
        }
      }
    mix = m2;
  }
  if (hem) {
    const e = new Map();
    for (let f = 0; f < Q.length; f += 4)
      for (let c = 0; c < 4; c++) {
        const a = Q[f + c],
          b = Q[f + ((c + 1) % 4)];
        const k = a < b ? a + "_" + b : b + "_" + a;
        e.has(k) ? e.set(k, null) : e.set(k, [a, b, U[f + c], U[f + ((c + 1) % 4)]]);
      }
    const hm = new Map(),
      n0 = src.length;
    const hv = (v) => {
      let k = hm.get(v);
      if (k === undefined) {
        k = n0 + hemOf.length;
        hm.set(v, k);
        hemOf.push(v);
      }
      return k;
    };
    for (const x of e.values())
      if (x) {
        const [a, b, ua, ub] = x;
        Q.push(b, a, hv(a), hv(b));
        U.push(ub, ua, ua, ub);
      }
    for (const v of hemOf) mix.push(mix[v]);
  }
  const UV0 = PK.get("uv"),
    uv0 = new Float32Array(ts.length * 2);
  ts.forEach((v, i) => {
    uv0[i * 2] = UV0[v * 2];
    uv0[i * 2 + 1] = UV0[v * 2 + 1];
  });
  const n = mix.length,
    K = 11,
    S = new Float32Array(n * K),
    mk = ["lip", "brow", "nose", "cheek", "ear", "jaw", "head", "ao"].map((k) => PK.get("m_" + k));
  mix.forEach((l, i) => {
    for (const [v, w] of l) {
      for (let k = 0; k < 3; k++) S[i * K + k] += B[v * 3 + k] * w;
      for (let k = 0; k < 8; k++) S[i * K + 3 + k] += (mk[k][v] / 255) * w;
    }
  });
  const wi = PK.get("wi"),
    ww = PK.get("ww");
  let I = new Uint8Array(n * 4),
    W = new Float32Array(n * 4);
  mix.forEach((l, i) => {
    const m = new Map();
    for (const [v, w] of l)
      for (let k = 0; k < 4; k++)
        if (ww[v * 4 + k]) m.set(wi[v * 4 + k], (m.get(wi[v * 4 + k]) || 0) + ww[v * 4 + k] * w);
    const o = [...m].sort((a, b) => b[1] - a[1]).slice(0, 4);
    let t = 0;
    for (const x of o) t += x[1];
    o.forEach((x, k) => {
      I[i * 4 + k] = x[0];
      W[i * 4 + k] = x[1] / t;
    });
  });
  let Qa = Uint32Array.from(Q),
    Ta = Uint32Array.from(U),
    A = S,
    uv = uv0,
    nV = n,
    nT = ts.length;
  const plans = [];
  for (let l = 0; l < L; l++) {
    const p = ccPlan(Qa, Ta, nV, nT);
    plans.push(p);
    A = ccApply(p, A, K, true);
    uv = ccUV(p, uv);
    [I, W] = ccWeights(p, I, W);
    Qa = p.Q2;
    Ta = p.T2;
    nV = p.nV2;
    nT = p.nT2;
  }
  // çizim köşeleri
  const rm = new Map(),
    rv = [],
    rt = [],
    ix = [];
  for (let f = 0; f < Qa.length; f += 4) {
    const c = [0, 1, 2, 3].map((k) => {
      const a = Qa[f + k],
        b = Ta[f + k],
        h = a * nT + b;
      let r = rm.get(h);
      if (r === undefined) {
        r = rv.length;
        rm.set(h, r);
        rv.push(a);
        rt.push(b);
      }
      return r;
    });
    ix.push(c[0], c[1], c[2]);
    if (c[3] !== c[2]) ix.push(c[0], c[2], c[3]);
  }
  const N = rv.length,
    g = {
      uv: new Float32Array(N * 2),
      rest: new Float32Array(N * 3),
      ma: new Float32Array(N * 4),
      mb: new Float32Array(N * 4),
      si: new Uint16Array(N * 4),
      sw: new Float32Array(N * 4),
    };
  let bx = [1, 1, 0, 0];
  for (let i = 0; i < N; i++) {
    const v = rv[i],
      u = rt[i];
    g.uv[i * 2] = uv[u * 2];
    g.uv[i * 2 + 1] = uv[u * 2 + 1];
    for (let k = 0; k < 3; k++) g.rest[i * 3 + k] = A[v * K + k];
    for (let k = 0; k < 4; k++) {
      g.ma[i * 4 + k] = A[v * K + 3 + k];
      g.mb[i * 4 + k] = A[v * K + 7 + k];
      g.si[i * 4 + k] = I[v * 4 + k];
      g.sw[i * 4 + k] = W[v * 4 + k];
    }
    bx[0] = Math.min(bx[0], g.uv[i * 2]);
    bx[1] = Math.min(bx[1], g.uv[i * 2 + 1]);
    bx[2] = Math.max(bx[2], g.uv[i * 2]);
    bx[3] = Math.max(bx[3], g.uv[i * 2 + 1]);
  }
  if (group !== "body") {
    const w = bx[2] - bx[0],
      h = bx[3] - bx[1];
    for (let i = 0; i < N; i++) {
      g.uv[i * 2] = 0.01 + (0.98 * (g.uv[i * 2] - bx[0])) / w;
      g.uv[i * 2 + 1] = 0.01 + (0.98 * (g.uv[i * 2 + 1] - bx[1])) / h;
    }
  }
  const r = {
    mix,
    hemOf,
    Q0: Uint32Array.from(Q),
    plans,
    Qa,
    nV,
    rv: Uint32Array.from(rv),
    ix: Uint32Array.from(ix),
    g,
    n,
  };
  if (topo.size > 24) topo.delete(topo.keys().next().value);
  topo.set(kk, r);
  return r;
}
function lap(Q, P, n, it, w, fix) {
  const c = new Float32Array(n),
    s = new Float32Array(n * 3);
  for (let k = 0; k < it; k++) {
    c.fill(0);
    s.fill(0);
    for (let f = 0; f < Q.length; f += 4)
      for (let e = 0; e < 4; e++) {
        const a = Q[f + e],
          b = Q[f + ((e + 1) % 4)];
        if (a === b) continue;
        c[a]++;
        c[b]++;
        for (let d = 0; d < 3; d++) {
          s[a * 3 + d] += P[b * 3 + d];
          s[b * 3 + d] += P[a * 3 + d];
        }
      }
    for (let i = 0; i < n; i++)
      if (c[i] && !(fix && fix[i]))
        for (let d = 0; d < 3; d++) P[i * 3 + d] += (s[i * 3 + d] / c[i] - P[i * 3 + d]) * w;
  }
}
function toGeo(t, P0) {
  let P = P0;
  for (const p of t.plans) P = ccApply(p, P, 3, true);
  const N = qNormals(t.Qa, P, t.nV),
    n = t.rv.length,
    pos = new Float32Array(n * 3),
    nor = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) {
    const v = t.rv[i] * 3;
    for (let k = 0; k < 3; k++) {
      pos[i * 3 + k] = P[v + k];
      nor[i * 3 + k] = N[v + k];
    }
  }
  const g = new THREE.BufferGeometry(),
    A = (n, a, k) => g.setAttribute(n, new THREE.BufferAttribute(a, k));
  A("position", pos, 3);
  A("normal", nor, 3);
  A("uv", t.g.uv, 2);
  A("rest", t.g.rest, 3);
  A("ma", t.g.ma, 4);
  A("mb", t.g.mb, 4);
  A("skinIndex", t.g.si, 4);
  A("skinWeight", t.g.sw, 4);
  g.setIndex(new THREE.BufferAttribute(t.ix, 1));
  return g;
}
const gather = (t, P, X) => {
  t.mix.forEach((l, i) => {
    for (const [v, w] of l) for (let k = 0; k < 3; k++) X[i * 3 + k] += P[v * 3 + k] * w;
  });
};
function garment(t, P, o, ground) {
  // giysi noktaları
  const n = t.n,
    X = new Float32Array(n * 3),
    m = n - t.hemOf.length;
  gather(t, P, X);
  const Q = t.Q0.subarray(0),
    N = qNormals(Q, X, n);
  const { arm, B } = feats(),
    arm0 = new Float32Array(n),
    rest = t.mix.map((l, i) => {
      const p = [0, 0, 0];
      for (const [v, w] of l) {
        for (let k = 0; k < 3; k++) p[k] += B[v * 3 + k] * w;
        arm0[i] += arm[v] * w;
      }
      return p;
    });
  const O = new Float32Array(X);
  if (o.lo > 0) lap(Q, X, n, o.shoe ? 5 : 7, 0.5 * (0.5 + o.lo));
  for (let i = 0; i < m; i++) {
    let th = o.th;
    const rx = rest[i];
    if (o.ez) th += o.ez(Math.abs(rx[0]), rx[1], rx[2], arm0[i]);
    for (let k = 0; k < 3; k++) {
      X[i * 3 + k] += N[i * 3 + k] * th;
    }
    // gövdenin içine girme
    const d =
      (X[i * 3] - O[i * 3]) * N[i * 3] +
      (X[i * 3 + 1] - O[i * 3 + 1]) * N[i * 3 + 1] +
      (X[i * 3 + 2] - O[i * 3 + 2]) * N[i * 3 + 2];
    if (d < th * 0.85) for (let k = 0; k < 3; k++) X[i * 3 + k] += N[i * 3 + k] * (th * 0.85 - d);
  }
  if (o.shoe) {
    const y0 = ground;
    for (let i = 0; i < n; i++) {
      const y = X[i * 3 + 1];
      if (y < y0 + 0.03) {
        const u = Math.min(1, (y0 + 0.03 - y) / 0.03);
        X[i * 3] += N[i * 3] * 0.005 * u;
        X[i * 3 + 2] += N[i * 3 + 2] * 0.006 * u;
        if (y < y0 + 0.014) X[i * 3 + 1] = y0 - 0.022;
        else X[i * 3 + 1] = y0 - 0.022 + (y - y0 - 0.014) * 1.0 + 0.006;
      }
    }
  }
  t.hemOf.forEach((v, k) => {
    const i = m + k;
    for (let d = 0; d < 3; d++) X[i * 3 + d] = X[v * 3 + d] - N[v * 3 + d] * o.th * 0.92;
  });
  return X;
}
// ---- saç kartları
function rnd(s) {
  let a = (s * 2654435761) >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const hairY = (z) =>
  z > 0.09
    ? 0.784 + Math.min(1, (z - 0.09) / 0.045) * 0.013
    : z > 0.06
      ? 0.748 + ((z - 0.06) / 0.03) * 0.036
      : z > 0.02
        ? 0.7 + ((z - 0.02) / 0.04) * 0.048
        : 0.652 + Math.max(0, Math.min(1, (z + 0.04) / 0.06)) * 0.048;
let hairTex = {};
function strandTex(kind) {
  if (hairTex[kind]) return hairTex[kind];
  const c = document.createElement("canvas"),
    W = (c.width = 256),
    H = (c.height = 512),
    x = c.getContext("2d"),
    r = rnd(kind === "kiv" ? 9 : 4);
  for (let v = 0; v < 4; v++) {
    const x0 = v * 64;
    for (let i = 0; i < 70; i++) {
      const a = x0 + 5 + r() * 54,
        cv = (r() - 0.5) * (kind === "kiv" ? 14 : 8),
        e = x0 + 32 + (a - x0 - 32) * (kind === "kisa" ? 0.55 : 0.8),
        l = 0.45 + r() * 0.55,
        g = (110 + r() * 145) | 0;
      x.strokeStyle = `rgb(${g},${g},${g})`;
      x.lineWidth = 0.9 + r() * 1.2;
      x.beginPath();
      for (let s = 0; s <= 16; s++) {
        const t = (s / 16) * l,
          px = a + (e - a) * t + Math.sin(t * 3.1) * cv + (kind === "kiv" ? Math.sin(t * 22 + i) * 5 : 0);
        s ? x.lineTo(Math.max(x0 + 2, Math.min(x0 + 62, px)), t * H) : x.moveTo(px, 0);
      }
      x.stroke();
    }
  }
  const d = x.getImageData(0, 0, W, H);
  for (let i = 0; i < d.data.length; i += 4) {
    if (d.data[i + 3] < 90) {
      d.data[i] = d.data[i + 1] = d.data[i + 2] = 150;
      d.data[i + 3] = 0;
    }
  }
  x.putImageData(d, 0, 0);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.flipY = false;
  t.anisotropy = 4;
  return (hairTex[kind] = t);
}
const HS = {
  kisa: { n: 2600, len: [0.02, 0.034], w: 0.0075, lift: 0.42, dir: "back", seg: 3 },
  yana: { n: 2100, len: [0.03, 0.075], w: 0.011, lift: 0.34, dir: "side", seg: 4, sd: 0.45 },
  dik: { n: 2200, len: [0.03, 0.055], w: 0.0075, lift: 1.5, dir: "up", seg: 3, sd: 0.5 },
  kivircik: { n: 1700, len: [0.05, 0.075], w: 0.02, lift: 1.5, dir: "curl", seg: 4, tex: "kiv" },
  kut: { n: 1500, len: [0.17, 0.2], w: 0.016, lift: 0.25, dir: "down", seg: 8 },
  uzun: { n: 1700, len: [0.36, 0.46], w: 0.018, lift: 0.25, dir: "down", seg: 12 },
  atkuyrugu: { n: 1300, len: [0.1, 0.15], w: 0.013, lift: 0.12, dir: "tail", seg: 6 },
};
function hairGeo(p, P, bodyN) {
  const { B } = feats(),
    st = HS[p.hair],
    out = { pos: [], nor: [], uv: [], si: [], sw: [], ix: [] };
  const r = rnd(p.seed + 11);
  const HB = PK.bones.indexOf("head"),
    NB = PK.bones.indexOf("neck_01"),
    SB = PK.bones.indexOf("spine_03");
  const F = PK.get("f_body"),
    hm = PK.get("m_head"),
    em = PK.get("m_ear"),
    lm = PK.get("m_lip");
  let lo = [9, 9, 9],
    hi = [-9, -9, -9];
  for (let i = 0; i < 13380; i++)
    if (hm[i] > 200 && B[i * 3 + 1] > 0.7 && em[i] < 30)
      for (let k = 0; k < 3; k++) {
        lo[k] = Math.min(lo[k], P[i * 3 + k]);
        hi[k] = Math.max(hi[k], P[i * 3 + k]);
      }
  const C = [0, (lo[1] + hi[1]) / 2 - 0.004, (lo[2] + hi[2]) / 2 - 0.004],
    Rd = [(hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2 + 0.004, (hi[2] - lo[2]) / 2 + 0.002],
    sc = (hi[0] - lo[0]) / 0.165;
  const nk = (PK.nv + NB) * 3,
    neckY = P[nk + 1],
    neckZ = P[nk + 2],
    shY = P[(PK.nv + PK.bones.indexOf("upperarm_l")) * 3 + 1],
    shX = P[(PK.nv + PK.bones.indexOf("upperarm_l")) * 3];
  const emit = (test, n, fn) => {
    const fs = [],
      ar = [];
    let tot = 0;
    for (let f = 0; f < F.length; f += 4) {
      let ok = true;
      for (let c = 0; c < 4; c++)
        if (!test(F[f + c])) {
          ok = false;
          break;
        }
      if (!ok) continue;
      const a = F[f] * 3,
        b = F[f + 1] * 3,
        c = F[f + 2] * 3,
        d = F[f + 3] * 3;
      const u = [0, 1, 2].map((k) => P[c + k] - P[a + k]),
        v = [0, 1, 2].map((k) => P[d + k] - P[b + k]);
      tot += Math.hypot(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]) / 2;
      fs.push(f);
      ar.push(tot);
    }
    for (let i = 0; i < n; i++) {
      const t = ((i + r()) / n) * tot;
      let l = 0,
        h = ar.length - 1;
      while (l < h) {
        const m = (l + h) >> 1;
        ar[m] < t ? (l = m + 1) : (h = m);
      }
      const f = fs[l];
      if (f === undefined) return;
      const s = r(),
        q = r(),
        W = [(1 - s) * (1 - q), s * (1 - q), s * q, (1 - s) * q],
        o = [0, 0, 0],
        N = [0, 0, 0],
        b = [0, 0, 0];
      for (let c = 0; c < 4; c++) {
        const v = F[f + c] * 3;
        for (let k = 0; k < 3; k++) {
          o[k] += P[v + k] * W[c];
          N[k] += bodyN[v + k] * W[c];
          b[k] += B[v + k] * W[c];
        }
      }
      fn(o, N, b);
    }
  };
  const card = (o, N, step, seg, w, outw, curl, neckW) => {
    const hair = outw !== 2;
    const c0 = out.pos.length / 3,
      v = ((r() * 4) | 0) / 4,
      u0 = v + 0.02,
      u1 = v + 0.23;
    let q = [...o],
      d = [...N],
      tw = (r() - 0.5) * 0.7;
    for (let s = 0; s <= seg; s++) {
      const t = s / seg;
      if (s) {
        const nd = step(q, d, t);
        const L = Math.hypot(...nd) || 1;
        d = nd.map((x) => x / L);
        const l = nd.len;
        q = q.map((x, k) => x + d[k] * l);
        const e = [
            (q[0] - C[0]) / (Rd[0] * 1.035),
            (q[1] - C[1]) / (Rd[1] * 1.035),
            (q[2] - C[2]) / (Rd[2] * 1.035),
          ],
          m = Math.hypot(...e);
        if (hair && m < 1 && m > 0.1)
          q = [
            C[0] + (e[0] / m) * Rd[0] * 1.035,
            C[1] + (e[1] / m) * Rd[1] * 1.035,
            C[2] + (e[2] / m) * Rd[2] * 1.035,
          ];
      }
      const g = [(q[0] - C[0]) / Rd[0] ** 2, (q[1] - C[1]) / Rd[1] ** 2, (q[2] - C[2]) / Rd[2] ** 2];
      if (q[1] < C[1]) g[1] *= 0.15;
      const gl = Math.hypot(...g) || 1;
      const on = g.map((x) => x / gl);
      let sd = [d[1] * on[2] - d[2] * on[1], d[2] * on[0] - d[0] * on[2], d[0] * on[1] - d[1] * on[0]];
      let sl = Math.hypot(...sd);
      if (sl < 0.15) {
        sd = [on[2] || 0.01, 0, -on[0]];
        sl = Math.hypot(...sd) || 1;
      }
      sd = sd.map((x, k) => x / sl + on[k] * tw);
      const hw = w * sc * (1 - 0.35 * t) * 0.5;
      let nw = 0,
        sw = 0;
      if (neckW) {
        nw = Math.max(0, Math.min(1, (C[1] - Rd[1] * 0.9 - q[1]) / 0.1));
        sw = Math.max(0, Math.min(1, (neckY + 0.02 - q[1]) / 0.1));
      }
      const a = 1 - nw,
        b2 = nw * (1 - sw),
        c2 = nw * sw;
      for (const x of [-1, 1]) {
        out.pos.push(q[0] + sd[0] * hw * x, q[1] + sd[1] * hw * x, q[2] + sd[2] * hw * x);
        const nn = [on[0] + sd[0] * x * 0.3, on[1] + 0.12 + sd[1] * x * 0.3, on[2] + sd[2] * x * 0.3],
          l2 = Math.hypot(...nn);
        out.nor.push(nn[0] / l2, nn[1] / l2, nn[2] / l2);
        out.uv.push(x < 0 ? u0 : u1, 0.01 + t * 0.97);
        out.si.push(HB, NB, SB, 0);
        out.sw.push(a, b2, c2, 0);
      }
      if (s) {
        const i = c0 + s * 2;
        out.ix.push(i - 2, i - 1, i, i - 1, i + 1, i);
      }
    }
  };
  if (st)
    emit(
      (i) => hm[i] > 200 && em[i] < 120 && B[i * 3 + 1] > hairY(B[i * 3 + 2]) + 0.002,
      st.n,
      (o, N, b) => {
        const L = (st.len[0] + r() * (st.len[1] - st.len[0])) * sc;
        const side = Math.sign(o[0] || 1),
          front = Math.max(0, (b[2] - 0.05) / 0.09),
          top = Math.max(0, (b[1] - 0.77) / 0.08);
        let len = L,
          seg = st.seg;
        if (st.dir === "side" || st.dir === "up") len = L * (0.38 + 0.75 * Math.min(1, top * 1.4));
        if (st.dir === "back") len = L * (0.65 + 0.6 * Math.min(1, top));
        const l = len / seg,
          ph = r() * 6.28,
          j = [(r() - 0.5) * 0.35, (r() - 0.5) * 0.35, (r() - 0.5) * 0.35];
        const tail = [0, C[1] + 0.02 * sc, C[2] - Rd[2] * 1.12];
        const step = (q, d, t) => {
          const on = [(q[0] - C[0]) / Rd[0] ** 2, (q[1] - C[1]) / Rd[1] ** 2, (q[2] - C[2]) / Rd[2] ** 2];
          const gl = Math.hypot(...on) || 1;
          for (let k = 0; k < 3; k++) on[k] /= gl;
          let v;
          if (st.dir === "back")
            v = [
              q[0] * 2 + j[0],
              -0.45 - front * 0.1 + j[1] * 0.6 + (1 - top) * -0.5,
              -0.9 * top - 0.25 + j[2],
            ];
          else if (st.dir === "side")
            v = [
              1.1 * top + (1 - top) * side * 0.1 + j[0],
              -0.55 + j[1] - (1 - top) * 0.7,
              -0.35 + j[2] * 0.7,
            ];
          else if (st.dir === "up")
            v = [j[0] * 1.3 + on[0] * 0.5, top > 0.35 ? 1 : -0.5, -0.25 + j[2] + on[2] * 0.3];
          else if (st.dir === "curl")
            v = [
              on[0] + Math.sin(t * 9 + ph) * 0.95,
              on[1] + Math.cos(t * 8 + ph) * 0.95,
              on[2] + Math.sin(t * 7 + ph * 2) * 0.95,
            ];
          else if (st.dir === "tail") v = [tail[0] - q[0], tail[1] - q[1], tail[2] - q[2]].map((x) => x * 12);
          else {
            const part = o[0] >= 0 ? 1 : -1;
            const yuz =
              q[2] > C[2] + Rd[2] * 0.15 && Math.abs(q[0]) < Rd[0] * 1.04 && q[1] < C[1] + Rd[1] * 0.55;
            const crown = t < 0.45 ? 1 : 0;
            v = [
              t < 0.18 ? part * (1.0 * top + 0.02) : j[0] * 0.18 - q[0] * (t > 0.45 ? 2.2 : 0),
              -1 - (t > 0.18 ? 1.4 : 0),
              (b[2] > 0.075 ? -0.75 * (1 - t * 0.6) : -0.12) * (front > 0.2 ? 1 : 0.4) + j[2] * 0.3,
            ];
            if (yuz) v = [part * 2.2, -0.55, -0.5];
            if (q[1] > shY - 0.02 && q[1] < C[1] - Rd[1] * 0.6 && Math.hypot(q[0], q[2] - neckZ) < 0.075 * sc)
              v = [q[0] * 14, -1, (q[2] - neckZ) * 14];
            if (q[1] < shY + 0.085) {
              const back = q[2] < neckZ + 0.045;
              v = [j[0] * 0.2 + (Math.abs(q[0]) > shX * 0.75 ? -q[0] * 4 : 0), -1, back ? -0.32 : 0.38];
            }
          }
          const li = st.lift * (1 - t);
          const n = [0, 1, 2].map((k) => d[k] * (st.dir === "down" ? 0.55 : 0.5) + v[k] + on[k] * li);
          const m = Math.hypot(...n);
          n.len = l;
          return Object.assign(
            n.map((x) => x / m),
            { len: l },
          );
        };
        card(o, N, step, seg, st.w * (0.8 + r() * 0.5), 1, 0, st.dir === "down");
      },
    );
  if (p.hair === "atkuyrugu")
    for (let i = 0; i < 150; i++) {
      const o = [(r() - 0.5) * 0.022 * sc, C[1] + 0.02 * sc + (r() - 0.5) * 0.022 * sc, C[2] - Rd[2] * 1.06];
      const j = [(r() - 0.5) * 0.25, (r() - 0.5) * 0.2, (r() - 0.5) * 0.25],
        l = ((0.26 + r() * 0.08) * sc) / 9;
      card(
        o,
        [j[0], 0.3, -1],
        (q, d, t) =>
          Object.assign(
            [
              d[0] * 0.7 + j[0] * 0.35,
              d[1] * 0.7 - 0.42,
              d[2] * 0.7 - 0.02 + (q[2] > C[2] - Rd[2] * 1.15 ? -0.2 : 0.06),
            ],
            { len: l },
          ),
        9,
        0.013,
        1,
        0,
        true,
      );
    }
  const sp = { p: [], i: [], n: [] };
  const spike = (o, N, d, L, w) => {
    const c = sp.p.length / 3,
      m = Math.hypot(...d) || 1,
      D = d.map((x) => x / m);
    let sd = [D[1] * N[2] - D[2] * N[1], D[2] * N[0] - D[0] * N[2], D[0] * N[1] - D[1] * N[0]];
    const l = Math.hypot(...sd) || 1;
    sd = sd.map((x) => (x / l) * w);
    const nl = Math.hypot(...N) || 1,
      U = N.map((x) => x / nl);
    for (const [t, k, h] of [
      [0, 1, 0],
      [0, -1, 0],
      [0.55, 0.8, 0.16],
      [0.55, -0.8, 0.16],
      [1, 0, 0.05],
    ])
      for (let a = 0; a < 3; a++) sp.p.push(o[a] + D[a] * L * t + sd[a] * k + U[a] * L * h);
    for (let a = 0; a < 5; a++) sp.n.push(...U);
    sp.i.push(c, c + 1, c + 2, c + 1, c + 3, c + 2, c + 2, c + 3, c + 4);
  };
  const bl = {
    kirli: [0.0022, 5200],
    kisa: [0.007, 7000],
    uzun: [0.034, 9000],
    biyik: [0.0085, 2600],
    keci: [0.017, 3200],
  }[p.beard];
  if (bl && p.sex > 0.4 && p.age > 17)
    emit(
      (i) => {
        const x = Math.abs(B[i * 3]),
          y = B[i * 3 + 1],
          z = B[i * 3 + 2];
        if (em[i] > 120 || z < 0.045 || y > 0.7 || hm[i] < 100) return false;
        return true;
      },
      (bl[1] * 2.2) | 0,
      (o, N, b) => {
        const x = Math.abs(b[0]),
          y = b[1],
          z = b[2];
        const mu = y > 0.6745 && y < 0.6855 && x < 0.027 && z > 0.13;
        const lipz = y >= 0.645 && y <= 0.6745 && x < 0.0275 && z > 0.12;
        const ch = y < 0.645 && y > 0.612 && x < 0.021 && z > 0.1;
        const top = 0.655 + Math.max(0, x - 0.03) * 1.25;
        const jw = y < top && y > 0.6 && !lipz;
        let ok = p.beard === "biyik" ? mu : p.beard === "keci" ? mu || ch : mu || jw;
        if (!ok) return;
        if (!mu && y > top - 0.012 && r() > (top - y) / 0.012) return;
        const L = bl[0] * (0.6 + r() * 0.6) * sc * (p.beard === "uzun" && (mu || y > 0.655) ? 0.35 : 1),
          j = () => (r() - 0.5) * 0.5,
          s = Math.sign(o[0]);
        spike(
          o,
          N,
          mu ? [s * 0.75 + j(), -0.8, 0.35 + N[2] * 0.3] : [N[0] * 0.45 + j(), -0.85, N[2] * 0.5 + j() * 0.6],
          L,
          p.beard === "uzun" ? 0.00022 : 0.00013,
        );
      },
    );
  if (p.brow > 0.05)
    for (const s of [-1, 1])
      emit(
        (i) => {
          const x = B[i * 3] * s,
            y = B[i * 3 + 1];
          return x > 0.004 && x < 0.064 && y > 0.728 && y < 0.766 && B[i * 3 + 2] > 0.08;
        },
        5200,
        (o, N, b) => {
          const t = (Math.abs(b[0]) - 0.0125) / 0.042,
            cy = 0.7445 + 0.0058 * Math.sin(Math.max(0, t) * 2.6) - 0.005 * t * t,
            e = Math.abs(b[1] - cy) / (0.0036 * (1 - 0.62 * t));
          if (t < 0 || t > 1 || e > 1 || r() > (1.15 - e * e * 0.8) * p.brow * (t < 0.12 ? 0.3 + t * 5 : 1))
            return;
          spike(
            o,
            N,
            [s * (0.5 + t), 0.85 * (1 - t * 1.35) * (b[1] > cy ? 0.6 : 1), -t * 0.55],
            (0.0052 + r() * 0.002) * sc,
            0.00011,
          );
        },
      );
  const kil = sp.p.length
    ? (() => {
        const g = new THREE.BufferGeometry(),
          n = sp.p.length / 3;
        g.setAttribute("position", new THREE.Float32BufferAttribute(sp.p, 3));
        g.setAttribute("normal", new THREE.Float32BufferAttribute(sp.n, 3));
        g.setAttribute("uv", new THREE.Float32BufferAttribute(new Float32Array(n * 2), 2));
        const si = new Uint16Array(n * 4),
          sw = new Float32Array(n * 4),
          JB = PK.bones.indexOf("jaw");
        for (let i = 0; i < n; i++) {
          si[i * 4] = HB;
          si[i * 4 + 1] = JB;
          sw[i * 4] = 1;
        }
        g.setAttribute("skinIndex", new THREE.BufferAttribute(si, 4));
        g.setAttribute("skinWeight", new THREE.BufferAttribute(sw, 4));
        g.setIndex(sp.i);
        return g;
      })()
    : null;
  if (!out.pos.length) return [null, kil];
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(out.pos, 3));
  g.setAttribute("normal", new THREE.Float32BufferAttribute(out.nor, 3));
  g.setAttribute("uv", new THREE.Float32BufferAttribute(out.uv, 2));
  g.setAttribute("skinIndex", new THREE.Uint16BufferAttribute(out.si, 4));
  g.setAttribute("skinWeight", new THREE.Float32BufferAttribute(out.sw, 4));
  g.setIndex(out.ix);
  return [g, kil];
}
function lashGeo(P) {
  const F = PK.get("f_lash"),
    T = PK.get("t_lash"),
    U = PK.get("uv"),
    o = { p: [], i: [] },
    r = rnd(3);
  for (let f = 0; f < F.length; f += 4) {
    const q = [0, 1, 2, 3].map((c) => ({
      v: U[T[f + c] * 2 + 1],
      p: [0, 1, 2].map((k) => P[F[f + c] * 3 + k]),
    }));
    const up = (q[0].v + q[2].v) / 2 < 0.95;
    let A = [q[0], q[1]],
      B = [q[3], q[2]];
    if (Math.abs(q[0].v + q[1].v - q[2].v - q[3].v) < Math.abs(q[1].v + q[2].v - q[0].v - q[3].v)) {
      A = [q[1], q[2]];
      B = [q[0], q[3]];
    }
    const av = A[0].v + A[1].v,
      bv = B[0].v + B[1].v;
    let [I, O] = up ? (av < bv ? [A, B] : [B, A]) : av > bv ? [A, B] : [B, A];
    const lp = (e, t, k) => e[0].p[k] * (1 - t) + e[1].p[k] * t;
    const wl = Math.hypot(...[0, 1, 2].map((k) => I[0].p[k] - I[1].p[k])),
      n = Math.max(1, Math.round(wl / (up ? 0.00062 : 0.0012)));
    for (let j = 0; j < n; j++) {
      const t = (j + r()) / n,
        a = [0, 1, 2].map((k) => lp(I, t, k)),
        b = [0, 1, 2].map((k) => lp(O, t, k)),
        L = (up ? 0.0044 : 0.0022) * (0.7 + r() * 0.5),
        d = b.map((x, k) => x - a[k]);
      d[0] += (r() - 0.5) * 0.0006 + Math.sign(a[0]) * 0.0005;
      const m = Math.hypot(...d) || 1;
      const w = 0.00011,
        c = o.p.length / 3;
      const mid = a.map((x, k) => x + (d[k] / m) * L * 0.55),
        tip = a.map((x, k) => x + (d[k] / m) * L * 0.9 + (k === 1 ? (up ? 0.0019 : -0.0004) : 0));
      o.p.push(
        a[0] - w,
        a[1],
        a[2],
        a[0] + w,
        a[1],
        a[2],
        mid[0] - w * 0.8,
        mid[1],
        mid[2],
        mid[0] + w * 0.8,
        mid[1],
        mid[2],
        ...tip,
      );
      o.i.push(c, c + 1, c + 2, c + 1, c + 3, c + 2, c + 2, c + 3, c + 4);
    }
  }
  const g = new THREE.BufferGeometry(),
    n = o.p.length / 3,
    b = PK.bones.indexOf("head");
  g.setAttribute("position", new THREE.Float32BufferAttribute(o.p, 3));
  g.setAttribute("uv", new THREE.Float32BufferAttribute(new Float32Array(n * 2), 2));
  g.setAttribute("skinIndex", new THREE.Uint16BufferAttribute(new Uint16Array(n * 4).fill(b), 4));
  const w = new Float32Array(n * 4);
  for (let i = 0; i < n; i++) w[i * 4] = 1;
  g.setAttribute("skinWeight", new THREE.BufferAttribute(w, 4));
  g.setIndex(o.i);
  const N = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) N[i * 3 + 2] = 1;
  g.setAttribute("normal", new THREE.BufferAttribute(N, 3));
  return g;
}
// ---- göz
const irisC = new Map();
function eyeTex(col) {
  if (irisC.has(col)) return irisC.get(col);
  const S = 512,
    c = document.createElement("canvas");
  c.width = c.height = S;
  const x = c.getContext("2d"),
    r = rnd(5),
    g = x.createRadialGradient(S / 2, S / 2, S * 0.1, S / 2, S / 2, S * 0.5);
  g.addColorStop(0, "#f1ece6");
  g.addColorStop(0.55, "#ebe2da");
  g.addColorStop(1, "#d9a99a");
  x.fillStyle = g;
  x.fillRect(0, 0, S, S);
  for (let i = 0; i < 46; i++) {
    const a = r() * 6.283;
    let R = S * 0.5;
    x.strokeStyle = `rgba(180,60,50,${0.08 + r() * 0.2})`;
    x.lineWidth = 0.6 + r();
    x.beginPath();
    x.moveTo(S / 2 + Math.cos(a) * R, S / 2 + Math.sin(a) * R);
    let b = a;
    for (; R > S * (0.24 + r() * 0.1); R -= 9) {
      b += (r() - 0.5) * 0.09;
      x.lineTo(S / 2 + Math.cos(b) * R, S / 2 + Math.sin(b) * R);
    }
    x.stroke();
  }
  const C = new THREE.Color(col),
    I = S * 0.166;
  const st = (k, a = 1) =>
    `rgba(${[C.r, C.g, C.b].map((v) => Math.min(255, (Math.pow(v * k, 1 / 2.2) * 255) | 0)).join(",")},${a})`;
  let q = x.createRadialGradient(S / 2, S / 2, 0, S / 2, S / 2, I);
  q.addColorStop(0, st(1.1));
  q.addColorStop(0.6, st(1));
  q.addColorStop(0.86, st(0.6));
  q.addColorStop(1, "rgba(15,12,12,.0)");
  x.fillStyle = q;
  x.beginPath();
  x.arc(S / 2, S / 2, I, 0, 7);
  x.fill();
  for (let i = 0; i < 260; i++) {
    const a = r() * 6.283,
      k = r();
    x.strokeStyle = k > 0.5 ? st(1.9 + r(), 0.35) : st(0.35, 0.35);
    x.lineWidth = 0.7 + r() * 1.2;
    x.beginPath();
    x.moveTo(S / 2 + Math.cos(a) * I * 0.36, S / 2 + Math.sin(a) * I * 0.36);
    const b = a + (r() - 0.5) * 0.12,
      l = 0.7 + r() * 0.25;
    x.lineTo(S / 2 + Math.cos(b) * I * l, S / 2 + Math.sin(b) * I * l);
    x.stroke();
  }
  x.fillStyle = "#050404";
  x.beginPath();
  x.arc(S / 2, S / 2, I * 0.4, 0, 7);
  x.fill();
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.flipY = false;
  irisC.set(col, t);
  return t;
}
function eyeGeo(P) {
  const F = PK.get("f_eye"),
    out = { p: [], n: [], u: [], s: [], w: [], i: [] };
  const half = F.length / 2;
  for (let e = 0; e < 2; e++) {
    const lo = [9, 9, 9],
      hi = [-9, -9, -9];
    for (let f = e * half; f < (e + 1) * half; f++) {
      const v = F[f] * 3;
      for (let k = 0; k < 3; k++) {
        lo[k] = Math.min(lo[k], P[v + k]);
        hi[k] = Math.max(hi[k], P[v + k]);
      }
    }
    const C = lo.map((x, k) => (x + hi[k]) / 2),
      R = (hi[0] - lo[0] + hi[1] - lo[1]) / 4,
      b = PK.bones.indexOf(C[0] > 0 ? "eye_l" : "eye_r"),
      o = out.p.length / 3,
      A = 32,
      Hh = 20;
    for (let h = 0; h <= Hh; h++)
      for (let a = 0; a <= A; a++) {
        const t = (h / Hh) * Math.PI,
          ph = (a / A) * 2 * Math.PI,
          s = Math.sin(t),
          x = s * Math.cos(ph),
          y = s * Math.sin(ph),
          z = Math.cos(t),
          bu = 1 + 0.045 * Math.max(0, 1 - (t / 0.55) ** 2);
        out.p.push(C[0] + x * R * bu, C[1] + y * R * bu, C[2] + z * R * bu);
        out.n.push(x, y, z);
        const q = Math.min(0.5, t / Math.PI);
        out.u.push(0.5 + Math.cos(ph) * q, 0.5 - Math.sin(ph) * q);
        out.s.push(b, 0, 0, 0);
        out.w.push(1, 0, 0, 0);
        if (h && a) {
          const i = o + h * (A + 1) + a;
          out.i.push(i - A - 2, i - 1, i - A - 1, i - A - 1, i - 1, i);
        }
      }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(out.p, 3));
  g.setAttribute("normal", new THREE.Float32BufferAttribute(out.n, 3));
  g.setAttribute("uv", new THREE.Float32BufferAttribute(out.u, 2));
  g.setAttribute("skinIndex", new THREE.Uint16BufferAttribute(out.s, 4));
  g.setAttribute("skinWeight", new THREE.Float32BufferAttribute(out.w, 4));
  g.setIndex(out.i);
  return g;
}
// ---- hepsi
const HU = ["pos", "x"];
export async function buildHuman(p, { fast = false, prev = null, progress = () => {} } = {}) {
  progress("Vücut şekli hesaplanıyor", 0.08);
  const L = fast ? 0 : QL[p.quality],
    P = shape(p),
    nv = PK.nv,
    meshes = [];
  const T = TOPD[p.top] || TOPD.tisort,
    Bt = BOTD[p.bottom] || BOTD.kot;
  const shoe = p.shoe !== "yalin",
    shT = p.shoe === "bot" ? -0.6 : -0.725;
  const tf = region.top(T),
    bf = region.bot(Bt.skirt ? { len: Math.max(Bt.skirt, -0.02), waist: Bt.waist } : Bt),
    sf = region.low(shT);
  const { arm, B } = feats(),
    F = PK.get("f_body"),
    hid = (i) => tf(i, B, arm) > 0.016 || bf(i, B, arm) > 0.016 || (shoe && sf(i, B, arm) > 0.02);
  const vis = new Uint8Array(nv);
  for (let f = 0; f < F.length; f += 4) {
    let any = false;
    for (let c = 0; c < 4; c++) if (!hid(F[f + c])) any = true;
    if (any) for (let c = 0; c < 4; c++) vis[F[f + c]] = 1;
  }
  const tb = part(`body:${p.top}:${p.bottom}:${p.shoe}`, "body", (i) => (vis[i] ? 1 : -1), L, false);
  const X = new Float32Array(tb.n * 3);
  gather(tb, P, X);
  const add = (name, label, geo, mat, extra = {}) => {
    meshes.push({ name, label, geo, mat, ...extra });
  };
  let ground = 1e9;
  for (let i = 1; i < 13380 * 3; i += 3) ground = Math.min(ground, P[i]);
  add("Govde", "Cilt", toGeo(tb, X), "skin");
  await tick();
  progress("Kıyafetler dikiliyor", 0.25);
  const tt = part("top:" + p.top, "tights", tf, L, true);
  add("Ust", "Üst giysi", toGeo(tt, garment(tt, P, T)), "top");
  if (Bt.skirt) {
    const ts = part("sk:" + p.bottom, "skirt", (i, B) => B[i * 3 + 1] - Bt.skirt, L, true);
    add("Alt", "Alt giysi", toGeo(ts, garment(ts, P, Bt)), "bottom");
  } else {
    const ts = part("bt:" + p.bottom, "tights", bf, L, true);
    add("Alt", "Alt giysi", toGeo(ts, garment(ts, P, Bt)), "bottom");
  }
  if (shoe) {
    const ts = part("sh:" + p.shoe, "tights", sf, L, true);
    add(
      "Ayakkabi",
      "Ayakkabı",
      toGeo(ts, garment(ts, P, { th: p.shoe === "bot" ? 0.011 : 0.008, lo: 0.6, shoe: 1 }, ground)),
      "shoe",
    );
    ground -= 0.022;
  }
  await tick();
  progress("Göz, diş ve saç", 0.4);
  add("Goz", "Göz", eyeGeo(P), "eye");
  for (const [g, n, m] of [
    ["teeth", "Dis", "teeth"],
    ["tongue", "Dil", "tongue"],
  ]) {
    const t = part(g, g, null, 0, false);
    const Y = new Float32Array(t.n * 3);
    gather(t, P, Y);
    add(n, { teeth: "Diş", tongue: "Dil", lash: "Kirpik" }[g], toGeo(t, Y), m);
  }
  add("Kirpik", "Kirpik", lashGeo(P), "lash");
  const bn = qNormals(F, P, nv);
  const [hg, kg] = hairGeo(p, P, bn);
  if (hg) add("Sac", "Saç", hg, "hair");
  if (kg) add("Kas_Sakal", "Kaş ve sakal", kg, "brow");
  // yere bas
  const J = new Float32Array(P.subarray(nv * 3));
  for (const m of meshes) {
    const a = m.geo.attributes.position.array;
    for (let i = 1; i < a.length; i += 3) a[i] -= ground;
  }
  for (let i = 1; i < J.length; i += 3) J[i] -= ground;
  const { root, skeleton, bones } = buildSkeleton("human", PK.bones, J);
  const g = new THREE.Group();
  g.name = "Insan";
  g.add(root);
  root.updateMatrixWorld(true);
  skeleton.calculateInverses();
  const map = PK.bones.map((b) => bones.findIndex((x) => x.name === b));
  const mats = await materials(p, meshes, { fast, prev, progress });
  for (const m of meshes) {
    const si = m.geo.attributes.skinIndex,
      a = new Uint16Array(si.array.length);
    for (let i = 0; i < a.length; i++) a[i] = map[si.array[i]];
    m.geo.setAttribute("skinIndex", new THREE.BufferAttribute(a, 4));
    for (const k of ["rest", "ma", "mb"]) m.geo.deleteAttribute(k);
    const s = new THREE.SkinnedMesh(m.geo, mats[m.mat]);
    s.name = m.name;
    s.userData.label = m.label;
    s.castShadow = s.receiveShadow = true;
    s.frustumCulled = false;
    g.add(s);
    s.bind(skeleton, new THREE.Matrix4());
  }
  progress("Hazır", 1);
  g.userData = { rig: "human", params: p, mats, sig: mats.sig, skeleton };
  return g;
}
const tick = () => new Promise((r) => setTimeout(r));
function sigs(p) {
  const h = p.hair === "kel" ? "k" : 1;
  return {
    skin: JSON.stringify([
      p.skin,
      p.red,
      p.freck,
      p.vein,
      p.lip,
      p.lipK,
      p.hairC,
      p.brow > 0.05,
      p.beard,
      p.hair,
      p.age > 17 ? p.age : 17,
      p.sex > 0.4,
      p.tex,
      p.seed,
      p.top,
      p.bottom,
      p.shoe,
    ]),
    top: JSON.stringify([p.top, p.topC, p.topC2, p.topM, p.tex, p.seed]),
    bottom: JSON.stringify([p.bottom, p.bottomC, p.bottomM, p.tex, p.seed]),
    shoe: JSON.stringify([p.shoe, p.shoeC, p.shoeC2, p.tex]),
  };
}
async function materials(p, meshes, { fast, prev, progress }) {
  const old = prev?.userData?.mats,
    os = old?.sig || {},
    S = sigs(p),
    M = { sig: {} },
    find = (m) => meshes.find((x) => x.mat === m)?.geo;
  const mk = async (k, opt, extra) => {
    const g = find(k);
    if (!g) return;
    if (old?.[k] && (fast || os[k] === S[k])) {
      M[k] = old[k];
      M.sig[k] = os[k];
      return;
    }
    const t = await bake(g, opt);
    const m = new THREE.MeshPhysicalMaterial({
      map: t.map,
      normalMap: t.normal,
      normalScale: new THREE.Vector2(1, -1),
      roughnessMap: t.orm,
      metalnessMap: t.orm,
      aoMap: t.orm,
      roughness: 1,
      metalness: 1,
      ...extra,
    });
    m.name = { skin: "Cilt", top: "Ust_Giysi", bottom: "Alt_Giysi", shoe: "Ayakkabi" }[k];
    m.userData.height = t.height;
    M[k] = m;
    M.sig[k] = S[k];
  };
  const sc = skinColor(p.skin);
  progress("Cilt dokusu pişiriliyor", 0.5);
  const bg =
    { yok: 0, kirli: 0.42, kisa: 0.5, uzun: 0.6, biyik: 0, keci: 0.08 }[p.beard] *
    (p.sex > 0.4 && p.age > 17 ? 1 : 0);
  const hsc = {
    kel: 0,
    kazinmis: 0.72,
    kisa: 0.95,
    yana: 0.95,
    dik: 0.95,
    kivircik: 0.98,
    kut: 0.98,
    uzun: 0.98,
    atkuyrugu: 0.98,
  }[p.hair];
  await mk(
    "skin",
    {
      type: "skin",
      size: p.tex,
      mpu: 1.62,
      ns: 1.15,
      height: true,
      u: {
        c1: [sc.r, sc.g, sc.b],
        lipC: srgb(p.lip).map((x, i) => x * 0.6 + [sc.r, sc.g, sc.b][i] * 0.4),
        lipK: p.lipK,
        age: Math.max(0, (p.age - 22) / 68),
        red: p.red * (1 - p.skin * 0.6),
        freck: p.freck,
        vein: p.vein,
        hairC: srgb(p.hairC),
        beard: bg,
        brow: p.brow * 0.35,
        scalp: hsc,
        seed: p.seed,
      },
    },
    {
      specularIntensity: 0.75,
      sheen: 0.15,
      sheenRoughness: 0.5,
      sheenColor: new THREE.Color(0.5, 0.2, 0.12),
    },
  );
  progress("Kumaş dokuları pişiriliyor", 0.72);
  const gs = Math.min(p.tex, 4096);
  await mk(
    "top",
    {
      type: "cloth",
      size: gs,
      mpu: 1.25,
      height: true,
      u: {
        c1: srgb(p.topC),
        c2: srgb(p.topC2),
        kind: MATS[p.topM],
        seed: p.seed,
        wear: p.top === "atlet" ? 0.6 : 1,
      },
    },
    { side: THREE.DoubleSide },
  );
  await mk(
    "bottom",
    {
      type: "cloth",
      size: gs,
      mpu: 1.4,
      height: true,
      u: {
        c1: srgb(p.bottomC),
        c2: srgb(p.topC2),
        kind: MATS[p.bottomM],
        seed: p.seed + 4,
        wear: p.bottom === "tayt" ? 0.25 : 1.1,
      },
    },
    { side: THREE.DoubleSide },
  );
  const sg = find("shoe");
  let my = 9;
  if (sg) {
    const a = sg.attributes.position.array;
    for (let i = 1; i < a.length; i += 3) my = Math.min(my, a[i]);
  }
  await mk(
    "shoe",
    {
      type: "cloth",
      size: Math.min(gs, 2048),
      mpu: 0.55,
      height: true,
      u: { c1: srgb(p.shoeC), c2: srgb(p.shoeC2), kind: 6, seed: 2, wear: 0.35, scl: my + 0.024 },
    },
    { side: THREE.DoubleSide },
  );
  const eye = new THREE.MeshPhysicalMaterial({
    map: eyeTex(p.eye),
    roughness: 0.12,
    clearcoat: 1,
    clearcoatRoughness: 0.03,
  });
  eye.name = "Goz";
  M.eye = eye;
  M.teeth = Object.assign(
    new THREE.MeshPhysicalMaterial({ color: "#e9e0cf", roughness: 0.25, clearcoat: 0.5 }),
    { name: "Dis" },
  );
  M.tongue = Object.assign(new THREE.MeshStandardMaterial({ color: "#9c4a46", roughness: 0.45 }), {
    name: "Dil",
  });
  M.lash = Object.assign(
    new THREE.MeshStandardMaterial({ color: "#0d0907", roughness: 0.8, side: THREE.DoubleSide }),
    { name: "Kirpik" },
  );
  M.brow = Object.assign(
    new THREE.MeshStandardMaterial({
      color: new THREE.Color(p.hairC).multiplyScalar(0.8),
      roughness: 0.75,
      side: THREE.DoubleSide,
    }),
    { name: "Kil" },
  );
  const hk = p.hair === "kivircik" ? "kiv" : p.hair === "kisa" || p.hair === "dik" ? "kisa" : "uz";
  M.hair = Object.assign(
    new THREE.MeshPhysicalMaterial({
      map: strandTex(hk),
      color: new THREE.Color(p.hairC).multiplyScalar(2.1),
      roughness: 0.62,
      specularIntensity: 0.45,
      side: THREE.DoubleSide,
      alphaTest: 0.42,
    }),
    { name: "Sac" },
  );
  return M;
}
