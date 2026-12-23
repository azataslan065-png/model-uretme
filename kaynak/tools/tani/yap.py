import torch,json,os,sys,io,numpy as np,subprocess
sys.path.insert(0,os.path.dirname(__file__))
from etiket import R,P
from transformers import CLIPModel,CLIPProcessor
os.makedirs('cikti',exist_ok=True)
M=os.environ.get('MODEL','wkcn/TinyCLIP-ViT-40M-32-Text-19M-LAION400M')
m=CLIPModel.from_pretrained(M).eval();pr=CLIPProcessor.from_pretrained(M)
class G(torch.nn.Module):
    def __init__(s):super().__init__();s.v=m.vision_model;s.p=m.visual_projection
    def forward(s,x):
        y=s.p(s.v(pixel_values=x).pooler_output);return y/y.norm(dim=-1,keepdim=True)
g=G();torch.onnx.export(g,torch.zeros(1,3,224,224),'t.onnx',input_names=['x'],output_names=['y'],opset_version=17,dynamo=False)
from onnxruntime.quantization import quantize_dynamic,QuantType
quantize_dynamic('t.onnx','cikti/tani.onnx',weight_type=QuantType.QInt8,op_types_to_quantize=['MatMul','Gemm'])
E=[]
with torch.no_grad():
    for t,ad,en in R:
        T=pr(text=[p.format(e) for e in en for p in P],return_tensors='pt',padding=True);x=m.get_text_features(**T);x=getattr(x,'pooler_output',x);x=x/x.norm(dim=-1,keepdim=True);v=x.mean(0);E.append((v/v.norm()).numpy())
E=np.stack(E);print('boyut',E.shape,os.path.getsize('t.onnx'),os.path.getsize('cikti/tani.onnx'),'olcek',m.logit_scale.exp().item(),'lisans?',M)
q=np.round(E*127/np.abs(E).max(1,keepdims=True)).astype('i1')
import base64;json.dump({'d':E.shape[1],'l':[[t,ad,en[0]] for t,ad,en in R],'e':base64.b64encode(q.tobytes()).decode()},open('cikti/tani.json','w'),ensure_ascii=False)
