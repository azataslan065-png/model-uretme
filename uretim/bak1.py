import sys;sys.path.insert(0,'/root/fab')
from fb import *;import mh
T=mh.K+'textures/'
ozet=json.load(open(mh.K+'catalog.json'));L=[x['id'] for x in ozet['outfits']+ozet['shoes']+ozet['hats']+ozet['hair']]
A=int(sys.argv[1]);B=int(sys.argv[2])
temiz();dunya(1.);F,FU,UV=mh.govde();W=[]
for k,i in enumerate(L[A:B]):
    kd='female' in i or i in('mindfront_kimono',) or 'dress' in i or ('toigo' in i and 'male_' not in i and 'suit_with' not in i)
    P=mh.sekil('female' if kd else 'male',30,.55,.5,.5);tur=next(t for t in('outfit','shoes','hair','hat') if os.path.exists(f'{mh.K}proxies/{t}_{i}.pack')) if any(os.path.exists(f'{mh.K}proxies/{t}_{i}.pack') for t in('outfit','shoes','hair','hat')) else None
    if not tur: print('paket yok',i);continue
    m,a,v=mh.giydir(P,f'{tur}_{i}');q=m['material'];dx=np.array([k%9*1.1,0,0])+[0,0,-(k//9)*0];dy=-(k//9)*2.3
    f=np.split(a['faceVerts'],np.cumsum(a['faceSizes'])[:-1]);fu=np.split(a['faceUVs'],np.cumsum(a['faceSizes'])[:-1])
    mt=dokulu(i,T+q['diffuse'],T+q['normal'] if q.get('normal') else None,q['roughness'],alfa=False if q['alpha']=='opaque' else 'kes',cift=True)
    ag(i,v/10+dx+[0,dy,0],f,a['uvs'].reshape(-1,2),fu,mt)
    sil=np.zeros(len(P),bool);sil[a.get('deleteVerts',[])]=1;g=(F.max(1)<13380)&~sil[F].all(1);sk=dokulu('s'+i,T+('skin_young_caucasian_female.jpg' if kd else 'skin_young_caucasian_male.jpg'),None,.5)
    if tur!='shoes': ag('g'+i,P/10+dx+[0,dy,0],F[g],UV,FU[g],sk)
    print(k+A,i,tur,len(f),q['alpha'],sorted(k_ for k_ in q if k_ not in('name','color')))
kamera((0,4),18,oran=1.6);ciz(sys.argv[3],1900,1190 if B-A>9 else 640,16)
