# MakeHuman (CC0) verisinden insan: şekil, kıyafet, Mixamo adlı iskelet
import gzip,struct,json,numpy as np,os,re
K='/root/ext/ara/'
def oku(f):
    b=gzip.open(K+f).read();n=struct.unpack('<I',b[4:8])[0];j=json.loads(b[8:8+n]);o=8+n
    T={'Uint32Array':'<u4','Uint16Array':'<u2','Uint8Array':'u1','Float32Array':'<f4','Int16Array':'<i2','Int8Array':'i1'}
    o+=(-o)%4 if False else 0
    A={}
    for a in j['arrays']:
        A[a['name']]=np.frombuffer(b,T[a['type']],a['length'],o+a['offset']).copy()
    return j['meta'],A
_c={}
def base():
    if 'b' not in _c: _c['b']=oku('base.pack')
    return _c['b']
def hedef():
    if 't' not in _c: _c['t']=oku('targets.pack')
    return _c['t']
def katalog():
    return json.load(open(K+'catalog.json'))
def ekle(P,ad,w):
    if abs(w)<1e-4: return
    m,A=hedef();t=m['targets'].get(ad)
    if t is None:
        print('hedef yok',ad);return
    s,n,k=t
    if not n: return
    i=np.cumsum(A['idx'][s:s+n].astype(np.int64))
    d=np.stack([np.cumsum(((A[c+'lo'][s:s+n].astype(np.uint16)|(A[c+'hi'][s:s+n].astype(np.uint16)<<8)).view(np.int16)).astype(np.int64)).astype(np.int16) for c in 'xyz'],1)*k
    P[i]+=d*w
def sekil(g='male',yas=30,kas=.5,kilo=.5,boy=.5,oran=.7,irk={'caucasian':1},ek={}):
    m,A=base();P=A['positions'].reshape(-1,3).astype(np.float64).copy()
    if yas>=25: Y={'young':1-(yas-25)/65,'old':(yas-25)/65}
    else: y=max(0,(yas-12)/13);Y={'child':1-y,'young':y}
    def ucl(v,a): 
        return {f'min{a}':max(0,1-2*v),f'average{a}':1-abs(2*v-1),f'max{a}':max(0,2*v-1)}
    Kz,W=ucl(kas,'muscle'),ucl(kilo,'weight')
    for y,wy in Y.items():
        for r,wr in irk.items(): ekle(P,f'macrodetails/{r}-{g}-{y}',wy*wr)
        for k,wk in Kz.items():
            for w,ww in W.items():
                q=wy*wk*ww
                if q<1e-4: continue
                ekle(P,f'macrodetails/universal-{g}-{y}-{k}-{w}',q)
                if boy!=.5: ekle(P,f'macrodetails/height/{g}-{y}-{k}-{w}-{"max" if boy>.5 else "min"}height',q*abs(2*boy-1))
                if oran: ekle(P,f'macrodetails/proportions/{g}-{y}-{k}-{w}-{"ideal" if oran>0 else "uncommon"}proportions',q*abs(oran))
                if g=='female': ekle(P,f'breast/{g}-{y}-{k}-{w}-averagecup-maxfirmness',q*.35)
    for a,w in ek.items(): ekle(P,a,w)
    return P
def giydir(P,ad):
    m,A=oku('proxies/'+ad+'.pack');r=A['refs'].reshape(-1,3);w=A['weights'].reshape(-1,3);o=A['offsets'].reshape(-1,3)
    s=np.ones(3)
    if m.get('scale'):
        for k,q in enumerate(m['scale']):
            if q: s[k]=abs(P[int(q[0]),k]-P[int(q[1]),k])/q[2]
    V=(P[r]*w[...,None]).sum(1)+o*s
    return m,A,V
# iskelet: 163 kemik → Mixamo
def hangi(b):
    s={'L':'Left','R':'Right'}.get(b[-1] if b[-2:-1]=='.' else '','')
    n=b.split('.')[0]
    if n in('root','pelvis'): return 'Hips'
    if n in('spine05','spine04'): return 'Spine' if n=='spine04' else 'Hips'
    if n=='spine03': return 'Spine1'
    if n in('spine02','spine01','breast'): return 'Spine2'
    if n=='neck01' or n=='neck02': return 'Neck'
    if n in('clavicle',): return s+'Shoulder'
    if n in('shoulder01',): return s+'Shoulder'
    if n.startswith('upperarm'): return s+'Arm'
    if n.startswith('lowerarm'): return s+'ForeArm'
    if n=='wrist' or n.startswith('metacarpal'): return s+'Hand'
    q=re.match(r'finger(\d)-(\d)',n)
    if q: return s+'Hand'+['Thumb','Index','Middle','Ring','Pinky'][int(q[1])-1]+q[2]
    if n.startswith('upperleg'): return s+'UpLeg'
    if n.startswith('lowerleg'): return s+'Leg'
    if n=='foot': return s+'Foot'
    if n.startswith('toe'): return s+'ToeBase'
    return 'Head'
UST={'Hips':None,'Spine':'Hips','Spine1':'Spine','Spine2':'Spine1','Neck':'Spine2','Head':'Neck'}
SIRA=['Hips','Spine','Spine1','Spine2','Neck','Head']
for s in('Left','Right'):
    for a,u in [('Shoulder','Spine2'),('Arm',s+'Shoulder'),('ForeArm',s+'Arm'),('Hand',s+'ForeArm')]:
        UST[s+a]=u;SIRA.append(s+a)
    for f in('Thumb','Index','Middle','Ring','Pinky'):
        for i in(1,2,3): UST[f'{s}Hand{f}{i}']=f'{s}Hand' if i==1 else f'{s}Hand{f}{i-1}';SIRA.append(f'{s}Hand{f}{i}')
    for a,u in [('UpLeg','Hips'),('Leg',s+'UpLeg'),('Foot',s+'Leg'),('ToeBase',s+'Foot')]:
        UST[s+a]=u;SIRA.append(s+a)
def eklemler(P):
    m,A=base();J={b['name']:(P[m['joints'][b['head']]].mean(0),P[m['joints'][b['tail']]].mean(0)) for b in m['bones']}
    E={'Hips':(J['root'][0]*.35+J['spine05'][0]*.65 if 'spine05' in J else J['root'][0]),'Spine':J['spine04'][0],'Spine1':J['spine03'][0],'Spine2':J['spine02'][0],'Neck':J['neck01'][0],'Head':J['head'][0]}
    U={'Head':J['head'][1]}
    for s,k in(('L','Left'),('R','Right')):
        E[k+'Shoulder']=J['clavicle.'+s][0];E[k+'Arm']=J['upperarm01.'+s][0];E[k+'ForeArm']=J['lowerarm01.'+s][0];E[k+'Hand']=J['wrist.'+s][0]
        for f,n in enumerate(('Thumb','Index','Middle','Ring','Pinky')):
            for i in(1,2,3): E[f'{k}Hand{n}{i}']=J[f'finger{f+1}-{i}.{s}'][0]
            U[f'{k}Hand{n}3']=J[f'finger{f+1}-3.{s}'][1]
        E[k+'UpLeg']=J['upperleg01.'+s][0];E[k+'Leg']=J['lowerleg01.'+s][0];E[k+'Foot']=J['foot.'+s][0];E[k+'ToeBase']=J['foot.'+s][1];U[k+'ToeBase']=J['toe2-3.'+s][1] if 'toe2-3.'+s in J else J['foot.'+s][1]+[0,0,.6]
    return E,U
def agirlik():
    if 'w' in _c: return _c['w']
    m,A=base();ad=[hangi(b['name']) for b in m['bones']];ix=np.array([SIRA.index(a) for a in ad]);n=m['vertexCount'];M=np.zeros((n,len(SIRA)))
    v=np.repeat(np.arange(n),np.diff(A['wOff']));np.add.at(M,(v,ix[A['wBone']]),A['wVal']);M/=np.maximum(M.sum(1,keepdims=True),1e-9);_c['w']=M;return M
def govde():
    m,A=base();return A['faceVerts'].reshape(-1,4),A['faceUVs'].reshape(-1,4),A['uvs'].reshape(-1,2)
