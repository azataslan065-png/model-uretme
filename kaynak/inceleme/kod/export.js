import * as THREE from "three";
import { GLTFExporter } from "three/examples/jsm/exporters/GLTFExporter.js";
import { STLExporter } from "three/examples/jsm/exporters/STLExporter.js";
import { USDZExporter } from "three/examples/jsm/exporters/USDZExporter.js";
import { zipSync, unzipSync, strToU8 } from "fflate";
import { meshes, solid, simplify } from "./mesh.js";
import gGd from "./godot/sahne.gd";
import gSc from "./godot/sahne.tscn";
import gPr from "./godot/project.godot";
import { resetPose } from "./rig.js";
export const FMT = {
  glb: ["GLB", "Oyun motoru, web. İskelet ve animasyon içinde"],
  gltf: ["glTF", "Tek dosya, metin tabanlı. İskelet ve animasyon içinde"],
  fbx: ["FBX", "Blender, Unity, Unreal, Maya. Dörtgen ağ, iskelet ve animasyon"],
  godot: ["Godot 4 projesi", "Açınca çalışan sahne, model ve animasyonlar (zip)"],
  lod: ["LOD 0-3", "Oyun için dört ayrıntı seviyesi, GLB (zip)"],
  obj: ["OBJ", "Sabit model ve dokular, dörtgen ağ (zip)"],
  stl: ["STL", "3B baskı. Tek parça, delik ve boşluk içermez"],
  usdz: ["USDZ", "Apple AR. Sabit model"],
  usd: ["USD", "USDA dosyaları (zip). Sabit model"],
};
const png = (t) =>
  new Promise((r) => {
    const i = t.image;
    let c = i;
    if (!(i instanceof HTMLCanvasElement)) {
      c = document.createElement("canvas");
      c.width = i.width;
      c.height = i.height;
      c.getContext("2d").drawImage(i, 0, 0);
    }
    c.toBlob(
      (b) => b.arrayBuffer().then((a) => r(new Uint8Array(a))),
      jp(t) ? "image/jpeg" : "image/png",
      0.92,
    );
  });
const jp = (t) => t.userData?.mimeType === "image/jpeg",
  ext = (t) => (jp(t) ? "jpg" : "png");
// pozu sabitleyip düz ağ üret; flipV: v ekseni alttan başlayan formatlar
function bakeStatic(o, flipV) {
  o.updateMatrixWorld(true);
  const g = new THREE.Group(),
    v = new THREE.Vector3();
  for (const m of meshes(o)) {
    const G = m.geometry.clone();
    if (m.isSkinnedMesh) {
      m.skeleton.update();
      const p = G.attributes.position,
        a = new Float32Array(p.count * 3);
      for (let i = 0; i < p.count; i++) {
        m.getVertexPosition(i, v).applyMatrix4(m.matrixWorld);
        a[i * 3] = v.x;
        a[i * 3 + 1] = v.y;
        a[i * 3 + 2] = v.z;
      }
      G.setAttribute("position", new THREE.BufferAttribute(a, 3));
      G.deleteAttribute("skinIndex");
      G.deleteAttribute("skinWeight");
      smoothN(G);
    } else G.applyMatrix4(m.matrixWorld);
    if (flipV && G.attributes.uv) {
      const M = [].concat(m.material)[0];
      if (M.map?.flipY === false || !M.map) {
        const u = G.attributes.uv,
          a = new Float32Array(u.count * 2);
        for (let i = 0; i < u.count; i++) {
          a[i * 2] = u.getX(i);
          a[i * 2 + 1] = 1 - u.getY(i);
        }
        G.setAttribute("uv", new THREE.BufferAttribute(a, 2));
      }
    }
    const x = new THREE.Mesh(G, m.material);
    x.name = m.name;
    g.add(x);
  }
  g.updateMatrixWorld(true);
  return g;
}
function smoothN(G) {
  G.deleteAttribute("normal");
  G.computeVertexNormals();
  const p = G.attributes.position,
    n = G.attributes.normal,
    k = new Map();
  for (let i = 0; i < p.count; i++) {
    const s = ((p.getX(i) * 1e5) | 0) + "_" + ((p.getY(i) * 1e5) | 0) + "_" + ((p.getZ(i) * 1e5) | 0);
    const l = k.get(s);
    l ? l.push(i) : k.set(s, [i]);
  }
  for (const l of k.values())
    if (l.length > 1) {
      let a = 0,
        b = 0,
        c = 0;
      for (const i of l) {
        a += n.getX(i);
        b += n.getY(i);
        c += n.getZ(i);
      }
      const d = Math.hypot(a, b, c) || 1;
      for (const i of l) n.setXYZ(i, a / d, b / d, c / d);
    }
}
// komşu üçgenleri düzleme yakın ve dışbükeyse dörtgene birleştirir
export function dortgen(ix, p) {
  const T = ix.length / 3,
    N = new Float32Array(T * 3),
    E = new Map(),
    kn = p.count,
    X = (i) => [p.getX(i), p.getY(i), p.getZ(i)];
  for (let t = 0; t < T; t++) {
    const A = X(ix[t * 3]),
      B = X(ix[t * 3 + 1]),
      C = X(ix[t * 3 + 2]),
      x = (B[1] - A[1]) * (C[2] - A[2]) - (B[2] - A[2]) * (C[1] - A[1]),
      y = (B[2] - A[2]) * (C[0] - A[0]) - (B[0] - A[0]) * (C[2] - A[2]),
      z = (B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0]),
      l = Math.hypot(x, y, z) || 1;
    N[t * 3] = x / l;
    N[t * 3 + 1] = y / l;
    N[t * 3 + 2] = z / l;
    for (let k = 0; k < 3; k++) E.set(ix[t * 3 + k] * kn + ix[t * 3 + ((k + 1) % 3)], t * 3 + k);
  }
  const cos = (o, a, b) => {
      const x = a[0] - o[0],
        y = a[1] - o[1],
        z = a[2] - o[2],
        u = b[0] - o[0],
        v = b[1] - o[1],
        w = b[2] - o[2];
      return (x * u + y * v + z * w) / (Math.hypot(x, y, z) * Math.hypot(u, v, w) || 1);
    },
    ad = [];
  for (let t = 0; t < T; t++)
    for (let k = 0; k < 3; k++) {
      const a = ix[t * 3 + k],
        b = ix[t * 3 + ((k + 1) % 3)],
        o = E.get(b * kn + a);
      if (o === undefined) continue;
      const u = (o / 3) | 0;
      if (u <= t) continue;
      const n = N[t * 3] * N[u * 3] + N[t * 3 + 1] * N[u * 3 + 1] + N[t * 3 + 2] * N[u * 3 + 2];
      if (n < 0.94) continue;
      const c = ix[t * 3 + ((k + 2) % 3)],
        d = ix[u * 3 + (((o % 3) + 2) % 3)];
      if (c === d) continue;
      const A = X(a),
        B = X(b),
        C = X(c),
        D = X(d),
        w = Math.max(
          Math.abs(cos(C, B, A)),
          Math.abs(cos(A, C, D)),
          Math.abs(cos(D, A, B)),
          Math.abs(cos(B, D, C)),
        );
      if (w < 0.86) ad.push([w + (1 - n) * 2, t, u, c, a, d, b]);
    }
  ad.sort((x, y) => x[0] - y[0]);
  const us = new Uint8Array(T),
    F = [];
  for (const [, t, u, ...q] of ad)
    if (!us[t] && !us[u]) {
      us[t] = us[u] = 1;
      F.push(q);
    }
  for (let t = 0; t < T; t++) if (!us[t]) F.push([ix[t * 3], ix[t * 3 + 1], ix[t * 3 + 2]]);
  return F;
}
function objYaz(s) {
  const L = [];
  let o = 1,
    uo = 1;
  const f = (x) => +x.toFixed(6);
  for (const m of meshes(s)) {
    const g = m.geometry,
      p = g.attributes.position,
      n = g.attributes.normal,
      u = g.attributes.uv,
      ix = g.index ? g.index.array : Uint32Array.from({ length: p.count }, (_, i) => i);
    L.push("o " + (m.name || "Model").replace(/\s+/g, "_"));
    for (let i = 0; i < p.count; i++) L.push(`v ${f(p.getX(i))} ${f(p.getY(i))} ${f(p.getZ(i))}`);
    if (u) for (let i = 0; i < u.count; i++) L.push(`vt ${f(u.getX(i))} ${f(u.getY(i))}`);
    for (let i = 0; i < n.count; i++) L.push(`vn ${f(n.getX(i))} ${f(n.getY(i))} ${f(n.getZ(i))}`);
    L.push("usemtl " + m.material.name);
    for (const q of dortgen(ix, p))
      L.push("f " + q.map((i) => (u ? `${i + o}/${i + uo}/${i + o}` : `${i + o}//${i + o}`)).join(" "));
    o += p.count;
    if (u) uo += p.count;
  }
  return L.join("\n");
}
export async function exportModel(o, fmt, clips, { name = "model", mm = 150 } = {}) {
  const skel = o.userData.skeleton;
  const safe = name.replace(/[^\p{L}\p{N}_-]+/gu, "_");
  if (fmt === "glb" || fmt === "gltf") {
    if (skel) resetPose(skel.bones[0]);
    const ud = [];
    o.traverse((x) => {
      ud.push([x, x.userData]);
      x.userData = {};
    });
    try {
      const r = await new GLTFExporter().parseAsync(o, {
        binary: fmt === "glb",
        animations: skel ? clips : [],
        maxTextureSize: 4096,
      });
      return fmt === "glb"
        ? [safe + ".glb", new Blob([r], { type: "model/gltf-binary" })]
        : [safe + ".gltf", new Blob([JSON.stringify(r)], { type: "model/gltf+json" })];
    } finally {
      for (const [x, u] of ud) x.userData = u;
    }
  }
  if (fmt === "lod") {
    const f = {},
      ms = meshes(o),
      as = ms.map((m) => m.geometry);
    let not = "";
    try {
      for (const [i, r] of [
        [0, 1],
        [1, 0.5],
        [2, 0.22],
        [3, 0.08],
      ]) {
        let n = 0;
        for (let k = 0; k < ms.length; k++) {
          ms[k].geometry = as[k];
          if (r < 1) await simplify(ms[k], r);
          n += (ms[k].geometry.index?.count || ms[k].geometry.attributes.position.count) / 3;
        }
        const [, b] = await exportModel(o, "glb", clips, { name });
        f[`${safe}_LOD${i}.glb`] = [new Uint8Array(await b.arrayBuffer()), { level: 0 }];
        not += `LOD${i}: ${Math.round(n)} üçgen\n`;
      }
    } finally {
      ms.forEach((m, k) => (m.geometry = as[k]));
    }
    f["ucgen-sayilari.txt"] = strToU8(not);
    return [safe + "_LOD.zip", new Blob([zipSync(f)], { type: "application/zip" })];
  }
  if (fmt === "godot") {
    const [, b] = await exportModel(o, "glb", clips, { name }),
      tek = clips
        .filter((c) => c.userData?.tek || /^(Die|Sit|Stand|PickUp|Jump|Fall|TakeOff|Land)$/.test(c.name))
        .map((c) => c.name);
    return [
      safe + "_Godot.zip",
      new Blob(
        [
          zipSync({
            "model.glb": [new Uint8Array(await b.arrayBuffer()), { level: 0 }],
            "project.godot": strToU8(gPr.replace("__AD__", name.replace(/["\\\n]/g, ""))),
            "sahne.tscn": strToU8(gSc),
            "sahne.gd": strToU8(gGd.replace("__TEK__", () => JSON.stringify(tek))),
          }),
        ],
        { type: "application/zip" },
      ),
    ];
  }
  if (fmt === "fbx") {
    if (skel) resetPose(skel.bones[0]);
    return [
      safe + ".fbx",
      new Blob([await fbx(o, skel ? clips : [], safe)], { type: "application/octet-stream" }),
    ];
  }
  if (fmt === "stl") {
    let N = Math.max(180, Math.min(420, Math.round(mm * 2))),
      s = await solid(bakeStatic(o), N);
    const uc = (g) => {
        let n = 0;
        g.traverse((m) => {
          if (m.isMesh) n += (m.geometry.index?.count || m.geometry.attributes.position.count) / 3;
        });
        return n;
      },
      n0 = uc(s);
    if (n0 > 7e5) s = await solid(bakeStatic(o), Math.max(120, Math.floor(N * Math.sqrt(6e5 / n0))));
    const h = new THREE.Box3().setFromObject(s).getSize(new THREE.Vector3()).y;
    s.rotation.x = Math.PI / 2;
    s.scale.setScalar(mm / h);
    s.updateMatrixWorld(true);
    return [safe + ".stl", new Blob([new STLExporter().parse(s, { binary: true })], { type: "model/stl" })];
  }
  if (fmt === "obj") {
    const s = bakeStatic(o, true),
      f = {},
      mt = new Map();
    let mtl = "";
    for (const m of meshes(s)) {
      const M = m.material;
      if (!mt.has(M)) {
        const n = (M.name || "Malzeme").replace(/\W+/g, "_") + "_" + mt.size;
        mt.set(M, n);
        mtl += `newmtl ${n}\nKd ${M.color.r.toFixed(4)} ${M.color.g.toFixed(4)} ${M.color.b.toFixed(4)}\nPr ${M.roughness ?? 0.6}\nPm ${M.metalness ?? 0}\n`;
        for (const [k, t] of [
          ["map_Kd", "map"],
          ["norm", "normalMap"],
          ["map_Pr", "roughnessMap"],
        ])
          if (M[t]?.image) {
            const fn = `dokular/${n}_${t}.${ext(M[t])}`;
            f[fn] = [await png(M[t]), { level: 0 }];
            mtl += `${k} ${fn}\n`;
          }
        mtl += "\n";
      }
      m.material = M.clone();
      m.material.name = mt.get(M);
    }
    f[safe + ".obj"] = strToU8(`mtllib ${safe}.mtl\n` + objYaz(s));
    f[safe + ".mtl"] = strToU8(mtl);
    return [safe + "_obj.zip", new Blob([zipSync(f)], { type: "application/zip" })];
  }
  if (fmt === "usdz" || fmt === "usd") {
    const s = bakeStatic(o);
    const mm2 = new Map();
    for (const m of meshes(s)) {
      if (!mm2.has(m.material)) {
        const c = new THREE.MeshPhysicalMaterial();
        for (const k of [
          "map",
          "normalMap",
          "roughnessMap",
          "metalnessMap",
          "aoMap",
          "roughness",
          "metalness",
          "opacity",
        ])
          if (m.material[k] != null) c[k] = m.material[k];
        c.color.copy(m.material.color);
        c.name = m.material.name;
        if (m.material.normalScale) c.normalScale.copy(m.material.normalScale);
        if (m.material.alphaTest) {
          c.alphaTest = m.material.alphaTest;
        }
        mm2.set(m.material, c);
      }
      m.material = mm2.get(m.material);
    }
    const r = await new USDZExporter().parseAsync(s, { maxTextureSize: 2048 });
    if (fmt === "usdz") return [safe + ".usdz", new Blob([r], { type: "model/vnd.usdz+zip" })];
    return [
      safe + "_usd.zip",
      new Blob([zipSync(unzipSync(new Uint8Array(r)))], { type: "application/zip" }),
    ];
  }
}
// ---------- İkili FBX 7.4 ----------
class W {
  constructor() {
    this.b = [];
    this.n = 0;
  }
  u8(a) {
    this.b.push(a);
    this.n += a.length;
  }
  out() {
    const r = new Uint8Array(this.n);
    let o = 0;
    for (const a of this.b) {
      r.set(a, o);
      o += a.length;
    }
    return r;
  }
}
const N = (name, props = [], ch = []) => ({ name, props, ch }),
  L = (n) => ({ t: "L", v: n }),
  I = (n) => ({ t: "I", v: n }),
  D = (n) => ({ t: "D", v: n }),
  S = (s) => ({ t: "S", v: s }),
  A = (t, v) => ({ t, v }),
  C = (b) => ({ t: "C", v: b });
const te = new TextEncoder();
function prop(p) {
  let d;
  const mk = (n) => {
    const b = new Uint8Array(n + 1);
    b[0] = p.t.charCodeAt(0);
    return [b, new DataView(b.buffer)];
  };
  switch (p.t) {
    case "L": {
      const [b, v] = mk(8);
      v.setBigInt64(1, BigInt(p.v), true);
      return b;
    }
    case "I": {
      const [b, v] = mk(4);
      v.setInt32(1, p.v, true);
      return b;
    }
    case "D": {
      const [b, v] = mk(8);
      v.setFloat64(1, p.v, true);
      return b;
    }
    case "C": {
      const [b] = mk(1);
      b[1] = p.v ? 1 : 0;
      return b;
    }
    case "S":
    case "R": {
      d = p.t === "S" ? te.encode(p.v) : p.v;
      const b = new Uint8Array(5 + d.length);
      b[0] = p.t.charCodeAt(0);
      new DataView(b.buffer).setUint32(1, d.length, true);
      b.set(d, 5);
      return b;
    }
    case "d":
    case "f":
    case "i":
    case "l": {
      const T = { d: Float64Array, f: Float32Array, i: Int32Array, l: BigInt64Array }[p.t],
        a = p.v instanceof T ? p.v : T.from(p.v),
        raw = new Uint8Array(a.buffer, a.byteOffset, a.byteLength),
        b = new Uint8Array(13 + raw.length);
      b[0] = p.t.charCodeAt(0);
      const v = new DataView(b.buffer);
      v.setUint32(1, a.length, true);
      v.setUint32(5, 0, true);
      v.setUint32(9, raw.length, true);
      b.set(raw, 13);
      return b;
    }
  }
}
function put(w, x) {
  const h = new Uint8Array(13),
    nm = te.encode(x.name);
  w.u8(h);
  w.u8(nm);
  let pl = 0;
  for (const p of x.props) {
    const b = prop(p);
    pl += b.length;
    w.u8(b);
  }
  if (x.ch.length) {
    for (const c of x.ch) put(w, c);
    w.u8(new Uint8Array(13));
  }
  const v = new DataView(h.buffer);
  v.setUint32(0, w.n, true);
  v.setUint32(4, x.props.length, true);
  v.setUint32(8, pl, true);
  h[12] = nm.length;
}
const P7 = (...r) =>
  N(
    "Properties70",
    [],
    r.map((a) =>
      N(
        "P",
        a.map((v, i) =>
          typeof v === "string"
            ? S(v)
            : a[1] === "int" || a[1] === "enum" || a[1] === "bool"
              ? I(v)
              : a[1] === "KTime"
                ? L(v)
                : D(v),
        ),
      ),
    ),
  );
const nmc = (n, c) => S(n + "\u0000\u0001" + c);
const KT = 46186158000;
async function fbx(o, clips, name) {
  let id = 1e6;
  const nid = () => ++id;
  const obj = [],
    con = [];
  const cn = (a, b, p) => con.push(N("C", [S(p ? "OP" : "OO"), L(a), L(b), ...(p ? [S(p)] : [])]));
  const cnt = {};
  const push = (k, n) => {
    cnt[k] = (cnt[k] || 0) + 1;
    obj.push(n);
  };
  o.updateMatrixWorld(true);
  const sk = o.userData.skeleton,
    E = new THREE.Euler(),
    deg = 180 / Math.PI;
  const eul = (q) => {
    E.setFromQuaternion(q, "ZYX");
    return [E.x * deg, E.y * deg, E.z * deg];
  };
  const lcl = (p, r, s) =>
    P7(
      ["Lcl Translation", "Lcl Translation", "", "A", ...p],
      ["Lcl Rotation", "Lcl Rotation", "", "A", ...r],
      ["Lcl Scaling", "Lcl Scaling", "", "A", ...s],
      ["RotationActive", "bool", "", "", 1],
      ["RotationOrder", "enum", "", "", 0],
      ["InheritType", "enum", "", "", 1],
      ["DefaultAttributeIndex", "int", "Integer", "", 0],
    );
  const bid = new Map();
  if (sk) {
    for (const b of sk.bones) {
      const i = nid();
      bid.set(b, i);
    }
    for (const b of sk.bones) {
      const a = nid();
      push(
        "NodeAttribute",
        N(
          "NodeAttribute",
          [L(a), nmc(b.name, "NodeAttribute"), S("LimbNode")],
          [N("TypeFlags", [S("Skeleton")])],
        ),
      );
      push(
        "Model",
        N(
          "Model",
          [L(bid.get(b)), nmc(b.name, "Model"), S("LimbNode")],
          [
            N("Version", [I(232)]),
            lcl(b.position.toArray(), eul(b.quaternion), b.scale.toArray()),
            N("Culling", [S("CullingOff")]),
          ],
        ),
      );
      cn(a, bid.get(b));
      cn(bid.get(b), bid.get(b.parent) || 0);
    }
  }
  const matId = new Map(),
    texId = new Map(),
    pose = [];
  for (const m of meshes(o)) {
    const g = m.geometry,
      p = g.attributes.position,
      n = g.attributes.normal,
      uv = g.attributes.uv,
      ix = g.index ? g.index.array : Uint32Array.from({ length: p.count }, (_, i) => i),
      gi = nid(),
      mi = nid(),
      M = [].concat(m.material)[0];
    const mw = m.matrixWorld,
      v = new THREE.Vector3(),
      nm = new THREE.Matrix3().getNormalMatrix(mw);
    const V = new Float64Array(p.count * 3),
      No = new Float64Array(p.count * 3);
    for (let i = 0; i < p.count; i++) {
      v.fromBufferAttribute(p, i)
        .applyMatrix4(mw)
        .toArray(V, i * 3);
      if (n)
        v.fromBufferAttribute(n, i)
          .applyMatrix3(nm)
          .normalize()
          .toArray(No, i * 3);
    }
    const pv = [],
      ui = [];
    for (const q of dortgen(ix, p))
      q.forEach((i, k) => {
        ui.push(i);
        pv.push(k === q.length - 1 ? ~i : i);
      });
    const ch = [
      N("GeometryVersion", [I(124)]),
      N("Vertices", [A("d", V)]),
      N("PolygonVertexIndex", [A("i", Int32Array.from(pv))]),
    ];
    if (n)
      ch.push(
        N(
          "LayerElementNormal",
          [I(0)],
          [
            N("Version", [I(101)]),
            N("Name", [S("")]),
            N("MappingInformationType", [S("ByVertice")]),
            N("ReferenceInformationType", [S("Direct")]),
            N("Normals", [A("d", No)]),
          ],
        ),
      );
    if (uv) {
      const fl = !M.map || M.map.flipY === false,
        U = new Float64Array(uv.count * 2);
      for (let i = 0; i < uv.count; i++) {
        U[i * 2] = uv.getX(i);
        U[i * 2 + 1] = fl ? 1 - uv.getY(i) : uv.getY(i);
      }
      ch.push(
        N(
          "LayerElementUV",
          [I(0)],
          [
            N("Version", [I(101)]),
            N("Name", [S("UVMap")]),
            N("MappingInformationType", [S("ByPolygonVertex")]),
            N("ReferenceInformationType", [S("IndexToDirect")]),
            N("UV", [A("d", U)]),
            N("UVIndex", [A("i", Int32Array.from(ui))]),
          ],
        ),
      );
    }
    ch.push(
      N(
        "LayerElementMaterial",
        [I(0)],
        [
          N("Version", [I(101)]),
          N("Name", [S("")]),
          N("MappingInformationType", [S("AllSame")]),
          N("ReferenceInformationType", [S("IndexToDirect")]),
          N("Materials", [A("i", [0])]),
        ],
      ),
    );
    const le = (t) => N("LayerElement", [], [N("Type", [S(t)]), N("TypedIndex", [I(0)])]);
    ch.push(
      N(
        "Layer",
        [I(0)],
        [
          N("Version", [I(100)]),
          ...(n ? [le("LayerElementNormal")] : []),
          ...(uv ? [le("LayerElementUV")] : []),
          le("LayerElementMaterial"),
        ],
      ),
    );
    push("Geometry", N("Geometry", [L(gi), nmc(m.name || "Mesh", "Geometry"), S("Mesh")], ch));
    push(
      "Model",
      N(
        "Model",
        [L(mi), nmc(m.name || "Mesh", "Model"), S("Mesh")],
        [
          N("Version", [I(232)]),
          lcl([0, 0, 0], [0, 0, 0], [1, 1, 1]),
          N("Shading", [C(true)]),
          N("Culling", [S("CullingOff")]),
        ],
      ),
    );
    cn(gi, mi);
    cn(mi, 0);
    pose.push([mi, new THREE.Matrix4()]);
    if (!matId.has(M)) {
      const k = nid();
      matId.set(M, k);
      const c = M.color || new THREE.Color(1, 1, 1),
        cc = M.map ? [1, 1, 1] : [c.r, c.g, c.b],
        sh = 1 - (M.roughnessMap ? 0.55 : (M.roughness ?? 0.6));
      push(
        "Material",
        N(
          "Material",
          [L(k), nmc(M.name || "Malzeme", "Material"), S("")],
          [
            N("Version", [I(102)]),
            N("ShadingModel", [S("phong")]),
            N("MultiLayer", [I(0)]),
            P7(
              ["DiffuseColor", "Color", "", "A", ...cc],
              ["DiffuseFactor", "Number", "", "A", 1],
              ["SpecularColor", "Color", "", "A", 0.2, 0.2, 0.2],
              ["Shininess", "Number", "", "A", Math.pow(sh * 10, 2)],
              ["ShininessExponent", "Number", "", "A", Math.pow(sh * 10, 2)],
              ["ReflectionFactor", "Number", "", "A", M.metalnessMap ? 0 : M.metalness || 0],
            ),
          ],
        ),
      );
      for (const [t, pr] of [
        ["map", "DiffuseColor"],
        ["normalMap", "NormalMap"],
        ["roughnessMap", "ShininessExponent"],
      ]) {
        const T = M[t];
        if (!T?.image || (t === "roughnessMap" && true && !T)) continue;
        const key = T.uuid;
        if (!texId.has(key)) {
          const ti = nid(),
            vi = nid(),
            fn = `${(M.name || "doku").replace(/\W+/g, "_")}_${t}.${ext(T)}`;
          let src = T;
          if (t === "map" && M.map && (c.r < 0.995 || c.g < 0.995 || c.b < 0.995 || c.r > 1.005)) {
            const q = document.createElement("canvas");
            q.width = T.image.width;
            q.height = T.image.height;
            const x = q.getContext("2d");
            x.drawImage(T.image, 0, 0);
            const d = x.getImageData(0, 0, q.width, q.height),
              a = d.data,
              lut = [c.r, c.g, c.b].map((k) => {
                const l = new Uint8ClampedArray(256);
                for (let i = 0; i < 256; i++)
                  l[i] = Math.pow(Math.min(1, Math.pow(i / 255, 2.2) * k), 1 / 2.2) * 255;
                return l;
              });
            for (let i = 0; i < a.length; i += 4) {
              a[i] = lut[0][a[i]];
              a[i + 1] = lut[1][a[i + 1]];
              a[i + 2] = lut[2][a[i + 2]];
            }
            x.putImageData(d, 0, 0);
            src = { image: q, userData: T.userData };
          }
          push(
            "Video",
            N(
              "Video",
              [L(vi), nmc(fn, "Video"), S("Clip")],
              [
                N("Type", [S("Clip")]),
                P7(["Path", "KString", "XRefUrl", "", fn]),
                N("UseMipMap", [I(0)]),
                N("Filename", [S(fn)]),
                N("RelativeFilename", [S(fn)]),
                N("Content", [{ t: "R", v: await png(src) }]),
              ],
            ),
          );
          push(
            "Texture",
            N(
              "Texture",
              [L(ti), nmc(fn, "Texture"), S("")],
              [
                N("Type", [S("TextureVideoClip")]),
                N("Version", [I(202)]),
                N("TextureName", [nmc(fn, "Texture")]),
                P7(["UVSet", "KString", "", "", "UVMap"], ["UseMaterial", "bool", "", "", 1]),
                N("Media", [nmc(fn, "Video")]),
                N("FileName", [S(fn)]),
                N("RelativeFilename", [S(fn)]),
                N("ModelUVTranslation", [D(0), D(0)]),
                N("ModelUVScaling", [D(1), D(1)]),
                N("Texture_Alpha_Source", [S(M.alphaTest ? "Black" : "None")]),
                N("Cropping", [I(0), I(0), I(0), I(0)]),
              ],
            ),
          );
          cn(vi, ti);
          texId.set(key, ti);
        }
        if (t !== "roughnessMap") cn(texId.get(key), k, pr);
        if (t === "map" && M.alphaTest) cn(texId.get(key), k, "TransparentColor");
      }
    }
    cn(matId.get(M), mi);
    if (m.isSkinnedMesh) {
      const si = g.attributes.skinIndex,
        sw = g.attributes.skinWeight,
        by = sk.bones.map(() => [[], []]);
      for (let i = 0; i < p.count; i++)
        for (let k = 0; k < 4; k++) {
          const w = sw.getComponent(i, k);
          if (w > 1e-4) {
            const b = si.getComponent(i, k);
            by[b][0].push(i);
            by[b][1].push(w);
          }
        }
      const s = nid();
      push(
        "Deformer",
        N(
          "Deformer",
          [L(s), nmc("Skin", "Deformer"), S("Skin")],
          [N("Version", [I(101)]), N("Link_DeformAcuracy", [D(50)])],
        ),
      );
      cn(s, gi);
      by.forEach(([a, w], b) => {
        if (!a.length) return;
        const c = nid();
        const bw = sk.bones[b].matrixWorld;
        push(
          "Deformer",
          N(
            "Deformer",
            [L(c), nmc(sk.bones[b].name, "SubDeformer"), S("Cluster")],
            [
              N("Version", [I(100)]),
              N("UserData", [S(""), S("")]),
              N("Indexes", [A("i", a)]),
              N("Weights", [A("d", w)]),
              N("Transform", [A("d", bw.clone().invert().elements)]),
              N("TransformLink", [A("d", bw.elements)]),
            ],
          ),
        );
        cn(c, s);
        cn(bid.get(sk.bones[b]), c);
      });
    }
  }
  if (sk) for (const b of sk.bones) pose.push([bid.get(b), b.matrixWorld]);
  if (sk)
    push(
      "Pose",
      N(
        "Pose",
        [L(nid()), nmc("BindPose", "Pose"), S("BindPose")],
        [
          N("Type", [S("BindPose")]),
          N("Version", [I(100)]),
          N("NbPoseNodes", [I(pose.length)]),
          ...pose.map(([i, m]) => N("PoseNode", [], [N("Node", [L(i)]), N("Matrix", [A("d", m.elements)])])),
        ],
      ),
    );
  const takes = [];
  for (const cl of clips) {
    const s = nid(),
      l = nid(),
      T1 = Math.round(cl.duration * KT);
    push(
      "AnimationStack",
      N(
        "AnimationStack",
        [L(s), nmc(cl.name, "AnimStack"), S("")],
        [
          P7(
            ["LocalStart", "KTime", "Time", "", 0],
            ["LocalStop", "KTime", "Time", "", T1],
            ["ReferenceStart", "KTime", "Time", "", 0],
            ["ReferenceStop", "KTime", "Time", "", T1],
          ),
        ],
      ),
    );
    push("AnimationLayer", N("AnimationLayer", [L(l), nmc("Katman", "AnimLayer"), S("")]));
    cn(l, s);
    takes.push([cl.name, T1]);
    for (const t of cl.tracks) {
      const dot = t.name.lastIndexOf("."),
        b = sk.bones.find((x) => x.name === t.name.slice(0, dot)),
        rot = t.name.endsWith("quaternion");
      if (!b) continue;
      const K = t.times.length,
        ax = [new Float32Array(K), new Float32Array(K), new Float32Array(K)];
      const q = new THREE.Quaternion();
      let pr = null;
      for (let i = 0; i < K; i++) {
        let e;
        if (rot) {
          e = eul(q.fromArray(t.values, i * 4));
          if (pr) {
            const alt = [e[0] + 180, 180 - e[1], e[2] + 180];
            const fix = (r) => r.map((x, k) => x + 360 * Math.round((pr[k] - x) / 360)),
              ds = (r) => r.reduce((s, x, k) => s + Math.abs(x - pr[k]), 0);
            const a = fix(e),
              c = fix(alt);
            e = ds(a) <= ds(c) ? a : c;
          }
          pr = e;
        } else e = [t.values[i * 3], t.values[i * 3 + 1], t.values[i * 3 + 2]];
        for (let k = 0; k < 3; k++) ax[k][i] = e[k];
      }
      const c = nid(),
        P = rot ? "R" : "T";
      push(
        "AnimationCurveNode",
        N(
          "AnimationCurveNode",
          [L(c), nmc(P, "AnimCurveNode"), S("")],
          [
            P7(
              ["d|X", "Number", "", "A", ax[0][0]],
              ["d|Y", "Number", "", "A", ax[1][0]],
              ["d|Z", "Number", "", "A", ax[2][0]],
            ),
          ],
        ),
      );
      cn(c, l);
      cn(c, bid.get(b), rot ? "Lcl Rotation" : "Lcl Translation");
      const kt = BigInt64Array.from(t.times, (x) => BigInt(Math.round(x * KT)));
      ["X", "Y", "Z"].forEach((d, k) => {
        const u = nid();
        push(
          "AnimationCurve",
          N(
            "AnimationCurve",
            [L(u), nmc("", "AnimCurve"), S("")],
            [
              N("Default", [D(ax[k][0])]),
              N("KeyVer", [I(4008)]),
              N("KeyTime", [A("l", kt)]),
              N("KeyValueFloat", [A("f", ax[k])]),
              N("KeyAttrFlags", [A("i", [24836])]),
              N("KeyAttrDataFloat", [A("f", [0, 0, 0, 0])]),
              N("KeyAttrRefCount", [A("i", [K])]),
            ],
          ),
        );
        cn(u, c, "d|" + d);
      });
    }
  }
  const dt = new Date(),
    tot = Object.values(cnt).reduce((a, b) => a + b, 0) + 1;
  const top = [
    N(
      "FBXHeaderExtension",
      [],
      [
        N("FBXHeaderVersion", [I(1003)]),
        N("FBXVersion", [I(7400)]),
        N("EncryptionType", [I(0)]),
        N(
          "CreationTimeStamp",
          [],
          [
            N("Version", [I(1000)]),
            N("Year", [I(dt.getFullYear())]),
            N("Month", [I(dt.getMonth() + 1)]),
            N("Day", [I(dt.getDate())]),
            N("Hour", [I(dt.getHours())]),
            N("Minute", [I(dt.getMinutes())]),
            N("Second", [I(dt.getSeconds())]),
            N("Millisecond", [I(0)]),
          ],
        ),
        N("Creator", [S("Model Uretme")]),
      ],
    ),
    N("FileId", [
      {
        t: "R",
        v: new Uint8Array([
          0x28, 0xb3, 0x2a, 0xeb, 0xb6, 0x24, 0xcc, 0xc2, 0xbf, 0xc8, 0xb0, 0x2a, 0xa9, 0x2b, 0xfc, 0xf1,
        ]),
      },
    ]),
    N("CreationTime", [S("1970-01-01 10:00:00:000")]),
    N("Creator", [S("Model Uretme")]),
    N(
      "GlobalSettings",
      [],
      [
        N("Version", [I(1000)]),
        P7(
          ["UpAxis", "int", "Integer", "", 1],
          ["UpAxisSign", "int", "Integer", "", 1],
          ["FrontAxis", "int", "Integer", "", 2],
          ["FrontAxisSign", "int", "Integer", "", 1],
          ["CoordAxis", "int", "Integer", "", 0],
          ["CoordAxisSign", "int", "Integer", "", 1],
          ["OriginalUpAxis", "int", "Integer", "", -1],
          ["OriginalUpAxisSign", "int", "Integer", "", 1],
          ["UnitScaleFactor", "double", "Number", "", 100],
          ["OriginalUnitScaleFactor", "double", "Number", "", 100],
          ["TimeMode", "enum", "", "", 11],
          ["TimeSpanStart", "KTime", "Time", "", 0],
          ["TimeSpanStop", "KTime", "Time", "", takes[0]?.[1] || KT],
          ["CustomFrameRate", "double", "Number", "", 24],
        ),
      ],
    ),
    N(
      "Documents",
      [],
      [
        N("Count", [I(1)]),
        N(
          "Document",
          [L(nid()), S("Sahne"), S("Scene")],
          [
            P7(
              ["SourceObject", "object", "", ""],
              ["ActiveAnimStackName", "KString", "", "", takes[0]?.[0] || ""],
            ),
            N("RootNode", [L(0)]),
          ],
        ),
      ],
    ),
    N("References", []),
    N(
      "Definitions",
      [],
      [
        N("Version", [I(100)]),
        N("Count", [I(tot)]),
        N("ObjectType", [S("GlobalSettings")], [N("Count", [I(1)])]),
        ...Object.entries(cnt).map(([k, c]) => N("ObjectType", [S(k)], [N("Count", [I(c)])])),
      ],
    ),
    N("Objects", [], obj),
    N("Connections", [], con),
    N(
      "Takes",
      [],
      [
        N("Current", [S("")]),
        ...takes.map(([n, t]) =>
          N(
            "Take",
            [S(n)],
            [N("FileName", [S(n + ".tak")]), N("LocalTime", [L(0), L(t)]), N("ReferenceTime", [L(0), L(t)])],
          ),
        ),
      ],
    ),
  ];
  const w = new W();
  const hd = new Uint8Array(27);
  hd.set(te.encode("Kaydara FBX Binary  \x00\x1a\x00"));
  new DataView(hd.buffer).setUint32(23, 7400, true);
  w.u8(hd);
  for (const t of top) {
    if ((t.name === "References" || t.name === "Takes") && !t.ch.length) t.ch = [];
    put(w, t);
  }
  w.u8(new Uint8Array(13));
  w.u8(
    new Uint8Array([
      0xfa, 0xbc, 0xab, 0x09, 0xd0, 0xc8, 0xd4, 0x66, 0xb1, 0x76, 0xfb, 0x83, 0x1c, 0xf7, 0x26, 0x7e,
    ]),
  );
  w.u8(new Uint8Array(4));
  let pad = 16 - (w.n % 16) || 16;
  w.u8(new Uint8Array(pad));
  const vr = new Uint8Array(4);
  new DataView(vr.buffer).setUint32(0, 7400, true);
  w.u8(vr);
  w.u8(new Uint8Array(120));
  w.u8(
    new Uint8Array([
      0xf8, 0x5a, 0x8c, 0x6a, 0xde, 0xf5, 0xd9, 0x7e, 0xec, 0xe9, 0x0c, 0xe3, 0x75, 0x8f, 0x29, 0x0b,
    ]),
  );
  return w.out();
}
