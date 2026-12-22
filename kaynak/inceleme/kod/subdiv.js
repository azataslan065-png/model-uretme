// Catmull-Clark alt bölme (temiz dörtgen topoloji korunur)
export function ccPlan(Q, T, nV, nT) {
  const nF = Q.length / 4,
    em = new Map(),
    ea = [],
    eb = [],
    f0 = [],
    f1 = [];
  const fe = new Uint32Array(nF * 4);
  for (let f = 0; f < nF; f++)
    for (let c = 0; c < 4; c++) {
      let a = Q[f * 4 + c],
        b = Q[f * 4 + ((c + 1) % 4)];
      if (a === b) {
        fe[f * 4 + c] = 0xffffffff;
        continue;
      }
      const k = a < b ? a * nV + b : b * nV + a;
      let e = em.get(k);
      if (e === undefined) {
        e = ea.length;
        em.set(k, e);
        ea.push(a);
        eb.push(b);
        f0.push(f);
        f1.push(-1);
      } else if (f1[e] < 0) f1[e] = f;
      fe[f * 4 + c] = e;
    }
  const nE = ea.length,
    tm = new Map(),
    ta = [],
    tb = [],
    te = new Uint32Array(nF * 4);
  for (let f = 0; f < nF; f++)
    for (let c = 0; c < 4; c++) {
      const a = T[f * 4 + c],
        b = T[f * 4 + ((c + 1) % 4)],
        k = a < b ? a * nT + b : b * nT + a;
      let e = tm.get(k);
      if (e === undefined) {
        e = ta.length;
        tm.set(k, e);
        ta.push(a);
        tb.push(b);
      }
      te[f * 4 + c] = e;
    }
  const out = [],
    outT = [];
  for (let f = 0; f < nF; f++)
    for (let c = 0; c < 4; c++) {
      const e = fe[f * 4 + c],
        p = (c + 3) % 4,
        g = fe[f * 4 + p];
      if (Q[f * 4 + c] === Q[f * 4 + p]) continue;
      const fp = nV + nE + f,
        tfp = nT + ta.length + f;
      const E1 = e === 0xffffffff ? Q[f * 4 + c] : nV + e,
        G = g === 0xffffffff ? Q[f * 4 + c] : nV + g;
      out.push(Q[f * 4 + c], E1, fp, G);
      outT.push(T[f * 4 + c], nT + te[f * 4 + c], tfp, nT + te[f * 4 + p]);
    }
  return {
    nV,
    nT,
    nF,
    nE,
    Q: Uint32Array.from(Q),
    T: Uint32Array.from(T),
    ea: Uint32Array.from(ea),
    eb: Uint32Array.from(eb),
    f0: Int32Array.from(f0),
    f1: Int32Array.from(f1),
    ta: Uint32Array.from(ta),
    tb: Uint32Array.from(tb),
    Q2: Uint32Array.from(out),
    T2: Uint32Array.from(outT),
    nV2: nV + nE + nF,
    nT2: nT + ta.length + nF,
  };
}
export function ccApply(p, A, K, smooth = true) {
  const { nV, nF, nE, Q, ea, eb, f0, f1 } = p,
    R = new Float32Array(p.nV2 * K),
    oE = nV * K,
    oF = (nV + nE) * K;
  for (let f = 0; f < nF; f++)
    for (let k = 0; k < K; k++)
      R[oF + f * K + k] =
        (A[Q[f * 4] * K + k] + A[Q[f * 4 + 1] * K + k] + A[Q[f * 4 + 2] * K + k] + A[Q[f * 4 + 3] * K + k]) /
        4;
  for (let e = 0; e < nE; e++)
    for (let k = 0; k < K; k++) {
      const m = (A[ea[e] * K + k] + A[eb[e] * K + k]) / 2;
      R[oE + e * K + k] =
        smooth && f1[e] >= 0 ? (m * 2 + R[oF + f0[e] * K + k] + R[oF + f1[e] * K + k]) / 4 : m;
    }
  if (!smooth) {
    R.set(A.subarray(0, nV * K));
    return R;
  }
  const S = new Float32Array(nV * K),
    B = new Float32Array(nV * K),
    n = new Uint16Array(nV),
    bn = new Uint16Array(nV),
    FS = new Float32Array(nV * K),
    fn = new Uint16Array(nV);
  for (let e = 0; e < nE; e++) {
    const a = ea[e],
      b = eb[e];
    n[a]++;
    n[b]++;
    const bd = f1[e] < 0;
    if (bd) {
      bn[a]++;
      bn[b]++;
    }
    for (let k = 0; k < K; k++) {
      const m = (A[a * K + k] + A[b * K + k]) / 2;
      S[a * K + k] += m;
      S[b * K + k] += m;
      if (bd) {
        B[a * K + k] += m;
        B[b * K + k] += m;
      }
    }
  }
  for (let f = 0; f < nF; f++)
    for (let c = 0; c < 4; c++) {
      const v = Q[f * 4 + c];
      if (c && v === Q[f * 4 + c - 1]) continue;
      fn[v]++;
      for (let k = 0; k < K; k++) FS[v * K + k] += R[oF + f * K + k];
    }
  for (let v = 0; v < nV; v++)
    for (let k = 0; k < K; k++) {
      const i = v * K + k;
      if (!n[v]) {
        R[i] = A[i];
      } else if (bn[v] === 2) R[i] = (B[i] / 2 + A[i]) / 2;
      else if (bn[v]) R[i] = A[i];
      else {
        const N = n[v];
        R[i] = (FS[i] / fn[v] + (2 * S[i]) / N + (N - 3) * A[i]) / N;
      }
    }
  return R;
}
export function ccUV(p, U) {
  const R = new Float32Array(p.nT2 * 2),
    { nT, ta, tb, T, nF } = p;
  R.set(U.subarray(0, nT * 2));
  const o = nT * 2,
    q = (nT + ta.length) * 2;
  for (let e = 0; e < ta.length; e++)
    for (let k = 0; k < 2; k++) R[o + e * 2 + k] = (U[ta[e] * 2 + k] + U[tb[e] * 2 + k]) / 2;
  for (let f = 0; f < nF; f++)
    for (let k = 0; k < 2; k++)
      R[q + f * 2 + k] =
        (U[T[f * 4] * 2 + k] + U[T[f * 4 + 1] * 2 + k] + U[T[f * 4 + 2] * 2 + k] + U[T[f * 4 + 3] * 2 + k]) /
        4;
  return R;
}
export function ccWeights(p, I, W) {
  // en güçlü 4 kemik
  const N = p.nV2,
    oi = new Uint8Array(N * 4),
    ow = new Float32Array(N * 4);
  oi.set(I.subarray(0, p.nV * 4));
  ow.set(W.subarray(0, p.nV * 4));
  const mix = (o, src) => {
    const m = [];
    for (const v of src)
      for (let k = 0; k < 4; k++) {
        const w = W[v * 4 + k];
        if (!w) continue;
        const b = I[v * 4 + k];
        const x = m.find((y) => y[0] === b);
        x ? (x[1] += w) : m.push([b, w]);
      }
    m.sort((a, b) => b[1] - a[1]);
    let s = 0;
    for (let k = 0; k < 4 && k < m.length; k++) s += m[k][1];
    for (let k = 0; k < 4; k++) {
      oi[o * 4 + k] = m[k] ? m[k][0] : 0;
      ow[o * 4 + k] = m[k] ? m[k][1] / s : 0;
    }
  };
  for (let e = 0; e < p.nE; e++) mix(p.nV + e, [p.ea[e], p.eb[e]]);
  for (let f = 0; f < p.nF; f++)
    mix(p.nV + p.nE + f, [p.Q[f * 4], p.Q[f * 4 + 1], p.Q[f * 4 + 2], p.Q[f * 4 + 3]]);
  return [oi, ow];
}
export function qNormals(Q, P, n) {
  const N = new Float32Array(n * 3);
  for (let f = 0; f < Q.length; f += 4) {
    const a = Q[f] * 3,
      b = Q[f + 1] * 3,
      c = Q[f + 2] * 3,
      d = Q[f + 3] * 3;
    const x1 = P[c] - P[a],
      y1 = P[c + 1] - P[a + 1],
      z1 = P[c + 2] - P[a + 2],
      x2 = P[d] - P[b],
      y2 = P[d + 1] - P[b + 1],
      z2 = P[d + 2] - P[b + 2];
    const x = y1 * z2 - z1 * y2,
      y = z1 * x2 - x1 * z2,
      z = x1 * y2 - y1 * x2;
    for (const i of [a, b, c, d]) {
      N[i] += x;
      N[i + 1] += y;
      N[i + 2] += z;
    }
  }
  for (let i = 0; i < N.length; i += 3) {
    const l = Math.hypot(N[i], N[i + 1], N[i + 2]) || 1;
    N[i] /= l;
    N[i + 1] /= l;
    N[i + 2] /= l;
  }
  return N;
}
