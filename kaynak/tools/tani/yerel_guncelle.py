# etiket.py'deki listeyi torch olmadan, uygulamanın kendi yazı ağıyla (dist/ort/metin.onnx) data/tani/tani.json'a işler.
import json,base64,numpy as np,onnxruntime as ort,re,os,sys
from importlib import util
K=os.path.join(os.path.dirname(__file__),'..','..')
sp=util.spec_from_file_location('e',os.path.join(K,'tools/tani/etiket.py'));e=util.module_from_spec(sp);sp.loader.exec_module(e)
M=open(K+'/data/tani/birlesim.txt').read().split('\n')
B=list(range(33,127))+list(range(161,173))+list(range(174,256));C=B[:];n=0
for b in range(256):
    if b not in B:B.append(b);C.append(256+n);n+=1
H={b:chr(c) for b,c in zip(B,C)};V={}
for i,c in enumerate(C):V[chr(c)]=i;V[chr(c)+'</w>']=256+i
for i,m in enumerate(M):V[m.replace(' ','')]=512+i
rank={tuple(m.split(' ')):i for i,m in enumerate(M)}
def bpe(t):
    w=list(t[:-1])+[t[-1]+'</w>']
    while len(w)>1:
        m,i=min((rank.get((w[i],w[i+1]),1e9),i) for i in range(len(w)-1))
        if m==1e9:break
        w[i:i+2]=[w[i]+w[i+1]]
    return w
def tok(s):
    ids=[512+len(M)]
    for t in re.findall(r"'s|'t|'re|'ve|'m|'ll|'d|[^\W\d_]+|\d|[^\s\w]+",s.lower()):ids+=[V[x] for x in bpe(''.join(H[b] for b in t.encode()))]
    ids=ids[:31]+[513+len(M)];return ids+[0]*(32-len(ids))
T=ort.InferenceSession(K+'/data/tani/metin.onnx')
def vek(l):
    v=sum(T.run(None,{'x':np.array([tok(x)],np.int64)})[0][0] for x in l);return v/np.linalg.norm(v)
J=json.load(open(K+'/data/tani/tani.json'));d=J['d']
coz=lambda k:np.frombuffer(base64.b64decode(J[k]),np.int8).reshape(-1,d)
eski={x[1]:i for i,x in enumerate(J['l'])};O={k:coz(k) for k in ('on','ar','yz','pr')}
q=lambda v:np.round(v*127/np.abs(v).max()).astype(np.int8)
CAN={'insan','dino','dort','kus','balik','yilan','orumcek','bocek'};Y={k:[] for k in ('e','on','ar','yz','pr')}
for t,ad,en in e.R:
    Y['e'].append(q(vek([p.format(x) for x in en for p in e.P])));i=eski.get(ad);a=en[0]
    if i is not None:
        for k in O:Y[k].append(O[k][i])
        continue
    Y['yz'].append(q(vek([f'the face of a {a} looking straight at the camera, both eyes visible.',f'front view of the head of a {a}, symmetrical face.',f'a {a} staring at the viewer.'])))
    Y['pr'].append(q(vek([f'the head of a {a} in side profile, one eye visible.',f'side view of the head of a {a} looking to the side.',f'profile of a {a} head.'])))
    if t in CAN:on=[f'the head and face of a {a}.',f'a close-up of the face of a {a}, eyes and mouth.',f'a cropped photo of the head of a {a}.'];ar=[f'the tail and hind legs of a {a}.',f'the rear end of a {a}, rump and tail.',f'a cropped photo of the back half of a {a}.']
    else:on=[f'the front of a {a}, headlights and windshield.',f'a cropped photo of the front end of a {a}.'];ar=[f'the rear of a {a}, tail lights and trunk.',f'a cropped photo of the back end of a {a}.']
    Y['on'].append(q(vek(on)));Y['ar'].append(q(vek(ar)))
for k in Y:J[k]=base64.b64encode(np.stack(Y[k]).tobytes()).decode()
J['l']=[[t,ad,en[0]] for t,ad,en in e.R]
json.dump(J,open(K+'/data/tani/tani.json','w'),ensure_ascii=False);print('etiket',len(J['l']))
