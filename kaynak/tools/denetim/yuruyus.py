# Denetim levhası: canlıların yürüyüş ve koşu kare dizileri, zıplamayan canlıların oyun ekranı
import subprocess,json,sys
from PIL import Image,ImageDraw
O=sys.argv[1]
G=[('yuruyen_canlilar',[('Fil','Yürüme',80),('Fil','Yürüme',45),('Kaplan','Yürüme',80),('Zürafa','Yürüme',80),('Süslü deve','Yürüme',80),('Kaplumbağa','Yürüme',60)]),('kosan_ve_kucuk_canlilar',[('Fil','Koşu',80),('Kaplan','Dörtnala',80),('Jaguar','Dörtnala',80),('Tavuk','Yürüme',80),('Yeşilbaş ördek','Yürüme',80),('Kükreyen T-Rex','Yürüme',80)])]
L=[];n=0
for ad,l in G:
    for m,h,a in l:L.append(dict(tip='hareket',model=m,hareket=h,aci=a,kareler=[0,.25,.5,.75],yakin=1.2,cik=f'/tmp/yy{n}.jpg'));n+=1
for m in('Fil','Kaplumbağa'):L.append(dict(tip='oyun',model=m,adimlar=[dict(dokun=[[180,800,180,690]],sure=2.5)],cik=f'/tmp/yo_{m[0]}.jpg'))
r=subprocess.run(['node','tools/denetim/oynat.mjs'],input='\n'.join(map(json.dumps,L+[{'tip':'son'}]))+'\n',capture_output=True,text=True,timeout=1500)
print('\n'.join(x[:300] for x in r.stdout.splitlines()))
n=0
for ad,l in G:
    S=Image.new('RGB',(1300,len(l)*345));D=ImageDraw.Draw(S)
    for i,(m,h,a) in enumerate(l):
        try:S.paste(Image.open(f'/tmp/yy{n}.jpg').resize((1300,325)),(0,i*345+20))
        except Exception as e:print('YOK',m,h,e)
        D.text((4,i*345+4),f'{m} - {h} (4 kare, {a} derece)',fill='yellow');n+=1
    S.save(f'{O}/levha/5_{ad}.jpg',quality=82)
F=[]
for m in 'FK':
    try:F.append(Image.open(f'/tmp/yo_{m}.jpg').convert('RGB'))
    except Exception as e:print('YOK oyun',m,e)
if F:
    S=Image.new('RGB',(sum(f.width for f in F)+20,max(f.height for f in F)));x=0
    for f in F:S.paste(f,(x,0));x+=f.width+20
    S.save(f'{O}/levha/5_fil_ve_kaplumbaga_oyunda.jpg',quality=82)
