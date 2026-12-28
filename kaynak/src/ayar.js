// Ayar deposu: giriş ekranı ve uygulama aynı kaydı kullanır
const D=(typeof DEPO!=='undefined'?DEPO:'model-uretme');
export const VARS={video:1,vses:1,tema:'koyu',yazi:1,solak:0,sakin:0,titre:1,
 grafik:'oto',golge:1,izgara:0,don:0,fps:0,fpsg:0,
 hassas:1,ters:0,hiz:1,sallan:1,saat:'oto',bulan:1,parla:1,sis:1,
 kalite:'high',fkal:'hizli',ekle:1,sonac:1,
 disa:'fbx',dfps:0,dskin:1,ddoku:0};
const din=new Set();
export const al=k=>{try{const v=localStorage.getItem(D+'.'+k);if(v==null)return VARS[k];const p=JSON.parse(v);return typeof VARS[k]==='number'&&typeof p==='boolean'?+p:p}catch{return VARS[k]}};
export const koy=(k,v)=>{try{localStorage.setItem(D+'.'+k,JSON.stringify(v))}catch{}for(const f of din)try{f(k,v)}catch(e){console.warn('ayar',k,e)}};
export const dinle=f=>{din.add(f);return()=>din.delete(f)};
export const sifirla=()=>{for(const k in VARS){try{localStorage.removeItem(D+'.'+k)}catch{}}for(const k in VARS)for(const f of din)try{f(k,VARS[k])}catch{}};
export const degisen=()=>Object.keys(VARS).filter(k=>al(k)!==VARS[k]).length;
// aynı satır biçimleri iki ekranda da kullanılır
const esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
export const satir={
 ac:(k,ad,ack)=>`<label class="ays"><span><b>${ad}</b>${ack?`<small>${ack}</small>`:''}</span><input type="checkbox" role="switch" data-ay="${k}"${al(k)?' checked':''}></label>`,
 sec:(k,ad,o,ack)=>{const v=al(k),n=Object.keys(o).length;return`<div class="ays${n>2||Object.values(o).join('').length>13?' alt':''}"><span><b id="ay-${k}">${ad}</b>${ack?`<small>${ack}</small>`:''}</span><div class="ayb" role="radiogroup" aria-labelledby="ay-${k}">${Object.entries(o).map(([i,a])=>`<button role="radio" data-ay="${k}" data-v="${esc(i)}" aria-checked="${String(v)===i}">${a}</button>`).join('')}</div></div>`},
 kay:(k,ad,a,b,s,f,ack)=>`<div class="ays alt"><span><b id="ay-${k}">${ad}</b>${ack?`<small>${ack}</small>`:''}</span><output>${f(al(k))}</output><input type="range" data-ay="${k}" min="${a}" max="${b}" step="${s}" value="${al(k)}" aria-labelledby="ay-${k}"></div>`,
 liste:(k,ad,o,ack)=>`<label class="ays"><span><b>${ad}</b>${ack?`<small>${ack}</small>`:''}</span><select data-ay="${k}">${Object.entries(o).map(([i,a])=>`<option value="${esc(i)}"${String(al(k))===i?' selected':''}>${a}</option>`).join('')}</select></label>`,
 dug:(id,ad,ack,t='',c='')=>`<button class="ays ${c}" data-is="${id}"><span><b>${ad}</b>${ack?`<small>${ack}</small>`:''}</span><em>${t}</em></button>`,
 bilgi:(ad,v,id='')=>`<div class="ays"><span><b>${ad}</b></span><em${id?` id="${id}"`:''}>${v}</em></div>`};
const tur=(k,v)=>typeof VARS[k]==='number'?+v:v;
export function bagla(kok,bic={},son=()=>{}){
 kok.querySelectorAll('[data-ay]').forEach(x=>{const k=x.dataset.ay;
  if(x.type==='checkbox')x.onchange=()=>{koy(k,x.checked?1:0);son(k)};
  else if(x.type==='range')x.oninput=()=>{koy(k,+x.value);const o=x.closest('.ays').querySelector('output');if(o)o.textContent=bic[k]?bic[k](+x.value):x.value;son(k)};
  else if(x.tagName==='SELECT')x.onchange=()=>{koy(k,tur(k,x.value));son(k)};
  else{x.onclick=()=>{koy(k,tur(k,x.dataset.v));x.parentNode.querySelectorAll('button').forEach(b=>b.setAttribute('aria-checked',b===x));son(k)};x.onkeydown=e=>{const d=/Right|Down/.test(e.key)?1:/Left|Up/.test(e.key)?-1:0;if(!d)return;e.preventDefault();const L=[...x.parentNode.children],n=L[(L.indexOf(x)+d+L.length)%L.length];n.focus();n.click()}}})}
export const titret=ms=>{if(al('titre')&&navigator.vibrate)try{navigator.vibrate(ms)}catch{}};
