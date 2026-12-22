// Klip düzeltme: gövde eğimi, ellerin ve kolların gövdeye girmemesi. Nesne klipleri.
import * as THREE from "three";
const V = THREE.Vector3,
  Q = THREE.Quaternion,
  cl = (x, a, b) => Math.max(a, Math.min(b, x));
// klip başına en çok gövde eğimi (derece)
const EGIM = {
  Idle: 3,
  Walk: 4,
  Run: 9,
  Sprint: 15,
  Sit: 20,
  Stand: 20,
  SitIdle: 5,
  Talk: 4,
  Crouch: 34,
  Push: 36,
  Pull: 12,
  Wave: 4,
  Clap: 6,
  Victory: 5,
  Turn: 4,
  Dance: 14,
  Kick: 12,
  Block: 12,
  Attack: 26,
  Sword: 24,
};
const mes = (p, a, b) => {
  const d = b.clone().sub(a),
    t = cl(p.clone().sub(a).dot(d) / (d.lengthSq() || 1), 0, 1);
  return [a.clone().addScaledVector(d, t), t];
};
// uzuv kalınlıklarını giysi dahil ağdan ölç
export function olcum(o, bones) {
  const R = {},
    by = new Map(bones.map((b, i) => [b.name, b])),
    W = (n) => by.get(n)?.userData.w0;
  for (const b of bones) b.userData.w0 ||= b.getWorldPosition(new V());
  const seg = {
      thigh: ["thigh", "calf"],
      calf: ["calf", "foot"],
      upperarm: ["upperarm", "lowerarm"],
      lowerarm: ["lowerarm", "hand"],
    },
    H = {};
  let gx = [],
    gz = [];
  const v = new V();
  o.traverse((m) => {
    if (!m.isSkinnedMesh || /Goz|Sac|Kas|Sakal|Kirpik|Dis/i.test(m.name)) return;
    const g = m.geometry.attributes,
      B = m.skeleton.bones,
      st = Math.max(1, (g.position.count / 12000) | 0);
    for (let i = 0; i < g.position.count; i += st) {
      let k = 0,
        w = -1;
      for (let j = 0; j < 4; j++) {
        const x = g.skinWeight.getComponent(i, j);
        if (x > w) {
          w = x;
          k = g.skinIndex.getComponent(i, j);
        }
      }
      const n = B[k]?.name || "";
      v.fromBufferAttribute(g.position, i);
      const e = /^(thigh|calf|upperarm|lowerarm)_l$/.exec(n);
      if (e && w > 0.6) {
        const s = seg[e[1]],
          a = W(s[0] + "_l"),
          b = W(s[1] + "_l");
        const [c, t] = mes(v, a, b);
        (H[e[1] + (t < 0.33 ? 0 : t < 0.66 ? 1 : 2)] ||= []).push(c.distanceTo(v));
      } else if (/^(spine_0[12]|pelvis)$/.test(n) && w > 0.55) {
        const c = W("spine_01");
        gx.push(Math.abs(v.x - c.x));
        gz.push(v.z - c.z);
      }
    }
  });
  const p = (l, q, d) => {
    if (!l?.length) return d;
    l.sort((a, b) => a - b);
    return l[Math.min(l.length - 1, (l.length * q) | 0)];
  };
  for (const s of ["thigh", "calf", "upperarm", "lowerarm"])
    R[s] = [0, 1, 2].map((i) => p(H[s + i], 0.8, 0.06));
  R.gx = p(gx, 0.93, 0.16);
  R.gz0 = p(gz, 0.05, -0.11);
  R.gz1 = p(gz, 0.95, 0.11);
  return R;
}
export function duzelt(clip, ad, bones, M) {
  const n = bones.length,
    ix = new Map(bones.map((b, i) => [b.name, i])),
    par = bones.map((b) => bones.indexOf(b.parent)),
    need = [
      "pelvis",
      "spine_01",
      "spine_02",
      "spine_03",
      "neck_01",
      "thigh_l",
      "upperarm_l",
      "lowerarm_l",
      "hand_l",
    ];
  if (need.some((x) => !ix.has(x))) return clip;
  const tq = {},
    tp = {};
  for (const t of clip.tracks) {
    const [b, k] = t.name.split(".");
    (k === "quaternion" ? tq : tp)[b] = t;
  }
  const times = (tq.pelvis || clip.tracks[0]).times,
    F = times.length;
  const kok = bones.findIndex((b, i) => par[i] < 0),
    KP = bones[kok].parent ? bones[kok].parent.matrixWorld : new THREE.Matrix4(),
    kq = new Q(),
    kp = new V();
  KP.decompose(kp, kq, new V());
  const L = bones.map((b) => (b.userData.restQ || b.quaternion).clone()),
    P = bones.map((b) => (b.userData.rest || b.position).clone()),
    wq = bones.map(() => new Q()),
    wp = bones.map(() => new V());
  const L0 = L.map((q) => q.clone()),
    kare = (f) => {
      bones.forEach((b, i) => {
        const t = tq[b.name];
        if (t) L[i].fromArray(t.values, f * 4);
        else L[i].copy(L0[i]);
        const p = tp[b.name];
        if (p) P[i].fromArray(p.values, f * 3);
      });
    };
  const fk = () => {
    for (let i = 0; i < n; i++) {
      const p = par[i];
      if (p < 0) {
        wq[i].copy(kq).multiply(L[i]);
        wp[i].copy(P[i]).applyQuaternion(kq).add(kp);
      } else {
        wq[i].copy(wq[p]).multiply(L[i]);
        wp[i].copy(P[i]).applyQuaternion(wq[p]).add(wp[p]);
      }
    }
  };
  const don = (i, q) => {
    const p = par[i] < 0 ? kq : wq[par[i]];
    L[i].copy(p.clone().invert().multiply(q.clone().multiply(wq[i])));
  }; // dünyada q kadar döndür
  const w = (k) => wp[ix.get(k)],
    X = new V(1, 0, 0),
    out = [],
    eg = [];
  const hed = EGIM[ad];
  // 1) eğim: kare kare ölç, tüm klip için tek düzeltme oranı
  if (hed != null) {
    const e = [];
    for (let f = 0; f < F; f++) {
      kare(f);
      fk();
      const d = w("neck_01").clone().sub(w("pelvis"));
      e.push(Math.atan2(d.z, d.y));
    }
    const s = [...e].sort((a, b) => a - b),
      mx = s[(s.length * 0.9) | 0],
      h = (hed * Math.PI) / 180,
      k = mx > h ? h / mx : 1;
    for (let f = 0; f < F; f++) eg.push(e[f] > 0 ? e[f] * (1 - k) : 0);
  }
  const it = [[], []],
    kay = [];
  for (let f = 0; f < F; f++) {
    kare(f);
    fk();
    const a = eg[f] || 0;
    if (a > 1e-3) {
      const bas = wq[ix.get("head")].clone(),
        th = ["thigh_l", "thigh_r"].map((x) => wq[ix.get(x)].clone()),
        r = (nm, o) => {
          don(ix.get(nm), new Q().setFromAxisAngle(X, -a * o));
          fk();
        };
      r("pelvis", 0.38);
      ["thigh_l", "thigh_r"].forEach((x, i) => {
        L[ix.get(x)].copy(wq[par[ix.get(x)]].clone().invert().multiply(th[i]));
      });
      fk();
      r("spine_01", 0.24);
      r("spine_02", 0.2);
      r("spine_03", 0.18);
      const hi = ix.get("head"),
        hw = bas.clone();
      const geri = new Q().setFromAxisAngle(X, -a * (a > 0.3 ? 0.42 : 0.25));
      L[hi].copy(wq[par[hi]].clone().invert().multiply(geri.multiply(hw)));
      fk();
    }
    kay.push([L.map((q) => q.clone()), P.map((p) => p.clone())]);
    // 2) kol/el itme miktarı
    ["l", "r"].forEach((s, si) => {
      const top = new V(),
        el0 = w("hand_" + s).clone();
      const uc = [
        "middle_04_leaf_" + s,
        "index_04_leaf_" + s,
        "pinky_04_leaf_" + s,
        "middle_01_" + s,
        "middle_02_" + s,
        "thumb_04_leaf_" + s,
      ]
        .filter((x) => ix.has(x))
        .map((x) => w(x).clone());
      const no = [
        [el0, 0.03],
        ...uc.map((p) => [p, 0.014]),
        [
          w("lowerarm_" + s)
            .clone()
            .lerp(el0, 0.55),
          M.lowerarm[1] * 0.8,
        ],
      ];
      for (let t = 0; t < 8; t++) {
        let en = 0,
          yon = null;
        for (const [p0, r] of no) {
          const p = p0.clone().add(top);
          for (const q of ["l", "r"])
            for (const [a1, b1, R] of [
              ["thigh_" + q, "calf_" + q, M.thigh],
              ["calf_" + q, "foot_" + q, M.calf],
            ]) {
              const A = w(a1),
                B = w(b1),
                [c, u] = mes(p, A, B),
                rr = (u < 0.5 ? R[0] + (R[1] - R[0]) * u * 2 : R[1] + (R[2] - R[1]) * (u - 0.5) * 2) + r,
                d = p.clone().sub(c),
                l = d.length(),
                g = rr - l;
              if (g > en) {
                const ax = B.clone().sub(A).normalize(),
                  dis = new V(s === "l" ? 0.35 : -0.35, 1, 0.1);
                dis.addScaledVector(ax, -dis.dot(ax));
                if (dis.lengthSq() < 0.05) dis.set(s === "l" ? 1 : -1, 0, 0);
                dis.normalize();
                const k = cl((rr * 0.75 - l) / rr, 0, 1);
                yon = (l > 1e-4 ? d.divideScalar(l) : d)
                  .multiplyScalar(1 - k)
                  .addScaledVector(dis, k + 0.15)
                  .normalize();
                en = g;
              }
            }
          // gövde elipsi
          const A = w("pelvis"),
            B = w("spine_03"),
            [c, u] = mes(p, A, B);
          if (u > 0 && u < 1) {
            const Yx = w("upperarm_l").clone().sub(w("upperarm_r")).normalize(),
              ax = B.clone().sub(A).normalize(),
              Z = Yx.clone().cross(ax).normalize(),
              d = p.clone().sub(c),
              x = d.dot(Yx),
              z = d.dot(Z),
              rx = M.gx * 0.97 + r,
              rz = (z > 0 ? M.gz1 : -M.gz0) * 0.95 + r,
              e = Math.hypot(x / rx, z / rz);
            if (e < 1) {
              const g = (1 - e) * Math.min(rx, rz);
              if (g > en) {
                en = g;
                yon = Yx.clone()
                  .multiplyScalar(x / rx / rx + (s === "l" ? 0.6 : -0.6) / rx)
                  .addScaledVector(Z, z / rz / rz)
                  .normalize();
              }
            }
          }
        }
        if (en < 0.0015) break;
        top.addScaledVector(yon, en * 1.02);
      }
      it[si].push(top);
    });
  }
  // titremeyi önle: itmeyi zamanda yumuşat, tepeyi koru
  const dong = /^(Idle|Walk|Run|Sprint|SitIdle|Crouch|Talk|Dance|Clap|Push|Pull|Wave)$/.test(ad);
  for (const l of it) {
    const g = l.map((_, f) => {
      let m = new V(),
        en = 0;
      for (let d = -2; d <= 2; d++) {
        let j = f + d;
        if (dong) j = (j + F) % F;
        if (j < 0 || j >= F) continue;
        if (l[j].length() > en) {
          en = l[j].length();
          m = l[j];
        }
      }
      return m.clone();
    });
    for (let f = 0; f < F; f++) {
      const s = new V();
      let t = 0;
      for (let d = -3; d <= 3; d++) {
        let j = f + d;
        if (dong) j = (j + F) % F;
        if (j < 0 || j >= F) continue;
        const k = Math.exp((-d * d) / 5);
        s.addScaledVector(g[j], k);
        t += k;
      }
      l[f].copy(s.divideScalar(t));
    }
  }
  const son = bones.map(() => new Float32Array(F * 4)),
    sp = bones.map((b) => (tp[b.name] ? new Float32Array(F * 3) : null));
  for (let f = 0; f < F; f++) {
    kay[f][0].forEach((q, i) => L[i].copy(q));
    kay[f][1].forEach((p, i) => P[i].copy(p));
    fk();
    ["l", "r"].forEach((s, si) => {
      const d = it[si][f];
      if (d.length() < 8e-4) return;
      const u = ix.get("upperarm_" + s),
        e = ix.get("lowerarm_" + s),
        h = ix.get("hand_" + s),
        hq = wq[h].clone(),
        S = wp[u].clone(),
        E = wp[e].clone(),
        W0 = wp[h].clone(),
        hedef = W0.clone().add(d),
        a = S.distanceTo(E),
        b = E.distanceTo(W0);
      let c = hedef.distanceTo(S);
      const mx = (a + b) * 0.985;
      if (c > mx) {
        hedef
          .sub(S)
          .multiplyScalar(mx / c)
          .add(S);
        c = mx;
      }
      const yon = hedef.clone().sub(S).normalize(),
        x = (a * a + c * c - b * b) / (2 * c),
        y = Math.sqrt(Math.max(0, a * a - x * x)),
        pol = E.clone().sub(S);
      pol.x += (s === "l" ? 1 : -1) * 0.06;
      pol.addScaledVector(yon, -pol.dot(yon)).normalize();
      const E2 = S.clone().addScaledVector(yon, x).addScaledVector(pol, y);
      don(u, new Q().setFromUnitVectors(E.sub(S).normalize(), E2.clone().sub(S).normalize()));
      fk();
      don(
        e,
        new Q().setFromUnitVectors(
          wp[h].clone().sub(wp[e]).normalize(),
          hedef.clone().sub(wp[e]).normalize(),
        ),
      );
      fk();
      L[h].copy(wq[e].clone().invert().multiply(hq));
      fk();
    });
    for (let i = 0; i < n; i++) {
      L[i].toArray(son[i], f * 4);
      if (sp[i]) P[i].toArray(sp[i], f * 3);
    }
  }
  const deg = new Set([
    "pelvis",
    "spine_01",
    "spine_02",
    "spine_03",
    "head",
    "thigh_l",
    "thigh_r",
    "upperarm_l",
    "upperarm_r",
    "lowerarm_l",
    "lowerarm_r",
    "hand_l",
    "hand_r",
  ]);
  clip.tracks = clip.tracks.filter((t) => !(t.name.endsWith(".quaternion") && deg.has(t.name.split(".")[0])));
  for (const nm of deg) {
    const i = ix.get(nm);
    clip.tracks.push(new THREE.QuaternionKeyframeTrack(nm + ".quaternion", times, son[i]));
  }
  clip.userData.itme = Math.max(...it.flat().map((v) => v.length()));
  return clip;
}
// ---- nesne klipleri ---- klip: {ad,sure,dongu,kanal:[{k:kemik,tip:'don'|'salla'|'kay',eksen:[x,y,z],aci,yol:[x,y,z],tur,faz}]}
export function nesneKlibi(c, bones, hs = [1, 1, 1]) {
  const by = new Map(bones.map((b) => [b.name, b])),
    tr = [],
    S = cl(+c.sure || 2, 0.1, 30);
  for (const h of c.kanal) {
    const b = by.get(h.k);
    if (!b) continue;
    const r = b.userData.rest || b.position,
      q0 = b.userData.restQ || b.quaternion;
    if (h.tip === "kay") {
      const n = c.dongu ? 25 : 13,
        t = [],
        v = [];
      for (let i = 0; i < n; i++) {
        const u = i / (n - 1),
          e = c.dongu
            ? (1 - Math.cos(u * 2 * Math.PI * (h.tur || 1) + (h.faz || 0))) / 2
            : u * u * (3 - 2 * u);
        t.push(u * S);
        v.push(r.x + h.yol[0] * hs[0] * e, r.y + h.yol[1] * hs[1] * e, r.z + h.yol[2] * hs[2] * e);
      }
      tr.push(new THREE.VectorKeyframeTrack(b.name + ".position", t, v));
      continue;
    }
    const A = new V(...h.eksen).normalize(),
      ac = ((h.aci || 360) * Math.PI) / 180,
      n =
        h.tip === "salla" || !c.dongu
          ? 25
          : Math.max(9, Math.ceil((Math.abs(ac) * (h.tur || 1)) / (Math.PI / 4)) + 1),
      t = [],
      v = [],
      q = new Q();
    for (let i = 0; i < n; i++) {
      const u = i / (n - 1),
        a =
          h.tip === "salla"
            ? ac * Math.sin(u * 2 * Math.PI * Math.max(1, Math.round(h.tur || 1)) + (h.faz || 0))
            : c.dongu
              ? ac * (h.tur || 1) * u
              : ac * u * u * (3 - 2 * u);
      t.push(u * S);
      q.setFromAxisAngle(A, a).multiply(q0).toArray(v, v.length);
    }
    tr.push(new THREE.QuaternionKeyframeTrack(b.name + ".quaternion", t, v));
  }
  const k = new THREE.AnimationClip(c.ad.replace(/[^\p{L}\p{N} _-]/gu, "").slice(0, 40) || "Hareket", S, tr);
  k.userData = { tr: c.ad, tek: !c.dongu };
  return k;
}
