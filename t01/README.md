# 1. tur

| Nesne | Arama | Kırpma | Keskinlik | Şekil | Renk | Kemik | Hareket |
|---|---|---|---|---|---|---|---|
| tarihi liman ve tekneler | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| pembe flamingo | 4 | 4 | 4 | 3 | 6 | 4 | 3 |
| çizgili aslan balığı | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| eski kırmızı traktör | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| parlak bakır semaver | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| çiçekli bonsai ağacı | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

## tarihi liman ve tekneler
Arama sonucu bos dondugu icin fotograf, kirpma ve 3B model olusmamis.
- **yuksek** arama ve sahne: Arama bos hatasi nedeniyle sonuc ve model uretilmemis.

![](limantekne_yon.jpg)

## pembe flamingo
Aramada film kareleri var ve kırpma iki kuşu birden aldığı için modelde arkası boş, havada duran bozuk bir parça oluşmuş. Ana kuşun şekli kabul edilebilir olsa da kemik uyumu ve özellikle gagalama hareketi sorunlu.
- **yuksek** ikinci parça (135°-270°): Arka flamingo kırpılmadığı için havada asılı, arkası boş ve yırtık ek parça oluşmuş.
- **yuksek** hareketler: Gagalama sırasında kopuk parça aşağı düşüyor, kanat çırpma belirgin değil.
- **orta** kemikler: Kemik hatları bacak ve kanatlarda tam oturmuyor.
- **orta** arama sonuçları: Film görselleri pembe flamingo yerine çıkmış.

![](pembeflamingo_yon.jpg)

## çizgili aslan balığı
Arama bos dondugu icin gorsel ve 3B model olusturulamadi.
- **yuksek** arama sonuclari: Arama bos dondu, fotograf gorunmuyor.
- **yuksek** model: Model ve sahne olusturulmamis.

![](aslanbaligi_yon.jpg)

## eski kırmızı traktör
Arama bos dondu, gorsel duz koyu gri ve model yok.
- **yuksek** arama: Arama bos, gorsel yok.
- **yuksek** model: Model uretilmedi.

![](kirmizitraktor_yon.jpg)

## parlak bakır semaver
Arama boş döndü, fotoğraf ve model yok.
- **yuksek** arama: Görsel yok, alan tamamen koyu gri.
- **yuksek** model: Çeviri ve model oluşmamış.

![](bakirsemaver_yon.jpg)

## çiçekli bonsai ağacı
Arama hatasi nedeniyle hicbir gorsel veya 3B model olusturulamadi.
- **yuksek** arama sonuclari: Arama bos dondu, gorsel bulunamadi.
- **yuksek** model alani: Cikti uretilmedi, ekran tamamen bos.

![](bonsaiagaci_yon.jpg)

## Koddan bulduğu nedenler
Bu turdaki en kritik engel arama sistemidir: ara.js'deki katı başlık eşleşmesi nedeniyle çok kelimeli Türkçe aramaların 5'i tamamen boş dönmüş, eşleşen tek örnekte (pembe flamingo) ise film görselleri karışmıştır. İkinci büyük sorun kırpmadır: sahne fotoğraflarında arkaSil tüm sahneyi bozarken, çoklu öznelerde ayriNesne varsayılan olarak tüm parçaları birleştirip arka nesneyi havada yırtık ek parça olarak bırakmaktadır. Model kalitesi tarafında ise 5 piksellik maske erozyonu, splat yumuşatma sabiti ve açı eğiminin hacim adımında taşınmaması keskinlik ve şekil kaymasına; yerel3b.js CANLI_ eksiği ve dogrult.js kuş zincir/ağırlık yazımı da kemik ve hareket bozukluklarına yol açmaktadır.

1. **dogrult.js** (öncelik 8): Pembe flamingo değerlendirmesinde 'kemik hatları bacak ve kanatlarda tam oturmuyor' ve 'gagalama sırasında kopuk parça aşağı düşüyor, kanat çırpma belirgin değil' kusurları görüldü. Z.kus yalnızca baş-boyun ve kuyruk içerdiği için kanat ve bacak hizalaması kontrol edilmiyor; ayrıca dogrult içindeki kati bloğu kay dizisine kalıcı ağırlık yazarak baş yakınındaki kopuk/komşu parçaları bas kemiğine bağlayabiliyor.
   - Yer: `const V=THREE.Vector3,Z={dort:[['kalca','bel','omuz','boyun','bas','burun'],['kalca','kuyruk_1','kuyruk_2','kuyruk_3','kuyruk_uc']],dino:[['kalca','gogus','boyun','bas','burun'],['kalca','kuyruk_1','kuyruk_2','kuyruk_3','kuyruk_4','kuyruk_uc']],kus:[['govde','boyun','bas','gaga'],['govde','kuyruk_1'`
   - Değişiklik: Z.kus zincirine kanat ve bacak simetri/sapma kontrolü eklensin (tahmin: kanat/bacak kemik adları iskelet.js/canli.js şablonundan alınmalı) ve kati bloğunda kay üzerine kalıcı skinIndex/skinWeight yazma koşulu yalnızca gövdeye bağlı ana bileşenle sınırlandırılarak kopuk parçaların baş/gaga kemiğine bağlanması önlensin.
2. **yerel3b.js** (öncelik 7): AZAT'ın 'kemik eksikliği' şikayetinin doğrudan kod içi nedenlerinden biridir. motor.js içindeki CANLI listesi insan, orumcek ve bocek türlerini içerirken, yerel3b.js CANLI_ listesi bunları dışlıyor; bu yüzden yerBul bu türlerde iskelet kurulumunu atlayıp null döndürüyor. Ayrıca portre koşulu bazı dört ayaklılarda tüm kemikleri sıfırlıyor.
   - Yer: `const CANLI_=/^(dort|dino|kus|balik|yilan)$/,YONLU=/^(araba|ikiteker|gemi|tren|tank|ucak|heli)$/;`
   - Değişiklik: CANLI_ listesi motor.js ile uyumlu olacak biçimde insan, orumcek ve bocek türlerini (iskelet.js/canli.js şablonu olanları) kapsayacak şekilde genişletilsin (tahmin: iskelet.js/canli.js içinde bu şablonlar mevcuttur; olmayanlar için fallback tanımlansın) ve yerBul içindeki tn.tur==='insan'?null kestirmesi kaldırılsın.
3. **nokta.js** (öncelik 6): Görünmeyen yüzlerin ve yeni motor çıktılarının bulanık görünmesinin ikinci kök nedenidir. gorunusler içinde her splat kovaryansına +.3 piksel eklenerek doku yapay biçimde yumuşatılıyor; goruntuRenk ise birden fazla görünüşün 4'lü bilinear ortalamasını alarak ince çizgileri ve göz/tüy detaylarını bulandırıyor.
   - Yer: `const a=(R[0]*R[0]*c0+2*R[0]*R[1]*c1+R[1]*R[1]*c3)*q+.3,s0=c0*U[0]+c1*U[1]+c2*U[2],s1=c1*U[0]+c3*U[1]+c4*U[2],s2=c2*U[0]+c4*U[1]+c5*U[2],b=-(R[0]*s0+R[1]*s1)*q,d=(U[0]*s0+U[1]*s1+U[2]*s2)*q+.3,dt=a*d-b*b;`
   - Değişiklik: Splat rasterleştirme yumuşatma sabiti .3 yerine .08 yapılsın, sanal görünüş çözünürlüğü W=896 yerine 1024 veya 1152'ye çıkarılsın ve goruntuRenk'te (k-.2)**6 yerine daha keskin açı ağırlığı veya en dik bakan ilk iki görünüşün önceliklendirilmesi uygulansın.
4. **nokta.js** (öncelik 5): AZAT'ın 'şekil kayması' sorununu tetikleyen hatalardan biridir. hizala kamera eğim açısını (h.pi) bulduğu hâlde yerlestir ve hacimKur yalnızca h.yo dönüşünü uygulayıp h.pi eğimini noktalara ve kovaryansa uygulamıyor; sonraki fotoYansit aşaması ise bak() ile kamerayı pi=0 düz varsaydığı için hacim ile fotoğraf projeksiyonu arasında kayma oluşuyor. Ayrıca disSil'de if(n>.09)return-n silmeyi tamamen iptal ediyor.
   - Yer: `export function yerlestir(S,h){const cy=Math.cos(h.yo),sy=Math.sin(h.yo),cp=Math.cos(h.pi),sp=Math.sin(h.pi),b=[1e9,1e9,1e9,-1e9,-1e9,-1e9],P=new Float32Array(S.n*3);for(let i=0;i<S.n;i++){const x=S.xyz[i*3],y=S.xyz[i*3+1];P[i*3]=x*cy+y*sy;P[i*3+1]=-x*sy+y*cy;P[i*3+2]=S.xyz[i*3+2];`
   - Değişiklik: yerlestir ve hacimKur sonrası projeksiyon ile yuzey/fotoYansit eksenleri h.pi açısı yönünden tutarlı hâle getirilsin (ya kamera eğimi M matrisi doğrudan fotoğraf projeksiyonunda kullanılsın ya da eksenler ortak çerçevede hizalansın) ve disSil aşırı dışarı taşan noktalarda hizala'yı alternatif açılarla yeniden deneyip gürültü parçalarını temizlesin.
5. **yerel3b.js** (öncelik 4): AZAT'ın 'çizimleri bulanık' eleştirisinin doğrudan kök nedenidir. Maske M 5 piksel içeriden erozyona uğratıldığı için kenar şeritleri keskin fotoğraftan hiç boyanmıyor, bulanık motor rengine düşüyor. Ayrıca bitir'deki tex=1024 ve eğik açılarda ss(.12,.55,c) kesimi yüzey dokusunu bulanıklaştırıyor.
   - Yer: `// kenardan içeride kalan bölge let M=H.ma;for(let t=0;t<5;t++){const N=new Uint8Array(262144);for(let y=1;y<511;y++)for(let x=1;x<511;x++){const i=y*512+x;N[i]=M[i]&M[i-1]&M[i+1]&M[i-512]&M[i+512]}M=N}`
   - Değişiklik: Erozyon döngüsü t<5 yerine t<1 veya t<2 yapılsın; fotoYansit'teki görüş açısı sönümlemesi ss(.12,.55,c) yerine ss(.05,.32,c) ile yan yüzeylere de keskin piksel taşısın ve yüksek kalite/detaylı doku için bitir varsayılan tex değeri 1024'ten 2048'e çıkarılsın.
6. **yerel3b.js** (öncelik 3): maskeOnar yalnızca ana bileşenin %3'ünden küçük kopuk parçaları temizliyor. Arka planda kalan ikinci flamingo gibi >%3 ama ana nesneden kopuk ikinci bir özne maskede bırakılıyor; bu da tekil nesne bekleyen 3B motorda arkası boş, havada asılı yırtık ek parça oluşturuyor.
   - Yer: `/*kopuk ve soluk artık*/const B=[];gez(i=>A[i]>40,L=>{let a=0,t=0;for(const i of L){a+=A[i];if(A[i]>100)t++}B.push({L,t,o:a/L.length})});B.sort((a,b)=>b.t-a.t);for(const b of B.slice(1))if(b.t<B[0].t*.03||b.o<165&&b.t<B[0].t*.3){for(const i of b.L){Y[i]=0;deg++}}`
   - Değişiklik: hazirla/maskeOnar fonksiyonuna tekil/sahne ayrımı eklenerek, tekil canlı veya nesne üretiminde ana bileşen B[0] ile teması olmayan ve B[0] sınır kutusundan belirgin ayrılmış ikincil büyük adalar (ör. ikinci kuş) silinsin; yalnızca B[0]'a çok yakın ince uzuv kalıntıları korunsun.
7. **app_foto.txt** (öncelik 2): AZAT'ın şehir/sahne için tek nesne seçilmesi şikayetinin ve pembe flamingo'da arka kuşun kırpılmadan havada asılı kalmasının kök nedenidir. Sahne fotoğraflarında bile arkaSil (U2-Net) çalışıp tek bina/tekne bırakıyor; çoklu nesnelerde ise ayriNesne listesi çıkmasına rağmen varsayılan seçim s:-1 (tümünü birleştir) kaldığı için iki kuş birden modele giriyor.
   - Yer: `const r=await arkaSil(b);if(no!==st.kesNo)return;const u=await new Promise(q=>r.c.toBlob(q,'image/png'));st.kesik=r.c;st.kesikU=URL.createObjectURL(u);st.fUyari=fotoUyari(r.c);const l=ayriNesne(r.c);st.ayri=l&&{l,r:l.map(e=>e.resim()),s:-1,tam:[r.c,st.kesikU]}`
   - Değişiklik: Sahne/manzara/şehir/liman aramalarında veya tür sahne seçiliyse arkaSil tek-nesne kırpmasını atlayıp fotoğrafın tamamını (veya yalnızca düz gökyüzünü) korusun. Tekil canlı/nesne modunda ayriNesne birden fazla parça bulursa st.ayri.s varsayılan olarak -1 yerine 0 (ana merkezi nesne) seçilsin ve st.kesik doğrudan o kırpılmış ana parçaya güncellensin.
8. **ara.js** (öncelik 1): 6 testin 5'inde (tarihi liman ve tekneler, çizgili aslan balığı, eski kırmızı traktör, parlak bakır semaver, çiçekli bonsai ağacı) arama tamamen boş döndü. Çünkü Vikipedi eşleşmesi yalnızca tam başlık veya başlangıç eşleşmesi arıyor; sıfatlı/çok kelimeli Türkçe aramalarda ana madde reddediliyor, en boş kalıyor ve Commons'ta sadece Türkçe cümleyle arama yapılıyor. Ayrıca pembe flamingo aramasında intitle:"Pink flamingo" sorgusu Pink Flamingos filmi karelerini getiriyor.
   - Yer: `const s=al(vk.value),bs=s.find(p=>sz(p.title)===sz(t))||s.find(p=>sz(p.title).startsWith(sz(t)))||null,q=vv.value?.search?.find(x=>sz(x.label||'')===sz(t)||sz(x.match?.text||'')===sz(t)); const Q=bs?.pageprops?.wikibase_item||q?.id,en=bs?.langlinks?.[0]?.['*']?.replace(/\s*\(.*\)$/, '')||'',is=[];`
   - Değişiklik: 1) Tam/başlangıç eşleşmesi bulunamazsa s içinden en iyi başlık/ortak kelime eşleşmesi veya sorgudaki sıfatlar atılarak (ör. son 2 kelime ve son kelimeyle) Vikipedi/Vikiveri alt araması yapılsın; Q bulunduğunda en boşsa Wikidata wbgetentities (sitelinks.enwiki ve labels.en) üzerinden İngilizce ad alınsın. 2) Commons com() çağrılarına aciAra'daki gibi geçici hata/429 için beklemeli yeniden deneme eklensin ve tüm sorgular boş dönerse kısaltılmış anahtar kelimeyle yedek arama yapılsın. 3) İlgisiz görsel filtresine film|movie|cinema|actor|actress|premiere|festival|dvd|cover|album|comic|cartoon|plush|toy|illustration|render eklenip extmetadata Categories/ImageDescription alanlarında film/afiş geçenler elensin.

---
Bu raporu Gemini yazdı (gemini-4-hydrogen, gemini-helium).