// Tam ekran ve ekran yönü: ana model ekranı ile Geç Triyas sayfası ortak kullanır (oyun sahnesindeki eşi: godot/kabuk.html).
// Tarayıcıda Fullscreen + Screen Orientation; uygulamada (APK) ModelEkran köprüsü, çerçeve içindeyken üst sayfaya ileti.
// Çevir düğmesi telefonun "otomatik döndür" ayarı kapalıyken de çalışır; tam ekrandan çıkınca yön serbest kalır.
export const IK={tam:'M4 9V5a1 1 0 0 1 1-1h4m6 0h4a1 1 0 0 1 1 1v4m0 6v4a1 1 0 0 1-1 1h-4m-6 0H5a1 1 0 0 1-1-1v-4',kucult:'M9 4v4a1 1 0 0 1-1 1H4m16 0h-4a1 1 0 0 1-1-1V4m0 16v-4a1 1 0 0 1 1-1h4M4 15h4a1 1 0 0 1 1 1v4',cevir:'M10 6l8 8-4 4-8-8zM15.500 2.800A8.700 8.700 0 0 1 21 9.200M21.300 5.300l-.2 4-3.900-.4M8.500 21.200A8.700 8.700 0 0 1 3 14.800M2.700 18.700l.2-4 3.900.4'};
export function tamEkran({kabuk=null,yonVar=true,degis=()=>{}}={}){
 const D=document,E=D.documentElement;let ka=false;
 const el=()=>D.fullscreenElement||D.webkitFullscreenElement||null,acik=()=>kabuk?ka:!!el(),yatay=()=>innerWidth>innerHeight;
 const iste=E.requestFullscreen||E.webkitRequestFullscreen,birak=D.exitFullscreen||D.webkitExitFullscreen;
 const T={acik,yatay,
  var:!!kabuk||!!iste&&(D.fullscreenEnabled??D.webkitFullscreenEnabled)!==false,
  cevirVar:yonVar&&(!!kabuk||!!screen.orientation?.lock&&matchMedia('(pointer:coarse)').matches),
  async ac(a=!acik()){if(a===acik())return true;if(kabuk){ka=a;kabuk.tam(a);if(!a)kabuk.yon('');degis(a);return true}
   try{if(a)await iste.call(E,{navigationUI:'hide'});else{try{screen.orientation?.unlock?.()}catch{}await birak.call(D)}return true}catch(e){console.warn('tam ekran',e);return false}},
  // dikeyse yataya, yataysa dikeye: önce tam ekrana geçer (tarayıcı yönü yalnız tam ekranda değiştirir)
  async cevir(){const y=yatay()?'portrait':'landscape';if(!await T.ac(true))return false;if(kabuk){kabuk.yon(y);return true}try{await screen.orientation.lock(y);return true}catch(e){console.warn('yön',e);return false}}};
 if(!kabuk)for(const o of['fullscreenchange','webkitfullscreenchange'])D.addEventListener(o,()=>degis(acik()));
 return T}
