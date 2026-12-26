// Fotoğraftan gelen modelin gerçek boyu: motor nesneyi hep ~1 birimlik kutuya koyar (araba 1 m, kedi 1 m çıkıyordu).
// Tanınan ada göre gerçek ölçüye getirilir. y: yükseklik, u: en uzun kenar (metre). Hazır modellerin ölçüleriyle uyumlu.
const T={
 'insan':'y1.75','futbolcu':'y1.82','arazi aracı':'u4.6','asker':'y1.78','insansı robot':'y1.8','oyuncak bebek':'y.4','aksiyon figürü':'y1.78','heykel (insan)':'y1.8',
 'tyrannosaurus':'u12','velociraptor':'u2','kanguru':'y1.5','uzun boyunlu dinozor':'u22','triceratops':'u8','stegosaurus':'u9',
 'köpek':'u1','kurt':'u1.4','tilki':'u.9','kedi':'u.6','aslan':'u2.3','kaplan':'u2.6','leopar':'u2','at':'u2.4','eşek':'u1.8',
 'zebra':'u2.3','zürafa':'y5','inek':'u2.4','koyun':'u1.3','keçi':'u1.3','geyik':'u2','deve':'u3','fil':'u5.5','gergedan':'u3.6',
 'su aygırı':'u4','ayı':'u2','panda':'u1.6','tavşan':'u.4','fare':'u.18','sincap':'u.4','maymun':'y.6','goril':'y1.6',
 'kertenkele':'u.3','timsah':'u4','kaplumbağa':'u.5','kurbağa':'u.1',
 'kuş':'u.25','kartal':'y.9','baykuş':'y.5','papağan':'y.6','tavuk':'y.5','ördek':'y.5','kaz':'y.8','penguen':'y.9','devekuşu':'y2.4',
 'flamingo':'y1.3','güvercin':'y.3','balık':'u.35','köpek balığı':'u4','yunus':'u2.6','balina':'u15','yılan':'u1.5','solucan':'u.15',
 'örümcek':'u.08','akrep':'u.15','yengeç':'u.25','böcek':'u.04','karınca':'u.012','kelebek':'u.08','arı':'u.02',
 'araba':'u4.5','spor araba':'u4.5','klasik araba':'u4.3','cip':'u4.6','minibüs':'u5','kamyonet':'u5.3','kamyon':'u9','otobüs':'u12',
 'itfaiye aracı':'u10','ambulans':'u6','traktör':'u4.2','oyuncak araba':'u.2','motosiklet':'u2.1','bisiklet':'u1.75','skuter':'u1.8',
 'uçak':'u38','savaş uçağı':'u17','helikopter':'u12','drone':'u.4','gemi':'u60','tekne':'u6','tren':'u25','tramvay':'u30',
 'tank':'u7','ekskavatör':'u9','dolap':'y2','çekmeceli dolap':'y1.1','buzdolabı':'y1.8','çamaşır makinesi':'y.85','fırın':'y.85',
 'mikrodalga':'u.5','kasa':'y1','sandık':'u.9','kutu':'u.4','kapı':'y2.05','valiz':'y.7','laptop':'u.35',
 'ev':'y8','bina':'y30','kale':'y20','cami':'y30','köprü':'u60','kule':'y30','yel değirmeni':'y15',
 'ağaç':'y8','çiçek':'y.4','saksı bitkisi':'y.5','kaktüs':'y.8','mantar':'y.12',
 'ayakkabı':'u.29','çizme':'y.4','çanta':'y.35','sırt çantası':'y.45','şapka':'u.3','kask':'u.3','gözlük':'u.14','saat':'u.3',
 'sandalye':'y.9','koltuk':'y1','masa':'y.75','yatak':'u2.1','lamba':'y.5','vazo':'y.35','fincan':'y.09','çaydanlık':'y.22',
 'şişe':'y.3','tabak':'u.27','tencere':'y.2','bıçak':'u.3','kılıç':'u1','silah':'u.9','çekiç':'u.33','matkap':'u.3','gitar':'u1',
 'piyano':'y1.3','keman':'u.6','davul':'y.6','gramofon':'y.6','radyo':'u.35','telefon':'u.15','televizyon':'u1.2','kamera':'u.15',
 'klavye':'u.45','kulaklık':'y.2','top':'u.22','oyuncak ayı':'y.35','kitap':'u.25','kupa':'y.35','yüzük':'u.025','taç':'u.2',
 'fıçı':'y1','kova':'y.3','şemsiye':'u1','bebek arabası':'y1.05','çizgi film karakteri':'y1.2',
 'meyve':'u.08','elma':'u.08','muz':'u.2','hamburger':'u.12','pizza':'u.33','pasta':'u.25','ekmek':'u.3',
 'taş':'u.5','kafatası':'u.2','heykel':'y2'};
// ad tanınmadıysa (düşük güven) türün ortalaması
T['deniz aslanı']='u2';T['leylek']='y1';
const TU={insan:'y1.75',araba:'u4.5',ikiteker:'u2',ucak:'u20',heli:'u12',gemi:'u20',tren:'u25',tank:'u7',dort:'u1.6',dino:'u5',kus:'u.4',balik:'u.5',yilan:'u1.5',orumcek:'u.1',bocek:'u.05',kapili:'y1.2'};
// verilen ölçüye getiren çarpan (b: kutunun [en, boy, derinlik] metre); bilinmeyen adda 0
export function gercekCarpan(ad,b,tur){const s=T[ad||'']||TU[tur||''];if(!s||!b?.every(v=>v>1e-6))return 0;const m=+s.slice(1),o=s[0]==='y'?b[1]:Math.max(...b);/*taşıt, gerçek en yüksek boyunu aşamaz: kısa ya da çapraz kurulan kamyon 5 m yüksekliğe çıkıyordu*/const tv={kamyon:3.6,'otobüs':3.4,'kamyonet':2.3,araba:1.8}[ad||''];return Math.min(m/o,tv?tv/b[1]:1/0)}
export const olcuBilinir=(ad,tur)=>!!(T[ad||'']||TU[tur||'']);
