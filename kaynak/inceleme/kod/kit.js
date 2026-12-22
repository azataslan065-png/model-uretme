// Yapı takımı: malzemeler, parça toplayıcı, yüzey araçları
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { mergeGeometries, mergeVertices } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { tile } from "./bake.js";
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
const PI = Math.PI;
export const T = (x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, s = 1) =>
  new THREE.Matrix4().compose(
    V(x, y, z),
    new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)),
    typeof s === "number" ? V(s, s, s) : V(...s),
  );
export function rng(s) {
  let a = (s * 2654435761) >>> 0;
  const f = () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  f.r = (x, y) => x + (y - x) * f();
  f.i = (n) => (f() * n) | 0;
  f.s = (x) => (f() - 0.5) * 2 * x;
  return f;
}
export const mix = (a, b, t) => a + (b - a) * t,
  cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)),
  ss = (a, b, x) => {
    const t = cl((x - a) / (b - a));
    return t * t * (3 - 2 * t);
  };
export function egri(P) {
  const n = P.length,
    h = [],
    d = [],
    m = [];
  for (let i = 0; i < n - 1; i++) {
    h[i] = P[i + 1][0] - P[i][0];
    d[i] = (P[i + 1][1] - P[i][1]) / h[i];
  }
  m[0] = d[0];
  m[n - 1] = d[n - 2];
  for (let i = 1; i < n - 1; i++)
    m[i] =
      d[i - 1] * d[i] <= 0
        ? 0
        : (3 * (h[i - 1] + h[i])) / ((2 * h[i] + h[i - 1]) / d[i - 1] + (h[i] + 2 * h[i - 1]) / d[i]);
  return (x) => {
    if (x <= P[0][0]) return P[0][1];
    if (x >= P[n - 1][0]) return P[n - 1][1];
    let i = 0;
    while (x > P[i + 1][0]) i++;
    const t = (x - P[i][0]) / h[i],
      a = t * t,
      b = a * t;
    return (
      (2 * b - 3 * a + 1) * P[i][1] +
      (b - 2 * a + t) * h[i] * m[i] +
      (3 * a - 2 * b) * P[i + 1][1] +
      (b - a) * h[i] * m[i + 1]
    );
  };
}
const lin = (h) => {
  const c = new THREE.Color(h);
  return [c.r, c.g, c.b];
};
// malzeme tarifleri: [döşeme türü, metre/döşeme, ek]
const TUR = {
  metal: [1, 0.6],
  parke: [2, 1],
  ahsap: [16, 0.8],
  tugla: [3, 1],
  beton: [4, 2],
  kabuk: [5, 0.9],
  kaya: [6, 1.6],
  kiremit: [7, 1.4],
  cim: [8, 1.5],
  eskimetal: [9, 1.4],
  kumas: [10, 0.35],
  lastik: [11, 0.5],
  asfalt: [12, 1.5],
  siva: [13, 1.2],
  pul: [14, 0.5],
  panel: [15, 1.6],
  deri: [17, 0.3],
  oluk: [19, 1.6],
  fayans: [20, 1],
  tuy: [21, 0.5],
};
export class Kit {
  constructor(q, seed, tex) {
    this.q = q;
    this.k = new Map();
    this.r = rng(seed);
    this.seed = seed;
    this.tex = Math.min(2048, tex || 1024);
    this.P = new THREE.Matrix4();
    this.st = [];
    this.E = [{ ad: "Kok", p: V(0, 0, 0), ust: -1 }];
    this.K = {};
    this.bone = 0;
  }
  n(x, m = 3) {
    return Math.max(m, Math.round(x * this.q));
  }
  it(m, f) {
    this.st.push(this.P.clone());
    this.P.multiply(m);
    f();
    this.P = this.st.pop();
  }
  // ad: malzeme anahtarı; g: geometri; m: yerleşim
  add(ad, g, m, o = {}) {
    g = g.index ? g.toNonIndexed() : g.clone();
    for (const k of Object.keys(g.attributes))
      if (!["position", "normal", "uv"].includes(k)) g.deleteAttribute(k);
    if (!g.attributes.normal) g.computeVertexNormals();
    const d = this.def?.[ad];
    if (!o.uv) {
      const s = o.s || (d && TUR[d[0]]?.[1]) || 1;
      g.computeBoundingBox();
      const b = g.boundingBox.getSize(V(0, 0, 0)),
        p = g.attributes.position,
        uv = new Float32Array(p.count * 2),
        e = [b.x, b.y, b.z],
        L = o.y !== undefined ? o.y : e.indexOf(Math.max(...e)),
        ou = this.r(),
        ov = this.r();
      const A = V(0, 0, 0),
        B = V(0, 0, 0),
        C = V(0, 0, 0);
      const yon = /^(ahsap|parke|metal|oluk|kabuk|tuy)$/.test(d?.[0]);
      for (let i = 0; i < p.count; i += 3) {
        A.fromBufferAttribute(p, i);
        B.fromBufferAttribute(p, i + 1).sub(A);
        C.fromBufferAttribute(p, i + 2).sub(A);
        B.cross(C);
        const n = [Math.abs(B.x), Math.abs(B.y), Math.abs(B.z)],
          k = n.indexOf(Math.max(...n));
        let U = k === 0 ? 2 : 0,
          W = k === 1 ? 2 : 1;
        if (yon && U === L) [U, W] = [W, U];
        for (let j = i; j < i + 3; j++) {
          const c = [p.getX(j), p.getY(j), p.getZ(j)];
          uv[j * 2] = c[U] / s + (yon ? ou : 0);
          uv[j * 2 + 1] = c[W] / s + (yon ? ov : 0);
        }
      }
      g.setAttribute("uv", new THREE.BufferAttribute(uv, 2));
    }
    const M = m ? this.P.clone().multiply(m) : this.P;
    g.applyMatrix4(M);
    if (M.determinant() < 0) {
      for (const a of Object.values(g.attributes)) {
        const z = a.itemSize;
        for (let i = 0; i < a.count; i += 3)
          for (let c = 0; c < z; c++) {
            const x = a.array[i * z + c];
            a.array[i * z + c] = a.array[(i + 2) * z + c];
            a.array[(i + 2) * z + c] = x;
          }
      }
    }
    const bo = o.bone ?? this.bone;
    if (bo !== undefined) {
      const n = g.attributes.position.count,
        si = new Uint16Array(n * 4),
        sw = new Float32Array(n * 4);
      for (let i = 0; i < n; i++) {
        si[i * 4] = bo;
        sw[i * 4] = 1;
      }
      g.setAttribute("skinIndex", new THREE.BufferAttribute(si, 4));
      g.setAttribute("skinWeight", new THREE.BufferAttribute(sw, 4));
    }
    if (this.log) this.log.push([this.pi, ad, g]);
    (this.k.get(ad) || this.k.set(ad, []).get(ad)).push(g);
  }
  // hareketli alt parça: m yerleşiminde pivot; eksen dünya yönünde; klip adı aynı olanlar birlikte oynar
  eklem(klip, m, eksen, f, o = {}) {
    if (this.bone === undefined) return f();
    const E = this.E,
      ust = this.bone,
      p = V(0, 0, 0).applyMatrix4(this.P.clone().multiply(m)),
      i = E.length;
    E.push({ ad: "e" + i, p, ust });
    this.bone = i;
    f();
    this.bone = ust;
    const c = (this.K[klip] ||= { ad: klip, sure: o.sure || 1.2, dongu: o.dongu !== false, kanal: [] });
    c.kanal.push({ k: "e" + i, tip: o.tip || "don", eksen, aci: o.aci ?? 360, tur: o.tur || 1 });
  }
  ayna(ad, g, m = new THREE.Matrix4(), o) {
    this.add(ad, g, m, o);
    this.add(ad, g, new THREE.Matrix4().makeScale(-1, 1, 1).multiply(m), o);
  }
  async bitir(def, ilerle = () => {}) {
    const G = new THREE.Group();
    let i = 0;
    for (const [ad, l] of this.k) {
      ilerle(ad, i++ / this.k.size);
      let g = mergeGeometries(l);
      if (!g) throw new Error("birlesmedi " + ad);
      g = mergeVertices(g, 1e-5);
      const hr = this.E.length > 1;
      if (!hr) {
        g.deleteAttribute("skinIndex");
        g.deleteAttribute("skinWeight");
      }
      const m = new (hr ? THREE.SkinnedMesh : THREE.Mesh)(
        g,
        await malzeme(ad, def[ad] || ["duz", "#999999"], this),
      );
      m.name = ad;
      G.add(m);
    }
    return G;
  }
}
// def: [tür, renk, renk2, {ek}]
export async function malzeme(ad, [tur, c1 = "#cccccc", c2 = "#666666", x = {}], k) {
  let m;
  const N = (n) => n.replace(/[^\p{L}\p{N}]+/gu, "_");
  if (TUR[tur]) {
    const [kd, mt] = TUR[tur],
      t = await tile({ kind: kd, c1: lin(c1), c2: lin(c2), size: k.tex, m: mt, seed: (k.seed % 97) + 1 });
    m = new THREE.MeshStandardMaterial({
      map: t.map,
      normalMap: t.normal,
      normalScale: new THREE.Vector2(1, -1),
      roughnessMap: t.orm,
      metalnessMap: t.orm,
      aoMap: t.orm,
      roughness: 1,
      metalness: 1,
    });
  } else if (tur === "boya")
    m = new THREE.MeshPhysicalMaterial({
      color: c1,
      roughness: 0.38,
      metalness: 0.35,
      clearcoat: 1,
      clearcoatRoughness: 0.04,
    });
  else if (tur === "mat") m = new THREE.MeshStandardMaterial({ color: c1, roughness: 0.8, metalness: 0 });
  else if (tur === "krom") m = new THREE.MeshStandardMaterial({ color: c1, roughness: 0.12, metalness: 1 });
  else if (tur === "celik")
    m = new THREE.MeshStandardMaterial({ color: c1, roughness: 0.38, metalness: 0.9 });
  else if (tur === "cam")
    m = new THREE.MeshPhysicalMaterial({
      color: c1,
      roughness: 0.04,
      metalness: 0.1,
      transparent: true,
      opacity: x.o ?? 0.45,
      clearcoat: 1,
      side: THREE.DoubleSide,
      depthWrite: false,
    });
  else if (tur === "koyucam")
    m = new THREE.MeshPhysicalMaterial({ color: c1, roughness: 0.06, metalness: 0.4, clearcoat: 1 });
  else if (tur === "isik")
    m = new THREE.MeshStandardMaterial({
      color: c1,
      emissive: c1,
      emissiveIntensity: x.e ?? 1.1,
      roughness: 0.25,
    });
  else if (tur === "doku") {
    m = new THREE.MeshStandardMaterial({
      map: x.map,
      roughness: x.r ?? 0.85,
      metalness: 0,
      side: x.cift ? THREE.DoubleSide : THREE.FrontSide,
      alphaTest: x.a || 0,
      color: c1,
    });
  } else
    m = new THREE.MeshStandardMaterial({
      color: c1,
      roughness: x.r ?? 0.5,
      metalness: x.m ?? 0,
      side: x.cift ? THREE.DoubleSide : THREE.FrontSide,
    });
  if (x.r != null && m.roughness !== undefined && !m.roughnessMap) m.roughness = x.r;
  if (x.m != null && !m.metalnessMap) m.metalness = x.m;
  m.name = N(ad);
  return m;
}
// --- geometri ---
export const kutu = (w, h, d, r = 0.01, s = 2) =>
  r > 0
    ? new RoundedBoxGeometry(w, h, d, s, Math.min(r, w / 2.01, h / 2.01, d / 2.01))
    : new THREE.BoxGeometry(w, h, d);
export const torna = (P, n = 32, a = PI * 2) => {
  const g = new THREE.LatheGeometry(
    P.map((p) => new THREE.Vector2(Math.max(0, p[0]), p[1])),
    n,
    0,
    a,
  );
  return kirik(g, 0.7);
};
export const sil = (r1, r2, h, n = 24, b = 0) => {
  b = Math.min(b, h / 2.2, Math.min(r1, r2) * 0.45);
  return b
    ? torna(
        [
          [0, -h / 2],
          [r1 - b, -h / 2],
          [r1, -h / 2 + b],
          [r2, h / 2 - b],
          [r2 - b, h / 2],
          [0, h / 2],
        ],
        n,
      )
    : new THREE.CylinderGeometry(r2, r1, h, n);
};
export const kure = (r, n = 24, m = 16, ...a) => new THREE.SphereGeometry(r, n, m, ...a);
export const simit = (R, r, n = 32, m = 12, a = PI * 2) => new THREE.TorusGeometry(R, r, m, n, a);
export function kirik(g, co = 0.6) {
  // açılı kenarları keskin tut
  const G = g.index ? g.toNonIndexed() : g;
  G.deleteAttribute("normal");
  const p = G.attributes.position,
    n = p.count,
    F = [],
    A = V(0, 0, 0),
    B = V(0, 0, 0),
    C = V(0, 0, 0),
    k = new Map(),
    key = (i) =>
      Math.round(p.getX(i) * 1e5) + "," + Math.round(p.getY(i) * 1e5) + "," + Math.round(p.getZ(i) * 1e5);
  for (let i = 0; i < n; i += 3) {
    A.fromBufferAttribute(p, i);
    B.fromBufferAttribute(p, i + 1).sub(A);
    C.fromBufferAttribute(p, i + 2).sub(A);
    const f = B.clone().cross(C);
    F.push(f);
    for (let j = i; j < i + 3; j++) {
      const s = key(j);
      (k.get(s) || k.set(s, []).get(s)).push(f);
    }
  }
  const N = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) {
    const f = F[(i / 3) | 0],
      u = f.clone().normalize();
    A.set(0, 0, 0);
    for (const g2 of k.get(key(i))) if (g2.lengthSq() > 1e-20 && g2.dot(u) / g2.length() > co) A.add(g2);
    A.normalize().toArray(N, i * 3);
  }
  G.setAttribute("normal", new THREE.BufferAttribute(N, 3));
  return G;
}
export const sekil = (P, del) => {
  del ||= [];
  const s = new THREE.Shape(P.map((p) => new THREE.Vector2(...p)));
  for (const d of del) s.holes.push(new THREE.Path(d.map((p) => new THREE.Vector2(...p))));
  return s;
};
export const cek = (P, d, b = 0, del, s = 2) => {
  const g = new THREE.ExtrudeGeometry(P.isShape ? P : sekil(P, del), {
    depth: d - 2 * b,
    bevelEnabled: b > 0,
    bevelSize: b,
    bevelThickness: b,
    bevelOffset: -b,
    bevelSegments: s,
    curveSegments: 12,
  });
  g.translate(0, 0, -d / 2 + b);
  return kirik(g, 0.75);
};
export const boru = (P, r, n = 24, m = 10, kapali = false) =>
  new THREE.TubeGeometry(
    new THREE.CatmullRomCurve3(
      P.map((p) => (p.isVector3 ? p : V(...p))),
      kapali,
      "centripetal",
    ),
    n,
    r,
    m,
    kapali,
  );
export const cubuk = (a, b, r, n = 10, r2 = r) => {
  a = a.isVector3 ? a : V(...a);
  b = b.isVector3 ? b : V(...b);
  const L = a.distanceTo(b),
    g = new THREE.CylinderGeometry(r2, r, L, n);
  g.applyMatrix4(
    new THREE.Matrix4().compose(
      a.clone().add(b).multiplyScalar(0.5),
      new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), b.clone().sub(a).normalize()),
      V(1, 1, 1),
    ),
  );
  return g;
};
// ızgara yüzeyi: f(i,j)->[x,y,z]; sinif(i,j)->malzeme adı ya da null; ters: yön
export function yuzey(k, nu, nv, f, sinif, o = {}) {
  const P = [];
  for (let i = 0; i <= nu; i++) for (let j = 0; j <= nv; j++) P.push(f(i / nu, j / nv, i, j));
  if (o.ters === undefined) {
    const c =
      o.mer ||
      P.reduce((a, p) => [a[0] + p[0] / P.length, a[1] + p[1] / P.length, a[2] + p[2] / P.length], [0, 0, 0]);
    let s = 0;
    for (let i = 0; i < nu; i++)
      for (let j = 0; j < nv; j++) {
        const a = P[i * (nv + 1) + j],
          b = P[(i + 1) * (nv + 1) + j],
          d = P[i * (nv + 1) + j + 1],
          e = [b[0] - a[0], b[1] - a[1], b[2] - a[2]],
          g = [d[0] - a[0], d[1] - a[1], d[2] - a[2]];
        s +=
          (e[1] * g[2] - e[2] * g[1]) * (a[0] - c[0]) +
          (e[2] * g[0] - e[0] * g[2]) * (a[1] - c[1]) +
          (e[0] * g[1] - e[1] * g[0]) * (a[2] - c[2]);
      }
    o.ters = s < 0;
  }
  const id = (i, j) => i * (nv + 1) + j,
    all = [],
    by = {};
  for (let i = 0; i < nu; i++)
    for (let j = 0; j < nv; j++) {
      const a = id(i, j),
        b = id(i + 1, j),
        c = id(i + 1, j + 1),
        d = id(i, j + 1),
        q = o.ters ? [a, d, c, a, c, b] : [a, b, c, a, c, d];
      all.push(...q);
      const s =
        typeof sinif === "function" ? sinif((i + 0.5) / nu, (j + 0.5) / nv, P[a], P[c], P[b], P[d]) : sinif;
      if (s) (by[s] ||= []).push(...q);
    }
  const N = P.map(() => V(0, 0, 0)),
    A = V(0, 0, 0),
    B = V(0, 0, 0),
    C = V(0, 0, 0),
    km = new Map(),
    rep = P.map((p, i) => {
      const s = p.map((x) => Math.round(x * 2e4)).join();
      if (!km.has(s)) km.set(s, i);
      return km.get(s);
    });
  for (let i = 0; i < all.length; i += 3) {
    A.set(...P[all[i]]);
    B.set(...P[all[i + 1]]).sub(A);
    C.set(...P[all[i + 2]]).sub(A);
    B.cross(C);
    for (let j = 0; j < 3; j++) N[rep[all[i + j]]].add(B);
  }
  for (const s in by) {
    const g = new THREE.BufferGeometry();
    const p = [],
      n = [],
      uv = [];
    for (const i of by[s]) {
      p.push(...P[i]);
      const v = N[rep[i]];
      const l = v.length() || 1;
      n.push(v.x / l, v.y / l, v.z / l);
      if (o.uv) uv.push((((i / (nv + 1)) | 0) / nu) * o.uv[0], ((i % (nv + 1)) / nv) * o.uv[1]);
    }
    g.setAttribute("position", new THREE.Float32BufferAttribute(p, 3));
    g.setAttribute("normal", new THREE.Float32BufferAttribute(n, 3));
    if (o.uv) g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2));
    const m = o.m;
    (o.ayna ? k.ayna : k.add).call(k, s, g, m, { uv: !!o.uv, ...o.add });
  }
}
// kanat: kök/uç veter, açıklık, ok açısı, diyedral, kalınlık (x yönünde uzanır, veter z)
export function kanat(
  k,
  ad,
  { c0, c1, b, ok = 0, di = 0, t = 0.12, m, ayna = true, nu = 10, ns = 14, dik = false },
) {
  const pr = (x) =>
    5 * t * (0.2969 * Math.sqrt(x) - 0.126 * x - 0.3516 * x * x + 0.2843 * x ** 3 - 0.1036 * x ** 4);
  const f = (u, v) => {
    const e = u > 0.94 ? Math.sqrt(Math.max(0, 1 - ((u - 0.94) / 0.06) ** 2)) : 1,
      c = mix(c0, c1, u) * (0.55 + 0.45 * e),
      s = v * 2 - 1,
      x = s * s,
      y = pr(x) * (s < 0 ? -1 : 1) * c * e,
      z = -(x * c) + c0 * 0.3 - u * ok - (mix(c0, c1, u) - c) * 0.35;
    return dik ? [y, u * b, z] : [u * b, u * di + y, z];
  };
  const nv = k.n(ns) * 2;
  yuzey(k, k.n(nu), nv, f, ad, { ters: !dik, ayna: ayna && !dik, m });
}
// tekerlek: lastik, jant, disk. eksen x, dış yüz +x
export function teker(k, o) {
  const m = o.m || T();
  k.eklem("Tekerlekler döner", m, [1, 0, 0], () => teker0(k, o), { sure: 1.6 });
}
function teker0(k, { r, w, j = 0.66, kol = 5, tur = "spor", lastik = "Lastik", jant = "Jant", m = T() }) {
  const n = k.n(36, 16),
    R = r * j,
    ro = T(0, 0, 0, 0, 0, -PI / 2);
  k.it(m, () => {
    k.add(
      lastik,
      torna(
        [
          [R, -w * 0.42],
          [R + r * 0.03, -w * 0.5],
          [r * 0.9, -w * 0.5],
          [r * 0.975, -w * 0.44],
          [r, -w * 0.34],
          [r, -w * 0.13],
          [r * 0.985, -w * 0.12],
          [r * 0.985, -w * 0.09],
          [r, -w * 0.08],
          [r, w * 0.08],
          [r * 0.985, w * 0.09],
          [r * 0.985, w * 0.12],
          [r, w * 0.13],
          [r, w * 0.34],
          [r * 0.975, w * 0.44],
          [r * 0.9, w * 0.5],
          [R + r * 0.03, w * 0.5],
          [R, w * 0.42],
        ],
        n,
      ),
      ro,
    );
    k.add(
      jant,
      torna(
        [
          [R, -w * 0.42],
          [R, w * 0.44],
          [R * 0.955, w * 0.46],
          [R * 0.93, w * 0.4],
          [R * 0.9, w * 0.05],
          [R * 0.9, -w * 0.42],
        ],
        n,
      ),
      ro,
    );
    const d = w * 0.3;
    if (tur === "kamyon") {
      k.add(
        jant,
        torna(
          [
            [R * 0.92, w * 0.05],
            [R * 0.7, w * 0.02],
            [R * 0.55, w * 0.2],
            [R * 0.3, w * 0.22],
            [R * 0.28, w * 0.42],
            [0, w * 0.44],
          ],
          n,
        ),
        ro,
      );
      for (let i = 0; i < 8; i++)
        k.add(
          "Lastik",
          sil(R * 0.09, R * 0.09, w * 0.02, 10),
          T(w * 0.045, Math.cos((i * PI) / 4) * R * 0.8, Math.sin((i * PI) / 4) * R * 0.8, 0, 0, -PI / 2),
        );
    } else {
      for (let i = 0; i < kol; i++) {
        const a = (i / kol) * 2 * PI,
          q = [
            [R * 0.14, -R * 0.1],
            [R * 0.95, -R * 0.17],
            [R * 0.95, -R * 0.055],
            [R * 0.5, -R * 0.02],
            [R * 0.5, R * 0.02],
            [R * 0.95, R * 0.055],
            [R * 0.95, R * 0.17],
            [R * 0.14, R * 0.1],
          ];
        k.add(jant, cek(q, w * 0.13, w * 0.025), T(d, 0, 0, a, 0, 0).multiply(T(0, 0, 0, 0, PI / 2, 0)));
      }
      k.add(
        jant,
        torna(
          [
            [0, w * 0.12],
            [R * 0.2, w * 0.12],
            [R * 0.24, w * 0.2],
            [R * 0.2, w * 0.4],
            [R * 0.1, w * 0.43],
            [0, w * 0.43],
          ],
          k.n(20, 10),
        ),
        ro,
      );
      k.add(
        "Celik",
        torna(
          [
            [R * 0.2, -w * 0.06],
            [R * 0.78, -w * 0.06],
            [R * 0.78, 0],
            [R * 0.2, 0],
          ],
          n,
        ),
        ro,
      );
    }
  });
}
export function yaprakDoku(tur, c1, c2, seed) {
  const S = 512,
    c = document.createElement("canvas");
  c.width = c.height = S;
  const x = c.getContext("2d"),
    r = rng(seed + 3),
    A = new THREE.Color(c1),
    B = new THREE.Color(c2);
  const renk = () =>
    "#" +
    A.clone()
      .lerp(B, r())
      .multiplyScalar(0.8 + r() * 0.4)
      .getHexString();
  x.lineCap = "round";
  const yap = (X, Y, a, L, w) => {
    x.save();
    x.translate(X, Y);
    x.rotate(a);
    const g = x.createLinearGradient(-w, 0, w, 0),
      q = renk();
    g.addColorStop(0, q);
    g.addColorStop(0.5, "#" + new THREE.Color(q).multiplyScalar(1.35).getHexString());
    g.addColorStop(0.52, q);
    g.addColorStop(1, "#" + new THREE.Color(q).multiplyScalar(0.8).getHexString());
    x.fillStyle = g;
    x.beginPath();
    x.moveTo(0, 0);
    x.bezierCurveTo(-w, -L * 0.3, -w * 0.8, -L * 0.75, 0, -L);
    x.bezierCurveTo(w * 0.8, -L * 0.75, w, -L * 0.3, 0, 0);
    x.fill();
    x.strokeStyle = "rgba(30,40,15,.35)";
    x.lineWidth = 1.5;
    x.beginPath();
    x.moveTo(0, 0);
    x.lineTo(0, -L * 0.95);
    x.stroke();
    x.restore();
  };
  if (tur === "igne") {
    x.strokeStyle = "#4a3522";
    x.lineWidth = 7;
    x.beginPath();
    x.moveTo(256, 506);
    x.lineTo(256, 30);
    x.stroke();
    for (let i = 0; i < 520; i++) {
      const y = 500 - r() * 480,
        s = r() > 0.5 ? 1 : -1,
        L = (40 + r() * 70) * (1 - 0.55 * (1 - y / 512));
      x.strokeStyle = renk();
      x.lineWidth = 2.4 + r() * 2;
      x.beginPath();
      x.moveTo(256, y);
      x.lineTo(256 + s * L, y - L * (0.55 + r() * 0.35));
      x.stroke();
    }
  } else if (tur === "palmiye") {
    x.strokeStyle = "#6d7a35";
    x.lineWidth = 9;
    x.beginPath();
    x.moveTo(256, 510);
    x.lineTo(256, 16);
    x.stroke();
    for (let y = 495; y > 14; y -= 6.5)
      for (const s of [-1, 1]) {
        const t = y / 512,
          L = 235 * Math.sin(PI * Math.min(1, 0.12 + 0.88 * (1 - Math.abs(t - 0.45) * 1.15))) + 18;
        x.strokeStyle = renk();
        x.lineWidth = 5.5;
        x.beginPath();
        x.moveTo(256, y);
        x.quadraticCurveTo(256 + s * L * 0.5, y - L * 0.3, 256 + s * L, y - L * 0.38 + r() * 8);
        x.stroke();
      }
  } else if (tur === "tek") yap(256, 508, 0, 496, 150);
  else if (tur === "cicek") {
    for (let i = 0; i < 60; i++) yap(256 + r.s(170), 270 + r.s(170), r() * 6.3, 60 + r() * 30, 20);
    for (let i = 0; i < 70; i++) {
      const X = 256 + r.s(190),
        Y = 256 + r.s(190);
      for (let p = 0; p < 5; p++) yap(X, Y, p * 1.257 + i, 30, 14);
      x.fillStyle = "#e8c14a";
      x.beginPath();
      x.arc(X, Y, 4, 0, 7);
      x.fill();
    }
  } else {
    x.strokeStyle = "#5a4128";
    x.lineWidth = 6;
    for (const a of [0, -0.75, 0.75, -0.35, 0.38]) {
      x.beginPath();
      x.moveTo(256, 508);
      x.quadraticCurveTo(256 + Math.sin(a) * 120, 320, 256 + Math.sin(a) * 220, 300 - Math.cos(a) * 230);
      x.stroke();
    }
    for (let i = 0; i < 150; i++) {
      const a = r.s(0.95),
        t = 0.2 + r() * 0.8;
      yap(
        256 + Math.sin(a) * 230 * t + r.s(26),
        508 - Math.cos(a) * 450 * t + r.s(26),
        a + r.s(1.1),
        62 + r() * 36,
        17 + r() * 8,
      );
    }
  }
  const d = x.getImageData(0, 0, S, S),
    q = d.data;
  for (let i = 0; i < q.length; i += 4)
    if (q[i + 3] < 100) {
      q[i] = A.r * 200;
      q[i + 1] = A.g * 230;
      q[i + 2] = A.b * 200;
      q[i + 3] = 0;
    } else q[i + 3] = 255;
  x.putImageData(d, 0, 0);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.flipY = false;
  t.anisotropy = 4;
  return t;
}
// kart: (0,0,0) dipten +y yönüne; iki yüzlü malzeme ister
export const kart = (w, h, eg = 0) => {
  const g = new THREE.PlaneGeometry(w, h, 1, eg ? 4 : 1);
  g.translate(0, h / 2, 0);
  const p = g.attributes.position,
    u = g.attributes.uv;
  for (let i = 0; i < p.count; i++) {
    const t = p.getY(i) / h;
    if (eg) {
      p.setZ(i, eg * t * t * h);
      p.setY(i, p.getY(i) * (1 - 0.35 * eg * t));
    }
    u.setY(i, 1 - u.getY(i));
  }
  g.computeVertexNormals();
  return g;
};
