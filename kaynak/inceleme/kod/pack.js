// Veri paketi okuyucu
export let PK = null;
const CT = { float32: Float32Array, uint8: Uint8Array, uint16: Uint16Array, int16: Int16Array };
export async function loadPack(bytes) {
  if (bytes[0] === 0x1f && bytes[1] === 0x8b) {
    if (typeof DecompressionStream !== "undefined")
      bytes = new Uint8Array(
        await new Response(
          new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip")),
        ).arrayBuffer(),
      );
    else {
      const { gunzipSync } = await import("fflate");
      bytes = gunzipSync(bytes);
    }
  }
  const l = new DataView(bytes.buffer, bytes.byteOffset).getUint32(0, true);
  const h = JSON.parse(new TextDecoder().decode(bytes.subarray(4, 4 + l)));
  const base = bytes.byteOffset + 4 + l,
    cache = {};
  const get = (n) => {
    if (cache[n]) return cache[n];
    const a = h.a[n];
    if (!a) return null;
    const C = CT[a.t];
    const o = base + a.o;
    return (cache[n] =
      o % C.BYTES_PER_ELEMENT
        ? new C(bytes.buffer.slice(o, o + a.n * C.BYTES_PER_ELEMENT))
        : new C(bytes.buffer, o, a.n));
  };
  const mc = {};
  const morph = (n) => {
    if (mc[n]) return mc[n];
    const z = get("y_" + n);
    if (!z) throw new Error("morf yok " + n);
    const N = z.length / 2,
      q = new Int16Array(N),
      m = N / 3;
    for (let c = 0; c < 3; c++) {
      let s = 0;
      for (let i = 0; i < m; i++) {
        const k = c * m + i,
          v = (z[k] << 8) | z[N + k];
        s = ((s + ((v >>> 1) ^ -(v & 1))) << 16) >> 16;
        q[k] = s;
      }
    }
    return (mc[n] = { q, m, s: h.morph[n], x: get("x_" + n) });
  };
  return (PK = { h, get, morph, nv: h.nv, bones: h.bones, rigs: h.rigs, hasMorph: (n) => n in h.morph });
}
export function addMorph(P, n, w) {
  if (Math.abs(w) < 1e-4) return;
  const { q, m, s, x } = PK.morph(n);
  const k = s * w;
  if (x)
    for (let i = 0; i < m; i++) {
      const j = x[i] * 3;
      P[j] += q[i] * k;
      P[j + 1] += q[m + i] * k;
      P[j + 2] += q[2 * m + i] * k;
    }
  else
    for (let i = 0, j = 0; i < m; i++, j += 3) {
      P[j] += q[i] * k;
      P[j + 1] += q[m + i] * k;
      P[j + 2] += q[2 * m + i] * k;
    }
}
