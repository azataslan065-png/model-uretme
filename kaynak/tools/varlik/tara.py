# Poly Haven ve ambientCG (ikisi de CC0) listelerinden adayları küçük resimleriyle çıkarır
import requests,io,json,re
from PIL import Image,ImageDraw
H={'User-Agent':'model-uretme/1.0 (github.com/azataslan065-png/model-uretme)'}
def g(u):
    r=requests.get(u,headers=H,timeout=60);r.raise_for_status();return r
def levha(ad,L):
    W=8;S=Image.new('RGB',(W*170,((len(L)+W-1)//W)*190),(30,30,30));d=ImageDraw.Draw(S)
    for i,(n,u) in enumerate(L):
        x,y=i%W*170,i//W*190
        try: m=Image.open(io.BytesIO(g(u).content)).convert('RGBA');m.thumbnail((166,166));S.paste(m,(x,y),m)
        except Exception as e: print(n,e)
        d.text((x+2,y+170),n[:27],fill=(255,255,0))
    for k in range(0,S.height,1330): S.crop((0,k,S.width,min(S.height,k+1330))).save(f'/tmp/v/{ad}_{k//1330}.jpg',quality=80)
M=g('https://api.polyhaven.com/assets?t=models').json();T=g('https://api.polyhaven.com/assets?t=textures').json()
kap=lambda k:f'https://cdn.polyhaven.com/asset_img/thumbs/{k}.png?width=166&height=166'
sec=lambda D,r:[k for k,v in D.items() if re.search(r,(k+' '+' '.join(v.get('categories',[])+v.get('tags',[]))).lower())]
m=sec(M,r'rock|cliff|boulder|coast|tree|shrub|grass|fern|plant|stone|moss|nature');json.dump(sorted(M),open('/tmp/v/modeller.json','w'));json.dump({k:v.get('categories') for k,v in T.items()},open('/tmp/v/dokular.json','w'))
levha('model',[(k,kap(k)) for k in sorted(m)])
t=sec(T,r'aerial|asphalt|sand|beach|coast|river|cliff|rock face|grass|forest|pavement|sidewalk|roof|mud|pebble');levha('doku',[(k,kap(k)) for k in sorted(t)])
A=[]
for q in ['facade','grass','rock','ground','road','foam','snow']:
    try:
        for a in g(f'https://ambientcg.com/api/v2/full_json?type=Material&q={q}&limit=60&include=imageData').json()['foundAssets']:
            u=a.get('previewImage',{}).get('256-PNG') or a.get('previewImage',{}).get('128-PNG')
            if q in('facade','road') and u: A.append((a['assetId'],u))
    except Exception as e: print(q,e)
levha('acg',sorted(set(A)))
