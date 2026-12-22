// Canlı iskeletleri ve modelin kendi eklemlerine göre hesaplanan hareketler
import * as THREE from "three";
const V = THREE.Vector3,
  Q = THREE.Quaternion,
  PI = Math.PI;
// [ad, üst, x, y, z, isteğe bağlı] : kutuya oranlı yer (y: 0 zemin, z: ön +)
const bac = (on, arka) => [
  ["on_kol_l", on, 0.3, 0.58, 0.24],
  ["on_dirsek_l", "on_kol_l", 0.3, 0.34, 0.22],
  ["on_bilek_l", "on_dirsek_l", 0.3, 0.1, 0.23],
  ["on_pati_l", "on_bilek_l", 0.3, 0.01, 0.28],
  ["arka_but_l", arka, 0.3, 0.6, -0.28],
  ["arka_diz_l", "arka_but_l", 0.3, 0.4, -0.24],
  ["arka_topuk_l", "arka_diz_l", 0.3, 0.17, -0.33],
  ["arka_pati_l", "arka_topuk_l", 0.3, 0.01, -0.28],
];
const kanat = (u, z = 0.12, o) => [
  ["kanat_1_l", u, 0.1, 0.7, z, o],
  ["kanat_2_l", "kanat_1_l", 0.25, 0.72, z, o],
  ["kanat_3_l", "kanat_2_l", 0.4, 0.72, z - 0.04, o],
  ["kanat_uc_l", "kanat_3_l", 0.5, 0.7, z - 0.1, o],
];
const kuy = (u, n, y, z0, z1) =>
  Array.from({ length: n }, (_, i) => [
    i === n - 1 ? "kuyruk_uc" : "kuyruk_" + (i + 1),
    i ? "kuyruk_" + i : u,
    0,
    y - 0.02 * i,
    z0 + ((z1 - z0) * i) / (n - 1),
  ]);
const S = {
  dort: [
    ["Kok", ""],
    ["kalca", "Kok", 0, 0.72, -0.3],
    ...kuy("kalca", 4, 0.7, -0.4, -0.5),
    ["bel", "kalca", 0, 0.74, -0.04],
    ["omuz", "bel", 0, 0.74, 0.2],
    ["boyun", "omuz", 0, 0.8, 0.3],
    ["bas", "boyun", 0, 0.88, 0.4],
    ["burun", "bas", 0, 0.83, 0.5],
    ["cene", "bas", 0, 0.82, 0.42, 1],
    ["hortum_1", "bas", 0, 0.75, 0.46, 1],
    ["hortum_2", "hortum_1", 0, 0.5, 0.49, 1],
    ["hortum_3", "hortum_2", 0, 0.3, 0.49, 1],
    ["hortum_uc", "hortum_3", 0, 0.12, 0.5, 1],
    ["kulak_l", "bas", 0.2, 0.9, 0.38, 1],
    ["kulak_uc_l", "kulak_l", 0.4, 0.85, 0.33, 1],
    ...bac("omuz", "kalca"),
    ...kanat("omuz", 0.12, 1),
  ],
  kus: [
    ["Kok", ""],
    ["govde", "Kok", 0, 0.5, -0.03],
    ["boyun", "govde", 0, 0.68, 0.2],
    ["bas", "boyun", 0, 0.85, 0.32],
    ["gaga", "bas", 0, 0.83, 0.5],
    ["kuyruk_1", "govde", 0, 0.48, -0.25],
    ["kuyruk_uc", "kuyruk_1", 0, 0.45, -0.5],
    ...kanat("govde", 0.05),
    ["but_l", "govde", 0.08, 0.35, -0.02],
    ["bilek_l", "but_l", 0.08, 0.16, -0.04],
    ["pence_l", "bilek_l", 0.08, 0.01, 0.05],
  ],
  dino: [
    ["Kok", ""],
    ["kalca", "Kok", 0, 0.6, -0.06],
    ...kuy("kalca", 5, 0.58, -0.16, -0.5),
    ["gogus", "kalca", 0, 0.68, 0.12],
    ["boyun", "gogus", 0, 0.78, 0.24],
    ["bas", "boyun", 0, 0.88, 0.34],
    ["burun", "bas", 0, 0.86, 0.5],
    ["cene", "bas", 0, 0.82, 0.34, 1],
    ["kol_l", "gogus", 0.18, 0.6, 0.2],
    ["dirsek_l", "kol_l", 0.2, 0.52, 0.22],
    ["el_l", "dirsek_l", 0.2, 0.46, 0.28],
    ["but_l", "kalca", 0.25, 0.56, -0.04],
    ["diz_l", "but_l", 0.25, 0.36, 0.05],
    ["topuk_l", "diz_l", 0.25, 0.15, -0.07],
    ["ayak_l", "topuk_l", 0.25, 0.01, 0.06],
  ],
  balik: [
    ["Kok", ""],
    ["govde", "Kok", 0, 0.5, 0.12],
    ["bas", "govde", 0, 0.5, 0.3],
    ["burun", "bas", 0, 0.5, 0.5],
    ["cene", "bas", 0, 0.4, 0.32, 1],
    ...kuy("govde", 5, 0.5, -0.06, -0.5).map((a) => ((a[3] = 0.5), a)),
    ["yuzgec_l", "govde", 0.2, 0.42, 0.18],
    ["yuzgec_uc_l", "yuzgec_l", 0.5, 0.35, 0.08],
  ],
  yilan: [
    ["Kok", ""],
    ...Array.from({ length: 14 }, (_, i) => [
      "s" + (i + 1),
      i ? "s" + i : "Kok",
      0,
      0.5,
      0.42 - (0.92 * i) / 13,
    ]),
    ["bas", "s1", 0, 0.5, 0.45],
    ["burun", "bas", 0, 0.5, 0.5],
  ],
  orumcek: [
    ["Kok", ""],
    ["govde", "Kok", 0, 0.5, 0.08],
    ["karin", "govde", 0, 0.55, -0.12],
    ["karin_uc", "karin", 0, 0.55, -0.45],
    ["bas", "govde", 0, 0.5, 0.25],
    ["bas_uc", "bas", 0, 0.48, 0.34],
    ...[1, 2, 3, 4].flatMap((i) => {
      const z = [0.3, 0.1, -0.1, -0.3][i - 1];
      return [
        [`b${i}_1_l`, "govde", 0.1, 0.5, 0.08 + z * 0.3],
        [`b${i}_2_l`, `b${i}_1_l`, 0.28, 0.8, z],
        [`b${i}_3_l`, `b${i}_2_l`, 0.42, 0.45, z * 1.35],
        [`b${i}_uc_l`, `b${i}_3_l`, 0.5, 0.0, z * 1.6],
      ];
    }),
  ],
};
const T_ = {};
export const CR = Object.keys(S);
export function sablon(r, var_) {
  const k = r + (var_ ? [...var_].sort().join() : "");
  if (T_[k]) return T_[k];
  const l = [];
  for (const [n, p, x = 0, y = 0, z = 0, o] of S[r]) {
    if (o && !var_?.has(n)) continue;
    if (p && !l.some((a) => a[0] === p)) continue;
    l.push([n, p, x, y, z]);
  }
  for (const a of [...l])
    if (/_l$/.test(a[0]))
      l.push([a[0].slice(0, -1) + "r", /_l$/.test(a[1]) ? a[1].slice(0, -1) + "r" : a[1], -a[2], a[3], a[4]]);
  const names = l.map((a) => a[0]);
  return (T_[k] = {
    names,
    par: l.map((a) => names.indexOf(a[1])),
    pos: l.map((a) => new V(a[2], a[3], a[4])),
    rot: l.map(() => new Q()),
  });
}
// adım: basış boyunca geri gider, kalkışta öne döner. döner: [kalça açısı (+geri), bükülme 0..1]
const adim = (f, d) => {
  f = ((f % 1) + 1) % 1;
  if (f < d) return [-1 + (2 * f) / d, 0];
  const s = (f - d) / (1 - d);
  return [Math.cos(PI * s), Math.sin(PI * s)];
};
const sn = (t, f = 0) => Math.sin(2 * PI * (t + f));
const dortB = (K, t, A, F, d, fz) => {
  const o = {};
  for (const [on, s, p] of [
    [1, "l", fz[0]],
    [1, "r", fz[1]],
    [0, "l", fz[2]],
    [0, "r", fz[3]],
  ]) {
    const [h, b] = adim(t + p, d);
    if (on) {
      o["on_kol_" + s] = [A * h - F * 0.25 * b, 0, 0];
      o["on_dirsek_" + s] = [-F * 0.45 * b, 0, 0];
      o["on_bilek_" + s] = [F * 1.25 * b, 0, 0];
    } else {
      o["arka_but_" + s] = [A * h - F * 0.5 * b, 0, 0];
      o["arka_diz_" + s] = [F * 1.05 * b, 0, 0];
      o["arka_topuk_" + s] = [-F * 0.65 * b, 0, 0];
    }
  }
  return o;
};
const kuyS = (o, t, a, f = 1, n = 5) => {
  for (let i = 1; i <= n; i++) o["kuyruk_" + i] = [0, a * sn(t * f, -i * 0.11), 0];
  return o;
};
const hort = (o, t, a, b = 0) => {
  for (let i = 1; i <= 3; i++)
    o["hortum_" + i] = [a * sn(t, -i * 0.12) + b, a * 0.5 * sn(t, 0.3 - i * 0.1), 0];
  return o;
};
const cift = (o, n, e) => {
  o[n + "_l"] = e;
  o[n + "_r"] = [e[0], -e[1], -e[2]];
  return o;
};
// klip: [süre, döngü, f(t 0..1, H boy) -> {kemik:[rx,ry,rz]}, kök oynaması]
const C = {
  dort: {
    Bekleme: [
      4,
      1,
      (t) =>
        cift(
          hort(
            kuyS(
              {
                bel: [0.012 * sn(t * 2), 0, 0],
                boyun: [0.04 * sn(t), 0.05 * sn(t, 0.2), 0],
                bas: [0.03 * sn(t, 0.3), 0.06 * sn(t, 0.1), 0],
              },
              t,
              0.22,
            ),
            t,
            0.1,
          ),
          "kulak",
          [0, 0.18 * Math.max(0, sn(t * 2)), 0],
        ),
    ],
    Yürüme: [
      1.6,
      1,
      (t) => ({
        ...cift(
          hort(
            kuyS(
              {
                kalca: [0, 0.03 * sn(t), 0.025 * sn(t)],
                omuz: [0, -0.03 * sn(t), 0],
                boyun: [0.045 * sn(t * 2), 0, 0],
                bas: [-0.03 * sn(t * 2, 0.1), 0, 0],
              },
              t,
              0.14,
            ),
            t,
            0.12,
          ),
          "kulak",
          [0, 0.12 * sn(t), 0],
        ),
        ...dortB(0, t, 0.3, 0.5, 0.64, [0.75, 0.25, 0.5, 0]),
      }),
      (t) => 0.006 * sn(t * 2),
    ],
    Koşu: [
      0.75,
      1,
      (t) => ({
        ...cift(
          hort(kuyS({ boyun: [0.05 * sn(t * 2), 0, 0], bas: [-0.03 * sn(t * 2), 0, 0] }, t, 0.16), t, 0.16),
          "kulak",
          [0, 0.2, 0],
        ),
        ...dortB(0, t, 0.42, 0.85, 0.48, [0, 0.5, 0.5, 0]),
      }),
      (t) => 0.018 * sn(t * 2),
    ],
    Dörtnala: [
      0.6,
      1,
      (t) => ({
        ...hort(
          kuyS(
            {
              kalca: [0.1 * sn(t), 0, 0],
              bel: [-0.13 * sn(t), 0, 0],
              omuz: [-0.08 * sn(t, 0.1), 0, 0],
              boyun: [0.12 * sn(t, 0.15), 0, 0],
              bas: [-0.08 * sn(t, 0.15), 0, 0],
            },
            t,
            0.08,
          ),
          t,
          0.18,
        ),
        ...dortB(0, t, 0.62, 1.0, 0.36, [0.52, 0.62, 0.0, 0.1]),
      }),
      (t) => 0.03 * sn(t, 0.2),
    ],
    Otlama: [
      4,
      1,
      (t) => {
        const k = Math.min(1, Math.max(0, 1.25 - 1.6 * Math.abs(t * 2 - 1)));
        return hort(
          kuyS(
            { omuz: [0.1 * k, 0, 0], boyun: [0.55 * k, 0, 0], bas: [0.35 * k + 0.06 * k * sn(t * 6), 0, 0] },
            t,
            0.2,
            2,
          ),
          t,
          0.06,
          -0.12 * k,
        );
      },
    ],
    Kükreme: [
      2.4,
      0,
      (t) => {
        const k = Math.sin(PI * Math.min(1, t * 1.15));
        return {
          boyun: [-0.35 * k, 0, 0],
          bas: [-0.22 * k, 0.03 * k * sn(t * 9), 0],
          cene: [0.5 * k, 0, 0],
          hortum_1: [-0.7 * k, 0, 0],
          hortum_2: [-0.6 * k, 0, 0],
          hortum_3: [-0.45 * k, 0, 0],
          omuz: [-0.06 * k, 0, 0],
        };
      },
    ],
    Uçma: [
      0.9,
      1,
      (t) => ({
        ...cift(
          cift(
            cift(kuyS({ boyun: [0.05 * sn(t), 0, 0] }, t, 0.1), "kanat_1", [0, 0, 0.62 * sn(t)]),
            "kanat_2",
            [0, 0, 0.42 * sn(t, -0.12)],
          ),
          "kanat_3",
          [0, 0, 0.35 * sn(t, -0.22)],
        ),
        on_kol_l: [0.5, 0, 0],
        on_kol_r: [0.5, 0, 0],
        on_dirsek_l: [-0.7, 0, 0],
        on_dirsek_r: [-0.7, 0, 0],
        arka_but_l: [0.55, 0, 0],
        arka_but_r: [0.55, 0, 0],
      }),
      (t) => 0.25 - 0.05 * sn(t),
    ],
  },
  kus: {
    Bekleme: [
      3.2,
      1,
      (t) => ({
        govde: [0.02 * sn(t * 2), 0, 0],
        boyun: [0.05 * sn(t), 0.12 * sn(t, 0.2), 0],
        bas: [0, 0.25 * Math.sign(sn(t)) * Math.min(1, Math.abs(sn(t)) * 4), 0],
        kuyruk_1: [0.08 * sn(t * 2), 0, 0],
      }),
    ],
    "Kanat çırpma": [
      0.7,
      1,
      (t) =>
        cift(
          cift(
            cift(
              {
                govde: [-0.05 * sn(t), 0, 0],
                kuyruk_1: [0.12 * sn(t, 0.2), 0, 0],
                but_l: [0.9, 0, 0],
                but_r: [0.9, 0, 0],
                bilek_l: [-0.7, 0, 0],
                bilek_r: [-0.7, 0, 0],
              },
              "kanat_1",
              [0, 0, 0.72 * sn(t)],
            ),
            "kanat_2",
            [0, 0, 0.45 * sn(t, -0.12)],
          ),
          "kanat_3",
          [0, 0, 0.4 * sn(t, -0.22)],
        ),
      (t) => 0.35 - 0.06 * sn(t),
    ],
    Süzülme: [
      4,
      1,
      (t) =>
        cift(
          cift(
            {
              govde: [0, 0, 0.1 * sn(t)],
              kuyruk_1: [0.05 * sn(t), 0, 0.12 * sn(t)],
              but_l: [0.9, 0, 0],
              but_r: [0.9, 0, 0],
              bilek_l: [-0.7, 0, 0],
              bilek_r: [-0.7, 0, 0],
            },
            "kanat_1",
            [0, 0, 0.1 + 0.03 * sn(t * 2)],
          ),
          "kanat_3",
          [0, 0, 0.12 + 0.05 * sn(t * 2)],
        ),
      () => 0.35,
    ],
    Yürüme: [
      1,
      1,
      (t) => {
        const o = { boyun: [0.12 * sn(t * 2), 0, 0], bas: [-0.12 * sn(t * 2), 0, 0] };
        for (const [s, p] of [
          ["l", 0],
          ["r", 0.5],
        ]) {
          const [h, b] = adim(t + p, 0.6);
          o["but_" + s] = [0.35 * h - 0.35 * b, 0, 0];
          o["bilek_" + s] = [0.9 * b - 0.15 * h, 0, 0];
        }
        return o;
      },
    ],
    Gagalama: [
      1.8,
      1,
      (t) => {
        const k = Math.pow(Math.max(0, sn(t)), 1.5);
        return {
          govde: [0.35 * k, 0, 0],
          boyun: [0.6 * k, 0, 0],
          bas: [0.35 * k, 0, 0],
          but_l: [-0.35 * k, 0, 0],
          but_r: [-0.35 * k, 0, 0],
        };
      },
    ],
  },
  dino: {
    Bekleme: [
      3.6,
      1,
      (t) =>
        kuyS(
          {
            gogus: [0.02 * sn(t * 2), 0, 0],
            boyun: [0.04 * sn(t), 0.08 * sn(t, 0.2), 0],
            bas: [0, 0.08 * sn(t), 0],
            kol_l: [0.08 * sn(t * 2), 0, 0],
            kol_r: [0.08 * sn(t * 2), 0, 0],
          },
          t,
          0.1,
        ),
    ],
    Yürüme: [
      1.4,
      1,
      (t) => {
        const o = kuyS(
          {
            kalca: [0, 0.05 * sn(t), 0.03 * sn(t)],
            gogus: [0.03 * sn(t * 2), -0.05 * sn(t), 0],
            boyun: [-0.03 * sn(t * 2), 0, 0],
          },
          t,
          0.12,
        );
        for (const [s, p] of [
          ["l", 0],
          ["r", 0.5],
        ]) {
          const [h, b] = adim(t + p, 0.6);
          o["but_" + s] = [0.38 * h - 0.42 * b, 0, 0];
          o["diz_" + s] = [0.75 * b, 0, 0];
          o["topuk_" + s] = [-0.35 * b - 0.12 * h, 0, 0];
        }
        return o;
      },
      (t) => 0.008 * sn(t * 2),
    ],
    Koşu: [
      0.7,
      1,
      (t) => {
        const o = kuyS(
          {
            kalca: [0.08, 0.06 * sn(t), 0],
            gogus: [0.04 * sn(t * 2), -0.06 * sn(t), 0],
            boyun: [-0.08 + 0.04 * sn(t * 2), 0, 0],
          },
          t,
          0.1,
        );
        for (const [s, p] of [
          ["l", 0],
          ["r", 0.5],
        ]) {
          const [h, b] = adim(t + p, 0.42);
          o["but_" + s] = [0.62 * h - 0.5 * b, 0, 0];
          o["diz_" + s] = [1.1 * b, 0, 0];
          o["topuk_" + s] = [-0.5 * b - 0.15 * h, 0, 0];
        }
        return o;
      },
      (t) => 0.02 * sn(t * 2),
    ],
    Kükreme: [
      2.6,
      0,
      (t) => {
        const k = Math.sin(PI * Math.min(1, t * 1.1));
        return kuyS(
          {
            gogus: [-0.12 * k, 0, 0],
            boyun: [-0.25 * k, 0, 0],
            bas: [-0.1 * k, 0.04 * k * sn(t * 10), 0],
            cene: [0.6 * k, 0, 0],
          },
          t,
          0.15 * k,
        );
      },
    ],
    Isırma: [
      1.1,
      0,
      (t) => {
        const a = Math.sin(PI * Math.min(1, t * 2)),
          b = t > 0.35 ? Math.sin(PI * Math.min(1, (t - 0.35) * 1.6)) : 0;
        return {
          gogus: [-0.12 * a + 0.22 * b, 0, 0],
          boyun: [-0.2 * a + 0.3 * b, 0, 0],
          cene: [0.55 * a * (t < 0.55 ? 1 : 0), 0, 0],
        };
      },
    ],
  },
  balik: {
    Yüzme: [
      1.4,
      1,
      (t) =>
        cift(kuyY({ bas: [0, 0.06 * sn(t, 0.2), 0], govde: [0, -0.05 * sn(t), 0] }, t, 0.2, 1), "yuzgec", [
          0.12 * sn(t),
          0,
          0.12 * sn(t, 0.25),
        ]),
    ],
    "Hızlı yüzme": [
      0.6,
      1,
      (t) =>
        cift(
          kuyY({ bas: [0, 0.09 * sn(t, 0.2), 0], govde: [0, -0.08 * sn(t), 0] }, t, 0.3, 1),
          "yuzgec",
          [0.1, 0.35, 0],
        ),
    ],
    "Dalgalı yüzme": [
      2.2,
      1,
      (t) =>
        cift(kuyY({ bas: [-0.05 * sn(t, 0.2), 0, 0], govde: [0.04 * sn(t), 0, 0] }, t, 0.18, 0), "yuzgec", [
          0,
          0,
          0.22 * sn(t, 0.3),
        ]),
    ],
    Isırma: [
      1,
      0,
      (t) => {
        const k = Math.sin(PI * t);
        return kuyY({ bas: [-0.22 * k, 0, 0], cene: [0.55 * k, 0, 0] }, t, 0.1 * k, 1);
      },
    ],
  },
  yilan: {
    Sürünme: [
      2,
      1,
      (t) => {
        const o = { bas: [0, -0.18 * sn(t, 0.1), 0] };
        for (let i = 1; i <= 14; i++) o["s" + i] = [0, 0.34 * sn(t, -i * 0.13), 0];
        return o;
      },
    ],
    Bekleme: [
      4,
      1,
      (t) => {
        const o = { bas: [0.05 * sn(t), 0.15 * sn(t, 0.2), 0] };
        for (let i = 1; i <= 14; i++) o["s" + i] = [0, 0.2 * Math.sin(i * 0.9) + 0.03 * sn(t, -i * 0.08), 0];
        return o;
      },
    ],
    Saldırı: [
      1.4,
      0,
      (t) => {
        const k = Math.sin(PI * Math.min(1, t * 1.4)),
          o = { bas: [0.3 * k, 0, 0] };
        for (let i = 1; i <= 14; i++)
          o["s" + i] = [
            i === 1 ? -0.75 * k : i < 5 ? 0.25 * k : 0,
            0.16 * Math.sin(i * 0.9) * (1 + 0.8 * k),
            0,
          ];
        return o;
      },
    ],
  },
  orumcek: {
    Bekleme: [
      3,
      1,
      (t) => {
        const o = { karin: [0.05 * sn(t * 2), 0, 0] };
        for (let i = 1; i <= 4; i++) cift(o, `b${i}_2`, [0, 0, 0.03 * sn(t * 2, i * 0.1)]);
        return o;
      },
    ],
    Yürüme: [
      0.8,
      1,
      (t) => {
        const o = { karin: [0.04 * sn(t * 2), 0, 0] };
        for (let i = 1; i <= 4; i++)
          for (const [s, g] of [
            ["l", 1],
            ["r", -1],
          ]) {
            const f = t + ((i + (g > 0 ? 0 : 1)) % 2) * 0.5,
              h = sn(f),
              k = Math.max(0, Math.cos(2 * PI * f));
            o[`b${i}_1_${s}`] = [0, g * 0.32 * -h, g * 0.3 * k];
            o[`b${i}_3_${s}`] = [0, 0, g * -0.12 * k];
          }
        return o;
      },
    ],
    Saldırı: [
      1.2,
      0,
      (t) => {
        const k = Math.sin(PI * t),
          o = { govde: [-0.35 * k, 0, 0] };
        for (const i of [1, 2]) cift(o, `b${i}_1`, [0, 0.25 * k, 0.65 * k]);
        return o;
      },
    ],
  },
};
function kuyY(o, t, a, yan) {
  for (let i = 1; i <= 4; i++) {
    const v = a * (0.55 + i * 0.18) * sn(t, -i * 0.13);
    o["kuyruk_" + i] = yan ? [0, v, 0] : [v, 0, 0];
  }
  return o;
}
export const klipAdlari = (r, ad) => {
  const s = new Set(ad || []);
  return Object.keys(C[r]).filter((k) => k !== "Uçma" || s.has("kanat_1_l"));
};
export function canliKlip(r, ad, bones) {
  const [D, dg, f, kf] = C[r][ad],
    n = dg ? 33 : 33,
    by = new Map(bones.map((b) => [b.name, b])),
    kok = bones[0],
    E = new THREE.Euler();
  bones.forEach((b) => {
    b.userData.rq ||= b.getWorldQuaternion(new Q());
  });
  const H = Math.max(...bones.map((b) => b.userData.restY || 0));
  const tm = [],
    K = new Map(),
    kp = [];
  for (let i = 0; i < n; i++) {
    const t = i / (n - 1);
    tm.push(t * D);
    const o = f(t);
    for (const b in o)
      if (by.has(b)) {
        if (!K.has(b)) K.set(b, new Float32Array(n * 4).fill(NaN));
        K.get(b).set(new Q().setFromEuler(E.set(...o[b], "YXZ")).toArray(), i * 4);
      }
    if (kf) kp.push(0, H * kf(t), 0);
  }
  const tr = [];
  for (const [b, v] of K) {
    const x = by.get(b),
      pw = x.parent?.isBone ? x.parent.userData.rq : new Q(),
      ip = pw.clone().invert(),
      q = new Q(),
      q0 = x.userData.restQ || x.quaternion;
    for (let i = 0; i < n; i++) {
      if (Number.isNaN(v[i * 4])) q.identity();
      else q.fromArray(v, i * 4);
      ip.clone()
        .multiply(q)
        .multiply(pw)
        .multiply(q0)
        .toArray(v, i * 4);
    }
    tr.push(new THREE.QuaternionKeyframeTrack(b + ".quaternion", tm, v));
  }
  if (kf) {
    const r0 = kok.userData.rest || kok.position;
    for (let i = 0; i < kp.length; i += 3) {
      kp[i] += r0.x;
      kp[i + 1] += r0.y;
      kp[i + 2] += r0.z;
    }
    tr.push(new THREE.VectorKeyframeTrack(kok.name + ".position", tm, kp));
  }
  const c = new THREE.AnimationClip(ad, D, tr);
  c.userData = { tr: ad, tek: !dg };
  return c;
}
