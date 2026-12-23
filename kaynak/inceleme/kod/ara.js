// Yazıdan özgür lisanslı fotoğraf arama: Vikipedi, Vikiveri ve Wikimedia Commons (hesap ve anahtar gerekmez)
const api = (ev, p) =>
  fetch(`https://${ev}/w/api.php?` + new URLSearchParams({ format: "json", origin: "*", ...p })).then((r) => {
    if (!r.ok) throw new Error("http " + r.status);
    return r.json();
  });
const duz = (h) => {
  const d = new DOMParser().parseFromString(String(h || ""), "text/html");
  return (d.body.textContent || "").replace(/\s+/g, " ").trim().slice(0, 80);
};
const al = (q) => Object.values(q?.query?.pages || {}).sort((a, b) => (a.index || 0) - (b.index || 0));
const II = {
  prop: "imageinfo",
  iiprop: "url|size|extmetadata|mime",
  iiurlwidth: "960",
  iiextmetadatafilter: "LicenseShortName|Artist",
};
const resim = (p) => {
  const i = p.imageinfo?.[0];
  if (!i || !/image\/(jpeg|png|webp)/.test(i.mime) || Math.min(i.width, i.height) < 260) return null;
  return {
    u: i.thumburl || i.url,
    k: i.thumburl || i.url,
    ad: p.title.replace(/^[^:]+:/, "").replace(/\.\w+$/, ""),
    lis: i.extmetadata?.LicenseShortName?.value || "",
    yap: duz(i.extmetadata?.Artist?.value),
    say: i.descriptionurl,
    w: i.width,
    h: i.height,
  };
};
export async function fotoAra(t) {
  t = t.trim().slice(0, 80);
  const sz = (s) => s.toLocaleLowerCase("tr");
  const [vk, vv] = await Promise.allSettled([
    api("tr.wikipedia.org", {
      action: "query",
      generator: "search",
      gsrsearch: t,
      gsrlimit: "5",
      prop: "pageprops|langlinks|pageimages",
      ppprop: "wikibase_item",
      piprop: "name",
      lllang: "en",
      lllimit: "20",
    }),
    api("www.wikidata.org", {
      action: "wbsearchentities",
      search: t,
      language: "tr",
      uselang: "tr",
      type: "item",
      limit: "5",
    }),
  ]);
  if (vk.status === "rejected" && vv.status === "rejected")
    throw { kul: "İnternete bağlanılamadı. Bağlantını kontrol edip yeniden dene." };
  const s = al(vk.value),
    bs = s.find((p) => sz(p.title) === sz(t)) || s.find((p) => sz(p.title).startsWith(sz(t))) || null,
    q = vv.value?.search?.find((x) => sz(x.label || "") === sz(t) || sz(x.match?.text || "") === sz(t));
  const Q = bs?.pageprops?.wikibase_item || q?.id,
    en = bs?.langlinks?.[0]?.["*"]?.replace(/\s*\(.*\)$/, "") || "",
    is = [];
  const com = (g, o) =>
    is.push(
      api("commons.wikimedia.org", {
        action: "query",
        generator: "search",
        gsrnamespace: "6",
        gsrsearch: g,
        gsrlimit: "14",
        ...II,
      }).then(
        (r) =>
          al(r)
            .map((p) => ({ ...resim(p), o }))
            .filter((x) => x.u),
        () => [],
      ),
    );
  if (bs?.pageimage)
    is.push(
      api("commons.wikimedia.org", { action: "query", titles: "File:" + bs.pageimage, ...II }).then(
        (r) =>
          al(r)
            .map((p) => ({ ...resim(p), o: 0 }))
            .filter((x) => x.u),
        () => [],
      ),
    );
  if (Q) com(`filetype:bitmap haswbstatement:P180=${Q}`, 2);
  if (en) {
    com(`filetype:bitmap intitle:"${en}" "white background"`, 1);
    com(`filetype:bitmap intitle:"${en}"`, 3);
  }
  com(`filetype:bitmap ${t}`, en ? 5 : 3);
  const g = new Map();
  for (const r of (await Promise.all(is)).flat().sort((a, b) => a.o - b.o))
    if (
      !g.has(r.say) &&
      !/\b(map|logo|flag|diagram|chart|advert|poster|stamp|painting|drawing|harita|çizim)\b/i.test(r.ad)
    )
      g.set(r.say, r);
  return { l: [...g.values()].slice(0, 18), en };
}
export async function fotoAl(r) {
  try {
    const c = await fetch(r.u);
    if (!c.ok) throw 0;
    return await c.blob();
  } catch {
    throw { kul: "Bu fotoğraf indirilemedi. Başka birini seç." };
  }
}
