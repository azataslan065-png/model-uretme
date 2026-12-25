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
from onnxruntime.quantization import quantize_dynamic,QuantType;import onnxruntime as O,base64
D=['a photo of a red tractor','old copper samovar','a striped lionfish','a photo of a city skyline','bonsai tree with flowers','a german shepherd dog standing','wooden rocking chair','a fire truck']
def ref(l):
    with torch.no_grad():return torch.cat([g(tk([t],padding='max_length',max_length=32,return_tensors='pt').input_ids) for t in l]).numpy()
R=ref(D);en=None;OP=['MatMul','Gemm','Gather']
for ad,op in (('hepsi',{}),('kanal',dict(per_channel=True)),('u8',dict(per_channel=True,weight_type=QuantType.QUInt8)),('dar',dict(per_channel=True,reduce_range=True)),('dar2',dict(reduce_range=True))):
    try:
        quantize_dynamic('mt.onnx',ad+'.onnx',**{'weight_type':QuantType.QInt8,'op_types_to_quantize':OP,**op});S=O.InferenceSession(ad+'.onnx');b=[float((S.run(None,{'x':tk([t],padding='max_length',max_length=32,return_tensors='np').input_ids.astype('int64')})[0][0]*R[i]).sum()) for i,t in enumerate(D)];m=min(b);print(ad,os.path.getsize(ad+'.onnx'),[round(x,3) for x in b])
        if en is None or m>en[0]:en=(m,ad)
    except Exception as e:print(ad,'hata',str(e)[:300])
os.replace(en[1]+'.onnx','cikti/metin.onnx');print('seçilen',en)
# sabit karşılaştırma cümleleri tam ağla hesaplanır
C={'neg':['a map','a diagram or chart','a logo or emblem','a page of text, a scanned document','a book cover','a drawing or sketch','an old painting','a postage stamp or coin','a screenshot','a sign with text','a portrait photo of a man','a portrait photo of a woman','a group of people','a building facade','an empty landscape','an aerial view of land','a room interior','a close-up of a texture','a museum label','an old black and white photograph','a plate of food','a factory','a microscope image'],
 'sahne':['a photo of a city skyline with many buildings','a city seen from above','a photo of a street with houses and cars','a village','a harbor with many boats','a landscape with mountains and trees','a town square','a garden or park','a farm with fields and buildings','the interior of a room with furniture','a castle on a hill with its surroundings','a miniature city model'],
 'tek':['a photo of a single object','a photo of one animal','a photo of one person','a photo of one car','a photo of one vehicle','a product photo on a plain background','a photo of a toy','a photo of a piece of furniture','a photo of a statue','a photo of a tool','a photo of an airplane','a photo of a ship','a photo of a flower or plant','a photo of a single house or building'],
 'kesik':['a close-up detail of a part of something','a cropped photo, only a part is visible','many different things together','the inside of something'],'butun':['one whole object, fully visible, centered','a full view of a single thing on a plain background','the entire body visible from the side']}
o={'d':R.shape[1]}
for k,l in C.items():
    v=ref(l);q=np.round(v*127/np.abs(v).max(1,keepdims=True)).astype('i1');o[k]=base64.b64encode(q.tobytes()).decode();o[k+'_l']=l
json.dump(o,open('cikti/olcut.json','w'))
j=json.loads(tk.backend_tokenizer.to_str())['model'];me=[a if isinstance(a,str) else ' '.join(a) for a in j['merges']];v=j['vocab']
assert v[me[0].replace(' ','')]==512;open('cikti/birlesim.txt','w').write('\n'.join(me));json.dump({t:tk(t).input_ids for t in D+["an old red tractor's wheel, 3 pcs",'Çiçekli kedi 1965 model','t-rex / dinosaur']},open('cikti/sinama.json','w'),ensure_ascii=False);json.dump(R.tolist(),open('cikti/sinama_v.json','w'));print(R.shape,len(me))
