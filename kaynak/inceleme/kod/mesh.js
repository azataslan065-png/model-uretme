// Ağ araçları: analiz, onarım, sadeleştirme, görünüşten doku yansıtma
import * as THREE from "three";
import { MeshoptSimplifier } from "meshoptimizer";
import { mergeVertices } from "three/examples/jsm/utils/BufferGeometryUtils.js";
export const meshes = (o) => {
  const a = [];
  o.traverse((m) => m.isMesh && a.push(m));
  return a;
};
function weld(g) {
  const p = g.attributes.position,
    k = new Map(),
    r = new Uint32Array(p.count);
  let n = 0;
  const b = new THREE.Box3().setFromBufferAttribute(p),
    e = Math.max(1e-9, b.getSize(new THREE.Vector3()).length() * 1e-6);
  for (let i = 0; i < p.count; i++) {
    const s = Math.round(p.getX(i) / e) + "_" + Math.round(p.getY(i) / e) + "_" + Math.round(p.getZ(i) / e);
    let v = k.get(s);
    if (v === undefined) k.set(s, (v = n++));
    r[i] = v;
  }
  return [r, n];
}
const tri = (g) =>
  g.index ? g.index.array : Uint32Array.from({ length: g.attributes.position.count }, (_, i) => i);
function edges(g) {
  const [r, n] = weld(g),
    ix = tri(g),
    E = new Map();
  let deg = 0;
  for (let i = 0; i < ix.length; i += 3) {
    const t = [r[ix[i]], r[ix[i + 1]], r[ix[i + 2]]];
    if (t[0] === t[1] || t[1] === t[2] || t[0] === t[2]) {
      deg++;
      continue;
    }
    for (let k = 0; k < 3; k++) {
      const a = t[k],
        b = t[(k + 1) % 3],
        s = a < b ? a * n + b : b * n + a,
        x = E.get(s);
      x ? x.c++ : E.set(s, { c: 1, a: ix[i + k], b: ix[i + ((k + 1) % 3)], ra: a, rb: b });
    }
  }
  return { E, deg, n };
}
export function analyze(o, only) {
  let tris = 0,
    verts = 0,
    open = 0,
    non = 0,
    deg = 0,
    mats = new Set(),
    tex = 0;
  for (const m of meshes(o)) {
    const g = m.geometry;
    tris += (g.index ? g.index.count : g.attributes.position.count) / 3;
    verts += g.attributes.position.count;
    mats.add(m.material);
    if (m.material.map?.image) tex = Math.max(tex, m.material.map.image.width || 0);
    if (only && !only(m)) continue;
    const e = edges(g);
    deg += e.deg;
    for (const x of e.E.values()) {
      if (x.c === 1) open++;
      else if (x.c > 2) non++;
    }
  }
  const s = new THREE.Box3().setFromObject(o).getSize(new THREE.Vector3());
  return { tris: Math.round(tris), verts, open, non, deg, mats: mats.size, tex, size: s };
}
export function repair(o) {
  let filled = 0,
    removed = 0;
  for (const m of meshes(o)) {
    let g = m.geometry;
    const [r] = weld(g);
    const ix = [...tri(g)],
      out = [];
    for (let i = 0; i < ix.length; i += 3) {
      const a = r[ix[i]],
        b = r[ix[i + 1]],
        c = r[ix[i + 2]];
      if (a === b || b === c || a === c) removed++;
      else out.push(ix[i], ix[i + 1], ix[i + 2]);
    }
    g.setIndex(out);
    const { E } = edges(g),
      nx = new Map();
    for (const x of E.values()) if (x.c === 1) nx.set(x.rb, x);
    const add = [];
    while (nx.size) {
      const st = nx.values().next().value,
        loop = [];
      let c = st;
      while (c && loop.length < 4000) {
        loop.push(c.b);
        nx.delete(c.rb);
        c = nx.get(c.ra);
      }
      if (loop.length < 3 || loop.length > 160) continue;
      for (let k = 1; k + 1 < loop.length; k++) add.push(loop[0], loop[k], loop[k + 1]);
      filled++;
    }
    if (add.length) {
      g.setIndex([...g.index.array, ...add]);
      if (!m.isSkinnedMesh) g.computeVertexNormals();
    }
  }
  return { filled, removed };
}
export async function simplify(m, ratio) {
  await MeshoptSimplifier.ready;
  const g = m.geometry;
  if (!g.index) m.geometry = mergeVertices(g);
  const G = m.geometry,
    ix = Uint32Array.from(G.index.array),
    p = G.attributes.position;
  const P = new Float32Array(p.count * 3);
  for (let i = 0; i < p.count; i++) {
    P[i * 3] = p.getX(i);
    P[i * 3 + 1] = p.getY(i);
    P[i * 3 + 2] = p.getZ(i);
  }
  const [r] = MeshoptSimplifier.simplify(
    ix,
    P,
    3,
    Math.max(12, Math.floor((ix.length * ratio) / 3) * 3),
    0.05,
    [],
  );
  const map = new Int32Array(p.count).fill(-1),
    keep = [];
  for (let i = 0; i < r.length; i++) {
    if (map[r[i]] < 0) {
      map[r[i]] = keep.length;
      keep.push(r[i]);
    }
    r[i] = map[r[i]];
  }
  const o = new THREE.BufferGeometry();
  for (const k in G.attributes) {
    const a = G.attributes[k],
      s = a.itemSize,
      A = new a.array.constructor(keep.length * s);
    keep.forEach((v, i) => {
      for (let c = 0; c < s; c++)
        A[i * s + c] = a.isInterleavedBufferAttribute ? a.getComponent(v, c) : a.array[v * s + c];
    });
    o.setAttribute(k, new THREE.BufferAttribute(A, s, a.normalized));
  }
  o.setIndex(new THREE.BufferAttribute(r, 1));
  if (!m.isSkinnedMesh) o.computeVertexNormals();
  m.geometry = o;
}
export function resizeTex(o, S) {
  const done = new Map();
  for (const m of meshes(o))
    for (const M of [].concat(m.material))
      for (const k of ["map", "normalMap", "roughnessMap", "metalnessMap", "aoMap", "emissiveMap"]) {
        const t = M[k];
        if (!t?.image) continue;
        const w = t.image.width;
        if (!w || w <= S) continue;
        if (!done.has(t)) {
          const c = document.createElement("canvas");
          c.width = S;
          c.height = Math.round((S * t.image.height) / w);
          c.getContext("2d").drawImage(t.image, 0, 0, c.width, c.height);
          const n = new THREE.CanvasTexture(c);
          for (const q of ["flipY", "colorSpace", "wrapS", "wrapT", "anisotropy", "channel"]) n[q] = t[q];
          done.set(t, n);
        }
        M[k] = done.get(t);
        M.needsUpdate = true;
      }
}
// arka planı kenardan boşalt
export async function cutout(blob, S = 1024) {
  const b = await createImageBitmap(blob),
    c = document.createElement("canvas"),
    k = Math.min(1, S / Math.max(b.width, b.height));
  c.width = Math.round(b.width * k);
  c.height = Math.round(b.height * k);
  const x = c.getContext("2d", { willReadFrequently: true });
  x.drawImage(b, 0, 0, c.width, c.height);
  const W = c.width,
    H = c.height,
    d = x.getImageData(0, 0, W, H),
    p = d.data;
  let has = false;
  for (let i = 3; i < p.length; i += 4 * 97)
    if (p[i] < 20) {
      has = true;
      break;
    }
  if (!has) {
    const seen = new Uint8Array(W * H),
      st = [];
    for (let i = 0; i < W; i++) st.push(i, (H - 1) * W + i);
    for (let j = 0; j < H; j++) st.push(j * W, j * W + W - 1);
    const co = [0, W - 1, (H - 1) * W, H * W - 1].map((i) => [p[i * 4], p[i * 4 + 1], p[i * 4 + 2]]);
    const ok = (i) =>
      co.some(
        (q) => Math.abs(p[i * 4] - q[0]) + Math.abs(p[i * 4 + 1] - q[1]) + Math.abs(p[i * 4 + 2] - q[2]) < 54,
      );
    while (st.length) {
      const i = st.pop();
      if (seen[i] || !ok(i)) continue;
      seen[i] = 1;
      const X = i % W;
      if (X) st.push(i - 1);
      if (X < W - 1) st.push(i + 1);
      if (i >= W) st.push(i - W);
      if (i < W * (H - 1)) st.push(i + W);
    }
    for (let i = 0; i < W * H; i++) if (seen[i]) p[i * 4 + 3] = 0;
    x.putImageData(d, 0, 0);
  }
  let a = W,
    e = 0,
    f = H,
    g = 0;
  for (let j = 0; j < H; j += 2)
    for (let i = 0; i < W; i += 2)
      if (p[(j * W + i) * 4 + 3] > 100) {
        a = Math.min(a, i);
        e = Math.max(e, i);
        f = Math.min(f, j);
        g = Math.max(g, j);
      }
  if (e <= a) {
    a = 0;
    e = W;
    f = 0;
    g = H;
  }
  return { canvas: c, box: [a, f, e, g] };
}
// fotoğrafları modele yansıt (dokusuz çoklu görünüş modeli için)
export async function project(o, views) {
  const S = 1024,
    at = document.createElement("canvas");
  at.width = at.height = S * 2;
  const x = at.getContext("2d");
  const V = [
    ["on", [0, 0, 1]],
    ["arka", [0, 0, -1]],
    ["sol", [1, 0, 0]],
    ["sag", [-1, 0, 0]],
  ].filter((v) => views[v[0]]);
  let r = 0,
    g = 0,
    b = 0,
    n = 0;
  const cell = {};
  for (let i = 0; i < V.length; i++) {
    const u = await cutout(views[V[i][0]]);
    const [a, c, e, d] = u.box,
      cx = (i % 2) * S,
      cy = (i >> 1) * S;
    cell[V[i][0]] = [cx, cy];
    const q = u.canvas.getContext("2d").getImageData(a, c, Math.max(1, e - a), Math.max(1, d - c)).data;
    for (let k = 0; k < q.length; k += 4 * 37)
      if (q[k + 3] > 200) {
        r += q[k];
        g += q[k + 1];
        b += q[k + 2];
        n++;
      }
    x.fillStyle = n ? `rgb(${(r / n) | 0},${(g / n) | 0},${(b / n) | 0})` : "#888";
    x.fillRect(cx, cy, S, S);
    for (const m of [10, 6, 3, 0])
      x.drawImage(u.canvas, a, c, e - a, d - c, cx + 4 - m, cy + 4 - m, S - 8 + 2 * m, S - 8 + 2 * m);
  }
  const bb = new THREE.Box3().setFromObject(o),
    sz = bb.getSize(new THREE.Vector3()),
    t = new THREE.CanvasTexture(at);
  t.colorSpace = THREE.SRGBColorSpace;
  t.flipY = false;
  t.anisotropy = 8;
  const mat = new THREE.MeshStandardMaterial({ map: t, roughness: 0.7, metalness: 0 });
  mat.name = "Yansitma";
  for (const m of meshes(o)) {
    m.updateWorldMatrix(true, false);
    const sm = m.geometry.clone().applyMatrix4(m.matrixWorld);
    sm.computeVertexNormals();
    const G = sm.toNonIndexed(),
      p = G.attributes.position,
      N = G.attributes.normal,
      uv = new Float32Array(p.count * 2);
    for (let i = 0; i < p.count; i += 3) {
      const nx = N.getX(i) + N.getX(i + 1) + N.getX(i + 2),
        nz = N.getZ(i) + N.getZ(i + 1) + N.getZ(i + 2);
      let best = null,
        bs = -9;
      for (const [k, d] of V) {
        const s = nx * d[0] + nz * d[2];
        if (s > bs) {
          bs = s;
          best = k;
        }
      }
      const [cx, cy] = cell[best];
      for (let j = i; j < i + 3; j++) {
        const X = (p.getX(j) - bb.min.x) / sz.x,
          Y = (p.getY(j) - bb.min.y) / sz.y,
          Z = (p.getZ(j) - bb.min.z) / sz.z;
        const u = { on: X, arka: 1 - X, sol: 1 - Z, sag: Z }[best];
        uv[j * 2] = (cx + 6 + u * (S - 12)) / (2 * S);
        uv[j * 2 + 1] = (cy + 6 + (1 - Y) * (S - 12)) / (2 * S);
      }
    }
    G.setAttribute("uv", new THREE.BufferAttribute(uv, 2));
    m.geometry = mergeVertices(G, 1e-6);
    m.material = mat;
    m.position.set(0, 0, 0);
    m.quaternion.identity();
    m.scale.set(1, 1, 1);
    if (m.parent) {
      m.parent.updateWorldMatrix(true, false);
      m.geometry.applyMatrix4(m.parent.matrixWorld.clone().invert());
    }
  }
}
// 3B baskı için tek parça, su geçirmez kabuk (hacim taraması + yüzey ağı)
export async function solid(o, N = 300, prog = () => {}) {
  o.updateMatrixWorld(true);
  const bb = new THREE.Box3().setFromObject(o),
    S = bb.getSize(new THREE.Vector3());
  let h = S.y / N;
  const v0 = (S.x * S.y * S.z) / h ** 3;
  if (v0 > 4e7) h *= Math.cbrt(v0 / 4e7);
  const P = 5,
    dim = [S.x, S.y, S.z].map((x) => Math.ceil(x / h) + 2 * P + 1),
    [X, Y, Z] = dim,
    o0 = bb.min.clone().subScalar(h * P),
    n = X * Y * Z,
    g = new Uint8Array(n),
    XY = X * Y;
  const A = new THREE.Vector3(),
    B = A.clone(),
    C = A.clone();
  for (const m of meshes(o)) {
    if (/^(Kirpik|Kas_Sakal)$/.test(m.name)) continue;
    const p = m.geometry.attributes.position,
      ix = tri(m.geometry);
    for (let i = 0; i < ix.length; i += 3) {
      A.fromBufferAttribute(p, ix[i]).applyMatrix4(m.matrixWorld).sub(o0).divideScalar(h);
      B.fromBufferAttribute(p, ix[i + 1])
        .applyMatrix4(m.matrixWorld)
        .sub(o0)
        .divideScalar(h);
      C.fromBufferAttribute(p, ix[i + 2])
        .applyMatrix4(m.matrixWorld)
        .sub(o0)
        .divideScalar(h);
      const q = Math.min(
        400,
        Math.ceil(Math.max(A.distanceTo(B), B.distanceTo(C), A.distanceTo(C)) * 1.3) + 1,
      );
      for (let s = 0; s <= q; s++)
        for (let t = 0; t <= q - s; t++) {
          const u = s / q,
            w = t / q,
            z = 1 - u - w;
          g[
            ((A.x * z + B.x * u + C.x * w) | 0) +
              X * ((A.y * z + B.y * u + C.y * w) | 0) +
              XY * ((A.z * z + B.z * u + C.z * w) | 0)
          ] = 1;
        }
    }
  }
  prog(0.3);
  await new Promise((r) => setTimeout(r));
  const nb = [1, -1, X, -X, XY, -XY];
  const K = 2;
  let f = [];
  for (let i = 0; i < n; i++) if (g[i]) f.push(i);
  const surf = f;
  const D = new Uint8Array(n);
  for (const c of f) D[c] = 1;
  for (let k = 0; k < K; k++) {
    const nx = [];
    for (const c of f)
      for (const d of nb) {
        const e = c + d;
        if (e >= 0 && e < n && !D[e]) {
          D[e] = 1;
          nx.push(e);
        }
      }
    f = nx;
  }
  const out = new Uint8Array(n),
    st = [0];
  out[0] = 1;
  while (st.length) {
    const c = st.pop(),
      x = c % X,
      y = ((c / X) | 0) % Y,
      z = (c / XY) | 0;
    if (x < X - 1 && !out[c + 1] && !D[c + 1]) {
      out[c + 1] = 1;
      st.push(c + 1);
    }
    if (x && !out[c - 1] && !D[c - 1]) {
      out[c - 1] = 1;
      st.push(c - 1);
    }
    if (y < Y - 1 && !out[c + X] && !D[c + X]) {
      out[c + X] = 1;
      st.push(c + X);
    }
    if (y && !out[c - X] && !D[c - X]) {
      out[c - X] = 1;
      st.push(c - X);
    }
    if (z < Z - 1 && !out[c + XY] && !D[c + XY]) {
      out[c + XY] = 1;
      st.push(c + XY);
    }
    if (z && !out[c - XY] && !D[c - XY]) {
      out[c - XY] = 1;
      st.push(c - XY);
    }
  }
  let e = [];
  for (let i = 0; i < n; i++)
    if (out[i])
      for (const d of nb)
        if (i + d >= 0 && i + d < n && !out[i + d]) {
          e.push(i);
          break;
        }
  for (let k = 0; k < K; k++) {
    const nx = [];
    for (const c of e)
      for (const d of nb) {
        const q = c + d;
        if (q >= 0 && q < n && !out[q] && !g[q]) {
          out[q] = 1;
          nx.push(q);
        }
      }
    e = nx;
  }
  prog(0.55);
  await new Promise((r) => setTimeout(r));
  // en büyük parça dışındaki kırıntılar atılır
  const lab = new Uint8Array(n);
  let big = 0,
    bi = 0,
    L = 0;
  const cnt = [0];
  for (const s of surf)
    if (!out[s] && !lab[s] && L < 250) {
      L++;
      let c0 = 0;
      const q = [s];
      lab[s] = L;
      while (q.length) {
        const c = q.pop();
        c0++;
        for (const d of nb) {
          const t = c + d;
          if (t >= 0 && t < n && !out[t] && !lab[t]) {
            lab[t] = L;
            q.push(t);
          }
        }
      }
      cnt.push(c0);
      if (c0 > big) {
        big = c0;
        bi = L;
      }
    }
  let F = new Uint8Array(n);
  for (let i = 0; i < n; i++) F[i] = !out[i] && lab[i] && cnt[lab[i]] > big * 0.02 ? 255 : 0;
  for (let k = 0; k < 2; k++)
    for (const d of [1, X, XY]) {
      const G = new Uint8Array(n);
      for (let i = d; i < n - d; i++) G[i] = (F[i - d] + 2 * F[i] + F[i + d] + 2) >> 2;
      F = G;
    }
  prog(0.75);
  const id = new Int32Array(n).fill(-1),
    V = [],
    T = [];
  const cor = [0, 1, X, X + 1, XY, XY + 1, XY + X, XY + X + 1],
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
    lv = 110;
  for (let z = 0; z < Z - 1; z++)
    for (let y = 0; y < Y - 1; y++)
      for (let x = 0; x < X - 1; x++) {
        const i = x + X * y + XY * z;
        let m = 0;
        for (let k = 0; k < 8; k++) if (F[i + cor[k]] > lv) m |= 1 << k;
        if (!m || m === 255) continue;
        let sx = 0,
          sy = 0,
          sz = 0,
          c = 0;
        for (const [a, b] of ed)
          if (((m >> a) & 1) !== ((m >> b) & 1)) {
            const va = F[i + cor[a]],
              vb = F[i + cor[b]],
              t = (lv + 0.5 - va) / (vb - va);
            sx += (a & 1) + ((b & 1) - (a & 1)) * t;
            sy += ((a >> 1) & 1) + (((b >> 1) & 1) - ((a >> 1) & 1)) * t;
            sz += (a >> 2) + ((b >> 2) - (a >> 2)) * t;
            c++;
          }
        id[i] = V.length / 3;
        V.push(o0.x + (x + sx / c + 0.5) * h, o0.y + (y + sy / c + 0.5) * h, o0.z + (z + sz / c + 0.5) * h);
      }
  for (let z = 1; z < Z - 1; z++)
    for (let y = 1; y < Y - 1; y++)
      for (let x = 1; x < X - 1; x++) {
        const i = x + X * y + XY * z,
          a = F[i] > lv;
        const q = (A, B, C, D, r) => {
          if (r) T.push(A, B, C, A, C, D);
          else T.push(A, C, B, A, D, C);
        };
        if (a !== F[i + 1] > lv) q(id[i - X - XY], id[i - XY], id[i], id[i - X], a);
        if (a !== F[i + X] > lv) q(id[i - 1 - XY], id[i - 1], id[i], id[i - XY], a);
        if (a !== F[i + XY] > lv) q(id[i - 1 - X], id[i - X], id[i], id[i - 1], a);
      }
  const G = new THREE.BufferGeometry();
  G.setAttribute("position", new THREE.Float32BufferAttribute(V, 3));
  G.setIndex(T);
  G.computeVertexNormals();
  const M = new THREE.Mesh(G, new THREE.MeshStandardMaterial());
  M.name = "Baski";
  const r = new THREE.Group();
  r.add(M);
  r.updateMatrixWorld(true);
  prog(1);
  return r;
}
