# Serbest lisanslı hazır model adaylarını tarar: Poly Haven (CC0) ve Objaverse (yalnız CC0 / CC BY). Küçük resim levhaları "veri-hazir" dalına gider.
import json,gzip,io,os,urllib.request,concurrent.futures as cf,re,sys
from PIL import Image,ImageDraw
UA={'User-Agent':'ModelUretme/1.0 (github.com/azataslan065-png/model-uretme)'};O='/tmp/h';os.makedirs(O,exist_ok=True)
def al(u,t=60):return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
def levha(ad,L,W=8,s=170):
    def g(x):
        try:return Image.open(io.BytesIO(al(x['r'],40))).convert('RGBA')
        except Exception:return None
    with cf.ThreadPoolExecutor(16) as e:R=list(e.map(g,L))
    S=Image.new('RGB',(W*s,((len(L)+W-1)//W)*(s+26)),'#30353a');D=ImageDraw.Draw(S)
    for i,(x,r) in enumerate(zip(L,R)):
        X,Y=i%W*s,i//W*(s+26)
        if r:r.thumbnail((s-4,s-4));S.paste(r,(X+2,Y+24),r)
        D.text((X+3,Y+2),f"{i} {x['ad'][:25]}",fill='white');D.text((X+3,Y+12),x.get('alt','')[:27],fill='#ffc890')
    S.save(f'{O}/{ad}.jpg',quality=80)
try:
    A=json.loads(al('https://api.polyhaven.com/assets?type=models'));L=[{'id':k,'ad':v['name'],'k':v['categories'],'r':f'https://cdn.polyhaven.com/asset_img/thumbs/{k}.png?width=200&height=200','alt':'/'.join(v['categories'][:3])} for k,v in sorted(A.items(),key=lambda x:x[1]['categories'])]
    json.dump(L,open(O+'/ph.json','w'));print('PH',len(L))
    for i in range(0,len(L),96):levha(f'ph_{i//96:02d}',L[i:i+96])
except Exception as e:print('PHHATA',e)
AR={'araba':r'\b(car|sedan|coupe|suv|hatchback)\b','kamyon':r'\b(truck|lorry|pickup)\b','motosiklet':r'\b(motorcycle|motorbike|scooter)\b','ucak':r'\b(airplane|aircraft|plane|jet)\b','heli':r'\bhelicopter\b','gemi':r'\b(ship|boat|yacht)\b','tren':r'\b(train|locomotive|tram)\b','tac':r'\b(crown|tiara)\b','kapi':r'\b(door|gate)\b','dolap':r'\b(wardrobe|cabinet|cupboard|dresser|closet)\b','sandalye':r'\b(chair|armchair|sofa)\b','masa':r'\b(table|desk)\b','yatak':r'\bbed\b','kopek':r'\b(dog|puppy)\b','kedi':r'\b(cat|kitten)\b','at':r'\bhorse\b','aslan':r'\b(lion|tiger|leopard)\b','kurt':r'\b(wolf|fox|bear)\b','fil':r'\b(elephant|giraffe|rhino|zebra|deer|cow)\b','dino':r'\b(dinosaur|tyrannosaurus|t-?rex|velociraptor|triceratops)\b','kus':r'\b(bird|eagle|owl|parrot|duck|chicken|penguin)\b','balik':r'\b(fish|shark|whale|dolphin)\b','bocek':r'\b(spider|beetle|butterfly|scorpion|crab|bee)\b','ejderha':r'\bdragon\b','insan':r'\b(man|woman|soldier|knight|astronaut)\b','robot':r'\brobot\b','silah':r'\b(sword|axe|shield|helmet)\b','muzik':r'\b(guitar|piano|violin|drum|gramophone)\b','ev':r'\b(house|cottage|castle|tower)\b','agac':r'\b(tree|plant|flower)\b','ayakkabi':r'\b(shoe|sneaker|boot|bag|backpack|hat)\b','mutfak':r'\b(teapot|mug|cup|bottle|kettle|vase)\b','elektronik':r'\b(camera|laptop|phone|television|radio|computer)\b','yemek':r'\b(burger|pizza|cake|donut|bread|apple|fruit)\b'}
YAS=re.compile(r'\b(pokemon|mario|sonic|star ?wars|marvel|batman|spider-?man|iron ?man|disney|minecraft|fortnite|naruto|goku|anime|low ?poly|lowpoly|nsfw|nude|naked|sexy|gun|rifle|pistol|lego|nike|adidas|ferrari|lamborghini|porsche|tesla|mercedes|bmw|audi|bugatti|toyota|nissan|honda|ford|harry potter|zelda|among us|roblox|halo|warhammer|transformers|godzilla|simpson|skibidi|fnaf|undertale|hello kitty|barbie|free ?fire|pubg)\b',re.I)
B='https://huggingface.co/datasets/allenai/objaverse/resolve/main/';K={k:[] for k in AR}
def par(i):
    o=[]
    try:M=json.loads(gzip.decompress(al(f'{B}metadata/000-{i:03d}.json.gz',300)))
    except Exception as e:print('ATLA',i,e);return o
    for u,m in M.items():
        if m.get('license') not in('cc0','by') or m.get('isAgeRestricted'):continue
        n=m.get('name','');t=n+' '+' '.join(x['name'] for x in m.get('tags',[]))
        if YAS.search(t+' '+(m.get('description') or '')[:300]):continue
        f=m.get('faceCount',0)
        if not 1500<f<350000 or m.get('likeCount',0)<12:continue
        th=[x for x in m.get('thumbnails',{}).get('images',[]) if 180<=x['width']<=520]
        if not th:continue
        for k,r in AR.items():
            if re.search(r,n,re.I):o.append((k,dict(id=u,ad=n[:60],y=(m.get('user') or {}).get('displayName',''),l=m['license'],b=m.get('likeCount',0),v=m.get('viewCount',0),f=f,a=m.get('animationCount',0),r=min(th,key=lambda x:x['width'])['url'],u=m.get('viewerUrl',''),alt=f"{m['license']} {f//1000}k ♥{m.get('likeCount',0)} a{m.get('animationCount',0)}")))
    return o
with cf.ThreadPoolExecutor(8) as e:
    for o in e.map(par,range(160)):
        for k,x in o:K[k].append(x)
for k in K:K[k]=sorted(K[k],key=lambda x:-x['b'])[:48];print(k,len(K[k]))
json.dump(K,open(O+'/ob.json','w'),ensure_ascii=False)
try:
    P=json.loads(gzip.decompress(al(B+'object-paths.json.gz',300)));json.dump({x['id']:P.get(x['id']) for k in K for x in K[k]},open(O+'/yol.json','w'))
except Exception as e:print('YOL',e)
for k in K:
    if K[k]:levha('ob_'+k,K[k])
