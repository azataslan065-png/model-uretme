// Cihazda çalışan tasarımcı: Türkçe cümleden, tarif motorunun diliyle parçalı ve oynar model kurar
// \b Türkçe harfleri tanımaz; kendi sözcük sınırımız
const TS = (r) =>
  new RegExp(
    r.source.replace(/\\b/g, (m, i) => (i === 0 || /[(|]/.test(r.source[i - 1]) ? "(?<!\\p{L})" : "(?!\\p{L})")),
    r.flags.replace("u", "") + "u",
  );
const RK = [
  [/kırmızı/g, "#a8231f"],
  [/bordo/g, "#5e1420"],
  [/turuncu/g, "#d2691e"],
  [/sarı/g, "#d9ac24"],
  [/yeşil/g, "#33704a"],
  [/lacivert/g, "#1c2c55"],
  [/turkuaz/g, "#2b8e93"],
  [/mavi/g, "#2f62a3"],
  [/\bmor\b/g, "#5e3a8c"],
  [/pembe/g, "#d08aa0"],
  [/siyah/g, "#1c1d20"],
  [/beyaz/g, "#efede7"],
  [/gri|antrasit/g, "#80868b"],
  [/kahverengi/g, "#6a4326"],
  [/krem|bej/g, "#d9cba8"],
  [/altın/g, "#c9a040"],
  [/gümüş/g, "#b9bdc1"],
  [/bakır/g, "#b0653a"],
].map(([r, v]) => [TS(r), v]);
const MZ = [
  [/ahşap|tahta|ceviz|meşe|çam/g, "ahsap"],
  [/metal|çelik|demir|alüminyum/g, "metal"],
  [/cam(?:dan|lı)?\b/g, "cam"],
  [/plastik/g, "duz"],
  [/kumaş|kadife|keten/g, "kumas"],
  [/\bderi/g, "deri"],
  [/mermer|taş/g, "tas"],
  [/krom|parlak metal/g, "krom"],
].map(([r, v]) => [TS(r), v]);
const SY = { bir: 1, iki: 2, üç: 3, dört: 4, beş: 5, altı: 6, yedi: 7, sekiz: 8, dokuz: 9, on: 10, tek: 1, çift: 2 };
export const kucuk = (t) => t.toLocaleLowerCase("tr").replace(/\s+/g, " ").trim();
const sonra = (t, L) => {
  let b = null,
    p = -1;
  for (const [r, v] of L) {
    for (const m of t.matchAll(r))
      if (m.index >= p) {
        p = m.index;
        b = v;
      }
  }
  return b;
};
export const renkBul = (t) => sonra(kucuk(t), RK),
  malBul = (t) => sonra(kucuk(t), MZ);
const adet = (t, re, d, a = 0, b = 12) => {
  let v = null;
  for (const m of t.matchAll(new RegExp(`(\\d+|${Object.keys(SY).join("|")})\\s*(?:adet |tane )?(?:${re})`, "g")))
    v = SY[m[1]] ?? +m[1];
  if (v == null && new RegExp(`(?:${re})(?:s[ıiuü]z)`).test(t)) v = 0;
  return Math.max(a, Math.min(b, v ?? d));
};
export const olcuBul = (t) => {
  const o = {};
  for (const m of kucuk(t).matchAll(
    /(?:(en|genişli[kğ]|boy|yüksekli[kğ]|derinli[kğ]|çap)[a-zığüşöç]*\s*)?(\d+(?:[.,]\d+)?)\s*(cm|santim|mm|metre|m)\b\s*(en|geniş|boy|yüksek|derin|çap)?/g,
  )) {
    const v = +m[2].replace(",", ".") * { cm: 0.01, santim: 0.01, mm: 0.001, metre: 1, m: 1 }[m[3]],
      k = (m[1] || m[4] || "boy")[0];
    o[{ e: "en", g: "en", ç: "en", b: "boy", y: "boy", d: "der" }[k]] = v;
  }
  return o;
};
// kısa yazımlar
const K = (m, b, p, x) => ({ s: "kutu", m, b, p, ...x }),
  S = (m, r, h, p, x) => ({ s: "silindir", m, r, h, p, ...x }),
  B = (m, n, r, x) => ({ s: "boru", m, n, r, ...x }),
  To = (m, n, x) => ({ s: "torna", m, n, ...x }),
  G = (p, alt, x) => ({ s: "grup", p, alt, ...x }),
  Ku = (m, b, p, x) => ({ s: "kure", m, b: Array.isArray(b) ? b : [b, b, b], p, ...x }),
  Lo = (m, k, x) => ({ s: "loft", m, kesit: k, ...x });
const ac = (e, ad, aci, eksen = "y", x) => ({
    ad,
    sure: 1.2,
    dongu: false,
    kanallar: [{ e, tip: "don", eksen, aci }],
    ...x,
  }),
  kay = (e, ad, yol) => ({ ad, sure: 1.2, dongu: false, kanallar: [{ e, tip: "kay", yol }] }),
  don = (e, ad, eksen, sure = 2, x) => ({
    ad,
    sure,
    dongu: true,
    kanallar: [{ e, tip: "don", eksen, aci: 360 }],
    ...x,
  });
const kulp = (m, x, y, z, h = 0.14, e, yat) =>
  B(
    m,
    yat
      ? [
          [x - h / 2, y, z],
          [x - h / 2, y, z + 0.028],
          [x + h / 2, y, z + 0.028],
          [x + h / 2, y, z],
        ]
      : [
          [x, y - h / 2, z],
          [x, y - h / 2, z + 0.028],
          [x, y + h / 2, z + 0.028],
          [x, y + h / 2, z],
        ],
    0.0055,
    { duz: true, e },
  );
const gov = (q, d = "#a77a4c", tur = "ahsap") => {
  const t = q.m && q.m !== "tas" ? q.m : q.m === "tas" ? "duz" : tur;
  return {
    tur: t,
    renk:
      q.r ||
      (t === "metal" ? "#9aa0a5" : t === "cam" ? "#bcd6dc" : t === "ahsap" ? (tur === "ahsap" ? d : "#a77a4c") : d),
    ...(t === "duz" ? { puruz: 0.45 } : {}),
  };
};
const CEL = { tur: "celik", renk: "#9a9ea2" },
  LAS = { tur: "lastik", renk: "#1b1c1e" },
  KRM = { tur: "krom", renk: "#c9ccd0" },
  CAM = { tur: "cam", renk: "#b9d3da", saydam: 0.7 };
// kasa: içi boş dolap gövdesi
const kasa = (m, ic, W, H, D, y, t = 0.02) => [
  K(m, [t, H, D], [-W / 2 + t / 2, y + H / 2, 0]),
  K(m, [t, H, D], [W / 2 - t / 2, y + H / 2, 0]),
  K(m, [W - 2 * t, t, D], [0, y + t / 2, 0]),
  K(m, [W - 2 * t, t, D], [0, y + H - t / 2, 0]),
  K(ic, [W - 2 * t, H - 2 * t, 0.008], [0, y + H / 2, -D / 2 + 0.005]),
];
// yan yana kapaklar; [x0,x1]×[y0,y1], ön yüz z
const kapaklar = (
  P,
  E,
  Hr,
  n,
  x0,
  x1,
  y0,
  y1,
  z,
  { m = "Govde", cam = false, t = 0.02, kl = "Kulp", on = "kapi", ad = "Kapı", cita = true } = {},
) => {
  const w = (x1 - x0) / n,
    say = Object.keys(E).filter((e) => e.startsWith(on)).length;
  const kn = [];
  for (let i = 0; i < n; i++) {
    const a = x0 + i * w + 0.0015,
      b = x0 + (i + 1) * w - 0.0015,
      sol = n === 1 ? true : i % 2 === 0,
      e = on + (say + i + 1),
      c = (a + b) / 2,
      W = b - a,
      H = y1 - y0 - 0.003,
      yo = (y0 + y1) / 2;
    E[e] = { p: [sol ? a : b, yo, z + t] };
    if (cam) {
      const k = Math.min(0.055, W * 0.16);
      P.push(
        K(m, [k, H, t], [a + k / 2, yo, z + t / 2], { e }),
        K(m, [k, H, t], [b - k / 2, yo, z + t / 2], { e }),
        K(m, [W - 2 * k, k, t], [c, y0 + k / 2 + 0.0015, z + t / 2], { e }),
        K(m, [W - 2 * k, k, t], [c, y1 - k / 2 - 0.0015, z + t / 2], { e }),
        K("Cam", [W - 2 * k, H - 2 * k, 0.005], [c, yo, z + t / 2], { e, yuvarla: 0 }),
      );
    } else {
      P.push(K(m, [W, H, t], [c, yo, z + t / 2], { e, yuvarla: 0.002 }));
      if (cita && W > 0.2 && H > 0.3) {
        const k = Math.min(0.06, W * 0.16);
        P.push(
          K(m, [W - 2 * k, 0.012, 0.007], [c, y0 + k, z + t + 0.003], { e }),
          K(m, [W - 2 * k, 0.012, 0.007], [c, y1 - k, z + t + 0.003], { e }),
          K(m, [0.012, H - 2 * k, 0.007], [a + k, yo, z + t + 0.003], { e }),
          K(m, [0.012, H - 2 * k, 0.007], [b - k, yo, z + t + 0.003], { e }),
        );
      }
    }
    P.push(
      kulp(kl, sol ? b - 0.035 : a + 0.035, H > 1.2 ? y0 + H * 0.5 : yo, z + t - 0.001, Math.min(0.16, H * 0.4), e),
    );
    kn.push({ e, tip: "don", eksen: "y", aci: sol ? -105 : 105 });
  }
  Hr.push({ ad: n > 1 ? ad + "lar açılır" : ad + " açılır", sure: 1.3, dongu: false, kanallar: kn });
  if (n > 1)
    kn.slice(0, 4).forEach((k, i) =>
      Hr.push({ ad: `${i + 1}. ${ad.toLocaleLowerCase("tr")} açılır`, sure: 1.2, dongu: false, kanallar: [k] }),
    );
};
// çekmeceler: sütun × satır
const cekmeceler = (P, E, Hr, nx, ny, x0, x1, y0, y1, z, D, { m = "Govde", ic = "Ic", kl = "Kulp" } = {}) => {
  const w = (x1 - x0) / nx,
    h = (y1 - y0) / ny,
    kn = [];
  for (let i = 0; i < nx; i++)
    for (let j = 0; j < ny; j++) {
      const e = "cekmece" + (kn.length + 1),
        x = x0 + (i + 0.5) * w,
        y = y0 + (j + 0.5) * h,
        W = w - 0.003,
        H = h - 0.003,
        d = D * 0.84,
        wi = w - 0.05,
        hi = H * 0.68;
      E[e] = { p: [x, y, z] };
      P.push(
        K(m, [W, H, 0.02], [x, y, z + 0.01], { e, yuvarla: 0.002 }),
        K(ic, [wi, 0.008, d], [x, y - hi / 2, z - d / 2 - 0.0005], { e }),
        K(ic, [0.012, hi, d], [x - wi / 2 + 0.006, y, z - d / 2 - 0.0005], { e }),
        K(ic, [0.012, hi, d], [x + wi / 2 - 0.006, y, z - d / 2 - 0.0005], { e }),
        K(ic, [wi - 0.024, hi, 0.012], [x, y, z - d + 0.006], { e }),
        kulp(kl, x, y, z + 0.019, Math.min(0.16, W * 0.4), e, true),
      );
      kn.push({ e, tip: "kay", yol: [0, 0, D * 0.6] });
    }
  Hr.push({
    ad: kn.length > 1 ? "Çekmeceler açılır" : "Çekmece açılır",
    sure: 1.3,
    dongu: false,
    kanallar: kn.map((k, i) => ({ ...k, yol: [0, 0, D * (0.62 - 0.32 * (ny > 1 ? (i % ny) / (ny - 1) : 0))] })),
  });
  if (kn.length > 1)
    kn.slice(0, 5).forEach((k, i) =>
      Hr.push({ ad: `${i + 1}. çekmece açılır`, sure: 1.2, dongu: false, kanallar: [k] }),
    );
};
const ayak4 = (m, W, D, h, r = 0.018, r2 = 0.012, ic = 0.05) =>
  S(m, r2, h, [W / 2 - ic, h / 2, D / 2 - ic], { r2: r, ayna: "xz" });
const teker = (x, y, z, r, e, w = 0.05) => [
  S("Lastik", r, w, [x, y, z], { don: [0, 0, 90], e, pah: r * 0.14 }),
  S("Jant", r * 0.62, w + 0.006, [x, y, z], { don: [0, 0, 90], e }),
];
// ---- aileler ----  q:{t,r(renk),m(malzeme),en,boy,der}
const A = [];
const ek = (re, ad, f) => A.push({ re: TS(re), ad, f });
ek(/buzdolab/, "Buzdolabı", (q) => {
  const H = q.boy || 1.8,
    W = q.en || 0.7,
    D = q.der || 0.68,
    c = /çift kapı|iki kapı|gardırop tip/.test(q.t),
    P = kasa("Govde", "Ic", W, H - 0.05, D - 0.06, 0.05, 0.035),
    E = {},
    R = [],
    z = (D - 0.06) / 2,
    o = c ? 0 : H * 0.66;
  P.push(K("Koyu", [W - 0.06, 0.05, D - 0.12], [0, 0.025, 0]));
  const yk = (a, b, n, e) => {
    const y = (a + b) / 2,
      h = b - a - 0.006;
    for (let i = 0; i < n; i++) {
      const w = W / n - 0.004,
        x = n > 1 ? ((i - 0.5) * W) / 2 : 0,
        s = n > 1 ? i === 0 : true,
        ej = e + (n > 1 ? i + 1 : "");
      E[ej] = { p: [x + (s ? -w / 2 : w / 2), y, z + 0.055] };
      P.push(
        K("Govde", [w, h, 0.055], [x, y, z + 0.0285], { e: ej, yuvarla: 0.012 }),
        kulp(
          "Kulp",
          x + (s ? w / 2 - 0.05 : -w / 2 + 0.05),
          y + (b - a < 0.7 ? -h * 0.1 : 0),
          z + 0.055,
          Math.min(0.42, h * 0.55),
          ej,
        ),
        K("Ic", [w - 0.09, 0.05, 0.05], [x, y - h * 0.28, z - 0.024], { e: ej }),
        K("Ic", [w - 0.09, 0.05, 0.05], [x, y + h * 0.12, z - 0.024], { e: ej }),
      );
    }
  };
  if (c) {
    yk(0.05, H, 2, "kapi");
    R.push({
      ad: "Kapılar açılır",
      sure: 1.3,
      dongu: false,
      kanallar: [
        { e: "kapi1", tip: "don", eksen: "y", aci: -105 },
        { e: "kapi2", tip: "don", eksen: "y", aci: 105 },
      ],
    });
  } else {
    yk(0.05, o, 1, "alt_kapi");
    yk(o, H, 1, "ust_kapi");
    P.push(K("Govde", [W - 0.07, 0.04, D - 0.12], [0, o, -0.02]));
    R.push(ac("alt_kapi", "Alt kapı açılır", -105), ac("ust_kapi", "Buzluk açılır", -105), {
      ad: "İki kapı açılır",
      sure: 1.3,
      dongu: false,
      kanallar: [
        { e: "alt_kapi", tip: "don", eksen: "y", aci: -105 },
        { e: "ust_kapi", tip: "don", eksen: "y", aci: -105 },
      ],
    });
  }
  const ust = c ? H - 0.3 : o - 0.25;
  for (let i = 0; i < 3; i++)
    P.push(K("Cam", [W - 0.075, 0.006, D - 0.24], [0, 0.42 + ((ust - 0.42) * i) / 2, -0.045]));
  P.push(
    K("Sebze", [W - 0.1, 0.18, D - 0.26], [0, 0.19, -0.045]),
    K("Isik", [0.16, 0.012, 0.05], [0, (c ? H - 0.035 : o - 0.02) - 0.008, -0.05]),
  );
  return {
    malzemeler: {
      Govde: q.m === "metal" || !q.r ? { tur: "metal", renk: q.r || "#c3c7ca" } : { tur: "boya", renk: q.r },
      Ic: { tur: "duz", renk: "#eef0f1", puruz: 0.4 },
      Kulp: CEL,
      Koyu: { tur: "duz", renk: "#232527" },
      Cam: CAM,
      Sebze: { tur: "cam", renk: "#dfeaf0", saydam: 0.45 },
      Isik: { tur: "isik", renk: "#fff6e0", guc: 1.6 },
    },
    P,
    E,
    R,
  };
});
ek(/çamaşır makine|kurutma makine/, "Çamaşır makinesi", (q) => {
  const H = q.boy || 0.85,
    W = q.en || 0.6,
    D = q.der || 0.58,
    z = D / 2,
    y = H * 0.46,
    r = W * 0.27,
    E = { kapak: { p: [-r - 0.03, y, z + 0.035] }, tambur: { p: [0, y, 0] } };
  return {
    malzemeler: {
      Govde: { tur: "boya", renk: q.r || "#eceeef" },
      Kapak: { tur: "krom", renk: "#c4c8cc" },
      Cam: { tur: "cam", renk: "#9fb7bf", saydam: 0.6 },
      Tambur: { tur: "metal", renk: "#b6babd" },
      Koyu: { tur: "duz", renk: "#1d1f22", puruz: 0.3 },
      Ekran: { tur: "isik", renk: "#7fd6ff", guc: 1.2 },
    },
    P: [
      {
        s: "cek",
        m: "Govde",
        n: [
          [-W / 2, 0.02],
          [W / 2, 0.02],
          [W / 2, H],
          [-W / 2, H],
        ],
        d: 0.03,
        p: [0, 0, z - 0.015],
        delik: [
          Array.from({ length: 32 }, (_, i) => [
            r * 1.02 * Math.cos((i / 16) * Math.PI),
            y + r * 1.02 * Math.sin((i / 16) * Math.PI),
          ]),
        ],
      },
      K("Govde", [0.02, H - 0.02, D - 0.031], [W / 2 - 0.01, H / 2 + 0.01, -0.0155], { ayna: "x" }),
      K("Govde", [W - 0.041, 0.02, D - 0.031], [0, H - 0.01, -0.0155]),
      K("Govde", [W - 0.041, 0.02, D - 0.031], [0, 0.03, -0.0155]),
      K("Govde", [W - 0.041, H - 0.061, 0.012], [0, H / 2 + 0.01, -z + 0.007]),
      { s: "simit", m: "Koyu", R: r * 1.03, r: 0.016, p: [0, y, z + 0.004] },
      S("Tambur", r * 0.96, D * 0.62, [0, y, -0.02], { don: [90, 0, 0], e: "tambur", alt: [] }),
      {
        s: "silindir",
        m: "Koyu",
        r: r * 0.86,
        h: 0.004,
        p: [0, y, -0.02 + D * 0.31 + 0.0025],
        don: [90, 0, 0],
        e: "tambur",
      },
      {
        s: "silindir",
        m: "Tambur",
        r: 0.012,
        h: 0.008,
        p: [r * 0.6, y, -0.02 + D * 0.31 + 0.007],
        don: [90, 0, 0],
        e: "tambur",
      },
      K("Tambur", [0.03, r * 0.5, 0.03], [0, y + r * 0.55, -0.02 + D * 0.31 + 0.017], { e: "tambur" }),
      K("Tambur", [r * 0.5, 0.03, 0.03], [r * 0.55 * -1, y, -0.02 + D * 0.31 + 0.017], { e: "tambur" }),
      { s: "simit", m: "Kapak", R: r * 0.98, r: 0.026, p: [0, y, z + 0.037], e: "kapak" },
      { s: "kure", m: "Cam", b: [r * 1.8, r * 1.8, 0.09], p: [0, y, z + 0.034], e: "kapak" },
      K("Kapak", [0.03, 0.1, 0.02], [r * 1.02, y, z + 0.062], { e: "kapak" }),
      K("Koyu", [W * 0.44, 0.07, 0.006], [W * 0.2, H - 0.075, z + 0.003]),
      K("Ekran", [0.1, 0.035, 0.004], [W * 0.12, H - 0.075, z + 0.008]),
      S("Kapak", 0.034, 0.03, [W * 0.33, H - 0.075, z + 0.02], { don: [90, 0, 0] }),
      K("Govde", [W * 0.34, 0.085, 0.008], [-W * 0.29, H - 0.075, z + 0.004]),
      { s: "silindir", m: "Koyu", r: 0.02, h: 0.022, p: [W / 2 - 0.06, 0.011, D / 2 - 0.06], ayna: "xz" },
    ],
    E,
    R: [ac("kapak", "Kapak açılır", -110), don("tambur", "Yıkama döner", "z", 1.6)],
  };
});
ek(/fırın|bulaşık makine|\bocak/, "Fırın", (q) => {
  const b = /bulaşık/.test(q.t),
    oc = !b,
    H = q.boy || 0.85,
    W = q.en || 0.6,
    D = q.der || 0.6,
    z = D / 2 - 0.02,
    E = { kapak: { p: [0, 0.12, z] } },
    P = [
      ...kasa("Govde", "Ic", W, H - 0.11 - 0.02, D - 0.04, 0.08, 0.022),
      K("Koyu", [W - 0.08, 0.08, D - 0.12], [0, 0.04, 0]),
      K("Govde", [W, 0.11, D - 0.02], [0, H - 0.055, -0.01]),
      K("Kapak", [W - 0.006, H - 0.255, 0.03], [0, 0.12 + (H - 0.255) / 2, z + 0.0155], { e: "kapak", yuvarla: 0.004 }),
      B(
        "Kulp",
        [
          [-W * 0.4, H - 0.18, z + 0.03],
          [-W * 0.4, H - 0.18, z + 0.065],
          [W * 0.4, H - 0.18, z + 0.065],
          [W * 0.4, H - 0.18, z + 0.03],
        ],
        0.008,
        { duz: true, e: "kapak" },
      ),
    ];
  if (!b) P.push(K("Cam", [W * 0.72, H * 0.36, 0.004], [0, H * 0.42, z + 0.0325], { e: "kapak" }));
  for (let i = 0; i < (b ? 2 : 3); i++)
    P.push({
      s: "silindir",
      m: "Kulp",
      r: 0.0025,
      h: W - 0.05,
      p: [0, b ? 0.28 + i * 0.25 : 0.26 + i * 0.13, -D * 0.32],
      don: [0, 0, 90],
      tekrar: { n: 14, adim: [0, 0, D * 0.045] },
    });
  P.push({
    s: "silindir",
    m: "Kulp",
    r: 0.02,
    h: 0.028,
    p: [-W * 0.36, H - 0.055, D / 2 - 0.006],
    don: [90, 0, 0],
    tekrar: { n: b ? 2 : 5, adim: [W * 0.18, 0, 0] },
  });
  if (oc) {
    P.push(K("Koyu", [W - 0.02, 0.008, D - 0.05], [0, H + 0.004, -0.01]));
    for (const [x, y] of [
      [-1, -1],
      [1, -1],
      [-1, 1],
      [1, 1],
    ])
      P.push(
        S("Kulp", 0.045, 0.014, [x * W * 0.23, H + 0.015, y * D * 0.21 - 0.01]),
        {
          s: "simit",
          m: "Koyu",
          R: 0.075,
          r: 0.005,
          p: [x * W * 0.23, H + 0.03, y * D * 0.21 - 0.01],
          don: [90, 0, 0],
        },
        {
          s: "kutu",
          m: "Koyu",
          b: [0.17, 0.008, 0.008],
          p: [x * W * 0.23, H + 0.028, y * D * 0.21 - 0.01],
          tekrar: { n: 2, cevre: "y", aci: 180 },
        },
      );
  }
  return {
    ad: b ? "Bulaşık makinesi" : "Fırın",
    malzemeler: {
      Govde: { tur: "metal", renk: q.r || "#b8bcc0" },
      Kapak: b ? { tur: "metal", renk: q.r || "#c3c7ca" } : { tur: "duz", renk: q.r || "#25282b", puruz: 0.25 },
      Ic: { tur: "duz", renk: "#3a3d40", puruz: 0.6 },
      Kulp: CEL,
      Koyu: { tur: "duz", renk: "#1b1d1f", puruz: 0.4 },
      Cam: { tur: "koyucam", renk: "#0d1013" },
    },
    P,
    E,
    R: [ac("kapak", "Kapak açılır", 88, "x")],
  };
});
ek(/mikrodalga/, "Mikrodalga", (q) => {
  const W = q.en || 0.5,
    H = q.boy || 0.29,
    D = q.der || 0.38,
    z = D / 2 - 0.02,
    dw = W * 0.72;
  return {
    malzemeler: {
      Govde: { tur: "metal", renk: q.r || "#a9adb1" },
      Ic: { tur: "duz", renk: "#d9dcdd", puruz: 0.4 },
      Koyu: { tur: "duz", renk: "#1a1c1e", puruz: 0.3 },
      Cam: { tur: "koyucam", renk: "#0c0e10" },
      Tabak: { tur: "cam", renk: "#d5e4ea", saydam: 0.6 },
      Kulp: CEL,
      Ekran: { tur: "isik", renk: "#7dffb0", guc: 1.4 },
    },
    P: [
      ...kasa("Govde", "Ic", W, H, D - 0.04, 0.012, 0.014),
      K("Ic", [0.012, H - 0.03, D - 0.07], [-W / 2 + dw, H / 2 + 0.012, 0]),
      K("Koyu", [dw - 0.002, H - 0.003, 0.022], [-W / 2 + dw / 2, H / 2 + 0.012, z + 0.0115], { e: "kapi" }),
      K("Cam", [dw * 0.72, H * 0.62, 0.004], [-W / 2 + dw * 0.46, H / 2 + 0.012, z + 0.0238], { e: "kapi" }),
      B(
        "Kulp",
        [
          [-W / 2 + dw - 0.03, H * 0.22 + 0.012, z + 0.022],
          [-W / 2 + dw - 0.03, H * 0.22 + 0.012, z + 0.048],
          [-W / 2 + dw - 0.03, H * 0.78 + 0.012, z + 0.048],
          [-W / 2 + dw - 0.03, H * 0.78 + 0.012, z + 0.022],
        ],
        0.006,
        { duz: true, e: "kapi" },
      ),
      K("Koyu", [W - dw - 0.003, H - 0.003, 0.022], [W / 2 - (W - dw) / 2, H / 2 + 0.012, z + 0.0115]),
      K("Ekran", [0.075, 0.025, 0.003], [W / 2 - (W - dw) / 2, H * 0.84, z + 0.0235]),
      K("Kulp", [0.02, 0.014, 0.004], [W / 2 - (W - dw) / 2 - 0.028, H * 0.34, z + 0.024], {
        tekrar: [
          { n: 3, adim: [0.028, 0, 0] },
          { n: 4, adim: [0, 0.026, 0] },
        ],
      }),
      S("Tabak", 0.13, 0.008, [-W / 2 + dw / 2, 0.045, 0], { e: "tabak" }),
      S("Ic", 0.03, 0.014, [-W / 2 + dw / 2, 0.034, 0], { e: "tabak" }),
      S("Koyu", 0.014, 0.012, [W / 2 - 0.04, 0.006, z - 0.04], { ayna: "xz" }),
    ],
    E: { kapi: { p: [-W / 2, H / 2, z + 0.022] }, tabak: { p: [-W / 2 + dw / 2, 0, 0] } },
    R: [ac("kapi", "Kapı açılır", -105), don("tabak", "Tabak döner", "y", 4)],
  };
});
ek(/komodin|şifonyer|çekmeceli|konsol|dosya dolab/, "Çekmeceli dolap", (q) => {
  const ko = /komodin/.test(q.t),
    n = adet(q.t, "çekmece", ko ? 2 : 4, 1, 10),
    sut = !ko && /şifonyer|konsol/.test(q.t) && n >= 4 && n % 2 === 0 ? 2 : 1,
    ny = n / sut,
    W = q.en || (ko ? 0.45 : sut > 1 ? 1.1 : 0.5),
    H = q.boy || (ko ? 0.55 : Math.min(1.4, 0.2 + ny * 0.21)),
    D = q.der || 0.42,
    a = 0.1,
    P = kasa("Govde", "Ic", W, H - a, D, a),
    E = {},
    R = [];
  cekmeceler(P, E, R, sut, ny, -W / 2, W / 2, a, H - 0.022, D / 2, D - 0.03);
  P.push(K("Govde", [W + 0.024, 0.022, D + 0.05], [0, H + 0.0105, 0.012]), ayak4("Ayak", W, D, a + 0.002));
  if (sut > 1) P.push(K("Ic", [0.016, H - a - 0.05, D - 0.03], [0, a + (H - a) / 2, 0]));
  return {
    ad: ko ? "Komodin" : "Çekmeceli dolap",
    malzemeler: {
      Govde: gov(q),
      Ic: { tur: "ahsap", renk: "#cdb289" },
      Kulp: CEL,
      Ayak: { tur: "ahsap", renk: "#5d412a" },
    },
    P,
    E,
    R,
  };
});
ek(/kitaplık|\braf\b|raflı/, "Kitaplık", (q) => {
  const n = adet(q.t, "raf", 5, 2, 9),
    H = q.boy || 0.12 + n * 0.34,
    W = q.en || 0.85,
    D = q.der || 0.3,
    P = kasa("Govde", "Arka", W, H - 0.06, D, 0.06, 0.022),
    R1 = ["Kitap1", "Kitap2", "Kitap3", "Kitap4", "Kitap5"];
  P.push(K("Govde", [W - 0.01, 0.06, D - 0.05], [0, 0.03, -0.01]));
  const h = (H - 0.06 - 0.044) / n;
  let s = 7;
  const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < n; i++) {
    const y = 0.06 + 0.022 + h * i;
    if (i) P.push(K("Govde", [W - 0.045, 0.02, D - 0.02], [0, y - 0.01, 0]));
    let x = -W / 2 + 0.03;
    const son = W / 2 - 0.05 - r() * W * 0.45;
    while (x < son) {
      const w = 0.018 + r() * 0.028,
        b = Math.min(h - 0.05, 0.17 + r() * 0.09),
        d = 0.13 + r() * 0.05;
      P.push(
        K(R1[(r() * 5) | 0], [w, b, d], [x + w / 2, y + b / 2 + 0.0005, D / 2 - 0.05 - d / 2], { yuvarla: 0.002 }),
      );
      x += w + 0.0015;
    }
  }
  return {
    malzemeler: {
      Govde: gov(q),
      Arka: gov(q),
      Kitap1: { tur: "duz", renk: "#7c2b2b", puruz: 0.7 },
      Kitap2: { tur: "duz", renk: "#2c4a6b", puruz: 0.7 },
      Kitap3: { tur: "duz", renk: "#c5a45a", puruz: 0.7 },
      Kitap4: { tur: "duz", renk: "#3f6b4f", puruz: 0.7 },
      Kitap5: { tur: "duz", renk: "#d8d2c4", puruz: 0.7 },
    },
    P,
  };
});
ek(/dola[bp]|gardırop|vitrin|büfe/, "Dolap", (q) => {
  const vit = /vitrin|cam kap/.test(q.t),
    n = adet(q.t, "kapı|kapak", 2, 1, 8),
    ck = adet(q.t, "çekmece", 0, 0, 6),
    W = q.en || Math.max(0.5, n * 0.45),
    H = q.boy || (/büfe|mutfak|alt dolap|banyo/.test(q.t) ? 0.85 : 1.95),
    D = q.der || (vit ? 0.4 : 0.56),
    a = 0.08,
    t = 0.022,
    P = kasa("Govde", "Ic", W, H - a, D, a, t),
    E = {},
    R = [],
    yc = ck ? a + 0.24 : a,
    z = D / 2;
  P.push(K("Koyu", [W - 0.03, a, D - 0.06], [0, a / 2, -0.02]));
  if (ck) {
    cekmeceler(P, E, R, ck, 1, -W / 2, W / 2, a, yc, z, D - 0.03);
    P.push(K("Ic", [W - 0.046, 0.018, D - 0.02], [0, yc, -0.005]));
  }
  kapaklar(P, E, R, n, -W / 2, W / 2, yc, H - 0.002, z, { cam: vit });
  const k = Math.max(1, Math.ceil(n / 2)),
    bw = (W - 2 * t) / k;
  for (let i = 1; i < k; i++)
    P.push(K("Ic", [0.018, H - yc - 0.05, D - 0.03], [-W / 2 + t + bw * i, yc + (H - yc) / 2, -0.003]));
  for (let i = 0; i < k; i++) {
    const x = -W / 2 + t + bw * (i + 0.5),
      w = bw - 0.022,
      aski = /gardırop|elbise|giysi/.test(q.t) && i % 2 === 0,
      L = aski ? [0.86] : H > 1.2 ? [0.2, 0.4, 0.6, 0.8] : [0.5];
    for (const u of L) P.push(K("Ic", [w, 0.018, D - 0.04], [x, yc + (H - yc) * u, -0.006]));
    if (aski) {
      P.push({ s: "silindir", m: "Kulp", r: 0.012, h: w, p: [x, yc + (H - yc) * 0.8, 0], don: [0, 0, 90] });
      ["Kumas1", "Kumas2", "Kumas3", "Kumas1", "Kumas2"].forEach((m, j) =>
        P.push(
          K(m, [0.03, (H - yc) * 0.42, D * 0.62], [x - w * 0.36 + j * w * 0.18, yc + (H - yc) * 0.565, 0], {
            yuvarla: 0.012,
          }),
          B(
            "Kulp",
            [
              [x - w * 0.36 + j * w * 0.18, yc + (H - yc) * 0.77, 0],
              [x - w * 0.36 + j * w * 0.18, yc + (H - yc) * 0.812, 0],
            ],
            0.0025,
          ),
        ),
      );
    }
  }
  return {
    ad: vit ? "Vitrin" : /gardırop/.test(q.t) ? "Gardırop" : "Dolap",
    malzemeler: {
      Govde: gov(q.m === "cam" ? { ...q, m: null } : q),
      Ic: { tur: "ahsap", renk: "#cfb48c" },
      Koyu: { tur: "duz", renk: "#3a322b", puruz: 0.6 },
      Kulp: CEL,
      Cam: CAM,
      Kumas1: { tur: "kumas", renk: "#3d5674" },
      Kumas2: { tur: "kumas", renk: "#8b3b3b" },
      Kumas3: { tur: "kumas", renk: "#c9bfa8" },
    },
    P,
    E,
    R,
  };
});
ek(/\bkapı\b|kapısı$|\bkapi\b/, "Kapı", (q) => {
  const n = /çift kanat|iki kanat/.test(q.t) ? 2 : 1,
    H = q.boy || 2.1,
    W = q.en || (n > 1 ? 1.6 : 0.9),
    k = 0.08,
    d = 0.12,
    P = [
      K("Kasa", [k, H, d], [W / 2 + k / 2, H / 2, 0], { ayna: "x" }),
      K("Kasa", [W + 2 * k, k, d], [0, H + k / 2, 0]),
      K("Kasa", [0.07, H + 0.05, 0.02], [W / 2 + k + 0.02, H / 2 + 0.025, d / 2 + 0.01], { ayna: "x" }),
      K("Kasa", [W + 2 * k + 0.11, 0.07, 0.02], [0, H + k + 0.02, d / 2 + 0.01]),
    ],
    E = {},
    kn = [],
    cam = /cam/.test(q.t);
  for (let i = 0; i < n; i++) {
    const w = W / n - 0.006,
      x = n > 1 ? ((i - 0.5) * W) / 2 : 0,
      s = i === 0,
      e = "kapi" + (i + 1),
      kx = x + (s ? w / 2 - 0.06 : -w / 2 + 0.06),
      y = (1.02 * H) / 2.1;
    E[e] = { p: [x + (s ? -w / 2 : w / 2), H / 2, 0.022] };
    P.push(K("Kanat", [w, H - 0.008, 0.042], [x, H / 2, 0], { e }));
    const p = (yy, hh) => {
      for (const z of [1, -1]) {
        const zz = z * 0.0245;
        P.push(
          cam && yy > H / 2
            ? K("Cam", [w * 0.6, hh * 0.92, 0.006], [x, yy, zz], { e })
            : K("Kanat", [w * 0.56, hh * 0.86, 0.008], [x, yy, zz], { e, yuvarla: 0.003 }),
          K("Kanat", [w * 0.68, 0.022, 0.012], [x, yy + hh / 2, z * 0.027], { e }),
          K("Kanat", [w * 0.68, 0.022, 0.012], [x, yy - hh / 2, z * 0.027], { e }),
          K("Kanat", [0.022, hh, 0.012], [x - w * 0.33, yy, z * 0.027], { e }),
          K("Kanat", [0.022, hh, 0.012], [x + w * 0.33, yy, z * 0.027], { e }),
        );
      }
    };
    p(H * 0.72, H * 0.4);
    p(H * 0.24, H * 0.3);
    for (const z of [1, -1])
      P.push(
        K("Kulp", [0.045, 0.2, 0.006], [kx, y, z * 0.0238], { e }),
        B(
          "Kulp",
          [
            [kx, y + 0.02, z * 0.025],
            [kx, y + 0.02, z * 0.07],
            [kx + (s ? -0.12 : 0.12), y + 0.02, z * 0.07],
          ],
          0.009,
          { duz: true, e },
        ),
      );
    P.push(
      S("Kulp", 0.009, 0.09, [x + (s ? -w / 2 - 0.002 : w / 2 + 0.002), H * 0.12, 0.026], {
        e,
        tekrar: { n: 3, adim: [0, H * 0.38, 0] },
      }),
    );
    kn.push({ e, tip: "don", eksen: "y", aci: s ? -95 : 95 });
  }
  return {
    malzemeler: {
      Kanat: gov(cam ? { ...q, m: null } : q, "#8a5a34"),
      Kasa: gov(cam ? { ...q, m: null } : q, "#7a4f2d"),
      Kulp: CEL,
      Cam: CAM,
    },
    P,
    E,
    R: [{ ad: "Kapı açılır", sure: 1.3, dongu: false, kanallar: kn }],
  };
});
ek(/pencere/, "Pencere", (q) => {
  const W = q.en || 1.2,
    H = q.boy || 1.3,
    E = {},
    P = [
      K("Kasa", [0.06, H, 0.09], [W / 2 + 0.03, H / 2 + 0.06, 0], { ayna: "x" }),
      K("Kasa", [W + 0.12, 0.06, 0.09], [0, H + 0.09, 0]),
      K("Kasa", [W + 0.12, 0.06, 0.09], [0, 0.03, 0]),
      K("Kasa", [W + 0.24, 0.03, 0.18], [0, -0.015, 0.05]),
    ],
    kn = [];
  for (let i = 0; i < 2; i++) {
    const w = W / 2 - 0.004,
      x = ((i - 0.5) * W) / 2,
      s = !i,
      e = "kanat" + (i + 1),
      y = H / 2 + 0.06,
      h = H - 0.006;
    E[e] = { p: [s ? -W / 2 : W / 2, y, 0.03] };
    P.push(
      K("Kanat", [0.055, h, 0.05], [x - w / 2 + 0.0275, y, 0.004], { e }),
      K("Kanat", [0.055, h, 0.05], [x + w / 2 - 0.0275, y, 0.004], { e }),
      K("Kanat", [w - 0.11, 0.055, 0.05], [x, y + h / 2 - 0.0275, 0.004], { e }),
      K("Kanat", [w - 0.11, 0.055, 0.05], [x, y - h / 2 + 0.0275, 0.004], { e }),
      K("Cam", [w - 0.11, h - 0.11, 0.006], [x, y, 0.004], { e, yuvarla: 0 }),
      K("Kulp", [0.014, 0.11, 0.02], [x + (s ? w / 2 - 0.03 : -w / 2 + 0.03), y, 0.039], { e }),
    );
    kn.push({ e, tip: "don", eksen: "y", aci: s ? -100 : 100 });
  }
  return {
    malzemeler: { Kasa: gov(q, "#e9e7e1", "duz"), Kanat: gov(q, "#f1efe9", "duz"), Kulp: CEL, Cam: CAM },
    P,
    E,
    R: [{ ad: "Pencere açılır", sure: 1.3, dongu: false, kanallar: kn }],
  };
});
ek(/sandı[kğ]|hazine/, "Sandık", (q) => {
  const W = q.en || 0.8,
    H = q.boy || 0.55,
    D = q.der || 0.48,
    h = H * 0.6,
    t = 0.025,
    r = D / 2,
    yay = (R, z0 = 0) =>
      Array.from({ length: 15 }, (_, i) => {
        const a = (i / 14) * Math.PI;
        return [-Math.cos(a) * R + z0, (Math.sin(a) * (H - h) * R) / r];
      }),
    ic = yay(r - t).reverse(),
    P = [
      K("Govde", [W, h, t], [0, h / 2, D / 2 - t / 2]),
      K("Govde", [W, h, t], [0, h / 2, -D / 2 + t / 2]),
      K("Govde", [t, h, D - 2 * t], [W / 2 - t / 2, h / 2, 0], { ayna: "x" }),
      K("Govde", [W - 2 * t, t, D - 2 * t], [0, t / 2, 0]),
    ],
    e = "kapak";
  P.push(
    { s: "cek", m: "Govde", n: [...yay(r), ...ic], d: W, p: [0, h + 0.002, 0], don: [0, 90, 0], e },
    { s: "cek", m: "Govde", n: yay(r - t - 0.001), d: t, p: [W / 2 - t / 2, h + 0.002, 0], don: [0, 90, 0], e },
    { s: "cek", m: "Govde", n: yay(r - t - 0.001), d: t, p: [-W / 2 + t / 2, h + 0.002, 0], don: [0, 90, 0], e },
  );
  for (const x of [-W * 0.32, W * 0.32])
    P.push(
      {
        s: "cek",
        m: "Demir",
        n: [...yay(r + 0.006), ...yay(r + 0.0005).reverse()],
        d: 0.05,
        p: [x, h + 0.002, 0],
        don: [0, 90, 0],
        e,
      },
      K("Demir", [0.05, h - 0.004, 0.006], [x, h / 2, D / 2 + 0.0032]),
      K("Demir", [0.05, h - 0.004, 0.006], [x, h / 2, -D / 2 - 0.0032]),
      { s: "kure", m: "Demir", r: 0.009, p: [x, h * 0.2, D / 2 + 0.007], tekrar: { n: 3, adim: [0, h * 0.3, 0] } },
    );
  P.push(
    K("Demir", [0.13, 0.12, 0.012], [0, h - 0.075, D / 2 + 0.0065]),
    { s: "silindir", m: "Koyu", r: 0.013, h: 0.004, p: [0, h - 0.07, D / 2 + 0.0145], don: [90, 0, 0] },
    K("Demir", [0.06, 0.075, 0.014], [0, h + 0.03, D / 2 + 0.012], { e }),
    B(
      "Demir",
      [
        [W / 2, h * 0.7, -0.07],
        [W / 2 + 0.03, h * 0.55, -0.05],
        [W / 2 + 0.03, h * 0.55, 0.05],
        [W / 2, h * 0.7, 0.07],
      ],
      0.009,
      { ayna: "x" },
    ),
  );
  if (/hazine|altın dolu/.test(q.t))
    for (let i = 0; i < 90; i++) {
      const a = i * 2.4,
        u = Math.sqrt(i / 90);
      P.push(
        S(
          "Altin",
          0.024,
          0.006,
          [
            Math.cos(a) * u * (W / 2 - 0.07),
            h * 0.72 + (1 - u) * 0.09 + (i % 5) * 0.004,
            Math.sin(a) * u * (D / 2 - 0.07),
          ],
          { don: [((i * 37) % 60) - 30, 0, ((i * 53) % 60) - 30] },
        ),
      );
    }
  if (/hazine|altın dolu/.test(q.t))
    P.push(K("Altin", [W - 2 * t - 0.02, h * 0.68, D - 2 * t - 0.02], [0, h * 0.34 + t, 0], { yuvarla: 0.03 }));
  return {
    malzemeler: {
      Govde: gov(q, "#7a5230"),
      Demir: { tur: "metal", renk: "#5b544b" },
      Koyu: { tur: "duz", renk: "#111111" },
      Altin: { tur: "metal", renk: "#d9a92f", metal: 1 },
    },
    P,
    E: { kapak: { p: [0, h, -D / 2] } },
    R: [ac("kapak", "Kapak açılır", -105, "x")],
  };
});
ek(/\bkutu|\bkoli/, "Kutu", (q) => {
  const W = q.en || 0.4,
    H = q.boy || 0.3,
    D = q.der || 0.3,
    t = 0.006,
    P = [
      K("Karton", [W, H, t], [0, H / 2, D / 2 - t / 2], { ayna: "z", yuvarla: 0 }),
      K("Karton", [t, H, D - 2 * t], [W / 2 - t / 2, H / 2, 0], { ayna: "x", yuvarla: 0 }),
      K("Karton", [W - 2 * t, t, D - 2 * t], [0, t / 2, 0], { yuvarla: 0 }),
    ],
    y = H + t / 2 + 0.0005;
  for (const [e, z] of [
    ["on", 1],
    ["arka", -1],
  ])
    P.push(
      K("Karton", [W - 0.002, t, D / 2 - 0.001], [0, y, (z * D) / 4], { e, yuvarla: 0 }),
      K("Bant", [W * 0.99, 0.001, 0.024], [0, y + t / 2 + 0.0008, z * 0.0125], { e, yuvarla: 0 }),
    );
  P.push({
    s: "yazi",
    t: "KIRILIR",
    b: [W * 0.5, H * 0.2],
    renk: "#6b4a2a",
    zemin: q.r || "#b98d5c",
    p: [0, H * 0.45, D / 2 + 0.0012],
  });
  return {
    malzemeler: {
      Karton: { tur: "duz", renk: q.r || "#b98d5c", puruz: 0.9 },
      Bant: { tur: "duz", renk: "#d9c79a", puruz: 0.3 },
    },
    P,
    E: { on: { p: [0, H, D / 2] }, arka: { p: [0, H, -D / 2] } },
    R: [
      {
        ad: "Kutu açılır",
        sure: 1.3,
        dongu: false,
        kanallar: [
          { e: "on", tip: "don", eksen: "x", aci: 125 },
          { e: "arka", tip: "don", eksen: "x", aci: -125 },
        ],
      },
    ],
  };
});
ek(/sandalye|tabure/, "Sandalye", (q) => {
  const tb = /tabure/.test(q.t),
    of = /ofis|döner|tekerlekli/.test(q.t),
    y = 0.45,
    W = 0.43,
    M = {
      Ahsap: gov(q, "#9a6b3f"),
      Kumas: { tur: q.m === "deri" ? "deri" : "kumas", renk: q.r || "#5d6b74" },
      Celik: CEL,
      Lastik: LAS,
      Koyu: { tur: "duz", renk: "#222427", puruz: 0.5 },
    };
  if (of) {
    const e = "ust",
      P = [S("Celik", 0.026, 0.26, [0, 0.23, 0]), S("Koyu", 0.04, 0.12, [0, 0.15, 0])];
    for (let i = 0; i < 5; i++) {
      const a = (i / 5) * 6.283,
        c = Math.cos(a),
        s = Math.sin(a);
      P.push(
        B(
          "Koyu",
          [
            [c * 0.03, 0.11, s * 0.03],
            [c * 0.28, 0.075, s * 0.28],
          ],
          0.02,
          { r2: 0.014 },
        ),
        Ku("Lastik", [0.055, 0.055, 0.04], [c * 0.28, 0.0278, s * 0.28], { don: [0, -a * 57.3, 0] }),
      );
    }
    P.push(
      K("Koyu", [0.26, 0.03, 0.26], [0, 0.375, 0], { e }),
      Lo(
        "Kumas",
        [
          { p: [0, 0.42, -0.23], b: [0.42, 0.05], us: 4 },
          { p: [0, 0.43, -0.1], b: [0.49, 0.08], us: 4 },
          { p: [0, 0.43, 0.12], b: [0.49, 0.085], us: 4 },
          { p: [0, 0.41, 0.25], b: [0.42, 0.045], us: 4 },
        ],
        { e },
      ),
      B(
        "Koyu",
        [
          [0, 0.38, -0.13],
          [0, 0.4, -0.27],
          [0, 0.6, -0.3],
        ],
        0.022,
        { e },
      ),
      Lo(
        "Kumas",
        [
          { p: [0, 0.55, -0.265], b: [0.36, 0.05], us: 4 },
          { p: [0, 0.7, -0.262], b: [0.44, 0.07], us: 4 },
          { p: [0, 0.95, -0.3], b: [0.44, 0.06], us: 4 },
          { p: [0, 1.08, -0.33], b: [0.34, 0.04], us: 4 },
        ],
        { ust: [0, 0, 1], e },
      ),
      B(
        "Koyu",
        [
          [0.12, 0.385, 0],
          [0.285, 0.4, 0],
          [0.29, 0.6, -0.04],
        ],
        0.014,
        { ayna: "x", e },
      ),
      K("Koyu", [0.06, 0.03, 0.26], [0.29, 0.615, 0], { ayna: "x", yuvarla: 0.012, e }),
    );
    return { ad: "Ofis koltuğu", malzemeler: M, P, E: { ust: { p: [0, 0.4, 0] } }, R: [don("ust", "Döner", "y", 3)] };
  }
  if (tb) {
    const h = q.boy || 0.46;
    return {
      ad: "Tabure",
      malzemeler: M,
      P: [
        To("Ahsap", [
          [0, h - 0.035],
          [0.165, h - 0.035],
          [0.18, h - 0.025],
          [0.18, h - 0.008],
          [0.17, h],
          [0.05, h - 0.005],
          [0, h - 0.007],
        ]),
        B(
          "Ahsap",
          [
            [0.09, h - 0.03, 0.09],
            [0.15, 0, 0.15],
          ],
          0.017,
          { r2: 0.013, ayna: "xz" },
        ),
        B(
          "Ahsap",
          [
            [0.125, h * 0.42, -0.125],
            [0.125, h * 0.42, 0.125],
          ],
          0.009,
          { ayna: "x" },
        ),
        B(
          "Ahsap",
          [
            [-0.119, h * 0.5, 0.119],
            [0.119, h * 0.5, 0.119],
          ],
          0.009,
          { ayna: "z" },
        ),
      ],
    };
  }
  const P = [
    K("Ahsap", [W, 0.028, W], [0, y - 0.014, 0], { yuvarla: 0.01 }),
    K("Kumas", [W - 0.03, 0.04, W - 0.03], [0, y + 0.0195, 0], { yuvarla: 0.018 }),
    B(
      "Ahsap",
      [
        [W / 2 - 0.03, y - 0.028, W / 2 - 0.03],
        [W / 2 - 0.02, 0, W / 2 - 0.015],
      ],
      0.017,
      { r2: 0.012, ayna: "x" },
    ),
    B(
      "Ahsap",
      [
        [W / 2 - 0.025, 0, -W / 2 - 0.02],
        [W / 2 - 0.03, y - 0.02, -W / 2 + 0.012],
        [W / 2 - 0.03, y + 0.45, -W / 2 - 0.055],
      ],
      0.016,
      { ayna: "x" },
    ),
    K("Ahsap", [W - 0.09, 0.05, 0.018], [0, y - 0.056, W / 2 - 0.035]),
    K("Ahsap", [0.018, 0.05, W - 0.08], [W / 2 - 0.034, y - 0.056, 0], { ayna: "x" }),
    Lo("Ahsap", [
      { p: [-W / 2 + 0.045, y + 0.4, -W / 2 - 0.045], b: [0.02, 0.12], us: 5 },
      { p: [0, y + 0.41, -W / 2 - 0.075], b: [0.02, 0.13], us: 5 },
      { p: [W / 2 - 0.045, y + 0.4, -W / 2 - 0.045], b: [0.02, 0.12], us: 5 },
    ]),
    Lo("Ahsap", [
      { p: [-W / 2 + 0.04, y + 0.22, -W / 2 - 0.02], b: [0.016, 0.05], us: 5 },
      { p: [0, y + 0.225, -W / 2 - 0.042], b: [0.016, 0.055], us: 5 },
      { p: [W / 2 - 0.04, y + 0.22, -W / 2 - 0.02], b: [0.016, 0.05], us: 5 },
    ]),
  ];
  return { malzemeler: M, P };
});
ek(/masa lamba|abajur|lambader|\blamba|avize/, "Lamba", (q) => {
  const ay = /lambader|ayaklı/.test(q.t),
    av = /avize|tavan/.test(q.t),
    ab = { tur: "kumas", renk: q.r || "#e6d8b8" };
  if (av) {
    const P = [
      S("Metal", 0.06, 0.03, [0, 0.785, 0]),
      S("Metal", 0.006, 0.45, [0, 0.55, 0]),
      Ku("Metal", [0.12, 0.14, 0.12], [0, 0.27, 0]),
    ];
    for (let i = 0; i < 6; i++)
      P.push(
        G(
          [0, 0, 0],
          [
            B(
              "Metal",
              [
                [0.04, 0.27, 0],
                [0.15, 0.17, 0],
                [0.27, 0.2, 0],
                [0.29, 0.27, 0],
              ],
              0.008,
            ),
            S("Metal", 0.028, 0.012, [0.29, 0.276, 0]),
            S("Mum", 0.012, 0.07, [0.29, 0.317, 0]),
            Ku("Isik", [0.028, 0.05, 0.028], [0.29, 0.375, 0]),
          ],
          { don: [0, i * 60, 0] },
        ),
      );
    return {
      ad: "Avize",
      malzemeler: {
        Metal: { tur: "metal", renk: q.r || "#b08d4a" },
        Mum: { tur: "duz", renk: "#efe9da" },
        Isik: { tur: "isik", renk: "#ffdf9e", guc: 3 },
      },
      P,
    };
  }
  const H = q.boy || (ay ? 1.6 : 0.5),
    r = ay ? 0.21 : 0.15,
    h = ay ? 0.27 : 0.2,
    ar = ay ? 0.15 : 0.09,
    P = [
      To("Metal", [
        [0, 0],
        [ar, 0],
        [ar, 0.012],
        [ar * 0.8, 0.024],
        [0.02, 0.034],
        [0, 0.034],
      ]),
      S("Metal", ay ? 0.012 : 0.01, H - h * 0.6 - 0.03, [0, (H - h * 0.6 - 0.03) / 2 + 0.03, 0]),
      To("Abajur", [
        [r, H - h],
        [r * 0.62, H],
        [r * 0.605, H - 0.001],
        [r * 0.985, H - h],
      ]),
      Ku("Isik", [0.06, 0.08, 0.06], [0, H - h * 0.45, 0]),
      { s: "simit", m: "Metal", R: r * 0.615, r: 0.003, p: [0, H - 0.004, 0], don: [90, 0, 0] },
      B(
        "Metal",
        [
          [-r * 0.61, H - 0.004, 0],
          [r * 0.61, H - 0.004, 0],
        ],
        0.0025,
      ),
      B(
        "Metal",
        [
          [0, H - h * 0.1 - 0.03, 0],
          [0, H - 0.004, 0],
        ],
        0.004,
      ),
    ];
  if (!ay) P.push(Ku(q.m === "ahsap" ? "Ahsap" : "Govde", [0.15, 0.17, 0.15], [0, 0.115, 0]));
  return {
    ad: ay ? "Lambader" : "Masa lambası",
    malzemeler: {
      Metal: { tur: "metal", renk: "#a08a5c" },
      Abajur: ab,
      Isik: { tur: "isik", renk: "#ffe2a8", guc: 2.5 },
      Ahsap: { tur: "ahsap", renk: "#8a5f38" },
      Govde: { tur: "duz", renk: q.r || "#40626b", puruz: 0.2 },
    },
    P,
  };
});
ek(/\bmasa|sehpa/, "Masa", (q) => {
  const sh = /sehpa/.test(q.t),
    yu = /yuvarlak/.test(q.t),
    ca = /çalışma|ofis|bilgisayar/.test(q.t),
    n = adet(q.t, "çekmece", ca ? 3 : 0, 0, 5),
    H = q.boy || (sh ? 0.42 : 0.75),
    W = q.en || (sh ? 0.9 : yu ? 1.1 : ca ? 1.3 : 1.5),
    D = q.der || (sh ? 0.5 : ca ? 0.62 : 0.85),
    t = 0.03,
    P = [],
    E = {},
    R = [],
    M = {
      Tabla: gov(q, "#a4703f"),
      Govde: gov(q, "#a4703f"),
      Ayak: q.m === "metal" ? { tur: "metal", renk: "#4c5054" } : gov(q, "#8a5c33"),
      Ic: { tur: "ahsap", renk: "#cdb289" },
      Kulp: CEL,
    };
  if (yu) {
    const r = W / 2;
    P.push(
      To("Tabla", [
        [0, H - t],
        [r - 0.02, H - t],
        [r, H - t * 0.6],
        [r, H - 0.006],
        [r - 0.008, H],
        [0, H],
      ]),
      To(
        "Ayak",
        [
          [0, 0.05],
          [0.06, 0.05],
          [0.05, 0.12],
          [0.035, 0.25],
          [0.05, H * 0.55],
          [0.04, H - 0.1],
          [0.13, H - t + 0.001],
          [0, H - t + 0.001],
        ],
        { duz: false },
      ),
      B(
        "Ayak",
        [
          [0.03, 0.1, 0],
          [r * 0.4, 0.06, 0],
          [r * 0.62, 0.018, 0],
        ],
        0.024,
        { r2: 0.018, tekrar: { n: 4, cevre: "y" } },
      ),
    );
  } else {
    P.push(K("Tabla", [W, t, D], [0, H - t / 2, 0], { yuvarla: 0.006 }));
    const y = H - t;
    if (n) {
      const w = 0.4,
        x = W / 2 - w / 2 - 0.03,
        h = Math.min(0.6, n * 0.17);
      P.push(
        ...[
          K("Govde", [0.018, h, D - 0.06], [x - w / 2 + 0.009, y - h / 2, 0]),
          K("Govde", [0.018, h, D - 0.06], [x + w / 2 - 0.009, y - h / 2, 0]),
          K("Govde", [w - 0.038, 0.018, D - 0.06], [x, y - h + 0.009, 0]),
          K("Govde", [w - 0.038, h - 0.02, 0.01], [x, y - h / 2, -D / 2 + 0.036]),
        ],
      );
      cekmeceler(P, E, R, 1, n, x - w / 2, x + w / 2, y - h, y - 0.004, D / 2 - 0.03, D - 0.1);
      P.push(
        K("Ayak", [0.05, H - t, 0.05], [-W / 2 + 0.06, (H - t) / 2, D / 2 - 0.06], { ayna: "z" }),
        K("Ayak", [0.05, H - t - h, 0.05], [W / 2 - 0.07, (H - t - h) / 2, D / 2 - 0.07], { ayna: "z" }),
        K("Ayak", [W - w - 0.13, 0.09, 0.018], [-w / 2 + 0.005, y - 0.045, -D / 2 + 0.06]),
      );
    } else
      P.push(
        K("Ayak", [0.06, H - t, 0.06], [W / 2 - 0.06, (H - t) / 2, D / 2 - 0.06], { ayna: "xz", yuvarla: 0.006 }),
        K("Ayak", [W - 0.182, 0.08, 0.02], [0, y - 0.04, D / 2 - 0.055], { ayna: "z" }),
        K("Ayak", [0.02, 0.08, D - 0.182], [W / 2 - 0.055, y - 0.04, 0], { ayna: "x" }),
      );
    if (sh) P.push(K("Tabla", [W - 0.182, 0.018, D - 0.17], [0, 0.12, 0]));
  }
  return { ad: sh ? "Sehpa" : ca ? "Çalışma masası" : "Masa", malzemeler: M, P, E, R };
});
ek(/koltu[kğ]|kanepe|berjer|çekyat/, "Koltuk", (q) => {
  const n = adet(q.t, "kişilik", /kanepe|çekyat/.test(q.t) ? 3 : 1, 1, 6),
    s = 0.62,
    W = n * s + 0.36,
    D = 0.86,
    P = [
      K("Ahsap", [W - 0.06, 0.05, D - 0.1], [0, 0.13, 0]),
      S("Ahsap", 0.018, 0.11, [W / 2 - 0.09, 0.055, D / 2 - 0.11], { r2: 0.026, ayna: "xz" }),
      K("Kumas", [W - 0.3, 0.18, D - 0.12], [0, 0.2445, 0.02], { yuvarla: 0.03 }),
      K("Kumas", [0.17, 0.46, D - 0.02], [W / 2 - 0.085, 0.385, 0], { ayna: "x", yuvarla: 0.06 }),
      K("Kumas", [W - 0.343, 0.6, 0.17], [0, 0.505, -D / 2 + 0.11], { yuvarla: 0.05, don: [-7, 0, 0] }),
    ];
  for (let i = 0; i < n; i++) {
    const x = (i - (n - 1) / 2) * s;
    P.push(
      K("Minder", [s - 0.012, 0.15, 0.6], [x, 0.409, 0.085], { yuvarla: 0.05 }),
      K("Minder", [s - 0.02, 0.4, 0.15], [x, 0.66, -0.2], { yuvarla: 0.06, don: [-11, 0, 0] }),
    );
  }
  return {
    ad: n > 1 ? n + " kişilik kanepe" : "Koltuk",
    malzemeler: {
      Kumas: { tur: q.m === "deri" ? "deri" : "kumas", renk: q.r || "#6d7a80" },
      Minder: { tur: q.m === "deri" ? "deri" : "kumas", renk: q.r || "#7d8a90" },
      Ahsap: { tur: "ahsap", renk: "#5f432b" },
    },
    P,
  };
});
ek(/yata[kğ]|karyola|ranza/, "Yatak", (q) => {
  const c = /tek kişi/.test(q.t) ? 1 : /çift/.test(q.t) || !/çocuk|ranza/.test(q.t) ? 2 : 1,
    rz = /ranza/.test(q.t),
    W = c > 1 ? 1.6 : 0.95,
    L = 2.02,
    P = [],
    kat = (y) => {
      P.push(
        K("Ahsap", [W, 0.16, 0.03], [0, y + 0.08, L / 2 - 0.015]),
        K("Ahsap", [0.03, 0.16, L - 0.065], [W / 2 - 0.015, y + 0.08, 0], { ayna: "x" }),
        K("Ahsap", [W - 0.066, 0.02, L - 0.07], [0, y + 0.05, 0]),
        K("Yatak", [W - 0.07, 0.22, L - 0.075], [0, y + 0.171, 0], { yuvarla: 0.05 }),
        K("Yorgan", [W - 0.02, 0.07, L * 0.66], [0, y + 0.312, L * 0.15], { yuvarla: 0.03 }),
        K("Yorgan", [0.02, 0.2, L * 0.66], [W / 2 + 0.0, y + 0.23, L * 0.15], { ayna: "x", yuvarla: 0.009 }),
      );
      for (let i = 0; i < c; i++)
        P.push(
          K("Yastik", [0.6, 0.13, 0.38], [c > 1 ? (i - 0.5) * 0.72 : 0, y + 0.345, -L / 2 + 0.27], {
            yuvarla: 0.055,
            don: [8, 0, 0],
          }),
        );
    };
  kat(0.18);
  if (rz) {
    kat(1.35);
    P.push(
      K("Ahsap", [0.07, 1.95, 0.07], [W / 2 - 0.005, 0.975, L / 2 - 0.001], { ayna: "xz" }),
      K("Ahsap", [0.022, 0.06, L - 0.075], [W / 2 - 0.005, 1.83, 0], { ayna: "x" }),
      K("Ahsap", [0.03, 1.55, 0.04], [-0.2, 0.775, L / 2 + 0.09]),
      K("Ahsap", [0.03, 1.55, 0.04], [0.2, 0.775, L / 2 + 0.09]),
      S("Ahsap", 0.014, 0.38, [0, 0.25, L / 2 + 0.09], { don: [0, 0, 90], tekrar: { n: 5, adim: [0, 0.28, 0] } }),
    );
  } else
    P.push(
      K("Ahsap", [W + 0.06, 1.05, 0.05], [0, 0.525, -L / 2 - 0.024], { yuvarla: 0.02 }),
      K("Ahsap", [W * 0.42, 0.5, 0.02], [W * 0.24, 0.74, -L / 2 + 0.0095], { ayna: "x" }),
      K("Ahsap", [0.07, 0.18, 0.07], [W / 2 - 0.05, 0.09, L / 2 - 0.06], { ayna: "x" }),
    );
  return {
    ad: rz ? "Ranza" : "Yatak",
    malzemeler: {
      Ahsap: gov({ ...q, r: q.m === "ahsap" ? q.r : null }, "#87603c"),
      Yatak: { tur: "kumas", renk: "#ebe7de" },
      Yorgan: { tur: "kumas", renk: q.r || "#5f7689" },
      Yastik: { tur: "kumas", renk: "#f3f0ea" },
    },
    P,
  };
});
ek(/televizyon|\btv\b|monitör|ekran/, "Televizyon", (q) => {
  const W = q.en || 1.22,
    H = W * 0.57,
    y = 0.09;
  return {
    malzemeler: {
      Govde: { tur: "duz", renk: q.r || "#17191b", puruz: 0.35 },
      Ekran: { tur: "koyucam", renk: "#0a0d12" },
      Ayak: { tur: "metal", renk: "#54585c" },
      Isik: { tur: "isik", renk: "#ff4030", guc: 2 },
    },
    P: [
      K("Govde", [W, H, 0.035], [0, y + H / 2, 0], { yuvarla: 0.008 }),
      K("Ekran", [W - 0.02, H - 0.035, 0.004], [0, y + H / 2 + 0.006, 0.0185], { yuvarla: 0 }),
      K("Govde", [W * 0.6, H * 0.45, 0.03], [0, y + H * 0.35, -0.031], { yuvarla: 0.012 }),
      B(
        "Ayak",
        [
          [W * 0.3, y + 0.002, 0],
          [W * 0.34, 0.008, 0.13],
        ],
        0.008,
        { ayna: "xz" },
      ),
      Ku("Isik", 0.006, [W / 2 - 0.05, y + 0.008, 0.0185]),
      K("Koyu", [0.06, 0.012, 0.004], [0, y + 0.01, 0.0185]),
    ],
  };
});
ek(/laptop|dizüstü|bilgisayar/, "Dizüstü bilgisayar", (q) => {
  const W = 0.34,
    D = 0.235;
  return {
    malzemeler: {
      Govde: { tur: "metal", renk: q.r || "#a9adb2" },
      Tus: { tur: "duz", renk: "#1c1e21", puruz: 0.6 },
      Ekran: { tur: "isik", renk: "#2f5f9e", guc: 0.8 },
      Koyu: { tur: "duz", renk: "#0e0f11", puruz: 0.3 },
    },
    P: [
      K("Govde", [W, 0.015, D], [0, 0.0075, 0], { yuvarla: 0.005 }),
      K("Tus", [0.0195, 0.003, 0.016], [-0.1365, 0.0163, -0.075], {
        yuvarla: 0.001,
        tekrar: [
          { n: 14, adim: [0.021, 0, 0] },
          { n: 4, adim: [0, 0, 0.0185] },
        ],
      }),
      K("Tus", [0.11, 0.003, 0.016], [0, 0.0163, -0.001], { yuvarla: 0.001 }),
      K("Koyu", [0.11, 0.001, 0.07], [0, 0.0154, 0.065], { yuvarla: 0.0004 }),
      K("Govde", [W, 0.008, D], [0, 0.0195, 0], { e: "kapak", yuvarla: 0.003 }),
      K("Koyu", [W - 0.008, 0.001, D - 0.008], [0, 0.0153 + 0.0003, 0], { e: "kapak", yuvarla: 0 }),
      K("Ekran", [W - 0.024, 0.0008, D - 0.035], [0, 0.0149, -0.004], { e: "kapak", yuvarla: 0 }),
      S("Koyu", 0.005, W * 0.7, [0, 0.0165, -D / 2 + 0.002], { don: [0, 0, 90] }),
    ],
    E: { kapak: { p: [0, 0.017, -D / 2] } },
    R: [ac("kapak", "Ekran açılır", -112, "x")],
  };
});
ek(/telefon/, "Telefon", (q) => {
  const W = 0.074,
    H = 0.156;
  return {
    malzemeler: {
      Govde: { tur: "metal", renk: q.r || "#3c4247" },
      Ekran: { tur: "koyucam", renk: "#090b0e" },
      Cam: { tur: "duz", renk: q.r || "#4a5157", puruz: 0.15 },
      Mercek: { tur: "koyucam", renk: "#050608" },
      Halka: KRM,
    },
    P: [
      K("Govde", [W, H, 0.0076], [0, H / 2, 0], { yuvarla: 0.0036 }),
      K("Ekran", [W - 0.004, H - 0.004, 0.0006], [0, H / 2, 0.004], { yuvarla: 0 }),
      K("Cam", [W - 0.004, H - 0.004, 0.0006], [0, H / 2, -0.004], { yuvarla: 0 }),
      K("Govde", [0.03, 0.032, 0.002], [-0.018, H - 0.022, -0.0052], { yuvarla: 0.0009 }),
      ...[
        [0, 0],
        [0.013, 0],
        [0, -0.013],
      ].flatMap(([x, y]) => [
        S("Halka", 0.0056, 0.002, [-0.024 + x, H - 0.0155 + y, -0.0071], { don: [90, 0, 0] }),
        S("Mercek", 0.0046, 0.0022, [-0.024 + x, H - 0.0155 + y, -0.0074], { don: [90, 0, 0] }),
      ]),
      S("Mercek", 0.002, 0.0004, [0, H - 0.008, 0.0044], { don: [90, 0, 0] }),
      K("Halka", [0.0012, 0.018, 0.0028], [W / 2 + 0.0004, H * 0.68, 0]),
      K("Halka", [0.0012, 0.01, 0.0028], [-W / 2 - 0.0004, H * 0.74, 0], { tekrar: { n: 2, adim: [0, -0.014, 0] } }),
    ],
  };
});
ek(/vantilatör|pervane/, "Vantilatör", (q) => {
  const tv = /tavan/.test(q.t),
    e = "pervane";
  if (tv) {
    const P = [
      S("Metal", 0.07, 0.04, [0, 0.58, 0]),
      S("Metal", 0.012, 0.3, [0, 0.42, 0]),
      S("Govde", 0.11, 0.1, [0, 0.23, 0], { e }),
    ];
    for (let i = 0; i < 4; i++)
      P.push(
        G(
          [0, 0.2, 0],
          [
            K("Metal", [0.12, 0.008, 0.05], [0.15, 0, 0]),
            K("Ahsap", [0.5, 0.01, 0.13], [0.44, 0, 0], { don: [10, 0, 0], yuvarla: 0.004 }),
          ],
          { don: [0, i * 90, 0], e },
        ),
      );
    P.push(Ku("Isik", [0.17, 0.1, 0.17], [0, 0.175, 0]));
    return {
      ad: "Tavan vantilatörü",
      malzemeler: {
        Metal: { tur: "metal", renk: "#8f8468" },
        Govde: { tur: "metal", renk: q.r || "#a3946f" },
        Ahsap: { tur: "ahsap", renk: "#7b5433" },
        Isik: { tur: "isik", renk: "#fff0cc", guc: 1.5 },
      },
      P,
      E: { pervane: { p: [0, 0.2, 0] } },
      R: [don(e, "Döner", "y", 1)],
    };
  }
  const H = q.boy || 1.2,
    y = H - 0.22,
    P = [
      To("Govde", [
        [0, 0],
        [0.19, 0],
        [0.19, 0.015],
        [0.15, 0.03],
        [0.03, 0.045],
        [0, 0.045],
      ]),
      S("Metal", 0.014, y - 0.04, [0, (y - 0.04) / 2 + 0.04, -0.05]),
      K("Govde", [0.05, 0.06, 0.06], [0, y - 0.02, -0.05], { e: "kafa" }),
      Lo(
        "Govde",
        [
          { p: [0, y, -0.16], b: [0.08, 0.08] },
          { p: [0, y, -0.11], b: [0.13, 0.13] },
          { p: [0, y, -0.02], b: [0.12, 0.12] },
        ],
        { e: "kafa" },
      ),
      S("Metal", 0.008, 0.06, [0, y, 0.005], { don: [90, 0, 0], e }),
      S("Govde", 0.035, 0.04, [0, y, 0.04], { don: [90, 0, 0], e }),
    ];
  for (let i = 0; i < 3; i++)
    P.push(
      G(
        [0, y, 0.04],
        [
          Lo(
            "Kanat",
            [
              { p: [0.02, 0, 0], b: [0.004, 0.045], don: 25 },
              { p: [0.08, 0.01, 0], b: [0.004, 0.1], don: 28 },
              { p: [0.15, 0.015, 0], b: [0.003, 0.12], don: 20 },
              { p: [0.185, 0.01, 0], b: [0.002, 0.06], don: 16 },
            ],
            { ust: [0, 1, 0] },
          ),
        ],
        { don: [0, 0, i * 120], e },
      ),
    );
  for (const [z, a] of [
    [0.085, 1],
    [-0.012, 1],
  ])
    P.push(
      { s: "simit", m: "Metal", R: 0.205, r: 0.003, p: [0, y, z], e: "kafa" },
      { s: "simit", m: "Metal", R: 0.13, r: 0.0015, p: [0, y, z + (z > 0 ? 0.012 : -0.004)], e: "kafa" },
      G(
        [0, y, 0],
        [
          B(
            "Metal",
            [
              [0.03, 0, z + (z > 0 ? 0.018 : -0.008)],
              [0.13, 0, z + (z > 0 ? 0.012 : -0.004)],
              [0.205, 0, z],
            ],
            0.0014,
            { tekrar: { n: 36, cevre: "z" } },
          ),
        ],
        { e: "kafa" },
      ),
    );
  P.push(
    { s: "simit", m: "Govde", R: 0.207, r: 0.006, p: [0, y, 0.036], e: "kafa" },
    S("Govde", 0.032, 0.006, [0, y, 0.104], { don: [90, 0, 0], e: "kafa" }),
    K("Metal", [0.004, 0.004, 0.1], [0.206, y, 0.036], { e: "kafa", tekrar: { n: 1 } }),
  );
  return {
    malzemeler: {
      Govde: { tur: "duz", renk: q.r || "#e6e7e6", puruz: 0.35 },
      Metal: CEL,
      Kanat: { tur: "duz", renk: "#7fa7b8", puruz: 0.25 },
    },
    P,
    E: { kafa: { p: [0, y, -0.05] }, pervane: { p: [0, y, 0.04], ust: "kafa" } },
    R: [
      {
        ad: "Çalışır",
        sure: 4,
        dongu: true,
        kanallar: [
          { e, tip: "don", eksen: "z", aci: 360, tur: 10 },
          { e: "kafa", tip: "salla", eksen: "y", aci: 35 },
        ],
      },
      don(e, "Pervane döner", "z", 0.5),
    ],
  };
});
ek(/(duvar|masa|çalar|antika)? ?saat/, "Saat", (q) => {
  const r = (q.en || 0.32) / 2,
    y = r + 0.02,
    P = [
      S("Govde", r, 0.03, [0, y, 0], { don: [90, 0, 0], pah: 0.004 }),
      { s: "simit", m: "Govde", R: r - 0.008, r: 0.012, p: [0, y, 0.018] },
      S("Kadran", r - 0.016, 0.004, [0, y, 0.0165], { don: [90, 0, 0], pah: 0 }),
    ];
  for (let i = 0; i < 12; i++)
    P.push(
      G(
        [0, y, 0.0195],
        [K("Koyu", [i % 3 ? 0.004 : 0.008, i % 3 ? 0.018 : 0.03, 0.002], [0, r * 0.8, 0], { yuvarla: 0 })],
        { don: [0, 0, -30 * i] },
      ),
    );
  P.push(
    K("Koyu", [0.01, r * 0.5, 0.002], [0, y + r * 0.2, 0.0225], { e: "akrep" }),
    K("Koyu", [0.006, r * 0.74, 0.002], [0, y + r * 0.3, 0.0255], { e: "yelkovan" }),
    K("Kirmizi", [0.0025, r * 0.85, 0.0015], [0, y + r * 0.3, 0.0282], { e: "saniye" }),
    S("Koyu", 0.008, 0.013, [0, y, 0.0245], { don: [90, 0, 0] }),
    S("Cam", r - 0.014, 0.002, [0, y, 0.034], { don: [90, 0, 0], pah: 0 }),
  );
  return {
    malzemeler: {
      Govde: gov(q, "#2b2e31", "duz"),
      Kadran: { tur: "duz", renk: "#f3f0e8", puruz: 0.6 },
      Koyu: { tur: "duz", renk: "#17181a", puruz: 0.4 },
      Kirmizi: { tur: "duz", renk: "#b3261e" },
      Cam: { tur: "cam", renk: "#e6f0f3", saydam: 0.88 },
    },
    P,
    E: { akrep: { p: [0, y, 0] }, yelkovan: { p: [0, y, 0] }, saniye: { p: [0, y, 0] } },
    R: [
      {
        ad: "Saat çalışır",
        sure: 12,
        dongu: true,
        kanallar: [
          { e: "saniye", tip: "don", eksen: "z", aci: -360, tur: 12 },
          { e: "yelkovan", tip: "don", eksen: "z", aci: -360 },
          { e: "akrep", tip: "don", eksen: "z", aci: -360, tur: 0.1 },
        ],
      },
    ],
  };
});
ek(/yel değirmen|rüzgar (gül|türbin)|\bdeğirmen/, "Yel değirmeni", (q) => {
  const e = "kanat";
  if (/türbin|gülü/.test(q.t)) {
    const H = q.boy || 60,
      s = H / 60,
      P = [
        S("Govde", 1.9 * s, H, [0, H / 2, 0], { r2: 1.1 * s }),
        Lo("Govde", [
          { p: [0, H + 1.2 * s, -5 * s], b: [2.2 * s, 2.2 * s], us: 4 },
          { p: [0, H + 1.3 * s, 0], b: [3 * s, 3 * s], us: 4 },
          { p: [0, H + 1.3 * s, 3 * s], b: [2.5 * s, 2.5 * s], us: 3 },
        ]),
        Ku("Govde", [2.8 * s, 2.8 * s, 3.4 * s], [0, H + 1.3 * s, 3.6 * s], { e }),
      ];
    for (let i = 0; i < 3; i++)
      P.push(
        G(
          [0, H + 1.3 * s, 3.9 * s],
          [
            Lo(
              "Govde",
              [
                { p: [0, 1 * s, 0], b: [1 * s, 1 * s] },
                { p: [0, 5 * s, 0], b: [0.6 * s, 2.8 * s], don: 20 },
                { p: [0, 16 * s, 0], b: [0.35 * s, 1.8 * s], don: 10 },
                { p: [0, 27 * s, 0], b: [0.1 * s, 0.5 * s], don: 4 },
              ],
              { ust: [0, 0, 1] },
            ),
          ],
          { don: [0, 0, i * 120], e },
        ),
      );
    return {
      ad: "Rüzgâr türbini",
      malzemeler: { Govde: { tur: "duz", renk: q.r || "#eceeee", puruz: 0.4 } },
      P,
      E: { kanat: { p: [0, H + 1.3 * s, 3.9 * s] } },
      R: [don(e, "Kanatlar döner", "z", 5)],
    };
  }
  const P = [
    To(
      "Tas",
      [
        [0, 0],
        [2.6, 0],
        [2.5, 0.5],
        [2.05, 4.5],
        [1.9, 6.2],
        [0, 6.2],
      ],
      { kenar: 28 },
    ),
    To(
      "Cati",
      [
        [0, 6.2],
        [2.25, 6.15],
        [2.2, 6.35],
        [0, 8.2],
      ],
      { kenar: 28 },
    ),
    K("Ahsap", [1.1, 2.1, 0.16], [0, 1.05, 2.44], { don: [-5, 0, 0] }),
    S("Ahsap", 0.14, 1.8, [0, 6.75, 1.9], { don: [90, 0, 0] }),
    S("Ahsap", 0.3, 0.4, [0, 6.75, 2.9], { don: [90, 0, 0], e }),
  ];
  for (let i = 0; i < 4; i++)
    P.push(
      G(
        [0, 6.75, 2.95],
        [
          K("Ahsap", [0.12, 4.4, 0.1], [0, 2.3, 0]),
          K("Yelken", [0.95, 3.1, 0.03], [0.55, 2.9, 0.02], { don: [0, 12, 0] }),
          K("Ahsap", [1, 0.05, 0.05], [0.52, 1.45, 0.05], { tekrar: { n: 7, adim: [0, 0.48, 0] } }),
        ],
        { don: [0, 0, i * 90], e },
      ),
    );
  P.push(
    K("Ahsap", [0.6, 0.7, 0.1], [0, 4, 2.12], { don: [-6, 0, 0] }),
    K("Cam", [0.44, 0.52, 0.06], [0, 4, 2.165], { don: [-6, 0, 0] }),
  );
  return {
    malzemeler: {
      Tas: { tur: "siva", renk: q.r || "#e6dfcf" },
      Cati: { tur: "kiremit", renk: "#8d4a34" },
      Ahsap: { tur: "ahsap", renk: "#6d4a2e" },
      Yelken: { tur: "kumas", renk: "#e9e2d0" },
      Cam: { tur: "koyucam", renk: "#1f2d35" },
    },
    P,
    E: { kanat: { p: [0, 6.75, 2.95] } },
    R: [don(e, "Kanatlar döner", "z", 7)],
  };
});
ek(/\bev\b|villa|kulübe|baraka|köy evi/, "Ev", (q) => {
  const kl = /kulübe|baraka/.test(q.t),
    n = adet(q.t, "kat", kl ? 1 : /villa/.test(q.t) ? 2 : 1, 1, 4),
    W = q.en || (kl ? 3 : 8.4),
    D = q.der || (kl ? 3 : 7),
    h = kl ? 2.3 : 2.8,
    H = h * n,
    P = [],
    E = {},
    R = [],
    z = D / 2,
    cy = kl ? 1.3 : 2.3,
    sa = 0.45;
  P.push(K("Temel", [W + 0.3, 0.3, D + 0.3], [0, 0.15, 0]));
  const y0 = 0.3,
    kw = 1,
    kh = 2.05,
    pen = (x, y, zz, w, hh, ry = 0) =>
      G(
        [x, y, zz],
        [
          K("Cerceve", [w + 0.16, 0.08, 0.1], [0, hh / 2 + 0.04, 0]),
          K("Cerceve", [w + 0.24, 0.08, 0.18], [0, -hh / 2 - 0.04, 0.04]),
          K("Cerceve", [0.08, hh, 0.1], [w / 2 + 0.04, 0, 0], { ayna: "x" }),
          K("Cam", [w, hh, 0.04], [0, 0, 0.0]),
          K("Cerceve", [0.05, hh, 0.06], [0, 0, 0.02]),
          K("Cerceve", [w, 0.05, 0.06], [0, hh * 0.12, 0.021]),
        ],
        { don: [0, ry, 0] },
      );
  P.push(K("Duvar", [W, H, D], [0, y0 + H / 2, 0], { yuvarla: 0 }));
  const cx = kl ? 0 : -W * 0.18;
  P.push(
    K("Cerceve", [0.1, kh + 0.1, 0.12], [cx + kw / 2 + 0.05, y0 + kh / 2 + 0.05, z + 0.03]),
    K("Cerceve", [0.1, kh + 0.1, 0.12], [cx - kw / 2 - 0.05, y0 + kh / 2 + 0.05, z + 0.03]),
    K("Cerceve", [kw, 0.1, 0.12], [cx, y0 + kh + 0.05, z + 0.03]),
    K("Koyu", [kw, kh, 0.02], [cx, y0 + kh / 2, z + 0.0105]),
    K("Kapi", [kw - 0.02, kh - 0.02, 0.05], [cx, y0 + kh / 2, z + 0.0465], { e: "kapi" }),
    Ku("Kulp", 0.06, [cx + kw / 2 - 0.12, y0 + 1, z + 0.09], { e: "kapi" }),
    K("Temel", [1.7, 0.15, 0.9], [cx, 0.075, z + 0.6]),
    K("Temel", [1.7, 0.15, 0.45], [cx, 0.225, z + 0.375]),
  );
  E.kapi = { p: [cx - kw / 2 + 0.01, y0 + 1, z + 0.07] };
  R.push(ac("kapi", "Kapı açılır", -100));
  for (let k = 0; k < n; k++) {
    const y = y0 + k * h + 1.5;
    if (!kl) P.push(pen(W * 0.24, y, z + 0.02, 1.5, 1.2));
    if (k) P.push(pen(cx, y, z + 0.02, 1.1, 1.2));
    P.push(
      pen(W / 2 + 0.02, y, kl ? 0 : D * 0.2, kl ? 0.8 : 1.2, kl ? 0.8 : 1.2, 90),
      pen(-W / 2 - 0.02, y, kl ? 0 : D * 0.2, kl ? 0.8 : 1.2, kl ? 0.8 : 1.2, -90),
    );
    if (!kl)
      P.push(
        pen(W / 2 + 0.02, y, -D * 0.24, 1.2, 1.2, 90),
        pen(-W / 2 - 0.02, y, -D * 0.24, 1.2, 1.2, -90),
        pen(W * 0.22, y, -z - 0.02, 1.4, 1.2, 180),
        pen(-W * 0.22, y, -z - 0.02, 1.4, 1.2, 180),
      );
    if (k) P.push(K("Cerceve", [W + 0.1, 0.12, D + 0.1], [0, y0 + k * h, 0]));
  }
  const yt = y0 + H,
    eg = Math.atan2(cy, D / 2),
    L = Math.hypot(cy, D / 2) + sa + 0.12;
  P.push({
    s: "cek",
    m: "Duvar",
    n: [
      [-D / 2, 0],
      [D / 2, 0],
      [0, cy],
    ],
    d: W - 0.02,
    p: [0, yt - 0.001, 0],
    don: [0, 90, 0],
    pah: 0,
  });
  for (const s of [1, -1]) {
    const c = Math.cos(eg),
      i = Math.sin(eg),
      m = L / 2 - 0.1;
    P.push(
      K("Cati", [W + 2 * sa, 0.14, L], [0, yt + cy + 0.085 - i * m, s * c * m], {
        don: [s * eg * 57.2958, 0, 0],
        yuvarla: 0,
      }),
    );
  }
  P.push(S("Cati", 0.12, W + 2 * sa, [0, yt + cy + 0.13, 0], { don: [0, 0, 90] }));
  if (!kl)
    P.push(
      K("Tugla", [0.7, 1.7, 0.7], [W * 0.27, yt + cy * 0.75 + 0.4, -D * 0.17]),
      K("Temel", [0.86, 0.12, 0.86], [W * 0.27, yt + cy * 0.75 + 1.31, -D * 0.17]),
    );
  P.push(S("Kulp", 0.05, H, [W / 2 + 0.06, y0 + H / 2, z + 0.06], {}));
  return {
    ad: kl ? "Kulübe" : n > 1 ? n + " katlı ev" : "Ev",
    malzemeler: {
      Duvar:
        q.m === "ahsap" || kl
          ? { tur: "ahsap", renk: q.r || "#a07a50" }
          : q.m === "tas" || /taş/.test(q.t)
            ? { tur: "kaya", renk: "#a79c8a" }
            : /tuğla/.test(q.t)
              ? { tur: "tugla", renk: "#9c5a42" }
              : { tur: "siva", renk: q.r || "#e9e0cd" },
      Temel: { tur: "beton", renk: "#a7a49c" },
      Cati: { tur: "kiremit", renk: "#9a4b35" },
      Cerceve: { tur: "duz", renk: "#f0eee8", puruz: 0.5 },
      Cam: { tur: "koyucam", renk: "#2b3f4c" },
      Kapi: { tur: "ahsap", renk: "#5d3a22" },
      Koyu: { tur: "duz", renk: "#15161a" },
      Kulp: CEL,
      Tugla: { tur: "tugla", renk: "#8f513c" },
    },
    P,
    E,
    R,
  };
});
ek(/kılı[cç]|\bkama\b|hançer|bıça[kğ]/, "Kılıç", (q) => {
  const L = q.boy || (/hançer|bıça|kama/.test(q.t) ? 0.35 : 1),
    s = L < 0.5 ? 0.6 : 1,
    g = 0.22 * s;
  return {
    malzemeler: {
      Celik: { tur: "metal", renk: "#c5c9cd" },
      Altin: { tur: "metal", renk: q.r || "#b48a3c" },
      Deri: { tur: "deri", renk: "#4a2d1e" },
    },
    P: [
      Lo(
        "Celik",
        [
          { p: [0, g, 0], b: [0.055 * s, 0.009], us: 1.2 },
          { p: [0, g + (L - g) * 0.8, 0], b: [0.042 * s, 0.007], us: 1.2 },
          { p: [0, L - 0.02, 0], b: [0.016 * s, 0.004], us: 1.2 },
          { p: [0, L, 0], b: [0.002, 0.002], us: 1.2 },
        ],
        { ust: [0, 0, 1] },
      ),
      K("Altin", [0.21 * s, 0.024, 0.032], [0, g - 0.011, 0], { yuvarla: 0.008 }),
      Ku("Altin", 0.034, [0.105 * s, g - 0.011, 0], { ayna: "x" }),
      S("Deri", 0.014, g - 0.07, [0, (g - 0.07) / 2 + 0.046, 0]),
      {
        s: "simit",
        m: "Altin",
        R: 0.0145,
        r: 0.0025,
        p: [0, 0.06, 0],
        don: [90, 0, 0],
        tekrar: { n: 6, adim: [0, (g - 0.1) / 6, 0] },
      },
      Ku("Altin", [0.05, 0.05, 0.034], [0, 0.025, 0]),
    ],
  };
});
ek(/çekiç|balta|kazma|tokmak/, "Çekiç", (q) => {
  const b = /balta/.test(q.t),
    L = q.boy || (b ? 0.7 : 0.34),
    P = [
      Lo(
        "Sap",
        [
          { p: [0, 0, 0], b: [0.032, 0.024] },
          { p: [0, L * 0.2, 0], b: [0.036, 0.026] },
          { p: [0, L * 0.6, 0], b: [0.026, 0.02] },
          { p: [0, L, 0], b: [0.028, 0.02] },
        ],
        { ust: [0, 0, 1] },
      ),
    ];
  if (b)
    P.push({
      s: "cek",
      m: "Celik",
      n: [
        [-0.05, -0.035],
        [0.02, -0.035],
        [0.11, -0.085],
        [0.128, 0],
        [0.11, 0.085],
        [0.02, 0.035],
        [-0.05, 0.035],
      ],
      d: 0.026,
      p: [0, L - 0.045, 0],
      pah: 0.011,
    });
  else
    P.push(
      S("Celik", 0.016, 0.03, [0.05, L - 0.02, 0], { don: [0, 0, 90] }),
      S("Celik", 0.0125, 0.03, [0.025, L - 0.02, 0], { don: [0, 0, 90] }),
      K("Celik", [0.034, 0.036, 0.03], [0, L - 0.02, 0], { yuvarla: 0.006 }),
      B(
        "Celik",
        [
          [-0.015, L - 0.018, 0.006],
          [-0.06, L - 0.014, 0.008],
          [-0.09, L - 0.035, 0.012],
        ],
        0.008,
        { r2: 0.003, ayna: "z" },
      ),
    );
  return {
    ad: b ? "Balta" : "Çekiç",
    malzemeler: { Sap: gov(q, "#a5733f"), Celik: { tur: "metal", renk: "#8b9094" } },
    P,
  };
});
ek(/fincan|kupa|bardak|kadeh/, "Fincan", (q) => {
  const br = /bardak/.test(q.t),
    kd = /kadeh/.test(q.t),
    M = {
      Govde: {
        tur: br || kd || q.m === "cam" ? "cam" : "duz",
        renk: q.r || (br || kd ? "#dbe9ee" : "#e9e5dc"),
        puruz: 0.18,
        ...(br || kd ? { saydam: 0.78 } : {}),
      },
      Icecek: { tur: "duz", renk: kd ? "#5a1020" : br ? "#8a3b12" : "#3a2114", puruz: 0.12 },
      Tabak: { tur: "duz", renk: q.r || "#e9e5dc", puruz: 0.18 },
    };
  if (kd)
    return {
      ad: "Kadeh",
      malzemeler: M,
      P: [
        To(
          "Govde",
          [
            [0, 0],
            [0.036, 0],
            [0.034, 0.003],
            [0.006, 0.009],
            [0.004, 0.03],
            [0.004, 0.085],
            [0.012, 0.098],
            [0.034, 0.125],
            [0.038, 0.155],
            [0.032, 0.2],
            [0.0308, 0.2],
            [0.0365, 0.155],
            [0.0325, 0.126],
            [0.01, 0.1],
            [0, 0.098],
          ],
          { duz: false },
        ),
        To("Icecek", [
          [0, 0.1005],
          [0.0095, 0.1012],
          [0.0315, 0.127],
          [0.0352, 0.148],
          [0, 0.148],
        ]),
      ],
    };
  if (br)
    return {
      ad: "Bardak",
      malzemeler: M,
      P: [
        To("Govde", [
          [0, 0],
          [0.026, 0],
          [0.029, 0.004],
          [0.036, 0.12],
          [0.0345, 0.12],
          [0.0275, 0.01],
          [0, 0.01],
        ]),
        To("Icecek", [
          [0, 0.0105],
          [0.0272, 0.0105],
          [0.0322, 0.085],
          [0, 0.085],
        ]),
      ],
    };
  const k = /kupa/.test(q.t),
    r = k ? 0.041 : 0.038,
    h = k ? 0.095 : 0.062,
    P = [
      To(
        "Govde",
        k
          ? [
              [0, 0.012],
              [r - 0.006, 0.012],
              [r - 0.002, 0.014],
              [r, 0.02],
              [r, 0.012 + h],
              [r - 0.0035, 0.012 + h],
              [r - 0.004, 0.022],
              [0, 0.018],
            ]
          : [
              [0, 0.014],
              [0.018, 0.012],
              [0.021, 0.014],
              [0.031, 0.03],
              [r, 0.012 + h],
              [r - 0.0028, 0.012 + h],
              [0.028, 0.032],
              [0.016, 0.018],
              [0, 0.018],
            ],
      ),
      To(
        "Icecek",
        k
          ? [
              [0, 0.0185],
              [r - 0.0045, 0.0225],
              [r - 0.0042, h - 0.004],
              [0, h - 0.004],
            ]
          : [
              [0, 0.0185],
              [0.0155, 0.0185],
              [0.0275, 0.0325],
              [r - 0.0055, h - 0.002],
              [0, h - 0.002],
            ],
      ),
      B(
        "Govde",
        k
          ? [
              [r - 0.001, h - 0.008, 0],
              [r + 0.026, h - 0.012, 0],
              [r + 0.027, 0.045, 0],
              [r - 0.001, 0.035, 0],
            ]
          : [
              [r - 0.004, h - 0.006, 0],
              [r + 0.016, h - 0.004, 0],
              [r + 0.014, 0.036, 0],
              [0.033, 0.034, 0],
            ],
        0.0045,
      ),
    ];
  if (!k)
    P.push(
      To("Tabak", [
        [0, 0.004],
        [0.03, 0.003],
        [0.034, 0],
        [0.04, 0.002],
        [0.07, 0.013],
        [0.069, 0.0148],
        [0.04, 0.0065],
        [0.026, 0.0085],
        [0, 0.0085],
      ]),
      S("Govde", 0.02, 0.0045, [0, 0.0106, 0]),
    );
  else for (const q of P) q.p = [0, -0.012, 0];
  return { ad: k ? "Kupa" : "Fincan", malzemeler: M, P };
});
ek(/vazo|testi|küp\b|saksı/, "Vazo", (q) => {
  const H = q.boy || 0.32,
    s = H / 0.32,
    sk = /saksı/.test(q.t),
    n = sk
      ? [
          [0, 0],
          [0.075, 0],
          [0.1, 0.17],
          [0.112, 0.17],
          [0.112, 0.2],
          [0.1, 0.2],
          [0.092, 0.165],
          [0.068, 0.012],
          [0, 0.012],
        ]
      : [
          [0, 0],
          [0.05, 0],
          [0.056, 0.006],
          [0.095, 0.09],
          [0.098, 0.15],
          [0.06, 0.22],
          [0.036, 0.26],
          [0.04, 0.29],
          [0.055, 0.32],
          [0.051, 0.32],
          [0.036, 0.292],
          [0.031, 0.26],
          [0.055, 0.218],
          [0.092, 0.15],
          [0.089, 0.092],
          [0.05, 0.01],
          [0, 0.01],
        ],
    P = [
      To(
        "Govde",
        n.map((a) => a.map((x) => +(x * s).toFixed(4))),
        { duz: sk },
      ),
    ];
  if (sk)
    P.push(
      S("Toprak", 0.09 * s, 0.02 * s, [0, 0.155 * s, 0]),
      {
        s: "yaprak",
        tur: "tek",
        renk: "#4d7d3a",
        renk2: "#6e9a4a",
        n: 70,
        b: [0.34 * s, 0.3 * s, 0.34 * s],
        boy: 0.11 * s,
        p: [0, 0.32 * s, 0],
      },
      ...Array.from({ length: 7 }, (_, i) =>
        B(
          "Dal",
          [
            [0, 0.16 * s, 0],
            [Math.cos(i * 0.9) * 0.05 * s, 0.25 * s, Math.sin(i * 0.9) * 0.05 * s],
            [Math.cos(i * 0.9) * 0.12 * s, (0.34 + 0.02 * (i % 3)) * s, Math.sin(i * 0.9) * 0.12 * s],
          ],
          0.003 * s,
        ),
      ),
    );
  else
    P.push({
      s: "simit",
      m: "Serit",
      R: 0.0985 * s,
      r: 0.002 * s,
      p: [0, 0.135 * s, 0],
      don: [90, 0, 0],
      tekrar: { n: 2, adim: [0, 0.02 * s, 0] },
    });
  return {
    ad: sk ? "Saksı çiçeği" : "Vazo",
    malzemeler: {
      Govde: { tur: q.m === "cam" ? "cam" : "duz", renk: q.r || (sk ? "#b4603c" : "#3f6f86"), puruz: sk ? 0.8 : 0.15 },
      Serit: { tur: "metal", renk: "#c9a24a" },
      Toprak: { tur: "duz", renk: "#3d2b1e", puruz: 1 },
      Dal: { tur: "duz", renk: "#55702f" },
    },
    P,
  };
});
ek(/şişe/, "Şişe", (q) => {
  const H = q.boy || 0.3,
    s = H / 0.3,
    e = "kapak";
  return {
    malzemeler: {
      Cam: { tur: "cam", renk: q.r || "#3f7d54", saydam: 0.55 },
      Sivi: { tur: "duz", renk: q.r || "#5b2a18", puruz: 0.2 },
      Etiket: { tur: "duz", renk: "#efe8d6", puruz: 0.8 },
      Kapak: { tur: "metal", renk: "#a83226" },
    },
    P: [
      To(
        "Cam",
        [
          [0, 0.008],
          [0.033, 0],
          [0.037, 0.005],
          [0.038, 0.17],
          [0.034, 0.195],
          [0.016, 0.225],
          [0.013, 0.24],
          [0.013, 0.284],
          [0.0112, 0.284],
          [0.0112, 0.24],
          [0.0142, 0.224],
          [0.032, 0.193],
          [0.036, 0.17],
          [0.035, 0.01],
          [0, 0.014],
        ].map((a) => a.map((x) => x * s)),
      ),
      To(
        "Sivi",
        [
          [0, 0.0145],
          [0.0345, 0.0105],
          [0.0353, 0.165],
          [0, 0.165],
        ].map((a) => a.map((x) => x * s)),
      ),
      To(
        "Etiket",
        [
          [0.0383, 0.06],
          [0.0388, 0.06],
          [0.0388, 0.135],
          [0.0383, 0.135],
        ].map((a) => a.map((x) => x * s)),
      ),
      {
        s: "yazi",
        t: "DOĞAL",
        b: [0.045 * s, 0.02 * s],
        renk: "#4a2a1a",
        zemin: "#efe8d6",
        p: [0, 0.1 * s, 0.0395 * s],
      },
      S("Kapak", 0.0145 * s, 0.016 * s, [0, 0.2925 * s, 0], { e, kenar: 24 }),
    ],
    E: { kapak: { p: [0, 0.29 * s, 0] } },
    R: [
      {
        ad: "Kapak açılır",
        sure: 1.4,
        dongu: false,
        kanallar: [
          { e, tip: "don", eksen: "y", aci: 720 },
          { e, tip: "kay", yol: [0, 0.05 * s, 0] },
        ],
      },
    ],
  };
});
ek(/tencere|kazan|çaydanlık|tava/, "Tencere", (q) => {
  const tv = /tava/.test(q.t),
    r = 0.12,
    h = tv ? 0.045 : 0.14,
    e = "kapak",
    P = [
      To("Govde", [
        [0, 0],
        [r - 0.008, 0],
        [r, 0.008],
        [r + (tv ? 0.018 : 0), h],
        [r + (tv ? 0.0165 : -0.0025), h],
        [r - 0.003, 0.01],
        [0, 0.004],
      ]),
    ];
  if (tv)
    P.push(
      B(
        "Koyu",
        [
          [r + 0.012, h * 0.75, 0],
          [r + 0.07, h + 0.012, 0],
          [r + 0.23, h + 0.03, 0],
        ],
        0.011,
        { r2: 0.013 },
      ),
    );
  else
    P.push(
      B(
        "Kulp",
        [
          [r - 0.002, h * 0.75, 0.04],
          [r + 0.04, h * 0.78, 0.03],
          [r + 0.04, h * 0.78, -0.03],
          [r - 0.002, h * 0.75, -0.04],
        ],
        0.007,
        { ayna: "x" },
      ),
      To(
        "Govde",
        [
          [0, h + 0.034],
          [0.03, h + 0.032],
          [r * 0.8, h + 0.012],
          [r + 0.003, h + 0.0015],
          [r + 0.003, h + 0.004],
          [r * 0.8, h + 0.015],
          [0.03, h + 0.035],
          [0, h + 0.037],
        ],
        { e },
      ),
      S("Koyu", 0.006, 0.014, [0, h + 0.043, 0], { e }),
      Ku("Koyu", [0.036, 0.022, 0.036], [0, h + 0.058, 0], { e }),
    );
  return {
    ad: tv ? "Tava" : "Tencere",
    malzemeler: {
      Govde: { tur: "metal", renk: q.r || "#b9bdc0" },
      Kulp: CEL,
      Koyu: { tur: "duz", renk: "#1d1e20", puruz: 0.5 },
    },
    P,
    E: tv ? {} : { kapak: { p: [r, h, 0] } },
    R: tv ? [] : [ac(e, "Kapak açılır", -70, "z")],
  };
});
ek(/çöp kutu|çöp kova|konteyner/, "Çöp kutusu", (q) => {
  const W = q.en || 0.42,
    H = q.boy || 0.75,
    D = 0.45,
    e = "kapak",
    us = 6;
  return {
    malzemeler: { Govde: { tur: "duz", renk: q.r || "#3d5c48", puruz: 0.55 }, Lastik: LAS, Jant: CEL },
    P: [
      Lo(
        "Govde",
        [
          { p: [0, 0.06, 0], b: [W * 0.8, D * 0.78], us },
          { p: [0, H - 0.06, 0], b: [W, D], us },
        ],
        { ust: [0, 0, 1] },
      ),
      Lo(
        "Govde",
        [
          { p: [0, H - 0.0585, 0], b: [W + 0.03, D + 0.03], us },
          { p: [0, H - 0.03, 0], b: [W + 0.03, D + 0.03], us },
        ],
        { ust: [0, 0, 1] },
      ),
      Lo(
        "Govde",
        [
          { p: [0, H - 0.0285, 0], b: [W + 0.035, D + 0.035], us },
          { p: [0, H + 0.005, 0], b: [W + 0.02, D + 0.02], us },
          { p: [0, H + 0.03, 0], b: [W * 0.6, D * 0.5], us },
        ],
        { ust: [0, 0, 1], e },
      ),
      K("Govde", [W * 0.4, 0.025, 0.035], [0, H - 0.015, D / 2 + 0.03], { e }),
      B(
        "Govde",
        [
          [-W * 0.4, H - 0.07, -D / 2 - 0.01],
          [-W * 0.4, H - 0.04, -D / 2 - 0.06],
          [W * 0.4, H - 0.04, -D / 2 - 0.06],
          [W * 0.4, H - 0.07, -D / 2 - 0.01],
        ],
        0.012,
        { duz: true },
      ),
      ...teker(W / 2 - 0.01, 0.075, -D * 0.38, 0.075, null),
      ...teker(-W / 2 + 0.01, 0.075, -D * 0.38, 0.075, null),
    ],
    E: { kapak: { p: [0, H - 0.028, -D / 2 - 0.018] } },
    R: [ac(e, "Kapak açılır", -110, "x")],
  };
});
ek(/sokak lamba|trafik (lamba|ışı)/, "Sokak lambası", (q) => {
  const tr = /trafik/.test(q.t),
    H = q.boy || (tr ? 3 : 5);
  if (tr)
    return {
      ad: "Trafik lambası",
      malzemeler: {
        Govde: { tur: "duz", renk: q.r || "#2a2d2f", puruz: 0.5 },
        Direk: CEL,
        K: { tur: "isik", renk: "#ff2a1c", guc: 2.4 },
        S: { tur: "isik", renk: "#ffb300", guc: 0.7 },
        Y: { tur: "isik", renk: "#23d160", guc: 0.7 },
      },
      P: [
        S("Direk", 0.055, H - 0.8, [0, (H - 0.8) / 2, -0.02]),
        S("Direk", 0.12, 0.05, [0, 0.025, -0.02]),
        K("Govde", [0.34, 0.95, 0.22], [0, H - 0.4, 0.06], { yuvarla: 0.03 }),
        ...["K", "S", "Y"].flatMap((m, i) => [
          { s: "kure", m, b: [0.22, 0.22, 0.08], p: [0, H - 0.11 - i * 0.29, 0.17] },
          {
            s: "torna",
            m: "Govde",
            n: [
              [0.12, 0],
              [0.128, 0],
              [0.128, 0.14],
              [0.12, 0.14],
            ],
            aci: 200,
            p: [0, H - 0.11 - i * 0.29, 0.168],
            don: [90, 0, 170],
          },
        ]),
      ],
    };
  return {
    malzemeler: { Govde: { tur: "metal", renk: q.r || "#3a4044" }, Isik: { tur: "isik", renk: "#ffe3a6", guc: 3 } },
    P: [
      S("Govde", 0.14, 0.3, [0, 0.15, 0], { r2: 0.1 }),
      S("Govde", 0.07, H - 0.8, [0, (H - 0.8) / 2 + 0.29, 0], { r2: 0.045 }),
      B(
        "Govde",
        [
          [0, H - 0.52, 0],
          [0, H - 0.1, 0.05],
          [0, H, 0.5],
          [0, H - 0.02, 1.1],
        ],
        0.04,
      ),
      Lo("Govde", [
        { p: [0, H - 0.02, 1], b: [0.12, 0.09] },
        { p: [0, H - 0.03, 1.25], b: [0.28, 0.12] },
        { p: [0, H - 0.05, 1.6], b: [0.2, 0.06] },
      ]),
      Ku("Isik", [0.2, 0.07, 0.42], [0, H - 0.085, 1.32]),
    ],
  };
});
ek(/\bbank\b|park bank/, "Bank", (q) => {
  const W = q.en || 1.5;
  return {
    malzemeler: { Ahsap: gov(q, "#96633a"), Demir: { tur: "metal", renk: "#33383a" } },
    P: [
      K("Ahsap", [W, 0.03, 0.085], [0, 0.44, -0.16], { tekrar: { n: 4, adim: [0, 0, 0.1] } }),
      K("Ahsap", [W, 0.085, 0.03], [0, 0.6, -0.235], { don: [-12, 0, 0], tekrar: { n: 3, adim: [0, 0.11, -0.024] } }),
      B(
        "Demir",
        [
          [W / 2 - 0.16, 0, 0.19],
          [W / 2 - 0.16, 0.415, 0.17],
          [W / 2 - 0.16, 0.415, -0.2],
          [W / 2 - 0.16, 0.9, -0.32],
        ],
        0.018,
        { duz: true, ayna: "x" },
      ),
      B(
        "Demir",
        [
          [W / 2 - 0.16, 0.41, -0.19],
          [W / 2 - 0.16, 0, -0.26],
        ],
        0.018,
        { ayna: "x" },
      ),
      B(
        "Demir",
        [
          [W / 2 - 0.06, 0.47, -0.19],
          [W / 2 - 0.06, 0.66, -0.16],
          [W / 2 - 0.06, 0.66, 0.13],
          [W / 2 - 0.06, 0.47, 0.16],
        ],
        0.014,
        { ayna: "x" },
      ),
    ],
  };
});
ek(/varil|fıçı/, "Varil", (q) => {
  const f = /fıçı/.test(q.t),
    H = q.boy || 0.88,
    r = H * 0.33,
    k = f ? r * 0.84 : r;
  return {
    ad: f ? "Fıçı" : "Varil",
    malzemeler: {
      Govde: f ? gov(q, "#8a5a32") : { tur: "eskimetal", renk: q.r || "#2f5d86", renk2: "#7a4526" },
      Demir: { tur: "metal", renk: "#5a5f63" },
    },
    P: f
      ? [
          To(
            "Govde",
            [
              [0, 0.03],
              [k - 0.02, 0.03],
              [k - 0.018, 0],
              [k, 0],
              [r, H / 2],
              [k, H],
              [k - 0.018, H],
              [k - 0.02, H - 0.03],
              [0, H - 0.03],
            ],
            { duz: true, kenar: 24 },
          ),
          ...[0.08, 0.28, 0.72, 0.92].map((u) => {
            const R = k + (r - k) * (1 - Math.abs(u - 0.5) * 2) + 0.003;
            return S("Demir", R, 0.035, [0, H * u, 0], { pah: 0.002 });
          }),
        ]
      : [
          To("Govde", [
            [0, 0.012],
            [r - 0.012, 0.012],
            [r - 0.01, 0],
            [r, 0.002],
            [r, H * 0.33],
            [r + 0.012, H * 0.345],
            [r, H * 0.36],
            [r, H * 0.64],
            [r + 0.012, H * 0.655],
            [r, H * 0.67],
            [r, H - 0.002],
            [r - 0.01, H],
            [r - 0.012, H - 0.012],
            [0, H - 0.012],
          ]),
          S("Demir", 0.035, 0.012, [r * 0.6, H - 0.006, 0]),
          S("Demir", 0.018, 0.01, [-r * 0.6, H - 0.007, 0]),
        ],
  };
});
ek(/merdiven/, "Merdiven", (q) => {
  const n = adet(q.t, "basamak", 7, 3, 16),
    h = 0.27,
    H = q.boy || n * h + 0.2,
    W = 0.44;
  const a = 18,
    L = H / Math.cos(((a / 2) * Math.PI) / 180),
    i = Math.sin(((a / 2) * Math.PI) / 180);
  return {
    malzemeler: { Govde: gov(q, "#a8743f"), Demir: CEL },
    P: [
      B(
        "Govde",
        [
          [W / 2, 0, i * L],
          [W / 2 - 0.03, H, 0.015],
        ],
        0.02,
        { ayna: "x" },
      ),
      B(
        "Govde",
        [
          [W / 2, 0, -i * L],
          [W / 2 - 0.03, H - 0.02, -0.03],
        ],
        0.016,
        { ayna: "x" },
      ),
      ...Array.from({ length: n }, (_, k) => {
        const u = (k + 1) / (n + 0.6);
        return K("Govde", [W - 0.05 - u * 0.04, 0.025, 0.085], [0, H * u, i * L * (1 - u) + 0.015 * u], {
          yuvarla: 0.005,
        });
      }),
      B(
        "Govde",
        [
          [-W / 2 + 0.01, H * 0.25, -i * L * 0.75 - 0.007],
          [W / 2 - 0.01, H * 0.25, -i * L * 0.75 - 0.007],
        ],
        0.011,
      ),
      K("Govde", [W + 0.02, 0.03, 0.18], [0, H + 0.02, -0.01], { yuvarla: 0.006 }),
    ],
  };
});
ek(/salınca[kğ]/, "Salıncak", (q) => {
  const H = 2.1,
    W = 2;
  return {
    malzemeler: {
      Demir: { tur: "boya", renk: q.r || "#b3322a" },
      Zincir: CEL,
      Ahsap: { tur: "ahsap", renk: "#a0703f" },
    },
    P: [
      S("Demir", 0.04, W, [0, H, 0], { don: [0, 0, 90] }),
      B(
        "Demir",
        [
          [W / 2 - 0.06, H, 0],
          [W / 2 + 0.05, 0, 0.75],
        ],
        0.035,
        { ayna: "xz" },
      ),
      B(
        "Demir",
        [
          [W / 2 + 0.005, 0.8, 0.465],
          [W / 2 + 0.005, 0.8, -0.465],
        ],
        0.02,
        { ayna: "x" },
      ),
      ...[-0.45, 0.45].flatMap((x, i) =>
        ["sal" + (i + 1)].flatMap((e) => [
          B(
            "Zincir",
            [
              [x - 0.2, H - 0.035, 0],
              [x - 0.2, 0.55, 0],
            ],
            0.009,
            { e },
          ),
          B(
            "Zincir",
            [
              [x + 0.2, H - 0.035, 0],
              [x + 0.2, 0.55, 0],
            ],
            0.009,
            { e },
          ),
          K("Ahsap", [0.46, 0.03, 0.2], [x, 0.535, 0], { e, yuvarla: 0.008 }),
        ]),
      ),
    ],
    E: { sal1: { p: [-0.45, H - 0.03, 0] }, sal2: { p: [0.45, H - 0.03, 0] } },
    R: [
      {
        ad: "Sallanır",
        sure: 2.4,
        dongu: true,
        kanallar: [
          { e: "sal1", tip: "salla", eksen: "x", aci: 32 },
          { e: "sal2", tip: "salla", eksen: "x", aci: 32, faz: 140 },
        ],
      },
    ],
  };
});
ek(/robot/, "Robot", (q) => {
  const P = [
    {
      s: "loft",
      m: "Govde",
      kesit: [
        { p: [0, 0.98, 0], b: [0.3, 0.2], us: 4 },
        { p: [0, 1.15, 0], b: [0.36, 0.24], us: 4 },
        { p: [0, 1.38, 0], b: [0.44, 0.27], us: 4 },
        { p: [0, 1.46, 0], b: [0.32, 0.2], us: 4 },
      ],
      ust: [0, 0, 1],
    },
    K("Panel", [0.2, 0.13, 0.02], [0, 1.28, 0.137]),
    Ku("Isik", 0.05, [0, 1.28, 0.148]),
    S("Koyu", 0.055, 0.1, [0, 1.5, 0]),
    K("Govde", [0.26, 0.23, 0.24], [0, 1.66, 0], { yuvarla: 0.06 }),
    K("Koyu", [0.2, 0.085, 0.02], [0, 1.68, 0.118], { yuvarla: 0.008 }),
    Ku("Isik", [0.045, 0.045, 0.02], [0.05, 1.68, 0.129], { ayna: "x" }),
    S("Koyu", 0.035, 0.03, [0.143, 1.66, 0], { don: [0, 0, 90], ayna: "x" }),
    S("Koyu", 0.005, 0.09, [0.09, 1.81, 0]),
    Ku("Isik", 0.022, [0.09, 1.86, 0]),
    K("Koyu", [0.27, 0.1, 0.17], [0, 0.935, 0], { yuvarla: 0.03 }),
  ];
  const u = (m, a, b, r, r2) => B(m, [a, b], r, { r2, ayna: "x" }),
    ek = (p, b) => Ku("Koyu", b, p, { ayna: "x" });
  P.push(
    ek([0.265, 1.4, 0], 0.13),
    u("Govde", [0.3, 1.34, 0], [0.36, 1.15, 0], 0.045, 0.04),
    ek([0.375, 1.1, 0], 0.09),
    u("Govde", [0.39, 1.05, 0.005], [0.425, 0.88, 0.02], 0.045, 0.05),
    K("Koyu", [0.05, 0.08, 0.08], [0.44, 0.8, 0.03], { ayna: "x" }),
    B(
      "Koyu",
      [
        [0.425, 0.765, 0.05],
        [0.425, 0.7, 0.055],
      ],
      0.012,
      { ayna: "x" },
    ),
    B(
      "Koyu",
      [
        [0.445, 0.765, 0.01],
        [0.445, 0.7, 0.01],
      ],
      0.012,
      { ayna: "x" },
    ),
    ek([0.1, 0.87, 0], 0.13),
    u("Govde", [0.105, 0.8, 0], [0.115, 0.55, 0.01], 0.06, 0.05),
    ek([0.117, 0.49, 0.01], 0.11),
    u("Govde", [0.118, 0.43, 0.005], [0.122, 0.16, -0.01], 0.055, 0.065),
    K("Koyu", [0.13, 0.09, 0.27], [0.124, 0.0455, 0.04], { ayna: "x", yuvarla: 0.03 }),
  );
  return {
    canli: "insansi",
    isaret: {
      pelvis: [0, 0.95, 0],
      neck_01: [0, 1.49, 0],
      head: [0, 1.56, 0],
      upperarm_l: [0.265, 1.4, 0],
      lowerarm_l: [0.375, 1.1, 0],
      hand_l: [0.43, 0.84, 0.02],
      thigh_l: [0.1, 0.87, 0],
      calf_l: [0.117, 0.49, 0.01],
      foot_l: [0.123, 0.11, -0.01],
      ball_leaf_l: [0.124, 0.03, 0.15],
    },
    malzemeler: {
      Govde: { tur: q.m === "metal" ? "metal" : "boya", renk: q.r || "#d8dadb" },
      Koyu: { tur: "metal", renk: "#35393d" },
      Panel: { tur: "duz", renk: "#1d2226", puruz: 0.3 },
      Isik: { tur: "isik", renk: "#38c6ff", guc: 2.2 },
    },
    P,
  };
});
ek(/\bkitap\b|defter|ajanda/, "Kitap", (q) => {
  const W = 0.15,
    D = 0.22,
    t = 0.03,
    e = "kapak";
  return {
    malzemeler: {
      Kapak: { tur: q.m === "deri" ? "deri" : "duz", renk: q.r || "#5a2430", puruz: 0.65 },
      Sayfa: { tur: "duz", renk: "#ece4d0", puruz: 0.95 },
      Altin: { tur: "metal", renk: "#caa04a" },
    },
    P: [
      K("Kapak", [W, 0.003, D], [0, 0.0015, 0], { yuvarla: 0.001 }),
      K("Sayfa", [W - 0.006, t - 0.0075, D - 0.01], [-0.001, t / 2, 0], { yuvarla: 0 }),
      K("Kapak", [0.004, t, D], [-W / 2 - 0.0015, t / 2, 0], { yuvarla: 0.0015 }),
      K("Kapak", [W, 0.003, D], [0, t - 0.0015, 0], { e, yuvarla: 0.001 }),
      K("Altin", [W * 0.8, 0.0006, 0.002], [0, t + 0.0002, D * 0.42], { e, ayna: "z" }),
      K("Altin", [0.002, 0.0006, D * 0.84], [W * 0.4, t + 0.0002, 0], { e }),
      K("Altin", [0.002, 0.0006, D * 0.84], [-W * 0.4, t + 0.0002, 0], { e }),
      {
        s: "yazi",
        t: "KİTAP",
        b: [W * 0.5, 0.025],
        renk: "#caa04a",
        zemin: q.r || "#5a2430",
        p: [0, t + 0.0008, -D * 0.12],
        don: [-90, 0, 0],
        e,
      },
    ],
    E: { kapak: { p: [-W / 2, t - 0.001, 0] } },
    R: [ac(e, "Kapak açılır", 165, "z")],
  };
});
ek(/(futbol|basket|voleybol|tenis|plaj)? ?top\b|\btopu\b/, "Top", (q) => {
  const b = /basket/.test(q.t),
    r = b ? 0.12 : /tenis/.test(q.t) ? 0.034 : 0.11,
    P = [Ku("Govde", 2 * r, [0, r, 0])];
  if (b)
    for (const d of [
      [0, 0, 0],
      [90, 0, 0],
      [0, 90, 0],
    ])
      P.push({ s: "simit", m: "Cizgi", R: r * 0.998, r: r * 0.018, p: [0, r, 0], don: d });
  else if (!/tenis|plaj/.test(q.t)) {
    const f = (1 + Math.sqrt(5)) / 2;
    for (const [x, y, z] of [
      [0, 1, f],
      [0, 1, -f],
      [0, -1, f],
      [0, -1, -f],
      [1, f, 0],
      [1, -f, 0],
      [-1, f, 0],
      [-1, -f, 0],
      [f, 0, 1],
      [f, 0, -1],
      [-f, 0, 1],
      [-f, 0, -1],
    ]) {
      const l = Math.hypot(x, y, z),
        n = [x / l, y / l, z / l],
        ry = Math.atan2(n[0], n[2]) * 57.2958,
        rx = -Math.asin(n[1]) * 57.2958;
      P.push(
        G(
          [0, r, 0],
          [{ s: "kure", m: "Cizgi", b: [r * 2.012, r * 2.012, r * 2.012], ust: 0, alt: 19.5, don: [90, 0, 0] }],
          { don: [rx, ry, 0] },
        ),
      );
    }
  }
  return {
    ad: b ? "Basketbol topu" : /tenis/.test(q.t) ? "Tenis topu" : "Futbol topu",
    malzemeler: {
      Govde: {
        tur: /tenis/.test(q.t) ? "tuy" : "deri",
        renk: q.r || (b ? "#b8602a" : /tenis/.test(q.t) ? "#c9dd3a" : "#ecebe6"),
      },
      Cizgi: { tur: "duz", renk: "#17181a", puruz: 0.6 },
    },
    P,
  };
});
ek(/el arabası|market arabası|vagonet|at arabası/, "El arabası", (q) => ({
  malzemeler: {
    Govde: { tur: "boya", renk: q.r || "#2f7a4a" },
    Demir: CEL,
    Lastik: LAS,
    Jant: CEL,
    Tutma: { tur: "lastik", renk: "#1b1c1e" },
  },
  P: [
    G(
      [0, 0.345, 0.03],
      [
        To(
          "Govde",
          [
            [0, 0],
            [0.3, 0],
            [0.48, 0.27],
            [0.5, 0.272],
            [0.5, 0.285],
            [0.468, 0.285],
            [0.292, 0.015],
            [0, 0.015],
          ],
          { kenar: 4, don: [0, 45, 0] },
        ),
      ],
      { o: [0.88, 1, 1.25] },
    ),
    B(
      "Demir",
      [
        [0.05, 0.2, 0.55],
        [0.14, 0.325, 0.2],
        [0.2, 0.33, -0.2],
        [0.27, 0.55, -0.95],
      ],
      0.016,
      { ayna: "x" },
    ),
    S("Tutma", 0.021, 0.13, [0.263, 0.529, -0.88], { don: [-73, 0, 0], ayna: "x" }),
    B(
      "Demir",
      [
        [0.19, 0.33, -0.12],
        [0.2, 0, -0.22],
      ],
      0.014,
      { ayna: "x" },
    ),
    B(
      "Demir",
      [
        [-0.05, 0.2, 0.55],
        [0.05, 0.2, 0.55],
      ],
      0.01,
    ),
    ...teker(0, 0.2, 0.55, 0.2, "teker", 0.07),
  ],
  E: { teker: { p: [0, 0.2, 0.55] } },
  R: [don("teker", "Teker döner", "x", 1.5)],
}));
ek(/çit\b/, "Çit", (q) => {
  const W = q.en || 2.4,
    n = Math.round(W / 0.14);
  return {
    malzemeler: { Govde: gov(q, "#e9e4d8") },
    P: [
      {
        s: "cek",
        m: "Govde",
        n: [
          [-0.045, 0],
          [0.045, 0],
          [0.045, 0.88],
          [0, 0.95],
          [-0.045, 0.88],
        ],
        d: 0.02,
        p: [-W / 2 + 0.07, 0, 0.03],
        pah: 0.002,
        tekrar: { n, adim: [0.14, 0, 0] },
      },
      K("Govde", [W, 0.07, 0.03], [0, 0.25, 0.0045]),
      K("Govde", [W, 0.07, 0.03], [0, 0.7, 0.0045]),
      K("Govde", [0.08, 0.92, 0.08], [-W / 2 + 0.14, 0.46, -0.051], { tekrar: { n: 2, adim: [W - 0.28, 0, 0] } }),
    ],
  };
});
export const AILE = A.map((a) => a.ad);
// uygun aile: asıl nesne adı ailenin sözcüğü olmalı ("kapılı dolap" dolaptır, "dolap kapağı" değildir)
const HARIC = TS(
  /ağaç ev|(köpek|kedi|kuş|telefon|tavuk|bekçi) (kulübe|ev)|(savaş|kar|bilardo|bowling) top|(uçak|gemi|araba|bisiklet|uzay|oyuncak) (koltu|kapı|pencere|pervane)|kum saat|kol saat|güneş saat|kapı (kolu|zili)|(elektrik|telefon) direk|cep saat|(müzik|kibrit|posta|mücevher|alet) kutu|(piyano|bar) (sandalye|tabure)|bilardo masa|(pinpon|masa tenisi) masa|ameliyat|bebek yata|hamak|su yata|uçan|kağıt/u,
);
export function bul(t) {
  if (HARIC.test(kucuk(t))) return null;
  const s = kucuk(t)
    .split(/[.;\n]/)[0]
    .replace(
      /(?<!\p{L})(yap|üret|çiz|tasarla|oluştur|modeli|modelini|model|3d|3b|istiyorum|olsun|lütfen|bana)(?!\p{L})/gu,
      " ",
    )
    .replace(/\s+/g, " ")
    .trim();
  let en = null;
  for (const a of A) {
    const m = s.match(new RegExp(a.re.source, "gu"));
    if (!m) continue;
    const i = s.lastIndexOf(m[m.length - 1]),
      son = i + m[m.length - 1].length,
      kal = s
        .slice(son)
        .split(",")[0]
        .replace(/^[\p{L}]*/u, "")
        .trim();
    if (!en || son > en.son || (son === en.son && i < en.i)) en = { a, son, i, kal };
  }
  if (!en) return null; // kalan sözcük başka bir nesneyi gösteriyorsa bizim değil
  const kalan = en.kal
    .split(" ")
    .filter(
      (w) =>
        w &&
        !/^(\d|cm|metre|m$|ve$|ile$|olan|renkli|renk|için|kişilik|büyük|küçük|uzun|kısa|geniş|eski|yeni|modern|klasik)/.test(
          w,
        ) &&
        !/(lı|li|lu|lü|sız|siz|suz|süz)$/.test(w) &&
        !renkBul(w) &&
        !malBul(w),
    );
  return kalan.length ? null : en.a;
}
export function tasarlaYerel(t, aile, olcusuz) {
  const a = aile ? A.find((x) => x.ad === aile) : bul(t);
  if (!a) return null;
  const k = kucuk(t),
    o = olcuBul(k),
    q = { t: k, r: renkBul(k), m: malBul(k), ...(olcusuz ? {} : o) };
  const r = a.f(q),
    M = {},
    kul = new Set();
  const gez = (l) =>
    l.forEach((p) => {
      if (p.m) kul.add(p.m);
      if (p.alt && Array.isArray(p.alt)) gez(p.alt);
    });
  gez(r.P);
  for (const m in r.malzemeler) if (kul.has(m)) M[m] = r.malzemeler[m];
  return {
    ad: r.ad || a.ad,
    olcu: [1, 1, 1],
    malzemeler: M,
    parcalar: r.P,
    eklemler: r.E || {},
    hareketler: r.R || [],
    ...(r.canli ? { canli: r.canli, isaret: r.isaret } : {}),
    metin: t,
    aile: a.ad,
  };
}
