# Gezme bölümü varlıkları (hepsi CC0): gök HDRI -> güneş ayrılmış ışık küpü verisi + arka plan, dokular, küçük modeller, gerçek sokak referans kareleri
import requests,io,json,os,subprocess,numpy as np
from PIL import Image
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1';import cv2
H={'User-Agent':'model-uretme/1.0 (github.com/azataslan065-png/model-uretme)'};B=os.path.dirname(os.path.abspath(__file__))
def g(u):
    for i in range(4):
        try:
            r=requests.get(u,headers=H,timeout=300);r.raise_for_status();return r
        except Exception as e:h=e
    raise h
api=lambda a:g('https://api.polyhaven.com/files/'+a).json()
os.makedirs('/tmp/v/gok',exist_ok=True);os.makedirs('/tmp/v/ref',exist_ok=True);os.makedirs('/tmp/v/d',exist_ok=True);R={}
for ad,k in(('gun','kloofendal_48d_partly_cloudy_puresky'),('aksam','qwantani_dusk_2_puresky'),('gece','kloppenheim_02_puresky'),('kapali','kloofendal_overcast_puresky')):
    try:
        F=api(k)['hdri'];open('/tmp/a.hdr','wb').write(g(F['4k']['hdr']['url']).content);a=cv2.imread('/tmp/a.hdr',cv2.IMREAD_UNCHANGED)[:,:,::-1].astype(np.float32);h,w=a.shape[:2];ham=a.copy()
        th=(np.arange(h)+.5)/h*np.pi;dw=np.sin(th)[:,None]*(np.pi/h)*(2*np.pi/w)*np.ones((1,w));L=a@np.array([.2126,.7152,.0722],np.float32);u=L[:h//2]
        i=np.unravel_index(np.argmax(cv2.GaussianBlur(u,(0,0),4)),u.shape);v=lambda y,x:np.array([np.sin((y+.5)/h*np.pi)*np.cos(((x+.5)/w-.5)*2*np.pi),np.cos((y+.5)/h*np.pi),np.sin((y+.5)/h*np.pi)*np.sin(((x+.5)/w-.5)*2*np.pi)])
        d=v(*i);X=(np.arange(w)+.5)/w*2*np.pi-np.pi;D=np.stack([np.sin(th)[:,None]*np.cos(X)[None],np.repeat(np.cos(th)[:,None],w,1),np.sin(th)[:,None]*np.sin(X)[None]],-1);c=(D@d)
        m=c>np.cos(np.radians(4));ha=(c>np.cos(np.radians(9)))&~m&(D[...,1]>0);cev=np.median(ham[ha],0) if ha.any() else np.zeros(3);fz=np.clip(a-cev*1.6,0,None)*m[...,None];gE=(fz*dw[...,None]).sum((0,1));a=a-fz
        sE=(a[:h//2]*(dw[:h//2]*np.cos(th[:h//2])[:,None])[...,None]).sum((0,1));R[ad]={'kaynak':k,'yon':d.tolist(),'gunesE':gE.tolist(),'gokE':sE.tolist(),'ufuk':a[int(h*.47):h//2].mean((0,1)).tolist(),'tepe':a[:h//6].mean((0,1)).tolist(),'enust':float(L.max())}
        s=cv2.resize(a,(256,128),interpolation=cv2.INTER_AREA);s[...].astype(np.float16).tofile(f'/tmp/v/gok/{ad}.bin')
        nrm=float(sE@np.array([.2126,.7152,.0722]))/np.pi;R[ad]['olcu']=nrm;M=24.;q=np.log2(np.clip(a/nrm,0,M)*8+1)/np.log2(M*8+1);r=np.random.default_rng(1).random(q.shape)-.5;im=Image.fromarray(np.clip(q*255+.5+r*.8,0,255).astype(np.uint8)[:int(h*.53)]);im.save(f'/tmp/v/gok/{ad}.webp',quality=88,method=6);print(ad,R[ad])
    except Exception as e:print('HATA',ad,e)
json.dump(R,open('/tmp/v/gok/gok.json','w'))
for a in('concrete_pavers','square_concrete_pavers','bitumen','aerial_asphalt_01','plastered_wall_03','road_damaged_clean','asphalt_04'):
    try:
        F=api(a)
        for k,ad,q in(('Diffuse','r',86),('nor_gl','n',90),('Rough','p',82)):
            m=Image.open(io.BytesIO(g(F[k]['1k']['jpg']['url']).content)).convert('L' if ad=='p' else 'RGB');m=m.resize((512,512),Image.LANCZOS) if ad=='p' else m;m.save(f'/tmp/v/d/{a}_{ad}.webp',quality=q)
    except Exception as e:print('HATA',a,e)
def bak(im,yaw,pit,fov,W,Hh):
    h,w=im.shape[:2];f=.5*Hh/np.tan(np.radians(fov)/2);x,y=np.meshgrid(np.arange(W)-W/2+.5,np.arange(Hh)-Hh/2+.5);d=np.stack([x,-y,np.full_like(x,f)],-1);d/=np.linalg.norm(d,axis=-1,keepdims=True);p=np.radians(pit);Y=d[...,1]*np.cos(p)+d[...,2]*np.sin(p);Z=-d[...,1]*np.sin(p)+d[...,2]*np.cos(p);t=np.arctan2(d[...,0],Z)+np.radians(yaw)
    return cv2.remap(im,(((t/(2*np.pi)+.5)%1)*w).astype(np.float32),((.5-np.arcsin(np.clip(Y,-1,1))/np.pi)*h).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
for k in('urban_street_01','urban_street_03','urban_street_04','wide_street_01','wide_street_02','german_town_street','modern_evening_street','neuer_zollhof','highway_bridge_sunset','crosswalk','konigsallee','stuttgart_suburbs','vatican_road'):
    try:
        F=api(k);u=(F.get('tonemapped') or {}).get('url') or F['hdri']['4k']['hdr']['url'];b=g(u).content;im=cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_COLOR);im=im if im.shape[1]<=8192 else cv2.resize(im,(8192,4096),interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'/tmp/v/ref/{k}.jpg',np.hstack([bak(im,y,-3,62,720,900) for y in(-180,-108,-36,36,108)]),[1,84])
    except Exception as e:print('HATA',k,e)
s=json.load(open(B+'/secim.json'));s2={**s,'agac':[],'model':[{'i':'utility_box_02','but':900},{'i':'concrete_road_barrier','but':500},{'i':'water_manhole_cover','but':300},{'i':'street_lamp_02','but':900}]};os.makedirs('/tmp/is',exist_ok=True);subprocess.run(f'cp -r {B}/* /tmp/is/',shell=True);json.dump(s2,open('/tmp/is/secim.json','w'))
subprocess.run('cd /tmp/is && npm init -y >/dev/null && npm i --no-audit --no-fund @gltf-transform/core@4.5.1 @gltf-transform/extensions@4.5.1 @gltf-transform/functions@4.5.1 meshoptimizer@1.3.0 sharp@0.34.5 && node al.mjs',shell=True)
