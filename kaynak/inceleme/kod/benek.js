// Motorun iç ızgarasındaki tek tek bozuk hücrelerden gelen küçük parlak benekleri siler.
// Uzun parlak şeritlere (taban, çizgi) dokunmaz: yalnız her yönde küçük kalan lekeler silinir.
export function benekSil(P, C, { h = 0.0125, R = 6, esik = 0.13, en = 0.1 } = {}) {
  const n = P.length / 3,
    A = 161,
    K = (x, y, z) => (z * A + y) * A + x,
    o = (v) => Math.max(0, Math.min(A - 1, Math.round((v + 1) / h))),
    kay = new Map(),
    vk = new Int32Array(n),
    X = [];
  for (let i = 0; i < n; i++) {
    const k = K(o(P[i * 3]), o(P[i * 3 + 1]), o(P[i * 3 + 2]));
    let j = kay.get(k);
    if (j === undefined) {
      j = X.length;
      kay.set(k, j);
      X.push([k, 0, 0, 0, 0]);
    }
    const v = X[j];
    v[1] += C[i * 3];
    v[2] += C[i * 3 + 1];
    v[3] += C[i * 3 + 2];
    v[4]++;
    vk[i] = j;
  }
  const m = X.length,
    L = new Float32Array(m),
    xyz = new Int16Array(m * 3);
  for (let j = 0; j < m; j++) {
    const v = X[j];
    for (let q = 1; q < 4; q++) v[q] /= v[4];
    L[j] = (v[1] + v[2] + v[3]) / 3;
    xyz[j * 3] = v[0] % A;
    xyz[j * 3 + 1] = ((v[0] / A) | 0) % A;
    xyz[j * 3 + 2] = (v[0] / A / A) | 0;
  }
  const G = 4,
    kaba = new Map(),
    kk = (x, y, z) => (z * 64 + y) * 64 + x;
  for (let j = 0; j < m; j++) {
    const k = kk(xyz[j * 3] >> 2, xyz[j * 3 + 1] >> 2, xyz[j * 3 + 2] >> 2);
    let l = kaba.get(k);
    l || kaba.set(k, (l = []));
    l.push(j);
  }
  // kaba hücre çevresinin alt-orta parlaklığı
  const med = new Map();
  for (const k of kaba.keys()) {
    const x = k % 64,
      y = (k >> 6) % 64,
      z = k >> 12,
      l = [];
    for (let c = -2; c < 3; c++)
      for (let b = -2; b < 3; b++)
        for (let a = -2; a < 3; a++) {
          if (a * a + b * b + c * c > 5 || x + a < 0 || y + b < 0 || z + c < 0) continue;
          const g = kaba.get(kk(x + a, y + b, z + c));
          if (g) for (const j of g) l.push(L[j]);
        }
    l.sort((a, b) => a - b);
    med.set(k, l[l.length >> 1]);
  }
  const par = new Uint8Array(m);
  for (let j = 0; j < m; j++)
    if (L[j] > med.get(kk(xyz[j * 3] >> 2, xyz[j * 3 + 1] >> 2, xyz[j * 3 + 2] >> 2)) + esik) par[j] = 1;
  const kom = (j, r, f) => {
    const x = xyz[j * 3],
      y = xyz[j * 3 + 1],
      z = xyz[j * 3 + 2];
    for (let c = -r; c <= r; c++)
      for (let b = -r; b <= r; b++)
        for (let a = -r; a <= r; a++) {
          if (x + a < 0 || y + b < 0 || z + c < 0 || x + a >= A || y + b >= A || z + c >= A) continue;
          const t = kay.get(K(x + a, y + b, z + c));
          if (t !== undefined && t !== j) f(t);
        }
  };
  let sil = new Uint8Array(m),
    say = 0;
  const gor = new Uint8Array(m);
  for (let s = 0; s < m; s++) {
    if (!par[s] || gor[s]) continue;
    const l = [s];
    gor[s] = 1;
    const a = [1e9, 1e9, 1e9],
      b = [-1, -1, -1];
    for (let i = 0; i < l.length; i++) {
      const j = l[i];
      for (let q = 0; q < 3; q++) {
        a[q] = Math.min(a[q], xyz[j * 3 + q]);
        b[q] = Math.max(b[q], xyz[j * 3 + q]);
      }
      kom(j, 1, (t) => {
        if (par[t] && !gor[t]) {
          gor[t] = 1;
          l.push(t);
        }
      });
    }
    if (Math.max(b[0] - a[0], b[1] - a[1], b[2] - a[2]) * h <= en) {
      say++;
      for (const j of l) sil[j] = 1;
    }
  }
  if (!say) return 0;
  for (let t = 0; t < 2; t++) {
    const y = sil.slice();
    for (let j = 0; j < m; j++)
      if (sil[j])
        kom(j, 1, (t) => {
          if (!par[t]) y[t] = 1;
        });
    sil = y;
  }
  // silinen yer çevresindeki sağlam renkten dolar
  for (let i = 0; i < n; i++) {
    const j = vk[i];
    if (!sil[j]) continue;
    let r = 0,
      g = 0,
      b = 0,
      w = 0;
    kom(j, R, (t) => {
      if (sil[t] || par[t]) return;
      const d =
          Math.hypot(
            xyz[t * 3] * h - 1 - P[i * 3],
            xyz[t * 3 + 1] * h - 1 - P[i * 3 + 1],
            xyz[t * 3 + 2] * h - 1 - P[i * 3 + 2],
          ) / h,
        q = 1 / (d * d * d + 0.5),
        v = X[t];
      r += v[1] * q;
      g += v[2] * q;
      b += v[3] * q;
      w += q;
    });
    if (w) {
      C[i * 3] = r / w;
      C[i * 3 + 1] = g / w;
      C[i * 3 + 2] = b / w;
    }
  }
  return say;
}
