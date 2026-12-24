# TripoSplat (MIT, VAST AI) denemesi: aynı fotoğraf, değişik ayar. GitHub makinesinde işlemciyle çalışır.
import sys,os,time,json,urllib.request,types
import numpy as np,torch
from PIL import Image
ad,url,cfg,out=sys.argv[1:5];N,B,ADIM,G=[float(x) for x in cfg.split('-')];N,B,ADIM=int(N),int(B),int(ADIM)
sys.path.insert(0,'ts');import triposplat as T
torch.set_num_threads(os.cpu_count());f=torch.float32
im=Image.open(__import__('io').BytesIO(urllib.request.urlopen(url).read())).convert('RGBA')
T._CANVAS_SIZE=B;im.putalpha(im.getchannel(3).point(lambda v:v));p=T.preprocess_image(im,None);p.save(f'{out}/{ad}_giris.webp')
g=torch.Generator().manual_seed(42);S={}
def sure(k,t):S[k]=round(time.time()-t,1);print(k,S[k],flush=True)
t=time.time();d=T.load_dinov3('ck/dino.safetensors',dtype=f);v=T.load_vae_encoder('ck/vae.safetensors',dtype=f);sure('yukle1',t)
t=time.time();c=T.encode_image(p,d,v,generator=g);del d,v;sure('kodla',t)
t=time.time();m=T.load_flow_model('ck/dit.safetensors',dtype=f);sure('yukle2',t)
if N<8192:
    i=torch.randperm(8192,generator=torch.Generator().manual_seed(1))[:N].sort()[0];m.pos_pe=m.pos_pe[...,i,:].clone();m.q_token_length=N
t=time.time();o=T.sample_latent(m,c,steps=ADIM,guidance_scale=G,shift=3.0,generator=g,callback=lambda a,b:print('adım',a,b,round(time.time()-t),flush=True));del m;sure('uret',t)
t=time.time();q=T.load_decoder('ck/dec.safetensors',dtype=f);r=q.decode(o['latent'],num_gaussians=131072);sure('coz',t)
open(f'{out}/{ad}_{cfg}.splat','wb').write(r.to_splat_bytes());np.save(f'{out}/{ad}_{cfg}_kam.npy',o['camera'].numpy());json.dump(S,open(f'{out}/{ad}_{cfg}.json','w'))
