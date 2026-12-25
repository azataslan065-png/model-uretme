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
R=ref(D)
# yalnız ağırlıklar 8 bit saklanır, hesap tam duyarlıkta yapılır: dosya küçük, sonuç aynı
import onnx;from onnx import numpy_helper as nh,helper as oh,TensorProto as TP
def kucult(g_,c_):
    M=onnx.load(g_);G=M.graph;kul={}
    for n in G.node:
        for k,i in enumerate(n.input):kul.setdefault(i,[]).append((n.op_type,k))
    yeni=[];ek=[]
    for t in list(G.initializer):
        a=nh.to_array(t)
        if a.dtype!=np.float32 or a.size<20000 or a.ndim<2:continue
        ax=0 if a.ndim==4 or any(o=='Gather' for o,_ in kul[t.name]) else a.ndim-1;d=tuple(i for i in range(a.ndim) if i!=ax);sc=np.maximum(np.abs(a).max(d),1e-9)/127;sh=[1]*a.ndim;sh[ax]=-1
        q=np.clip(np.round(a/sc.reshape(sh)),-127,127).astype('i1');n=t.name;G.initializer.remove(t);G.initializer.extend([nh.from_array(q,n+'_q'),nh.from_array(sc.astype('f4'),n+'_s'),nh.from_array(np.zeros(len(sc),'i1'),n+'_z')]);ek.append(oh.make_node('DequantizeLinear',[n+'_q',n+'_s',n+'_z'],[n],axis=ax,name='dq_'+n))
    ds=list(G.node);del G.node[:];G.node.extend(ek+ds);onnx.save(M,c_);return os.path.getsize(c_)
B=kucult('mt.onnx','cikti/metin.onnx');S=O.InferenceSession('cikti/metin.onnx');print('metin',B,[round(float((S.run(None,{'x':tk([t],padding='max_length',max_length=32,return_tensors='np').input_ids.astype('int64')})[0][0]*R[i]).sum()),4) for i,t in enumerate(D)])
class GG(torch.nn.Module):
    def __init__(s):super().__init__();s.v=m.vision_model;s.p=m.visual_projection
    def forward(s,x):y=s.p(s.v(pixel_values=x).pooler_output);return y/y.norm(dim=-1,keepdim=True)
torch.onnx.export(GG(),torch.zeros(1,3,224,224),'gt.onnx',input_names=['x'],output_names=['y'],opset_version=17,dynamo=False);B=kucult('gt.onnx','cikti/tani.onnx')
import glob;from PIL import Image
F=(glob.glob('kaynak/**/*.webp',recursive=True)+glob.glob('kaynak/**/*.jpg',recursive=True)+glob.glob('test/**/*.webp',recursive=True))[::7][:24];T,K,E=[O.InferenceSession(x) for x in('gt.onnx','cikti/tani.onnx','test/ort/tani.onnx')];ko=[]
for f in F:
    try:x=(np.asarray(Image.open(f).convert('RGB').resize((224,224))).astype('f4')/255-[.48145466,.4578275,.40821073])/[.26862954,.26130258,.27577711];x=x.transpose(2,0,1)[None].astype('f4');a,b_,c=[s.run(None,{'x':x})[0][0] for s in(T,K,E)];ko.append((float(a@b_),float(a@c)/np.linalg.norm(c)))
    except Exception as e:print(f,e)
print('goruntu',B,'yeni',np.round([k[0] for k in ko],3).tolist(),'eski',np.round([k[1] for k in ko],3).tolist())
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
