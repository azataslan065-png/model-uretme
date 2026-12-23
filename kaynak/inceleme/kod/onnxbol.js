// ONNX grafiğindeki dikkat (attention) hesabını sorgu ekseninde parçalara böler: tepe bellek parça sayısı kadar düşer, sonuç aynıdır.
const td = new TextDecoder(),
  te = new TextEncoder();
export function oku(b) {
  const L = [];
  let p = 0;
  const vi = () => {
    let r = 0n,
      s = 0n;
    for (;;) {
      const x = b[p++];
      r |= BigInt(x & 127) << s;
      if (x < 128) return r;
      s += 7n;
    }
  };
  while (p < b.length) {
    const a = p,
      k = Number(vi()),
      f = k >>> 3,
      w = k & 7;
    let d = null,
      v = 0;
    if (w === 0) v = vi();
    else if (w === 2) {
      const n = Number(vi());
      if (!(n >= 0 && p + n <= b.length)) throw new Error("onnx eksik");
      d = b.subarray(p, p + n);
      p += n;
    } else if (w === 5) p += 4;
    else if (w === 1) p += 8;
    else throw new Error("onnx");
    L.push({ f, w, d, v, ham: b.subarray(a, p) });
  }
  return L;
}
const vy = (n) => {
  const o = [];
  n = BigInt.asUintN(64, BigInt(n));
  do {
    let x = Number(n & 127n);
    n >>= 7n;
    if (n) x |= 128;
    o.push(x);
  } while (n);
  return o;
};
const bir = (l) => {
  let n = 0;
  for (const a of l) n += a.length;
  const o = new Uint8Array(n);
  n = 0;
  for (const a of l) {
    o.set(a, n);
    n += a.length;
  }
  return o;
};
const alan = (f, d) => bir([vy((f << 3) | 2), vy(d.length), d]),
  met = (f, s) => alan(f, te.encode(s)),
  say = (f, n) => Uint8Array.from([...vy(f << 3), ...vy(n)]);
const oz = (ad, i) => alan(5, bir([met(1, ad), say(3, i), say(20, 2)]));
const dugum = (op, g, c, o = [], dom) =>
  alan(
    1,
    bir([
      ...g.map((x) => met(1, x)),
      ...c.map((x) => met(2, x)),
      met(3, "bol_" + c[0]),
      met(4, op),
      ...o,
      ...(dom ? [met(7, dom)] : []),
    ]),
  );
const i64 = (ad, a) =>
  alan(
    5,
    bir([say(1, a.length), say(2, 7), met(8, ad), alan(9, new Uint8Array(BigInt64Array.from(a.map(BigInt)).buffer))]),
  );
export function bol(b, K = 8) {
  const M = oku(b),
    gi = M.findIndex((x) => x.f === 7),
    G = oku(M[gi].d),
    N = [];
  G.forEach((x, i) => {
    if (x.f !== 1) return;
    const n = { i, g: [], c: [], op: "", dom: "", a: [] };
    for (const y of oku(x.d)) {
      if (y.f === 1) n.g.push(td.decode(y.d));
      else if (y.f === 2) n.c.push(td.decode(y.d));
      else if (y.f === 4) n.op = td.decode(y.d);
      else if (y.f === 5) n.a.push(y.ham);
      else if (y.f === 7) n.dom = td.decode(y.d);
    }
    N.push(n);
  });
  const ur = new Map(),
    tk = new Map(),
    son = new Set(G.filter((x) => x.f === 12).map((x) => td.decode(oku(x.d).find((y) => y.f === 1).d)));
  for (const n of N) {
    for (const c of n.c) if (c) ur.set(c, n);
    for (const g of n.g) if (g) (tk.get(g) || tk.set(g, []).get(g)).push(n);
  }
  const tek = (c) => {
      const l = tk.get(c) || [];
      return l.length === 1 && !son.has(c) ? l[0] : null;
    },
    yer = new Map(),
    sil = new Set(),
    is = {};
  for (const n of N) is[n.op] = (is[n.op] || 0) + 1;
  let say_ = 0;
  const ek = [
    i64("bol_m2", [-2]),
    i64("bol_m1", [-1]),
    i64("bol_K", [K]),
    i64("bol_K1", [K - 1]),
    i64("bol_tek", [K - 1]),
  ];
  const parcala = (q, nm) => {
    const d = [
        dugum("Shape", [q], [nm + "sh"]),
        dugum("Slice", [nm + "sh", "bol_m2", "bol_m1"], [nm + "L"]),
        dugum("Div", [nm + "L", "bol_K"], [nm + "s"]),
        dugum("Mul", [nm + "s", "bol_K1"], [nm + "s7"]),
        dugum("Sub", [nm + "L", nm + "s7"], [nm + "sn"]),
        dugum("Expand", [nm + "s", "bol_tek"], [nm + "ilk"]),
        dugum("Concat", [nm + "ilk", nm + "sn"], [nm + "sz"], [oz("axis", 0)]),
      ],
      u = Array.from({ length: K }, (_, i) => nm + "q" + i);
    d.push(dugum("Split", [q, nm + "sz"], u, [oz("axis", -2)]));
    return [d, u];
  };
  for (const S of N) {
    // hazır dikkat düğümü
    if (
      (S.op === "MultiHeadAttention" &&
        S.c.filter(Boolean).length === 1 &&
        S.g[0] &&
        S.g[1] &&
        S.g[2] &&
        !S.g.slice(3).some(Boolean)) ||
      (S.op === "Attention" && !S.dom && S.c.filter(Boolean).length === 1 && S.g[2] && !S.g.slice(3).some(Boolean))
    ) {
      const nm = "bol" + say_++ + "_",
        [d, u] = parcala(S.g[0], nm),
        o = u.map((_, i) => nm + "o" + i);
      u.forEach((q, i) => d.push(dugum(S.op, [q, S.g[1], S.g[2]], [o[i]], S.a, S.dom)));
      d.push(dugum("Concat", o, [S.c[0]], [oz("axis", -2)]));
      yer.set(S.i, d);
      continue;
    }
    if (S.op !== "Softmax") continue;
    const zin = [S];
    let x = S,
      ok = true;
    for (;;) {
      // yukarı: MatMul(q,k)
      const ust = x.g
        .map((g) => ur.get(g))
        .filter((n) => n && /^(MatMul|FusedMatMul|Div|Mul|Cast|Identity)$/.test(n.op) && tek(n.c[0]) === x);
      const mm = ust.find((n) => /MatMul$/.test(n.op)) || (ust.length === 1 ? ust[0] : null);
      if (!mm) {
        ok = false;
        break;
      }
      zin.unshift(mm);
      x = mm;
      if (/MatMul$/.test(mm.op)) break;
      if (zin.length > 6) {
        ok = false;
        break;
      }
    }
    if (!ok) continue;
    x = S;
    for (;;) {
      const n = tek(x.c[0]);
      if (!n || !/^(MatMul|FusedMatMul|Dropout|Identity|Cast|Mul)$/.test(n.op) || n.g[0] !== x.c[0]) {
        ok = false;
        break;
      }
      zin.push(n);
      x = n;
      if (/MatMul$/.test(n.op)) break;
      if (zin.length > 9) {
        ok = false;
        break;
      }
    }
    if (
      !ok ||
      zin.some(
        (z) =>
          /^FusedMatMul$/.test(z.op) &&
          z.a.some((a) => /transA|transBatchA/.test(td.decode(a)) && a[a.length - 3] === 1),
      )
    )
      continue;
    const nm = "bol" + say_++ + "_",
      [d, u] = parcala(zin[0].g[0], nm),
      o = [];
    u.forEach((q, i) => {
      const ad = new Map();
      zin.forEach((z, j) => {
        const c = nm + i + "_" + j;
        const g = z.g.map((g, t) => (j === 0 ? (t === 0 ? q : g) : ad.get(g) || g));
        d.push(dugum(z.op, g, [c], z.a, z.dom));
        ad.set(z.c[0], c);
      });
      o.push(nm + i + "_" + (zin.length - 1));
    });
    d.push(dugum("Concat", o, [x.c[0]], [oz("axis", -2)]));
    zin.forEach((z) => sil.add(z.i));
    yer.set(x.i, d);
  }
  if (!say_) return { b, n: 0, is };
  const Y = [];
  G.forEach((x, i) => {
    if (yer.has(i)) Y.push(...yer.get(i));
    else if (!sil.has(i)) Y.push(x.ham);
  });
  Y.push(...ek);
  return { b: bir(M.map((x, i) => (i === gi ? alan(7, bir(Y)) : x.ham))), n: say_, is };
}
