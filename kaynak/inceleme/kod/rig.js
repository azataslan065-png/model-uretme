// İskelet, hazır animasyonlar ve otomatik ağırlık
import * as THREE from "three";
import { PK } from "./pack.js";
import { sablon, CR, klipAdlari, canliKlip } from "./canli.js";
import { duzelt, olcum, nesneKlibi } from "./hareket.js";
const V = THREE.Vector3,
  Qn = THREE.Quaternion;
export function template(r, v) {
  if (CR.includes(r)) return sablon(r, v);
  const R = PK.rigs[r];
  if (R._w) return R._w;
  const W = [];
  R.b.forEach(([n, p, t, q, s], i) => {
    const m = new THREE.Matrix4().compose(new V(...t), new Qn(...q), new V(...s));
    W.push(p < 0 ? m : W[p].clone().multiply(m));
  });
  const pos = W.map((m) => new V().setFromMatrixPosition(m)),
    rot = W.map((m) => {
      const q = new Qn();
      m.decompose(new V(), q, new V());
      return q;
    });
  return (R._w = { pos, rot, names: R.b.map((b) => b[0]), par: R.b.map((b) => b[1]) });
}
const NOAL = /^(Kok|Armature|root|pelvis|spine|neck|head|foot|clavicle|hips|chest|stomach)/;
const EXTRA = {
  human: [
    ["jaw", "head"],
    ["jaw_leaf", "jaw"],
    ["eye_l", "head"],
    ["eye_leaf_l", "eye_l"],
    ["eye_r", "head"],
    ["eye_leaf_r", "eye_r"],
  ],
};
// names/J: hedef eklem adları ve dünya konumları
export function buildSkeleton(r, names, J, extra = true) {
  const T = template(r, new Set(names)),
    N = T.names.length,
    tgt = T.pos.map((p, i) => {
      const k = names.indexOf(T.names[i]);
      return k < 0 ? null : new V(J[k * 3], J[k * 3 + 1], J[k * 3 + 2]);
    });
  for (let i = 0; i < N; i++)
    if (!tgt[i])
      tgt[i] =
        T.par[i] < 0 || T.names[i] === "root"
          ? new V()
          : tgt[T.par[i]].clone().add(T.pos[i].clone().sub(T.pos[T.par[i]]));
  const W = T.rot.map((q, i) => {
    if (NOAL.test(T.names[i])) return q.clone();
    let c = -1;
    for (let k = i + 1; k < N; k++)
      if (T.par[k] === i && (c < 0 || /middle|_0[1-4]|lower|calf|leaf|tip/.test(T.names[k])))
        c = /^hand/.test(T.names[i]) ? T.names.indexOf("middle_01" + T.names[i].slice(-2)) : k;
    if (c < 0) return null;
    const a = T.pos[c].clone().sub(T.pos[i]),
      b = tgt[c].clone().sub(tgt[i]);
    if (a.length() < 1e-5 || b.length() < 1e-5) return q.clone();
    return new Qn().setFromUnitVectors(a.normalize(), b.normalize()).multiply(q);
  });
  for (let i = 0; i < N; i++) if (!W[i]) W[i] = T.par[i] < 0 ? T.rot[i].clone() : W[T.par[i]].clone();
  const bones = [];
  for (let i = 0; i < N; i++) {
    const b = new THREE.Bone();
    b.name = T.names[i];
    const p = T.par[i];
    if (p < 0) {
      b.position.copy(tgt[i]);
      b.quaternion.copy(W[i]);
    } else {
      const iq = W[p].clone().invert();
      b.position.copy(tgt[i]).sub(tgt[p]).applyQuaternion(iq);
      b.quaternion.copy(iq.multiply(W[i]));
      bones[p].add(b);
    }
    bones.push(b);
  }
  if (extra && EXTRA[r])
    for (const [n, p] of EXTRA[r]) {
      const k = names.indexOf(n);
      if (k < 0) continue;
      const b = new THREE.Bone();
      b.name = n;
      const pi = bones.findIndex((x) => x.name === p),
        pw = new THREE.Matrix4();
      bones[0].updateMatrixWorld(true);
      pw.copy(bones[pi].matrixWorld).invert();
      b.position.set(J[k * 3], J[k * 3 + 1], J[k * 3 + 2]).applyMatrix4(pw);
      bones[pi].add(b);
      bones.push(b);
    }
  const skeleton = new THREE.Skeleton(bones);
  bones[0].updateMatrixWorld(true);
  skeleton.calculateInverses();
  return { root: bones[0], skeleton, bones };
}
export const CLIPTR = {
  Idle: "Bekleme",
  Walk: "Yürüme",
  Run: "Koşu",
  Sprint: "Depar",
  Jump: "Zıplama",
  Fall: "Düşme",
  Sit: "Oturma",
  Stand: "Kalkma",
  Attack: "Saldırı",
  Block: "Blok",
  Die: "Ölme",
  Dance: "Dans",
  Wave: "El sallama",
  Turn: "Dönme",
  "Pick Up": "Yerden alma",
  Push: "İtme",
  Pull: "Çekme",
  SitIdle: "Oturarak bekleme",
  Kick: "Tekme",
  Sword: "Kılıç",
  Clap: "Alkış",
  Victory: "Zafer",
  Talk: "Konuşma",
  Crouch: "Çömelerek yürüme",
  Trot: "Tırıs",
  Sleep: "Uyku",
  Play: "Oyun",
  Flap: "Kanat çırpma",
  Glide: "Süzülme",
  Hop: "Sekme",
  "Take Off": "Havalanma",
  Land: "Konma",
  Swim: "Yüzme",
  Roar: "Kükreme",
  Tail: "Kuyruk",
  Fly: "Uçma",
  Move: "Sürünme",
};
// u: modelin userData'sı ya da iskelet türü
export const clipNames = (u) => {
  const r = typeof u === "string" ? u : u.rig;
  return r === "ozel"
    ? (u.klipler || []).map((k) => k.ad)
    : CR.includes(r)
      ? klipAdlari(
          r,
          u.skeleton?.bones.map((b) => b.name),
        )
      : Object.keys(PK.rigs[r]?.c || {});
};
const kl = new WeakMap();
export function modelKlibi(o, name) {
  const u = o.userData,
    b = u.skeleton.bones;
  if (u.rig === "ozel")
    return nesneKlibi(
      u.klipler.find((k) => k.ad === name),
      b,
      u.hs,
    );
  let C = kl.get(u.skeleton);
  if (!C || C.say !== u.surum) kl.set(u.skeleton, (C = { say: u.surum }));
  if (C[name]) return C[name];
  if (CR.includes(u.rig)) {
    resetPose(b[0]);
    b[0].updateMatrixWorld(true);
    return (C[name] = canliKlip(u.rig, name, b));
  }
  let c = makeClip(u.rig, name, b);
  if (u.rig === "human") {
    resetPose(b[0]);
    b[0].updateMatrixWorld(true);
    try {
      C.olc ||= olcum(o, b);
      c = duzelt(c, name, b, C.olc);
    } catch (e) {
      console.warn("klip", e);
    }
  }
  return (C[name] = c);
}
// yalnızca hedef sahnede bulunan kemikler için klip üretir
export function makeClip(r, name, bones) {
  const R = PK.rigs[r],
    c = R.c[name],
    q = PK.get(`cq_${r}_${name}`),
    pp = PK.get(`cp_${r}_${name}`),
    T = template(r),
    by = new Map(bones.map((b) => [b.name, b]));
  const times = new Float32Array(c.n);
  for (let i = 0; i < c.n; i++) times[i] = (c.d * i) / (c.n - 1);
  const tr = [];
  c.q.forEach((bi, k) => {
    const n = R.b[bi][0],
      b = by.get(n);
    if (!b) return;
    const v = new Float32Array(c.n * 4);
    for (let i = 0; i < c.n * 4; i++) v[i] = q[k * c.n * 4 + i] / 32767;
    for (let i = 0; i < v.length; i += 4) {
      const l = Math.hypot(v[i], v[i + 1], v[i + 2], v[i + 3]) || 1;
      for (let j = 0; j < 4; j++) v[i + j] /= l;
    }
    tr.push(new THREE.QuaternionKeyframeTrack(b.name + ".quaternion", times, v));
  });
  c.p.forEach((bi, k) => {
    const [n, , t0] = R.b[bi],
      b = by.get(n);
    if (!b || n === "root") return;
    const rest = b.userData.rest || b.position;
    const hT = T.pos[bi].y || 1,
      wp = b.userData.restY ?? hT,
      s = wp / hT;
    const v = new Float32Array(c.n * 3);
    for (let i = 0; i < c.n; i++)
      for (let d = 0; d < 3; d++)
        v[i * 3 + d] = rest.getComponent(d) + (pp[(k * c.n + i) * 3 + d] - t0[d]) * s;
    tr.push(new THREE.VectorKeyframeTrack(b.name + ".position", times, v));
  });
  const cl = new THREE.AnimationClip(name.replace(" ", ""), c.d, tr);
  cl.userData = { tr: CLIPTR[name] || name };
  return cl;
}
export function storeRest(root) {
  root.updateMatrixWorld(true);
  const w = new V();
  root.traverse((b) => {
    if (b.isBone) {
      b.userData.rest = b.position.clone();
      b.userData.restQ = b.quaternion.clone();
      b.userData.restY = b.getWorldPosition(w).y;
    }
  });
}
export function resetPose(root) {
  root.traverse((b) => {
    if (b.isBone && b.userData.rest) {
      b.position.copy(b.userData.rest);
      b.quaternion.copy(b.userData.restQ);
    }
  });
}
// --- herhangi bir modele iskelet ---
export const RIGN = {
  human: "İnsan / robot",
  dort: "Dört ayaklı",
  kus: "Kuş",
  dino: "İki ayaklı dinozor",
  balik: "Balık",
  orumcek: "Örümcek",
  yilan: "Yılan",
};
export const MARK = {
  human: [
    "head",
    "neck_01",
    "upperarm_l",
    "lowerarm_l",
    "hand_l",
    "pelvis",
    "thigh_l",
    "calf_l",
    "foot_l",
    "ball_leaf_l",
  ],
  dort: [
    "burun",
    "bas",
    "boyun",
    "omuz",
    "kalca",
    "kuyruk_uc",
    "on_kol_l",
    "on_dirsek_l",
    "on_bilek_l",
    "arka_but_l",
    "arka_diz_l",
    "arka_topuk_l",
  ],
  kus: [
    "bas",
    "gaga",
    "govde",
    "kuyruk_uc",
    "kanat_1_l",
    "kanat_2_l",
    "kanat_uc_l",
    "but_l",
    "bilek_l",
    "pence_l",
  ],
  dino: ["burun", "bas", "gogus", "kalca", "kuyruk_uc", "but_l", "diz_l", "topuk_l", "kol_l"],
  balik: ["burun", "bas", "govde", "kuyruk_2", "kuyruk_uc", "yuzgec_l", "yuzgec_uc_l"],
  yilan: ["burun", "s1", "s7", "s14"],
  orumcek: ["bas", "karin", "b1_2_l", "b1_uc_l", "b2_uc_l", "b3_uc_l", "b4_uc_l"],
};
export function clouds(obj) {
  const P = [],
    v = new V();
  obj.updateMatrixWorld(true);
  obj.traverse((m) => {
    if (!m.isMesh) return;
    const a = m.geometry.attributes.position,
      st = Math.max(1, Math.floor(a.count / 60000));
    for (let i = 0; i < a.count; i += st) {
      v.fromBufferAttribute(a, i).applyMatrix4(m.matrixWorld);
      P.push(v.x, v.y, v.z);
    }
  });
  return P;
}
export function guessJoints(r, obj, v_) {
  // başlangıç yerleşimi: siluete göre
  const T = template(r, v_),
    P = clouds(obj),
    bb = new THREE.Box3();
  const v = new V();
  for (let i = 0; i < P.length; i += 3) bb.expandByPoint(v.set(P[i], P[i + 1], P[i + 2]));
  const S = bb.getSize(new V()),
    C = bb.getCenter(new V()),
    J = {};
  const tb = new THREE.Box3();
  T.pos.forEach((p, i) => {
    if (!/^(Kok|Armature|root)$/.test(T.names[i])) tb.expandByPoint(p);
  });
  const ts = tb.getSize(new V()),
    tc = tb.getCenter(new V());
  if (r !== "human") {
    const cr = CR.includes(r);
    if (cr) {
      tb.min.set(-0.5, 0, -0.5);
      tb.max.set(0.5, 1, 0.5);
      tb.getSize(ts);
      tb.getCenter(tc);
    }
    const pad = cr ? [1, 1, 1] : [0.95, 0.95, 0.97];
    T.names.forEach((n, i) => {
      const p = T.pos[i];
      J[n] = /^(Kok|Armature|root)$/.test(n)
        ? new V()
        : new V(
            C.x + ((p.x - tc.x) / (ts.x || 1)) * S.x * pad[0],
            C.y + ((p.y - tc.y) / (ts.y || 1)) * S.y * pad[1],
            C.z + ((p.z - tc.z) / (ts.z || 1)) * S.z * pad[2],
          );
    });
    if (r === "dort") {
      const st = (on, a, b) => {
        let z = 0,
          x = 0,
          n = 0;
        for (let i = 0; i < P.length; i += 3) {
          const y = (P[i + 1] - bb.min.y) / S.y;
          if (y >= a && y < b && P[i + 2] > C.z === on) {
            z += P[i + 2];
            x += Math.abs(P[i] - C.x);
            n++;
          }
        }
        return n ? [x / n, z / n] : null;
      };
      for (const [on, pre, ref] of [
        [true, "on_", "on_bilek_l"],
        [false, "arka_", "arka_topuk_l"],
      ]) {
        const f = st(on, 0.0, 0.07),
          m = st(on, 0.2, 0.3);
        if (!f || !m) continue;
        const by = (J[ref].y - bb.min.y) / S.y,
          df = [f[0] - Math.abs(J[ref].x - C.x), f[1] - J[ref].z];
        for (const n in J)
          if (n.startsWith(pre)) {
            const y = (J[n].y - bb.min.y) / S.y,
              w = Math.max(0, Math.min(1, (0.68 - y) / 0.3)),
              s = n.endsWith("_l") ? 1 : -1;
            J[n].x += s * df[0] * w;
            J[n].z += df[1] * w;
          }
      }
    }
    return J;
  }
  const H = S.y,
    y0 = bb.min.y,
    sl = (a, b, f = () => true) => {
      let n = 0,
        x = 0,
        z = 0,
        mx = -1e9,
        mn = 1e9,
        zz = [];
      for (let i = 0; i < P.length; i += 3) {
        const y = (P[i + 1] - y0) / H;
        if (y >= a && y < b && f(P[i], y)) {
          n++;
          x += P[i];
          z += P[i + 2];
          mx = Math.max(mx, P[i]);
          mn = Math.min(mn, P[i]);
          zz.push(P[i + 2]);
        }
      }
      zz.sort((a, b) => a - b);
      return {
        n,
        x: n ? x / n : C.x,
        z: n ? (zz[(zz.length * 0.05) | 0] + zz[(zz.length * 0.95) | 0]) / 2 : C.z,
        mx,
        mn,
      };
    };
  // boyun: .80-.90 arasında en dar kesit
  let ny = 0.85,
    nw = 1e9;
  for (let y = 0.78; y < 0.91; y += 0.01) {
    const s = sl(y, y + 0.012);
    if (s.n > 4 && s.mx - s.mn < nw) {
      nw = s.mx - s.mn;
      ny = y;
    }
  }
  const cx = sl(0.88, 1).x;
  let tip = { x: -1e9, y: 0, z: 0 };
  const tw = [];
  for (let i = 0; i < P.length; i += 3) if (P[i + 1] - y0 > H * 0.3) tw.push([P[i] - cx, P[i + 1], P[i + 2]]);
  tw.sort((a, b) => b[0] - a[0]);
  const k = tw.slice(0, Math.max(6, (tw.length * 0.004) | 0));
  for (const t of k) {
    tip.x = Math.max(tip.x, t[0]);
    tip.y += t[1] / k.length;
    tip.z += t[2] / k.length;
  }
  const set = (n, x, y, z) => {
    J[n] = new V(x, y, z);
  };
  const Y = (t) => y0 + t * H,
    shY = ny - 0.035,
    hipY = Math.min(0.53, shY * 0.64),
    tors = sl(0.6, 0.72, (x) => Math.abs(x - cx) < H * 0.11),
    ch = sl(shY - 0.06, shY - 0.02, (x) => Math.abs(x - cx) < H * 0.09);
  const headS = sl(ny + 0.02, 1.01);
  set("pelvis", cx, Y(hipY + 0.02), tors.z);
  set("spine_01", cx, Y(hipY + (shY - hipY) * 0.22), tors.z);
  set("spine_02", cx, Y(hipY + (shY - hipY) * 0.45), tors.z);
  set("spine_03", cx, Y(hipY + (shY - hipY) * 0.7), tors.z);
  set("neck_01", cx, Y(ny - 0.005), (ch.z + headS.z) / 2 - 0.005 * H);
  set("head", cx, Y(ny + (1 - ny) * 0.28), headS.z - 0.01 * H);
  set("head_leaf", cx, Y(1), headS.z);
  const sx = H * 0.105,
    sh = new V(cx + sx, Y(shY), ch.z),
    hd = new V(cx + tip.x, tip.y, tip.z),
    d = hd.clone().sub(sh),
    wr = sh.clone().addScaledVector(d, 0.77),
    el = sh.clone().addScaledVector(d, 0.4);
  set("clavicle_l", cx + H * 0.018, Y(shY - 0.005), ch.z);
  J.upperarm_l = sh;
  J.lowerarm_l = el;
  J.hand_l = wr;
  const u = d.clone().normalize(),
    f = new V(0, 0, 1);
  ["index", "middle", "ring", "pinky"].forEach((n, i) => {
    for (let q = 1; q <= 4; q++)
      J[q < 4 ? `${n}_0${q}_l` : `${n}_04_leaf_l`] = wr
        .clone()
        .addScaledVector(u, d.length() * (0.1 + 0.045 * (q - 1)))
        .addScaledVector(f, H * 0.012 * (1.2 - i * 0.8));
  });
  for (let q = 1; q <= 4; q++)
    J[q < 4 ? `thumb_0${q}_l` : "thumb_04_leaf_l"] = wr
      .clone()
      .addScaledVector(u, d.length() * 0.035 * q)
      .addScaledVector(f, H * 0.02);
  const lx = (a, b) => {
      const s = sl(a, b, (x) => x > cx + H * 0.008 && x < cx + H * 0.25);
      return s;
    },
    kn = lx(0.24, 0.29),
    an = lx(0.045, 0.075),
    ft = lx(0, 0.035);
  const thx = Math.max(H * 0.045, Math.min(H * 0.065, (kn.x - cx) * 0.9));
  set("thigh_l", cx + thx, Y(hipY), tors.z);
  set("calf_l", kn.x, Y(0.275), kn.z);
  set("foot_l", an.x, Y(0.052), an.z - 0.003 * H);
  let fz = -1e9;
  for (let i = 0; i < P.length; i += 3) if (P[i + 1] - y0 < H * 0.035) fz = Math.max(fz, P[i + 2]);
  set("ball_l", ft.x, Y(0.014), an.z + (fz - an.z) * 0.62);
  set("ball_leaf_l", ft.x, Y(0.012), fz);
  for (const n of Object.keys(J))
    if (/_l$/.test(n)) {
      const q = J[n];
      J[n.slice(0, -1) + "r"] = new V(2 * cx - q.x, q.y, q.z);
    }
  J.root = new V();
  J.Armature = new V();
  return J;
}
// tasarımcının verdiği eklem noktaları: [ad]:[x,y,z] (sol taraf, x>0)
export function isaretle(J, r, M) {
  const T = template(r, new Set(Object.keys(J))),
    ix = (n) => T.names.indexOf(n),
    oku = {};
  for (const n in M || {}) {
    const v = M[n];
    if (ix(n) >= 0 && J[n] && Array.isArray(v) && v.length === 3 && v.every(Number.isFinite)) {
      oku[n] = new V(...v);
      const s = n.replace(/_l$/, "_r").replace(/_L$/, "_R");
      if (s !== n && !M[s] && J[s]) oku[s] = new V(-v[0], v[1], v[2]);
    }
  }
  const alt = (i, d) => {
    J[T.names[i]]?.add(d);
    T.par.forEach((p, c) => p === i && alt(c, d));
  };
  T.names.forEach((n, i) => {
    if (!oku[n]) return;
    const z = [];
    let p = T.par[i];
    while (p >= 0 && !oku[T.names[p]]) {
      z.unshift(p);
      p = T.par[p];
    }
    const d = oku[n].clone().sub(J[n]);
    if (p >= 0 && z.length) {
      const a = T.pos[p],
        L = [a, ...z.map((k) => T.pos[k]), T.pos[i]];
      let t = 0;
      const s = [0];
      for (let k = 1; k < L.length; k++) s.push((t += L[k].distanceTo(L[k - 1])));
      const A = oku[T.names[p]],
        B = oku[n];
      z.forEach((k, q) => {
        const e = A.clone()
          .lerp(B, s[q + 1] / t)
          .sub(J[T.names[k]]);
        alt(k, e);
      });
    }
    alt(i, oku[n].clone().sub(J[n]));
  });
  return J;
}
// hacim içi jeodezik ağırlık
export async function autoSkin(obj, r, J, progress = () => {}) {
  const T = template(r, new Set(Object.keys(J))),
    names = Object.keys(J),
    arr = new Float32Array(names.length * 3);
  names.forEach((n, i) => arr.set(J[n].toArray(), i * 3));
  const { root, skeleton, bones } = buildSkeleton(r, names, arr, false);
  const P = [],
    v = new V();
  obj.updateMatrixWorld(true);
  const ms = [];
  obj.traverse((m) => {
    if (m.isMesh) ms.push(m);
  });
  const bb = new THREE.Box3().setFromObject(obj),
    S = bb.getSize(new V()),
    G = 88,
    h = Math.max(S.x, S.y, S.z) / G,
    dim = [S.x, S.y, S.z].map((x) => Math.ceil(x / h) + 5),
    o = bb.min.clone().subScalar(h * 2),
    id = (x, y, z) => x + dim[0] * (y + dim[1] * z),
    n = dim[0] * dim[1] * dim[2];
  const g = new Uint8Array(n);
  progress("Hacim taranıyor", 0.1);
  const A = new V(),
    B = new V(),
    C = new V();
  for (const m of ms) {
    const p = m.geometry.attributes.position,
      ix = m.geometry.index,
      k = ix ? ix.count : p.count;
    for (let i = 0; i < k; i += 3) {
      const a = ix ? ix.getX(i) : i,
        b = ix ? ix.getX(i + 1) : i + 1,
        c = ix ? ix.getX(i + 2) : i + 2;
      A.fromBufferAttribute(p, a).applyMatrix4(m.matrixWorld).sub(o).divideScalar(h);
      B.fromBufferAttribute(p, b).applyMatrix4(m.matrixWorld).sub(o).divideScalar(h);
      C.fromBufferAttribute(p, c).applyMatrix4(m.matrixWorld).sub(o).divideScalar(h);
      const q = Math.min(
        200,
        Math.ceil(Math.max(A.distanceTo(B), B.distanceTo(C), A.distanceTo(C)) * 1.25) + 1,
      );
      for (let s = 0; s <= q; s++)
        for (let t = 0; t <= q - s; t++) {
          const u = s / q,
            w = t / q,
            z = 1 - u - w;
          g[
            id(
              (A.x * z + B.x * u + C.x * w) | 0,
              (A.y * z + B.y * u + C.y * w) | 0,
              (A.z * z + B.z * u + C.z * w) | 0,
            )
          ] = 1;
        }
    }
  }
  // dıştan doldur
  const st = [0];
  g[0] = 2;
  const nb = [1, -1, dim[0], -dim[0], dim[0] * dim[1], -dim[0] * dim[1]];
  while (st.length) {
    const c = st.pop(),
      x = c % dim[0],
      y = ((c / dim[0]) | 0) % dim[1],
      z = (c / (dim[0] * dim[1])) | 0;
    const e = [x < dim[0] - 1, x > 0, y < dim[1] - 1, y > 0, z < dim[2] - 1, z > 0];
    for (let k = 0; k < 6; k++)
      if (e[k] && !g[c + nb[k]]) {
        g[c + nb[k]] = 2;
        st.push(c + nb[k]);
      }
  }
  const inside = (c) => g[c] !== 2;
  const skip =
    /^(Kok|Armature|root)$|leaf|tip|_uc|^(on_pati|arka_pati|pence|ayak|el|gaga|burun)|^(thumb|index|middle|ring|pinky)_/i;
  const bi = [];
  T.names.forEach((nm, i) => {
    if (skip.test(nm) && !(r !== "human" && /^wing_tip/.test(nm) && false)) return;
    bi.push(i);
  });
  const D = [],
    q = new Int32Array(n);
  const cell = (p) =>
    [(p.x - o.x) / h, (p.y - o.y) / h, (p.z - o.z) / h].map((x, k) =>
      Math.max(1, Math.min(dim[k] - 2, x | 0)),
    );
  const dirs = [];
  for (let x = -1; x <= 1; x++)
    for (let y = -1; y <= 1; y++)
      for (let z = -1; z <= 1; z++)
        if (x || y || z) dirs.push([x + dim[0] * (y + dim[1] * z), Math.hypot(x, y, z)]);
  for (let k = 0; k < bi.length; k++) {
    const i = bi[k];
    const d = new Float32Array(n).fill(1e6),
      bit = new Float32Array(n).fill(-1);
    let bk = [[]];
    const push = (c, w) => {
      if (w < d[c] - 0.02) {
        d[c] = w;
        const s = (w * 2) | 0;
        (bk[s] ||= []).push(c);
      }
    };
    let ch = T.names.map((_, c) => c).filter((c) => T.par[c] === i);
    const nm = T.names[i];
    if (/^(hand)/.test(nm)) ch = [T.names.indexOf("middle_04_leaf" + nm.slice(-2))];
    if (/^(pelvis)$/.test(nm)) ch = ch.filter((c) => /spine/.test(T.names[c]));
    if (/^spine_03$/.test(nm) && r === "human") ch = ch.filter((c) => /neck/.test(T.names[c]));
    const a = J[nm];
    const ends = ch.length ? ch.map((c) => J[T.names[c]]) : [a];
    for (const e of ends) {
      const L = Math.max(1, ((a.distanceTo(e) / h) * 2) | 0);
      for (let s = 0; s <= L; s++) {
        const t = s / L;
        const c = cell(v.copy(a).lerp(e, t)),
          id0 = id(...c);
        if (inside(id0)) push(id0, 0);
        else {
          let f = false;
          for (let rr = 1; rr < 5 && !f; rr++)
            for (const [dd] of dirs) {
              const c2 = id0 + dd * rr;
              if (c2 > 0 && c2 < n && inside(c2) && g[c2] !== undefined) {
                push(c2, rr);
                f = true;
              }
            }
        }
      }
    }
    for (let s = 0; s < bk.length; s++) {
      const l = bk[s];
      if (!l) continue;
      for (let x = 0; x < l.length; x++) {
        const c = l[x];
        if (((d[c] * 2) | 0) !== s || bit[c] === d[c]) continue;
        bit[c] = d[c];
        const w = d[c];
        if (w > 60) continue;
        for (const [dd, cc] of dirs) {
          const e = c + dd;
          if (e < 0 || e >= n || g[e] === 2) continue;
          push(e, w + cc);
        }
      }
    }
    D.push(d);
    progress("Kemik etkileri hesaplanıyor", 0.2 + (0.6 * k) / bi.length);
    if (k % 4 === 3) await new Promise((r) => setTimeout(r));
  }
  progress("Ağırlıklar yazılıyor", 0.85);
  const out = [];
  for (const m of ms) {
    const p = m.geometry.attributes.position,
      geo = m.geometry.clone();
    geo.applyMatrix4(m.matrixWorld);
    const c = p.count,
      si = new Uint16Array(c * 4),
      sw = new Float32Array(c * 4);
    for (let i = 0; i < c; i++) {
      v.fromBufferAttribute(geo.attributes.position, i);
      const fx = (v.x - o.x) / h - 0.5,
        fy = (v.y - o.y) / h - 0.5,
        fz = (v.z - o.z) / h - 0.5,
        x0 = Math.floor(fx),
        y0 = Math.floor(fy),
        z0 = Math.floor(fz);
      const cs = [];
      for (let e = 0; e < 8; e++) {
        const c2 = id(x0 + (e & 1), y0 + ((e >> 1) & 1), z0 + (e >> 2));
        if (g[c2] !== 2 && g[c2] !== undefined)
          cs.push([
            c2,
            (e & 1 ? fx - x0 : 1 - fx + x0) *
              ((e >> 1) & 1 ? fy - y0 : 1 - fy + y0) *
              (e >> 2 ? fz - z0 : 1 - fz + z0) +
              1e-4,
          ]);
      }
      if (!cs.length) cs.push([id(Math.round(fx), Math.round(fy), Math.round(fz)), 1]);
      let b = [];
      for (let k = 0; k < bi.length; k++) {
        let s = 0,
          w = 0;
        for (const [c2, ww] of cs) {
          s += Math.min(1e5, D[k][c2]) * ww;
          w += ww;
        }
        b.push([bi[k], s / w]);
      }
      b.sort((a, b) => a[1] - b[1]);
      const m0 = Math.max(0.35, b[0][1]);
      let t = 0;
      for (let k = 0; k < 4; k++) {
        const w = Math.pow(m0 / Math.max(0.35, b[k]?.[1] ?? 1e6), 3.2);
        b[k][2] = w < 0.02 ? 0 : w;
        t += b[k][2];
      }
      for (let k = 0; k < 4; k++) {
        si[i * 4 + k] = b[k][0];
        sw[i * 4 + k] = b[k][2] / t;
      }
    }
    geo.setAttribute("skinIndex", new THREE.BufferAttribute(si, 4));
    geo.setAttribute("skinWeight", new THREE.BufferAttribute(sw, 4));
    smooth(geo, bones.length);
    const s = new THREE.SkinnedMesh(geo, m.material);
    s.name = m.name || "Model";
    s.userData.label = m.userData.label;
    s.castShadow = s.receiveShadow = true;
    s.frustumCulled = false;
    out.push(s);
  }
  const grp = new THREE.Group();
  grp.name = obj.name || "Model";
  grp.add(root);
  for (const s of out) {
    grp.add(s);
    s.bind(skeleton, new THREE.Matrix4());
  }
  grp.userData = { ...obj.userData, rig: r, skeleton, joints: J };
  storeRest(root);
  progress("Hazır", 1);
  return grp;
}
function smooth(geo) {
  // kenar komşuluğuyla ağırlık yumuşatma (dikişler konumdan birleşir)
  const p = geo.attributes.position,
    c = p.count,
    key = new Map(),
    rep = new Uint32Array(c);
  for (let i = 0; i < c; i++) {
    const k =
      Math.round(p.getX(i) * 2e4) + "_" + Math.round(p.getY(i) * 2e4) + "_" + Math.round(p.getZ(i) * 2e4);
    let r = key.get(k);
    if (r === undefined) key.set(k, (r = i));
    rep[i] = r;
  }
  if (c > 400000) return;
  const nb = Array.from({ length: c }, () => null),
    ix = geo.index,
    n = ix ? ix.count : c;
  const add = (a, b) => {
    (nb[a] ||= []).includes(b) || nb[a].push(b);
  };
  for (let i = 0; i < n; i += 3) {
    const t = [0, 1, 2].map((k) => rep[ix ? ix.getX(i + k) : i + k]);
    for (let k = 0; k < 3; k++) {
      add(t[k], t[(k + 1) % 3]);
      add(t[(k + 1) % 3], t[k]);
    }
  }
  let I = geo.attributes.skinIndex.array,
    W = geo.attributes.skinWeight.array;
  for (let it = 0; it < 3; it++) {
    const I2 = new Uint16Array(I),
      W2 = new Float32Array(W);
    for (let i = 0; i < c; i++) {
      if (rep[i] !== i || !nb[i]) continue;
      const m = new Map(),
        f = 0.6 / nb[i].length;
      for (let k = 0; k < 4; k++)
        if (W[i * 4 + k]) m.set(I[i * 4 + k], (m.get(I[i * 4 + k]) || 0) + W[i * 4 + k] * 0.4);
      for (const j of nb[i])
        for (let k = 0; k < 4; k++)
          if (W[j * 4 + k]) m.set(I[j * 4 + k], (m.get(I[j * 4 + k]) || 0) + W[j * 4 + k] * f);
      const a = [...m].sort((x, y) => y[1] - x[1]).slice(0, 4);
      let s = 0;
      for (const x of a) s += x[1];
      for (let k = 0; k < 4; k++) {
        I2[i * 4 + k] = a[k] ? a[k][0] : 0;
        W2[i * 4 + k] = a[k] ? a[k][1] / s : 0;
      }
    }
    for (let i = 0; i < c; i++)
      if (rep[i] !== i)
        for (let k = 0; k < 4; k++) {
          I2[i * 4 + k] = I2[rep[i] * 4 + k];
          W2[i * 4 + k] = W2[rep[i] * 4 + k];
        }
    I = I2;
    W = W2;
  }
  geo.attributes.skinIndex.array.set(I);
  geo.attributes.skinWeight.array.set(W);
}
