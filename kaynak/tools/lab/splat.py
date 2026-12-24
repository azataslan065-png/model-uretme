# TripoSplat (MIT, VAST AI) denemesi: aynı fotoğraf, değişik ayar. GitHub makinesinde işlemciyle çalışır.
import sys,os,time,json,urllib.request,types
import numpy as np,torch
from PIL import Image
ad,url,cfg,out=sys.argv[1:5];par=cfg.split('-');N,B,ADIM,G=[float(x) for x in par[:4]];MOD=par[4] if len(par)>4 else '';N,B,ADIM=int(N),int(B),int(ADIM)
sys.path.insert(0,'ts');import triposplat as T
torch.set_num_threads(os.cpu_count());f=torch.float32
im=Image.open(__import__('io').BytesIO(urllib.request.urlopen(url).read())).convert('RGBA')
T._CANVAS_SIZE=B;im.putalpha(im.getchannel(3).point(lambda v:v));p=T.preprocess_image(im,None);p.save(f'{out}/{ad}_giris.webp')
g=torch.Generator().manual_seed(42);S={}
def sure(k,t):S[k]=round(time.time()-t,1);print(k,S[k],flush=True)
t=time.time();d=T.load_dinov3('ck/dino.safetensors',dtype=f);v=T.load_vae_encoder('ck/vae.safetensors',dtype=f);sure('yukle1',t)
t=time.time();c=T.encode_image(p,d,v,generator=g);del d,v;sure('kodla',t)
if 'b' in MOD:  # siyah arka plan parçalarını at: yalnız nesneyi ve hemen çevresini gösteren parçalar kalsın
    a=np.asarray(p.convert('L')).astype('f4');k=B//16;m_=torch.from_numpy(a).reshape(k,16,k,16).amax((1,3))>6;m_=torch.nn.functional.max_pool2d(m_[None,None].float(),3,1,1)[0,0].flatten()>0
    al=torch.cat([torch.ones(5,dtype=torch.bool),m_]);c={q:v_[:,al] for q,v_ in c.items()};print('parça',int(al.sum()),'/',len(al),flush=True)
t=time.time();m=T.load_flow_model('ck/dit.safetensors',dtype=f);sure('yukle2',t)
if N<8192:
    i=torch.arange(N) if 'p' in MOD else torch.randperm(8192,generator=torch.Generator().manual_seed(1))[:N].sort()[0];m.pos_pe=m.pos_pe[...,i,:].clone();m.q_token_length=N
if 'q' in MOD:  # nicemlenen Linear'da .weight bir işleve döner; mlp[0].weight.dtype okuyan gömücüler (zaman, seviye) özgün kalır
    kor={n:s for n,s in m.named_modules() if n and type(s).__name__.endswith('Embedder')}
    m=torch.ao.quantization.quantize_dynamic(m,{torch.nn.Linear},dtype=torch.qint8)
    for n,s in sorted(kor.items(),key=lambda x:x[0].count('.')):
        u,_,a=n.rpartition('.');setattr(m.get_submodule(u) if u else m,a,s)
if 'y' in MOD:  # yönlendirme yalnız ilk yarıda: adım başına ikinci hesap kalkar
    es=T.FlowEulerCfgSampler._cfg_prediction;say=[0]
    def yari(self,mo,x,t,c,n,g):
        say[0]+=1;return es(self,mo,x,t,c,n,g if say[0]<=(ADIM+1)//2 else 1)
    T.FlowEulerCfgSampler._cfg_prediction=yari
t=time.time();o=T.sample_latent(m,c,steps=ADIM,guidance_scale=G,shift=3.0,generator=g,callback=lambda a,b:print('adım',a,b,round(time.time()-t),flush=True));del m;sure('uret',t)
t=time.time();q=T.load_decoder('ck/dec.safetensors',dtype=f);r=q.decode(o['latent'],num_gaussians=131072);sure('coz',t)
open(f'{out}/{ad}_{cfg}.splat','wb').write(r.to_splat_bytes());np.save(f'{out}/{ad}_{cfg}_kam.npy',o['camera'].numpy());json.dump(S,open(f'{out}/{ad}_{cfg}.json','w'))
