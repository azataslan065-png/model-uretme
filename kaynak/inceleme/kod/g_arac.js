// Kara, hava, deniz ve demiryolu araçları
import * as THREE from "three";
import {
  V,
  T,
  mix,
  cl,
  ss,
  egri,
  kutu,
  torna,
  sil,
  kure,
  simit,
  cek,
  boru,
  cubuk,
  yuzey,
  kanat,
  teker,
  kirik,
} from "./kit.js";
const PI = Math.PI;
const ORT = {
  Lastik: ["lastik", "#1b1b1c"],
  Jant: ["celik", "#c9ccd0"],
  Celik: ["celik", "#8d9196"],
  Krom: ["krom", "#e4e6e8"],
  Siyah: ["duz", "#121314", 0, { r: 0.45 }],
  Cam: ["koyucam", "#141a1f"],
  Far: ["isik", "#fdfbf2", 0, { e: 0.55 }],
  Stop: ["isik", "#b3120f", 0, { e: 0.6 }],
  Sinyal: ["isik", "#e8811a", 0, { e: 0.4 }],
  Plaka: ["duz", "#eeeeea", 0, { r: 0.4 }],
  Koltuk: ["deri", "#2a2a2c"],
};
// ---- otomobil ----
const KASA = {
  // L,W, dingil, tekerlek r, omuz çizgisi, tavan profili, taban
  sedan: {
    L: 4.75,
    W: 1.84,
    wb: 2.8,
    on: 0.92,
    r: 0.335,
    H: 1.45,
    om: [
      [-2.4, 0.74],
      [-2.2, 0.95],
      [-1.45, 1.0],
      [0, 0.97],
      [0.95, 0.93],
      [1.75, 0.86],
      [2.2, 0.76],
      [2.4, 0.6],
    ],
    tav: [
      [-1.78, 1.0],
      [-1.0, 1.37],
      [-0.35, 1.45],
      [0.25, 1.43],
      [1.05, 0.935],
    ],
    kap: [-0.98, 0.02, 0.92],
  },
  hatchback: {
    L: 4.2,
    W: 1.79,
    wb: 2.6,
    on: 0.86,
    r: 0.325,
    H: 1.47,
    om: [
      [-2.1, 0.8],
      [-1.98, 0.98],
      [-1.3, 1.0],
      [0, 0.97],
      [0.8, 0.95],
      [1.5, 0.88],
      [1.95, 0.76],
      [2.1, 0.6],
    ],
    tav: [
      [-1.98, 1.0],
      [-1.68, 1.36],
      [-0.5, 1.47],
      [0.15, 1.45],
      [0.95, 0.955],
    ],
    kap: [-0.95, 0.0, 0.84],
  },
  suv: {
    L: 4.7,
    W: 1.92,
    wb: 2.78,
    on: 0.9,
    r: 0.385,
    H: 1.72,
    om: [
      [-2.35, 0.9],
      [-2.2, 1.12],
      [-1.4, 1.13],
      [0, 1.11],
      [0.95, 1.09],
      [1.8, 1.02],
      [2.2, 0.88],
      [2.35, 0.7],
    ],
    tav: [
      [-2.22, 1.13],
      [-1.95, 1.58],
      [-0.8, 1.72],
      [0.2, 1.69],
      [1.08, 1.095],
    ],
    kap: [-1.02, 0.03, 0.95],
    yer: 0.27,
  },
  spor: {
    L: 4.5,
    W: 1.98,
    wb: 2.6,
    on: 0.98,
    r: 0.345,
    H: 1.19,
    om: [
      [-2.25, 0.72],
      [-2.1, 0.9],
      [-1.35, 0.9],
      [-0.6, 0.83],
      [0.6, 0.8],
      [1.4, 0.78],
      [2.0, 0.62],
      [2.25, 0.42],
    ],
    tav: [
      [-1.75, 0.9],
      [-0.8, 1.13],
      [-0.2, 1.19],
      [0.15, 1.18],
      [1.15, 0.795],
    ],
    kap: [-0.72, 0.72],
    yer: 0.13,
  },
  pikap: {
    L: 5.35,
    W: 1.95,
    wb: 3.2,
    on: 0.95,
    r: 0.4,
    H: 1.82,
    om: [
      [-2.68, 1.02],
      [-2.6, 1.12],
      [-1.4, 1.14],
      [0, 1.13],
      [1.1, 1.12],
      [2.1, 1.05],
      [2.5, 0.9],
      [2.68, 0.72],
    ],
    tav: [
      [-0.98, 1.13],
      [-0.8, 1.68],
      [-0.35, 1.82],
      [0.35, 1.79],
      [1.22, 1.125],
    ],
    kap: [-0.75, 0.15, 1.05],
    yer: 0.3,
    kasa: 1,
  },
  minibus: {
    L: 5.2,
    W: 2.0,
    wb: 3.1,
    on: 1.0,
    r: 0.36,
    H: 2.05,
    om: [
      [-2.6, 1.05],
      [-2.5, 1.12],
      [0, 1.12],
      [1.5, 1.1],
      [2.1, 0.98],
      [2.45, 0.82],
      [2.6, 0.65],
    ],
    tav: [
      [-2.52, 1.12],
      [-2.4, 1.95],
      [-1.6, 2.05],
      [0.75, 2.02],
      [2.02, 1.0],
    ],
    kap: [-1.35, 0.1, 1.2],
    yer: 0.22,
  },
};
function otomobil(k, p) {
  const S = KASA[p.tip],
    kL = p.boy,
    { W } = S,
    L = S.L,
    yer = (S.yer || 0.17) + (p.yuk - 1) * 0.25,
    dy = yer - (S.yer || 0.17),
    hw = W / 2;
  const om = egri(S.om),
    tv = egri(S.tav),
    z2 = L / 2 - S.on,
    z1 = z2 - S.wb,
    Ra = S.r + 0.055,
    tz0 = S.tav[0][0],
    tz1 = S.tav[S.tav.length - 1][0],
    yw = S.r;
  const plan = (z) => {
    const t = Math.abs(z) / (L / 2);
    return hw * Math.pow(Math.max(0, 1 - Math.pow(t, z > 0 ? 5.5 : 8)), z > 0 ? 0.42 : 0.36) * 0.995 + 0.0;
  };
  const alt = (z) => yer + 0.06 * ss(0.86, 1, Math.abs(z) / (L / 2)) + 0.02;
  const kes = (z, v) => {
    const w = Math.max(0.0006, plan(z)),
      y1 = om(z) + dy,
      y0 = alt(z),
      h = y1 - y0;
    const P = [
      [0, y0],
      [w * 0.8, y0],
      [w * 0.93, y0 + h * 0.05],
      [w * 0.975, y0 + h * 0.2],
      [w, y0 + h * 0.52],
      [w * 0.992, y0 + h * 0.74],
      [w * 0.965, y0 + h * 0.88],
      [w * 0.9, y0 + h * 0.975],
      [w * 0.72, y1 + 0.012],
      [w * 0.35, y1 + 0.028],
      [0, y1 + 0.034],
    ];
    const u = v * (P.length - 1);
    const X = (kes.x ||= 1);
    return [at(P, u, 0), at(P, u, 1)];
  };
  const at = (P, u, c) => {
    const i = Math.min(P.length - 2, Math.floor(u)),
      t = u - i,
      a = P[Math.max(0, i - 1)][c],
      b = P[i][c],
      d = P[i + 1][c],
      e = P[Math.min(P.length - 1, i + 2)][c];
    return b + 0.5 * t * (d - a + t * (2 * a - 5 * b + 4 * d - e + t * (3 * (b - d) + e - a)));
  };
  const zu = (u) => {
    const s = u * 2 - 1;
    return (Math.sign(s) * (1 - Math.pow(1 - Math.abs(s), 1.45)) * L) / 2;
  };
  const nu = k.n(130, 70),
    nv = k.n(44, 26),
    tk = [z1, z2],
    dT = (y, z) => {
      let b = null,
        d = 9;
      for (const t of tk) {
        const q = Math.hypot(z - t, y - yw);
        if (q < d) {
          d = q;
          b = t;
        }
      }
      return [d, b];
    };
  const F = (u, v) => {
    const z = zu(u);
    let [x, y] = kes(z, v),
      zz = z;
    const [d, t] = dT(y, z);
    if (x > hw * 0.5 && d < Ra) {
      const a = Math.atan2(y - yw, z - t);
      y = yw + Math.sin(a) * Ra;
      zz = t + Math.cos(a) * Ra;
    }
    return [x, y, zz * kL];
  };
  const farY = S.om[S.om.length - 2][1] + dy,
    stY = S.om[0][1] + dy;
  yuzey(
    k,
    nu,
    nv,
    F,
    (u, v, a, c, b, d) => {
      const ic = (q) => q[0] > hw * 0.5 && dT(q[1], q[2] / kL)[0] < Ra + 0.0015;
      if (ic(a) && ic(b) && ic(c) && ic(d)) return null;
      const y = (a[1] + c[1]) / 2,
        z = (a[2] + c[2]) / 2 / kL;
      if (v < 0.11) return "Siyah";
      const f = z / (L / 2);
      if (Math.abs(f) > 0.9 && v < 0.17) return "Siyah";
      return "Govde";
    },
    { ayna: true, mer: [-0.4, 0.6, 0] },
  );
  // cam kabin
  const wS = (z) => plan(z) * 0.905,
    tH = S.H + dy,
    tz = [tz0, tz1],
    yan = 0.62,
    g = (u, v) => {
      const z = mix(tz0, tz1, u),
        yb = om(z) + dy + 0.004,
        yt = Math.max(yb + 0.002, tv(z) + dy),
        h = yt - yb,
        wr =
          wS(z) *
          (1 - ((0.2 * h) / 0.45) * (p.tip === "minibus" ? 0.45 : 1) * Math.min(1, 0.45 / Math.max(0.3, h)));
      if (v < yan) {
        const t = v / yan;
        return [mix(wS(z), wr, Math.pow(t, 1.35)), yb + h * 0.9 * t, z * kL];
      }
      const t = (v - yan) / (1 - yan),
        a = (t * PI) / 2;
      return [wr * Math.pow(Math.cos(a), 0.55), yb + h * (0.9 + 0.1 * Math.pow(Math.sin(a), 0.75)), z * kL];
    };
  const on = S.tav[S.tav.length - 2][0],
    ar = S.tav[1][0],
    B = S.kap.slice(1, -1).concat(S.kap[0]);
  yuzey(
    k,
    k.n(110, 60),
    k.n(26, 16),
    g,
    (u, v) => {
      const z = mix(tz0, tz1, u);
      if (v < yan) {
        const t = v / yan;
        if (t < 0.05 || t > 0.9) return "Govde";
        if (p.kapali && z < S.kap[1]) return "Govde";
        if (
          z <
            tz0 + (p.tip === "minibus" || p.tip === "suv" || p.tip === "hatchback" ? 0.24 : 0.3) + t * 0.1 ||
          z > tz1 - 0.1
        )
          return z > tz1 - 0.1 ? "Siyah" : "Govde";
        for (const b of B) if (Math.abs(z - b) < 0.045) return "Siyah";
        return "Cam";
      }
      const t = (v - yan) / (1 - yan);
      if (z > on + 0.02) return t > 0.1 && z < tz1 - 0.05 ? "Cam" : "Govde";
      if (z < ar - 0.03 && !p.kapali) return t > 0.16 && z > tz0 + 0.05 ? "Cam" : "Govde";
      return p.cam && t > 0.35 && z < on - 0.25 && z > ar + 0.3 ? "Cam" : "Govde";
    },
    { ayna: true, mer: [-0.3, 0.5, 0] },
  );
  // davlumbaz içi, tekerlekler
  for (const t of tk) {
    yuzey(
      k,
      k.n(30),
      1,
      (u, v) => {
        const a = mix(-0.28, PI + 0.28, u);
        return [hw - 0.02 - v * 0.34, yw + Math.sin(a) * (Ra - 0.002), t * kL + Math.cos(a) * (Ra - 0.002)];
      },
      "Siyah",
      { ayna: true, ters: false },
    );
    yuzey(
      k,
      k.n(30),
      1,
      (u, v) => {
        const a = mix(-0.28, PI + 0.28, u);
        return [hw - 0.36, yw + Math.sin(a) * Ra * v, t * kL + Math.cos(a) * Ra * v];
      },
      "Siyah",
      { ayna: true, ters: false },
    );
    yuzey(
      k,
      k.n(30),
      1,
      (u, v) => {
        const a = mix(-0.28, PI + 0.28, u);
        return [hw - 0.02 - v * 0.34, yw + Math.sin(a) * (Ra - 0.002), t * kL + Math.cos(a) * (Ra - 0.002)];
      },
      "Siyah",
      { ayna: true, ters: true },
    );
    yuzey(
      k,
      k.n(30),
      1,
      (u, v) => {
        const a = mix(-0.28, PI + 0.28, u);
        return [hw - 0.36, yw + Math.sin(a) * Ra * v, t * kL + Math.cos(a) * Ra * v];
      },
      "Siyah",
      { ayna: true, ters: true },
    );
    const m = T(hw - 0.135, yw, t * kL);
    teker(k, {
      r: S.r,
      w: p.tip === "spor" ? 0.27 : 0.225,
      j: p.tip === "spor" ? 0.74 : 0.67,
      kol: p.kol,
      m,
    });
    k.it(new THREE.Matrix4().makeScale(-1, 1, 1), () =>
      teker(k, {
        r: S.r,
        w: p.tip === "spor" ? 0.27 : 0.225,
        j: p.tip === "spor" ? 0.74 : 0.67,
        kol: p.kol,
        m,
      }),
    );
  }
  // kapı çizgileri, kollar
  const nokta = (z, y) => {
    let b = null,
      e = 9;
    for (let v = 0.1; v < 0.75; v += 0.01) {
      const q = kes(z, v),
        d = Math.abs(q[1] - y);
      if (d < e) {
        e = d;
        b = q;
      }
    }
    return b;
  };
  const cizgi = (z, ya, yb, eg = 0) => {
    const P = [];
    for (let i = 0; i <= 14; i++) {
      const y = mix(ya, yb, i / 14),
        zz = z + eg * (1 - i / 14) ** 3,
        q = nokta(zz, y);
      if (dT(q[1], zz)[0] < Ra + 0.02) continue;
      P.push(V(q[0] + 0.0005, q[1], zz * kL));
    }
    if (P.length > 3) k.ayna("Siyah", boru(P, 0.0042, 24, 5));
  };
  const kp = S.kap;
  for (let i = 0; i < kp.length; i++) cizgi(kp[i], yer + 0.1, om(kp[i]) + dy - 0.015, i === 0 ? 0.0 : 0);
  const alC = [];
  for (let i = 0; i <= 24; i++) {
    const z = mix(kp[0], kp[kp.length - 1], i / 24),
      q = nokta(z, yer + 0.1);
    alC.push(V(q[0] + 0.0005, yer + 0.1, z * kL));
  }
  k.ayna("Siyah", boru(alC, 0.0042, 40, 5));
  for (let i = 0; i < kp.length - 1; i++) {
    const z = kp[i] + 0.13,
      y = om(z) + dy - 0.13,
      q = nokta(z, y);
    k.ayna(p.tip === "spor" ? "Govde" : "Krom", kutu(0.022, 0.024, 0.17, 0.01), T(q[0] + 0.012, y, z * kL));
  }
  const zk = S.tav[S.tav.length - 1][0] - 0.16;
  k.ayna(
    "Govde",
    (() => {
      const e = kure(0.1, k.n(20), k.n(14));
      e.scale(1.05, 0.72, 0.6);
      return e;
    })(),
    T(wS(zk) + 0.1, om(zk) + dy + 0.1, zk * kL),
  );
  k.ayna(
    "Siyah",
    cubuk(
      [wS(zk) - 0.03, om(zk) + dy + 0.02, zk * kL],
      [wS(zk) + 0.06, om(zk) + dy + 0.08, zk * kL],
      0.014,
      8,
    ),
  );
  k.ayna(
    "Krom",
    new THREE.CircleGeometry(0.062, 20),
    T(wS(zk) + 0.105, om(zk) + dy + 0.1, zk * kL - 0.0615, 0, PI, 0, [1.35, 0.9, 1]),
  );
  // ızgara, plaka, egzoz, silecek
  const zF = (x, y) => {
    x = Math.abs(x);
    let lo = 0,
      hi = L / 2;
    for (let i = 0; i < 24; i++) {
      const z = (lo + hi) / 2;
      let w = 0;
      for (let v = 0.12; v < 0.98; v += 0.02) {
        const q = kes(z, v);
        if (Math.abs(q[1] - y) < 0.03) w = Math.max(w, q[0]);
      }
      w > x ? (lo = z) : (hi = z);
    }
    return lo * kL;
  };
  const yama = (ad, x0, x1, y0, y1, arka, eg = 0, off = 0.004, us = 0.35) =>
    yuzey(
      k,
      k.n(14, 8),
      k.n(9, 6),
      (u, v) => {
        const a = u * 2 - 1,
          b = v * 2 - 1,
          q = Math.max(Math.abs(a), Math.abs(b)),
          l = Math.pow(Math.pow(Math.abs(a), 2 / us) + Math.pow(Math.abs(b), 2 / us), us / 2) || 1,
          x = mix(x0, x1, (a * (q / l) + 1) / 2),
          y = mix(y0, y1, (b * (q / l) + 1) / 2) + eg * (x - x0),
          z = arka ? zB(x, y) : zF(x, y);
        return [x, y, (arka ? -off : off) + z];
      },
      ad,
      { ayna: x0 > 0.01, mer: [0, 0.6, 0] },
    );
  const zB = (x, y) => {
    x = Math.abs(x);
    let lo = -L / 2,
      hi = 0;
    for (let i = 0; i < 22; i++) {
      const z = (lo + hi) / 2;
      let w = 0;
      for (let v = 0.12; v < 0.98; v += 0.02) {
        const q = kes(z, v);
        if (Math.abs(q[1] - y) < 0.03) w = Math.max(w, q[0]);
      }
      w > x ? (hi = z) : (lo = z);
    }
    return hi * kL;
  };
  const gy0 = yer + 0.2,
    gy1 = farY - 0.16;
  yama("Far", hw * 0.52, hw * 0.9, farY - 0.155, farY - 0.03, 0, 0.07, 0.01);
  yama("Siyah", hw * 0.5, hw * 0.92, farY - 0.17, farY - 0.018, 0, 0.07, 0.0015);
  yama("Stop", hw * 0.46, hw * 0.9, stY - 0.03, stY + 0.08, 1, 0.02, 0.006);
  yama("Siyah", -hw * 0.6, hw * 0.6, gy0, gy1, 0, 0, 0.003, 0.3);
  yama("Siyah", hw * 0.62, hw * 0.86, yer + 0.17, yer + 0.29, 0, 0, 0.003);
  yama("Sinyal", hw * 0.66, hw * 0.82, yer + 0.205, yer + 0.245, 0, 0, 0.008);
  yama("Siyah", -hw * 0.72, hw * 0.72, yer + 0.06, yer + 0.17, 1, 0, 0.004);
  for (let i = 0; i < 4; i++) {
    const y = mix(gy0, gy1, (i + 0.8) / 4.6);
    k.add(
      "Krom",
      boru(
        Array.from({ length: 13 }, (_, j) => {
          const x = (j / 6 - 1) * hw * 0.56;
          return V(x, y, zF(Math.abs(x), y) + 0.007);
        }),
        0.0045,
        30,
        6,
      ),
    );
  }
  k.add(
    "Krom",
    torna(
      [
        [0, 0],
        [0.05, 0],
        [0.05, 0.012],
        [0.038, 0.012],
        [0.036, 0.006],
        [0, 0.006],
      ],
      24,
    ),
    T(0, farY - 0.09, zF(0.03, farY - 0.09) + 0.002, PI / 2, 0, 0),
  );
  k.add("Plaka", kutu(0.52, 0.112, 0.012, 0.004), T(0, yer + 0.17, zF(0.05, yer + 0.24) + 0.012));
  k.add("Plaka", kutu(0.52, 0.112, 0.012, 0.004), T(0, stY - 0.1, (-L / 2) * kL - 0.008));
  for (const s of [-1, 1])
    k.add(
      "Krom",
      torna(
        [
          [0.032, 0],
          [0.038, 0],
          [0.038, 0.12],
          [0.032, 0.12],
        ],
        18,
      ),
      T(s * hw * 0.52, yer + 0.05, (-L / 2) * kL - 0.03, PI / 2, 0, 0),
    );
  if (p.tip === "spor") {
    k.ayna("Siyah", kutu(0.03, 0.16, 0.1, 0.01), T(hw * 0.52, om(-2.0) + dy + 0.06, -2.02 * kL));
    k.add("Siyah", kutu(W * 0.86, 0.022, 0.26, 0.01), T(0, om(-2.0) + dy + 0.15, -2.04 * kL, -0.12, 0, 0));
  }
  if (S.kasa) {
    const y = om(-1.8) + dy;
    k.add("Siyah", kutu(W * 0.72, 0.02, 1.42, 0), T(0, y + 0.03, -1.8 * kL));
    k.ayna("Krom", cubuk([hw * 0.78, y + 0.2, -1.08 * kL], [hw * 0.78, y + 0.2, -2.45 * kL], 0.022, 12));
    for (const z of [-1.1, -1.75, -2.4])
      k.ayna("Krom", cubuk([hw * 0.78, y, z * kL], [hw * 0.78, y + 0.2, z * kL], 0.018, 10));
  }
  if (p.tip === "suv" || p.tip === "minibus")
    k.ayna(
      "Krom",
      boru(
        [
          [hw * 0.63, tH - 0.045, -1.5 * kL],
          [hw * 0.64, tH + 0.02, -1.25 * kL],
          [hw * 0.64, tH + 0.025, -0.5 * kL],
          [hw * 0.63, tH - 0.02, 0.05 * kL],
        ],
        0.015,
        30,
        8,
      ),
    );
  return { ...ORT, Govde: ["boya", p.govde] };
}
// ---- kamyon, otobüs, tır ----
function agir(k, p) {
  const W = 2.5,
    bus = p.tip === "otobus",
    L = (bus ? 11.6 : p.tip === "tir" ? 6.1 : 7.6) * p.boy,
    r = 0.5,
    y0 = 0.55,
    H = bus ? 3.1 : 3.0,
    hw = W / 2;
  const t2 = (x, z, cift) => {
    k.it(T(x - 0.16, r, z), () => teker(k, { r, w: 0.3, j: 0.6, tur: "kamyon" }));
    k.it(T(-x + 0.16, r, z, 0, PI, 0), () => teker(k, { r, w: 0.3, j: 0.6, tur: "kamyon" }));
    if (cift) {
      k.it(T(x - 0.5, r, z), () => teker(k, { r, w: 0.3, j: 0.6, tur: "kamyon" }));
      k.it(T(-x + 0.5, r, z, 0, PI, 0), () => teker(k, { r, w: 0.3, j: 0.6, tur: "kamyon" }));
    }
  };
  if (bus) {
    const z1 = L / 2 - 2.4,
      z2 = -L / 2 + 3.0,
      Ra = 0.6,
      yb = 0.34;
    const yanP = [
      [-L / 2, yb],
      [z2 - Ra, yb],
    ];
    const ark = (c) => {
      for (let i = 0; i <= 16; i++) {
        const a = PI - (i / 16) * PI;
        yanP.push([c + Math.cos(a) * Ra, Math.max(yb, r + Math.sin(a) * Ra)]);
      }
    };
    ark(z2);
    yanP.push([z2 + Ra, yb], [z1 - Ra, yb]);
    ark(z1);
    yanP.push(
      [z1 + Ra, yb],
      [L / 2 - 0.12, yb],
      [L / 2, 0.7],
      [L / 2 - 0.02, 1.4],
      [L / 2 - 0.22, H - 0.25],
      [L / 2 - 0.5, H],
      [-L / 2 + 0.25, H],
      [-L / 2, H - 0.25],
    );
    k.add("Govde", cek(yanP, W, 0.09, null, 4), T(0, 0, 0, 0, -PI / 2, 0));
    const wy = 1.38,
      wh = 1.05,
      n = Math.round((L - 2.2) / 1.45);
    for (const s of [-1, 1])
      for (let i = 0; i < n; i++) {
        const w = (L - 2.0) / n;
        k.add(
          "Cam",
          kutu(0.02, wh, w - 0.07, 0.008),
          T(s * (hw + 0.002), wy + wh / 2, -L / 2 + 0.6 + w * (i + 0.5)),
        );
      }
    k.add("Cam", kutu(W - 0.28, 1.35, 0.03, 0.012), T(0, 1.98, L / 2 - 0.085, -0.105, 0, 0));
    k.add("Cam", kutu(W - 0.4, 0.8, 0.03, 0.01), T(0, 2.2, -L / 2 - 0.004));
    k.add("Siyah", kutu(W - 0.5, 0.24, 0.02, 0.008), T(0, H - 0.17, L / 2 - 0.24, -0.35, 0, 0));
    k.add("Sinyal", kutu(W - 1.1, 0.1, 0.024, 0.004), T(0, H - 0.17, L / 2 - 0.238, -0.35, 0, 0));
    for (const s of [-1, 1]) {
      k.add("Far", kutu(0.42, 0.17, 0.05, 0.03), T(s * 0.85, 0.86, L / 2 - 0.005));
      k.add("Stop", kutu(0.16, 0.5, 0.04, 0.02), T(s * 1.0, 1.05, -L / 2 - 0.005));
      k.add(
        "Siyah",
        boru(
          [
            [s * (hw - 0.1), H - 0.4, L / 2 - 0.3],
            [s * (hw + 0.1), H - 0.35, L / 2 + 0.18],
            [s * (hw + 0.14), H - 0.55, L / 2 + 0.24],
          ],
          0.02,
          12,
          8,
        ),
      );
      k.add("Siyah", kutu(0.17, 0.36, 0.09, 0.03), T(s * (hw + 0.14), H - 0.78, L / 2 + 0.24));
    }
    k.add("Siyah", kutu(W - 0.1, 0.22, 0.12, 0.05), T(0, 0.45, L / 2 - 0.03));
    k.add("Plaka", kutu(0.52, 0.11, 0.02, 0.004), T(0, 0.5, L / 2 + 0.035));
    k.add("Siyah", kutu(1.3, 0.16, 0.02, 0.01), T(0, 1.08, L / 2 + 0.004));
    for (const z of [z1 - 1.75, z1 + 1.35]) {
      k.add("Cam", kutu(0.025, 1.95, 1.0, 0.02), T(hw + 0.006, 1.42, z));
      k.add("Siyah", kutu(0.03, 1.95, 0.035, 0), T(hw + 0.01, 1.42, z));
    }
    k.add("Serit", kutu(W + 0.012, 0.16, L - 1.2, 0.004), T(0, 1.16, -0.1));
    for (let i = 0; i < 3; i++)
      k.add("Siyah", kutu(1.5, 0.16, 1.3, 0.05), T(0, H + 0.05, -L / 2 + 2.2 + i * 3));
    k.add("Siyah", kutu(W - 0.3, 0.5, L - 0.8, 0), T(0, 0.55, 0));
    t2(hw, z1);
    t2(hw, z2, 1);
  } else {
    const cz = L / 2 - 1.05,
      cW = 2.45;
    const yan = [
      [-0.95, 0.62],
      [0.78, 0.62],
      [0.98, 0.95],
      [1.0, 1.55],
      [0.72, 2.75],
      [0.45, 3.0],
      [-0.95, 3.0],
    ];
    k.add("Govde", cek(yan, cW, 0.1, null, 4), T(0, 0, cz, 0, -PI / 2, 0));
    k.add("Cam", kutu(cW - 0.32, 1.02, 0.03, 0.015), T(0, 2.08, cz + 0.862, -0.232, 0, 0));
    k.ayna(
      "Cam",
      cek(
        [
          [-0.55, 1.62],
          [0.7, 1.62],
          [0.42, 2.62],
          [-0.55, 2.62],
        ],
        0.02,
        0.004,
      ),
      T(cW / 2 + 0.002, 0, cz, 0, -PI / 2, 0),
    );
    k.ayna(
      "Siyah",
      boru(
        [
          [cW / 2 + 0.004, 0.75, cz - 0.62],
          [cW / 2 + 0.004, 2.7, cz - 0.62],
          [cW / 2 + 0.004, 2.72, cz + 0.42],
          [cW / 2 + 0.004, 1.6, cz + 0.8],
          [cW / 2 + 0.004, 0.9, cz + 0.8],
        ],
        0.007,
        40,
        5,
      ),
    );
    k.ayna("Krom", kutu(0.03, 0.03, 0.2, 0.01), T(cW / 2 + 0.02, 1.45, cz - 0.45));
    for (let i = 0; i < 6; i++)
      k.add(i % 2 ? "Krom" : "Siyah", kutu(1.7, 0.075, 0.05, 0.015), T(0, 1.12 + i * 0.085, cz + 1.0));
    for (const s of [-1, 1]) {
      k.add("Far", kutu(0.42, 0.2, 0.06, 0.04), T(s * 0.88, 0.85, cz + 0.985));
      k.add("Sinyal", kutu(0.08, 0.2, 0.06, 0.02), T(s * 1.14, 0.85, cz + 0.965));
      k.add(
        "Siyah",
        boru(
          [
            [s * (cW / 2 - 0.05), 2.5, cz + 0.6],
            [s * (cW / 2 + 0.22), 2.5, cz + 0.78],
          ],
          0.018,
          8,
          8,
        ),
      );
      k.add("Siyah", kutu(0.2, 0.55, 0.1, 0.04), T(s * (cW / 2 + 0.24), 2.2, cz + 0.8));
      k.add("Siyah", kutu(0.3, 0.1, 0.42, 0.03), T(s * 1.02, 0.42, cz + 0.2));
    }
    k.add("Siyah", kutu(cW, 0.3, 0.25, 0.08), T(0, 0.5, cz + 0.92));
    k.add("Plaka", kutu(0.52, 0.11, 0.02, 0.004), T(0, 0.5, cz + 1.055));
    k.add(
      "Govde",
      cek(
        [
          [-0.85, 0],
          [0.75, 0],
          [-0.1, 0.55],
          [-0.85, 0.62],
        ],
        1.9,
        0.08,
        null,
        3,
      ),
      T(0, 3.0, cz, 0, -PI / 2, 0),
    );
    for (const s of [-1, 1]) k.add("Siyah", kutu(0.1, 0.24, L - 0.4, 0.01), T(s * 0.42, 0.78, -0.1));
    k.ayna("Celik", sil(0.3, 0.3, 1.0, 28, 0.03), T(0.95, 0.62, 0.35, PI / 2, 0, 0));
    k.add("Krom", cubuk([1.05, 0.9, cz - 1.12], [1.05, 3.2, cz - 1.12], 0.06, 14));
    const yuk = (zc, ln, g) => {
      if (p.tip === "damper") {
        const o = [
          [-1.2, 0.0],
          [-1.2, 1.15],
          [-1.1, 1.15],
          [-1.02, 0.12],
          [1.02, 0.12],
          [1.1, 1.15],
          [1.2, 1.15],
          [1.2, 0.0],
        ];
        k.add("Kasa", cek(o, ln, 0.015), T(0, 0.98, zc));
        k.add("Kasa", kutu(2.4, 1.5, 0.08, 0.02), T(0, 1.72, zc + ln / 2));
        k.add("Kasa", kutu(2.4, 1.1, 0.07, 0.02), T(0, 1.5, zc - ln / 2, 0.12, 0, 0));
        for (let i = 0; i < 6; i++)
          k.ayna("Kasa", kutu(0.08, 1.1, 0.1, 0.02), T(1.24, 1.55, zc - ln / 2 + 0.3 + (i * (ln - 0.6)) / 5));
        const kum = new THREE.IcosahedronGeometry(1, 4);
        kum.scale(1.0, 0.45, ln / 2 - 0.15);
        k.add("Yuk", kum, T(0, 1.85, zc));
      } else {
        k.add("Kasa", kutu(2.5, 2.6, ln, 0.03), T(0, 2.35, zc));
        const m = Math.round(ln / 0.5);
        for (let i = 0; i <= m; i++)
          k.ayna(
            "Kasa",
            kutu(0.03, 2.5, 0.09, 0.012),
            T(1.262, 2.35, zc - ln / 2 + 0.08 + (i * (ln - 0.16)) / m),
          );
        for (const s of [-1, 1]) {
          k.add(
            "Celik",
            cubuk([s * 0.3, 1.15, zc - ln / 2 - 0.03], [s * 0.3, 3.55, zc - ln / 2 - 0.03], 0.02, 8),
          );
          k.add(
            "Celik",
            cubuk([s * 0.8, 1.15, zc - ln / 2 - 0.03], [s * 0.8, 3.55, zc - ln / 2 - 0.03], 0.02, 8),
          );
        }
        k.add("Siyah", kutu(2.4, 0.1, ln, 0.01), T(0, 1.0, zc));
      }
      for (const s of [-1, 1])
        k.add("Stop", kutu(0.34, 0.12, 0.04, 0.01), T(s * 0.95, 0.88, zc - ln / 2 - 0.05));
    };
    if (p.tip === "tir") {
      t2(hw, cz + 0.1);
      t2(hw, -L / 2 + 1.0, 1);
      t2(hw, -L / 2 + 2.15, 1);
      k.add("Celik", sil(0.5, 0.5, 0.09, 28, 0.01), T(0, 1.02, -L / 2 + 1.55));
      const dl = 12.6 * p.boy,
        zc = cz - 1.55 - dl / 2;
      yuk(zc, dl);
      for (const z of [0, 1.3, 2.6]) t2(hw, zc - dl / 2 + 1.2 + z, 1);
      k.ayna("Celik", kutu(0.12, 0.85, 0.12, 0.02), T(0.8, 0.55, zc + dl / 2 - 2.6));
      for (const s of [-1, 1]) k.add("Siyah", kutu(0.12, 0.3, dl - 0.4, 0.01), T(s * 0.45, 0.85, zc));
    } else {
      t2(hw, cz + 0.1);
      t2(hw, -L / 2 + 1.35, 1);
      const ln = L - 2.35;
      yuk(-L / 2 + ln / 2 + 0.05, ln);
    }
  }
  return {
    ...ORT,
    Govde: ["boya", p.govde],
    Kasa: [p.tip === "damper" ? "eskimetal" : "duz", p.kasa, "#6b4a34", { r: 0.5 }],
    Serit: ["duz", p.kasa],
    Yuk: ["kaya", "#a08a68", "#7d6a4e"],
  };
}
// ---- iki teker ----
function ikiteker(k, p) {
  const mot = p.tip === "motosiklet",
    r = mot ? 0.31 : 0.345,
    wb = mot ? 1.42 : 1.02,
    w = mot ? 0.15 : 0.032;
  const jt = (z) => k.eklem("Tekerlekler döner", T(0, r, z), [1, 0, 0], () => jt0(z), { sure: 1.6 }),
    jt0 = (z) => {
      k.add("Lastik", simit(r - w * 0.5, w * 0.5, k.n(48), k.n(14)), T(0, r, z, 0, PI / 2, 0));
      k.add("Jant", simit(r - w * 1.05, mot ? 0.014 : 0.009, k.n(48), 8), T(0, r, z, 0, PI / 2, 0));
      const n = mot ? 10 : 28;
      for (let i = 0; i < n; i++) {
        const a = (i / n) * 2 * PI,
          s = (i % 2 ? 1 : -1) * (mot ? 0.03 : 0.025);
        k.add(
          "Krom",
          cubuk(
            [s, r + Math.sin(a + 0.25) * 0.03, z + Math.cos(a + 0.25) * 0.03],
            [0, r + Math.sin(a) * (r - w), z + Math.cos(a) * (r - w)],
            mot ? 0.006 : 0.0012,
            mot ? 8 : 4,
          ),
        );
      }
      k.add("Celik", sil(0.03, 0.03, mot ? 0.16 : 0.08, 16, 0.005), T(0, r, z, 0, 0, PI / 2));
      if (mot) {
        k.ayna(
          "Celik",
          torna(
            [
              [0.07, 0],
              [0.13, 0],
              [0.13, 0.005],
              [0.07, 0.005],
            ],
            k.n(32),
          ),
          T(0.085, r, z, 0, 0, -PI / 2),
        );
      }
    };
  const zf = wb / 2,
    zb = -wb / 2;
  jt(zf);
  jt(zb, 1);
  if (!mot) {
    const bb = V(0, 0.28, -0.02 - 0.4 + 0.32),
      st = V(0, 0.8, -0.24),
      ht = V(0, 0.86, 0.3),
      hb = V(0, 0.72, 0.34),
      ax = V(0, r, zb),
      K = 0.0165;
    for (const [a, b, q] of [
      [bb, st, K],
      [st, ht, K],
      [bb, hb, K * 1.15],
      [ht, hb, K * 1.2],
    ])
      k.add("Govde", cubuk(a, b, q, 14));
    for (const s of [-1, 1]) {
      k.add("Govde", cubuk([s * 0.012, bb.y, bb.z], [s * 0.055, r, zb], 0.009, 10));
      k.add("Govde", cubuk([s * 0.012, st.y - 0.05, st.z], [s * 0.055, r, zb], 0.007, 10));
      k.add(
        "Govde",
        boru(
          [
            [s * 0.02, hb.y, hb.z],
            [s * 0.05, 0.64, 0.37],
            [s * 0.052, r, zf],
          ],
          0.011,
          16,
          10,
        ),
      );
    }
    k.add("Celik", cubuk(st, [0, 0.95, -0.28], 0.013, 12));
    const o = [
      [-0.14, -0.075],
      [0.03, -0.03],
      [0.14, -0.012],
      [0.14, 0.012],
      [0.03, 0.03],
      [-0.14, 0.075],
    ];
    k.add("Koltuk", cek(o, 0.045, 0.018, null, 3), T(0, 0.975, -0.26, -PI / 2, 0, PI / 2));
    k.add("Celik", cubuk(ht, [0, 0.95, 0.27], 0.013, 12));
    k.add(
      "Celik",
      boru(
        [
          [-0.21, 0.97, 0.3],
          [-0.1, 0.965, 0.33],
          [0, 0.955, 0.3],
          [0.1, 0.965, 0.33],
          [0.21, 0.97, 0.3],
        ],
        0.0125,
        30,
        10,
      ),
    );
    k.ayna("Lastik", cubuk([0.12, 0.966, 0.325], [0.215, 0.97, 0.298], 0.017, 12));
    k.eklem(
      "Tekerlekler döner",
      T(0, bb.y, bb.z),
      [1, 0, 0],
      () => {
        k.add(
          "Krom",
          torna(
            [
              [0.055, 0],
              [0.095, 0],
              [0.1, 0.002],
              [0.095, 0.004],
              [0.055, 0.004],
            ],
            k.n(44),
          ),
          T(0.05, bb.y, bb.z, 0, 0, -PI / 2),
        );
        k.add("Krom", sil(0.03, 0.03, 0.1, 14), T(0, bb.y, bb.z, 0, 0, PI / 2));
        for (const s of [-1, 1]) {
          k.add(
            "Celik",
            cubuk([s * 0.065, bb.y, bb.z], [s * 0.075, bb.y - s * 0.12, bb.z + s * 0.12], 0.009, 10),
          );
          k.add("Siyah", kutu(0.09, 0.02, 0.07, 0.006), T(s * 0.12, bb.y - s * 0.12, bb.z + s * 0.12));
        }
      },
      { sure: 1.6 },
    );
    for (const s of [-1, 1])
      k.add("Siyah", cubuk([0.052, bb.y + s * 0.095, bb.z], [0.052, r + s * 0.045, zb], 0.004, 6));
    k.add(
      "Krom",
      torna(
        [
          [0.02, 0],
          [0.045, 0],
          [0.045, 0.012],
          [0.02, 0.012],
        ],
        24,
      ),
      T(0.045, r, zb, 0, 0, -PI / 2),
    );
  } else {
    const K = 0.022;
    for (const s of [-1, 1]) {
      k.add("Krom", cubuk([s * 0.1, r, zf], [s * 0.1, 0.92, zf - 0.27], 0.024, 14));
      k.add(
        "Celik",
        boru(
          [
            [s * 0.09, 0.36, -0.08],
            [s * 0.1, 0.34, -0.35],
            [s * 0.1, r, zb],
          ],
          0.028,
          16,
          10,
        ),
      );
      k.add("Celik", cubuk([s * 0.12, 0.4, zb + 0.12], [s * 0.12, 0.7, zb + 0.22], 0.022, 12));
      k.add(
        "Siyah",
        boru(
          [
            [s * 0.06, 0.86, 0.36],
            [s * 0.13, 0.62, 0.22],
            [s * 0.13, 0.42, 0.05],
            [s * 0.13, 0.55, -0.3],
            [s * 0.09, 0.74, -0.55],
          ],
          K,
          30,
          10,
        ),
      );
    }
    const dep = (u, v) => {
      const z = mix(-0.12, 0.42, u),
        a = v * PI,
        q = Math.pow(Math.max(0, 1 - Math.pow(Math.abs(u * 2 - 1), 3)), 0.5),
        w = (0.06 + 0.1 * ss(0, 0.7, u)) * q,
        h = (0.11 + 0.06 * ss(0, 0.8, u)) * q;
      return [Math.cos(a) * w * 1.05, 0.78 + Math.sin(a) * h + (u - 0.5) * 0.05, z];
    };
    yuzey(k, k.n(28), k.n(22), dep, "Govde", { mer: [0, 0.75, 0.15] });
    k.add("Siyah", kutu(0.2, 0.02, 0.5, 0.01), T(0, 0.775, 0.15, -0.09, 0, 0));
    k.add("Krom", sil(0.03, 0.03, 0.015, 20, 0.003), T(0, 0.955, 0.2));
    const slo = cek(
      [
        [-0.62, 0.8],
        [-0.6, 0.87],
        [-0.38, 0.8],
        [-0.1, 0.795],
        [-0.08, 0.74],
        [-0.55, 0.735],
      ],
      0.24,
      0.03,
      null,
      3,
    );
    k.add("Koltuk", slo, T(0, 0, 0, 0, -PI / 2, 0));
    k.add("Siyah", kutu(0.24, 0.22, 0.34, 0.03), T(0, 0.4, 0.02));
    for (let i = 0; i < 8; i++) {
      k.add("Celik", kutu(0.22, 0.012, 0.17, 0.004), T(0, 0.52 + i * 0.022, 0.1 + i * 0.006, -0.3, 0, 0));
    }
    k.add("Celik", sil(0.1, 0.1, 0.28, 24, 0.015), T(0, 0.4, -0.12, 0, 0, PI / 2));
    k.add("Celik", sil(0.08, 0.08, 0.3, 24, 0.015), T(0, 0.38, 0.08, 0, 0, PI / 2));
    k.add(
      "Krom",
      boru(
        [
          [0.07, 0.6, 0.24],
          [0.12, 0.45, 0.34],
          [0.13, 0.27, 0.18],
          [0.15, 0.27, -0.2],
          [0.17, 0.33, -0.5],
        ],
        0.024,
        40,
        12,
      ),
    );
    k.add(
      "Krom",
      torna(
        [
          [0.02, 0],
          [0.045, 0.05],
          [0.05, 0.42],
          [0.035, 0.46],
          [0.025, 0.46],
        ],
        20,
      ),
      T(0.17, 0.32, -0.42, -PI / 2 - 0.12, 0, 0),
    );
    k.add(
      "Krom",
      torna(
        [
          [0, -0.1],
          [0.07, -0.08],
          [0.09, 0],
          [0.092, 0.02],
          [0.08, 0.02],
        ],
        k.n(28),
      ),
      T(0, 0.8, zf - 0.13, PI / 2, 0, 0),
    );
    k.add(
      "Far",
      torna(
        [
          [0, 0.025],
          [0.05, 0.02],
          [0.08, 0],
        ],
        k.n(28),
      ),
      T(0, 0.8, zf - 0.12, PI / 2, 0, 0),
    );
    k.add(
      "Celik",
      boru(
        [
          [-0.38, 0.98, 0.28],
          [-0.25, 1.02, 0.38],
          [-0.07, 0.95, 0.4],
          [0.07, 0.95, 0.4],
          [0.25, 1.02, 0.38],
          [0.38, 0.98, 0.28],
        ],
        0.0125,
        40,
        10,
      ),
    );
    k.ayna("Lastik", cubuk([0.26, 1.018, 0.375], [0.385, 0.98, 0.278], 0.019, 12));
    for (const s of [-1, 1]) {
      k.add("Krom", cubuk([s * 0.24, 1.02, 0.38], [s * 0.3, 1.16, 0.34], 0.006, 8));
      k.add("Krom", sil(0.055, 0.055, 0.018, 20, 0.006), T(s * 0.32, 1.19, 0.33, PI / 2, 0, 0));
      k.add("Sinyal", kure(0.024, 14, 10), T(s * 0.15, 0.8, zf - 0.15));
    }
    const cam = (z, a0, a1) =>
      yuzey(
        k,
        k.n(26),
        10,
        (u, v) => {
          const a = mix(a0, a1, u),
            b = v * 2 - 1;
          return [
            b * 0.095,
            r + Math.sin(a) * (r + 0.045 - 0.03 * b * b),
            z + Math.cos(a) * (r + 0.045 - 0.03 * b * b),
          ];
        },
        "Govde",
        { mer: [0, r, z] },
      );
    cam(zf, 0.35, 2.2);
    cam(zb, 0.9, 3.0);
    k.add("Stop", kutu(0.12, 0.05, 0.04, 0.015), T(0, 0.72, -0.93 + 0.16, 0.3, 0, 0));
    k.add("Plaka", kutu(0.18, 0.13, 0.006, 0.002), T(0, 0.58, -0.93 + 0.0, 0.35, 0, 0));
  }
  return { ...ORT, Govde: ["boya", p.govde] };
}
// ---- uçak ----
const govdeUcak = (k, L, R, zf, o = {}) => {
  const n = k.n(90, 40),
    m = k.n(40, 24);
  yuzey(
    k,
    n,
    m,
    (u, v) => {
      const s = 1 - Math.cos(u * PI);
      const t = s / 2,
        z = mix(-L / 2, L / 2, t),
        a = v * 2 * PI,
        rr = R * zf(t)[0],
        y = zf(t)[1];
      return [Math.sin(a) * rr * (o.gen || 1), y - Math.cos(a) * rr * (o.yuk || 1), z];
    },
    o.sinif || "Govde",
    { mer: [0, 0, 0] },
  );
};
function ucak(k, p) {
  if (p.tip === "yolcu") {
    const L = 36 * p.boy,
      R = 1.95;
    const pr = egri([
        [0, 0.05],
        [0.06, 0.3],
        [0.3, 1],
        [0.88, 1],
        [0.95, 0.8],
        [0.985, 0.42],
        [1, 0.02],
      ]),
      me = egri([
        [0, 0.95],
        [0.3, 0],
        [0.9, 0],
        [1, -0.42],
      ]);
    govdeUcak(k, L, R, (t) => [pr(t), me(t)], {
      sinif: (u, v, a, c) => {
        const z = (a[2] + c[2]) / 2,
          y = (a[1] + c[1]) / 2;
        const t = z / L + 0.5;
        if (t > 0.945 && t < 0.972 && y > 0.32 && y < 0.98) return "Cam";
        if (y < -0.75) return "Alt";
        return z < -L * 0.33 ? "Renk" : "Govde";
      },
    });
    const wz = -L * 0.0;
    for (let i = 0; i < Math.round(38 * p.boy); i++) {
      const z = -L * 0.25 + i * 0.62;
      if (z > L * 0.4) break;
      const y = 0.42,
        x = Math.sqrt(R * R - y * y) + 0.004;
      k.ayna(
        "Pencere",
        (() => {
          const g = kutu(0.02, 0.36, 0.24, 0.009, 2);
          return g;
        })(),
        T(x, y, z, 0, 0, 0.21),
      );
    }
    for (const z of [L * 0.41, -L * 0.29]) {
      k.ayna(
        "Cizgi",
        boru(
          [
            [1.905, -0.5, z - 0.4],
            [1.72, 0.98, z - 0.4],
            [1.72, 0.98, z + 0.4],
            [1.905, -0.5, z + 0.4],
          ].map((q) => {
            const a = Math.atan2(q[1], q[0]);
            return [Math.cos(a) * 1.953, Math.sin(a) * 1.953, q[2]];
          }),
          0.012,
          40,
          5,
          true,
        ),
      );
    }
    const sp = 16.5 * p.kan;
    kanat(k, "Govde", { c0: 6.4, c1: 1.6, b: sp, ok: 8.2, di: 1.5, t: 0.115, m: T(1.0, -1.05, 2.6), nu: 20 });
    k.ayna(
      "Renk",
      (() => {
        const g = cek(
          [
            [0, 0],
            [-1.45, 0],
            [-1.9, 1.7],
            [-1.3, 1.7],
          ],
          0.07,
          0.02,
        );
        return g;
      })(),
      T(1.0 + sp, 0.44, 2.6 - 8.2 + 0.55, 0, -PI / 2, -0.12),
    );
    kanat(k, "Govde", { c0: 3.6, c1: 1.3, b: 6.0, ok: 3.6, di: 0.55, t: 0.1, m: T(0.6, 0.55, -L / 2 + 4.2) });
    kanat(k, "Renk", { c0: 5.2, c1: 1.9, b: 6.2, ok: 4.6, t: 0.1, dik: true, m: T(0, 1.35, -L / 2 + 5.4) });
    for (const s of [-1, 1]) {
      k.it(T(s * 5.6, -2.05, 3.6), () => {
        const n = k.n(40);
        k.add(
          "Govde",
          torna(
            [
              [0.92, 1.75],
              [1.02, 1.9],
              [1.13, 1.8],
              [1.2, 1.0],
              [1.1, -0.6],
              [0.9, -1.4],
              [0.86, -1.4],
              [0.95, -0.5],
              [0.95, 1.4],
              [0.92, 1.75],
            ],
            n,
          ),
          T(0, 0, 0, PI / 2, 0, 0),
        );
        k.add(
          "Krom",
          torna(
            [
              [0.92, 1.72],
              [1.0, 1.9],
              [1.09, 1.86],
              [1.13, 1.72],
            ],
            n,
          ),
          T(0, 0, 0.012, PI / 2, 0, 0),
        );
        k.add(
          "Celik",
          torna(
            [
              [0.6, -1.0],
              [0.62, -1.7],
              [0.36, -2.3],
              [0.3, -2.3],
            ],
            n,
          ),
          T(0, 0, 0, PI / 2, 0, 0),
        );
        k.add(
          "Celik",
          torna(
            [
              [0, -2.8],
              [0.2, -2.3],
              [0.26, -1.6],
            ],
            24,
          ),
          T(0, 0, 0, PI / 2, 0, 0),
        );
        k.add("Siyah", new THREE.CircleGeometry(0.95, n), T(0, 0, 0.85));
        for (let i = 0; i < 22; i++) {
          const a = (i / 22) * 2 * PI;
          k.add(
            "Celik",
            kutu(0.15, 0.72, 0.02, 0.004),
            T(Math.cos(a + PI / 2) * 0.58, Math.sin(a + PI / 2) * 0.58, 1.05, 0, 0.6, a),
          );
        }
        k.add(
          "Celik",
          torna(
            [
              [0.26, 0],
              [0.2, 0.25],
              [0, 0.45],
            ],
            24,
          ),
          T(0, 0, 1.05, PI / 2, 0, 0),
        );
      });
      k.add(
        "Govde",
        cek(
          [
            [-1.8, 0],
            [1.9, 0],
            [2.9, 1.1],
            [-1.6, 1.1],
          ],
          0.22,
          0.08,
        ),
        T(s * 5.6, -1.0, 3.0, 0, -PI / 2, 0),
      );
    }
    if (p.tekerlek) {
      const ay = (x, z, h, r, w) => {
        k.add("Celik", cubuk([x, -1.2, z], [x, -h + r, z], 0.1, 14));
        k.add("Krom", cubuk([x, -1.9, z], [x, -h + r, z], 0.065, 14));
        for (const s of [-1, 1])
          k.it(T(x + s * w, -h + r, z, 0, s < 0 ? PI : 0, 0), () =>
            teker(k, { r, w: w * 1.1, j: 0.5, tur: "kamyon" }),
          );
      };
      ay(0, L * 0.36, 4.0, 0.42, 0.24);
      for (const s of [-1, 1]) {
        ay(s * 2.7, -0.9, 4.0, 0.55, 0.33);
        ay(s * 2.7, 0.55, 4.0, 0.55, 0.33);
      }
    }
    k.add("Stop", kure(0.1, 12, 8), T(0, 2.0, 0));
    return {
      ...ORT,
      Govde: ["duz", p.govde, 0, { r: 0.28, m: 0.1 }],
      Alt: ["duz", "#aeb4ba", 0, { r: 0.35 }],
      Renk: ["duz", p.renk, 0, { r: 0.3 }],
      Pencere: ["koyucam", "#141b26"],
      Cizgi: ["duz", "#7f868c"],
    };
  }
  if (p.tip === "savas") {
    const L = 15 * p.boy;
    const pr = egri([
        [0, 0.62],
        [0.12, 0.78],
        [0.35, 1],
        [0.62, 0.95],
        [0.78, 0.72],
        [0.92, 0.38],
        [1, 0.015],
      ]),
      me = egri([
        [0, 0.05],
        [0.5, 0],
        [1, -0.18],
      ]);
    yuzey(
      k,
      k.n(90, 40),
      k.n(40, 24),
      (u, v) => {
        const z = mix(-L / 2, L / 2, u),
          r = pr(u) * 0.95,
          a = v * 2 * PI,
          c = Math.cos(a),
          s = Math.sin(a),
          e = mix(0.62, 1, ss(0.6, 0.95, u));
        return [
          Math.sign(s) * Math.pow(Math.abs(s), e) * r * mix(1.35, 1, ss(0.45, 0.8, u)),
          me(u) - Math.sign(c) * Math.pow(Math.abs(c), e) * r * 0.82,
          z,
        ];
      },
      (u, v, a) => (a[2] > L / 2 - 1.4 ? "Koyu" : "Govde"),
    );
    yuzey(
      k,
      k.n(30),
      k.n(22),
      (u, v) => {
        const a = v * PI,
          q = Math.pow(Math.sin(u * PI), 0.62),
          z = mix(1.6, 5.0, u) * p.boy;
        return [Math.cos(a) * 0.46 * q, 0.42 + Math.sin(a) * 0.78 * q * (1 - 0.25 * u), z];
      },
      "Kanopi",
      { mer: [0, 0.3, 3.2] },
    );
    kanat(k, "Govde", { c0: 6.0, c1: 1.3, b: 4.1 * p.kan, ok: 4.0, t: 0.045, m: T(0.9, 0, 1.0) });
    kanat(k, "Govde", { c0: 2.6, c1: 1.0, b: 2.3, ok: 1.7, t: 0.045, m: T(1.0, 0.05, -L / 2 + 1.5) });
    for (const s of [-1, 1])
      kanat(k, "Govde", {
        c0: 2.9,
        c1: 1.1,
        b: 2.6,
        ok: 1.8,
        t: 0.05,
        dik: true,
        m: T(s * 0.95, 0.55, -L / 2 + 2.5, 0, 0, -s * 0.36),
      });
    for (const s of [-1, 1]) {
      k.add(
        "Govde",
        cek(
          [
            [0, -0.55],
            [0.62, -0.45],
            [0.62, 0.42],
            [0, 0.5],
          ].map((q) => [q[0], q[1]]),
          4.2,
          0.05,
        ),
        T(s > 0 ? 0.85 : -0.85, -0.15, 1.0, 0, s > 0 ? 0 : PI, 0),
      );
      k.add("Siyah", kutu(0.48, 0.76, 0.06, 0.03), T(s * 1.17, -0.17, 3.09));
      k.add(
        "Celik",
        torna(
          [
            [0.5, 0],
            [0.55, -0.2],
            [0.44, -1.1],
            [0.38, -1.1],
            [0.46, -0.2],
          ],
          k.n(32),
        ),
        T(s * 0.52, 0.05, -L / 2 + 0.15, PI / 2, 0, 0),
      );
      k.add("Alev", new THREE.CircleGeometry(0.44, 28), T(s * 0.52, 0.05, -L / 2 - 0.3, 0, PI, 0));
      for (let j = 0; j < 2; j++) {
        const x = s * (2.1 + j * 1.15);
        k.it(T(x, -0.34, 0.1 - j * 0.9), () => {
          k.add(
            "Fuze",
            torna(
              [
                [0, 1.6],
                [0.05, 1.45],
                [0.085, 1.2],
                [0.085, -1.3],
                [0, -1.3],
              ],
              18,
            ),
            T(0, 0, 0, PI / 2, 0, 0),
          );
          for (let q = 0; q < 4; q++)
            for (const z of [-1.1, 0.75])
              k.add(
                "Koyu",
                kutu(0.012, 0.17, 0.26, 0.003),
                T(
                  Math.sin((q * PI) / 2 + PI / 4) * 0.15,
                  Math.cos((q * PI) / 2 + PI / 4) * 0.15,
                  z,
                  0,
                  0,
                  -((q * PI) / 2 + PI / 4),
                ),
              );
        });
        k.add("Govde", kutu(0.06, 0.22, 1.1, 0.02), T(x, -0.15, 0.1 - j * 0.9));
      }
    }
    k.add("Celik", cubuk([0, -0.18, L / 2 - 0.05], [0, -0.18, L / 2 + 0.75], 0.02, 10));
    return {
      ...ORT,
      Govde: ["panel", p.govde, p.renk],
      Koyu: ["duz", "#3a4046", 0, { r: 0.5 }],
      Kanopi: ["koyucam", "#2b2414"],
      Alev: ["isik", "#ff8a3a", 0, { e: 1.4 }],
      Fuze: ["duz", "#e6e8ea", 0, { r: 0.35 }],
    };
  }
  // pervaneli
  const L = 8.2 * p.boy;
  const pr = egri([
      [0, 0.1],
      [0.3, 0.45],
      [0.58, 1],
      [0.8, 0.92],
      [0.93, 0.72],
      [1, 0.6],
    ]),
    me = egri([
      [0, 0.42],
      [0.55, 0.05],
      [1, -0.05],
    ]);
  yuzey(
    k,
    k.n(70, 36),
    k.n(36, 22),
    (u, v) => {
      const z = mix(-L / 2, L / 2 - 0.5, u),
        a = v * 2 * PI,
        c = Math.cos(a),
        s = Math.sin(a),
        r = pr(u) * 0.62;
      return [
        Math.sign(s) * Math.pow(Math.abs(s), 0.72) * r * 0.92,
        me(u) - Math.sign(c) * Math.pow(Math.abs(c), 0.72) * r,
        z,
      ];
    },
    (u, v, a) => (Math.abs(a[1] - 0.08) < 0.09 ? "Renk" : "Govde"),
  );
  yuzey(
    k,
    k.n(26),
    k.n(20),
    (u, v) => {
      const a = v * PI,
        q = Math.pow(Math.max(0, 1 - Math.pow(Math.abs(u * 2 - 1), 2.6)), 0.6),
        z = mix(-1.4, 1.7, u) * p.boy;
      return [Math.cos(a) * 0.54 * Math.pow(q, 0.4), 0.42 + Math.sin(a) * 0.62 * q, z];
    },
    (u, v) => ((v > 0.42 && v < 0.58) || Math.abs(u - 0.5) < 0.05 || v < 0.05 || v > 0.95 ? "Govde" : "Cam"),
    { mer: [0, 0.3, 0.1] },
  );
  kanat(k, "Govde", {
    c0: 1.6,
    c1: 1.15,
    b: 4.9 * p.kan,
    ok: 0.15,
    di: 0.12,
    t: 0.14,
    m: T(0, 1.04, 0.75),
    nu: 14,
  });
  k.ayna("Renk", kutu(0.7, 0.17, 1.2, 0.05), T(4.55 * p.kan, 1.14, 0.55));
  for (const s of [-1, 1]) k.add("Celik", cubuk([s * 0.5, -0.3, 0.6], [s * 2.5, 1.02, 0.65], 0.035, 10));
  kanat(k, "Govde", { c0: 1.1, c1: 0.7, b: 1.7, ok: 0.25, t: 0.1, m: T(0, 0.45, -L / 2 + 0.8) });
  kanat(k, "Renk", { c0: 1.5, c1: 0.7, b: 1.45, ok: 0.75, t: 0.1, dik: true, m: T(0, 0.45, -L / 2 + 1.1) });
  const zP = L / 2 - 0.42;
  k.add(
    "Krom",
    torna(
      [
        [0.17, 0],
        [0.16, 0.14],
        [0.09, 0.3],
        [0, 0.36],
      ],
      24,
    ),
    T(0, -0.05, zP, PI / 2, 0, 0),
  );
  k.eklem(
    "Pervane döner",
    T(0, -0.05, zP + 0.1),
    [0, 0, 1],
    () => {
      for (let i = 0; i < p.pal; i++) {
        const a = (i / p.pal) * 2 * PI;
        k.it(T(0, -0.05, zP + 0.1, 0, 0, a), () =>
          kanat(k, "Siyah", {
            c0: 0.2,
            c1: 0.12,
            b: 1.0,
            ok: 0,
            t: 0.13,
            m: T(0.05, 0, 0, -1.05, 0, 0),
            ayna: false,
            nu: 8,
            ns: 8,
          }),
        );
      }
    },
    { sure: 0.5 },
  );
  k.ayna("Siyah", kutu(0.2, 0.18, 0.05, 0.03), T(0.3, 0.12, L / 2 - 0.5));
  for (const s of [-1, 1]) {
    k.add("Celik", cubuk([s * 0.35, -0.5, 0.5], [s * 1.15, -1.05, 0.45], 0.04, 12));
    k.it(T(s * 1.2, -1.05, 0.45, 0, s < 0 ? PI : 0, 0), () =>
      teker(k, { r: 0.26, w: 0.15, j: 0.45, tur: "kamyon" }),
    );
  }
  k.add("Celik", cubuk([0, -0.45, 2.6 * p.boy], [0, -1.05, 2.75 * p.boy], 0.035, 10));
  k.it(T(0, -1.09, 2.75 * p.boy), () => teker(k, { r: 0.21, w: 0.12, j: 0.45, tur: "kamyon" }));
  return {
    ...ORT,
    Govde: ["duz", p.govde, 0, { r: 0.3 }],
    Renk: ["duz", p.renk, 0, { r: 0.3 }],
    Cam: ["cam", "#9fb4bd", 0, { o: 0.4 }],
  };
}
function helikopter(k, p) {
  const s = p.boy;
  const gx = egri([
      [0, 0.1],
      [0.12, 0.55],
      [0.35, 0.98],
      [0.6, 1],
      [0.82, 0.8],
      [0.95, 0.42],
      [1, 0.03],
    ]),
    gy = egri([
      [0, 0.12],
      [0.12, 0.65],
      [0.35, 1],
      [0.62, 1],
      [0.82, 0.8],
      [0.95, 0.45],
      [1, 0.04],
    ]),
    me = egri([
      [0, 0.35],
      [0.3, 0.05],
      [0.7, 0],
      [1, -0.32],
    ]);
  yuzey(
    k,
    k.n(80, 40),
    k.n(44, 26),
    (u, v) => {
      const z = mix(-1.9, 2.3, u) * s,
        a = v * 2 * PI,
        c = Math.cos(a),
        q = Math.sin(a);
      return [
        Math.sign(q) * Math.pow(Math.abs(q), 0.8) * gx(u) * 0.92,
        me(u) - Math.sign(c) * Math.pow(Math.abs(c), 0.8) * gy(u) * 0.95,
        z,
      ];
    },
    (u, v, a, c) => {
      const y = (a[1] + c[1]) / 2,
        x = Math.abs(a[0] + c[0]) / 2,
        z = (a[2] + c[2]) / 2 / s;
      if (z > 1.05 && y > -0.28 && y < 0.8 && x > 0.045) return "Cam";
      if (z > 1.55 && y < -0.28 && y > -0.62 && x > 0.1) return "Cam";
      if (z > -0.35 && z < 0.9 && y > 0.02 && y < 0.66 && x > 0.5 && Math.abs(z - 0.3) > 0.05) return "Cam";
      return y < -0.42 ? "Renk" : "Govde";
    },
  );
  yuzey(
    k,
    k.n(30),
    k.n(24),
    (u, v) => {
      const z = mix(-1.6, -6.2, u) * s,
        r = mix(0.42, 0.13, Math.pow(u, 0.7)),
        a = v * 2 * PI;
      return [Math.cos(a) * r * 0.85, 0.38 + u * 0.25 + Math.sin(a) * r, z];
    },
    (u) => (u > 0.62 && u < 0.74 ? "Renk" : "Govde"),
  );
  kanat(k, "Govde", { c0: 1.1, c1: 0.6, b: 1.35, ok: 0.95, t: 0.1, dik: true, m: T(0, 0.55, -5.75 * s) });
  kanat(k, "Renk", {
    c0: 0.8,
    c1: 0.4,
    b: 0.7,
    ok: 0.4,
    t: 0.1,
    dik: true,
    m: T(0, 0.5, -5.8 * s, PI * 0, 0, PI),
  });
  kanat(k, "Govde", { c0: 0.5, c1: 0.4, b: 0.95, ok: 0.1, t: 0.1, m: T(0, 0.55, -4.9 * s) });
  k.add(
    "Govde",
    (() => {
      const g = kure(1, k.n(28), k.n(18));
      g.scale(0.52, 0.34, 1.2);
      return g;
    })(),
    T(0, 1.0, -0.45 * s),
  );
  k.ayna("Siyah", sil(0.13, 0.13, 0.1, 20, 0.01), T(0.26, 1.02, 0.62 * s, PI / 2, 0, 0));
  k.ayna("Celik", sil(0.12, 0.14, 0.4, 20), T(0.36, 1.0, -1.45 * s, PI / 2, 0, 0));
  k.add("Celik", sil(0.07, 0.09, 0.55, 18), T(0, 1.5, -0.2 * s));
  k.add("Celik", sil(0.17, 0.17, 0.12, 24, 0.02), T(0, 1.74, -0.2 * s));
  k.add(
    "Celik",
    torna(
      [
        [0.1, 0],
        [0.25, 0.0],
        [0.25, 0.03],
        [0.1, 0.03],
      ],
      24,
    ),
    T(0, 1.5, -0.2 * s),
  );
  k.eklem(
    "Pervane döner",
    T(0, 1.75, -0.2 * s),
    [0, 1, 0],
    () => {
      for (let i = 0; i < p.pal; i++)
        k.it(T(0, 1.75, -0.2 * s, 0, (i / p.pal) * 2 * PI + 0.3, 0), () => {
          k.add("Celik", kutu(0.55, 0.05, 0.12, 0.015), T(0.35, 0, 0));
          yuzey(
            k,
            k.n(16),
            k.n(16),
            (u, v) => {
              const a = v * 2 * PI,
                x = mix(0.5, 5.1 * p.pervane, u);
              return [
                x,
                Math.sin(a) * 0.018 - 0.09 * u * u,
                Math.cos(a) * 0.15 + (Math.cos(a) > 0 ? 0.02 : 0),
              ];
            },
            (u) => (u > 0.94 ? "Uc" : "Siyah"),
          );
        });
    },
    { sure: 0.8 },
  );
  k.eklem(
    "Pervane döner",
    T(0.2, 0.98, -6.15 * s),
    [1, 0, 0],
    () =>
      k.it(T(0.2, 0.98, -6.15 * s, 0, 0, PI / 2), () => {
        for (let i = 0; i < 2 + (p.pal > 3 ? 2 : 0); i++)
          k.it(T(0, -0.06, 0, 0, (i * PI * 2) / (2 + (p.pal > 3 ? 2 : 0)), 0), () =>
            k.add("Siyah", kutu(0.9, 0.012, 0.11, 0.005), T(0.5, 0, 0, 0.25, 0, 0)),
          );
        k.add("Celik", sil(0.05, 0.05, 0.2, 16), T(0, 0, 0));
      }),
    { tur: 2 },
  );
  for (const q of [-1, 1]) {
    k.add(
      "Celik",
      boru(
        [
          [q * 1.0, -1.5, -1.7 * s],
          [q * 1.0, -1.5, 1.4 * s],
          [q * 1.0, -1.42, 1.75 * s],
          [q * 1.0, -1.22, 1.98 * s],
        ],
        0.04,
        40,
        12,
      ),
    );
    for (const z of [-0.75, 0.75])
      k.add(
        "Celik",
        boru(
          [
            [q * 0.45, -0.85, z * s],
            [q * 0.85, -1.05, z * s],
            [q * 1.0, -1.49, z * s],
          ],
          0.032,
          14,
          10,
        ),
      );
  }
  k.add(
    "Far",
    torna(
      [
        [0, 0.05],
        [0.09, 0.03],
        [0.11, 0],
      ],
      20,
    ),
    T(0, -0.93, 1.25 * s, PI * 0.75, 0, 0),
  );
  return {
    ...ORT,
    Govde: ["boya", p.govde],
    Renk: ["boya", p.renk],
    Uc: ["duz", "#e2b92f"],
    Cam: ["cam", "#6f8c99", 0, { o: 0.5 }],
  };
}
// ---- gemi ----
function tekneGov(k, L, B, D, o = {}) {
  const n = k.n(80, 40),
    m = k.n(24, 14);
  const yari = (z) => {
      const t = z / L + 0.5;
      const on = ss(1, 0.5, t);
      return (B / 2) * Math.pow(on, o.kes || 0.62) * mix(o.kic ?? 0.8, 1, ss(0, 0.35, t));
    },
    guv = (z) => {
      const t = z / L + 0.5;
      return D + (o.bas ?? 0.35) * D * Math.pow(ss(0.45, 1, t), 1.6) + (o.arka ?? 0.08) * D * ss(0.25, 0, t);
    },
    om = (z) => {
      const t = z / L + 0.5;
      return D * 0.95 * Math.pow(ss(0.68, 1, t), 2.2) + D * 0.35 * ss(0.18, 0, t);
    };
  yuzey(
    k,
    n,
    m * 2,
    (u, v) => {
      const s = v * 2 - 1,
        a = Math.abs(s),
        t = u,
        z = (t - 0.5) * L,
        w = yari(z),
        y0 = om(z),
        y1 = guv(z),
        e = mix(o.dol || 0.34, 0.95, ss(0.55, 1, t)),
        x = w * Math.pow(a, 1) * 0 + w * Math.pow(Math.sin((a * PI) / 2), e * 2);
      const y = mix(y0, y1, Math.pow(a, 1.9));
      const ileri = ((y - y0) / Math.max(0.01, y1 - y0)) * 0.06 * L * ss(0.8, 1, t);
      return [Math.sign(s) * x, y, z + ileri - 0.05 * L * ss(0.8, 1, t)];
    },
    (u, v, a, c) => {
      const y = (a[1] + c[1]) / 2,
        z = (a[2] + c[2]) / 2;
      return y < D * (o.su || 0.45) ? "Karina" : y > guv(z) - D * 0.1 ? "Serit" : "Govde";
    },
  );
  yuzey(
    k,
    1,
    m * 2,
    (u, v) => {
      const s = v * 2 - 1,
        a = Math.abs(s),
        z = -L / 2,
        w = yari(z);
      const x = Math.sign(s) * w * Math.pow(Math.sin((a * PI) / 2), (o.dol || 0.34) * 2),
        y = mix(om(z), guv(z), Math.pow(a, 1.9));
      return u ? [x, y, z] : [x, guv(z), z];
    },
    (u, v, a, c) => ((a[1] + c[1]) / 2 < D * 0.45 ? "Karina" : "Govde"),
    { mer: [0, D / 2, 0] },
  );
  const gy = (z) => guv(z) - (o.kup ?? 0.18) * D;
  yuzey(
    k,
    n,
    2,
    (u, v) => {
      const z = (u - 0.5) * L * 0.985;
      return [(v * 2 - 1) * yari(z) * 0.985, gy(z), z];
    },
    "Guverte",
    { ters: false, add: { y: 2 } },
  );
  return { yari, guv, gy };
}
const korkuluk = (k, f, h, n, ad = "Krom", r = 0.018) => {
  const P = [];
  for (let i = 0; i <= n; i++) P.push(f(i / n));
  for (const q of [h, h * 0.55])
    k.add(
      ad,
      boru(
        P.map((p) => [p[0], p[1] + q, p[2]]),
        r,
        n * 4,
        8,
      ),
    );
  for (const p of P) k.add(ad, cubuk(p, [p[0], p[1] + h, p[2]], r * 0.9, 8));
};
function gemi(k, p) {
  const s = p.boy;
  let g;
  if (p.tip === "yuk") {
    const L = 110 * s,
      B = 17,
      D = 9;
    g = tekneGov(k, L, B, D, { kes: 0.34, kic: 0.92, bas: 0.22, kup: 0.05, su: 0.5, dol: 0.16 });
    const y = g.gy(0),
      r = k.r,
      CR = ["K1", "K2", "K3", "K4", "K5"];
    const c = (x, yy, z) => {
      const m = CR[r.i(5)];
      k.add(m, kutu(2.4, 2.55, 11.8, 0.04, 1), T(x, yy + 1.3, z));
      for (let i = 0; i < 8; i++)
        for (const q of [-1, 1])
          k.add(m, kutu(0.06, 2.3, 0.35, 0), T(x + q * 1.21, yy + 1.3, z - 5.1 + i * 1.46));
      for (const q of [-1, 1]) k.add("Celik", kutu(0.05, 2.3, 0.05, 0), T(x + q * 0.4, yy + 1.3, z - 5.93));
    };
    for (let b = 0; b < Math.floor(5 * s + 0.4); b++) {
      const z = -L * 0.5 + 34 + b * 13;
      for (let i = 0; i < 6; i++) {
        const h = 1 + r.i(p.yuk);
        for (let q = 0; q < h; q++)
          if (Math.abs((i - 2.5) * 2.6) + 1.2 < g.yari(z + 6) - 0.2) c((i - 2.5) * 2.6, y + q * 2.62, z);
      }
    }
    const zb = -L * 0.5 + 14;
    for (let i = 0; i < 5; i++) {
      k.add("Ust", kutu(14.5 - i * 0.9, 2.8, 11 - i * 0.8, 0.15), T(0, y + 1.4 + i * 2.85, zb));
      for (let q = 0; q < 9; q++)
        k.add(
          "Pencere",
          kutu(0.75, 0.8, 0.08, 0.02),
          T((q - 4) * 1.4, y + 1.7 + i * 2.85, zb + 5.52 - i * 0.4),
        );
      for (const sd of [-1, 1])
        for (let q = 0; q < 5; q++)
          k.add(
            "Pencere",
            kutu(0.08, 0.8, 0.75, 0.02),
            T(sd * (7.27 - i * 0.45), y + 1.7 + i * 2.85, zb + (q - 2) * 1.7),
          );
    }
    const yk = y + 14.3;
    k.add("Ust", kutu(17, 2.6, 5.5, 0.15), T(0, yk + 1.3, zb + 1.5));
    k.add("Pencere", kutu(16.2, 1.1, 0.12, 0.03), T(0, yk + 1.6, zb + 4.24));
    k.add("Serit", sil(1.5, 1.7, 5, 28, 0.1), T(0, yk + 2, zb - 3.6));
    k.add("Siyah", sil(1.3, 1.3, 0.6, 24), T(0, yk + 4.6, zb - 3.6));
    k.add("Celik", cubuk([0, yk + 2.6, zb + 1], [0, yk + 9, zb + 1], 0.16, 12));
    k.add("Celik", kutu(3.6, 0.22, 0.3, 0.05), T(0, yk + 7, zb + 1));
    k.add("Celik", cubuk([0, g.gy(L * 0.42), L * 0.42], [0, g.gy(L * 0.42) + 8, L * 0.42], 0.2, 12));
    for (const q of [-1, 1])
      k.add(
        "Turuncu",
        (() => {
          const e = kure(1, 20, 12);
          e.scale(1.1, 1.1, 3);
          return e;
        })(),
        T(q * 7.9, y + 6, zb),
      );
    for (const q of [-1, 1])
      korkuluk(
        k,
        (t) => {
          const z = mix(-L * 0.48, L * 0.46, t);
          return [q * g.yari(z) * 0.97, g.guv(z), z];
        },
        1.1,
        30,
        "Celik",
        0.035,
      );
  } else if (p.tip === "yelkenli") {
    const L = 10.5 * s,
      B = 3.1,
      D = 1.35;
    g = tekneGov(k, L, B, D, { kes: 0.75, kic: 0.66, bas: 0.28, kup: 0.05, su: 0.42 });
    const y = g.gy(0);
    yuzey(
      k,
      k.n(24),
      k.n(20),
      (u, v) => {
        const a = v * PI,
          z = mix(-1.6, 2.6, u) * s,
          q = Math.pow(Math.max(0, 1 - Math.pow(Math.abs(u * 2 - 1), 4)), 0.4);
        return [
          Math.cos(a) * mix(0.95, 0.55, u) * q,
          y - 0.02 + Math.pow(Math.sin(a), 0.5) * 0.52 * q * (1 - 0.25 * u),
          z,
        ];
      },
      (u, v) =>
        (v < 0.24 || v > 0.76) && v > 0.08 && v < 0.92 && u > 0.15 && u < 0.82 && Math.abs(u - 0.5) > 0.03
          ? "Cam"
          : "Ust",
      { mer: [0, y - 0.3, 0] },
    );
    const H = 12 * s,
      zm = 0.9 * s;
    k.add("Celik", cubuk([0, y, zm], [0, y + H, zm], 0.075, 14, 0.05));
    k.add("Celik", cubuk([0, y + 1.3, zm], [0, y + 1.25, zm - 4.4 * s], 0.055, 12));
    const yel = (P0, P1, P2, o) =>
      yuzey(
        k,
        k.n(22),
        k.n(16),
        (u, v) => {
          const a = P0.map((q, i) => mix(q, P2[i], u)),
            b = P1.map((q, i) => mix(q, P2[i], Math.pow(u, 1.18))),
            t = v,
            x = mix(a[0], b[0], t) + o * Math.sin(t * PI) * (1 - u) * (0.35 + u);
          return [x, mix(a[1], b[1], t), mix(a[2], b[2], t)];
        },
        "Yelken",
        { uv: [6, 4] },
      );
    yel([0, y + 1.45, zm - 0.1], [0, y + 1.42, zm - 4.3 * s], [0, y + H - 0.2, zm - 0.1], 1.0);
    yel([0, g.guv(L * 0.46) + 0.15, L * 0.47], [0.5, y + 1.1, zm + 0.3], [0, y + H * 0.86, zm + 0.12], 0.95);
    k.add("Celik", cubuk([0, g.guv(L * 0.47), L * 0.485], [0, y + H * 0.88, zm + 0.05], 0.012, 6));
    k.add("Celik", cubuk([0, g.guv(-L * 0.48), -L * 0.49], [0, y + H, zm], 0.012, 6));
    for (const q of [-1, 1]) {
      k.add("Celik", cubuk([q * B * 0.47, g.guv(0.6), 0.6], [0, y + H * 0.96, zm], 0.01, 6));
      korkuluk(
        k,
        (t) => {
          const z = mix(-L * 0.48, L * 0.44, t);
          return [q * g.yari(z) * 0.95, g.guv(z) - 0.03, z];
        },
        0.55,
        9,
        "Krom",
        0.012,
      );
    }
    k.add("Krom", simit(0.42, 0.02, k.n(32), 8), T(0, y + 0.75, -3.0 * s, 0.25, 0, 0));
    for (let i = 0; i < 5; i++)
      k.add(
        "Krom",
        cubuk(
          [0, y + 0.75, -3.0 * s],
          [
            Math.cos(i * 1.257) * 0.42,
            y + 0.75 + Math.sin(i * 1.257) * 0.41,
            -3.0 * s - Math.sin(i * 1.257) * 0.1,
          ],
          0.009,
          6,
        ),
      );
    k.add(
      "Karina",
      cek(
        [
          [-0.9, 0],
          [0.8, 0],
          [0.45, -1.4],
          [-0.65, -1.4],
        ],
        0.16,
        0.05,
      ),
      T(0, 0.12, 0.1, 0, -PI / 2, 0),
    );
    k.add("Karina", kutu(0.08, 1.3, 0.42, 0.03), T(0, -0.1, -L * 0.44));
  } else if (p.tip === "savas") {
    const L = 95 * s,
      B = 13,
      D = 7;
    g = tekneGov(k, L, B, D, { kes: 0.5, kic: 0.86, bas: 0.38, kup: 0.0, su: 0.42, dol: 0.24 });
    const y = g.gy(0);
    const blk = (w, h, d, z, yy, e = 0.12) => {
      const P = [
        [-w / 2, 0],
        [w / 2, 0],
        [w / 2 - h * e * 1.6, h],
        [-w / 2 + h * e * 1.6, h],
      ];
      k.add("Govde", cek(P, d, 0.08), T(0, yy, z));
    };
    blk(12, 4, 26 * s, 4 * s, y);
    blk(9.5, 3.6, 12 * s, 9 * s, y + 4);
    k.add("Pencere", kutu(7.6, 0.9, 0.1, 0.02), T(0, y + 6.4, 15.03 * s));
    blk(9, 3.2, 11 * s, -10 * s, y + 4);
    blk(4, 7, 3.6, 6 * s, y + 7.4, 0.13);
    for (let i = 0; i < 3; i++)
      k.add("Celik", kutu(5.5 - i * 1.3, 0.18, 0.3, 0.03), T(0, y + 10 + i * 2, 6 * s));
    k.add("Celik", cubuk([0, y + 14, 6 * s], [0, y + 21, 6 * s], 0.12, 10));
    for (let i = 0; i < 4; i++)
      k.add(
        "Panel",
        kutu(1.9, 2.2, 0.12, 0.04),
        T(
          Math.sin((i * PI) / 2 + PI / 4) * 1.45,
          y + 12.6,
          6 * s + Math.cos((i * PI) / 2 + PI / 4) * 1.35,
          0,
          (i * PI) / 2 + PI / 4,
          0,
        ),
      );
    k.add("Siyah", sil(1.4, 1.7, 3, 24), T(0, y + 8.6, -9 * s));
    const kule = (z, yy, a) =>
      k.it(T(0, yy, z, 0, a, 0), () => {
        k.add("Govde", sil(2.2, 2.2, 0.4, 32, 0.05), T(0, 0.2, 0));
        k.add(
          "Govde",
          cek(
            [
              [-2.1, 0],
              [2.2, 0],
              [1.3, 2.1],
              [-1.6, 2.3],
            ],
            3.0,
            0.18,
            null,
            2,
          ),
          T(0, 0.4, 0, 0, -PI / 2, 0),
        );
        k.add("Celik", cubuk([0, 1.5, 1.6], [0, 1.9, 8.4], 0.17, 16, 0.13));
        k.add("Celik", cubuk([0, 1.5, 1.6], [0, 1.62, 3.6], 0.27, 16));
      });
    kule(27 * s, g.gy(27 * s), 0);
    if (p.yuk > 2) kule(-31 * s, y + 0.1, PI);
    for (let i = 0; i < 4; i++)
      for (let j = 0; j < 2; j++)
        k.add(
          "Panel",
          kutu(1.3, 0.12, 1.3, 0.03),
          T(-2.3 + i * 1.55, g.gy(19 * s) + 0.08, (18 + j * 1.6) * s),
        );
    k.add("Guverte", kutu(11, 0.06, 16 * s, 0.0), T(0, y + 0.06, -33 * s));
    k.add("Beyaz", simit(3.6, 0.14, k.n(48), 4), T(0, y + 0.1, -37 * s, PI / 2, 0, 0, [1, 1, 0.15]));
    for (const q of [-1, 1])
      korkuluk(
        k,
        (t) => {
          const z = mix(-L * 0.48, L * 0.46, t);
          return [q * g.yari(z) * 0.97, g.gy(z), z];
        },
        1.0,
        34,
        "Celik",
        0.03,
      );
    for (const q of [-1, 1])
      k.add(
        "Turuncu",
        (() => {
          const e = kure(1, 20, 12);
          e.scale(0.9, 0.8, 2.6);
          return e;
        })(),
        T(q * 6.1, y + 2.2, -2 * s),
      );
  } else {
    const L = 11 * s,
      B = 3.9,
      D = 1.75;
    g = tekneGov(k, L, B, D, { kes: 0.6, kic: 0.8, bas: 0.62, arka: 0.16, kup: 0.42, su: 0.42 });
    const y = g.gy(0),
      zc = -1.7 * s;
    k.add("Ust", kutu(2.0, 1.95, 2.3, 0.06), T(0, y + 0.98, zc));
    k.add("Serit", kutu(2.4, 0.1, 2.85, 0.04), T(0, y + 2.0, zc + 0.08));
    for (const x of [-0.58, 0, 0.58]) k.add("Cam", kutu(0.48, 0.62, 0.04, 0.015), T(x, y + 1.42, zc + 1.155));
    for (const q of [-1, 1])
      for (const z of [-0.5, 0.4])
        k.add("Cam", kutu(0.04, 0.58, 0.62, 0.015), T(q * 1.005, y + 1.42, zc + z));
    k.add("Guverte", kutu(0.75, 1.55, 0.05, 0.01), T(0, y + 0.82, zc - 1.16));
    k.add("Celik", cubuk([0, y + 2, zc - 0.3], [0, y + 5.2, zc - 0.45], 0.065, 12));
    k.add("Celik", cubuk([0, y + 2.6, zc - 0.4], [0, y + 3.7, zc - 3.2], 0.04, 10));
    k.add("Celik", cubuk([0, y, 2.2 * s], [0, y + 3.4, 2.1 * s], 0.06, 12));
    k.add("Celik", cubuk([0, y + 5.1, zc - 0.45], [0, y + 3.35, 2.1 * s], 0.008, 5));
    k.add("Celik", cubuk([0, y + 3.35, 2.1 * s], [0, g.guv(L * 0.47), L * 0.48], 0.008, 5));
    const kas = (x, z, a) =>
      k.it(T(x, y, z, 0, a, 0), () => {
        for (let i = 0; i < 4; i++)
          for (const q of [-1, 1])
            k.add("Guverte", kutu(0.75, 0.07, 0.02, 0), T(0, 0.06 + i * 0.095, q * 0.24));
        for (const q of [-1, 1]) k.add("Guverte", kutu(0.02, 0.36, 0.48, 0), T(q * 0.37, 0.2, 0));
      });
    kas(0.75, 0.9 * s, 0.2);
    kas(0.8, 1.7 * s, -0.1);
    kas(-0.8, 1.2 * s, 0.05);
    const r = k.r;
    for (let i = 0; i < 3; i++)
      k.add(
        "Ag",
        simit(0.42 - 0.05 * i, 0.09, k.n(26), 10),
        T(-0.75, y + 0.1 + i * 0.13, 2.6 * s, PI / 2, 0, r()),
      );
    k.add("Celik", sil(0.2, 0.2, 1.0, 20, 0.02), T(0, y + 0.5, 3.1 * s, 0, 0, PI / 2));
    for (const q of [-1, 1]) {
      k.add("Celik", kutu(0.08, 0.65, 0.3, 0.02), T(q * 0.55, y + 0.3, 3.1 * s));
      k.add("Turuncu", simit(0.27, 0.07, 26, 12), T(q * 1.03, y + 1.0, zc - 0.75, 0, PI / 2, 0));
      for (let i = 0; i < 4; i++) {
        const z = (-3.4 + i * 2.1) * s;
        k.add(
          "Lastik",
          simit(0.24, 0.085, 24, 12),
          T(q * (g.yari(z) + 0.02), g.guv(z) - 0.48, z, 0, PI / 2, 0),
        );
      }
      k.add(
        "Serit",
        boru(
          Array.from({ length: 22 }, (_, i) => {
            const z = mix(-L * 0.495, L * 0.47, i / 21);
            return [q * (g.yari(z) * 1.0), g.guv(z) + 0.02, z + 0.055 * L * 0];
          }),
          0.055,
          60,
          8,
        ),
      );
    }
    k.add(
      "Far",
      torna(
        [
          [0, 0.03],
          [0.08, 0.02],
          [0.1, 0],
        ],
        18,
      ),
      T(0, y + 2.3, zc + 1.2, PI / 2, 0, 0),
    );
  }
  return {
    ...ORT,
    Govde: [
      p.tip === "balikci" ? "eskimetal" : p.tip === "savas" ? "duz" : "duz",
      p.govde,
      "#7a4a30",
      { r: 0.45 },
    ],
    Karina: ["duz", p.karina, 0, { r: 0.6 }],
    Serit: ["duz", p.serit, 0, { r: 0.45 }],
    Ust: ["duz", "#efeeea", 0, { r: 0.45 }],
    Guverte: [
      p.tip === "yuk" || p.tip === "savas" ? "beton" : "parke",
      p.tip === "yuk" ? "#7a3b32" : p.tip === "savas" ? "#5b6165" : "#a97b4c",
      "#6e4a2a",
    ],
    Pencere: ["koyucam", "#131a22"],
    Cam: ["koyucam", "#18222b"],
    Turuncu: ["duz", "#e8641c", 0, { r: 0.5 }],
    Ag: ["kumas", "#3f7a72", "#2a4c48"],
    Yelken: ["kumas", "#f3efe4", "#ddd6c6", {}],
    Panel: ["duz", "#4a5157", 0, { r: 0.5 }],
    Beyaz: ["duz", "#f2f2ee"],
    K1: ["oluk", "#a83a2c"],
    K2: ["oluk", "#2c5b8a"],
    K3: ["oluk", "#d08a2c"],
    K4: ["oluk", "#3f7a55"],
    K5: ["oluk", "#8f9498"],
  };
}
// ---- tren ----
function ray(k, L) {
  for (const s of [-1, 1]) {
    k.add(
      "Ray",
      cek(
        [
          [-0.07, 0],
          [0.07, 0],
          [0.07, 0.02],
          [0.012, 0.05],
          [0.012, 0.12],
          [0.035, 0.13],
          [0.035, 0.17],
          [-0.035, 0.17],
          [-0.035, 0.13],
          [-0.012, 0.12],
          [-0.012, 0.05],
          [-0.07, 0.02],
        ],
        L,
      ),
      T(s * 0.75, 0.0, 0),
    );
  }
  for (let i = 0; i < L / 0.62; i++)
    k.add("Travers", kutu(2.5, 0.16, 0.25, 0.02), T(0, -0.08, -L / 2 + 0.3 + i * 0.62));
  k.add(
    "Balast",
    cek(
      [
        [-2.2, -0.32],
        [2.2, -0.32],
        [1.5, -0.09],
        [-1.5, -0.09],
      ],
      L,
    ),
    T(0, 0, 0),
  );
}
function tren(k, p) {
  const vag = p.vagon,
    trb = (z, r = 0.46) => {
      for (const s of [-1, 1])
        k.add(
          "Celik",
          torna(
            [
              [0, -0.06],
              [r + 0.035, -0.07],
              [r + 0.035, -0.045],
              [r, -0.04],
              [r - 0.01, 0.07],
              [r * 0.8, 0.07],
              [r * 0.76, 0.02],
              [r * 0.3, 0.03],
              [r * 0.25, 0.09],
              [0, 0.09],
            ],
            k.n(30),
          ),
          T(s * 0.78, 0.17 + r, z, 0, 0, (-s * PI) / 2),
        );
      k.add("Celik", cubuk([-0.75, 0.17 + r, z], [0.75, 0.17 + r, z], 0.07, 12));
    },
    boji = (z) => {
      for (const q of [-1.1, 1.1]) trb(z + q);
      for (const s of [-1, 1])
        k.add(
          "Siyah",
          cek(
            [
              [-1.6, 0.5],
              [1.6, 0.5],
              [1.4, 0.85],
              [0.5, 0.72],
              [-0.5, 0.72],
              [-1.4, 0.85],
            ],
            0.14,
            0.03,
          ),
          T(s * 1.0, 0.05, z, 0, -PI / 2, 0),
        );
    };
  if (p.tip === "buharli") {
    const R = 0.95,
      y = 2.35,
      L = 9 * p.boy;
    ray(k, L + 7 + vag * 0);
    k.add(
      "Govde",
      torna(
        [
          [0, -3.1],
          [R, -3.1],
          [R, 2.6],
          [R + 0.04, 2.62],
          [R + 0.04, 3.9],
          [R - 0.02, 3.98],
          [0, 4.0],
        ],
        k.n(48),
      ),
      T(0, y, 0, PI / 2, 0, 0),
    );
    for (let i = 0; i < 6; i++) k.add("Pirinc", simit(R + 0.01, 0.022, k.n(44), 8), T(0, y, -2.6 + i * 1.02));
    k.add(
      "Siyah",
      torna(
        [
          [0, 0.08],
          [0.35, 0.07],
          [0.78, 0.02],
          [0.8, 0],
        ],
        k.n(36),
      ),
      T(0, y, 4.0, PI / 2, 0, 0),
    );
    k.add(
      "Pirinc",
      torna(
        [
          [0, 0.14],
          [0.07, 0.12],
          [0.09, 0.05],
        ],
        20,
      ),
      T(0, y, 4.0, PI / 2, 0, 0),
    );
    k.add(
      "Siyah",
      torna(
        [
          [0.3, 0],
          [0.26, 0.15],
          [0.24, 0.75],
          [0.36, 0.95],
          [0.4, 1.05],
          [0.34, 1.05],
          [0.22, 0.8],
        ],
        k.n(30),
      ),
      T(0, y + R - 0.05, 3.2),
    );
    for (const [z, h, a] of [
      [1.6, 0.55, "Pirinc"],
      [-0.1, 0.6, "Govde"],
      [-1.6, 0.45, "Pirinc"],
    ])
      k.add(
        a,
        torna(
          [
            [0.36, 0],
            [0.32, 0.1],
            [0.31, h - 0.2],
            [0.2, h - 0.03],
            [0, h],
          ],
          k.n(28),
        ),
        T(0, y + R - 0.05, z),
      );
    const zk = -3.9;
    for (const s of [-1, 1]) {
      k.add(
        "Govde",
        cek(
          [
            [-1, 1.55],
            [0.85, 1.55],
            [0.85, 2.3],
            [0.55, 2.3],
            [0.55, 3.2],
            [-0.55, 3.2],
            [-0.55, 2.45],
            [-0.75, 2.45],
            [-0.75, 3.55],
            [0.85, 3.55],
            [0.85, 3.6],
            [-1, 3.6],
          ],
          0.06,
        ),
        T(s * 1.35, 0, zk, 0, -PI / 2, 0),
      );
    }
    k.add("Govde", kutu(2.7, 2.05, 0.06, 0), T(0, 2.58, zk + 0.85));
    for (const s of [-1, 1]) k.add("Cam", kutu(0.42, 0.6, 0.08, 0.02), T(s * 0.95, 3.1, zk + 0.86));
    k.add("Siyah", yayTavan(3.0, 2.3), T(0, 3.6, zk - 0.05));
    k.add("Kirmizi", kutu(2.6, 0.12, 8.6, 0.02), T(0, 1.52, -0.4));
    k.add("Kirmizi", kutu(2.5, 0.5, 0.18, 0.03), T(0, 1.2, 4.35));
    for (const s of [-1, 1])
      k.add(
        "Celik",
        torna(
          [
            [0, 0.35],
            [0.2, 0.35],
            [0.22, 0.3],
            [0.09, 0.25],
            [0.09, 0],
          ],
          20,
        ),
        T(s * 0.85, 1.2, 4.45, PI / 2, 0, 0),
      );
    for (const z of [-2.4, -0.6, 1.2]) {
      for (const s of [-1, 1])
        k.it(T(s * 0.78, 0.95, z, 0, s > 0 ? 0 : PI, 0), () => {
          const r = 0.78;
          k.add("Celik", simit(r - 0.03, 0.05, k.n(44), 10), T(0, 0, 0, 0, PI / 2, 0));
          k.add(
            "Celik",
            torna(
              [
                [r - 0.05, -0.07],
                [r + 0.05, -0.075],
                [r + 0.05, -0.05],
              ],
              k.n(44),
            ),
            T(0, 0, 0, 0, 0, -PI / 2),
          );
          for (let i = 0; i < 14; i++) {
            const a = (i / 14) * 2 * PI;
            k.add(
              "Kirmizi",
              cubuk(
                [0, Math.cos(a) * 0.12, Math.sin(a) * 0.12],
                [0, Math.cos(a) * (r - 0.06), Math.sin(a) * (r - 0.06)],
                0.028,
                8,
              ),
            );
          }
          k.add("Kirmizi", sil(0.15, 0.15, 0.16, 20, 0.02), T(0, 0, 0, 0, 0, PI / 2));
          k.add(
            "Kirmizi",
            cek(
              [
                [-0.4, 0.5],
                [0.4, 0.5],
                [0.25, 0.68],
                [-0.25, 0.68],
              ],
              0.06,
              0.01,
            ),
            T(0, 0, 0, PI, -PI / 2, 0),
          );
        });
    }
    for (const s of [-1, 1]) {
      k.add("Krom", kutu(0.05, 0.11, 3.9, 0.02), T(s * 1.0, 0.72, -0.6));
      k.add("Krom", cubuk([s * 1.08, 0.78, -0.5], [s * 1.08, 0.92, 2.6], 0.045, 10));
      k.add("Govde", sil(0.34, 0.34, 1.2, 28, 0.04), T(s * 1.1, 0.92, 3.0, PI / 2, 0, 0));
      k.add("Krom", cubuk([s * 1.1, 0.92, 2.4], [s * 1.1, 0.92, 1.5], 0.035, 10));
      k.add(
        "Pirinc",
        boru(
          [
            [s * 0.93, y + 0.35, -3.0],
            [s * 0.95, y + 0.38, 0],
            [s * 0.93, y + 0.35, 3.6],
          ],
          0.022,
          30,
          8,
        ),
      );
    }
    trb(2.75, 0.38);
    trb(3.65, 0.38);
    k.add(
      "Kirmizi",
      cek(
        [
          [-1.2, 0.25],
          [1.2, 0.25],
          [0.35, 1.0],
          [-0.35, 1.0],
        ],
        0.08,
        0.02,
      ),
      T(0, 0.0, 4.75, -0.45, 0, 0),
    );
    k.add(
      "Far",
      torna(
        [
          [0, 0.04],
          [0.14, 0.02],
          [0.18, 0],
        ],
        24,
      ),
      T(0, y + R + 0.22, 3.98, PI / 2, 0, 0),
    );
    k.add(
      "Pirinc",
      torna(
        [
          [0.14, -0.35],
          [0.2, -0.3],
          [0.2, 0],
          [0.18, 0],
        ],
        24,
      ),
      T(0, y + R + 0.22, 3.97, PI / 2, 0, 0),
    );
    const zt = -7.4;
    k.add("Govde", kutu(2.6, 1.5, 4.2, 0.05), T(0, 2.15, zt));
    k.add(
      "Komur",
      (() => {
        const g = new THREE.IcosahedronGeometry(1, 5);
        const q = g.attributes.position;
        for (let i = 0; i < q.count; i++) {
          const a = 1 + 0.06 * Math.sin(q.getX(i) * 31 + q.getY(i) * 17) * Math.sin(q.getZ(i) * 27);
          q.setXYZ(i, q.getX(i) * a, q.getY(i) * a, q.getZ(i) * a);
        }
        g.scale(1.15, 0.55, 1.95);
        g.computeVertexNormals();
        return g;
      })(),
      T(0, 2.85, zt),
    );
    boji(zt);
  } else {
    const hiz = p.tip === "hizli",
      W = 2.9,
      H = hiz ? 3.55 : 3.9,
      Lk = (hiz ? 20 : 15) * p.boy;
    const top = Lk * (1 + vag) + vag * 0.8 + 4;
    ray(k, top);
    const z0 = top / 2 - 2;
    const kes = (v) => {
      const a = v * 2 * PI,
        c = Math.cos(a),
        s = Math.sin(a),
        e = hiz ? 0.42 : 0.28;
      return [Math.sign(s) * Math.pow(Math.abs(s), e), -Math.sign(c) * Math.pow(Math.abs(c), e)];
    };
    for (let q = 0; q <= vag; q++) {
      const zc = z0 - Lk / 2 - q * (Lk + 0.8),
        bas = q === 0,
        son = q === vag && hiz && vag > 0;
      const u2 = (u) => u;
      yuzey(
        k,
        k.n(bas || son ? 90 : 24, 20),
        k.n(48, 30),
        (u, v) => {
          let z = (u - 0.5) * Lk;
          const [a, b] = kes(v);
          let bz = bas ? (z - (Lk / 2 - (hiz ? 7.5 : 1.6))) / (hiz ? 7.5 : 1.6) : -1;
          if (son) bz = Math.max(bz, (-z - (Lk / 2 - 7.5)) / 7.5);
          bz = cl(bz);
          const e = hiz ? Math.sqrt(1 - Math.pow(bz, 2.1)) : 1 - 0.1 * bz * bz,
            w = hiz ? mix(0.42, 1, Math.pow(e, 0.8)) * (bz >= 0.999 ? 0 : 1) : e,
            yT = hiz ? mix(1.25, H, Math.pow(e, 0.95)) : H - 0.25 * bz * bz,
            yb = hiz ? 0.55 + 0.12 * bz : 0.85;
          const f = bz >= 0.9995 ? 0.0 : 1;
          return [
            ((a * W) / 2) * (hiz ? w : w) * (f || 0.05),
            mix(yb, yT, (b * (f || 0.05) + 1) / 2),
            zc + z,
          ];
        },
        (u, v, a, c) => {
          const y = (a[1] + c[1]) / 2,
            z = (a[2] + c[2]) / 2 - zc,
            x = Math.abs(a[0] + c[0]) / 2;
          if (hiz) {
            const bz = bas ? (z - (Lk / 2 - 7.5)) / 7.5 : son ? (-z - (Lk / 2 - 7.5)) / 7.5 : -1;
            if (bz > 0.36 && bz < 0.62 && y > 1.9 && x < W * 0.36) return "Cam";
            if (bz > 0.86 && y < 1.25 && y > 1.0 && x > 0.35) return "Far";
            if (y > 1.95 && y < 2.75 && bz < 0.12)
              return Math.abs(((z + 50) % 2.1) - 1.05) < 0.78 ? "Cam" : "Serit";
            if (y < 1.05) return "Alt";
            return y < 1.35 ? "Serit" : "Govde";
          }
          if (y > 2.35 && y < 3.1 && z > Lk / 2 - 2.1 && z < Lk / 2 - 1.0 && x > W * 0.4) return "Cam";
          if (y < 1.3) return "Alt";
          return y > 1.9 && y < 2.2 ? "Serit" : "Govde";
        },
      );
      if (!hiz) {
        for (const zz of [Lk / 2 + 0.001, -Lk / 2 - 0.001])
          k.add(
            "Govde",
            kutu(W * 0.985, H - 0.95, 0.05, 0.02),
            T(0, (H + 0.85) / 2, zc + zz * (zz > 0 ? 0.998 : 1)),
          );
        if (bas) {
          for (const s of [-1, 1]) {
            k.add("Cam", kutu(1.05, 0.75, 0.05, 0.03), T(s * 0.66, 2.95, zc + Lk / 2 + 0.02));
            k.add(
              "Far",
              torna(
                [
                  [0, 0.04],
                  [0.13, 0.02],
                  [0.17, 0],
                ],
                22,
              ),
              T(s * 0.95, 1.55, zc + Lk / 2 + 0.03, PI / 2, 0, 0),
            );
          }
          k.add(
            "Far",
            torna(
              [
                [0, 0.04],
                [0.12, 0.02],
                [0.15, 0],
              ],
              22,
            ),
            T(0, H - 0.32, zc + Lk / 2 + 0.02, PI / 2, 0, 0),
          );
          k.add("Serit", kutu(W * 0.99, 0.32, 0.07, 0.01), T(0, 2.05, zc + Lk / 2 + 0.012));
          for (let i = 0; i < 4; i++)
            k.ayna("Siyah", kutu(0.03, 0.9, 1.7, 0.01), T(W / 2 + 0.004, 2.75, zc - Lk / 2 + 2.4 + i * 2.3));
          for (let i = 0; i < 3; i++)
            k.add("Siyah", sil(0.62, 0.62, 0.12, 30, 0.02), T(0, H + 0.03, zc - Lk / 2 + 2.5 + i * 2));
          k.add("Siyah", kutu(0.5, 0.35, 0.9, 0.05), T(0, H + 0.12, zc + 1.5));
        } else
          for (let i = 0; i < Math.floor(Lk / 1.6) - 1; i++)
            k.ayna("Cam", kutu(0.03, 0.85, 1.1, 0.02), T(W / 2 + 0.002, 2.62, zc - Lk / 2 + 1.6 + i * 1.6));
      }
      if (hiz && (bas || q === vag)) {
        const zp = zc - 1;
        k.add(
          "Celik",
          boru(
            [
              [0, H, zp - 1],
              [0, H + 0.7, zp + 0.4],
              [0, H + 1.25, zp - 0.8],
            ],
            0.05,
            20,
            8,
          ),
        );
        k.add("Celik", kutu(1.7, 0.06, 0.3, 0.02), T(0, H + 1.28, zp - 0.8));
      }
      boji(zc + Lk * 0.32);
      boji(zc - Lk * 0.32);
      k.add("Siyah", kutu(2.2, 0.35, Lk * 0.4, 0.05), T(0, 0.68, zc));
      if (q) k.add("Siyah", kutu(1.4, 2.2, 0.85, 0.05), T(0, 2.1, zc + Lk / 2 + 0.4));
    }
  }
  return {
    ...ORT,
    Govde: ["boya", p.govde],
    Serit: ["boya", p.serit],
    Alt: ["duz", "#3a3f44"],
    Kirmizi: ["duz", "#a3271f", 0, { r: 0.4 }],
    Pirinc: ["krom", "#c99a3f"],
    Komur: ["kaya", "#1c1c1e", "#0d0d0e"],
    Ray: ["celik", "#7c7772"],
    Travers: ["ahsap", "#6b5238", "#4a3725"],
    Balast: ["kaya", "#8d887f", "#6d6961"],
  };
}
const yayTavan = (W, D) => {
  const P = [];
  for (let i = 0; i <= 16; i++) {
    const t = (i / 16) * 2 - 1;
    P.push([(t * W) / 2, 0.28 * (1 - t * t)]);
  }
  for (let i = 16; i >= 0; i--) {
    const t = (i / 16) * 2 - 1;
    P.push([((t * W) / 2) * 0.99, 0.28 * (1 - t * t) - 0.06]);
  }
  return cek(P, D);
};
// ---- tank ----
function tank(k, p) {
  const L = 6.9,
    W = 3.5,
    th = 0.62;
  const yan = [
    [-3.4, 0.95],
    [-3.15, 0.5],
    [2.5, 0.5],
    [3.5, 1.05],
    [2.35, 1.45],
    [-3.45, 1.52],
  ];
  k.add("Govde", cek(yan, W - 2 * th - 0.08, 0.05), T(0, 0, 0, 0, -PI / 2, 0));
  k.add(
    "Govde",
    cek(
      [
        [-3.5, 1.12],
        [2.9, 1.12],
        [3.45, 1.2],
        [2.35, 1.55],
        [-3.5, 1.58],
      ],
      W,
      0.05,
    ),
    T(0, 0, 0, 0, -PI / 2, 0),
  );
  const tekR = 0.33,
    ys = 0.42,
    zs = [-2.35, -1.6, -0.85, -0.1, 0.65, 1.4, 2.1];
  for (const s of [-1, 1]) {
    const xt = s * (W / 2 - th / 2);
    for (const z of zs)
      k.it(T(xt, ys, z, 0, s > 0 ? 0 : PI, 0), () => {
        k.add(
          "Lastik",
          torna(
            [
              [tekR * 0.82, -0.24],
              [tekR, -0.23],
              [tekR, 0.23],
              [tekR * 0.82, 0.24],
            ],
            k.n(30),
          ),
          T(0, 0, 0, 0, 0, -PI / 2),
        );
        k.add(
          "Govde",
          torna(
            [
              [tekR * 0.82, 0.22],
              [tekR * 0.72, 0.14],
              [tekR * 0.35, 0.12],
              [tekR * 0.3, 0.22],
              [0.05, 0.24],
              [0, 0.24],
            ],
            k.n(26),
          ),
          T(0, 0, 0, 0, 0, -PI / 2),
        );
        for (let i = 0; i < 8; i++)
          k.add(
            "Celik",
            sil(0.022, 0.022, 0.03, 6),
            T(0.14, Math.cos((i * PI) / 4) * tekR * 0.55, Math.sin((i * PI) / 4) * tekR * 0.55, 0, 0, PI / 2),
          );
      });
    for (const [z, y, r] of [
      [3.02, 0.86, 0.31],
      [-3.05, 0.82, 0.34],
    ]) {
      k.add("Govde", sil(r, r, 0.42, k.n(28), 0.03), T(xt, y, z, 0, 0, PI / 2));
      for (let i = 0; i < 11; i++) {
        const a = (i / 11) * 2 * PI;
        k.add(
          "Celik",
          kutu(0.44, 0.07, 0.06, 0.01),
          T(xt, y + Math.cos(a) * (r + 0.01), z + Math.sin(a) * (r + 0.01), a, 0, 0),
        );
      }
    }
    const yol = [];
    const ek = (z, y) => yol.push([z, y]);
    for (let i = 0; i <= 20; i++) ek(mix(2.1, -2.35, i / 20), ys - tekR - 0.045);
    for (let i = 0; i <= 10; i++) {
      const a = -PI / 2 - (i / 10) * PI * 0.95;
      ek(-3.05 + Math.cos(a) * 0.4, 0.82 + Math.sin(a) * 0.4);
    }
    for (let i = 1; i < 20; i++)
      ek(mix(-3.05, 3.02, i / 20), 1.215 - 0.03 * Math.sin((i / 20) * PI * 4) ** 2);
    for (let i = 0; i <= 10; i++) {
      const a = (PI / 2) * 0.97 - (i / 10) * PI * 0.9;
      ek(3.02 + Math.cos(a) * 0.37, 0.86 + Math.sin(a) * 0.37);
    }
    const c = new THREE.CatmullRomCurve3(
        yol.map((q) => V(0, q[1], q[0])),
        true,
      ),
      n = 96;
    for (let i = 0; i < n; i++) {
      const q = c.getPointAt(i / n),
        t = c.getTangentAt(i / n),
        a = Math.atan2(-t.y, t.z);
      k.it(T(xt, q.y, q.z, a, 0, 0), () => {
        k.add("Palet", kutu(0.56, 0.045, 0.155, 0.012, 1));
        k.add("Lastik", kutu(0.2, 0.035, 0.11, 0.01, 1), T(-0.14, (a > -1.5 && 0) || -0.03, 0));
        k.add("Lastik", kutu(0.2, 0.035, 0.11, 0.01, 1), T(0.14, -0.03, 0));
        k.add("Palet", kutu(0.06, 0.08, 0.07, 0.01, 1), T(0, 0.05, 0));
      });
    }
    for (let i = 0; i < 7; i++)
      k.add("Govde", kutu(0.045, 0.55, 0.84, 0.015), T(s * (W / 2 + 0.03), 1.0, -2.85 + i * 0.89));
  }
  k.eklem(
    "Kule döner",
    T(0, 1.56, -0.25),
    [0, 1, 0],
    () =>
      k.it(T(0, 1.56, -0.25, 0, (p.kule * PI) / 180, 0), () => {
        k.add("Govde", sil(1.12, 1.12, 0.12, k.n(40), 0.02), T(0, 0.02, 0));
        const tb = [
          [-1.35, -1.75],
          [1.35, -1.75],
          [1.52, 0.35],
          [0.75, 1.55],
          [-0.75, 1.55],
          [-1.52, 0.35],
        ];
        const Q = (h, o) => tb.map((q) => [q[0] * o, h, q[1] * o]);
        const A = Q(0.08, 0.92),
          B = Q(0.34, 1.0),
          C = Q(0.74, 0.82);
        const g = new THREE.BufferGeometry(),
          P = [];
        const f = (a, b, c, d) => P.push(...a, ...b, ...c, ...a, ...c, ...d);
        for (let i = 0; i < 6; i++) {
          const j = (i + 1) % 6;
          f(A[j], A[i], B[i], B[j]);
          f(B[j], B[i], C[i], C[j]);
        }
        for (let i = 1; i < 5; i++) {
          P.push(...C[0], ...C[i + 1], ...C[i]);
          P.push(...A[0], ...A[i], ...A[i + 1]);
        }
        g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3));
        k.add("Govde", kirik(g, 0.8));
        k.add(
          "Govde",
          cek(
            [
              [-0.28, -0.24],
              [0.3, -0.2],
              [0.3, 0.2],
              [-0.28, 0.24],
            ],
            1.1,
            0.05,
          ),
          T(0, 0.42, 1.45, 0, -PI / 2, 0),
        );
        const e = (p.yuks * PI) / 180;
        k.it(T(0, 0.42, 1.5, -e, 0, 0), () => {
          const l = 5.2 * p.namlu;
          k.add(
            "Govde",
            torna(
              [
                [0, 0],
                [0.16, 0],
                [0.15, l * 0.28],
                [0.115, l * 0.29],
                [0.112, l * 0.52],
                [0.175, l * 0.53],
                [0.175, l * 0.66],
                [0.108, l * 0.67],
                [0.095, l * 0.95],
                [0.115, l * 0.955],
                [0.115, l],
                [0.062, l],
                [0.062, l * 0.9],
                [0, l * 0.9],
              ],
              k.n(28),
            ),
            T(0, 0, 0, PI / 2, 0, 0),
          );
        });
        k.add(
          "Govde",
          torna(
            [
              [0.36, 0],
              [0.36, 0.14],
              [0.31, 0.2],
              [0, 0.22],
            ],
            k.n(30),
          ),
          T(0.55, 0.74, -0.35),
        );
        k.add(
          "Govde",
          torna(
            [
              [0.3, 0],
              [0.3, 0.05],
              [0, 0.07],
            ],
            k.n(28),
          ),
          T(-0.55, 0.74, -0.25),
        );
        for (let i = 0; i < 7; i++) {
          const a = (i / 7) * 2 * PI;
          k.add(
            "Cam",
            kutu(0.15, 0.07, 0.05, 0.01),
            T(0.55 + Math.cos(a) * 0.36, 0.84, -0.35 + Math.sin(a) * 0.36, 0, -a + PI / 2, 0),
          );
        }
        k.it(T(0.55, 1.12, -0.05), () => {
          k.add("Siyah", kutu(0.09, 0.12, 0.45, 0.015));
          k.add("Siyah", cubuk([0, 0.01, 0.2], [0, 0.01, 1.05], 0.018, 10));
          k.add("Siyah", kutu(0.12, 0.14, 0.18, 0.01), T(0.12, -0.03, 0.02));
          k.add("Celik", cubuk([0, -0.05, -0.05], [0, -0.22, -0.05], 0.025, 8));
        });
        for (const s of [-1, 1])
          for (let i = 0; i < 4; i++)
            k.add(
              "Siyah",
              torna(
                [
                  [0, 0],
                  [0.045, 0],
                  [0.045, 0.24],
                  [0.038, 0.25],
                  [0, 0.25],
                ],
                14,
              ),
              T(s * (1.42 - i * 0.06), 0.45 + (i % 2) * 0.1, 0.55 + i * 0.13, 0.6, 0, -s * 0.7),
            );
        k.add("Siyah", kutu(2.3, 0.38, 0.55, 0.02), T(0, 0.42, -1.95));
        for (let i = 0; i < 9; i++)
          k.add("Siyah", cubuk([-1.1 + i * 0.275, 0.25, -2.24], [-1.1 + i * 0.275, 0.62, -2.24], 0.012, 6));
        k.add("Celik", cubuk([-1.0, 0.7, -1.4], [-1.05, 2.6, -1.6], 0.012, 6));
      }),
    { tip: "salla", aci: 45, sure: 6 },
  );
  for (const s of [-1, 1]) {
    k.add(
      "Far",
      torna(
        [
          [0, 0.03],
          [0.07, 0.02],
          [0.09, 0],
        ],
        18,
      ),
      T(s * 1.25, 1.4, 2.75, PI / 2 - 0.2, 0, 0),
    );
    k.add(
      "Celik",
      boru(
        [
          [s * 0.9, 0.75, 3.35],
          [s * 0.9, 0.72, 3.5],
          [s * 0.72, 0.72, 3.5],
          [s * 0.72, 0.75, 3.35],
        ],
        0.03,
        16,
        8,
      ),
    );
  }
  for (let i = 0; i < 9; i++) k.add("Siyah", kutu(2.4, 0.03, 0.09, 0.005), T(0, 1.6, -3.3 + i * 0.16));
  k.ayna("Celik", cubuk([1.1, 1.66, 1.6], [1.1, 1.66, -0.0], 0.02, 8));
  k.ayna("Siyah", kutu(0.42, 0.24, 1.1, 0.03), T(1.4, 1.72, -2.4));
  return { ...ORT, Govde: ["eskimetal", p.govde, p.renk], Palet: ["eskimetal", "#4a4742", "#6b4a34"] };
}
const R = (l, v) => [l, v],
  sy = (l, a, b, s, d, f) => ({ l, a, b, s, d, f }),
  yz = (l = "Boy", a = 0.7, b = 1.4) => sy(l, a, b, 0.02, 1);
export const ARAC = {
  otomobil: {
    ad: "Otomobil",
    f: (k, p) => (KASA[p.tip] ? otomobil(k, p) : agir(k, p)),
    tip: [
      "Kasa",
      {
        sedan: "Sedan",
        hatchback: "Hatchback",
        suv: "SUV",
        spor: "Spor",
        pikap: "Pikap",
        minibus: "Minibüs",
      },
      "sedan",
    ],
    s: {
      boy: sy("Uzunluk", 0.88, 1.2, 0.01, 1),
      yuk: sy("Yerden yükseklik", 0.6, 1.6, 0.02, 1),
      kol: sy("Jant kolu", 3, 12, 1, 5),
    },
    b: { cam: ["Cam tavan", false], kapali: ["Arka camlar kapalı", false] },
    c: { govde: ["Gövde rengi", "#a3171b"] },
  },
  agir: {
    ad: "Ağır araç",
    f: agir,
    tip: ["Tür", { kamyon: "Kamyon", damper: "Damperli kamyon", tir: "Tır", otobus: "Otobüs" }, "kamyon"],
    s: { boy: yz("Uzunluk", 0.8, 1.3) },
    c: { govde: ["Kabin rengi", "#c4c9cd"], kasa: ["Kasa / şerit rengi", "#d9a227"] },
  },
  ikiteker: {
    ad: "İki tekerli",
    f: ikiteker,
    tip: ["Tür", { motosiklet: "Motosiklet", bisiklet: "Bisiklet" }, "motosiklet"],
    s: {},
    c: { govde: ["Gövde rengi", "#1f4f8a"] },
  },
  ucak: {
    ad: "Uçak",
    f: ucak,
    tip: ["Tür", { yolcu: "Yolcu uçağı", savas: "Savaş uçağı", pervaneli: "Pervaneli" }, "yolcu"],
    s: { boy: yz(), kan: sy("Kanat açıklığı", 0.7, 1.4, 0.02, 1), pal: sy("Pervane palası", 2, 6, 1, 3) },
    b: { tekerlek: ["İniş takımı açık", true] },
    c: { govde: ["Gövde rengi", "#eef0f1"], renk: ["İkinci renk", "#b3202a"] },
  },
  helikopter: {
    ad: "Helikopter",
    f: helikopter,
    s: {
      boy: yz("Boy", 0.8, 1.3),
      pal: sy("Pala sayısı", 2, 6, 1, 4),
      pervane: sy("Pervane çapı", 0.7, 1.3, 0.02, 1),
    },
    c: { govde: ["Gövde rengi", "#b5261e"], renk: ["İkinci renk", "#ece9e2"] },
  },
  gemi: {
    ad: "Gemi",
    f: gemi,
    tip: [
      "Tür",
      { balikci: "Balıkçı teknesi", yelkenli: "Yelkenli", yuk: "Yük gemisi", savas: "Savaş gemisi" },
      "balikci",
    ],
    s: { boy: yz("Uzunluk", 0.8, 1.3), yuk: sy("Yük / donanım", 1, 5, 1, 4) },
    c: {
      govde: ["Gövde rengi", "#2f6187"],
      karina: ["Su altı rengi", "#7c2a22"],
      serit: ["Şerit rengi", "#ece7da"],
    },
  },
  tren: {
    ad: "Tren",
    f: tren,
    tip: ["Tür", { buharli: "Buharlı lokomotif", dizel: "Dizel lokomotif", hizli: "Hızlı tren" }, "buharli"],
    s: { boy: yz("Uzunluk", 0.8, 1.2), vagon: sy("Vagon sayısı", 0, 4, 1, 1) },
    c: { govde: ["Gövde rengi", "#1d2b26"], serit: ["Şerit rengi", "#c0392b"] },
  },
  tank: {
    ad: "Tank",
    f: tank,
    s: {
      kule: sy("Kule yönü", -180, 180, 2, 12, (v) => v + "°"),
      yuks: sy("Namlu açısı", -5, 20, 1, 3, (v) => v + "°"),
      namlu: sy("Namlu boyu", 0.6, 1.4, 0.02, 1),
    },
    c: { govde: ["Gövde rengi", "#5d6345"], renk: ["Aşınma rengi", "#6e4b30"] },
  },
};
export { ORT, sy, yz };
