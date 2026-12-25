# Tur, son adım: Gemini her nesneyi baştan sona değerlendirir ve koddan düzeltme önerir. tur_puan.py klasör çıktı tur_no
import sys,json,os,glob;sys.path.insert(0,os.path.dirname(__file__));from gem import *
D,O,NO=sys.argv[1:4];A=json.load(open(D+'/arama.json'));M=json.load(open(D+'/model.json')) if os.path.exists(D+'/model.json') else {};R=[];os.makedirs(O,exist_ok=True)
KUR="""Sen AZAT'ın bağımsız denetçisisin; işi yapan Claude'dur, ona yaranma. AZAT'ın son sözleri: "Yeni motor başarılı fakat çizimleri bulanık; şekil kayması, modele göre hareket ve kemik eksikliği oluyor. Metinden resim aratırken ilgisiz fotoğraf çıkabiliyor ve kırpma çok fazla şeyi kırpabiliyor; mesela şehir için sadece bir nesne seçiyor. Sonuç düzgün çıkana kadar uğraşacaksınız."
Her puan 0-10; 8 ve üstü 'AZAT telefonda görünce beğenir' demektir. Emin değilsen düşük ver. Yalnız gördüğünü yaz, açı ve yer belirt. Fotoğrafın hiç göstermediği yüz tahmindir ama inandırıcı olmalı. Türkçe, kısa yaz."""
SM=ob(['arama','kirpma','keskinlik','sekil','renk','kemik','hareket','kusurlar','ozet'],arama=n,arama_ilgisiz=ar(n),kirpma=n,keskinlik=n,sekil=n,renk=n,kemik=n,hareket=n,kusurlar=ar(ob(['nerede','ne','onem'],nerede=s(),ne=s(),onem=s('yuksek','orta','dusuk'))),ozet=s())
def bak(k):
    a=k['ad'];P=[{'text':KUR+f"\n\nYazılan: \"{k['yazi']}\" ({k['tur']}). Uygulamanın verdiği bilgi: {json.dumps({**{q:k.get(q) for q in('en','uyari','hata','sahne')},'model':{q:v for q,v in (M.get(a) or {}).items() if q!='nokta'}},ensure_ascii=False)[:2500]}\narama: önerilen fotoğraflar yazılanla ilgili mi (ilk sıra en önemli; ilgisizlerin sıra numaralarını arama_ilgisiz'e yaz). kirpma: gereken her şey korunmuş, fazlalık atılmış mı; sahnede bütün yapılar kalmalı. sekil: fotoğraftakiyle aynı biçim, eriyen, çift, kopan, kayan parça yok; doku yerine oturuyor mu. kemik: canlıda bütün uzuvlar, araçta tekerler, oynayan parçalar için kemik var ve yerinde mi (cansız ve oynayan parçası yoksa 10; gizli kök noktası ayrıca çizilmez). hareket: türüne ve kendine özgü mü, bozulma var mı."}]
    for q,b in(('arama','Arama sonuçları (sarı sayı: sıra)'),('foto','Solda seçilen fotoğraf, sağda uygulamanın kırpması'),('yon','Model sekiz yönden, ilk kare fotoğrafın yönü'),('yakin','Yakın: fotoğraf yönü ve arkadan'),('hareket','Solda kemikler, sağda hareket kareleri')):
        f=f'{D}/{a}_{q}.jpg'
        if os.path.exists(f):P+=[{'text':b},resim(f)]
    try:r,m=sor(P,SM);r['model']=m
    except SystemExit as e:r={'ozet':str(e),'kusurlar':[]}
    r['ad']=a;r['yazi']=k['yazi'];r['tur']=k['tur'];print(a,{q:r.get(q) for q in('arama','kirpma','keskinlik','sekil','renk','kemik','hareket')},flush=True);return r
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(3) as x:R=list(x.map(bak,A))
kok=os.environ.get('SRC','src');KOD=''.join(f'\n=== {f} ===\n'+open(f'{kok}/{f}').read()[:u] for f,u in(('ara.js',9000),('nokta.js',26000),('motor.js',26000),('yerel3b.js',64000),('bacak.js',24000),('rig.js',26000),('app_foto.txt',12000)) if os.path.exists(f'{kok}/{f}'))
S2=ob(['oneriler','genel'],genel=s(),oneriler=ar(ob(['dosya','yer','neden','degisiklik','oncelik'],dosya=s(),yer=s(),neden=s(),degisiklik=s(),oncelik=n)))
try:K,m2=sor([{'text':KUR+'\n\nAşağıda bu turdaki değerlendirmelerin ve ilgili kaynak kod var. Kodu satır satır tara; kusurların KÖK nedenini bul. Her öneride dosya, tam kod parçası (yer) ve somut değişikliği yaz; en önemli 8 öneri. Tahminse öyle de.\n\n=== DEĞERLENDİRME ===\n'+json.dumps(R,ensure_ascii=False)+KOD}],S2)
except SystemExit as e:K,m2={'genel':str(e),'oneriler':[]},''
json.dump({'nesneler':R,'kod':K},open(O+'/puan.json','w'),ensure_ascii=False,indent=1);AL=('arama','kirpma','keskinlik','sekil','renk','kemik','hareket')
T=[f'# {NO}. tur','','| Nesne | '+' | '.join(('Arama','Kırpma','Keskinlik','Şekil','Renk','Kemik','Hareket'))+' |','|---|'+'---|'*7]+[f"| {r['yazi']} | "+' | '.join(str(r.get(q,'-')) for q in AL)+' |' for r in R]+['']
for r in R:T+=[f"## {r['yazi']}",r.get('ozet','')]+[f"- **{q['onem']}** {q['nerede']}: {q['ne']}" for q in r['kusurlar']]+[f"\n![]({r['ad']}_yon.jpg)",'']
T+=['## Koddan bulduğu nedenler',K['genel'],'']+[f"{i+1}. **{o['dosya']}** (öncelik {o['oncelik']}): {o['neden']}\n   - Yer: `{o['yer'][:300]}`\n   - Değişiklik: {o['degisiklik']}" for i,o in enumerate(sorted(K['oneriler'],key=lambda o:-o['oncelik']))]+['','---','Bu raporu Gemini yazdı ('+', '.join(sorted({r.get('model','') for r in R}|{m2}))+').']
open(O+'/README.md','w').write('\n'.join(T));print('\n'.join(T[:14]))
