# 2. tur

| Nesne | Arama | Kırpma | Keskinlik | Şekil | Renk | Kemik | Hareket |
|---|---|---|---|---|---|---|---|
| karlı köy meydanı | 3 | 7 | 5 | 3 | 5 | 7 | 5 |
| yeşil peygamber devesi | 3 | 3 | 4 | 3 | 3 | 3 | 3 |
| boynuzlu dağ keçisi | 7 | 6 | 4 | 3 | 5 | 4 | 3 |
| mavi klasik bisiklet | 7 | 5 | 4 | 3 | 6 | 3 | 3 |
| cam kum saati | 7 | 3 | 4 | 3 | 4 | 7 | 6 |
| susamlı simit | 7 | 5 | 5 | 4 | 4 | 7 | 7 |

## karlı köy meydanı
Çeviride 'karlı' kelimesi düştüğü için tüm arama sonuçları yazsız değil kışsız ve ilgisiz. Kırpma sahneyi korumuş ancak 3B model katlanmış beyaz bir levha gibi duruyor; yan ve arka açılarda ciddi şekil ve doku bozulması var.
- **yuksek** Arama: 'karlı' ifadesi çeviride atılmış, sonuçlarda kar yok
- **yuksek** Arka yüz (180°): Bina geometrisi yerine delikli beyaz düz duvar var
- **yuksek** Yan açılar (90°, 270°): Model katlanmış çadır şeklinde, derinlik yapısı bozuk
- **orta** Arka alt (135°, 225°): Doku dikey çizgiler halinde uzamış

![](karlikoymeydani_yon.jpg)

## yeşil peygamber devesi
Yanlis ceviri nedeniyle deve surusu modellendi. Kirpma hatali, model birlesik ve bozuk, hareketler uyumsuz.
- **yuksek** Arama ve ceviri: Peygamber devesi yanlis cevrilmis, tum sonuclar ilgisiz
- **yuksek** Kirpma orta ve sag: Coklu nesne ve zemin artiklari kalmis, sag arka ayak kesik
- **yuksek** Model tum acilar: Arkadaki develer erimis ve ayaklar tabanda birbirine yapismis
- **yuksek** Kemik ve hareket: Iskelet yalnizca sagdaki devede, digerleri birlikte bozuluyor
- **orta** Doku ve renk: Yesil yerine sari tonlar ve arka kisimlarda bulaniklik

![](peygamberdevesi_yon.jpg)

## boynuzlu dağ keçisi
Arama ve kirpma yeterli olsa da secilen fotografin sol yani kesik. Modelde cift kafa, yirtik arka govde ve ciddi sekil bozuklugu var; kemik ve hareketler bu nedenle bozuluyor.
- **yuksek** on ve yan yuzler (0, 45, 270 derece): cift kafa ve dort boynuz olusmus, yuz erimis
- **yuksek** arka ve yan govde (90, 135, 180 derece): govde bos, yirtik ve ince katmanlar halinde
- **orta** kemik yerlesimi ve hareket kareleri: iskelet bozuk yapiyla uyumsuz, harekette parcalar kayiyor
- **dusuk** kirpma alt ve ust kenarlari: toynakta kaya kalintisi ve tuylerde pembe tasma var

![](dagkecisi_yon.jpg)

## mavi klasik bisiklet
Arama sonuçları uyumlu, ancak kırpmada teker içlerinde arka plan kalmış. Modelde sepet yok olmuş, tekerler ve gidon ciddi biçimde bozulmuş. Yalnız tek kök kemik var, teker dönmüyor ve motor titreşimi bisiklete uymuyor.
- **yuksek** 0-315° sepet ve gidon: Sepet kaybolmuş, gidon parçaları erimiş ve kopuk.
- **yuksek** 45-270° tekerlekler: Tekerler eğilmiş, yassılaşmış ve altları kesik.
- **orta** kırpma teker içi ve alt: Arka plan duvarı ve zemin kalmış.
- **yuksek** iskelet ve hareket: Teker kemiği yok; alakasız motor titreşimi eklenmiş.
- **orta** 180° arka yüz: Arka taraf koyu, bulanık ve dağınık.

![](mavibisiklet_yon.jpg)

## cam kum saati
Arama sonuçları genel olarak ilgili. Ancak kırpma şeffaf camı ve metal çerçeveyi kaybetmiş; 3B model her açıdan parçalanmış ve eksik durumda.
- **yuksek** Kırpma, üst ve yanlar: Üst kapak, metal çubuklar ve sol cam kenarı kesilmiş.
- **yuksek** Model 0°-315°, alt hazne: Alt cam hazne oluşmamış; ince şeritlere dönüşmüş.
- **yuksek** Model tüm açılar, üst hazne: Üst kısım yarım, delik ve kağıt gibi ince.
- **orta** Yakın çekim, doku: Doku bulanık, kenarlar tırtıklı.

![](camkumsaati_yon.jpg)

## susamlı simit
Arama başarılı fakat kırpma orta boşluğu temizleyememiş. Ön açı düzgün olsa da arka açılarda şekil erimesi ve ciddi renk bozulması var.
- **orta** Orta boşluk: Kırpmada kağıt artığı kalmış.
- **yuksek** 180-270 derece arası: Simitler arası erimiş dikey köprüler var.
- **yuksek** 135-270 derece arka yüz: Doku bulanık ve beyaz-mor renk lekeleri var.

![](susamlisimit_yon.jpg)

## Koddan bulduğu nedenler
Ana puan kirilmasi 3 kok nedene dayaniyor: (1) ara.js sozcuk/baslik eslesmesi yuzunden 'karlı' dusuyor ve 'peygamber devesi' deveye donuyor (arama 3). (2) yerel3b.js maskeOnar + u2netp + nokta.js disSil/zeminSil/hacimKur zinciri delikleri kapatip (simit kopruleri, teker ici duvar) ince ve seffaf parcalari kesiyor (bisiklet, kumsaati). (3) nokta.js renkSor R=4 sicramasi, DR/G/TN asiri carpanlari ve r.nokta hayalet denetiminin atlanmasi bulaniklik, beyaz-mor lekeler ve cift kafa uretiyor. Eksik dosyalar nedeniyle tahmin olan noktalar: sozluk.js icerigi, ayriNesne algoritmasi, Motor2.java agirlik/mimari siniri (sahnenin cadir gibi katlanmasi ve cift kafa uretimi) ile mavibisiklet'e alakasiz motor titresimi/teker kemigi eksikligine yol acan animasyon/rig dosyasi (yerel3b.js YONLU/yerBul ikiteker icin yalniz {on:u} donduruyor; titresim muhtemelen hareket/rig tarafinda). Ayrica dagkecisi'ndeki pembe tasma icin yerel3b.js fotoYansit'teki AK&&AK.son>.55?2 kenar asindirmasini 4'e cikarmak ve dogrult.js kulak sezgiselinin cift kafayi kulak sanmasini engellemek ek iyilestirme saglar. Bu turda hicbir kategori AZAT esigi olan 8'e ulasmadi.

1. **app_foto.txt** (öncelik 8): sahneMi(ad) yakalayamadigi coklu nesne/sehir aramalarinda if(l&&ad)await ayriSec(0) otomatik olarak tek bileseni secip kalan her seyi siliyor (AZAT'in 'sehir icin sadece bir nesne seciyor' sikayeti). Ayrica fotoUyari kesik kenari yalniz secimden sonra gosteriyor; aramaSirala kesik fotograflari (dagkecisi sol yani kesik) elemedigi icin govde yirtik uretiliyor.
   - Yer: `const l=r.sahne?null:ayriNesne(r.c);st.ayri=l&&{l,r:l.map(e=>e.resim()),s:-1,tam:[r.c,st.kesikU]};/*aramayla gelen fotoğrafta aranan tek nesnedir: arkadaki eşi modele karışmasın*/if(l&&ad)await ayriSec(0) ve fotoYansit kenar asindirma t<(AK&&AK.son>.55?2:AK?3:5) (yerel3b.js'te ayri dosya notu: app_f`
   - Değişiklik: if(l&&ad)await ayriSec(0) otomatik secimini yalniz arama sonucu canli/tekil nesne ise ve 2. bilesen 1. bilesenin %35'inden kucukse calistir; buyuk coklu bolge varsa kullaniciya sor/tumunu koru. yerel3b.js aramaSirala asamasinda kenara dayanan nesneleri puan kirarak asagi it ve sahneMi kapsamini genislet.
2. **nokta.js** (öncelik 7): renkSor W<.02 olunca R=1'den dogrudan R=4'e atlayip dev bir izotropik Gauss (8.8*h yaricapli) bulaniklik uyguluyor; tum modellerde keskinlik 4-5 seviyesinde kaliyor ve bosluk karsisi renkler arka yuze bulasiyor. gorunusler'de +-42 dereceden daha dik alt/ust gorus yok ve (k-.2)**12 asiri keskin oldugu icin arka alt (135-225 derece) bolgelerde doku dikey cizgi gibi uzuyor.
   - Yer: `renkSor: for(let R=0;R<=5&&W<.02;R+=R<2?1:3){W=r=g=m=0;const yk=R<2,s2=1/(2*(h*2.2*R)**2||1); ve goruntuRenk: Math.abs(d-g.Z[p]/17000)>.035 ... const s=(k-.2)**12*w`
   - Değişiklik: renkSor icinde R'yi 0,1,2,3,4 diye kademeli artir, R=2'de de elips kovaryansini (K) kullan ve izotropik yaricapi 2.2*R yerine 1.1*R yap. gorunusler dizisine alt/ust acilar (+-75 derece) ekle, derinlik toleransini .035 yerine .022 yap ve agirlik ussunu 12 yerine 6 kullan.
3. **yerel3b.js** (öncelik 6): Gorunmeyen arka yuzde DR carpaninin exp(+-1.6)=0.2x..4.95x araliginda yayilmasi, G[k]'nin 2.8x parlaklik pompalamasi ve TN[k]'nin kanal basina 1.55x ton degistirmesi arka yuzde ciddi beyaz-mor lekelere (susamlisimit) ve patlamis beyaz duz duvara (karlikoymeydani) yol aciyor.
   - Yer: `DR[i]=Math.exp(Math.max(-1.6,Math.min(1.6,X[i]))) ... G[k]=KB[k].length>25?Math.max(1,Math.min(2.8,Ls*.84/(med(KB[k])||1))):0 ... TN[k]=Ru[k].map((l,e)=>Math.max(.65,Math.min(1.55,g[e]/(med(l)||1)))**.85`
   - Değişiklik: DR sinirini [-1.6, 1.6] yerine [-0.65, 0.65] (yaklasik 0.52x-1.9x) yap. G[k] ust sinirini 2.8 yerine 1.45'e indir ve parlak/karli sahnede Ls>180 iken G[k]'yi 1.15 ile kis. TN[k] kanal tonlamasini [0.85, 1.18] ve ussunu .85 yerine .4 ile sinirlayarak mor/pembe renk kaymasini engelle.
4. **yerel3b.js** (öncelik 5): Yeni motor (r.nokta=1) kullanildiginda if(r.nokta); satiri hayalet/cift yuz denetimini ve yumusatmasini tamamen devre disi birakiyor; dagkecisi'ndeki cift kafa/dort boynuz yuz erimesine karsi hicbir bastirma calismiyor. Ayrica sahne fotograflari kare1024 ile siyah cerceveli kareye konup tur:'tas' ve adim=10 ile nesne motoruna verildiginden karlikoymeydani katlanmis cadir ve beyaz duz duvar oluyor (tahmin: ModelMotor2 nesne odakli oldugundan arka/yan derinligi uyduruyor).
   - Yer: `if(r.nokta);else if(portre){yr.hayalet=2;yr.GW.fill(0)}else if(V.length>60){... if(don>20&&q[0]<.2){yr.hayalet=1;`
   - Değişiklik: if(r.nokta); kisayolunu kaldirip bas korelasyon denetimi ve yr.hayalet yumusatmasini nokta bulutu modellerinde de calistir; nokta modunda cift yuz/boynuz belirtisi icin kafa bolgesinde GW ve LI aktarimini kis. sahne modunda kare1024 siyah dolgusuz veya kullaniciya 'sahne yalniz onden kabartma uretir' uyarisi/2.5D duzlem secenegi ekle; ikiteker ve karma nesnelerde adim=10 yerine daha yuksek adim dene.
5. **nokta.js** (öncelik 4): r=3 genisletme 6 gozluk bosluklari kapatip disari taşirmayi engelliyor; susamlisimit 180-270 derecedeki erimis dikey kopruler ve dolmus delikler buradan kaynaklaniyor. esik=.55 ince ve dusuk opaklikli parcalari (camkumsaati haznesi, mavibisiklet sepet/gidon, dagkecisi arka govde) yuzey disinda birakip delik/yirtik olusturuyor.
   - Yer: `hacimKur: const esik=.55,kb=new Uint8Array(D.length);for(let i=0;i<D.length;i++)kb[i]=D[i]>=esik?1:0;const kom=[1,-1,M,-M,MM,-MM],r=3;`
   - Değişiklik: r degerini 3'ten 1'e dusur (yalniz canli icin en fazla 2). esik=.55 yerine nesne ve ikiteker icin .32-.38 kullan (veya D'nin dusuk yogunluklu ama bagli parcalarini koruyan uyarlamali esik). inceTamamla'yi motor.js'te nokta bulutu modunda (KY[0].uc?.V) tamamen kapatmak yerine yalniz maske guvenilirken ince cubuk/gidon icin calistir.
6. **nokta.js** (öncelik 3): zeminSil yorumunda 'buyuk kismi siliniyorsa zemin degildir' yaziyor ama kodda hicbir geri alma kontrolu yok; ustunde govde olmayan teker alt kenari (mavibisiklet) dogrudan kesiliyor. disSil ise %9'a kadar noktayi kosulsuz siliyor; bozuk/eksik 2B maskede camkumsaati alt haznesi ve bisiklet sepeti gibi gercek 3B parcalar yok ediliyor.
   - Yer: `zeminSil: if(z<.14&&U[g(i)]<.22){S.op[i]=0;n++} ve disSil: if(n>.09)return-n;for(const i of L)S.op[i]=0;`
   - Değişiklik: zeminSil icinde S.op'i dogrudan sifirlama; once adaylari topla, oran .06'yi asarsa hic silme ve ikiteker icin yalniz z<.06 olan duz/izole parcalari hedefle. disSil'de pay'i .06'ya cikar, geri alma esigini .09 yerine .03 yap ve motor.js'te maskesi yarim veya seffaf nesnelerde disSil'i gevset/atla.
7. **yerel3b.js** (öncelik 2): maskeOnar cevresinin %62'si dolu olan yari saydam bolgeleri zorla opak (255) yapiyor; susamlisimit orta boslugundaki kagit artigi ve mavibisiklet teker ici duvar/zemin boylece geri dolduruluyor. arkaSil'deki (v-.25)/.5 sert kesimi de camkumsaati gibi seffaf cam ve ince metal cubuklari kesip atiyor.
   - Yer: `gez(i=>A[i]<205,L=>{if(L.length<W*H*.0015)return;const ic=L.filter(i=>A[i]>14);... if(L.length>W*H*.0015&&d>(d+b)*.62)for(const i of L){Y[i]=255;deg++}} ve arkaSil icinde v=Math.max(0,Math.min(1,(v-.25)/.5));mk.data[i*4+3]=v*255`
   - Değişiklik: maskeOnar icindeki opak doldurmayi yalniz kucuk ic catlak/parlama ile sinirla (L.length<W*H*.008 ve ortalama alfa>90) ve bolgenin rengi dis arka plan/kenar rengine yakinsa Y[i]=255 yerine Y[i]=0 yap. arkaSil'de alt esigi .25 yerine .12'ye cek ve kenar gradyani yuksek ama alfa dusuk (seffaf/ince) pikselleri koru.
8. **ara.js** (öncelik 1): Tek kelimelik kok eslesmesi (ayni) 'yeşil peygamber devesi' icin 'Deve' sayfasini bs seciyor ve birlesik ad aramasini atliyor (tum sonuclar deve). 'karlı köy meydanı' gibi sorgularda ise k.p.filter(p=>p.en&&p.t) sozlukte olmayan 'karlı' sifatini sessizce atip C.tam=true yaparak Wikipedia cevirisini de engelliyor.
   - Yer: `const s=al(vk.value),bs=s.find(p=>sz(p.title)===sz(t))||s.find(p=>ayni(p.title,t))||null ... C.p=[...k.p.filter(p=>p.en&&p.t),{t:x,en:e}];C.tam=true;break`
   - Değişiklik: ayni() ile tek kelimelik kismi bs eslesmesini kaldir; bs yalniz tam baslik veya tum anlamli kelimelerin eslesmesiyle secilsin. Birlesik ad aramasini bs kontrolunden once calistir, normalized ve cok adimli redirect coz, RegExp karakterlerini kacisla. C.p olustururken p.en bos olan parcalari silme ve C.tam degerini yalniz k.p.every(p=>!p.t||p.en) ise true yap ki 'karlı' sonraki dongude cevrilsin.

---
Bu raporu Gemini yazdı (gemini-4-hydrogen, gemini-helium).