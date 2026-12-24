# Az bellek isteyen çizgeler (dusuk.py). Ağırlıklar yayındaki motor-2 dosyalarıyla aynıdır; çizgeler o dosyaların içindeki yerleri gösterir.
# renk: ağırlıklar renk_8.onnx içinde gömülü. renk_d.json, telefonun oradan renk_d.onnx.data dosyasını kurması için [kaynak yeri, boy, hedef yeri] tablosudur.
import os,sys,gc,hashlib,json,torch,onnx;torch.set_grad_enabled(False)
import aktar as A,dusuk as D,triposplat as T,model as M
from onnx import numpy_helper as NH
E='eski';Y='g9';C='son9';[os.makedirs(q,exist_ok=True) for q in(Y,C)];f=torch.float32
def ek(t):d={k.key:k.value for k in t.external_data};return d.get('location'),int(d.get('offset',0)),int(d.get('length',0))
def goster(t,l,o,n):
    del t.external_data[:];t.ClearField('raw_data');t.data_location=onnx.TensorProto.EXTERNAL
    for k,v in(('location',l),('offset',str(o)),('length',str(n))):e=t.external_data.add();e.key=k;e.value=v
def bag(yeni,kay,ad):  # yeni çizgenin ağırlıklarını kay.onnx.data içindeki yerlere bağla
    H={}
    for k in kay:
        d=open(f'{E}/{k}.onnx.data','rb')
        for t in onnx.load(f'{E}/{k}.onnx',load_external_data=False).graph.initializer:
            if t.external_data:l,o,n=ek(t);d.seek(o);H[hashlib.sha256(d.read(n)).digest()]=(l,o,n)
    m=onnx.load(yeni);fark=0
    for t in m.graph.initializer:
        b=NH.to_array(t).tobytes()
        if len(b)<1024:continue
        h=H.get(hashlib.sha256(b).digest())
        if h:goster(t,*h)
        else:fark+=len(b);print('  gömülü',ad,t.name,len(b))
    onnx.save(m,f'{C}/{ad}.onnx');print(ad,os.path.getsize(f'{C}/{ad}.onnx')>>10,'KB, gömülü',fark>>10,'KB',flush=True)
def nb(ad,bit,m,g,gi,ci,dy,kay):
    A.yaz(m,g,ad,gi,ci,dy,Y);A.kucult(Y,ad,bit);bag(f'{Y}/{ad}_{bit}.onnx',kay,ad)
n=60
D.kur(4101);v=T.load_dinov3('ck/dino.safetensors',dtype=f);L=len(v.blocks);x=torch.randn(1,3,1024,1024)
for i in range(4):
    g=D.GozP(v,1024,L*i//4,L*(i+1)//4,L);nb(f'goz{i+1}',4,g,(x,),['x'],['f1'],{},['goz_4']);x=torch.zeros(1,4101,1280)
del v,g;gc.collect()
m=T.load_flow_model('ck/dit.safetensors',dtype=f);y=torch.zeros(1,n)
nb('kosul',8,A.Kosul(m),(torch.randn(1,n,1280),torch.randn(1,n,128),y),['f1','f2','yan'],['kos'],{'f1':{1:'n'},'f2':{1:'n'},'yan':{1:'n'},'kos':{1:'n'}},['kosul_8'])
for N,u in((4096,''),(8192,'_b')):
    D.kur(N+4102);nb('adim'+u,4,A.Adim(m,N),(torch.randn(1,N,16),torch.randn(1,1,5),torch.tensor([500.]),torch.randn(1,n,1024),torch.zeros(1,N+n+1)),['z','cam','t','kos','yan'],['dz','dcam'],{'kos':{1:'n'},'yan':{1:'m'}},['adim_4','adim_4_b']);gc.collect()
del m;gc.collect()
d=T.load_decoder('ck/dec.safetensors',dtype=f);p=torch.rand(1,64,3);l=torch.tensor([8]);D.kur(4096)
for N,u in((4096,''),(8192,'_b')):
    z=torch.randn(1,N,16);nb('agac'+u,8,A.Agac(d.octree),(p,l,z),['p','l','z'],['c'],{'p':{1:'n'},'c':{1:'n'}},['agac_8']);nb('nokta'+u,8,A.Nokta(d.gs),(p,z),['p','z'],['h'],{'p':{1:'n'},'h':{1:'n'}},['nokta_8'])
del d;gc.collect()
v=T.load_vae_encoder('ck/vae.safetensors',dtype=f);A.yaz(D.RenkD(v),(torch.rand(1,3,1024,1024),),'renk',['x'],['f2'],{},Y);del v
m=onnx.load(Y+'/renk.onnx');B=open(E+'/renk_8.onnx','rb').read();tab=[];son=0;fark=0
for t in m.graph.initializer:
    b=NH.to_array(t).tobytes()
    if len(b)<1024:continue
    o=B.find(b)
    if o<0:fark+=len(b);print('  gömülü renk',t.name,len(b));continue
    son+=-son%4096;tab.append([o,len(b),son]);goster(t,'renk_d.onnx.data',son,len(b));son+=len(b)
onnx.save(m,C+'/renk.onnx');json.dump(tab,open(C+'/renk_d.json','w'));print('renk',os.path.getsize(C+'/renk.onnx')>>10,'KB, gömülü',fark>>10,'KB, tablo',len(tab),son>>20,'MB')
