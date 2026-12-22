// Telefondaki motorun sayfa tarafı: görseli hazırlar, ağı alır, dokuyu yazar
import * as THREE from "three";
import { cutout, simplify } from "./mesh.js";
let w = null;
export const motorVar = () =>
  !!window.MODEL_MOTOR && typeof Worker !== "undefined" && !!navigator.storage?.getDirectory;
export const indi = async () => {
  try {
    const k = await (await navigator.storage.getDirectory()).getDirectoryHandle("motor");
    await k.getFileHandle("triplane_q8.onnx.data.tamam");
    return true;
  } catch {
    return false;
  }
};
export async function motorSil() {
  w?.terminate();
  w = null;
  try {
    await (await navigator.storage.getDirectory()).removeEntry("motor", { recursive: true });
  } catch {}
}
// özne karenin %85'i, gri zemin
export async function hazirla(blob) {
  const c = (await cutout(blob, 1024)).canvas,
    x = c.getContext("2d", { willReadFrequently: true }),
    W = c.width,
    H = c.height,
    p = x.getImageData(0, 0, W, H).data;
  let a = W,
    b = H,
    e = -1,
    f = -1,
    n = 0;
  for (let y = 0; y < H; y++)
    for (let i = 0; i < W; i++)
      if (p[(y * W + i) * 4 + 3] > 40) {
        n++;
        if (i < a) a = i;
        if (i > e) e = i;
        if (y < b) b = y;
        if (y > f) f = y;
      }
  if (n < W * H * 0.004)
    throw { kul: "Fotoğrafta nesne ayırt edilemedi. Arka planı sade bir fotoğraf dene." };
  const w_ = e - a + 1,
    h = f - b + 1,
    s = Math.max(w_, h) / 0.85,
    o = document.createElement("canvas");
  o.width = o.height = 512;
  const g = o.getContext("2d", { willReadFrequently: true });
  g.fillStyle = "rgb(128,128,128)";
  g.fillRect(0, 0, 512, 512);
  const k = 512 / s;
  g.imageSmoothingQuality = "high";
  g.drawImage(c, a, b, w_, h, 256 - (w_ * k) / 2, 256 - (h * k) / 2, w_ * k, h * k);
  const q = g.getImageData(0, 0, 512, 512).data,
    t = new Float32Array(3 * 512 * 512);
  for (let i = 0; i < 262144; i++) for (let j = 0; j < 3; j++) t[j * 262144 + i] = q[i * 4 + j] / 255;
  return { t, o };
}
const iste = (m, ak, sig, is) =>
  new Promise((ok, no) => {
    w ||= new Worker(window.MODEL_MOTOR, { type: "module" });
    const bit = () => {
        w && (w.onmessage = w.onerror = null);
        sig?.removeEventListener("abort", ip);
      },
      ip = () => {
        w.terminate();
        bit();
        w = null;
        no(new DOMException("iptal", "AbortError"));
      };
    sig?.addEventListener("abort", ip);
    w.onerror = (e) => {
      bit();
      w?.terminate();
      w = null;
      no({ kul: "Motor açılamadı. Sayfayı yenileyip yeniden dene.", ayr: e.message });
    };
    w.onmessage = ({ data: d }) => {
      if (d.t === "is") is(d.m, d.v);
      else {
        bit();
        if (d.t === "hata") {
          w?.terminate();
          w = null;
          no(d);
        } else ok(d);
      }
    };
    w.postMessage(m, ak);
  });
export async function fotodan3b(blob, { N = 160, ucgen = 24000, tex = 1024, sig } = {}, is = () => {}) {
  is("Fotoğraf hazırlanıyor", 0.01);
  navigator.storage.persist?.();
  const { t } = await hazirla(blob);
  const r = await iste({ t: "uret", g: t, N, kaynak: window.MODEL_KAYNAK }, [t.buffer], sig, is);
  is("Ağ sadeleştiriliyor", 0.83);
  let g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.BufferAttribute(r.P, 3));
  g.setIndex(new THREE.BufferAttribute(r.I, 1));
  const m = new THREE.Mesh(g);
  if (r.I.length / 3 > ucgen) await simplify(m, ucgen / (r.I.length / 3));
  g = m.geometry;
  g.computeVertexNormals();
  // her üçgen çifti dokuda bir kare alır
  const p = g.attributes.position,
    no = g.attributes.normal,
    ix = g.index.array,
    T = ix.length / 3,
    k = Math.ceil(Math.sqrt(Math.ceil(T / 2))),
    s = Math.floor(tex / k),
    Q = new Float32Array(tex * tex * 3).fill(9),
    P = new Float32Array(T * 9),
    Nn = new Float32Array(T * 9),
    U = new Float32Array(T * 6);
  const at = (i, o) => {
      o[0] = p.getX(i);
      o[1] = p.getY(i);
      o[2] = p.getZ(i);
    },
    A = [0, 0, 0],
    B = [0, 0, 0],
    C = [0, 0, 0];
  for (let f = 0; f < T; f++) {
    const c = f >> 1,
      X = (c % k) * s,
      Y = ((c / k) | 0) * s,
      ust = f & 1,
      z = s - 4;
    at(ix[f * 3], A);
    at(ix[f * 3 + 1], B);
    at(ix[f * 3 + 2], C);
    const kr = ust
      ? [
          [s - 1.5, s - 1.5],
          [s - 1.5 - z, s - 1.5],
          [s - 1.5, s - 1.5 - z],
        ]
      : [
          [1.5, 1.5],
          [1.5 + z, 1.5],
          [1.5, 1.5 + z],
        ];
    for (let q = 0; q < 3; q++) {
      const v = ix[f * 3 + q];
      P[f * 9 + q * 3] = p.getX(v);
      P[f * 9 + q * 3 + 1] = p.getY(v);
      P[f * 9 + q * 3 + 2] = p.getZ(v);
      Nn[f * 9 + q * 3] = no.getX(v);
      Nn[f * 9 + q * 3 + 1] = no.getY(v);
      Nn[f * 9 + q * 3 + 2] = no.getZ(v);
      U[f * 6 + q * 2] = (X + kr[q][0]) / tex;
      U[f * 6 + q * 2 + 1] = (Y + kr[q][1]) / tex;
    }
    for (let y = 0; y < s; y++)
      for (let x = 0; x < s; x++) {
        if (x + y >= s - 1 !== !!ust) continue;
        let u = (x + 0.5 - kr[0][0]) / (kr[1][0] - kr[0][0]),
          v = (y + 0.5 - kr[0][1]) / (kr[2][1] - kr[0][1]);
        u = Math.max(0, Math.min(1, u));
        v = Math.max(0, Math.min(1 - u, v));
        const i = ((Y + y) * tex + X + x) * 3;
        for (let q = 0; q < 3; q++) Q[i + q] = A[q] + (B[q] - A[q]) * u + (C[q] - A[q]) * v;
      }
  }
  const dl = [];
  for (let i = 0; i < tex * tex; i++) if (Q[i * 3] < 9) dl.push(i);
  const D = new Float32Array(dl.length * 3);
  dl.forEach((i, j) => {
    D[j * 3] = Q[i * 3];
    D[j * 3 + 1] = Q[i * 3 + 1];
    D[j * 3 + 2] = Q[i * 3 + 2];
  });
  const { c } = await iste({ t: "renk", P: D }, [D.buffer], sig, is);
  const cv = document.createElement("canvas");
  cv.width = cv.height = tex;
  const x = cv.getContext("2d"),
    im = x.createImageData(tex, tex);
  dl.forEach((i, j) => {
    for (let q = 0; q < 3; q++) im.data[i * 4 + q] = Math.max(0, Math.min(255, c[j * 3 + q] * 255));
    im.data[i * 4 + 3] = 255;
  });
  for (let i = 3; i < im.data.length; i += 4) im.data[i] = 255;
  x.putImageData(im, 0, 0);
  const tx = new THREE.CanvasTexture(cv);
  tx.colorSpace = THREE.SRGBColorSpace;
  tx.flipY = false;
  tx.anisotropy = 4;
  const yer = (a) => {
    for (let i = 0; i < a.length; i += 3) {
      const X = a[i],
        Y = a[i + 1],
        Z = a[i + 2];
      a[i] = Y;
      a[i + 1] = Z;
      a[i + 2] = X;
    }
    return a;
  }; // motor: ön +x, yukarı +z
  const y = new THREE.BufferGeometry();
  y.setAttribute("position", new THREE.BufferAttribute(yer(P), 3));
  y.setAttribute("normal", new THREE.BufferAttribute(yer(Nn), 3));
  y.setAttribute("uv", new THREE.BufferAttribute(U, 2));
  y.setIndex(Array.from({ length: T * 3 }, (_, i) => i));
  y.computeBoundingBox();
  const b = y.boundingBox,
    S = b.getSize(new THREE.Vector3()),
    O = b.getCenter(new THREE.Vector3());
  y.translate(-O.x, -b.min.y, -O.z);
  y.scale(1 / Math.max(S.x, S.y, S.z), 1 / Math.max(S.x, S.y, S.z), 1 / Math.max(S.x, S.y, S.z));
  const mt = new THREE.MeshStandardMaterial({ map: tx, roughness: 0.75, metalness: 0 });
  mt.name = "Foto";
  const M = new THREE.Mesh(y, mt);
  M.name = "Model";
  const G = new THREE.Group();
  G.add(M);
  G.userData = { bulut: 1, motor: { gpu: r.gpu, sure: r.sure } };
  return G;
}
