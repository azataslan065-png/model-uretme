# Hareket motoru: mocap aktarımı + IK ile anahtar kare; Mixamo adlı iskelet, 30 kare/sn, GLB
import sys;sys.path.insert(0,'/root/fab')
import numpy as np,gzip,json,struct,math,os,cv2,numba as nb
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.spatial.transform import Rotation as Ro
import mh
S_=mh.SIRA;IX={a:i for i,a in enumerate(S_)};UST=[IX[mh.UST[a]] if mh.UST[a] else -1 for a in S_];FPS=30
PI=math.pi;DEG=PI/180
R=lambda yaw=0,pit=0,rol=0:(Ro.from_euler('y',yaw,degrees=True)*Ro.from_euler('x',pit,degrees=True)*Ro.from_euler('z',rol,degrees=True)).as_matrix()
def n_(v): v=np.asarray(v,float);return v/(np.linalg.norm(v)+1e-12)
def arasi(a,b):
    """a yönünü b yönüne götüren en kısa dönme"""
    a,b=n_(a),n_(b);c=a@b
    if c>1-1e-9:return np.eye(3)
    if c<-1+1e-9: x=np.cross(a,[1,0,0]);x=x if np.linalg.norm(x)>.1 else np.cross(a,[0,0,1]);return Ro.from_rotvec(n_(x)*PI).as_matrix()
    v=np.cross(a,b);return Ro.from_rotvec(n_(v)*math.acos(np.clip(c,-1,1))).as_matrix()
def karis(A,B,t):
    """dönme matrisleri arasında küresel ara değer"""
    d=Ro.from_matrix(A.T@B).as_rotvec();return A@Ro.from_rotvec(d*t).as_matrix()
def cerc(yon,kutup):
    """x=yan, y=yon, z=kutup'a yakın ortonormal çerçeve (sütunlar)"""
    y=n_(yon);z=np.asarray(kutup,float)-y*(y@np.asarray(kutup,float));z=n_(z);return np.stack([np.cross(y,z),y,z],1)
# ---- hedef iskelet
class Isk:
    def __init__(s,boy=1.80,cins='male'):
        from insan import Insan
        k=Insan('m',boy,cins,yas=28,kas=.6,kilo=.45,boy=.55);s.J=np.array([k.E[a] for a in S_]);s.U={IX[a]:np.asarray(v) for a,v in k.U.items()};V=k.V()[:13380];s.V=V;s.W=k.W[:13380];s.F=mh.govde()[0]
        # Blender kemik eksenleri (insan GLB'leriyle aynı)
        import bpy
        k.tab=0;a=k.iskelet();C=np.array([[1,0,0],[0,0,1],[0,-1,0]],float);s.B=np.stack([C@np.array(a.data.bones[n].matrix_local)[:3,:3] for n in S_]);bpy.data.objects.remove(a)
        s.off=np.array([s.J[i]-s.J[UST[i]] if UST[i]>=0 else s.J[i] for i in range(len(S_))]);j=lambda a:s.J[IX[a]]
        s.uc={};s.len={}
        for y in('Left','Right'):
            s.len[y]=dict(ub=np.linalg.norm(j(y+'ForeArm')-j(y+'Arm')),lb=np.linalg.norm(j(y+'Hand')-j(y+'ForeArm')),ul=np.linalg.norm(j(y+'Leg')-j(y+'UpLeg')),ll=np.linalg.norm(j(y+'Foot')-j(y+'Leg')))
            s.uc[y]=dict(top=j(y+'ToeBase')-j(y+'Foot'),bil=j(y+'Foot')[1])
        s.kalca=j('Hips')[1]
        # el çerçevesi: parmak yönü ve avuç normali
        s.el={}
        for y in('Left','Right'): f=n_(j(y+'HandMiddle1')-j(y+'Hand'));w=n_(j(y+'HandIndex1')-j(y+'HandPinky1'));s.el[y]=(f,n_(np.cross(f,w))*(1 if y=='Left' else -1))
    def fk(s,G,hp):
        P=np.zeros((len(S_),3))
        for i in range(len(S_)): P[i]=hp if UST[i]<0 else P[UST[i]]+G[UST[i]]@s.off[i]
        return P
_I=None
def isk():
    global _I
    if _I is None:
        p='/root/fab/tmp/isk.npy'
        import pickle
        if os.path.exists(p): _I=pickle.load(open(p,'rb'))
        else: _I=Isk();pickle.dump(_I,open(p,'wb'))
    return _I

# ---- mocap kaynağı
UE={'Hips':'pelvis','Spine':'spine_01','Spine1':'spine_02','Spine2':'spine_03','Neck':'neck_01','Head':'head'}
for y,l in(('Left','l'),('Right','r')):
    UE.update({y+'Shoulder':'clavicle_'+l,y+'Arm':'upperarm_'+l,y+'ForeArm':'lowerarm_'+l,y+'Hand':'hand_'+l,y+'UpLeg':'thigh_'+l,y+'Leg':'calf_'+l,y+'Foot':'foot_'+l,y+'ToeBase':'ball_'+l})
    for f in('Thumb','Index','Middle','Ring','Pinky'):
        for i in(1,2,3): UE[f'{y}Hand{f}{i}']=f'{f.lower()}_0{i}_{l}'
class Kaynak:
    def __init__(s):
        b=gzip.open('/root/app/data/hareket.bin.gz').read();n=struct.unpack('<I',b[:4])[0];s.h=json.loads(b[4:4+n]);s.b=b;s.o=4+n;s.k={e['i']:e for e in s.h['k']};s.ad=s.h['kemik']['human']
        g=open('/home/claude/bak/saha-futbol/oyun/varliklar/anim/ual2.glb','rb').read();L=struct.unpack('<I',g[12:16])[0];j=json.loads(g[20:20+L]);N=j['nodes'];par={c:i for i,x in enumerate(N) for c in x.get('children',[])};ad={(x.get('name') or '').lower():i for i,x in enumerate(N)};s.T=[];s.R=[];s.par=[]
        for a in s.ad:
            if a.lower() not in ad: s.T.append([0,0,0]);s.R.append(np.eye(3));s.par.append(-1);continue
            x=N[ad[a.lower()]];s.T.append(x.get('translation',[0,0,0]));s.R.append(Ro.from_quat(x.get('rotation',[0,0,0,1])).as_matrix());p=par.get(ad[a.lower()]);pn=N[p].get('name').lower() if p is not None else None;dl=[q.lower() for q in s.ad];s.par.append(dl.index(pn) if pn in dl else -1)
        s.T=np.array(s.T,float);x0=N[ad[s.ad[0].lower()]];s.olc=np.array(x0.get('scale',[1,1,1]),float)[0];s.W0,s.P0=s._fk(s.R,s.T)
    def _fk(s,Rl,T):
        W=[None]*len(s.ad);P=np.zeros((len(s.ad),3))
        for i in range(len(s.ad)):
            p=s.par[i]
            if p<0: W[i]=Rl[i];P[i]=T[i]
            else: W[i]=W[p]@Rl[i];P[i]=P[p]+W[p]@T[i]
        return W,P
    def klip(s,ad):
        e=s.k[ad];n=e['n'];q=np.frombuffer(s.b,'<i2',(len(e['q'])*4*n+len(e['s'])*4),s.o+e['o'])/32767.;Q={k:q[j*n*4:(j+1)*n*4].reshape(n,4) for j,k in enumerate(e['q'])};o=len(e['q'])*4*n
        for j,k in enumerate(e['s']): Q[k]=np.tile(q[o+j*4:o+j*4+4],(n,1))
        P=np.frombuffer(s.b,'<i2',n*3,s.o+e['o']+(o+len(e['s'])*4)*2).reshape(n,3)/1e4 if e['p'] else None
        return e,Q,P
    def pozlar(s,ad):
        """klip → [G (dönmeler), hp] listesi, 30 fps'e örneklenmiş, süre"""
        I=isk();e,Q,P=s.klip(ad);n=e['n'];kb=s.ad.index('pelvis');GG=[];H=[];A={}
        for a in S_:
            u=UE[a];k=s.ad.index(u)
            if any(x in a for x in('Arm','Hand')):   # dinlenme yönü farkı
                ch={'Arm':'ForeArm','ForeArm':'Hand','Hand':'HandMiddle1'}
                y='Left' if a.startswith('Left') else 'Right';kk=a[len(y):]
                if kk in ch: d1=I.J[IX[y+ch[kk]]]-I.J[IX[a]];d2=s.P0[s.ad.index(UE[y+ch[kk]])]-s.P0[k]
                else:
                    m=int(kk[-1])
                    if m<3: d1=I.J[IX[a[:-1]+str(m+1)]]-I.J[IX[a]];d2=s.P0[s.ad.index(UE[a[:-1]+str(m+1)])]-s.P0[k]
                    else: d1=I.U[IX[a]]-I.J[IX[a]];d2=s.P0[k+1]-s.P0[k]
                A[a]=arasi(d1,d2)
            else: A[a]=np.eye(3)
        for f in range(n):
            Rl=[Ro.from_quat(Q[i][f]).as_matrix() if i in Q else s.R[i] for i in range(len(s.ad))];W,PP=s._fk(Rl,s.T);GG.append(np.stack([W[s.ad.index(UE[a])]@s.W0[s.ad.index(UE[a])].T@A[a] for a in S_]));H.append((s.P0[kb]/s.P0[kb][1]+(P[f] if P is not None else 0))*I.kalca)
        d=e['d'];return np.array(GG),np.array(H),d
_K=None;_kb={}
def mocap(ad):
    global _K
    if _K is None:_K=Kaynak()
    if ad not in _kb:_kb[ad]=_K.pozlar(ad)
    return _kb[ad]
def ornek(ad,t,dongu=False):
    """mocap'i t anında örnekle"""
    G,H,d=mocap(ad);n=len(G);u=t/d*(n-1)
    if dongu:u=u%(n-1)
    u=min(max(u,0),n-1-1e-6);i=int(u);f=u-i;g=np.stack([karis(G[i][k],G[i+1][k],f) for k in range(len(S_))]);return g,H[i]*(1-f)+H[i+1]*f
# ---- kanal
class Kanal:
    def __init__(s,K,dongu=0,tur='p'):
        K=sorted({round(k[0],5):k[1] for k in K}.items());t=np.array([k[0] for k in K],float);v=[np.atleast_1d(np.asarray(k[1],float)) for k in K];mm=max(len(q) for q in v);v=np.array([np.r_[q,np.zeros(mm-len(q))] for q in v])
        if len(t)==1: s.f=lambda x:v[0];return
        if dongu:
            if abs(t[-1]-t[0]-dongu)>1e-6: t=np.r_[t,t[0]+dongu];v=np.r_[v,v[:1]]
            m=len(t)-1;T=np.r_[t[:-1]-dongu,t[:-1],t[:-1]+dongu,t[0]+2*dongu];v=np.r_[v[:-1],v[:-1],v[:-1],v[:1]];t=T
        p=(PchipInterpolator if tur=='p' else CubicSpline)(t,v,axis=0);a,b=t[0],t[-1];s.f=lambda x:p(min(max(x,a),b))
    def __call__(s,t): return s.f(t)
VARS=dict(hp=[0,None,0],hr=[0,0,0],ch=[0,0,0],hd=[0,0,0],fl=[.10,0,0],fr=[-.10,0,0],al=[8,0],ar=[-8,0],kl=[0],kr=[0],el=[.12,-.93,.10],er=[.12,-.93,.10],pl=[.35,-.35,-1],pr=[.35,-.35,-1],wl=[0,0,0,0],wr=[0,0,0,0],bl=[0,0,0],br=[0,0,0],yl=[.25],yr=[.25],sl=[0,0],sr=[0,0],ml=[1],mr=[1],tl=[0],tr=[0],il=[-1],ir=[-1])
def ik(a,b,c_len,d_len,kutup):
    """iki kemikli IK: a kök, b hedef; döner: orta eklem, uç"""
    v=b-a;L=np.linalg.norm(v);M=(c_len+d_len)*.9985
    if L>M: v=v/L*M;L=M
    L=max(L,abs(c_len-d_len)+.01);u=v/ (np.linalg.norm(v)+1e-9);k=np.asarray(kutup,float);k=n_(k-u*(u@k));x=(c_len**2-d_len**2+L*L)/(2*L);h=math.sqrt(max(0,c_len**2-x*x));return a+u*x+k*h,a+u*L
def kutup_(yon,istek,dyon,dkutup,g=.55):
    """kutup yönü uzva paralelleşince ani dönmeyi önle: dinlenme kutbunun en kısa dönmüş hâliyle karıştır"""
    u=n_(yon);p=np.asarray(istek,float);p=p/(np.linalg.norm(p)+1e-9);q=p-u*(p@u);m=np.linalg.norm(q);s=arasi(dyon,u)@np.asarray(dkutup,float);s=n_(s-u*(s@u));w=(1-min(m/g,1))**1.5
    if m>1e-6 and w>0 and w<1:
        a=q/m;c=a@s;
        if c<-.999: s=n_(s+np.cross(u,s)*.05)
        d=math.acos(np.clip(c,-1,1));sg=np.sign(np.cross(a,s)@u) or 1;return Ro.from_rotvec(u*sg*d*w).as_matrix()@a
    return s if m<=1e-6 or w>=1 else q/m
def bacak(I,G,hp,y,bilek,ayR,parmak,dizac,Gk=None,diz=None):
    P=hp+G[0]@(I.J[IX[y+'UpLeg']]-I.J[0]);ln=I.len[y];sg=1 if y=='Left' else -1
    if diz is None:
        u_=n_(bilek-P);hx=G[0]@np.array([1.,0,0]);k=np.cross(u_,hx);w=max(0,float(-(G[0].T@u_)[1]));f1=G[0]@np.array([0,0,1.]);f2=ayR@np.array([0,0,1.]);p=lambda v:n_(v-u_*(v@u_));A1,A2=p(k),p(f2) if np.linalg.norm(f2-u_*(f2@u_))>.2 else p(k);tw=math.atan2(np.cross(A1,A2)@u_,A1@A2);tw=np.clip(tw,-1.2,1.2)*.5*w*np.clip((PI-abs(tw))/1.2,0,1);k=Ro.from_rotvec(u_*(tw-dizac*DEG*sg)).apply(k)
    else:k=diz
    r=I.J;d,uc=ik(P,bilek,ln['ul'],ln['ll'],k)
    a0=cerc(r[IX[y+'Leg']]-r[IX[y+'UpLeg']],[0,0,1]);b0=cerc(r[IX[y+'Foot']]-r[IX[y+'Leg']],[0,0,1]);kk=k
    G[IX[y+'UpLeg']]=cerc(d-P,kk)@a0.T;G[IX[y+'Leg']]=cerc(uc-d,kk)@b0.T;G[IX[y+'Foot']]=ayR;G[IX[y+'ToeBase']]=ayR@R(0,-parmak,0) if np.isscalar(parmak) else parmak
def kol(I,G,P,y,hedef,kutup,bilekr,yum,yay,om=(0,0),oto=True):
    """hedef dünya konumu; kutup dünya yönü (dirsek)"""
    sg=1 if y=='Left' else -1;ch=G[IX['Spine2']];s0=I.J[IX[y+'Shoulder']];c0=P[IX['Spine2']]+ch@(s0-I.J[IX['Spine2']]);v=ch.T@(hedef-(c0+ch@(I.J[IX[y+'Arm']]-s0)))
    yuk=0;on_=0
    if oto: L=I.len[y]['ub']+I.len[y]['lb'];e=v/L;yuk=np.clip((e[1]+.15)*24,-4,27);on_=np.clip(e[2]*16*(1-abs(e[1])*.4),-10,18)
    ck=ch@(Ro.from_euler('y',-sg*(on_+om[1]),degrees=True)*Ro.from_euler('z',sg*(yuk+om[0]),degrees=True)).as_matrix();G[IX[y+'Shoulder']]=ck;a=c0+ck@(I.J[IX[y+'Arm']]-s0);ln=I.len[y];r=I.J;kutup=kutup_(hedef-a,kutup,ch@n_([sg*.75,-.65,.0]),ch@n_([sg*.25,-.15,-1.]));d,uc=ik(a,hedef,ln['ub'],ln['lb'],kutup);bk=n_(np.cross([0,0,1.],[0,1,0]))
    # dinlenmede dirsek kutbu: geriye (−z), ön kol bükümü öne
    a0=cerc(r[IX[y+'ForeArm']]-r[IX[y+'Arm']],[0,0,-1]);b0=cerc(r[IX[y+'Hand']]-r[IX[y+'ForeArm']],[0,0,-1]);G[IX[y+'Arm']]=cerc(d-a,kutup)@a0.T;fg=cerc(uc-d,kutup)@b0.T;f=n_(uc-d)
    # bilek: (bükme, yana, burma); burmanın yarısı ön kola
    bu=bilekr[2]*sg;fg2=Ro.from_rotvec(f*bu*.5*DEG).as_matrix()@fg;G[IX[y+'ForeArm']]=fg2;el=Ro.from_rotvec(f*bu*DEG).as_matrix()@fg;ff,nn=I.el[y];ya=np.cross(ff,nn);el=el@Ro.from_rotvec(ya*bilekr[0]*DEG).as_matrix()@Ro.from_rotvec(nn*bilekr[1]*sg*DEG).as_matrix();G[IX[y+'Hand']]=el
    parmaklar(I,G,y,el,yum,yay)
def parmaklar(I,G,y,el,yum,yay=-1):
    ff,nn=I.el[y];sg=1 if y=='Left' else -1
    for q,f in enumerate(('Index','Middle','Ring','Pinky')):
        g=el
        yu=yay if (f=='Index' and yay>=0) else yum
        for i,m in((1,62),(2,88),(3,58)):
            e=n_((I.J[IX[f'{y}Hand{f}{i+1}']] if i<3 else I.U[IX[f'{y}Hand{f}{i}']])-I.J[IX[f'{y}Hand{f}{i}']]);ax=n_(np.cross(e,nn));g=g@Ro.from_rotvec(ax*(yu*m)*DEG).as_matrix()
            G[IX[f'{y}Hand{f}{i}']]=g
    g=el
    for i,m in((1,24),(2,34),(3,40)):
        e=n_((I.J[IX[f'{y}HandThumb{i+1}']] if i<3 else I.U[IX[f'{y}HandThumb{i}']])-I.J[IX[f'{y}HandThumb{i}']]);ax=n_(np.cross(e,nn+ff*.4));g=g@Ro.from_rotvec(ax*(max(0,yum-.15)*m)*DEG).as_matrix();G[IX[f'{y}HandThumb{i}']]=g
def govde(I,G,hr,ch,hd,M=None):
    G[0]=R(*hr) if M is None else M;
    for a,k in(('Spine',.22),('Spine1',.58),('Spine2',1.)): G[IX[a]]=G[0]@Ro.from_rotvec(Ro.from_matrix(R(*ch)).as_rotvec()*k).as_matrix()
    c=G[IX['Spine2']];h=Ro.from_matrix(R(*hd)).as_rotvec();G[IX['Neck']]=c@Ro.from_rotvec(h*.45).as_matrix();G[IX['Head']]=c@Ro.from_rotvec(h).as_matrix()
def bilek_(I,y,f,a):
    """f: ayak topu (x,yükseklik,z); a: (yaw, pitch) pitch>0 topuk kalkık"""
    top=I.uc[y]['top'];b=I.uc[y]['bil'];A=R(a[0],a[1],a[2] if len(a)>2 else 0);tb=I.J[IX[y+'ToeBase']][1];Y=R(a[0]);fz=np.array(f,float)
    if a[1]>=0: tp=fz+[0,tb,0];return tp-A@top,A
    tk=np.array([0,-b,-.045]);q=fz+[0,tb,0]-Y@top;hl=q+Y@tk;return hl-A@tk,A     # topuk üstünde
class An:
    """anahtar kareli hareket. K: {kanal:[(t,deger)...]}, tb: taban (mocap) fonksiyonu t→(G,hp) ve katman ağırlıkları"""
    def __init__(s,ad,sure,K,dongu=False,taban=None,yol=None,kat=None,gurultu=.6,son=None):
        s.ad=ad;s.d=sure;s.dongu=dongu;s.taban=taban;s.K={k:Kanal(v,sure if dongu else 0) for k,v in K.items()};s.yol=yol;s.kat=kat or {};s.g=gurultu;s.son=son
    def al(s,k,t):
        if k in s.K: return np.asarray(s.K[k](t),float)
        v=VARS[k];return np.array([I_y() if x is None else x for x in v],float)
    def hqM(s,t):
        if not getattr(s,'hq',None): return None
        T_,Q=s.hq
        from scipy.spatial.transform import Slerp,RotationSpline
        if not hasattr(s,'_sp'): s._sp=RotationSpline(T_,Ro.from_matrix(np.array(Q)))
        return s._sp(min(max(t,T_[0]),T_[-1])).as_matrix()
    def poz(s,t):
        I=isk();G=np.tile(np.eye(3),(len(S_),1,1));N=lambda i,f:s.g*math.sin(2*PI*f*t/(1 if not s.dongu else s.d)*(1 if not s.dongu else max(1,round(f*s.d)) /f)+i*1.7)
        hr=s.al('hr',t).copy();ch=s.al('ch',t).copy();hd=s.al('hd',t).copy();hp=s.al('hp',t).copy();ch[1]+=N(1,.8)*.5;hd[0]+=N(2,.5)*.7;hd[1]+=N(3,.7)*.5
        TB=s.taban(t) if s.taban else None;kt=lambda b:float(s.kat[b](t) if callable(s.kat.get(b)) else s.kat.get(b,1.))   # 1 → anahtar kare, 0 → mocap
        govde(I,G,hr,ch,hd,s.hqM(t) if 'hr' in s.K else None)
        if TB is not None:
            g0,h0=TB;w=kt('govde');hp=h0*(1-w)+hp*w if 'hp' in s.K else h0.copy()+(s.al('ho',t) if 'ho' in s.K else 0)
            for a in('Hips','Spine','Spine1','Spine2'):
                i=IX[a]
                if w<1:G[i]=karis(g0[i],G[i],w)
            wb=kt('bas')
            for a in('Neck','Head'):
                i=IX[a]
                if wb<1:G[i]=karis(g0[i],G[i],wb)
        P=I.fk(G,hp);
        for y,l in(('Left','l'),('Right','r')):
            w=kt('bacak_'+l) if TB is not None else 1.
            if TB is not None and w<1:
                for a in('UpLeg','Leg','Foot','ToeBase'): G[IX[y+a]]=g0[IX[y+a]]
            if w>0:
                m,A=bilek_(I,y,s.al('f'+l,t),s.al('a'+l,t));tb=s.al('t'+l,t)[0];pit=s.al('a'+l,t)[1];yk=s.al('f'+l,t)[1];tb=tb+max(0,pit)*np.clip(1-yk/.06,0,1);tb=max(tb,pit-math.degrees(math.asin(min(1,max(yk,0)/.072)))) if yk<.075 else tb;tb=min(tb,60)
                if w<1:
                    Pm=I.fk(G,hp);m=Pm[IX[y+'Foot']]*(1-w)+m*w;A=karis(G[IX[y+'Foot']],A,w);diz=n_(np.cross(np.cross(Pm[IX[y+'Foot']]-Pm[IX[y+'UpLeg']],Pm[IX[y+'Leg']]-Pm[IX[y+'UpLeg']]),Pm[IX[y+'Foot']]-Pm[IX[y+'UpLeg']])) if 0 else None;bacak(I,G,hp,y,m,A,float(tb),s.al('k'+l,t)[0])
                else: bacak(I,G,hp,y,m,A,float(tb),s.al('k'+l,t)[0])
        P=I.fk(G,hp);c=G[IX['Spine2']]
        for y,l,sg in(('Left','l',1),('Right','r',-1)):
            w=kt('kol_'+l) if TB is not None else 1.
            if TB is not None and w<1:
                for a in S_:
                    if a.startswith(y) and ('Arm' in a or 'Hand' in a or 'Shoulder' in a): G[IX[a]]=g0[IX[a]]
            if w>0:
                Gs=G.copy();e=s.al('e'+l,t);L=I.len[y]['ub']+I.len[y]['lb'];om=P[IX['Spine2']]+c@(I.J[IX[y+'Arm']]-I.J[IX['Spine2']]);h=om+c@(np.array([sg*e[0],e[1],e[2]])*L);W=s.al('w'+l,t);h=h*(1-W[3])+W[:3]*W[3];p=s.al('p'+l,t);kol(I,Gs,P,y,h,c@np.array([sg*p[0],p[1],p[2]]),s.al('b'+l,t),s.al('y'+l,t)[0],s.al('i'+l,t)[0],s.al('s'+l,t))
                for a in S_:
                    if a.startswith(y) and ('Arm' in a or 'Hand' in a or 'Shoulder' in a): i=IX[a];G[i]=Gs[i] if w>=1 else karis(G[i],Gs[i],w)
        return G,hp
    def cikar(s):
        n=int(round(s.d*FPS));GG=[];H=[]
        for f in range(n+1):
            g,h=s.poz(f/FPS if f<n or not s.dongu else 0.);GG.append(g);H.append(h)
        GG=np.array(GG);H=np.array(H)
        if s.son: GG,H=s.son(GG,H)
        Y=np.zeros((n+1,2))
        if s.yol is not None:
            q=Kanal(s.yol) if not callable(s.yol) else s.yol;Y=np.array([np.atleast_1d(q(f/FPS)) for f in range(n+1)]).reshape(-1,2);H[:,0]-=Y[:,0];H[:,2]-=Y[:,1]
            if s.dongu: H[-1]=H[0]
        return GG,H,Y
def I_y(): return isk().kalca*.985
# ---- önizleme
@nb.njit(cache=True)
def _cz(V,F,C,W,H,Z,O):
    for i in range(len(F)):
        a,b,c=V[F[i,0]],V[F[i,1]],V[F[i,2]];x0=max(int(min(a[0],b[0],c[0])),0);x1=min(int(max(a[0],b[0],c[0]))+1,W-1);y0=max(int(min(a[1],b[1],c[1])),0);y1=min(int(max(a[1],b[1],c[1]))+1,H-1);d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(d)<1e-9: continue
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                u=((b[1]-c[1])*(x-c[0])+(c[0]-b[0])*(y-c[1]))/d;v=((c[1]-a[1])*(x-c[0])+(a[0]-c[0])*(y-c[1]))/d;w=1-u-v
                if u>=-1e-4 and v>=-1e-4 and w>=-1e-4:
                    z=u*a[2]+v*b[2]+w*c[2]
                    if z<Z[y,x]: Z[y,x]=z;O[y,x,0]=C[i,0];O[y,x,1]=C[i,1];O[y,x,2]=C[i,2]
def deri(G,H):
    I=isk();P=I.fk(G,H);T=np.einsum('jab,jb->ja',G,-I.J)+P;M=np.concatenate([G,T[:,:,None]],2);return np.einsum('vj,jab,vb->va',I.W,M,np.c_[I.V,np.ones(len(I.V))],optimize=True)
_rk=None
def renk():
    global _rk
    if _rk is None:
        I=isk();d=np.argmax(I.W,1)[I.F[:,0]];c=np.tile([105,140,205],(len(I.F),1)).astype(float)
        for j,a in enumerate(S_):
            r=None
            if a in('Hips','Spine','Spine1','Spine2') or 'Shoulder' in a or a.endswith('Arm') and 'Fore' not in a: r=(60,70,190) if 'Left' in a else ((190,95,50) if 'Right' in a else (120,120,125))
            if 'UpLeg' in a: r=(45,55,150) if 'Left' in a else (150,75,40)
            if 'Foot' in a or 'Toe' in a: r=(30,30,34)
            if r: c[d==j]=r
        _rk=c
    return _rk
def kare(G,H,az=30,el=8,W=230,Hh=260,mer=(0,.9,0),yay=2.2,zem=True):
    I=isk();V=deri(G,H);a=az*DEG;e=el*DEG;f=np.array([math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)]);r=n_(np.cross([0,1,0],f));u=np.cross(f,r);F=I.F;N=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;l=np.array([.35,.8,.48]);sh=.42+.58*np.clip(N@l,0,1)+.12*np.clip(-N@l,0,1);C=np.clip(renk()*sh[:,None],0,255);o=Hh/yay
    pr=lambda Q:np.stack([W/2+(Q-mer)@r*o,Hh/2-(Q-mer)@u*o,-(Q-mer)@f],1)
    O=np.full((Hh,W,3),205,np.uint8);
    if zem:
        for g in np.arange(-2,2.01,.25):
            for A,B in(((g,0,-2),(g,0,2)),((-2,0,g),(2,0,g))): q=pr(np.array([A,B],float));cv2.line(O,tuple(int(v) for v in q[0,:2]),tuple(int(v) for v in q[1,:2]),(185,185,185) if abs(g)>.01 else (150,150,160),1,cv2.LINE_AA)
        s=V.copy();s[:,0]-=s[:,1]*.45;s[:,2]-=s[:,1]*.45;s[:,1]=0;q=pr(s)[:,:2].astype(np.int32);m=np.zeros((Hh,W),np.uint8)
        for t in F[::2]: cv2.fillConvexPoly(m,q[t],70)
        O=(O*(1-m[...,None]/255.)).astype(np.uint8)
    Z=np.full((Hh,W),1e9);O=O.astype(np.float64);q=pr(V);T=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]);_cz(q,T,np.concatenate([C,C]),W,Hh,Z,O);return O.astype(np.uint8)
def denet(G,H,Y,dongu):
    """ayak kayması, yere batma, sıçrama ölçümü"""
    I=isk();n=len(G);P=np.array([I.fk(G[f],H[f]) for f in range(n)]);P[:,:,0]+=Y[:,None,0];P[:,:,2]+=Y[:,None,1];mn=np.array([deri(G[f],H[f])[:,1].min() for f in range(n)]);ky=0
    for y in('Left','Right'):
        t=P[:,IX[y+'ToeBase']];h=t[:,1]<I.J[IX[y+'ToeBase']][1]+.006;v=np.linalg.norm(np.diff(t[:,[0,2]],axis=0),axis=1);k=h[1:]&h[:-1];ky=max(ky,v[k].max() if k.any() else 0)
    L=np.einsum('fjba,fjbc->fjac',G[:-1],G[1:]);w=Ro.from_matrix(L.reshape(-1,3,3)).magnitude().reshape(n-1,-1)/DEG;mx=w.max();j=np.unravel_index(w.argmax(),w.shape);acc=np.abs(np.diff(w,axis=0)).max() if n>2 else 0;ja=np.unravel_index(np.abs(np.diff(w,axis=0)).argmax(),(n-2,w.shape[1])) if n>2 else (0,0)
    b='' if not dongu else f' döngü farkı {np.abs(G[0]-G[-1]).max():.4f}/{np.abs(H[0]-H[-1]).max():.4f}'
    return f'yer en alt {mn.min()*100:.1f} cm (kare {mn.argmin()}), kayma {ky*100:.1f} cm/kare, hız {mx:.0f}°/kare {S_[j[1]]}@{j[0]}, ivme {acc:.0f} {S_[ja[1]]}@{ja[0]}{b}'
def yaprak(an,m=8,az=30,yay=2.2,mer=None,el=8,W=230,Hh=260,cikti=None,az2=None,izle=False):
    G,H,Y=cikti if cikti else an.cikar();n=len(G);L=[]
    for a in([az] if az2 is None else [az,az2]):
        r=[]
        for f in np.linspace(0,n-1,m).round().astype(int):
            im=kare(G[f],H[f],a,el,W,Hh,np.array(mer if mer is not None else (0,yay*.41,0))+(np.array([H[f,0],min(0,H[f,1]-.7),H[f,2]]) if izle else 0),yay);cv2.putText(im,str(f),(5,16),0,.45,(30,30,30),1,cv2.LINE_AA);r.append(im)
        L.append(np.hstack(r))
    b=np.full((24,L[0].shape[1],3),35,np.uint8);cv2.putText(b,f'{an.ad} {an.d:.2f} sn',(6,17),0,.5,(255,255,255),1,cv2.LINE_AA);return np.vstack([b]+L)
# ---- GLB yazımı
_mn=None
def manken():
    """hafif önizleme gövdesi (azaltılmış)"""
    global _mn
    if _mn is None:
        p='/root/fab/tmp/manken.npz'
        if not os.path.exists(p):
            import bpy;from fb import ag,temiz;from insan import azalt;temiz();I=isk();u=I.V;o=ag('m',u,I.F)
            for j,a in enumerate(S_):
                g=o.vertex_groups.new(name=a)
                for i in np.nonzero(I.W[:,j]>.01)[0]: g.add([int(i)],float(I.W[i,j]),'REPLACE')
            azalt(o,4200);m=o.data;c=np.empty(len(m.vertices)*3);m.vertices.foreach_get('co',c);c=c.reshape(-1,3);V=np.stack([c[:,0],c[:,2],-c[:,1]],1);W=np.zeros((len(V),len(S_)))
            for v in m.vertices:
                for g in v.groups: W[v.index,IX[o.vertex_groups[g.group].name]]=g.weight
            m.calc_loop_triangles();T=np.array([list(t.vertices) for t in m.loop_triangles]);np.savez(p,V=V,W=W,T=T)
        _mn=dict(np.load(p))
    return _mn
def glb(yol,ad,G,H,Y,dongu,bilgi=None):
    I=isk();n=len(G);bin_=b'';bv=[];ac=[]
    def ekle(a,tip,ct,hedef=None,mm=False):
        nonlocal bin_
        a=np.ascontiguousarray(a);b=a.tobytes();bv.append(dict(buffer=0,byteOffset=len(bin_),byteLength=len(b),**({'target':hedef} if hedef else {})));bin_+=b+b'\0'*(-len(b)%4);d=dict(bufferView=len(bv)-1,componentType=ct,count=len(a),type=tip)
        if mm: d['min']=np.atleast_1d(a.min(0)).tolist();d['max']=np.atleast_1d(a.max(0)).tolist()
        ac.append(d);return len(ac)-1
    M=manken();W=M['W'];o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True);w=np.where(w<.004,0,w);w/=w.sum(1,keepdims=True);o=np.where(w==0,0,o);V=M['V'];T=M['T'];N=np.zeros_like(V);fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]])
    for k in range(3): np.add.at(N,T[:,k],fn)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    at=dict(POSITION=ekle(V.astype('<f4'),'VEC3',5126,34962,True),NORMAL=ekle(N.astype('<f4'),'VEC3',5126,34962),JOINTS_0=ekle(o.astype('<u1'),'VEC4',5121,34962),WEIGHTS_0=ekle(w.astype('<f4'),'VEC4',5126,34962));ix=ekle(T.astype('<u2').ravel(),'SCALAR',5123,34963)
    ibm=np.zeros((len(S_),4,4));
    for i in range(len(S_)): m=np.eye(4);m[:3,:3]=I.B[i];m[:3,3]=I.J[i];ibm[i]=np.linalg.inv(m).T
    ib=ekle(ibm.astype('<f4').reshape(-1,16),'MAT4',5126)
    nd=[]
    for i,a in enumerate(S_):
        p=UST[i];rl=(I.B[p].T@I.B[i]) if p>=0 else I.B[i];tl=(I.B[p].T@I.off[i]) if p>=0 else I.J[i];x=dict(name=a,rotation=Ro.from_matrix(rl).as_quat().tolist(),translation=tl.tolist());c=[k for k in range(len(S_)) if UST[k]==i]
        if c:x['children']=c
        nd.append(x)
    t=ekle((np.arange(n)/FPS).astype('<f4'),'SCALAR',5126,None,True);sm=[];ch=[]
    for i in range(len(S_)):
        p=UST[i];q=np.stack([(I.B[p].T@G[f][p].T if p>=0 else np.eye(3))@G[f][i]@I.B[i] for f in range(n)]);q=Ro.from_matrix(q).as_quat()
        for f in range(1,n):
            if q[f]@q[f-1]<0:q[f]*=-1
        sm.append(dict(input=t,output=ekle(q.astype('<f4'),'VEC4',5126),interpolation='LINEAR'));ch.append(dict(sampler=len(sm)-1,target=dict(node=i,path='rotation')))
    sm.append(dict(input=t,output=ekle(H.astype('<f4'),'VEC3',5126),interpolation='LINEAR'));ch.append(dict(sampler=len(sm)-1,target=dict(node=0,path='translation')))
    k=len(nd);nd.append(dict(name='onizleme_govde',mesh=0,skin=0));nd.append(dict(name='Armature',children=[0,k]))
    j=dict(asset=dict(version='2.0',generator='Model Uretme'),scene=0,scenes=[dict(nodes=[k+1])],nodes=nd,meshes=[dict(name='onizleme_govde',primitives=[dict(attributes=at,indices=ix,material=0)])],materials=[dict(name='gri',pbrMetallicRoughness=dict(baseColorFactor=[.55,.57,.6,1],metallicFactor=0,roughnessFactor=.8))],skins=[dict(joints=list(range(len(S_))),inverseBindMatrices=ib,skeleton=0)],animations=[dict(name=ad,samplers=sm,channels=ch,extras=dict(dongu=bool(dongu),fps=30,sure=(n-1)/FPS,kok_yolu_xz=np.round(Y,4).tolist() if np.abs(Y).max()>1e-4 else [],**(bilgi or {})))],buffers=[dict(byteLength=len(bin_))],bufferViews=bv,accessors=ac)
    J=json.dumps(j,ensure_ascii=False,separators=(',',':')).encode();J+=b' '*(-len(J)%4);open(yol,'wb').write(struct.pack('<III',0x46546C67,2,28+len(J)+len(bin_))+struct.pack('<II',len(J),0x4E4F534A)+J+struct.pack('<II',len(bin_),0x004E4942)+bin_)
class B:
    """anahtar kare kurucu"""
    def __init__(s,ad,sure,dongu=False,**kw): s.ad=ad;s.d=sure;s.dg=dongu;s.K={};s.kw=kw;s.yl=None
    def k(s,t,**c):
        for a,v in c.items(): s.K.setdefault(a,[]).append((t,np.atleast_1d(np.array(v,float))))
        return s
    def hazir(s,t,z=0,x=0,yaw=0,kol=True,ayak=True,govde=True,y=.957,**ek):
        c,sn=math.cos(yaw*DEG),math.sin(yaw*DEG);W=lambda a,b:(x+a*c+b*sn,0,z-a*sn+b*c);d={}
        if govde:d.update(hp=(x,y,z),hr=(yaw,4,0),ch=(0,6,0),hd=(0,-6,0))
        if ayak:d.update(fl=W(.145,.07),fr=W(-.145,.02),al=(yaw+12,0),ar=(yaw-14,0),kl=4,kr=4)
        if kol:d.update(el=(.30,-.66,.34),er=(.30,-.66,.30),pl=(.75,-.25,-.75),pr=(.75,-.25,-.75),bl=(0,0,0),br=(0,0,0),yl=.30,yr=.30)
        d.update(ek);return s.k(t,**d)
    def bitir(s,yol='oto',sig=.12,yer=False,yer_pay=.0):
        hq=s.K.pop('hq',None)
        for a in('al','ar'):   # euler açılarını bir önceki anahtara en yakın eşdeğere çevir
            if a in s.K and any(len(v)>2 and abs(v[2])>1e-6 for _,v in s.K[a]):
                L=sorted(s.K[a],key=lambda k:k[0]);o=None;Z=[]
                for t,v in L:
                    v=np.r_[v,np.zeros(3-len(v))]
                    if o is not None:
                        C=[]
                        for w in(v,np.array([v[0]+180,180-v[1],v[2]+180])): C.append(w-360*np.round((w-o)/360))
                        v=min(C,key=lambda w:np.abs(w-o).sum())
                    Z.append((t,v));o=v
                s.K[a]=Z
        an=An(s.ad,s.d,s.K,s.dg,**s.kw)
        if hq:
            D={round(t,5):R(*v) for t,v in s.K['hr']};D.update({round(t,5):Ro.from_quat(v).as_matrix() for t,v in hq});ks=sorted(D);an.hq=(np.array(ks),[D[k] for k in ks])
        G,H,Y=an.cikar();n=len(G)
        if yer:
            from scipy.ndimage import gaussian_filter1d as g_,maximum_filter1d as mx_
            for _ in range(2):
                e=np.array([max(0,yer_pay-deri(G[f],H[f])[:,1].min()) for f in range(n)]);H=H.copy();H[:,1]+=np.maximum(g_(mx_(e,5),1.6),e*.8)
        if yol=='oto' and not s.dg:
            from scipy.ndimage import gaussian_filter1d as g;p=H[:,[0,2]];q=np.r_[np.repeat(p[:1],12,0),p,np.repeat(p[-1:],12,0)];Y=g(q,sig*FPS,axis=0)[12:-12]-p[0]*0;Y=Y-Y[0]
            H=H.copy();H[:,0]-=Y[:,0];H[:,2]-=Y[:,1]
        elif yol is not None and yol!='oto':
            q=Kanal(yol) if not callable(yol) else yol;Y=np.array([np.atleast_1d(q(f/FPS)) for f in range(n)]);H=H.copy()
            if s.dg: H[-1]=H[0];Z=Y.copy();Z[-1]=Y[0];H[:,0]-=Z[:,0];H[:,2]-=Z[:,1]
            else: H[:,0]-=Y[:,0];H[:,2]-=Y[:,1]
        s.sonuc=(G,H,Y);return s
def kosu(ad,hiz=1.,faz=0.,z0=0.,yon=0.,olc=1.):
    """döngülü mocap koşusu; dünya içinde ilerler"""
    G,H,d=mocap(ad);D=H[-1]-H[0]
    def f(t):
        u=t*hiz+faz;n=math.floor(u/d);g,h=ornek(ad,u-n*d);u0=faz;n0=math.floor(u0/d);g0,h0=ornek(ad,u0-n0*d);dz=(h[2]+n*D[2]-h0[2]-n0*D[2])*olc;dx=(h[0]+n*D[0]-h0[0]-n0*D[0])
        # yan sapma ve dönme kaymasını at
        w=(u-u0)/d;dx-=D[0]*w;q=np.array([dx,h[1],z0+dz])
        if yon: r=R(yon);g=np.einsum('ab,jbc->jac',r,g);q=r@(q-[0,0,z0])+[0,0,z0]
        return g,q
    return f
def gecis(a,b,t0,t1):
    """t0'da a, t1'de b"""
    return lambda t:a+(b-a)*(lambda u:u*u*(3-2*u))(min(max((t-t0)/(t1-t0),0),1))
def pen(*K):
    """parçalı yumuşak ağırlık [(t,w)...]"""
    p=PchipInterpolator([k[0] for k in K],[k[1] for k in K]);a,b=K[0][0],K[-1][0];return lambda t:float(p(min(max(t,a),b)))
def ayak_oturt(G,H,Y,dg,kilit=True):
    """ayakları yere batırma, basarken kaydırma: her ayak için ölç, IK ile düzelt"""
    I=isk();n=len(G);tek=3 if dg else 1;m=n-1 if dg else n
    if dg: D=Y[-1]-Y[0];GG=np.concatenate([G[:m]]*3);HH=np.concatenate([H[:m]+np.array([Y[f,0]+k*D[0],0,Y[f,1]+k*D[1]])[None] if 0 else H[:m]+np.c_[Y[:m,0]+k*D[0],np.zeros(m),Y[:m,1]+k*D[1]] for k in(-1,0,1)])
    else: GG=G.copy();HH=H+np.c_[Y[:,0],np.zeros(n),Y[:,1]]
    N=len(GG);from scipy.ndimage import gaussian_filter1d as g_
    for y in('Left','Right'):
        a,b=IX[y+'Foot'],IX[y+'ToeBase'];iv=np.nonzero(I.W[:,a]+I.W[:,b]>.5)[0];mn=np.zeros(N);tp=np.zeros((N,3));an=np.zeros((N,3));kl=np.zeros((N,3));di=np.zeros((N,3))
        for f in range(N):
            P=I.fk(GG[f],HH[f]);tp[f]=P[b];an[f]=P[a];kl[f]=P[IX[y+'UpLeg']];di[f]=P[IX[y+'Leg']];T=np.einsum('jab,jb->ja',GG[f][[a,b]],-I.J[[a,b]])+P[[a,b]];w=I.W[iv][:,[a,b]];w=w/w.sum(1,keepdims=True);v=sum(w[:,k:k+1]*(I.V[iv]@GG[f][[a,b][k]].T+T[k]) for k in(0,1));mn[f]=v[:,1].min()
        e=np.maximum(0,-mn);e=np.maximum(g_(e,1.),e*.9);d=np.zeros((N,3));d[:,1]=e
        if kilit:
            v=np.r_[0,np.linalg.norm(np.diff(tp[:,[0,2]],axis=0),axis=1)];c=(mn+e<.012)&(tp[:,1]+e<I.J[b][1]+.018)&(np.minimum(v,np.r_[v[1:],0])<.045);i=0
            while i<N:
                if c[i]:
                    j=i
                    while j+1<N and c[j+1]:j+=1
                    if j-i>=2:
                        o=np.median(tp[i:j+1][:,[0,2]],0)
                        for f in range(max(0,i-3),min(N,j+4)):
                            w=1 if i<=f<=j else 1-(i-f if f<i else f-j)/4.;q=o-tp[f,[0,2]] if i<=f<=j else o-tp[i if f<i else j,[0,2]]
                            if abs(d[f,0])+abs(d[f,2])<1e-9 or w==1: d[f,0]=q[0]*w;d[f,2]=q[1]*w
                    i=j+1
                else:i+=1
        for f in np.nonzero(np.abs(d).max(1)>1e-4)[0]:
            ln=I.len[y];k=di[f]-kl[f];u=n_(an[f]-kl[f]);k=k-u*(k@u);k=k if np.linalg.norm(k)>.01 else GG[f][0]@np.array([0,0,1.]);dd,uc=ik(kl[f],an[f]+d[f],ln['ul'],ln['ll'],k);A,B_,C=IX[y+'UpLeg'],IX[y+'Leg'],a
            GG[f][A]=arasi(di[f]-kl[f],dd-kl[f])@GG[f][A];GG[f][B_]=arasi(an[f]-di[f],uc-dd)@GG[f][B_]
    if dg: G2=GG[m:2*m];return np.concatenate([G2,G2[:1]])
    return GG
TUM={}
def sivri(G,dg,esik=62,w=3):
    """tek karede dönen eklemi komşu karelere yay"""
    n=len(G);L=G.copy()
    for i in range(1,len(S_)): L[:,i]=np.einsum('fba,fbc->fac',G[:,UST[i]],G[:,i])
    d=0
    for i in range(len(S_)):
        for _ in range(4):
            a=Ro.from_matrix(np.einsum('fba,fbc->fac',L[:-1,i],L[1:,i])).magnitude()/DEG;k=int(a.argmax())
            if a[k]<esik: break
            p,q=max(0,k-w),min(n-1,k+1+w);A,B_=L[p,i].copy(),L[q,i].copy();d+=1
            for f in range(p+1,q): u=(f-p)/(q-p);u=u*u*(3-2*u);L[f,i]=karis(A,B_,u)
    if not d: return G
    O=L.copy()
    for i in range(1,len(S_)): O[:,i]=O[:,UST[i]]@L[:,i]
    if dg:O[-1]=O[0]
    return O
def kaydet(b,klasor='saha',m=8,az=35,yay=2.2,mer=None,az2=None,not_=None,izle=False):
    G,H,Y=b.sonuc
    G=sivri(G,b.dg);b.sonuc=(G,H,Y)
    if getattr(b,'oturt',True): G=ayak_oturt(G,H,Y,b.dg);b.sonuc=(G,H,Y)
    d='';o=f'/root/fab/cikti/hareket/{klasor}';os.makedirs(o,exist_ok=True);glb(f'{o}/{b.ad}.glb',b.ad,G,H,Y,b.dg);print(b.ad,f'{(len(G)-1)/FPS:.2f} sn',denet(G,H,Y,b.dg));os.makedirs('/root/fab/tmp/h',exist_ok=True);np.savez(f'/root/fab/tmp/h/{b.ad}.npz',G=G,H=H,Y=Y)
    im=yaprak(type('a',(),dict(ad=b.ad,d=(len(G)-1)/FPS)),m,az,yay,mer,cikti=(G,H,Y),az2=az2,izle=izle);cv2.imwrite(f'/root/fab/tmp/h/{b.ad}.jpg',im,[1,88]);return im
def bac(hp,th,ext=.95,yan=0,p=0,yaw=0,sag=True,rol=0,hy=0):
    """kalça konumuna göre açıyla bacak: th 0 aşağı, 90 öne yatay, −60 arkaya; yan: dışa derece. döner (f,a)"""
    I=isk();y='Right' if sag else 'Left';sg=-1 if sag else 1;j=np.array(hp,float)+R(hy)@(I.J[IX[y+'UpLeg']]-I.J[0]);a,b=th*DEG,yan*DEG;d=R(hy)@np.array([sg*math.sin(b),-math.cos(a)*math.cos(b),math.sin(a)*math.cos(b)]);an=j+d*(I.len[y]['ul']+I.len[y]['ll'])*ext
    return ayak_(an,(yaw,p,rol),y)
def ayak_(an,a,y):
    """bilek konumundan f,a kanalları"""
    I=isk();top=I.uc[y]['top'];tb=I.J[IX[y+'ToeBase']][1];A=R(*a);Y=R(a[0])
    if a[1]>=0: f=an+A@top-[0,tb,0]
    else: tk=np.array([0,-I.uc[y]['bil'],-.045]);f=an+A@tk-Y@tk+Y@top-[0,tb,0]
    return tuple(f),tuple(a)
def bk(b,t,hp,L=None,Rr=None,**k):
    """hp ile birlikte açıyla bacak anahtarı. L/Rr: dict(th,ext,yan,p,yaw,rol)"""
    d=dict(hp=hp,**k)
    if L is not None: d['fl'],d['al']=bac(hp,sag=False,**L)
    if Rr is not None: d['fr'],d['ar']=bac(hp,sag=True,**Rr)
    return b.k(t,**d)

def glb_birlestir(yol,A,B_,on='arka_',kay=(0,0,-2.0)):
    """iki GLB'yi (ikinci kişi ön ekli) tek dosyada, tek animasyonda birleştir"""
    def ac(p): b=open(p,'rb').read();n=struct.unpack('<I',b[12:16])[0];return json.loads(b[20:20+n]),b[28+n:28+n+struct.unpack('<I',b[20+n:24+n])[0]]
    a,ba=ac(A);b,bb=ac(B_);nv,na,nn,nm,nmt,ns,o=len(a['bufferViews']),len(a['accessors']),len(a['nodes']),len(a['meshes']),len(a['materials']),len(a['skins']),len(ba)
    for v in b['bufferViews']: v['byteOffset']+=o;a['bufferViews'].append(v)
    for v in b['accessors']: v['bufferView']+=nv;a['accessors'].append(v)
    for x in b['nodes']:
        x['name']=on+x['name']
        if 'children' in x:x['children']=[c+nn for c in x['children']]
        if 'mesh' in x:x['mesh']+=nm;x['skin']+=ns
        a['nodes'].append(x)
    a['nodes'][b['scenes'][0]['nodes'][0]+nn]['translation']=list(kay)
    for m in b['meshes']:
        for p in m['primitives']: p['attributes']={k:v+na for k,v in p['attributes'].items()};p['indices']+=na;p['material']+=nmt
        a['meshes'].append(m)
    a['materials']+=b['materials']
    for s in b['skins']: s['joints']=[j+nn for j in s['joints']];s['inverseBindMatrices']+=na;s['skeleton']+=nn;a['skins'].append(s)
    k=a['animations'][0];q=b['animations'][0];ns_=len(k['samplers'])
    for s in q['samplers']: s['input']+=na;s['output']+=na;k['samplers'].append(s)
    for c in q['channels']: c['sampler']+=ns_;c['target']['node']+=nn;k['channels'].append(c)
    a['scenes'][0]['nodes'].append(b['scenes'][0]['nodes'][0]+nn);bin_=ba+bb;a['buffers']=[dict(byteLength=len(bin_))];J=json.dumps(a,ensure_ascii=False,separators=(',',':')).encode();J+=b' '*(-len(J)%4);open(yol,'wb').write(struct.pack('<III',0x46546C67,2,28+len(J)+len(bin_))+struct.pack('<II',len(J),0x4E4F534A)+J+struct.pack('<II',len(bin_),0x004E4942)+bin_)
