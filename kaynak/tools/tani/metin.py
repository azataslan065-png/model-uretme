# Aramada fotoğrafları yazılana göre sıralamak için TinyCLIP'in yazı tarafı (MIT): metin.onnx + birlesim.txt
import torch,os,json,numpy as np
from transformers import CLIPModel,CLIPTokenizerFast
M='wkcn/TinyCLIP-ViT-40M-32-Text-19M-LAION400M';m=CLIPModel.from_pretrained(M).eval();tk=CLIPTokenizerFast.from_pretrained(M);os.makedirs('cikti',exist_ok=True);print(m.config.text_config)
class G(torch.nn.Module):
    def __init__(s):super().__init__();s.t=m.text_model;s.p=m.text_projection
    def forward(s,x):
        h=s.t.embeddings(input_ids=x);L=x.shape[1];k=torch.full((L,L),float('-inf')).triu(1)[None,None]
        for l in s.t.encoder.layers:
            r=h;q=l.layer_norm1(h);a=l.self_attn;B=q.shape[0];d=lambda z:z.reshape(B,L,a.num_heads,-1).transpose(1,2)
            Q,K,V=d(a.q_proj(q)),d(a.k_proj(q)),d(a.v_proj(q));w=torch.softmax(Q@K.transpose(-1,-2)*a.scale+k,-1)@V;h=r+a.out_proj(w.transpose(1,2).reshape(B,L,-1));h=h+l.mlp(l.layer_norm2(h))
        h=s.t.final_layer_norm(h);y=s.p(h[torch.arange(x.shape[0]),x.argmax(-1)]);return y/y.norm(dim=-1,keepdim=True)
g=G();x=tk(['a photo of a red tractor','a map'],padding='max_length',max_length=32,return_tensors='pt').input_ids;ref=m.get_text_features(input_ids=tk(['a photo of a red tractor'],return_tensors='pt').input_ids);ref=getattr(ref,'pooler_output',ref);ref=ref/ref.norm(dim=-1,keepdim=True)
with torch.no_grad():print('fark',(g(x)[0]-ref[0]).abs().max().item(),x[0][:12])
torch.onnx.export(g,x[:1],'mt.onnx',input_names=['x'],output_names=['y'],opset_version=17,dynamo=False)
from onnxruntime.quantization import quantize_dynamic,QuantType;import onnxruntime as O
quantize_dynamic('mt.onnx','cikti/metin.onnx',weight_type=QuantType.QInt8,op_types_to_quantize=['MatMul','Gemm','Gather'])
y=O.InferenceSession('cikti/metin.onnx').run(None,{'x':x[:1].numpy()})[0];print('benzerlik',float((y[0]*ref[0].detach().numpy()).sum()),os.path.getsize('cikti/metin.onnx'))
j=json.loads(tk.backend_tokenizer.to_str())['model'];me=[a if isinstance(a,str) else ' '.join(a) for a in j['merges']];v=j['vocab'];
# sözlük sırası: 256 bayt + 256 bayt</w> + birleşimler + 2 özel
assert v[me[0].replace(' ','')]==512,(me[0],v[me[0].replace(' ','')]);open('cikti/birlesim.txt','w').write('\n'.join(me));print(len(me),tk('eski kırmızı traktör').input_ids,tk("an old red tractor's wheel, 3 pcs").input_ids)
