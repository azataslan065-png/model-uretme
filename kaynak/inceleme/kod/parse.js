// Türkçe tarifi cihaz içi üretici ayarlarına çevirir
import { DEF } from "./human.js";
const COL = {
  siyah: "#1b1b1d",
  beyaz: "#ece9e2",
  kırmızı: "#a02a2a",
  mavi: "#2c5590",
  lacivert: "#1f2c4a",
  yeşil: "#38633f",
  sarı: "#d5ab35",
  turuncu: "#cf6a2c",
  mor: "#5f3f82",
  pembe: "#cf7f97",
  gri: "#7c8086",
  kahverengi: "#5b3d28",
  bej: "#c9b490",
  bordo: "#6a1f2b",
  haki: "#5c5f3d",
  turkuaz: "#2b8e93",
};
const HC = {
  siyah: "#14100e",
  kumral: "#6b4526",
  sarı: "#c19a5b",
  sarışın: "#c19a5b",
  kahverengi: "#3b2415",
  kızıl: "#7a3216",
  beyaz: "#dedbd5",
  gri: "#8e8d8b",
  kır: "#8e8d8b",
  esmer: "#19120e",
};
const EC = {
  mavi: "#4f7fa8",
  yeşil: "#4a6b4f",
  ela: "#7a6436",
  kahverengi: "#4b2d17",
  siyah: "#1f130c",
  gri: "#7f8a90",
};
const col = (t, re, M) => {
  const k = Object.keys(M).join("|");
  const m = t.match(new RegExp(`(${k})\\s+(?:renkli\\s+|bir\\s+)?(?:${re})`));
  return m && M[m[1]];
};
// Claude'un verdiği insan özellikleri
const SEC = {
    sac: ["hair", "kisa kivircik uzun kut atkuyrugu kazinmis kel"],
    sakal: ["beard", "yok kirli kisa uzun keci biyik"],
    ust: ["top", "tisort uzunkol kazak kapuson atlet ceket forma"],
    ustKumas: ["topM", "pamuk kot orgu deri yun teknik takim cizgili duz"],
    alt: ["bottom", "kot sort etek uzunetek tayt"],
    altKumas: ["bottomM", "pamuk kot orgu deri yun teknik takim cizgili duz"],
    ayakkabi: ["shoe", "spor bot yalin"],
  },
  RNK = { sacRenk: "hairC", goz: "eye", ustRenk: "topC", altRenk: "bottomC", ayakkabiRenk: "shoeC" },
  SAY = {
    yas: ["age", 10, 90],
    boy: ["height", 120, 215],
    kilo: ["weight", -1, 1],
    kas: ["muscle", -1, 1],
    ten: ["skin", 0, 1],
    cil: ["freck", 0, 1],
  };
export function insanP(o) {
  const p = parseHuman(
    `${Number.isFinite(+o.yas) ? (+o.yas | 0) + " yaşında " : ""}${o.cins === "kadin" ? "kadın" : "erkek"}. ${o.tarif || ""}`,
  );
  for (const k in SAY) {
    const v = +o[k],
      [n, a, b] = SAY[k];
    if (o[k] != null && Number.isFinite(v)) p[n] = Math.max(a, Math.min(b, v));
  }
  for (const k in SEC) if (SEC[k][1].split(" ").includes(o[k])) p[SEC[k][0]] = o[k];
  for (const k in RNK) if (/^#[0-9a-f]{6}$/i.test(o[k] || "")) p[RNK[k]] = o[k];
  if (p.age < 18) {
    p.weight = Math.min(0.5, p.weight);
    p.beard = "yok";
  }
  return p;
}
// Türkçede asıl nesne tamlamanın sonundadır: "çocuk bisikleti" bir bisiklettir
const SON = /^(modeli?|modelini|3d|3b|üret|yap|çiz|tasarla|oluştur|istiyorum|olsun|lütfen|bana|bir|resmi)$/;
const EK =
  /^(insan|adam|erkek|kadın|kız|çocuk|oğlan|genç|dede|nine|sporcu|futbolcu|güreşçi|delikanlı|teyze|amca|yaşlı|kişi)$/;
export const anaAd = (t) => {
  const w = t
    .toLocaleLowerCase("tr")
    .split(/[,.;\n]/)[0]
    .replace(/[^\p{L}\p{N}\s-]/gu, " ")
    .trim()
    .split(/\s+/)
    .filter(Boolean);
  while (w.length > 1 && SON.test(w[w.length - 1])) w.pop();
  return {
    son: w[w.length - 1] || "",
    iki: w.slice(-2).join(" "),
    ve: /\s(ve|ile)\s|\+/.test(t.toLocaleLowerCase("tr")),
  };
};
export const insanAd = (a) => !a.ve && EK.test(a.son);
export function parseHuman(text) {
  const t = " " + text.toLocaleLowerCase("tr") + " ",
    p = structuredClone(DEF),
    has = (r) => r.test(t);
  p.seed = (1 + Math.random() * 9999) | 0;
  if (has(/kadın|\bkız(?!ıl|gın|ar)|teyze|nine|hanım/)) {
    p.sex = 0;
    p.hair = "uzun";
    p.height = 166;
    p.hairC = "#3b2415";
    p.lipK = 0.8;
    p.brow = 0.65;
    p.muscle = -0.05;
  }
  let m = t.match(/(\d{1,2})\s*yaş/);
  if (m) p.age = Math.max(10, Math.min(90, +m[1]));
  else if (has(/çocuk|\bkız çocu|oğlan/)) p.age = 10;
  else if (has(/yaşlı|dede|nine/)) p.age = 76;
  else if (has(/orta yaş/)) p.age = 48;
  else if (has(/genç|delikanlı/)) p.age = 21;
  if (p.age < 18) {
    p.height = Math.round(138 + (p.age - 10) * (p.sex ? 4.9 : 3.4));
    p.top = "kapuson";
    p.topM = "yun";
    p.topC = "#c9553d";
    p.muscle = 0;
    if (!p.sex) p.hair = "kut";
  }
  if (p.age > 62) {
    p.hairC = "#c9c6c0";
    p.muscle = -0.3;
    if (!p.sex) p.hair = "kut";
  } else if (p.age > 50) p.hairC = "#6e6a66";
  if ((m = t.match(/(\d{3})\s*cm/))) p.height = Math.max(120, Math.min(215, +m[1]));
  else if ((m = t.match(/(?<!\d)([12])[.,](\d{2})(?!\d|\s*(?:kg|kilo|yaş|lira|tl))/)))
    p.height = Math.max(120, Math.min(215, +m[1] * 100 + +m[2]));
  else if (has(/uzun boylu/)) p.height += 12;
  else if (has(/kısa boylu/)) p.height -= 12;
  if (has(/şişman|kilolu|obez|tombul/)) {
    p.weight = 0.85;
    p.s.head_fat = 0.6;
  }
  if (has(/zayıf|ince|sıska/)) p.weight = -0.7;
  if (has(/kaslı|güçlü|atletik|vücutçu|güreşçi/)) {
    p.muscle = 0.85;
    p.s.vshape = 0.6;
    p.s.shoulder = 0.4;
  }
  if (has(/sporcu|futbolcu/)) {
    p.muscle = 0.5;
    p.top = "forma";
    p.topM = "teknik";
    p.bottom = "sort";
    p.bottomM = "teknik";
  }
  if (has(/esmer/)) {
    p.skin = 0.52;
  }
  if (has(/siyahi|koyu tenli/)) p.skin = 0.86;
  if (has(/beyaz tenli|açık tenli|solgun/)) p.skin = 0.08;
  if (has(/buğday/)) p.skin = 0.42;
  if (has(/çilli/)) p.freck = 0.8;
  if (has(/\bkel\b/)) p.hair = "kel";
  else if (has(/kazınmış|sıfır saç/)) p.hair = "kazinmis";
  else if (has(/kıvırcık/)) p.hair = "kivircik";
  else if (has(/at kuyruğu/)) p.hair = "atkuyrugu";
  else if (has(/uzun (\S+ )?saç/)) p.hair = "uzun";
  else if (has(/küt saç|kısa (\S+ )?saçlı kadın/)) p.hair = "kut";
  else if (has(/kısa (\S+ )?saç/)) p.hair = p.sex ? "kisa" : "kut";
  const hc =
    col(t, "saç", HC) || (has(/sarışın/) && HC.sarışın) || (has(/kumral/) && HC.kumral) || (has(/kızıl/) && HC.kızıl);
  if (hc) p.hairC = hc;
  const ec = col(t, "göz", EC);
  if (ec) p.eye = ec;
  if (has(/uzun sakal/)) p.beard = "uzun";
  else if (has(/kirli sakal/)) p.beard = "kirli";
  else if (has(/keçi sakal/)) p.beard = "keci";
  else if (has(/sakall?ı?/) && !has(/sakalsız/)) p.beard = "kisa";
  else if (has(/bıyık/)) p.beard = "biyik";
  for (const [r, k, mt] of [
    [/ceket|mont/, "ceket", "deri"],
    [/kazak/, "kazak", "orgu"],
    [/sweat|kapüşon/, "kapuson", "yun"],
    [/atlet\b/, "atlet", "pamuk"],
    [/forma/, "forma", "teknik"],
    [/gömlek|uzun kollu/, "uzunkol", "takim"],
    [/tişört/, "tisort", "pamuk"],
  ])
    if (has(r)) {
      p.top = k;
      p.topM = mt;
    }
  for (const [r, k, mt] of [
    [/şort/, "sort", "pamuk"],
    [/uzun etek/, "uzunetek", "pamuk"],
    [/etek/, "etek", "takim"],
    [/tayt/, "tayt", "teknik"],
    [/kot/, "kot", "kot"],
    [/pantolon/, "kot", "takim"],
  ])
    if (has(r)) {
      p.bottom = k;
      p.bottomM = mt;
      break;
    }
  if (has(/deri/)) p.topM = "deri";
  if (has(/çizgili/)) p.topM = "cizgili";
  if (has(/bot\b|çizme/)) {
    p.shoe = "bot";
    p.shoeC = "#33261c";
    p.shoeC2 = "#1d1a18";
  }
  if (has(/yalın ?ayak/)) p.shoe = "yalin";
  const tc = col(t, "tişört|kazak|ceket|mont|gömlek|sweat|kapüşon|forma|atlet|uzun kollu|deri|kot ceket", COL);
  if (tc) p.topC = tc;
  const bc = col(t, "pantolon|şort|etek|tayt|kot", COL);
  if (bc) p.bottomC = bc;
  const sc = col(t, "ayakkabı|bot", COL);
  if (sc) p.shoeC = sc;
  if (p.age < 18 && p.weight > 0.5) p.weight = 0.5;
  return p;
}
