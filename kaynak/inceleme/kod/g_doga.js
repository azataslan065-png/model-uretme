// Ağaç, bitki, kaya, arazi
import * as THREE from "three";
import { V, T, mix, cl, ss, kart, yuzey, boru, yaprakDoku, sil, torna, rng } from "./kit.js";
import { sy } from "./g_arac.js";
const PI = Math.PI;
function gurultu(sd) {
  const h = (x, y, z) => {
    let n = Math.sin(x * 127.1 + y * 311.7 + z * 74.7 + sd * 13.7) * 43758.5453;
    return n - Math.floor(n);
  };
  return (x, y, z) => {
    const i = Math.floor(x),
      j = Math.floor(y),
      k = Math.floor(z);
    let a = x - i,
      b = y - j,
      c = z - k;
    a = a * a * (3 - 2 * a);
    b = b * b * (3 - 2 * b);
    c = c * c * (3 - 2 * c);
    return mix(
      mix(mix(h(i, j, k), h(i + 1, j, k), a), mix(h(i, j + 1, k), h(i + 1, j + 1, k), a), b),
      mix(mix(h(i, j, k + 1), h(i + 1, j, k + 1), a), mix(h(i, j + 1, k + 1), h(i + 1, j + 1, k + 1), a), b),
      c,
    );
  };
}
export const fbm = (n, x, y, z, o = 5) => {
  let s = 0,
    a = 0.5;
  for (let i = 0; i < o; i++) {
    s += a * n(x, y, z);
    x = x * 2.03 + 5;
    y = y * 2.03 + 1;
    z = z * 2.03 + 9;
    a *= 0.5;
  }
  return s;
};
function dal(k, P, r0, r1, ad = "Kabuk") {
  const c = new THREE.CatmullRomCurve3(P, false, "centripetal"),
    n = k.n(P.length * 3, 4),
    m = k.n(r0 > 0.06 ? 12 : 6, 4),
    L = c.getLength(),
    fr = c.computeFrenetFrames(n);
  yuzey(
    k,
    n,
    m,
    (u, v, i) => {
      const q = c.getPointAt(u),
        a = v * 2 * PI,
        r = mix(r0, r1, u) * (1 + (r0 > 0.1 ? 0.1 * Math.sin(a * 5 + u * 6) : 0));
      return q
        .addScaledVector(fr.normals[i], Math.cos(a) * r)
        .addScaledVector(fr.binormals[i], Math.sin(a) * r)
        .toArray();
    },
    ad,
    { uv: [L / 0.9, Math.max(1, Math.round(r0 * 7))] },
  );
}
function agac(k, p) {
  const r = k.r,
    H = p.boy,
    def = { Kabuk: ["kabuk", p.kabuk, "#3a2c20"] };
  const kt = [];
  if (p.tip === "palmiye") {
    const eg = r.s(0.18),
      P = [];
    for (let i = 0; i <= 8; i++) {
      const t = i / 8;
      P.push(V(eg * H * t * t, H * 0.92 * t, eg * 0.4 * H * t * t));
    }
    dal(k, P, H * 0.028, H * 0.017);
    const t = P[8];
    for (let i = 0; i < p.yap * 20; i++) {
      const a = i * 2.4,
        e = mix(1.25, -0.45, i / (p.yap * 20)),
        L = H * r.r(0.3, 0.4);
      k.add(
        "Yaprak",
        (() => {
          const g = new THREE.PlaneGeometry(L * 0.42, L, 2, 7);
          g.translate(0, L / 2, 0);
          const q = g.attributes.position,
            u = g.attributes.uv;
          for (let j = 0; j < q.count; j++) {
            const s = q.getY(j) / L;
            q.setZ(j, Math.abs(q.getX(j)) * -0.35 - s * s * L * 0.55);
            q.setY(j, q.getY(j) * (1 - 0.18 * s));
            u.setY(j, 1 - u.getY(j));
          }
          g.computeVertexNormals();
          return g;
        })(),
        T(t.x, t.y, t.z)
          .multiply(T(0, 0, 0, 0, a, 0))
          .multiply(T(0, 0, 0, PI / 2 - e, 0, 0)),
        { uv: true },
      );
    }
    for (let i = 0; i < 7; i++)
      k.add(
        "Kabuk",
        new THREE.SphereGeometry(H * 0.017, 12, 9),
        T(t.x + Math.cos(i) * H * 0.028, t.y - H * 0.025, t.z + Math.sin(i) * H * 0.028),
      );
    def.Yaprak = [
      "doku",
      "#ffffff",
      0,
      { map: yaprakDoku("palmiye", p.yaprak, p.yaprak2, k.seed), a: 0.4, cift: 1 },
    ];
  } else if (p.tip === "cam") {
    dal(k, [V(0, 0, 0), V(r.s(0.01) * H, H * 0.5, 0), V(0, H * 0.98, 0)], H * 0.026, H * 0.003);
    const n = k.n(26 * p.yap, 10);
    for (let i = 0; i < n; i++) {
      const t = Math.pow(i / n, 0.9),
        y = mix(0.14, 0.97, t) * H,
        R = H * 0.24 * p.gen * Math.pow(1 - t, 0.85) + H * 0.02,
        m = Math.round(mix(11, 4, t));
      for (let j = 0; j < m; j++) {
        const a = (j / m) * 2 * PI + i * 1.7 + r.s(0.2),
          L = R * r.r(0.85, 1.12);
        if (t < 0.6)
          dal(
            k,
            [V(0, y, 0), V(Math.cos(a) * L * 0.6, y - L * 0.1, Math.sin(a) * L * 0.6)],
            H * 0.004,
            H * 0.0015,
          );
        for (const q of [-0.42, 0, 0.42])
          k.add(
            "Yaprak",
            kart(L * 0.62, L * 1.02, -0.22),
            T(0, y, 0, 0, -a + PI / 2, 0)
              .multiply(T(0, 0, 0, PI / 2 + 0.3 + t * -0.5, 0, 0))
              .multiply(T(0, 0, 0, 0, q * 1.6, q * 0.5)),
            { uv: true },
          );
      }
    }
    def.Yaprak = [
      "doku",
      "#ffffff",
      0,
      { map: yaprakDoku("igne", p.yaprak, p.yaprak2, k.seed), a: 0.35, cift: 1 },
    ];
  } else {
    const uc = [];
    const kok = (o, d, L, rr, sv) => {
      const P = [o.clone()],
        q = o.clone(),
        dd = d.clone();
      for (let i = 0; i < 4; i++) {
        dd.add(V(r.s(0.22), r.s(0.1) + 0.07, r.s(0.22)).multiplyScalar(sv ? 1 : 0.45)).normalize();
        q.addScaledVector(dd, L / 4);
        P.push(q.clone());
      }
      dal(k, P, rr, rr * 0.62);
      if (sv >= p.dal) {
        uc.push([P[4], dd.clone()], [P[3], dd.clone()], [P[2], dd.clone()]);
        return;
      }
      const n = sv ? 2 + r.i(2) : 3 + r.i(2);
      for (let i = 0; i < n; i++) {
        const a = (i / n) * 2 * PI + r() * 1.3,
          e = r.r(0.5, 0.95) * p.gen,
          x = V(Math.cos(a) * Math.sin(e), Math.cos(e), Math.sin(a) * Math.sin(e));
        const f = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), dd);
        x.applyQuaternion(f);
        x.y += 0.12;
        x.normalize();
        kok(P[sv ? 4 : 3 + (i % 2)], x, L * r.r(0.66, 0.82), rr * 0.56, sv + 1);
      }
      if (sv) uc.push([P[4], dd.clone()]);
    };
    kok(V(0, -0.02 * H, 0), V(0, 1, 0), H * 0.34, H * 0.03, 0);
    for (let i = 0; i < 5; i++) {
      const a = i * 1.257 + r() * 0.5;
      dal(
        k,
        [
          V(0, H * 0.05, 0),
          V(Math.cos(a) * H * 0.03, H * 0.012, Math.sin(a) * H * 0.03),
          V(Math.cos(a) * H * 0.065, -H * 0.012, Math.sin(a) * H * 0.065),
        ],
        H * 0.014,
        H * 0.004,
      );
    }
    if (p.tip !== "kuru") {
      const say = Math.min(9000, uc.length * Math.round(9 * p.yap * Math.min(1.5, k.q))),
        s = H * 0.075;
      for (let i = 0; i < say; i++) {
        const [q, d] = uc[i % uc.length],
          a = r() * 2 * PI,
          m = T(q.x + r.s(s * 1.1), q.y + r.s(s * 0.8), q.z + r.s(s * 1.1), r.r(-0.2, 1.5), a, r.s(0.8));
        k.add("Yaprak", kart(s * r.r(1.2, 1.8), s * r.r(1.3, 1.9)), m, { uv: true });
      }
      def.Yaprak = [
        "doku",
        "#ffffff",
        0,
        {
          map: yaprakDoku(p.tip === "cicekli" ? "cicek" : "genis", p.yaprak, p.yaprak2, k.seed),
          a: 0.4,
          cift: 1,
        },
      ];
    }
  }
  return def;
}
function bitki(k, p) {
  const r = k.r,
    B = p.boy,
    sR = B * 0.17,
    def = {
      Saksi: ["duz", p.saksi, 0, { r: 0.75 }],
      Toprak: ["kaya", "#3d2c20", "#2a1e16"],
      Govde: ["duz", "#5c7a35", 0, { r: 0.6 }],
    };
  if (p.saksili) {
    k.add(
      "Saksi",
      torna(
        [
          [0, 0],
          [sR * 0.72, 0],
          [sR * 0.75, sR * 0.05],
          [sR * 0.98, sR * 1.45],
          [sR * 1.08, sR * 1.47],
          [sR * 1.08, sR * 1.72],
          [sR * 0.96, sR * 1.72],
          [sR * 0.92, sR * 1.5],
          [0, sR * 1.5],
        ],
        k.n(40),
      ),
    );
    k.add(
      "Toprak",
      torna(
        [
          [0, sR * 1.58],
          [sR * 0.6, sR * 1.56],
          [sR * 0.93, sR * 1.52],
        ],
        24,
      ),
    );
  }
  const y0 = p.saksili ? sR * 1.55 : 0;
  if (p.tip === "kaktus") {
    const G = (P, R) => {
      const c = new THREE.CatmullRomCurve3(P),
        n = k.n(24),
        fr = c.computeFrenetFrames(n);
      yuzey(
        k,
        n,
        k.n(60, 40),
        (u, v, i) => {
          const a = v * 2 * PI,
            q = c.getPointAt(u),
            e = Math.pow(Math.max(0, 1 - Math.pow(Math.max(0, (u - 0.86) / 0.14), 2)), 0.5),
            x = R * e * (1 + 0.1 * Math.cos(a * 12));
          return q
            .addScaledVector(fr.normals[i], Math.cos(a) * x)
            .addScaledVector(fr.binormals[i], Math.sin(a) * x)
            .toArray();
        },
        "Yaprak",
      );
      for (let i = 0; i < 14; i++)
        for (let j = 0; j < 12; j++) {
          const u = (i + 0.5) / 15,
            a = (j / 12) * 2 * PI,
            q = c.getPointAt(u),
            f = Math.min(n, Math.round(u * n)),
            d = fr.normals[f]
              .clone()
              .multiplyScalar(Math.cos(a))
              .addScaledVector(fr.binormals[f], Math.sin(a));
          q.addScaledVector(d, R * 1.08);
          for (let s = 0; s < 3; s++) {
            const g = new THREE.ConeGeometry(B * 0.0016, B * 0.028, 3);
            const w = d
              .clone()
              .add(V(r.s(0.6), r.s(0.6), r.s(0.6)))
              .normalize();
            g.translate(0, B * 0.012, 0);
            k.add(
              "Diken",
              g,
              new THREE.Matrix4().compose(
                q,
                new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), w),
                V(1, 1, 1),
              ),
            );
          }
        }
    };
    const h = B - y0;
    G([V(0, y0 - 0.02 * B, 0), V(0, y0 + h * 0.5, 0), V(0, y0 + h, 0)], B * 0.085);
    G(
      [
        V(B * 0.05, y0 + h * 0.38, 0),
        V(B * 0.19, y0 + h * 0.42, 0),
        V(B * 0.21, y0 + h * 0.58, 0),
        V(B * 0.21, y0 + h * 0.76, 0),
      ],
      B * 0.055,
    );
    G(
      [
        V(-B * 0.05, y0 + h * 0.28, 0),
        V(-B * 0.17, y0 + h * 0.31, 0),
        V(-B * 0.19, y0 + h * 0.45, 0),
        V(-B * 0.19, y0 + h * 0.58, 0),
      ],
      B * 0.05,
    );
    def.Yaprak = ["duz", p.yaprak, 0, { r: 0.6 }];
    def.Diken = ["duz", "#e8dcc0"];
  } else {
    const n = Math.round(p.yap * (p.tip === "cicek" ? 9 : 20));
    for (let i = 0; i < n; i++) {
      const a = i * 2.4,
        e = mix(0.12, 1.0, i / n),
        h = (B - y0) * r.r(0.72, 1.0) * (1 - (0.35 * i) / n);
      const P = [
        V(Math.cos(a) * sR * 0.2, y0 - 0.01, Math.sin(a) * sR * 0.2),
        V(Math.cos(a) * h * 0.16 * e, y0 + h * 0.5, Math.sin(a) * h * 0.16 * e),
        V(Math.cos(a) * h * 0.5 * e, y0 + h * (1 - 0.25 * e), Math.sin(a) * h * 0.5 * e),
      ];
      dal(k, P, B * 0.006, B * 0.0035, "Govde");
      const u = P[2];
      if (p.tip === "cicek") {
        k.it(T(u.x, u.y, u.z, 0, -a, 0).multiply(T(0, 0, 0, 0, 0, -0.35 * e)), () => {
          for (let c = 0; c < 3; c++)
            for (let j = 0; j < 9; j++)
              k.add(
                "Tac",
                kart(B * 0.055, B * 0.085 * (1 - c * 0.2), -0.5),
                T(0, c * B * 0.008, 0, 0, (j / 9) * 2 * PI + c * 0.3, 0).multiply(
                  T(0, 0, 0, 1.25 - c * 0.3, 0, 0),
                ),
                { uv: true },
              );
          k.add(
            "Orta",
            new THREE.SphereGeometry(B * 0.022, 16, 10),
            T(0, B * 0.012, 0, 0, 0, 0, [1, 0.6, 1]),
          );
        });
        for (let j = 0; j < 2; j++)
          k.add(
            "Yaprak",
            kart(B * 0.07, B * 0.2, -0.6),
            T(P[1].x, y0 + h * (0.25 + j * 0.2), P[1].z, 0, a + j * 3, 0).multiply(T(0, 0, 0, 0.9, 0, 0)),
            { uv: true },
          );
      } else
        k.add(
          "Yaprak",
          kart(B * 0.2, B * 0.34 * r.r(0.8, 1.2), -0.75),
          T(u.x, u.y, u.z, 0, -a + PI / 2, 0).multiply(T(0, 0, 0, 0.55 + e * 0.6, 0, 0)),
          { uv: true },
        );
    }
    def.Yaprak = [
      "doku",
      "#ffffff",
      0,
      { map: yaprakDoku("tek", p.yaprak, p.yaprak2, k.seed), a: 0.4, cift: 1, r: 0.55 },
    ];
    def.Tac = ["doku", "#ffffff", 0, { map: yaprakDoku("tek", p.cicek, p.cicek, k.seed), a: 0.4, cift: 1 }];
    def.Orta = ["duz", "#d9a72a", 0, { r: 0.9 }];
  }
  return def;
}
export function kayaGeo(b, pz, sd, q = 1) {
  const g = new THREE.IcosahedronGeometry(1, Math.round(Math.min(40, 20 * Math.sqrt(q)))),
    p = g.attributes.position,
    n = gurultu(sd),
    v = V(0, 0, 0);
  const duz = [];
  const r = rng(sd);
  for (let i = 0; i < 9; i++) duz.push([V(r.s(1), r.s(1), r.s(1)).normalize(), r.r(0.68, 0.92)]);
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    let m = 1 + (fbm(n, v.x * 1.3 + 5, v.y * 1.3, v.z * 1.3) - 0.48) * 1.1 * pz;
    for (const [d, h] of duz) {
      const c = v.dot(d) * m;
      if (c > h) m *= mix(1, h / c, 0.8 * pz);
    }
    m += (fbm(n, v.x * 5, v.y * 5 + 3, v.z * 5) - 0.48) * 0.16 * pz;
    p.setXYZ(i, (v.x * m * b[0]) / 2, (v.y * m * b[1]) / 2, (v.z * m * b[2]) / 2);
  }
  g.computeVertexNormals();
  return g;
}
const kaya = (k, p) => {
  k.add(
    "Kaya",
    kayaGeo([p.en, p.en * p.yuk, p.en * 0.85], p.puruz, k.seed, k.q),
    T(0, p.en * p.yuk * 0.42, 0),
  );
  for (let i = 0; i < p.adet - 1; i++) {
    const s = p.en * k.r.r(0.15, 0.45),
      a = k.r() * 6.3;
    k.add(
      "Kaya",
      kayaGeo([s, s * 0.7, s * 0.9], p.puruz, k.seed + i + 1, k.q * 0.4),
      T(Math.cos(a) * p.en * 0.62, s * 0.27, Math.sin(a) * p.en * 0.6, 0, a, 0),
    );
  }
  return { Kaya: ["kaya", p.renk, p.renk2] };
};
function dag(k, p) {
  const n = gurultu(k.seed),
    W = p.en,
    H = p.en * p.yuk * 0.55,
    N = k.n(170, 80);
  const yk = (x, z) => {
    const d = Math.hypot(x, z);
    let s = 0,
      a = 0.55,
      f = 2.2 / p.zir ** 0;
    for (let o = 0; o < 7; o++) {
      const q = 1 - Math.abs(n(x * f + 7, z * f + 3, o * 9) * 2 - 1);
      s += q * q * a;
      a *= 0.47;
      f *= 2.05;
    }
    return Math.max(
      0,
      s * Math.pow(Math.max(0, 1 - d * 0.98), 1.15) * 1.25 +
        0.28 * Math.pow(Math.max(0, 1 - d * 1.3), 1.3) -
        0.035,
    );
  };
  const S = 1024,
    c = document.createElement("canvas");
  c.width = c.height = 512;
  const x = c.getContext("2d"),
    im = x.createImageData(512, 512),
    K = new THREE.Color(p.renk),
    C = new THREE.Color(p.cim);
  for (let j = 0; j < 512; j++)
    for (let i = 0; i < 512; i++) {
      const u = (i / 511) * 2 - 1,
        v = (j / 511) * 2 - 1,
        h = yk(u, v),
        e = 0.006,
        g = Math.hypot(yk(u + e, v) - yk(u - e, v), yk(u, v + e) - yk(u, v - e)) / (2 * e),
        t = n(u * 40, v * 40, 1),
        kr = ss(p.kar - 0.08, p.kar + 0.06, h + t * 0.1 - g * 0.1),
        ot = ss(0.44, 0.26, h + t * 0.12) * ss(2.0, 0.9, g),
        b = 0.72 + 0.45 * t;
      const o = (j * 512 + i) * 4;
      for (let q = 0; q < 3; q++) {
        let y = mix([K.r, K.g, K.b][q], [C.r, C.g, C.b][q], ot) * b;
        y = mix(y, [0.88, 0.92, 0.97][q], kr);
        im.data[o + q] = Math.pow(cl(y), 1 / 2.2) * 255;
      }
      im.data[o + 3] = 255;
    }
  x.putImageData(im, 0, 0);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.flipY = false;
  const g = new THREE.PlaneGeometry(W, W, N, N);
  g.rotateX(-PI / 2);
  const q = g.attributes.position,
    u = g.attributes.uv;
  for (let i = 0; i < q.count; i++) {
    const X = (q.getX(i) / W) * 2,
      Z = (q.getZ(i) / W) * 2;
    q.setY(i, yk(X, Z) * H);
    u.setXY(i, (X + 1) / 2, (Z + 1) / 2);
  }
  g.computeVertexNormals();
  k.add("Arazi", g, null, { uv: true });
  const kn = [];
  for (let i = 0; i <= N; i++) kn.push((i / N) * 2 - 1);
  for (const [f, ry] of [
    [(s) => [s, 1], 0],
    [(s) => [1, -s], 0],
    [(s) => [-s, -1], 0],
    [(s) => [-1, s], 0],
  ])
    yuzey(
      k,
      N,
      1,
      (a, b, i) => {
        const [X, Z] = f(kn[i]);
        return [(X * W) / 2, b ? yk(X, Z) * H : -H * 0.08, (Z * W) / 2];
      },
      "Toprak",
      { mer: [0, 0, 0] },
    );
  return { Arazi: ["doku", "#ffffff", 0, { map: t, r: 0.95 }], Toprak: ["kaya", "#6b5846", "#4c3e31"] };
}
export const DOGA = {
  agac: {
    ad: "Ağaç",
    f: agac,
    tip: [
      "Tür",
      { genis: "Geniş yapraklı", cam: "Çam", palmiye: "Palmiye", cicekli: "Çiçekli", kuru: "Yapraksız" },
      "genis",
    ],
    s: {
      boy: sy("Boy (m)", 1, 40, 0.5, 8, (v) => v + " m"),
      gen: sy("Yayılma", 0.5, 1.5, 0.05, 1),
      yap: sy("Yaprak yoğunluğu", 0.3, 2, 0.1, 1),
      dal: sy("Dallanma", 2, 4, 1, 3),
    },
    c: {
      yaprak: ["Yaprak rengi", "#4f7a2c"],
      yaprak2: ["İkinci yaprak rengi", "#7da23c"],
      kabuk: ["Kabuk rengi", "#75614b"],
    },
  },
  bitki: {
    ad: "Bitki",
    f: bitki,
    tip: ["Tür", { yaprakli: "Yapraklı", cicek: "Çiçek", kaktus: "Kaktüs" }, "yaprakli"],
    s: { boy: sy("Boy (m)", 0.1, 3, 0.05, 0.8, (v) => v + " m"), yap: sy("Yoğunluk", 0.4, 2, 0.1, 1) },
    b: { saksili: ["Saksılı", true] },
    c: {
      yaprak: ["Yaprak rengi", "#3f7a35"],
      yaprak2: ["İkinci yaprak rengi", "#5f9a45"],
      cicek: ["Çiçek rengi", "#d8456b"],
      saksi: ["Saksı rengi", "#b5623c"],
    },
  },
  kaya: {
    ad: "Kaya",
    f: kaya,
    s: {
      en: sy("Genişlik (m)", 0.1, 20, 0.1, 2, (v) => v + " m"),
      yuk: sy("Yükseklik oranı", 0.3, 2, 0.05, 0.8),
      puruz: sy("Pürüz", 0.2, 1.6, 0.05, 1),
      adet: sy("Kaya sayısı", 1, 12, 1, 1),
    },
    c: { renk: ["Renk", "#8a857c"], renk2: ["İkinci renk", "#5f5b55"] },
  },
  dag: {
    ad: "Dağ",
    f: dag,
    s: {
      en: sy("Genişlik (m)", 10, 2000, 10, 400, (v) => v + " m"),
      yuk: sy("Diklik", 0.4, 1.8, 0.05, 1),
      kar: sy("Kar sınırı", 0.2, 1.3, 0.05, 0.62),
      zir: sy("Zirve", 1, 2, 1, 1),
    },
    c: { renk: ["Kaya rengi", "#77706a"], cim: ["Ot rengi", "#56713a"] },
  },
};
