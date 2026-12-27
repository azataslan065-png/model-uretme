# Poly Haven HDRI, yol ve kaldırım adayları (CC0): küçük resim levhaları
import requests,io,json,re
from PIL import Image,ImageDraw
H={'User-Agent':'model-uretme/1.0 (github.com/azataslan065-png/model-uretme)'}
def g(u):
    r=requests.get(u,headers=H,timeout=60);r.raise_for_status();return r
def levha(ad,L,w=250,h=140,W=7):
    S=Image.new('RGB',(W*w,((len(L)+W-1)//W)*(h+18)),(30,30,30));d=ImageDraw.Draw(S)
    for i,(n,u) in enumerate(L):
        x,y=i%W*w,i//W*(h+18)
        try: m=Image.open(io.BytesIO(g(u).content)).convert('RGB');m.thumbnail((w-4,h));S.paste(m,(x,y))
        except Exception as e: print(n,e)
        d.text((x+2,y+h+2),n[:40],fill=(255,255,0))
    for k in range(0,S.height,1422): S.crop((0,k,S.width,min(S.height,k+1422))).save(f'/tmp/v/{ad}_{k//1422}.jpg',quality=82)
R=g('https://api.polyhaven.com/assets?t=hdris').json()
def sec(D,r):return sorted(k for k,v in D.items() if re.search(r,(k+' '+' '.join(v.get('categories',[])+v.get('tags',[]))).lower()))
kap=lambda k,w=250,h=140:f'https://cdn.polyhaven.com/asset_img/thumbs/{k}.png?width={w}&height={h}'
u=[k for k in sec(R,'urban') if 'outdoor' in R[k]['categories'] and 'indoor' not in R[k]['categories']];levha('sokak',[(k,kap(k)) for k in u])
p=[k for k in sec(R,'puresky|pure sky')];levha('gok',[(k,kap(k)) for k in p])
T=g('https://api.polyhaven.com/assets?t=textures').json();t=sec(T,'asphalt|pavement|sidewalk|paver|curb|cobble|road|concrete floor|plaster');levha('doku',[(k,kap(k,166,140)) for k in t],166,140,10)
M=g('https://api.polyhaven.com/assets?t=models').json();m=sec(M,'tree|street|urban|lamp post|sign|traffic|bench|shrub|barrier|bollard');levha('model',[(k,kap(k,166,140)) for k in m],166,140,10)
json.dump({k:{'c':R[k]['categories'],'ev':R[k].get('evs_cap')} for k in u+p},open('/tmp/v/hdri.json','w'))
