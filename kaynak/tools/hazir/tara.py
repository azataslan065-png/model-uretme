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
if 0:
    A=json.loads(al('https://api.polyhaven.com/assets?type=models'));L=[{'id':k,'ad':v['name'],'k':v['categories'],'r':f'https://cdn.polyhaven.com/asset_img/thumbs/{k}.png?width=200&height=200','alt':'/'.join(v['categories'][:3])} for k,v in sorted(A.items(),key=lambda x:x[1]['categories'])]
    json.dump(L,open(O+'/ph.json','w'));print('PH',len(L))
    for i in range(0,len(L),96):levha(f'ph_{i//96:02d}',L[i:i+96])
AR={'pencere': '\\bwindows?\\b', 'bisiklet': '\\b(bicycle|bike|bmx)\\b', 'otobus': '\\b(bus|van|minivan|camper|caravan)\\b', 'traktor': '\\b(tractor|forklift|bulldozer|crane|loader)\\b', 'itfaiye': '\\b(fire ?truck|ambulance|police|taxi)\\b', 'tank': '\\b(tank|apc|humvee)\\b', 'uzay': '\\b(spaceship|spacecraft|rocket|satellite|rover|ufo|lander)\\b', 'buzdolabi': '\\b(fridge|refrigerator|washing machine|oven|dishwasher|toaster|blender|vacuum)\\b', 'mobilyam': '\\b(wardrobe|closet|bookcase|nightstand|drawers|sideboard|tv stand|shelf)\\b', 'koltuk': '\\b(sofa|couch|armchair|office chair|gaming chair|stool|bench)\\b', 'taki': '\\b(ring|necklace|bracelet|earring|watch|sunglasses|glasses|mask)\\b', 'canta': '\\b(backpack|handbag|bag|suitcase|wallet|umbrella)\\b', 'ayakkabi2': '\\b(sneakers?|shoes?|boots?|heels?|sandals?)\\b', 'sapka': '\\b(hat|cap|fedora|sombrero|beanie)\\b', 'tavsan': '\\b(rabbit|bunny|hare|squirrel|hedgehog|mouse|hamster)\\b', 'surungen': '\\b(snake|cobra|python|lizard|crocodile|alligator|turtle|tortoise|frog|iguana|chameleon|gecko)\\b', 'kus2': '\\b(eagle|owl|parrot|penguin|flamingo|crow|raven|pigeon|swan|goose|rooster|peacock|macaw|falcon|hawk)\\b', 'deniz': '\\b(dolphin|octopus|seal|orca|crab|lobster|seahorse|jellyfish|clownfish|goldfish|koi)\\b', 'ciftlik': '\\b(sheep|goat|cow|bull|donkey|camel|ram|lamb|llama)\\b', 'vahsi': '\\b(wolf|bear|panda|monkey|gorilla|kangaroo|hippo|zebra|moose|deer|cheetah|lion|lynx|raccoon)\\b', 'bocek2': '\\b(spider|tarantula|ant|ladybug|dragonfly|grasshopper|mantis|cockroach|wasp|snail|moth)\\b', 'kisi': '\\b(wizard|king|queen|viking|samurai|ninja|pirate|zombie|skeleton|firefighter|doctor|farmer|chef|worker|girl|boy|warrior|archer|monk)\\b', 'heykel': '\\b(statue|bust|sculpture|figurine|totem)\\b', 'cihaz': '\\b(smartphone|phone|headphones|keyboard|monitor|speaker|microphone|console|joystick|printer|projector|turntable)\\b', 'oyuncak': '\\b(toy|teddy|doll|puzzle|dice|rubik|kite|balloon|yo-?yo|snow ?globe)\\b', 'sokak': '\\b(bench|street ?lamp|mailbox|traffic light|traffic cone|vending machine|phone booth|fountain|billboard|well|windmill|lighthouse|bridge)\\b', 'bina': '\\b(church|mosque|temple|barn|cabin|skyscraper|villa|shop|store|gas station|pagoda|pyramid|ruins)\\b', 'sahne': '\\b(room|kitchen|bathroom|bedroom|office|garden|playground)\\b', 'enstruman': '\\b(saxophone|trumpet|harp|accordion|drum kit|cello|flute|banjo|electric guitar|piano)\\b', 'spor2': '\\b(basketball|tennis|skateboard|surfboard|golf|dumbbell|boxing|hockey|bowling|snowboard|ski|trophy)\\b', 'bitki2': '\\b(cactus|bonsai|rose|sunflower|tulip|mushroom|palm|succulent|bamboo|pumpkin)\\b', 'yiyecek2': '\\b(burger|pizza|cake|donut|ice cream|sushi|sandwich|coffee|watermelon|orange|pineapple|cheese|egg|cookie|pancake|chocolate)\\b', 'fantastik': '\\b(golem|demon|alien|monster|griffin|unicorn|pegasus|phoenix|goblin|orc|troll|minotaur|centaur|mermaid|fairy|ghost)\\b', 'kutu2': '\\b(chest|crate|barrel|jewelry box|music box|safe|mailbox|toolbox|gift)\\b', 'silah2': '\\b(bow|arrow|spear|hammer|crossbow|scythe|wand|staff|armor|armour|gauntlet)\\b'}
YAS=re.compile(r'\b(pokemon|mario|sonic|star ?wars|marvel|batman|spider-?man|iron ?man|disney|minecraft|fortnite|naruto|goku|anime|low ?poly|lowpoly|pig|piglet|hog|boar|warcraft|overwatch|valorant|league of legends|genshin|elden ring|dark souls|skyrim|witcher|pokeball|simpsons|spongebob|paw patrol|one piece|dragon ?ball|digimon|attack on titan|hitler|nazi|wehrmacht|swastika|isis|nsfw|nude|naked|sexy|gun|rifle|pistol|lego|nike|adidas|ferrari|lamborghini|porsche|tesla|mercedes|bmw|audi|bugatti|toyota|nissan|honda|ford|harry potter|zelda|among us|roblox|halo|warhammer|transformers|godzilla|simpson|skibidi|fnaf|undertale|hello kitty|barbie|free ?fire|pubg)\b',re.I)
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
        if not 1500<f<350000 or m.get('likeCount',0)<9:continue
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
