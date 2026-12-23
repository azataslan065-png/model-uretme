// Modelden bölge ayırıp oynatma: seçilen hacim düzlemlerle kesilir, kesik yerler kapatılır, eklem ve hareket eklenir
import * as THREE from "three";
import { storeRest, resetPose } from "./rig.js";
const V = THREE.Vector3;
const YON = {
  on: [
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1],
  ],
  arka: [
    [-1, 0, 0],
    [0, 1, 0],
    [0, 0, -1],
  ],
  sag: [
    [0, 0, -1],
    [0, 1, 0],
    [1, 0, 0],
  ],
  sol: [
    [0, 0, 1],
    [0, 1, 0],
    [-1, 0, 0],
  ],
  ust: [
    [1, 0, 0],
    [0, 0, -1],
    [0, 1, 0],
  ],
};
export const eksenler = (y) => YON[y].map((a) => new V(...a));
export const TIP = {
  kapi: "Kapı (yana açılır)",
  kapak: "Kapak (yukarı ya da aşağı açılır)",
  cekmece: "Çekmece (öne çıkar)",
  tekerlek: "Tekerlek, pervane (döner)",
  salla: "Kol, kuyruk (sallanır)",
};
const DERIN = { kapi: 0.08, kapak: 0.08, cekmece: 0.6, tekerlek: 0.25, salla: 1 };
export const derinlik = (t) => DERIN[t];
// köşe: konum3 normal3 uv2 kemik1
const St = 9;
function kes(A, n, d, ic, dis, seg) {
  const a = [0, 0, 0];
  for (let t = 0; t < A.length; t += St * 3) {
    let m = 0;
    for (let k = 0; k < 3; k++) {
      const o = t + k * St;
      a[k] = A[o] * n.x + A[o + 1] * n.y + A[o + 2] * n.z - d;
      if (a[k] <= 0) m |= 1 << k;
    }
    if (m === 7) {
      for (let i = 0; i < St * 3; i++) ic.push(A[t + i]);
      continue;
    }
    if (!m) {
      for (let i = 0; i < St * 3; i++) dis.push(A[t + i]);
      continue;
    }
    const I = [],
      D = [],
      q = [];
    for (let k = 0; k < 3; k++) {
      const o = t + k * St,
        o2 = t + ((k + 1) % 3) * St,
        x = a[k],
        y = a[(k + 1) % 3],
        p = A.slice(o, o + St);
      (x <= 0 ? I : D).push(p);
      if (x <= 0 !== y <= 0) {
        // ortak kenar iki üçgende aynı noktayı versin
        let s = o,
          e = o2,
          u = x,
          w = y;
        if (A[s] > A[e] || (A[s] === A[e] && (A[s + 1] > A[e + 1] || (A[s + 1] === A[e + 1] && A[s + 2] > A[e + 2])))) {
          s = o2;
          e = o;
          u = y;
          w = x;
        }
        const f = u / (u - w),
          c = new Array(St);
        for (let i = 0; i < St; i++) c[i] = A[s + i] + (A[e + i] - A[s + i]) * f;
        c[8] = A[o + 8];
        I.push(c);
        D.push(c);
        q.push([c, x <= 0]);
      }
    }
    for (const [L, O] of [
      [I, ic],
      [D, dis],
    ])
      for (let i = 1; i + 1 < L.length; i++) O.push(...L[0], ...L[i], ...L[i + 1]);
    if (q.length === 2) {
      const [c1, c2] = q[0][1] ? [q[0][0], q[1][0]] : [q[1][0], q[0][0]];
      seg.push(c1, c2);
    }
  }
}
// parçaları halkaya bağla, kapağı üçgenle
function kapat(seg, n, eps) {
  const key = (p) => Math.round(p[0] / eps) + "_" + Math.round(p[1] / eps) + "_" + Math.round(p[2] / eps),
    M = new Map();
  for (let i = 0; i < seg.length; i += 2) {
    const a = key(seg[i]),
      b = key(seg[i + 1]);
    if (a === b) continue;
    (M.get(a) || M.set(a, []).get(a)).push([b, seg[i]]);
  }
  const u = new V(Math.abs(n.x) > 0.7 ? 0 : 1, Math.abs(n.x) > 0.7 ? 1 : 0, 0).cross(n).normalize(),
    v = n.clone().cross(u),
    H = [];
  for (const [a] of M) {
    while (M.get(a)?.length) {
      const l = [];
      let c = a,
        ok = false;
      for (let g = 0; g < 1e5; g++) {
        const z = M.get(c);
        if (!z?.length) break;
        const [b, p] = z.pop();
        l.push(p);
        c = b;
        if (c === a) {
          ok = true;
          break;
        }
      }
      if (ok && l.length > 2) {
        const P = l.map(
          (p) => new THREE.Vector2(p[0] * u.x + p[1] * u.y + p[2] * u.z, p[0] * v.x + p[1] * v.y + p[2] * v.z),
        );
        H.push({ l, P, al: THREE.ShapeUtils.area(P) });
      }
    }
  }
  if (!H.length) return [];
  const en = Math.max(...H.map((h) => Math.abs(h.al))),
    L = H.filter((h) => Math.abs(h.al) > en * 1e-5),
    is = Math.sign(L.reduce((a, h) => a + h.al, 0)) || 1,
    dis = L.filter((h) => Math.sign(h.al) === is),
    del = L.filter((h) => Math.sign(h.al) !== is);
  const icde = (p, P) => {
    let c = false;
    for (let i = 0, j = P.length - 1; i < P.length; j = i++)
      if (P[i].y > p.y !== P[j].y > p.y && p.x < ((P[j].x - P[i].x) * (p.y - P[i].y)) / (P[j].y - P[i].y) + P[i].x)
        c = !c;
    return c;
  };
  for (const d of dis) d.d = [];
  for (const h of del) {
    const b = dis
      .filter((d) => Math.abs(d.al) > Math.abs(h.al) && icde(h.P[0], d.P))
      .sort((a, b) => Math.abs(a.al) - Math.abs(b.al))[0];
    b?.d.push(h);
  }
  const O = [];
  for (const d of dis) {
    let T;
    try {
      T = THREE.ShapeUtils.triangulateShape(
        d.P.slice(),
        d.d.map((h) => h.P.slice()),
      );
    } catch {
      continue;
    }
    const q = [...d.l, ...d.d.flatMap((h) => h.l)],
      q2 = [...d.P, ...d.d.flatMap((h) => h.P)];
    for (let [a, b, c] of T) {
      if (!q[a] || !q[b] || !q[c]) continue;
      if ((q2[b].x - q2[a].x) * (q2[c].y - q2[a].y) - (q2[c].x - q2[a].x) * (q2[b].y - q2[a].y) < 0) [b, c] = [c, b];
      for (const i of [a, b, c]) {
        const p = q[i];
        O.push(p[0], p[1], p[2], n.x, n.y, n.z, 0, 0, p[8]);
      }
    }
  }
  return O;
}
const duzle = (m, bi) => {
  let g = m.geometry;
  if (g.index) g = g.toNonIndexed();
  m.updateWorldMatrix(true, false);
  const p = g.attributes.position,
    n = g.attributes.normal,
    u = g.attributes.uv,
    s = g.attributes.skinIndex,
    A = new Array(p.count * St),
    v = new V(),
    N = new THREE.Matrix3().getNormalMatrix(m.matrixWorld);
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    if (!m.isSkinnedMesh) v.applyMatrix4(m.matrixWorld);
    A[i * St] = v.x;
    A[i * St + 1] = v.y;
    A[i * St + 2] = v.z;
    if (n) v.fromBufferAttribute(n, i);
    else v.set(0, 1, 0);
    if (!m.isSkinnedMesh) v.applyMatrix3(N).normalize();
    A[i * St + 3] = v.x;
    A[i * St + 4] = v.y;
    A[i * St + 5] = v.z;
    A[i * St + 6] = u ? u.getX(i) : 0;
    A[i * St + 7] = u ? u.getY(i) : 0;
    A[i * St + 8] = s ? s.getX(i) : bi;
  }
  return A;
};
// seçim: {yon, r:[x0,y0,x1,y1] (yön ekseninde, dünya birimi), derin:0..1, tip, kenar:'sol'|'sag'|'ust'|'alt'}
export function bolge(o, s) {
  const [R, U, D] = eksenler(s.yon),
    [x0, y0, x1, y1] = s.r,
    bb = new THREE.Box3().setFromObject(o),
    v = new V(),
    k = [];
  for (let i = 0; i < 8; i++)
    k.push(new V(i & 1 ? bb.max.x : bb.min.x, i & 2 ? bb.max.y : bb.min.y, i & 4 ? bb.max.z : bb.min.z).dot(D));
  const kal = Math.max(...k) - Math.min(...k);
  let on = -1e9;
  o.traverse((m) => {
    if (!m.isMesh || m.userData.tel) return;
    const p = m.geometry.attributes.position;
    m.updateWorldMatrix(true, false);
    for (let i = 0; i < p.count; i++) {
      v.fromBufferAttribute(p, i);
      if (!m.isSkinnedMesh) v.applyMatrix4(m.matrixWorld);
      const x = v.dot(R),
        y = v.dot(U);
      if (x >= x0 && x <= x1 && y >= y0 && y <= y1) on = Math.max(on, v.dot(D));
    }
  });
  if (on < -1e8) on = Math.max(...k);
  return { on, arka: on - Math.max(kal * 0.01, kal * s.derin), kal, R, U, D };
}
export function ayir(o, s) {
  const ud = o.userData;
  if (ud.skeleton) {
    if (ud.rig !== "ozel") throw { kul: "Canlı iskeleti olan modelde parça ayrılamaz." };
    resetPose(ud.skeleton.bones[0]);
    o.updateMatrixWorld(true);
  }
  const { on, arka, kal, R, U, D } = bolge(o, s),
    [x0, y0, x1, y1] = s.r,
    e = kal * 1.7e-5,
    P = [];
  if (x1 - x0 < 1e-6 || y1 - y0 < 1e-6) throw { kul: "Seçim çok küçük." };
  P.push([D.clone().negate(), -arka + e * 1.3]);
  if (s.tip === "tekerlek") {
    const cx = (x0 + x1) / 2,
      cy = (y0 + y1) / 2,
      a = (x1 - x0) / 2,
      b = (y1 - y0) / 2;
    for (let i = 0; i < 28; i++) {
      const t = ((i + 0.37) / 28) * Math.PI * 2,
        nx = Math.cos(t) * b,
        ny = Math.sin(t) * a,
        l = Math.hypot(nx, ny),
        n = R.clone()
          .multiplyScalar(nx / l)
          .addScaledVector(U, ny / l);
      P.push([n, (cx * nx + cy * ny + a * b) / l + e * (1 + i * 0.01)]);
    }
  } else
    P.push(
      [R.clone(), x1 + e],
      [R.clone().negate(), -x0 + e * 1.1],
      [U.clone(), y1 + e * 0.9],
      [U.clone().negate(), -y0 + e * 1.2],
    );
  const ms = [];
  o.traverse((m) => {
    if (m.isMesh && !m.userData.tel) ms.push(m);
  });
  const eski = ud.skeleton?.bones || [],
    nb = eski.length || 1,
    by = [],
    eps = kal * 2e-6;
  let parcaSay = 0,
    oy = new Map();
  for (const m of ms) {
    const mt = m.userData.asil || m.material;
    let A = duzle(m, 0),
      C = [];
    const G = []; // önce kutuya hiç değmeyen üçgenleri ele
    const kalan = [];
    for (let t = 0; t < A.length; t += St * 3) {
      let di = false;
      for (const [n, d] of P) {
        let h = true;
        for (let k = 0; k < 3; k++)
          if (A[t + k * St] * n.x + A[t + k * St + 1] * n.y + A[t + k * St + 2] * n.z <= d) {
            h = false;
            break;
          }
        if (h) {
          di = true;
          break;
        }
      }
      const L = di ? G : kalan;
      for (let i = 0; i < St * 3; i++) L.push(A[t + i]);
    }
    A = kalan;
    for (const [n, d] of P) {
      if (!A.length && !C.length) break;
      const seg = [],
        a = [],
        c = [];
      kes(A, n, d, a, G, seg);
      kes(C, n, d, c, [], seg);
      A = a;
      C = c;
      const K = kapat(seg, n, eps);
      for (const x of K) C.push(x);
    }
    for (let t = 8; t < A.length; t += St * 3) oy.set(A[t], (oy.get(A[t]) || 0) + 1);
    parcaSay += A.length / St / 3;
    by.push({ m, mt, G, A, C, uv: !!m.geometry.attributes.uv });
  }
  if (parcaSay < 1) throw { kul: "Seçtiğin yerde modelin yüzeyi yok. Kutuyu modelin üstüne getir." };
  if (!by.some((b) => b.G.length)) throw { kul: "Seçim modelin tamamını kapsıyor. Daha küçük bir bölge seç." };
  const ust = [...oy].sort((a, b) => b[1] - a[1])[0]?.[0] || 0;
  // iskeleti yeniden kur
  const B = [],
    W = eski.length ? eski.map((b) => b.getWorldPosition(new V())) : [new V()],
    ad = new Set();
  if (eski.length)
    eski.forEach((b, i) => {
      const x = new THREE.Bone();
      x.name = b.name;
      x.position.copy(b.position);
      x.quaternion.copy(b.quaternion);
      B.push(x);
      const p = eski.indexOf(b.parent);
      if (p >= 0) B[p].add(x);
      ad.add(b.name);
    });
  else {
    const x = new THREE.Bone();
    x.name = "kok";
    B.push(x);
    ad.add("kok");
  }
  const no = (ud.klipler || []).length + 1;
  let bn = "parca_" + no;
  while (ad.has(bn)) bn += "x";
  const kn = s.kenar,
    cx = (x0 + x1) / 2,
    cy = (y0 + y1) / 2,
    nok = (a, b, c) => R.clone().multiplyScalar(a).addScaledVector(U, b).addScaledVector(D, c);
  let pv, kan;
  const ac = s.aci || 100;
  if (s.tip === "kapi") {
    const sol = kn !== "sag";
    pv = nok(sol ? x0 : x1, cy, on);
    kan = { tip: "don", eksen: U.toArray(), aci: sol ? -ac : ac };
  } else if (s.tip === "kapak") {
    const u = kn !== "alt";
    pv = nok(cx, u ? y1 : y0, on);
    kan = { tip: "don", eksen: R.toArray(), aci: u ? -ac : ac };
  } else if (s.tip === "cekmece") {
    pv = nok(cx, cy, on);
    kan = {
      tip: "kay",
      eksen: [0, 1, 0],
      yol: D.clone()
        .multiplyScalar((on - arka) * 0.8)
        .toArray(),
    };
  } else if (s.tip === "tekerlek") {
    pv = nok(cx, cy, (on + arka) / 2);
    kan = { tip: "don", eksen: D.toArray(), aci: -360 };
  } else {
    pv = nok(kn === "sol" ? x0 : kn === "sag" ? x1 : cx, kn === "ust" ? y1 : kn === "alt" ? y0 : cy, (on + arka) / 2);
    kan = { tip: "salla", eksen: D.toArray(), aci: s.aci || 25 };
  }
  const b = new THREE.Bone();
  b.name = bn;
  b.position.copy(pv).sub(W[ust]);
  B[ust].add(b);
  B.push(b);
  const nI = B.length - 1;
  const grp = new THREE.Group();
  grp.name = o.name;
  grp.add(B[0]);
  grp.updateMatrixWorld(true);
  const sk = new THREE.Skeleton(B);
  const yap = (L, mt, adi, uv) => {
    if (!L.length) return;
    const n = L.length / St,
      p = new Float32Array(n * 3),
      q = new Float32Array(n * 3),
      u = new Float32Array(n * 2),
      si = new Uint16Array(n * 4),
      sw = new Float32Array(n * 4);
    for (let i = 0; i < n; i++) {
      p.set([L[i * St], L[i * St + 1], L[i * St + 2]], i * 3);
      const l = Math.hypot(L[i * St + 3], L[i * St + 4], L[i * St + 5]) || 1;
      q.set([L[i * St + 3] / l, L[i * St + 4] / l, L[i * St + 5] / l], i * 3);
      u[i * 2] = L[i * St + 6];
      u[i * 2 + 1] = L[i * St + 7];
      si[i * 4] = Math.round(L[i * St + 8]);
      sw[i * 4] = 1;
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.BufferAttribute(p, 3));
    g.setAttribute("normal", new THREE.BufferAttribute(q, 3));
    if (uv) g.setAttribute("uv", new THREE.BufferAttribute(u, 2));
    g.setAttribute("skinIndex", new THREE.BufferAttribute(si, 4));
    g.setAttribute("skinWeight", new THREE.BufferAttribute(sw, 4));
    const m = new THREE.SkinnedMesh(g, mt);
    m.name = adi;
    m.frustumCulled = false;
    grp.add(m);
    m.bind(sk, new THREE.Matrix4());
  };
  const icM =
      ms.map((m) => m.userData.asil || m.material).find((m) => m.name === "Ic_yuzey") ||
      Object.assign(new THREE.MeshStandardMaterial({ color: s.icRenk || "#4a4440", roughness: 0.85 }), {
        name: "Ic_yuzey",
      }),
    ic = [];
  for (const x of by) {
    const yeni = (L) => {
      for (let i = 8; i < L.length; i += St) L[i] = nI;
    };
    const bk = x.C.slice();
    yeni(x.A); // gövdedeki karşı yüz: kapağın tersi
    for (let t = 0; t < bk.length; t += St * 3) {
      const a = bk.slice(t + St, t + 2 * St),
        c = bk.slice(t + 2 * St, t + 3 * St);
      for (let i = 0; i < St; i++) {
        bk[t + St + i] = c[i];
        bk[t + 2 * St + i] = a[i];
      }
      for (let k = 0; k < 3; k++) for (let i = 3; i < 6; i++) bk[t + k * St + i] *= -1;
    }
    yeni(x.C);
    const T = x.G;
    for (const v of x.A) T.push(v);
    if (x.mt === icM) {
      for (const v of x.C) T.push(v);
      for (const v of bk) T.push(v);
      yap(T, x.mt, x.m.name, x.uv);
    } else {
      yap(T, x.mt, x.m.name, x.uv);
      for (const v of x.C) ic.push(v);
      for (const v of bk) ic.push(v);
    }
  }
  const var_ = grp.children.find((m) => m.material === icM);
  if (ic.length) {
    yap(ic, icM, "Ic_yuzey" + (var_ ? "_" + no : ""), false);
  }
  const adlar = {
    kapi: "Kapı açılır",
    kapak: "Kapak açılır",
    cekmece: "Çekmece açılır",
    tekerlek: "Döner",
    salla: "Sallanır",
  };
  let a = (s.ad || "").trim() || adlar[s.tip],
    z = 2;
  const kl = (ud.klipler || []).slice(),
    hs = ud.hs || [1, 1, 1];
  while (kl.some((k) => k.ad === a)) a = ((s.ad || "").trim() || adlar[s.tip]) + " " + z++;
  if (kan.yol) kan.yol = kan.yol.map((v, i) => v / hs[i]);
  kl.push({
    ad: a,
    sure: s.tip === "tekerlek" ? 1.6 : s.tip === "salla" ? 1.4 : 1.2,
    dongu: s.tip === "tekerlek" || s.tip === "salla",
    kanal: [{ k: bn, tur: 1, faz: 0, ...kan }],
  });
  storeRest(B[0]);
  const { recete, rp, params, joints, ...kl2 } = ud;
  grp.userData = {
    ...kl2,
    bulut: 1,
    degisti: 1,
    rig: "ozel",
    skeleton: sk,
    klipler: kl,
    hs,
    surum: (ud.surum || 0) + 1,
  };
  return { g: grp, klip: a };
}
