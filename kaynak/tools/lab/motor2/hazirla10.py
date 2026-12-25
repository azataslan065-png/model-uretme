# Yalnız nokta çözücü: 8192 noktaya kadar az bellekle (262 bin parçacık, çizim iki kat sık). Kalanı hazirla9.py ile aynıdır.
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
d=T.load_decoder('ck/dec.safetensors',dtype=f);p=torch.rand(1,64,3);D.kur(8192)
import numpy as np,onnxruntime as O,resource
for N,u in((4096,''),(8192,'_b')):
    nb('agac'+u,8,A.Agac(d.octree),(p,torch.tensor([8]),torch.randn(1,N,16)),['p','l','z'],['c'],{'p':{1:'n'},'c':{1:'n'}},['agac_8']);nb('nokta'+u,8,A.Nokta(d.gs),(p,torch.randn(1,N,16)),['p','z'],['h'],{'p':{1:'n'},'h':{1:'n'}},['nokta_8'])
for n in(4096,8192):
    r=np.random.default_rng(1);g={'p':r.random((1,n,3)).astype('f4'),'z':r.standard_normal((1,4096,16)).astype('f4')};os.system(f'cp {C}/nokta.onnx {E}/nokta_yeni.onnx');o=O.SessionOptions();o.enable_cpu_mem_arena=False;S=O.InferenceSession(E+'/nokta_yeni.onnx',o);y=S.run(None,g)[0];del S;print(n,'yeni tepe MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>10,flush=True)
    b=O.InferenceSession(E+'/nokta_8.onnx',o).run(None,g)[0];print(n,'fark',float(np.abs(y-b).max()),float(np.abs(b).max()),flush=True)
for n in(1,4096,8192):
    r=np.random.default_rng(2);g={'p':r.random((1,n,3)).astype('f4'),'l':np.array([8]),'z':r.standard_normal((1,4096,16)).astype('f4')};os.system(f'cp {C}/agac.onnx {E}/agac_yeni.onnx');a,b=[O.InferenceSession(E+'/'+k+'.onnx').run(None,g)[0] for k in('agac_yeni','agac_8')];print('agac',n,'fark',float(np.abs(a-b).max()),flush=True)
