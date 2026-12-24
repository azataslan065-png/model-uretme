import os,sys,gc,torch;torch.set_grad_enabled(False)
import aktar as A,model as M,triposplat as T
Y='cik';os.makedirs(Y,exist_ok=True);f=torch.float32;N=4096;is_=sys.argv[1]
def sil(a):
    for x in os.listdir(Y):
        if not x.split('.')[0].endswith(('_4','_8')) and (x.startswith(a) or 'onnx' not in x):os.remove(Y+'/'+x)
if is_=='adim':
    m=T.load_flow_model('ck/dit.safetensors',dtype=f);K=A.Kosul(m);S=A.Adim(m,N);n=60;f1=torch.randn(1,n,1280);f2=torch.randn(1,n,128);y=torch.zeros(1,n);k=K(f1,f2,y)
    A.yaz(K,(f1,f2,y),'kosul',['f1','f2','yan'],['kos'],{'f1':{1:'n'},'f2':{1:'n'},'yan':{1:'n'},'kos':{1:'n'}},Y);A.kucult(Y,'kosul',8);sil('kosul')
    A.yaz(S,(torch.randn(1,N,16),torch.randn(1,1,5),torch.tensor([500.]),k,torch.zeros(1,N+n+1)),'adim',['z','cam','t','kos','yan'],['dz','dcam'],{'kos':{1:'n'},'yan':{1:'m'}},Y);del m,K,S;gc.collect()
    for b in(8,4):A.kucult(Y,'adim',b)
    sil('adim')
else:
    d=T.load_decoder('ck/dec.safetensors',dtype=f);p=torch.rand(1,64,3);l=torch.tensor([8]);z=torch.randn(1,N,16)
    A.yaz(A.Agac(d.octree),(p,l,z),'agac',['p','l','z'],['c'],{'p':{1:'n'},'c':{1:'n'}},Y);A.kucult(Y,'agac',8);sil('agac');A.yaz(A.Nokta(d.gs),(p,z),'nokta',['p','z'],['h'],{'p':{1:'n'},'h':{1:'n'}},Y);A.kucult(Y,'nokta',8);sil('nokta');del d
    v=T.load_vae_encoder('ck/vae.safetensors',dtype=f);A.yaz(A.Renk(v),(torch.rand(1,3,1024,1024),),'renk',['x'],['f2'],{},Y);os.rename(Y+'/renk.onnx',Y+'/renk_8.onnx');del v
    v=T.load_dinov3('ck/dino.safetensors',dtype=f);A.yaz(A.Goz(v,1024),(torch.randn(1,3,1024,1024),),'goz',['x'],['f1'],{},Y);del v;gc.collect()
    for b in(8,4):A.kucult(Y,'goz',b)
    sil('goz')
