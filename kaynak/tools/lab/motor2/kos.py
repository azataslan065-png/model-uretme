# Telefon motorunun başvuru uygulaması: yalnız numpy + onnxruntime. kos.py fotoğraf.webp ad ayar(gözbit-adımbit-adım sayısı) çıktı
import sys,os,time,json,math,gc,numpy as np,onnxruntime as O
from PIL import Image,ImageFilter
foto,ad,ayar,out=sys.argv[1:5];gb,ab,AD=[int(x) for x in ayar.split('-')[:3]];B8='b' in ''.join(ayar.split('-')[3:4]);N=8192 if B8 else 4096;S={}
def ac(a):
    if B8 and a.split('_')[0] in('adim','agac','nokta'):a+='_b'
    o=O.SessionOptions();o.intra_op_num_threads=os.cpu_count();o.enable_cpu_mem_arena=False;return O.InferenceSession(f'cik/{a}.onnx',o,providers=['CPUExecutionProvider'])
def kos(a,g,k=None):
    t=time.time();s=ac(a);t1=time.time();r=s.run(None,g);S[k or a]=[round(t1-t,1),round(time.time()-t1,1)];print(a,S[k or a],flush=True);return r
im=Image.open(foto).convert('RGBA');w,h=im.size;q=1024/min(w,h);im=im.resize((round(w*q),round(h*q)),Image.LANCZOS);im.putalpha(im.getchannel(3).filter(ImageFilter.MinFilter(3)))
a=np.asarray(im.getchannel(3));ys,xs=np.nonzero(a);cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2;y=max(xs.max()-xs.min(),ys.max()-ys.min())/2*1.2
im=im.crop((int(cx-y),int(cy-y),int(cx+y),int(cy+y))).resize((1024,1024),Image.LANCZOS);b=Image.new('RGB',(1024,1024));b.paste(im,mask=im.split()[3]);x=(np.asarray(b).astype('f4')/255).transpose(2,0,1)[None]
f1=kos(f'goz_{gb}',{'x':(x-np.array([.485,.456,.406],'f4')[:,None,None])/np.array([.229,.224,.225],'f4')[:,None,None]})[0];f2=kos('renk_8',{'x':x})[0];gc.collect()
m=(x[0].max(0).reshape(64,16,64,16).max((1,3))>6/255);m=np.pad(m,1);m=np.max([m[i:i+64,j:j+64] for i in range(3) for j in range(3)],0);ad_=int(''.join(q for q in (ayar.split('-')+['16'])[3] if q.isdigit()) or 16)
# siyah zemin parçaları atılmaz: ad_'da biri, atılanların ağırlığını taşıyarak kalır (dikkat dağılımı aynı kalsın)
al=np.r_[np.ones(5,bool),m.ravel()];ze=np.nonzero(~al)[0];se=ze[ad_//2::ad_] if ad_>0 else ze[:0];top_=al.size;ag=np.zeros(top_,'f4')
if len(se):ag[se]=math.log(len(ze)/len(se));al[se]=True
yn=ag[al][None];f1,f2=f1[:,al],f2[:,al];n=int(al.sum());print('parça',n,'zemin',len(se),'/',len(ze))
s=ac('kosul_8');k1=s.run(None,dict(f1=f1,f2=f2,yan=yn))[0];lg=math.log(top_ if ad_>0 else n);k0=s.run(None,dict(f1=f1[:,:1]*0,f2=f2[:,:1]*0,yan=np.array([[lg]],'f4')))[0];del s
r=np.random.default_rng(42);z=r.standard_normal((1,N,16)).astype('f4');cam=r.standard_normal((1,1,5)).astype('f4');T=np.linspace(1,0,AD+1);T=3*T/(1+2*T);y1=np.zeros((1,N+n+1),'f4');y1[0,N:N+n]=yn;y0=np.zeros((1,N+2),'f4');y0[0,N]=lg
t=time.time();s=ac(f'adim_{ab}');t0=time.time();S['adim_ac']=round(t0-t,1);sr=[]
for i in range(AD):
    g=dict(z=z,cam=cam,t=np.array([1000*T[i]],'f4'));t=time.time();p=s.run(None,dict(g,kos=k1,yan=y1));t1=time.time();u=s.run(None,dict(g,kos=k0,yan=y0));sr.append([round(t1-t,1),round(time.time()-t1,1)]);print(i,sr[-1],flush=True);d=float(T[i]-T[i+1]);z=z-(3*p[0]-2*u[0])*d;cam=cam-(3*p[1]-2*u[1])*d
S['adim']=sr;S['adim_top']=round(time.time()-t0);del s;gc.collect()
# sekizli ağaç: dağılıma göre nokta yerleri
P=int(os.environ.get('NOKTA','4096'));s=ac('agac_8');c=np.zeros((1,3),'i8');K=np.array([P]);co=np.array([[i,j,k] for k in(0,1) for j in(0,1) for i in(0,1)]);t=time.time()
def soft(v):v=np.exp(v-v.max(-1,keepdims=True));return v/v.sum(-1,keepdims=True)
for lv in range(1,9):
    pr=soft(s.run(None,dict(p=((c+.5)/(1<<lv-1)).astype('f4')[None],l=np.array([1<<lv],'i8'),z=z))[0][0]);cd=np.minimum(np.cumsum(pr,1),1-1e-9);sy=np.zeros((len(c),8),'i8')
    for i,k in enumerate(K):np.add.at(sy[i],np.minimum(np.searchsorted(cd[i],(r.random()+np.arange(k))/k),7),1)
    ch=(c[:,None]*2+co[None]).reshape(-1,3);sy=sy.ravel();c=ch[sy>0];K=sy[sy>0]
S['agac']=round(time.time()-t,1);del s;p=((np.repeat(c,K,0)+r.random((P,3)))/256).astype('f4');h=kos('nokta_8',dict(p=p[None],z=z))[0][0]
def ri(b,n):
    v,d=0.,1.
    while n:d*=b;v+=(n%b)/d;n//=b
    return v
pe=np.arctanh((np.array([[i/32,ri(2,i),ri(3,i)] for i in range(32)])*2-1)/1.5);sp=lambda v:np.logaddexp(0,v);isp=lambda v:v+math.log(-math.expm1(-v))
xyz=np.tanh(h[:,:96].reshape(-1,32,3)+pe)*.75*sp(h[:,448:480].reshape(-1,32,1)+isp(.05));xyz=(xyz+p[:,None]).reshape(-1,3)-.5
rgb=np.clip((h[:,96:192].reshape(-1,3)*.28209479+.5)*255,0,255);sc=np.sqrt(sp(h[:,192:288].reshape(-1,3)+isp(.004))**2+.0009**2);ro=h[:,288:416].reshape(-1,4)*.1+[1,0,0,0];op=1/(1+np.exp(-(h[:,416:448].reshape(-1)+math.log(.1/.9))))
# eksen: (x, z yukarı) → (x, y yukarı)
xyz=np.stack([xyz[:,0],-xyz[:,2],xyz[:,1]],1)
def qm(a,b):w,x,y,z=a;return np.stack([w*b[:,0]-x*b[:,1]-y*b[:,2]-z*b[:,3],w*b[:,1]+x*b[:,0]+y*b[:,3]-z*b[:,2],w*b[:,2]-x*b[:,3]+y*b[:,0]+z*b[:,1],w*b[:,3]+x*b[:,2]-y*b[:,1]+z*b[:,0]],1)
ro=qm((math.sqrt(.5),math.sqrt(.5),0,0),ro);ro/=np.linalg.norm(ro,axis=1,keepdims=True)
os.makedirs(out,exist_ok=True);d=np.concatenate([xyz.astype('<f4').view('u1').reshape(-1,12),sc.astype('<f4').view('u1').reshape(-1,12),np.c_[rgb,op*255].astype('u1'),np.clip(ro*128+128,0,255).astype('u1')],1);open(f'{out}/{ad}_m{ayar}.splat','wb').write(d.tobytes())
import resource;S['bellek_mb']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>10;S['parca']=n;S['kam']=[float(q) for q in cam.ravel()];json.dump(S,open(f'{out}/{ad}_m{ayar}.json','w'));print(S)
