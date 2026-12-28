// Açılış: tanıtım videosu, kapak, "başlamak için dokunun", sol altta kısa ayarlar
import * as A from './ayar.js';
const $=s=>document.querySelector(s),E=$('#acilis'),V=E.querySelector('video'),I=E.querySelector('.kis'),sinama=navigator.webdriver&&!window.__acilis;
let as='video',hazir=0,hataY='',t0=performance.now(),bitti;const acildi=new Promise(r=>bitti=r);
const temaUy=()=>{const t=A.al('tema'),k=t==='sistem'?(matchMedia('(prefers-color-scheme:light)').matches?'acik':'koyu'):t;document.documentElement.dataset.tema=k};
document.documentElement.classList.toggle('sakin',!!A.al('sakin'));temaUy();
const yaz=()=>{const y=E.querySelector('.kpy');y.textContent=hataY||(hazir?'Başlamak için dokunun':'Hazırlanıyor');y.classList.toggle('yan',!!hazir&&!hataY);E.setAttribute('aria-label',y.textContent)};
function kapak(){if(as!=='video')return;as='kapak';E.classList.add('kpk');V.pause();setTimeout(()=>{V.removeAttribute('src');V.querySelectorAll('source').forEach(s=>s.remove());try{V.load()}catch{}V.remove()},900);yaz()}
function basla(ayarla){if(as!=='kapak'||!hazir||hataY)return;as='bitti';A.titret(12);E.classList.add('git');setTimeout(()=>E.remove(),620);bitti(ayarla||'')}
function oynat(){/*video her girişte çıkar: kapatma ayarı ve atlama yok*/if(sinama){as='video';kapak();return}
 V.muted=!A.al('vses');const sus=setTimeout(()=>{if(as==='video'&&V.currentTime<.05)kapak()},12000);V.onplaying=()=>{clearTimeout(sus);t0=performance.now();/*yan boşluk videonun kendi mavisiyle birebir aynı olsun*/const boya=()=>{try{const c=document.createElement('canvas');c.width=c.height=4;const x=c.getContext('2d');x.drawImage(V,0,0,40,40,0,0,4,4);const d=x.getImageData(1,1,1,1).data;if(d[3]>200&&d[2]>90)E.style.setProperty('--vz',`rgb(${d[0]},${d[1]},${d[2]})`)}catch{}};boya();setTimeout(boya,350)};
 V.onended=kapak;V.onerror=kapak;V.lastElementChild?.addEventListener('error',kapak);
 const p=V.play();p?.catch(()=>{/*tarayıcı ilk dokunuştan önce sese izin vermeyebilir*/V.muted=true;V.play()?.catch(()=>kapak())});
 /*video bitmese de takılı kalmaz*/setTimeout(()=>{if(as==='video')kapak()},30000)}
function menu(a){const m=E.querySelector('.kpm'),b=E.querySelector('.kpb');if(a&&as!=='kapak')return;b.setAttribute('aria-expanded',!!a);E.classList.toggle('mac',!!a);m.inert=!a;if(!a){b.focus({preventScroll:true});return}
 m.innerHTML=`<header><b>Ayarlar</b><button data-is="kapat" aria-label="Kapat"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></header><div class="kpi">`
  +A.satir.ac('vses','Video sesi')
  +A.satir.sec('tema','Görünüm',{koyu:'Karanlık',acik:'Açık',sistem:'Sistem'})
  +A.satir.sec('grafik','Grafik kalitesi',{oto:'Otomatik',dusuk:'Hızlı',orta:'Dengeli',yuksek:'Yüksek'})
  +A.satir.ac('titre','Titreşim')
  +A.satir.dug('izle','Videoyu yeniden izle')
  +A.satir.dug('tum','Bütün ayarlar','Uygulamayı açar ve ayarlar ekranına gider','›')
  +`</div><p>Sürüm ${window.MODEL_SURUM||''}</p>`;
 A.bagla(m,{},k=>{if(k==='tema')temaUy()});
 m.querySelectorAll('[data-is]').forEach(x=>x.onclick=()=>{const i=x.dataset.is;if(i==='kapat')menu(0);else if(i==='tum'){if(!hazir)return;menu(0);basla('ayar')}else{menu(0);yeniden()}});m.querySelector('button').focus({preventScroll:true})}
function yeniden(){const v=document.createElement('video');v.playsInline=true;v.className='tek';v.innerHTML='<source src="acilis.mp4" type="video/mp4"><source src="acilis.webm" type="video/webm">';v.muted=!A.al('vses');const b=()=>{v.classList.add('son');setTimeout(()=>v.remove(),450)};v.onended=b;v.onclick=e=>{e.stopPropagation();b()};v.lastElementChild.onerror=b;E.append(v);v.play()?.catch(b)}
E.addEventListener('click',e=>{if(e.target.closest('.kpm'))return;if(e.target.closest('.kpb')){menu(!E.classList.contains('mac'));return}if(E.classList.contains('mac')){menu(0);return}
 if(as==='video'){/*dokunma videoyu geçmez; sessiz başladıysa sesini açar*/if(V.muted&&A.al('vses'))V.muted=false}else basla()});
addEventListener('keydown',function f(e){if(as==='bitti'){removeEventListener('keydown',f);return}if(e.key==='Escape'&&E.classList.contains('mac')){menu(0);return}if((e.key==='Enter'||e.key===' ')&&!e.target.closest?.('button,input,select')){e.preventDefault();if(as!=='video')basla()}});
document.addEventListener('visibilitychange',()=>{if(as!=='video')return;document.hidden?V.pause():V.play()?.catch(()=>{})});
E.querySelector('.kpm').inert=true;
window.KAPAK={acildi,hazir(){hazir=1;yaz();if(sinama){as='kapak';basla()}},hata(t){hataY=t;kapak();yaz()},durum:()=>as};
yaz();oynat();
