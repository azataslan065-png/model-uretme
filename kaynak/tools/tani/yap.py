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
def vek(l):
    with torch.no_grad():
        x=m.get_text_features(**pr(text=l,return_tensors='pt',padding=True));x=getattr(x,'pooler_output',x);x=x/x.norm(dim=-1,keepdim=True);v=x.mean(0);return (v/v.norm()).numpy()
CAN={'insan','dino','dort','kus','balik','yilan','orumcek','bocek'};ON=[];AR=[];YZ=[];PR=[]
for t,ad,en in R:
    e=en[0]
    YZ.append(vek([f'the face of a {e} looking straight at the camera, both eyes visible.',f'front view of the head of a {e}, symmetrical face.',f'a {e} staring at the viewer.']));PR.append(vek([f'the head of a {e} in side profile, one eye visible.',f'side view of the head of a {e} looking to the side.',f'profile of a {e} head.']))
    if t in CAN:ON.append(vek([f'the head and face of a {e}.',f'a close-up of the face of a {e}, eyes and mouth.',f'a cropped photo of the head of a {e}.']));AR.append(vek([f'the tail and hind legs of a {e}.',f'the rear end of a {e}, rump and tail.',f'a cropped photo of the back half of a {e}.']))
    else:ON.append(vek([f'the front of a {e}, headlights and windshield.',f'a cropped photo of the front end of a {e}.']));AR.append(vek([f'the rear of a {e}, tail lights and trunk.',f'a cropped photo of the back end of a {e}.']))
Q=lambda A:base64.b64encode(np.round(np.stack(A)*127/np.abs(np.stack(A)).max(1,keepdims=True)).astype('i1').tobytes()).decode()
import base64
E=np.stack(E);print('boyut',E.shape,os.path.getsize('t.onnx'),os.path.getsize('cikti/tani.onnx'),'olcek',m.logit_scale.exp().item(),'lisans?',M)
q=np.round(E*127/np.abs(E).max(1,keepdims=True)).astype('i1')
import base64;json.dump({'yz':Q(YZ),'pr':Q(PR),'on':Q(ON),'ar':Q(AR),'d':E.shape[1],'l':[[t,ad,en[0]] for t,ad,en in R],'e':base64.b64encode(q.tobytes()).decode()},open('cikti/tani.json','w'),ensure_ascii=False)
