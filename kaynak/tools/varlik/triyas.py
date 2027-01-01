# Çağ paketi 1 (Geç Triyas): CC0 zemin, kabuk, gökyüzü ve taranmış kaya/kütük modelleri (Poly Haven, ambientCG)
import requests,io,json,os,zipfile,subprocess,numpy as np
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2
from PIL import Image
H={'User-Agent':'model-uretme/1.0 (github.com/azataslan065-png/model-uretme)'};B=os.path.dirname(os.path.abspath(__file__));O='/tmp/v';[os.makedirs(O+'/'+k,exist_ok=True) for k in('z','g')]
def g(u):
    for i in range(4):
        try: r=requests.get(u,headers=H,timeout=240);r.raise_for_status();return r.content
        except Exception as e: h=e
    raise h
im=lambda b,m='RGB':np.asarray(Image.open(io.BytesIO(b)).convert(m),np.float32)
def yaz(ad,a,n,r,h,ao,boy=1024):
    f=lambda x:cv2.resize(x,(boy,boy),interpolation=cv2.INTER_AREA) if x.shape[0]!=boy else x
    a,n,r,h,ao=map(f,(a,n,r,h,ao));h=h-np.percentile(h,1);h=np.clip(h/max(np.percentile(h,99),1e-3)*255,0,255)
    k=lambda x,p,q:Image.fromarray(np.clip(x,0,255).astype(np.uint8)).save(f'{O}/z/{p}.webp',quality=q,method=6)
    k(a,ad+'_a',88);k(np.dstack([n[...,0],n[...,1],r]),ad+'_n',90);k(np.dstack([h,ao,h*0+255]),ad+'_h',88)
ZEMIN='brown_mud_03 brown_mud gravelly_sand coast_sand_01 damp_beach_sand dry_river_pebbles red_mud_stones red_laterite_soil_stones mud_cracked_dry_riverbed_002 mud_cracked_dry_03 dry_ground_rocks forest_ground_04 rock_face rock_boulder_dry worn_rock_natural_01 dry_riverbed_rock dark_rock dark_rock_02 dry_mud_field_001 burned_ground_01 pebble_ground_01 aerial_rocks_02 rocky_terrain_02 pine_bark japanese_cedar_bark palm_bark bark_brown_02 knotted_pine_bark'.split()
for a in ZEMIN:
    try:
        F=json.loads(g('https://api.polyhaven.com/files/'+a));t=lambda k:g((F[k]['1k'].get('jpg') or F[k]['1k']['png'])['url'])
        r=im(t('Rough'),'L') if 'Rough' in F else np.full((1024,1024),200,np.float32);h=im(t('Displacement'),'I') if 'Displacement' in F else r*0;ao=im(t('AO'),'L') if 'AO' in F else r*0+255
        yaz(a,im(t('Diffuse')),im(t('nor_gl')),r,h,ao)
    except Exception as e: print('HATA',a,repr(e))
for a in 'Lava001 Lava002 Lava004 Lava005 Moss001 Moss002 Ground048 Ground037 Ground068 Ground080 Rock035 Rock058'.split():
    try:
        z=zipfile.ZipFile(io.BytesIO(g(f'https://ambientcg.com/get?file={a}_1K-JPG.zip')));N=z.namelist();t=lambda k,m='L':next((im(z.read(n),m) for n in N if k in n and n.endswith('.jpg')),None)
        c=t('_Color','RGB');r=t('_Roughness');e=t('_Emission','RGB');h=t('_Displacement');ao=t('_AmbientOcclusion');q=np.full(c.shape[:2],255,np.float32);yaz(a,c,t('_NormalGL','RGB'),q*.8 if r is None else r,q if h is None else h,q if ao is None else ao)
        if e is not None: Image.fromarray(e.astype(np.uint8)).save(f'{O}/z/{a}_e.webp',quality=90)
    except Exception as e: print('HATA',a,repr(e))
# gökyüzü: 4k saf gökyüzü; üst yarı 8 bit sıkıştırılmış eğriyle, ışık için küçük kayan noktalı hâli ayrı
R={}
for a in 'kloofendal_misty_morning_puresky overcast_soil_puresky mud_road_puresky kloofendal_overcast_puresky kloofendal_48d_partly_cloudy_puresky qwantani_late_afternoon_puresky evening_road_01_puresky wasteland_clouds_puresky belfast_sunset_puresky kloppenheim_06_puresky kloofendal_28d_misty_puresky'.split():
    try:
        F=json.loads(g('https://api.polyhaven.com/files/'+a))['hdri']['4k'];open('/tmp/g.hdr','wb').write(g(F['hdr']['url']));x=cv2.imread('/tmp/g.hdr',cv2.IMREAD_UNCHANGED)[...,:3][...,::-1].astype(np.float32);h,w=x.shape[:2]
        L=x@np.float32([.2126,.7152,.0722]);th=(np.arange(h)+.5)/h*np.pi;dw=np.sin(th)[:,None]*(np.pi/h)*(2*np.pi/w);up=np.zeros_like(L);up[:h//2]=L[:h//2];j,i=np.unravel_index(cv2.GaussianBlur(up,(0,0),6).argmax(),L.shape)
        # güneş: en parlak noktanın çevresi
        yy,xx=np.mgrid[:h,:w];dx=(xx-i+w/2)%w-w/2;ang=np.hypot(dx*np.sin(th)[:,None]*2*np.pi/w,(yy-j)*np.pi/h);m=(ang<.055);halka=(ang>.07)&(ang<.11);bg=np.median(x[halka],0);e=((np.maximum(x-bg,0)*m[...,None])*dw[...,None]).sum((0,1));gok=x.copy();gok[m]=np.minimum(x[m],bg*1.25+.02)
        s=max(1e-6,float(np.percentile(L[:h//2],60)));E=((x[:h//2]*0+gok[:h//2])*np.cos(th[:h//2])[:,None,None]*dw[:h//2,:,None]).sum((0,1))
        R[a]=dict(gunes=[float((i+.5)/w),float((j+.5)/h)],gunesE=e.tolist(),gokE=E.tolist(),orta=s)
        u=x[:h//2+32]/s;u=np.clip(u,0,60);c=(u/(u+1))**(1/2.2)*255;c+=np.random.default_rng(1).random(c.shape)-.5;Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save(f'{O}/g/{a}.webp',quality=88,method=6)
        k=cv2.resize(gok/s,(256,128),interpolation=cv2.INTER_AREA);k.astype(np.float16).tofile(f'{O}/g/{a}.bin');print(a,R[a])
    except Exception as e: print('HATA',a,repr(e))
json.dump(R,open(O+'/g/gok.json','w'))
M=[('fern_02',2400),('moss_01',1500),('root_cluster_01',5000),('pine_roots',6000),('tree_stump_01',5000),('tree_stump_02',4000),('dead_tree_trunk_02',5000),('dead_tree_trunk',3000),('bark_debris_01',1600),('dry_branches_medium_01',2400),('namaqualand_boulder_02',5000),('namaqualand_boulder_03',3500),('namaqualand_boulder_05',3500),('namaqualand_boulders_01',5000),('namaqualand_rocks_01',3000),('namaqualand_cliff_02',7000),('rock_07',3000),('rock_09',3000),('stone_01',1500),('rock_moss_set_01',6000),('rock_moss_set_02',6000),('sand_rocks_small_01',5000),('coast_land_rocks_04',5000),('namaqualand_boulder_06',3500)]
os.makedirs('/tmp/is',exist_ok=True);json.dump(dict(agac=[],model=[dict(i=i,but=n,nr=1) for i,n in M]),open('/tmp/secim.json','w'))
subprocess.run(f"cp -r {B}/* /tmp/is/ && cp /tmp/secim.json /tmp/is/ && cd /tmp/is && npm init -y >/dev/null && npm i --no-audit --no-fund @gltf-transform/core@4.5.1 @gltf-transform/extensions@4.5.1 @gltf-transform/functions@4.5.1 meshoptimizer@1.3.0 sharp@0.34.5 && NODE_OPTIONS=--max-old-space-size=12000 node al.mjs",shell=True,check=True)
