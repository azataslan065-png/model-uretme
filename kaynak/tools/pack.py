import json,struct,glob,os,gzip,numpy as np
MH='/root/ext/mh/makehuman/data/';M2='/root/ext/m2m/static/assets/'
V=[];VT=[];faces={};g=None
for l in open(MH+'3dobjs/base.obj'):
    p=l.split()
    if not p: continue
    if p[0]=='v':V.append([float(x) for x in p[1:4]])
    elif p[0]=='vt':VT.append([float(x) for x in p[1:3]])
    elif p[0]=='g':g=p[1]
    elif p[0]=='f':faces.setdefault(g,[]).append([[int(y) for y in x.split('/')[:2]] for x in p[1:]])
V=np.array(V)/10;VT=np.array(VT)
KG=['body','helper-tights','helper-skirt','helper-hair','helper-l-eye','helper-r-eye','helper-l-eyelashes-1','helper-l-eyelashes-2','helper-r-eyelashes-1','helper-r-eyelashes-2','helper-upper-teeth','helper-lower-teeth','helper-tongue']
for q in KG:
    vs=sorted({c[0]-1 for f in faces[q] for c in f});print(q,vs[0],vs[-1],len(vs))
keep=sorted({c[0]-1 for q in KG for f in faces[q] for c in f})
remap=-np.ones(len(V),int);remap[keep]=range(len(keep))
sk=json.load(open(MH+'rigs/default.mhskel'))
B=sk['bones'];J=sk['joints']
# iskelet eklemleri
def h(b):return J[B[b]['head']]
def t(b):return J[B[b]['tail']]
JP={}
JP['pelvis']=h('spine05');JP['spine_01']=h('spine04');JP['spine_02']=h('spine03');JP['spine_03']=h('spine02')
JP['neck_01']=h('neck01');JP['head']=h('head');JP['head_leaf']=t('head');JP['jaw']=h('jaw');JP['jaw_leaf']=t('jaw')
for S,s in(('L','l'),('R','r')):
    JP['eye_'+s]=h('eye.'+S);JP['eye_leaf_'+s]=t('eye.'+S)
    JP['clavicle_'+s]=h('clavicle.'+S);JP['upperarm_'+s]=h('upperarm01.'+S);JP['lowerarm_'+s]=h('lowerarm01.'+S);JP['hand_'+s]=h('wrist.'+S)
    for i,n in enumerate(['thumb','index','middle','ring','pinky']):
        for k in(1,2,3):JP[f'{n}_0{k}_{s}']=h(f'finger{i+1}-{k}.{S}')
        JP[f'{n}_04_leaf_{s}']=t(f'finger{i+1}-3.{S}')
    JP['thigh_'+s]=h('upperleg01.'+S);JP['calf_'+s]=h('lowerleg01.'+S);JP['foot_'+s]=h('foot.'+S);JP['ball_'+s]=h('toe3-1.'+S);JP['ball_leaf_'+s]=t('toe3-3.'+S)
jn=list(JP);JV=[JP[n] for n in jn]
def full(D):  # tam delta -> paket (köşeler + eklemler)
    return np.concatenate([D[keep],np.array([D[v].mean(0) for v in JV])])
def tgt(f):
    D=np.zeros_like(V)
    for l in open(f):
        if l[0]=='#' or not l.strip():continue
        p=l.split();D[int(p[0])]=[float(x)/10 for x in p[1:4]]
    return D
T=MH+'targets/';M={}
AG=['child','young','old'];LV={'min':'min','avg':'average','max':'max'}
for s in('female','male'):
    for a in AG:
        race=sum(tgt(f'{T}macrodetails/{r}-{s}-{a}.target') for r in('african','asian','caucasian'))/3
        for m in LV:
            for w in LV:
                M[f'u_{s}_{a}_{m}_{w}']=race+tgt(f'{T}macrodetails/universal-{s}-{a}-{LV[m]}muscle-{LV[w]}weight.target')
        for hh in('min','max'):
            M[f'h_{s}_{a}_{hh}']=tgt(f'{T}macrodetails/height/{s}-{a}-averagemuscle-averageweight-{hh}height.target')
    M[f'p_{s}']=tgt(f'{T}macrodetails/proportions/{s}-young-averagemuscle-averageweight-idealproportions.target')
def d(name,f):M['d_'+name]=sum(tgt(f'{T}{x}.target') for x in f)
def two(name,base,dec='decr',inc='incr'):
    for k,x in(('-',dec),('+',inc)):
        c=[f'{base}-{x}'] if os.path.exists(f'{T}{base}-{x}.target') else [base.replace('/','/l-',1)+'-'+x,base.replace('/','/r-',1)+'-'+x]
        d(name+k,c)
for n in('oval','round','square','rectangular','triangular','invertedtriangular','diamond'):d('head_'+n,[f'head/head-{n}'])
two('head_fat','head/head-fat')
for n,b in dict(nose_w='nose/nose-scale-horiz',nose_h='nose/nose-scale-vert',nose_d='nose/nose-scale-depth',nose_hump='nose/nose-hump',nose_bridge='nose/nose-width1',nose_nostril='nose/nose-nostrils-width',eye_size='eyes/eye-scale',eye_open='eyes/eye-height2',ear_size='ears/ear-scale',ear_wing='ears/ear-wing',mouth_w='mouth/mouth-scale-horiz',lip_up='mouth/mouth-upperlip-volume',lip_lo='mouth/mouth-lowerlip-volume',lip_uph='mouth/mouth-upperlip-height',lip_loh='mouth/mouth-lowerlip-height',chin_w='chin/chin-width',chin_p='chin/chin-prominent',jaw='chin/chin-bones',cheek_b='cheek/cheek-bones',cheek_v='cheek/cheek-volume',neck='neck/neck-scale-horiz',neck2='neck/neck-double',shoulder='measure/measure-shoulder-dist',waist='measure/measure-waist-circ',hips='measure/measure-hips-circ',legs='measure/measure-upperleg-height',legs2='measure/measure-lowerleg-height',vshape='torso/torso-vshape',belly='stomach/stomach-tone').items():two(n,b)
two('nose_tip','nose/nose-point','down','up');two('eye_tilt','eyes/eye-corner2','down','up');two('eye_dist','eyes/eye-trans','in','out');two('brow_ang','eyebrows/eyebrows-angle','down','up');two('brow_h','eyebrows/eyebrows-trans','down','up')
d('ear_pointed',['ears/l-ear-shape-pointed','ears/r-ear-shape-pointed'])
# ağırlıklar
W=json.load(open(MH+'rigs/default_weights.mhw'))['weights'];par={k:v['parent'] for k,v in B.items()}
def anc(b,a):
    while b:
        if b==a:return True
        b=par[b]
    return False
def mp(b):
    s=b[-1].lower() if b[-2:] in('.L','.R') else ''
    n=b[:-2] if s else b
    if n.startswith('finger'):
        i=int(n[6]);k=int(n[8]);return f"{['thumb','index','middle','ring','pinky'][i-1]}_0{k}_{s}"
    if n.startswith(('metacarpal','wrist')):return 'hand_'+s
    if n.startswith('lowerarm'):return'lowerarm_'+s
    if n.startswith('upperarm'):return'upperarm_'+s
    if n.startswith(('clavicle','shoulder')):return'clavicle_'+s
    if n.startswith('upperleg'):return'thigh_'+s
    if n.startswith('lowerleg'):return'calf_'+s
    if n=='foot':return'foot_'+s
    if n.startswith('toe'):return'ball_'+s
    if n in('root','pelvis','spine05'):return'pelvis'
    if n=='eye':return'eye_'+s
    if n=='breast':return'spine_03'
    if n in('spine04',):return'spine_01'
    if n=='spine03':return'spine_02'
    if n in('spine02','spine01'):return'spine_03'
    if n.startswith('neck'):return'neck_01'
    if anc(b,'jaw'):return'jaw'
    if anc(b,'head'):return'head'
    raise Exception(b)
bn=jn;wm=np.zeros((len(V),len(bn)))
for b,l in W.items():
    c=bn.index(mp(b))
    for i,w in l:wm[i,c]+=w
wm=wm[keep]
# ağırlıksız yardımcı köşeler: en yakın gövde
z=np.where(wm.sum(1)<1e-4)[0]
from scipy.spatial import cKDTree
kt=cKDTree(V[:13380]);
if len(z):wm[z]=wm[kt.query(V[np.array(keep)[z]])[1]]
o=np.argsort(-wm,1)[:,:4];ww=np.take_along_axis(wm,o,1);ww/=ww.sum(1,keepdims=True)
print('agirliksiz',len(z))
# maske: MH kemik ağırlığı ve hedeflerden
def mw(*ns):
    a=np.zeros(len(V))
    for n in ns:
        for i,w in W.get(n,[]):a[i]+=w
    return a[keep]
def mag(f):
    a=np.linalg.norm(sum(tgt(T+x+'.target') for x in f),axis=1)[keep];return a/a.max()
masks=dict(
 lip=np.clip(np.maximum.reduce([mag([f'mouth/mouth-{q}lip-{w}-incr']) for q in('upper','lower') for w in('volume','width')])**.6,0,1),
 brow=mag(['eyebrows/eyebrows-trans-up']),nose=mag(['nose/nose-volume-incr']),cheek=mag(['cheek/l-cheek-volume-incr','cheek/r-cheek-volume-incr']),
 ear=mag(['ears/l-ear-scale-incr','ears/r-ear-scale-incr']),jaw=mw('jaw','special04','oris06.L','oris06.R','oris07.L','oris07.R','oris02','oris01'),head=mw(*[b for b in B if anc(b,'head')]))
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
_p=V[keep];masks['ear']=ss(.062,.072,np.abs(_p[:,0]))*ss(.668,.676,_p[:,1])*ss(.742,.735,_p[:,1])*ss(.012,.024,_p[:,2])*ss(.096,.088,_p[:,2])*(mw(*[b for b in B if anc(b,'head')])>.5)
arr=[];hdr={}
off=0;blob=b''
def add(n,a):
    global blob
    a=np.ascontiguousarray(a);pad=(-len(blob))%4;blob+=b'\0'*pad
    hdr[n]=dict(o=len(blob),n=a.size,t=str(a.dtype));blob+=a.tobytes()
base=np.concatenate([V[keep],np.array([V[v].mean(0) for v in JV])]).astype('f4')
nv=len(keep);add('pos',base)
# uv: köşe-yüz
fg={'body':['body'],'tights':['helper-tights'],'skirt':['helper-skirt'],'hair':['helper-hair'],'lash':['helper-l-eyelashes-1','helper-l-eyelashes-2','helper-r-eyelashes-1','helper-r-eyelashes-2'],'teeth':['helper-upper-teeth','helper-lower-teeth'],'tongue':['helper-tongue'],'eye':['helper-l-eye','helper-r-eye']}
for n,gs in fg.items():
    F=[f for q in gs for f in faces[q]]
    F=[f if len(f)==4 else f+[f[2]] for f in F]
    add('f_'+n,np.array([[remap[c[0]-1] for c in f] for f in F],'u2'));add('t_'+n,np.array([[c[1]-1 for c in f] for f in F],'u2'))
add('uv',VT.astype('f4'));add('wi',o.astype('u1'));add('ww',np.round(ww*255).astype('u1'))
for k,a in masks.items():add('m_'+k,np.round(np.clip(a,0,1)*255).astype('u1'))
mt={}
ao=np.ones(nv);ao[:13380]=np.load('data/ao.npy');add('m_ao',np.round(ao*255).astype('u1'))
for k,D in M.items():
    F=full(D);s=np.abs(F).max();q=np.round(F/s*32767).astype('i2')
    nz=np.where(np.abs(q).max(1)>0)[0]
    def pl(a):
        a=np.diff(a.astype('i4'),axis=1,prepend=0).astype('i2').view('u2').reshape(-1);z=((a.astype('i4')<<1)^-(a.astype('i4')>>15)).astype('u2')
        return np.concatenate([(z>>8).astype('u1'),(z&255).astype('u1')])
    q=np.round(F/s*min(32767,max(400,s/2e-5))).astype('i2');SC=min(32767,max(400,s/2e-5))
    nz=np.where(np.abs(q).max(1)>0)[0]
    if len(nz)<.6*len(q):
        add('x_'+k,nz.astype('u2'));add('y_'+k,pl(q[nz].T))
    else:add('y_'+k,pl(q.T))
    s=s/SC
    mt[k]=float(s)
json_h=dict(a=hdr,morph=mt,bones=jn,nv=nv)
# rigler
def glb(p):
    b=open(p,'rb').read();l=struct.unpack('<I',b[12:16])[0];return json.loads(b[20:20+l]),b[28+l:]
def acc(j,b,i):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];n={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']];s=v.get('byteStride',4*n);o=v.get('byteOffset',0)+a.get('byteOffset',0)
    return np.array([np.frombuffer(b,'<f4',n,o+k*s) for k in range(a['count'])])
RC=dict(
 human={'Idle':'idle-a','Walk':'walk','Run':'jog','Sprint':'sprint','Jump':'jump-2','Fall':'freefall','Sit':'sitting-enter','Stand':'sitting-exit','Attack':'punch-cross','Block':'defend','Die':'death-a','Dance':'dance-charleston','Wave':'greeting','Turn':'turn-left-180','Pick Up':'pick-up','Push':'push','Pull':'rope-pull','SitIdle':'sitting-idle','Kick':'kick-roundhouse','Sword':'sword-attack','Clap':'clapping','Victory':'victory','Talk':'idle-talking','Crouch':'crouch-walk'},
 fox={'Idle':'idle','Walk':'walk','Trot':'trot','Run':'run','Jump':'jump','Fall':'fall','Sit':'sit','Attack':'bite','Die':'death','Sleep':'sleep','Play':'play-bow'},
 bird={'Idle':'idle','Walk':'walk','Flap':'flap','Glide':'glide','Hop':'hop','Take Off':'take-off','Land':'land','Die':'death'},
 shark={'Idle':'idle','Swim':'swim-horizontal','Attack':'bite','Die':'dead-floating'},
 kaiju={'Idle':'idle','Walk':'walk','Attack':'attack','Roar':'roar','Tail':'tail-attack','Die':'death'},
 dragon={'Idle':'idle','Walk':'walk','Fly':'fly-flap','Glide':'fly-glide','Attack':'attack','Roar':'roar','Die':'death'},
 spider={'Idle':'idle','Walk':'walk','Attack':'attack','Jump':'jump','Die':'death'},
 snake={'Idle':'idle','Move':'sidewinding','Attack':'bite','Die':'death'})
rigs={};CL=json.load(open('data/clips.json'))
for r,cs in RC.items():
    j,b=glb(f'{M2}{r}/skeleton.glb');N=j['nodes'];pr={c:i for i,x in enumerate(N) for c in x.get('children',[])}
    order=[]
    def walk(i):
        order.append(i)
        for c in N[i].get('children',[]):walk(c)
    for i in range(len(N)):
        if i not in pr:walk(i)
    names=[N[i]['name'] for i in order]
    R=dict(b=[[N[i]['name'],order.index(pr[i]) if i in pr else -1,[round(x,5) for x in N[i].get('translation',[0,0,0])],[round(x,6) for x in N[i].get('rotation',[0,0,0,1])],[round(x,5) for x in N[i].get('scale',[1,1,1])]] for i in order],c={})
    for cn,f in cs.items():
        dur=0;tr={}
        for nm,pt,tm,vv in CL[r+'/'+f]:
            pt={'quaternion':'rotation','position':'translation'}.get(pt,pt);tm=np.array(tm);tr[(nm,pt)]=(tm,np.array(vv).reshape(len(tm),-1));dur=max(dur,tm[-1])
        n=max(2,int(round(dur*24))+1);ts=np.linspace(0,dur,n);cl=dict(d=round(float(dur),4),n=n,q=[],p=[])
        qs=[];ps=[]
        for bi,nm in enumerate(names):
            if(nm,'rotation')in tr:
                tm,vv=tr[(nm,'rotation')];vv=vv.copy()
                for k in range(1,len(vv)):
                    if vv[k]@vv[k-1]<0:vv[k]*=-1
                q=np.stack([np.interp(ts,tm,vv[:,x]) for x in range(4)],1);q/=np.linalg.norm(q,axis=1,keepdims=True)
                rest=np.array(R['b'][bi][3])
                if np.abs(q-q[0]).max()>2e-4 or min(np.abs(q[0]-rest).max(),np.abs(q[0]+rest).max())>1e-3:cl['q'].append(bi);qs.append(q)
            if(nm,'translation')in tr:
                tm,vv=tr[(nm,'translation')];q=np.stack([np.interp(ts,tm,vv[:,x]) for x in range(3)],1)
                if nm in('root','pelvis','hips'):cl['p'].append(bi);ps.append(q)
            if(nm,'scale')in tr and np.abs(tr[(nm,'scale')][1]-1).max()>.02 and nm!='Armature':print('olcek',r,cn,nm,np.abs(tr[(nm,'scale')][1]-1).max())
        add(f'cq_{r}_{cn}',np.round(np.array(qs)*32767).astype('i2'));add(f'cp_{r}_{cn}',np.array(ps).astype('f4'));R['c'][cn]=cl
    rigs[r]=R
LIB=dict(kedi='fox/variations/cat',kopek='fox/variations/dog',tilki='fox/variations/base',at='fox/variations/horse',panda='fox/variations/panda',kartal='bird/variations/eagle',marti='bird/variations/seagull',kopekbaligi='shark/variations/shark',balina='shark/variations/whale',trex='kaiju/variations/trex',ejderha='dragon/model',orumcek='spider/model',yilan='snake/model',
 kilic='props/sword_A',balta='props/axe_A',yay='props/bow_A_withString',kalkan='props/shield_A',cekic='props/hammer_A',mizrak='props/spear_A',kurek='props/Shovel',tabanca='props/Pistol',tufek='props/Shotgun',keskin='props/Sniper',roket='props/RocketLauncher',ak='props/AK')
for k,f in LIB.items():add('lib_'+k,np.frombuffer(open(f'{M2}{f}.glb','rb').read(),'u1'))
json_h['lib']={k:(f.split('/')[0] if 'props' not in f else '') for k,f in LIB.items()}
json_h['rigs']=rigs
H=json.dumps(json_h,separators=(',',':')).encode();H+=b' '*((-len(H))%4)
out=struct.pack('<I',len(H))+H+blob
open('data/pack.bin','wb').write(out);z=gzip.compress(out,9);open('data/pack.bin.gz','wb').write(z)
print('ham',len(out)//1024,'KB gz',len(z)//1024,'KB hedef',len(M))
