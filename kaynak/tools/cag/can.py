# Geç Triyas canlıları: omurga kesitlerinden SDF gövde → yüksek ağ → düşük ağ + pişmiş normal/renk → iskelet. Ön −Y, z yukarı, metre
import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from hayvan import *
from arac import _sil,_bom
from dort import kapaklar
from numba import njit,prange
ur.CIK='/root/tri/can/' if hasattr(ur,'CIK') else None
@njit(parallel=True,cache=True)
def worley(P,s,seed):
    o=np.empty((len(P),3))
    for n in prange(len(P)):
        x,y,z=P[n,0]/s[0],P[n,1]/s[1],P[n,2]/s[2];a,b,c=int(math.floor(x)),int(math.floor(y)),int(math.floor(z));f1=f2=9.;kk=0.
        for i in range(-1,2):
            for j in range(-1,2):
                for k in range(-1,2):
                    h=((a+i)*73856093)^((b+j)*19349663)^((c+k)*83492791)^seed;h=(h*2654435761)&0xffffffff;u=(h&1023)/1023.;h=(h*1103515245+12345)&0xffffffff;v=((h>>8)&1023)/1023.;h=(h*1103515245+12345)&0xffffffff;w=((h>>8)&1023)/1023.
                    d=math.sqrt((a+i+.15+.7*u-x)**2+(b+j+.15+.7*v-y)**2+(c+k+.15+.7*w-z)**2)
                    if d<f1: f2=f1;f1=d;kk=u
                    elif d<f2: f2=d
        o[n,0]=f1;o[n,1]=f2;o[n,2]=kk
    return o
@njit(parallel=True,cache=True)
def spi_d(P,S):
    """S: n×6 (y,z,w,hu,hd,x) — en yakın eliptik kesit uzaklığı ve parça konumu"""
    n=len(S);D=np.empty(len(P));T=np.empty(len(P))
    for q in prange(len(P)):
        m=1e9;mt=0.
        for i in range(n-1):
            ay,az,by,bz=S[i,0],S[i,1],S[i+1,0],S[i+1,1];dy=by-ay;dz=bz-az;L2=dy*dy+dz*dz+1e-12;t=((P[q,1]-ay)*dy+(P[q,2]-az)*dz)/L2;t=min(max(t,0.),1.);L=math.sqrt(L2);uy=dy/L;uz=dz/L;ny=-uz;nz=uy
            if nz<0: ny=-ny;nz=-nz
            cy=ay+dy*t;cz=az+dz*t;cx=S[i,5]*(1-t)+S[i+1,5]*t;w=S[i,2]*(1-t)+S[i+1,2]*t;hu=S[i,3]*(1-t)+S[i+1,3]*t;hd=S[i,4]*(1-t)+S[i+1,4]*t
            x=P[q,0]-cx;y=P[q,1]-cy;z=P[q,2]-cz;nn=y*ny+z*nz;l=y*uy+z*uz;h=hu if nn>0 else hd;r=min(w,h);k0=math.sqrt((x/w)**2+(nn/h)**2+(l/r)**2);k1=math.sqrt((x/w/w)**2+(nn/h/h)**2+(l/r/r)**2)+1e-9;d=k0*(k0-1)/k1
            if d<m: m=d;mt=i+t
        D[q]=m;T[q]=mt
    return D,T
def sik_(S,n=5):
    S=np.asarray(S,float);S=S if S.shape[1]==6 else np.c_[S,np.zeros(len(S))];t=np.arange(len(S));return Pc(t,S)(np.linspace(0,len(S)-1,(len(S)-1)*n+1)) if len(S)>2 else S
class Can(Yogur):
    def spi(s,S,kem,k=.02,op='+'):
        """kem: [(istasyon dizini, kemik)] sıralı: o dizinden sonrası o kemik"""
        Z=sik_(S);s.L.append(('spi',Z,kem,len(Z)-1,None,'+'.join(b for _,b in kem),k,op,(len(S)-1)))
    def bir(s,P,e):
        if e[0]=='spi': return spi_d(P,e[1])[0]
        return super().bir(P,e)
    def agirlik(s,P,kemikler,tau):
        B=np.full((len(P),len(kemikler)),9.);ix={k:i for i,k in enumerate(kemikler)}
        for e in s.L:
            if e[7]!='+': continue
            if e[0]=='spi':
                d,T=spi_d(P,e[1]);u=T/(len(e[1])-1)*e[8];K=e[2]
                for i,(a,b) in enumerate(K):
                    z=K[i+1][0] if i+1<len(K) else 99;of=np.maximum(np.maximum(a-u,u-z),0) if i else np.maximum(u-z,0);sp=np.linalg.norm(e[1][-1,:2]-e[1][0,:2])/e[8];j=ix[b];B[:,j]=np.minimum(B[:,j],d+of*sp*.42)
            else: d=s.bir(P,e);j=ix[e[5]];B[:,j]=np.minimum(B[:,j],d)
        m=B.min(1,keepdims=True);return np.exp(-(B-m)/tau)
def orta(S,i): Z=np.asarray(S,float);a=int(min(i,len(Z)-1.001));t=i-a;q=Z[a]*(1-t)+Z[a+1]*t;return A(0,q[0],q[1])
SC=lambda P,s,seed=3:(lambda w:np.clip((w[:,1]-w[:,0])*2.2,0,1))(worley(P,np.broadcast_to(np.array(s,float),(3,)).copy(),seed))
def yap(ad,g,ucg=9000,doku=2048,h=None,on=.0,iki_goz=True):
    """g(): sözlük K iskelet, Y SDF, lo, hi, renk fn, goz [(konum,r)], dis [(a,b,n,boy,kemik,yön)], ek [nesneler+kemik]"""
    yeni();d=g();Y=d['Y'];I=Iskelet(d['K']);T_=os.environ.get('HIZLI');lo_,hi_=A(*d['lo']),A(*d['hi']);h=h or d['h'];v,f=Y.ag(lo_,hi_,h*(1.7 if T_ else 1),d.get('puruz'));hi=mesh(v,f,'hi');v0,f0=Y.ag(lo_,hi_,h*d.get('inc',1.9));v0[:,2]=np.maximum(v0[:,2],0.) if lo_[2]>-.025 else v0[:,2];dn=mesh(v0,f0,'on');lo=azalt(dn,ucg);_sil(dn);lo.name=ad;print(ad,'yüksek',len(f),'düşük',len(lo.data.polygons),flush=True)
    M('deri','deri',(.3,.25,.2),pur=.7,kir=.15,esk=0,fn=lambda P,N,q:d['renk'](P,N,q));_bom(lo,'deri')
    def gz(P,N,q):
        k=d['goz'];sg=np.sign(P[:,0]);p0,r0,yn=A(*k[0]),k[1],A(*k[2]);yn=yn/np.linalg.norm(yn);e=P-p0*np.stack([sg,sg*0+1,sg*0+1],1);e/=np.linalg.norm(e,axis=1,keepdims=True)+1e-9;n_=np.stack([yn[0]*sg,yn[1]+0*sg,yn[2]+0*sg],1);r=np.arccos(np.clip((e*n_).sum(1),-1,1));ir=A(*k[3]);c=kar(ir*np.ones((len(r),1)),ir*.35,yum(.35,.85,r))*(.7+.6*gur(P/r0,(18,18,18),2,3))[:,None];c=np.where((r>.86)[:,None],A(.05,.04,.035),c)
        pu=np.abs((e*np.stack([-n_[:,1],n_[:,0],0*sg],1)).sum(1))/(.20 if len(k)>4 else .36);pv=np.abs(e[:,2]-n_[:,2])/(.55 if len(k)>4 else .36);c=np.where((pu**2+pv**2<1)[:,None],A(.004,.004,.004),c);q['c']=c;q['r']=.05+0*r;return q
    M('goz','ekran',(.2,.1,.02),pur=.05,fn=gz);M('dis','plastik',(.62,.56,.42),pur=.3)
    ob=[lo];kem={};E=[]
    if 'goz' in d: gl=[kure(d['goz'][1],tuple(A(*d['goz'][0])*A(s,1,1)),'goz',14) for s in(1,-1)];o=birles(gl,'gozler');kem['gozler']='Bas';E.append(o)
    R=np.random.default_rng(5)
    for w,(a,b,n,boy,km,yn) in enumerate(d.get('dis',[])):
        L=[]
        for s in(1,-1):
            for i in range(n):
                t=(i+.5)/n;p=(A(*a)*(1-t)+A(*b)*t)*A(s,1,1);l=boy*(.65+.5*R.random())*(1-.35*t);L.append(sil(l*.17,l,tuple(p+A(0,0,yn*l*.5)),'dis',5,r2=l*.02,rot=(180 if yn<0 else 0,0,0)))
        o=birles(L,f'dis{w}');kem[o.name]=km;E.append(o)
    for o,km in d.get('ek',lambda:[])(): kem[o.name]=km;E.append(o)
    pisir(ad,ad,[lo],doku,0,hi=[hi],cage=h*2.2,pay=.003)
    if E: pisir(ad,'ek',E,512,0,pay=.01)
    _sil(hi);KM_=I.ad
    def Wf(o,V):
        m=kem.get(o.name)
        if m: W=np.zeros((len(V),len(KM_)));W[:,I.ix[m]]=1;return W
        W=Y.agirlik(V,KM_,d.get('tau',.02))
        if 'agiz' in d:   # çene çizgisinin altı çeneye, üstü kafaya
            y0,zf,wm=d['agiz'];z=zf(V[:,1]);a=(V[:,1]<y0)&(np.abs(V[:,0])<wm)&(V[:,2]>z-wm*1.6)&(V[:,2]<z+wm*2);u=yum(y0,y0-.25*wm-.01,V[:,1]);alt=V[:,2]<z;q=a&~alt;W[q,I.ix['Cene']]=0;q=a&alt;W[q]*=(1-u[q])[:,None];W[q,I.ix['Cene']]+=u[q]
        W[W.sum(1)<1e-9,0]=1;return W
    ob+=E;n=len(KM_);D=np.tile(np.eye(3),(2,n,1,1));H=np.tile(I.J[0],(2,1));yaz(f'/root/tri/can/{ad}.glb',ob,I,Wf,{'dur':(D,H)})
    json.dump(dict(goz=list(d['goz'][0]) if 'goz' in d else None,boy=float(v[:,1].max()-v[:,1].min()),yuk=float(v[:,2].max()),gen=float(v[:,0].max()-v[:,0].min())),open(f'/root/tri/can/{ad}.json','w'))
    if lo_[2]<=-.025:   # yüzen ve uçan: önizlemede zemine gömülmesin
        dz_=-float(v[:,2].min())+.02;d=dict(d)
        for o in ob: o.location.z+=dz_
        if 'yakin' in d: y0_=d['yakin'];d['yakin']=((y0_[0][0],y0_[0][1],y0_[0][2]+dz_),y0_[1])
    dunya(1.);ur.studyo();L=[]
    for g_,hd,r in [((70,8),None,None),((25,22),None,None)]+([((60,8),tuple(d['yakin'][0]),d['yakin'][1])] if 'yakin' in d else []):
        kamera(g_,30,ob) if hd is None else kamera(g_,30,ob,hedef=hd,boy=r);y=f'/root/fab/tmp/_c{ad}.jpg';ciz(y,760,480,16 if T_ else 40);L.append(cv2.imread(y))
    cv2.imwrite(f'/root/tri/w/can_{ad}.jpg',np.vstack(L),[1,88]);print(ad,'bitti',flush=True)
# ---- ortak parçalar
def parmaklar(Y,n,kok,uc,aci,r,km,k,tir,T=(1,),pence=.0,ayna=True):
    """kökten yelpaze parmaklar; uçta tırnak. aci: derece listesi, T: boy oranları"""
    d=A(*uc)-A(*kok);L=np.linalg.norm(d[:2])
    for a,t in zip(aci,T):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a));e=A(d[0]*c-d[1]*s,d[0]*s+d[1]*c,0)*t;p0=A(*kok);p1=p0+e*.52+A(0,0,-d[2]*-.45);p2=p0+e+A(0,0,d[2]);Y.kon(p0,p1,r*1.05,r*.86,km,k,ayna);Y.kon(p1,p2,r*.86,r*.62,km,k*.5,ayna);Y.kon(p2+A(0,0,r*.10),p2+e/np.linalg.norm(e)*tir+A(0,0,-r*.42),r*.50,r*.07,km,k*.25,ayna);n.append((p2+e/np.linalg.norm(e)*tir*.55+A(0,0,-r*.1),tir*.62))
def boya(d):
    """d: sirt, yan, karin, desen(P)->(maske,renk), pul boyu, z alt/üst, tırnak listesi, ek(P,N,c,q)"""
    def f(P,N,q):
        x,y,z=P.T;ax=np.abs(x);l=gur(P,d.get('lf',5.)/d['S'],4,5);l2=gur(P,d.get('lf',5.)*4/d['S'],4,6);zo=d['zo'](y) if callable(d.get('zo')) else d['zo'];u0=np.clip((z-zo[0])/(zo[1]-zo[0]),0,1);u=(d['ufn'](P,u0) if d.get('ufn') else u0)+(l-.5)*.35+N[:,2]*.12;c=kar(A(*d['karin'])*np.ones((len(x),1)),A(*d['yan']),yum(.12,.42,u));c=kar(c,A(*d['sirt']),yum(.50,.88,u))
        bu=yum(-.02,-.22,(z-zo[0])/(zo[1]-zo[0]))*yum(.035*d['S'],.065*d['S'],ax)*(1-d['boyun'](y,z,ax) if 'boyun' in d else 1);ic=np.clip(-N[:,0]*np.sign(x)*.6+.25+(l-.5)*.5,0,1);bc=kar(A(*d['yan'])*.86*np.ones((len(x),1)),A(*d['karin'])*.80,ic*.75*d.get('bck',1.));bc=kar(bc,A(*d['sirt']),yum(.22,.03,z/d['S'])*.55+yum(.45,.7,l)*.35);c=kar(c,bc,bu)
        for g in d.get('desen',[]): m,cc=g(P,N,l,l2,u);c=kar(c,A(*cc),np.clip(m,0,1))
        s=d['pul'];w=worley(P,np.array([s,s*1.15,s]),7);sc=np.clip((w[:,1]-w[:,0])*2.4,0,1);w2=worley(P,np.array([s*.42]*3),9);s2=np.clip((w2[:,1]-w2[:,0])*2.2,0,1);kb=d.get('kb',1.);ince=np.clip(d.get('ince',lambda P:0*x)(P),0,1);hh=(sc*.75*(1-ince)+s2*.35)*s*d.get('pk',.16)*kb
        kiv=gur(P,(9/d['S'],30/d['S'],30/d['S']),3,8);hh+=(kiv-.5)*d['S']*.006*d.get('kiv',1.)
        c=c*(.84-d.get('pc',0)+(.20+d.get('pc',0)*1.3)*(sc*(1-ince)+s2*ince))[:,None]*(.91+.18*w[:,2:3])*(.72+.56*l2)[:,None]*(.80+.40*gur(P,1.7/d['S'],3,12))[:,None];q['r']=.58+.22*(1-sc)+(l2-.5)*.2
        for p,r in d['tir']:
            e=np.linalg.norm(P*np.array([0,1,1])+np.c_[ax,0*x,0*x]-np.abs(p*A(1,0,0))-p*A(0,1,1),axis=1);m=yum(1.0,.72,e/r);c=kar(c,A(.045,.036,.028),m);hh=hh*(1-m);q['r']=q['r']*(1-m)+.34*m
        q['h']=hh;q['c']=c
        if 'ek' in d: q=d['ek'](P,N,c,q,l,l2)
        q['c']=np.clip(q['c'],.004,.9);return q
    return f
