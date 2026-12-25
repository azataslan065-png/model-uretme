// Oyunda her cansız nesnenin kendi denemesi: nesnenin adı ve türünden hangi kullanım sınanacak
const sd=a=>a.toLocaleLowerCase('tr').replace(/[ıçğöşüâî]/g,c=>'icgosuai'['ıçğöşüâî'.indexOf(c)]);
const S=[
 ['satranc',/satranç takımı/],
 ['zar',/\bzar\b/],['basket',/basketbol potası|\bpota\b/],["dart",/dart tahtası/],
 ['incele',/heykel|büst|iskelet|örtülü araba|oturan kedi|pelüş|ayıcık|oyuncak|matruşka|bebek|kar küresi|langırt|satranç|ringi/],
 ['savur',/beyzbol sopası|tenis raketi|raket\b/],['kalkan',/kalkan/],
 ['ayak',/ayakkabı|\bbot\b|\bbotu\b|çizme|paten|terlik|sandalet/],
 ['giy',/\btaç\b|tacı\b|miğfer|şapka|\bbere\b|\bkask|gözlük|maske|kulaklık|kulaklıklı|dürbünlü/],
 ['top',/\btopu\b|futbol topu|\bküre\b|misket|^top$/],
 ['yay',/^(?!.*(çalar|gerilim)).*\b(yay|arbalet)\b/],
 ['savur',/kılıç|kılıcı|\bmeç\b|katana|hançer|bıçak|balta|çekiç|çekici|balyoz|gürz|mızrak|testere|sopa|anahtarı|kürek|kazma|tırpan|\basa\b/],
 ['calgi',/gitar|keman|piyano|davul|bateri|banjo|ukulele|\barp\b|trompet|saksofon|flüt|klarnet|çello/],
 ['tekerli',/el arabası|top arabası|takım arabası|kahve arabası|tekerlekli|bavul|kaykay|ofis koltuğu|süpürge|kaykay|çim biçme/],
 ['yanma',/şömine(?! saati)|\bsoba|\bocak\b|ocağı|taş fırın|mangal|mum\b/],
 ['isik',/lamba|avize|fener|abajur|\bışık|projektör|trafik/],
 ['saat',/saat/],['telefon',/telefon(?!.*kulübe)|megafon/],
 ['ses',/gramofon|radyo|teyp|kasetçalar|hoparlör|mikrofon/],
 ['ekran',/televizyon(?!.*(dolab|ünite))|monitör|bilgisayar|konsolu|yazar kasa|tablet/],
 ['bakma',/kamera|fotoğraf makinesi|film makinesi|dürbün|mikroskop|büyüteç|teleskop/],
 ['puskur',/söndürücü|musluğu|çeşme|hortum/],
 ['kap',/bardak|vazo|kova|şişe|çaydanlık|kupa|\bfincan|demliği|iksir|bidon|kadeh|sürahi|tencere|çay takımı|fıçı/],
 ['mobilya',/yata|karyola|koltu|kanepe|sandalye|masa|sehpa|tabure|sırası|\bbank|berjer|şezlong|taht\b|tahtı\b|raf\b|kitaplık|merdiven|kütüğü|palet|minder|halı/]
].map(([k,r])=>[k,new RegExp(sd(r.source))]);const E=(r,a)=>new RegExp(sd(r.source)).test(a);
export function denemeBul(m,tur){const a=sd(m);if(tur==='yemek')return'yemek';if(tur==='bitki')return'bitki';if(tur==='yapi')return E(/çeşme/,a)?'puskur':E(/lamba/,a)?'isik':E(/taş fırın/,a)?'yanma':E(/otomat|pompa|bariyer|pano|kuyu/,a)?'incele':'gez';if(tur==='kapili')return E(/kapı|kapısı|kepeng|kepenk|pencere|dolab|dolap|büfe|gardırop|vitrin|şifonyer|kitaplık/,a)?'gez':'incele';if(tur==='tas')return E(/ocak/,a)?'yanma':E(/kütü|kaya/,a)?'mobilya':'gez';for(const[k,r]of S)if(r.test(a))return k;return'incele'}
export const sesBul=m=>{const a=m.toLocaleLowerCase('tr');return/davul|bateri/.test(a)?'vurma':/piyano/.test(a)?'tus':/trompet|saksofon|flüt|klarnet/.test(a)?'nefes':'tel'};
export const giyBul=m=>{const a=m.toLocaleLowerCase('tr');return/gözlük/.test(a)?'goz':/maske/.test(a)?'yuz':/miğfer|kulak/.test(a)?'bas':'ust'};
// Elde tutulan nesnede sap hangi uçta: en uzun eksen boyunca kesit genişliğine bakılır
export function sapBul(kose,m){const a=m.toLocaleLowerCase('tr'),mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];for(let i=0;i<kose.length;i+=3)for(let j=0;j<3;j++){mn[j]=Math.min(mn[j],kose[i+j]);mx[j]=Math.max(mx[j],kose[i+j])}const b=mx.map((v,j)=>v-mn[j]),e=b.indexOf(Math.max(...b)),n=12,A=Array.from({length:n},()=>[1e9,1e9,1e9,-1e9,-1e9,-1e9]);for(let i=0;i<kose.length;i+=3){const d=A[Math.min(n-1,Math.floor((kose[i+e]-mn[e])/b[e]*n))];for(let j=0;j<3;j++){d[j]=Math.min(d[j],kose[i+j]);d[3+j]=Math.max(d[3+j],kose[i+j])}}const w=A.map(d=>{let s=0;for(let j=0;j<3;j++)if(j!==e)s=Math.max(s,d[3+j]-d[j]);return s}),k=w.indexOf(Math.max(...w)),kilic=/kılı|katana|meç|hançer|bıçak|testere/.test(a);return{eksen:e,uc:(k<n/2)===kilic?-1:1}}
