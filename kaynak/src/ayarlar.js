// Uygulama içindeki kapsamlı ayarlar ekranı
import * as A from './ayar.js';
const S=A.satir,yz=v=>'%'+Math.round(v*100),svg=d=>`<svg viewBox="0 0 24 24">${d}</svg>`;
const B_={mb:b=>b>1073741824?(b/1073741824).toFixed(1).replace('.',',')+' GB':b>1048576?Math.round(b/1048576)+' MB':Math.max(1,Math.round(b/1024))+' KB'};
export const BIC={yazi:yz,hassas:yz,hiz:yz};
export function kur({FMT,surum,depo,yap,lisans}){
 const GR=[
  ['gorunum','Görünüm',()=>`${{koyu:'Karanlık',acik:'Açık',sistem:'Sistem'}[A.al('tema')]}, yazı ${yz(A.al('yazi'))}`,'<circle cx="12" cy="12" r="4"/><path d="M12 3v2m0 14v2M3 12h2m14 0h2M5.600 5.600l1.400 1.400m10 10l1.400 1.400m0-12.800L17 7M7 17l-1.400 1.400"/>',()=>
   S.sec('tema','Tema',{koyu:'Karanlık',acik:'Açık',sistem:'Sistem'},'Sistem, telefonun gece ve gündüz ayarına uyar')
   +S.kay('yazi','Yazı boyutu',.85,1.35,.05,yz)
   +S.ac('solak','Solak düzen','Düğmeler sola, gezinme çubuğu sağa geçer')
   +S.ac('sakin','Hareketi azalt','Geçişler ve yanıp sönmeler kapanır')
   +S.ac('titre','Titreşim','Dokunuşlarda kısa titreşim')],
  ['grafik','Grafik ve başarım',()=>`${{oto:'Otomatik',dusuk:'Hızlı',orta:'Dengeli',yuksek:'Yüksek'}[A.al('grafik')]}${A.al('fps')?', '+A.al('fps')+' kare':''}`,'<rect x="3" y="4.500" width="18" height="12" rx="2"/><path d="M8.500 20h7M12 16.500V20"/>',()=>
   S.sec('grafik','Kalite',{oto:'Otomatik',dusuk:'Hızlı',orta:'Dengeli',yuksek:'Yüksek'},'Otomatik, telefon yavaşlarsa ayrıntıyı kendiliğinden düşürür')
   +S.ac('golge','Gölgeler','Modelin zemine ve kendine düşen gölgesi')
   +S.sec('fps','Kare hızı sınırı',{0:'Sınırsız',60:'60',30:'30'},'30 kare pili daha az harcar')
   +S.ac('fpsg','Kare hızını göster','Sol üstte küçük sayaç')],
  ['sahne','Model görünümü',()=>[A.al('don')?'dönerek açılır':'',A.al('izgara')?'ızgara açık':''].filter(Boolean).join(', ')||'Sabit','<path d="M12 3l8 4.500v9L12 21l-8-4.500v-9zM12 12l8-4.500M12 12v9M12 12L4 7.500"/>',()=>
   S.ac('don','Yeni model dönerek açılsın','Ürettiğin model kendi çevresinde yavaşça döner')
   +S.ac('izgara','Ölçü ızgarası','Zeminde yarım metrelik kareler')],
  ['uretim','Üretim',()=>`${{low:'Düşük',medium:'Orta',high:'Yüksek'}[A.al('kalite')]||'Yüksek'} poligon`,'<path d="M4 20l9.500-9.500M14 4l1.200 2.800L18 8l-2.800 1.200L14 12l-1.200-2.800L10 8l2.800-1.200zM19 13l.8 1.700 1.700.8-1.700.8L19 18l-.8-1.700-1.700-.8 1.700-.8z"/>',()=>
   S.sec('kalite','Üçgen sayısı',{low:'Düşük',medium:'Orta',high:'Yüksek'},'Oyunda çok sayıda kullanacaksan düşük ya da orta seç')
   +S.sec('fkal','Fotoğraftan üretim',{hizli:'Hızlı',yuksek:'Yüksek kalite'},'Yüksek kalite yalnız uygulamada ve güçlü telefonda çalışır')
   +S.ac('sonac','Son modeli aç','Uygulama açılınca en son çalıştığın model gelir')],
  ['gezinti','Şehirde gezinti',()=>`hassasiyet ${yz(A.al('hassas'))}`,'<path d="M12 21s6.500-6.200 6.500-11A6.500 6.500 0 0 0 5.500 10c0 4.800 6.500 11 6.500 11z"/><circle cx="12" cy="10" r="2.400"/>',()=>
   S.kay('hassas','Bakış hassasiyeti',.4,2,.1,yz)
   +S.ac('ters','Dikey bakışı ters çevir')
   +S.kay('hiz','Yürüme ve uçma hızı',.6,2,.1,yz)
   +S.ac('sallan','Yürürken kamera sallantısı')
   +S.liste('saat','Günün saati',{oto:'Fotoğraftaki gibi',gun:'Gündüz',aksam:'Akşam',gece:'Gece'})
   +S.ac('bulan','Hareket bulanıklığı')+S.ac('parla','Işık parlaması')+S.ac('sis','Hava pusu','Uzaktaki yapılar havayla solar')],
  ['aktar','Dışa aktarma',()=>FMT[A.al('disa')]?.[0]||'','<path d="M12 4v11m0 0l-4-4m4 4l4-4M5 19.500h14"/>',()=>
   S.liste('disa','Varsayılan biçim',Object.fromEntries(Object.entries(FMT).map(([k,[a]])=>[k,a])),'Aktar bölümü bu biçimle açılır')
   +S.sec('dfps','Hareketlerin kare hızı',{0:'Asıl',24:'24',30:'30',60:'60'})
   +S.ac('dskin','Hareketle birlikte model de insin','Kapalıysa yalnız iskelet ve hareket iner')],
  ['acilis','Açılış ekranı',()=>A.al('video')?'Videolu':'Videosuz','<rect x="3" y="5" width="18" height="14" rx="2.500"/><path d="M10 9.500l5 2.500-5 2.500z"/>',()=>
   S.ac('video','Açılış videosu')+S.ac('vses','Video sesi','Tarayıcı ilk dokunuştan önce sese izin vermeyebilir; uygulamada çalar')],
  ['depo','Depolama ve yedek',()=>'','<path d="M4 7c0-1.700 3.600-3 8-3s8 1.300 8 3-3.600 3-8 3-8-1.300-8-3zM4 7v10c0 1.700 3.600 3 8 3s8-1.300 8-3V7M4 12c0 1.700 3.600 3 8 3s8-1.300 8-3"/>',()=>
   S.bilgi('Kayıtlı model','…','ayn')+S.bilgi('Kullanılan alan','…','aya')
   +S.dug('yedek','Yedek al','Bütün modellerin ve ayarların tek dosyada iner')
   +`<label class="ays"><span><b>Yedekten geri yükle</b><small>Var olan modeller silinmez, yedektekiler eklenir</small></span><em>Dosya seç</em><input type="file" id="ayy" accept=".modelyedek,application/json,application/octet-stream" hidden></label>`
   +S.dug('onbellek','İndirilen dosyaları temizle','Hazır model ve doku önbelleği; gerektiğinde yeniden iner')
   +S.dug('hepsil','Bütün modelleri sil','Geri alınamaz','','tehlike')],
  ['hakkinda','Hakkında',()=>'Sürüm '+surum,'<circle cx="12" cy="12" r="8.500"/><path d="M12 11v5.500M12 7.700v.1"/>',()=>
   S.bilgi('Sürüm',surum)+S.bilgi('Oyun motoru','Godot 4.8')+S.bilgi('Görüntü',yap.ekran())
   +`<details><summary><span>Kaynaklar ve lisanslar</span></summary><p class="not" style="margin:0 0 14px">${lisans}</p></details>`
   +S.dug('sifirla','Ayarları sıfırla','Modellerin silinmez','','tehlike')]];
 let e=null,sy=null,once=null;const genis=()=>innerWidth>=760;
 const ort=()=>{const a=e.querySelector('.ayl');a.innerHTML=GR.map(([k,ad,oz,ik])=>`<button data-g="${k}" aria-current="${sy===k}">${svg(ik)}<span><b>${ad}</b><small>${oz()}</small></span></button>`).join('');a.querySelectorAll('button').forEach(b=>b.onclick=()=>git(b.dataset.g))};
 const alan=async()=>{const n=e?.querySelector('#ayn');if(!n)return;const d=await depo.durum();if(!n.isConnected)return;n.textContent=d.n;e.querySelector('#aya').textContent=B_.mb(d.b||0)};
 function git(k,geri){sy=k;e.classList.toggle('ic',!!k);const g=GR.find(q=>q[0]===k);e.querySelector('h1').textContent=g&&!genis()?g[1]:'Ayarlar';ort();const c=e.querySelector('.ayc');c.scrollTop=0;c.innerHTML=g?`${genis()?`<h2>${g[1]}</h2>`:''}${g[4]()}`:'';if(!g)return;
  A.bagla(c,BIC,()=>ort());c.querySelectorAll('[data-is]').forEach(b=>b.onclick=()=>is(b));const y=c.querySelector('#ayy');if(y)y.onchange=async()=>{if(!y.files[0])return;await depo.geri(y.files[0]);alan()};if(k==='depo')alan();if(!geri&&!genis())e.querySelector('header button').focus({preventScroll:true})}
 const onay=(b,t)=>{if(b.dataset.on){delete b.dataset.on;return true}b.dataset.on=1;const m=b.querySelector('em'),o=m.textContent;m.textContent=t;setTimeout(()=>{if(b.isConnected){delete b.dataset.on;m.textContent=o}},3500);return false};
 async function is(b){const i=b.dataset.is;if(b.dataset.mes)return;if(i==='sifirla'){if(!onay(b,'Emin misin?'))return;A.sifirla();git(sy);yap.tost('Ayarlar ilk hâline döndü');return}
  if(i==='hepsil'&&!onay(b,'Emin misin?'))return;b.dataset.mes=1;const m=b.querySelector('em');m.textContent='Bekle';try{await depo[i]()}catch(h){console.warn(h);yap.tost(h?.kul||'İşlem tamamlanamadı. Yeniden dene.')}delete b.dataset.mes;m.textContent='';alan()}
 function kapat(){if(!e)return;const x=e;e=null;x.classList.add('git');setTimeout(()=>x.remove(),200);removeEventListener('keydown',tus);if(history.state?.ayar)history.back();once?.focus?.({preventScroll:true});yap.kapandi()}
 const geri=()=>{if(sy&&!genis()){const k=sy;git(null,1);e.querySelector(`[data-g=${k}]`)?.focus({preventScroll:true})}else kapat()},tus=v=>{if(v.key==='Escape')geri()};
 addEventListener('popstate',()=>{if(!e||history.state?.ayar)return;if(sy&&!genis()){history.pushState({ayar:1},'');git(null,1)}else kapat()});
 return{ac(k){if(e)return;once=document.activeElement;e=document.createElement('div');e.className='aye';e.setAttribute('role','dialog');e.setAttribute('aria-label','Ayarlar');e.innerHTML=`<header><button aria-label="Geri">${svg('<path d="M15 5l-7 7 7 7"/>')}</button><h1>Ayarlar</h1></header><div class="ayg"><nav class="ayl" aria-label="Ayar bölümleri"></nav><div class="ayc"></div></div>`;document.body.append(e);e.querySelector('header button').onclick=geri;addEventListener('keydown',tus);history.pushState({ayar:1},'');git(k||(genis()?GR[0][0]:null))},kapat,acikMi:()=>!!e}}
