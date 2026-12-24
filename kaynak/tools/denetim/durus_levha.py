# durus.mjs çıktısından Gemini levhaları ve şüpheli listesi. kullanım: durus_levha.py klasör çıktı_klasörü
import json,glob,sys,os
from PIL import Image,ImageDraw,ImageFont
d,c=sys.argv[1:3];R=[x for f in sorted(glob.glob(d+'/olcum*.json')) for x in json.load(open(f))]
o=['dort','dino','kus','balik','yilan','orumcek','insan','araba','ikiteker','tren','tank','ucak','heli','gemi','kapili','yapi','tas','bitki','yemek','esya'];R.sort(key=lambda x:(o.index(x['t']) if x['t'] in o else 99,x['ad']))
try:f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
except Exception:f=ImageFont.load_default()
n=4*15;os.makedirs(c+'/levha',exist_ok=True)
for s in range(0,len(R),n):
    S=Image.new('RGB',(1240,15*112),(35,38,44));D=ImageDraw.Draw(S)
    for k,x in enumerate(R[s:s+n]):
        X,Y=k%4*310,k//4*112;p=f"{d}/{x['i']}.jpg"
        if os.path.exists(p):S.paste(Image.open(p),(X,Y+12))
        D.text((X+2,Y),x['ad'][:40],fill=(255,230,0),font=f)
    S.save(f'{c}/levha/5_durus_{s//n:02d}.jpg',quality=80)
print('Her satır: ad | tür | en simetrik dönüş açısı, o açıdaki ve şimdiki simetri | ayrı parça | boyun-baş ve kuyruk sapması. Boş liste = şüpheli yok.')
for x in R:
    if 'hata' in x:print('YÜKLENEMEDİ',x['ad'],x['hata']);continue
    g,v,b=x['simDon'];w=[]
    if v>.9 and v-b>.2 and 6<abs(g)<85 and x['t'] not in('bitki','yemek'):w.append(f'gövde {g}° yana dönük')
    if x['t'] in('dort','dino') and (x.get('simBol') or [[1]])[-1][0]<.5:w.append('baş/boyun orta düzlemde değil')
    if x['parca']>=2 and x['t'] in('esya','yemek','tas'):w.append(f"{x['parca']} ayrı parça")
    if w:print('ŞÜPHELİ',x['ad'],'|',x['t'],'|',x['simDon'],'|',', '.join(w))
print('bakılan model:',len(R))
