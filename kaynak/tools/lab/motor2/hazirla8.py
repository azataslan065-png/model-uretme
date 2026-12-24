# 8192 parçalı kurulum: ağırlıklar 4096'lık dosyayla aynıdır, yalnız çizge değişir. Çizgeler *_b.onnx adıyla, aynı .data dosyasını gösterecek biçimde yazılır.
import os,sys,gc,hashlib,shutil,torch,onnx;torch.set_grad_enabled(False)
import aktar as A,triposplat as T
Y='g8';os.makedirs(Y,exist_ok=True);os.makedirs('son8',exist_ok=True);f=torch.float32;N=8192
def oz(p):
    h=hashlib.sha256()
    with open(p,'rb') as d:
        for b in iter(lambda:d.read(1<<22),b''):h.update(b)
    return h.hexdigest()
eski=dict(l.split()[::-1] for l in open('SHA256.txt'))
def al(ad,bit):
    d=f'{ad}_{bit}.onnx.data';a=oz(f'{Y}/{d}')==eski.get(d);print(ad,'ağırlık dosyası aynı' if a else 'AĞIRLIK FARKLI',flush=True)
    shutil.copy(f'{Y}/{ad}_{bit}.onnx',f'son8/{ad}_{bit}_b.onnx')
    if not a:
        m=onnx.load(f'{Y}/{ad}_{bit}.onnx');onnx.save(m,f'son8/{ad}_{bit}_b.onnx',save_as_external_data=True,location=f'{ad}_{bit}_b.onnx.data')
m=T.load_flow_model('ck/dit.safetensors',dtype=f);n=60;S=A.Adim(m,N)
A.yaz(S,(torch.randn(1,N,16),torch.randn(1,1,5),torch.tensor([500.]),torch.randn(1,n,1024),torch.zeros(1,N+n+1)),'adim',['z','cam','t','kos','yan'],['dz','dcam'],{'kos':{1:'n'},'yan':{1:'m'}},Y);del m,S;gc.collect();A.kucult(Y,'adim',4);al('adim',4)
d=T.load_decoder('ck/dec.safetensors',dtype=f);p=torch.rand(1,64,3);l=torch.tensor([8]);z=torch.randn(1,N,16)
A.yaz(A.Agac(d.octree),(p,l,z),'agac',['p','l','z'],['c'],{'p':{1:'n'},'c':{1:'n'}},Y);A.kucult(Y,'agac',8);al('agac',8)
A.yaz(A.Nokta(d.gs),(p,z),'nokta',['p','z'],['h'],{'p':{1:'n'},'h':{1:'n'}},Y);A.kucult(Y,'nokta',8);al('nokta',8)
