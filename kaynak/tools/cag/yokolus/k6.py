from cek import *
BJ=None
def bj():
    global BJ
    if BJ is None: BJ=json.load(open('/root/tri/yo/bak/bitki.json'))
    return BJ
HC={a:((i%4)*.25,(i>>2)*.5,.25,.5) for i,a in enumerate(['egrelti','sikas','dicroid','clath','pul','serit','baiera','halka'])}
# ---- kuru yaprak dokusu: atlasın gerekli hücresi yeniden boyanır, yer yer yırtılır
def yaprakdoku(ad,huc,renk,yir=.25,kul=0.,tohum=1):
    a=cv2.imread('/root/tri/yayin/veri/b/yaprak.webp',-1).astype(np.float32)/255;n=cv2.imread('/root/tri/yayin/veri/b/yaprak_n.webp',-1)[...,:3][...,::-1].astype(np.float32)/255;S=a.shape[0];u,v,g,h=HC[huc];s=slice(int(v*S),int((v+h)*S)),slice(int(u*S),int((u+g)*S));a=a[s];n=n[s];H,W=a.shape[:2];c=a[...,2::-1]**2.2;al=a[...,3];l=c@A(.3,.6,.1);l=l/np.maximum((l*al).sum()/al.sum(),1e-4);y,x=np.mgrid[0:H,0:W]/W;P=np.stack([x,y,0*x+tohum],-1).reshape(-1,3);g_=lambda f,o,sd:gur(P,f,o,sd).reshape(H,W)
    n1=g_(2.2,4,tohum);n2=g_(11,4,tohum+1);r=[lin(q) for q in renk];k=yum(-.35,.35,n1+.35*n2)[...,None];c2=r[0]*(1-k)+r[1]*k;k=yum(.15,.5,n2+.4*n1)[...,None];c2=c2*(1-k)+r[2]*k;c2=c2*(.35+.65*l.clip(0,2.2))[...,None];ke=cv2.GaussianBlur(al,(0,0),9);uc=yum(.75,.35,ke);c2=c2*(1-.35*uc[...,None])
    if kul: m=yum(.55-kul,.95-kul,n1*.6+.45+.35*n2)[...,None]*kul*1.1;c2=c2*(1-m.clip(0,1))+A(.19,.182,.172)*m.clip(0,1)*(.7+.5*l.clip(0,1.6))[...,None]
    al=al*np.where((g_(5,4,tohum+2)+.45*uc+.3*n2)>(.62-yir),0,1);al=cv2.GaussianBlur(al.astype(np.float32),(3,3),0);m=(al>.3).astype(np.uint8);_,lb=cv2.distanceTransformWithLabels(1-m,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);yy,xx=np.nonzero(m);mp=np.zeros((lb.max()+1,3),np.float32);mp[lb[yy,xx]]=c2[yy,xx];c2=mp[lb]
    return dict(ad=ad,c=srgb(c2).astype(np.float32),a=np.clip((al-.5)*1.6+.5,0,1).astype(np.float32),n_=n,orm=np.stack([np.ones((H//2,W//2)),np.full((H//2,W//2),.82),np.zeros((H//2,W//2))],-1).astype(np.float32),cift=True),(u,v,g,h)
def yaprakag(ad,anahtar,dok,hc,sark=0.,don_=0.,olcek=1.,seyrelt=0.,tohum=0,mer=0.,kiv=0.,yer=(0,0,0),alt=.01):
    """üreticinin yaprak ağı + sarkma (kuruyunca düşer); yalnız dokunun hücresindeki yapraklar"""
    G=bj()[anahtar]['y'];p=np.array(G['p']).reshape(-1,3);n=np.array(G['n']).reshape(-1,3);u=np.array(G['u']).reshape(-1,2);c=np.array(G['c']).reshape(-1,3);f=np.array(G['i']).reshape(-1,3);k=((u[f][...,0]>=hc[0]-.001)&(u[f][...,0]<=hc[0]+hc[2]+.001)&(u[f][...,1]>=hc[1]-.001)&(u[f][...,1]<=hc[1]+hc[3]+.001)).all(1);f=f[k];R=np.random.default_rng(tohum)
    # bağlı parçalar = yapraklar
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    e=np.vstack([f[:,:2],f[:,1:],f[:,[2,0]]]);_,lb=cc(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(p),len(p))),False);kal=R.random(lb.max()+1)>seyrelt;f=f[kal[lb[f[:,0]]]];q=p.copy();r=np.hypot(q[:,0],q[:,2]);jt=R.uniform(.6,1.4,lb.max()+1)[lb];q[:,1]-=sark*jt*r**1.6;a=don_*jt*r;cs,sn=np.cos(a),np.sin(a);q[:,0],q[:,2]=q[:,0]*cs-q[:,2]*sn,q[:,0]*sn+q[:,2]*cs
    if kiv: q+=kiv*np.stack([gur(p,3.2,3,tohum+i) for i in range(3)],1)*np.minimum(r,1)[:,None]
    q=q*olcek+A(*yer);q[:,1]=np.maximum(q[:,1],alt+.02*((lb*7)%5)/5);uv=np.stack([(u[:,0]-hc[0])/hc[2],(u[:,1]-hc[1])/hc[3]],1);i=np.unique(f,return_inverse=True);return dict(v=q[i[0]],f=i[1].reshape(-1,3),uv=uv[i[0]],n=bir(n[i[0]]*A(1,1,1)),vc=c[i[0]].clip(0,1.6),ad=ad,ortak=dok)
# ---- gövdeler
def govde(P,R,ds,nt,ns,uc=(0,0),tohum=0,kapak=True):
    """orta çizgi P, yarıçap R, kabuk yer değiştirmesi ds(theta,s,xyz); uçlar kıymıklı"""
    P=cr(P,8);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];t=np.linspace(0,L[-1],ns);C=np.stack([np.interp(t,L,P[:,j]) for j in range(3)],1);r=np.interp(t/L[-1],np.linspace(0,1,len(R)),R);T=bir(np.gradient(C,axis=0));U=np.cross(T[0],[0,0,1] if abs(T[0][2])<.9 else [1,0,0]);Us=[]
    for i in range(ns): U=U-T[i]*(U@T[i]);U=U/np.linalg.norm(U);Us.append(U)
    Us=np.array(Us);Ws=np.cross(T,Us);a=np.arange(nt)/nt*2*PI;N=np.cos(a)[None,:,None]*Us[:,None]+np.sin(a)[None,:,None]*Ws[:,None];V=C[:,None]+N*r[:,None,None];Q=V.reshape(-1,3);d=ds(np.tile(a,ns),np.repeat(t,nt),Q,np.repeat(r,nt)).reshape(ns,nt);V=V+N*d[...,None]
    for w,(e,ix) in enumerate(((uc[0],range(0,min(3,ns))),(uc[1],range(ns-1,ns-4,-1)))):
        if e:
            z=gur(np.stack([np.cos(a)*2.2,np.sin(a)*2.2,0*a+tohum+w],1),1.,3,tohum+w)*e+np.abs(gur(np.stack([np.cos(a)*7,np.sin(a)*7,0*a+tohum],1),1.,2,9+w))*e*.8
            for m,i in enumerate(ix): V[i]+=(T[i]*(1 if w else -1))[None]*z[:,None]*(1-m/3)
    v=V.reshape(-1,3);F=[];I=np.arange(ns*nt).reshape(ns,nt);J=np.roll(I,-1,1);p,q,u,w=I[:-1].ravel(),J[:-1].ravel(),I[1:].ravel(),J[1:].ravel();F=np.concatenate([np.stack([p,q,w],1),np.stack([p,w,u],1)])
    if kapak:
        ek=[];n=len(v);m=max(2,nt//12)
        for w,i in((0,0),(1,ns-1)):
            ic=[I[i]];
            for k in range(1,m): s=1-k/m;K=C[i]+(V[i]-C[i])*s-(T[i]*(1 if w else -1))*(1-s)*r[i]*.25*(uc[w]>0)*.6;ek.append(K);ic.append(np.arange(nt)+n);n+=nt
            ek.append(C[i][None]-(T[i]*(1 if w else -1))[None]*r[i]*.2*(uc[w]>0));o=n;n+=1
            for k in range(m-1): p,q=ic[k],np.roll(ic[k],-1);u,w_=ic[k+1],np.roll(ic[k+1],-1);f=np.concatenate([np.stack([p,w_,q],1),np.stack([p,u,w_],1)]);F=np.vstack([F,f if not w else f[:,::-1]])
            p=ic[-1];f=np.stack([p,np.full(nt,o),np.roll(p,-1)],1);F=np.vstack([F,f if not w else f[:,::-1]])
        v=np.vstack([v]+ek)
    return v,F
def kabuk(tip,s=0):
    def f(a,t,Q,r):
        C=np.stack([np.cos(a)*r,np.sin(a)*r,t],1)
        if tip=='komur': w=wor(bukum(C,3,.02,s),[15,15,9],s,.85);x=w[:,1]-w[:,0];w2=wor(C,[34,34,24],s+1,.9);return -.020*yum(.30,0,x)**1.2-.005*yum(.25,0,w2[:,1]-w2[:,0])+.007*(w[:,2]-.5)+.02*gur(C,1.3,3,s+2)
        if tip=='soyuk': return .010*gur(C,[2,2,.6],4,s)+.0035*gur(C,[38,38,1.6],3,s+1)-.014*yum(.16,0,np.abs(gur(C,[7,7,.35],3,s+2)))+.016*yum(.18,.26,gur(C,[1.5,1.5,.7],4,s+3))*(1+.5*gur(C,[12,12,3],3,s+4))
        return -.030*yum(.20,.0,np.abs(gur(C,[8,8,1.5],4,s,.55)))+.016*gur(C,[16,16,5],4,s+1)+.03*gur(C,1.2,3,s+2)   # oluklu kabuk
    return f
def kokyay(P0,r,R_,n=6,uz=3.2,dus=.22):
    L=[]
    for i in range(n): a=i/n*2*PI+R_.uniform(-.3,.3);d=A(math.cos(a),0,math.sin(a));l=r*R_.uniform(.7,1.2)*uz;L.append(([P0+d*r*.45+A(0,r*1.35,0),P0+d*(r*1.05)+A(0,r*.50,0),P0+d*(r+l*.5)+A(0,r*.10-.02,0),P0+d*(r+l)+A(0,-dus,0)],[r*.50,r*.42,r*.24,r*.10]))
    return L
def agac(ad,tip,H,r,tohum,dal=26,kir=.3,y0=.2,ince=1,yat=False,egim=.03,renk=None,boy=2048,ucg=9000,uzun=.13,dalkok=True):
    """ayakta ya da devrik kuru ağaç: gövde, kök, dallar, ince sürgünler"""
    R=np.random.default_rng(tohum);D=A(math.cos(tohum),0,math.sin(tohum));P=[D*egim*H*(t**1.6)+A(.02*H*math.sin(t*4+tohum),H*t,.02*H*math.cos(t*3.3+tohum)) for t in np.linspace(0,1,7)];Rg=[r*q for q in(1.0,.86,.74,.62,.49,.36,.25 if kir else .05)];ds0=kabuk(tip,tohum)
    def ds(a,t,Q,rr): y=Q[:,1];q=yum(r*6,0,y)**2;return ds0(a,t,Q,rr)+rr*(q*(.22+.36*(.5+.5*np.sin(a*5+1.3*np.sin(a*2+tohum)))**1.5)+.05*np.sin(a*3+y*.8))
    hi=[];lo=[];hi.append((*govde(P,Rg,ds,300 if not HIZ else 90,int(H/.018) if not HIZ else int(H/.07),(0,r*.9 if kir else 0),tohum),0));lo.append((*govde(P,Rg,ds,18,int(H/.34)+6,(0,r*.9 if kir else 0),tohum),0));Pc=cr(P,8);al=lambda t:A(*[np.interp(t,np.linspace(0,1,len(Pc)),Pc[:,j]) for j in range(3)])
    def ekle(P,R_,k=0,sn=.012): L=np.linalg.norm(np.diff(np.array(P),axis=0),axis=1).sum();hi.append((*govde(P,R_,ds0 if max(R_)>.05 else (lambda a,t,Q,r_:.10*r_*gur(Q,22,2,1)),36 if max(R_)>.05 else 12,max(8,int(L/.03)),(0,min(R_[-1]*2.5,.1)),tohum+len(hi)),k));lo.append((*govde(P,R_,lambda a,t,Q,r_:0*t,6 if max(R_)>.06 else 4,max(4,len(P)),(0,0),0),k))
    if dalkok:
        for P_,R_ in kokyay(A(0,0,0),r,R): ekle(P_,R_)
    for i in range(dal):
        t=y0+(.98-y0)*((i+R.random()*.8)/dal)**.9;b=al(t);a=i*2.39996+R.uniform(-.6,.6);l=H*uzun*(1.2-t*.75)*R.uniform(.45,1.2);kr=R.random()<.45;l*=.35 if kr else 1;e=R.uniform(-.25,.25)+.35*t;rb=min(r*(1-t*.7)*.34,.012+l*.030)*(1.2 if kr else 1);p=[b];y=A(math.cos(a)*math.cos(e),math.sin(e),math.sin(a)*math.cos(e))
        for k in range(4): p.append(p[-1]+y*l/4);y=y+A(R.uniform(-.22,.22),R.uniform(-.06,.20),R.uniform(-.22,.22));y/=np.linalg.norm(y)
        ekle(p,[rb*1.35,rb,rb*.78,rb*.55,rb*.34])
        if ince and not kr:
            for j in range(R.integers(2,2+3*ince)):
                u=R.uniform(.3,.98);q=p[int(u*4)]+(p[min(4,int(u*4)+1)]-p[int(u*4)])*((u*4)%1);yy=A(*R.normal(0,.55,3))+y*.7;yy/=np.linalg.norm(yy);l2=l*R.uniform(.16,.42);ekle([q,q+yy*l2*.5+A(0,.03*l2,0),q+yy*l2+A(0,R.uniform(-.1,.2)*l2,0)],[max(.007,rb*.42),max(.005,rb*.28),.003])
    v,f,k=birles(hi);a,b,c=birles(lo)
    if yat:
        # devrik: gövde x eksenine yatar, biraz gömülü
        M=lambda v:np.c_[v[:,1]-H*.5,v[:,0]+r*.72,v[:,2]];ho=M(v);lo_=M(a);kk=(ho[:,1]>-.05);k2=(lo_[:,1]>-.10);f2=f[kk[f].any(1)];k=k[kk[f].any(1)];b2=b[k2[b].any(1)];c=c[k2[b].any(1)];v,a,f,b=ho,lo_,f2[:,::-1],b2[:,::-1]
    d=pisir(ad,(v,f,k),(a,b,c),renk,boy,r*.16,1.1);return d
def r_komur(kul=.5,yat=False):
    def renk(P,N,kim):
        l=gur(P,1.1,4,5);l2=gur(P,9,4,6);l3=gur(P,40,2,7);c=kar(A(.010,.010,.011),A(.034,.033,.034),yum(-.4,.5,l+.4*l2));c=kar(c,A(.085,.060,.042),yum(.22,.5,l+.15*l2)*.7);g=yum(.12,.42,l2+.5*l)*.5;c=kar(c,A(.12,.117,.112),g*.55);k=yum(.25,.85,N[:,1]+.35*l2)*kul;c=kar(c,A(.235,.226,.214),k)
        return dict(c=c*(1+.35*l3)[:,None],r=.62+.3*k+.12*l2,hf=lambda Q,k:gur(Q,26,4,20,.6)*.006,ao=aok(.3))
    return renk
def r_kuru(acik=0.,kul=0.,soyuk=False):
    def renk(P,N,kim):
        l=gur(P,.9,4,5);l2=gur(P,7,4,6);l3=gur(P*[1,.16,1] if not soyuk else P*[.16,1,1],34,3,7)
        if soyuk: od=kar(A(.36,.285,.20),A(.52,.455,.37),yum(-.35,.4,l+.3*l2));od=kar(od,A(.40,.37,.33),yum(.05,.5,l)*.6);ka=yum(.05,-.05,0*l);c=od*(1+.45*l3)[:,None]
        else: c=kar(A(.125,.095,.068),A(.225,.195,.165),yum(-.35,.4,l+.35*l2)+acik);c=kar(c,A(.085,.050,.030),yum(.2,.55,l2)*.5);c=c*(1+.30*l3)[:,None]
        k=yum(.2,.85,N[:,1]+.35*l2)*kul;c=kar(c,A(.235,.226,.214),k);return dict(c=c,r=.88+.06*l2,hf=lambda Q,k:gur(Q*([1,.2,1] if not soyuk else [.2,1,1]),40,3,20,.6)*.005+gur(Q,18,3,21)*.004,ao=aok(.3))
    return renk
def sikasgovde(H,r,kul=0.,ad='Sikas_govdesi'):
    """yaprak dipleriyle kaplı kısa gövde"""
    def ds(a,t,Q,rr): i=t/.052;s=np.floor(i);b=a/(2*PI)*13+.5*(s%2);u=(b%1)-.5;v=(i%1);return .030*np.clip(1-(u*1.9)**2,0,1)*(1-v)**.8*1.5-.012+.004*gur(Q,40,3,3)
    P=[(0,-.05,0),(0,H*.35,.01),(.01,H*.7,0),(0,H*1.02,0)];R=[r*1.05,r*1.12,r*1.05,r*.62];hi=govde(P,R,ds,420,int(H/.0028),(0,.03),3);lo=govde(P,R,ds,26,int(H/.045),(0,.03),3)
    def renk(P,N,kim): l=gur(P,5,4,5);l2=gur(P,26,3,6);c=kar(A(.075,.050,.032),A(.19,.145,.095),yum(-.3,.4,l2+.4*l));k=yum(.05,.7,N[:,1]+.3*l)*kul;c=kar(c,A(.235,.226,.214),k);return dict(c=c,r=.9,hf=lambda Q,k:gur(Q*[1,.3,1],70,3,20)*.003,ao=aok(.22))
    return pisir(ad,hi,lo,renk,1024,.03,.2)
# ---- kül örtülü zemin yaması
def zemin(ad,R,f0,renk,boy=1024,n=1600,h=None):
    m=420 if not HIZ else 160;x=np.linspace(-R,R,m);X,Z=np.meshgrid(x,x);r=np.hypot(X,Z)/R;P=np.stack([X,0*X,Z],-1).reshape(-1,3);H=f0(P).reshape(m,m);H=H*yum(1.,.80,r+.10*gur(P,2.2/R*1.3,3,91).reshape(m,m))-.05*yum(.8,1.,r);from k2 import yuzeyag;v,f=yuzeyag(H,x,x);k=(np.hypot(v[:,0],v[:,2])+.0<R*.985);f=f[k[f].all(1)];v,f=kirp(v,f);return pisir(ad,(v,f),azalt(v,f,n,5),renk,boy,R*.04,R*.3,uv='duz')
def r_kul(koyu=0.,s=0):
    def renk(P,N,kim):
        l=gur(P,1.5,4,s+5);l2=gur(P,11,4,s+6);c=kar(A(.135,.129,.122),A(.26,.25,.235),yum(-.35,.4,l+.35*l2)-koyu);w=wor(P,17,s+7);c=kar(c,A(.028,.027,.027),(w[:,2]>.80)*yum(.40,.25,w[:,0]));w2=wor(P,38,s+8);c=kar(c,A(.045,.040,.037),(w2[:,2]>.78)*yum(.42,.3,w2[:,0])*.8);return dict(c=c,r=.96,hf=lambda Q,k:gur(Q,14,4,20,.6)*.012+yum(.38,.12,(lambda w:w[:,0]+(w[:,2]<.80)*9)(wor(Q,17,s+7)))*.012,ao=aok(.5))
    return renk
def kayakul():
    from k1 import kirikkaya
    R=np.random.default_rng(3);K=[]
    for i,(p,b,e) in enumerate([((-.55,.28,0),.85,(1.3,.8,1.)),((.85,.18,.35),.58,(1,.85,1.15)),((.35,.10,-.85),.46,(1.2,.75,.9)),((-1.45,.06,.75),.34,(1,.8,1.)),((1.55,.05,-.45),.28,(1,.9,1.2))]): K.append((A(*p),b,kirikkaya(np.random.default_rng(60+i),14,e,(.62,.92),700+i*20,.05,.10)))
    def kaya(P):
        d=np.full(len(P),9.)
        for p,b,g in K:
            q=(P-p)/b;m=np.linalg.norm(q,axis=1)<2.1;e=np.full(len(P),9.);e[m]=g(q[m])*b;u=(np.linalg.norm(q,axis=1)-1.5)*b;d=np.minimum(d,np.where(m,e,np.maximum(u,.1)))
        return d
    def kul(P): r=np.hypot(P[:,0],P[:,2]);y0=.05*gur(P*[1,0,1],1.1,4,3)+.05*yum(2.2,.6,r)-.10*yum(2.0,2.5,r);d=P[:,1]-y0;up=np.minimum(kaya(P-A(0,.05,0)),kaya(P-A(0,.11,0))+.035)*.9+.006*gur(P,5,3,4);return smin(d,up,.10)
    f=lambda P:np.minimum(kaya(P),np.maximum(kul(P),0*P[:,0]-9)+.0*P[:,0]+np.where(True,0,0)+yum(0,1,0*P[:,0])*0)
    def renk(P,N,kim):
        dk=kaya(P);ku=yum(.006,.024,dk)*yum(.05,.45,N[:,1]+.25*gur(P,8,3,9));ku=np.maximum(ku,yum(.03,.06,dk));l=gur(P,2.,4,5);l2=gur(P,12,4,6);c=kar(A(.055,.050,.046),A(.13,.115,.10),yum(-.35,.4,l+.3*l2));c=kar(c,A(.016,.015,.015),yum(-.1,.5,l)*.55);q=r_kul(0,3)(P,N,kim);c=kar(c*(1+.3*l2)[:,None],q['c'],ku);return dict(c=c,r=.9+.06*ku,hf=lambda Q,k:gur(Q,12,5,20,.6)*.011,ao=aok(.35))
    return sm('Kulle_ortulu_kayalar',f,(-2.5,-.16,-2.1),(2.5,1.45,2.1),.0125,7000,renk,2048,.7,kes=lambda v:(v[:,1]>-.145))
# ---- iskeletler (SDF kemikler)
@njit(parallel=True,cache=True)
def _kon(P,K):
    """K: n×8 (a,b,r1,r2) yuvarlak koni birleşimi; en yakın uzaklık ve dizin"""
    D=np.full(len(P),9.);I=np.zeros(len(P),np.int64)
    for n in prange(len(P)):
        m=9.;mi=0
        for i in range(len(K)):
            bx,by,bz=K[i,3]-K[i,0],K[i,4]-K[i,1],K[i,5]-K[i,2];px,py,pz=P[n,0]-K[i,0],P[n,1]-K[i,1],P[n,2]-K[i,2];L=bx*bx+by*by+bz*bz+1e-12;t=min(1.,max(0.,(px*bx+py*by+pz*bz)/L));dx,dy,dz=px-bx*t,py-by*t,pz-bz*t;d=math.sqrt(dx*dx+dy*dy+dz*dz)-(K[i,6]*(1-t)+K[i,7]*t)
            if d<m: m=d;mi=i
        D[n]=m;I[n]=mi
    return D,I
class Kem:
    def __init__(s): s.K=[];s.E=[]
    def k(s,a,b,r,r2=None): s.K.append([*a,*b,r,r if r2 is None else r2])
    def uzun(s,a,b,r,uc=1.7):   # uzun kemik: ince gövde, kalın başlar
        a,b=A(*a),A(*b);m1=a+(b-a)*.16;m2=a+(b-a)*.84;s.k(a,m1,r*uc,r);s.k(m1,m2,r*.95,r);s.k(m2,b,r,r*uc*.95)
    def yay(s,P,R,n=5): C=cr(P,n);R=np.interp(np.linspace(0,1,len(C)),np.linspace(0,1,len(R)),R);[s.k(C[i],C[i+1],R[i],R[i+1]) for i in range(len(C)-1)]
    def omur(s,p,yon,b,diken=1.,yan=.8,ust=(0,1,0)):
        p=A(*p);y=bir(A(*yon));u=A(*ust);u=bir(u-y*(u@y));w=np.cross(y,u);s.k(p-y*b*.42,p+y*b*.42,b*.52,b*.50);s.k(p+u*b*.3,p+u*b*(.6+1.3*diken)-y*b*.35,b*.17,b*.15);[s.k(p+u*b*.25,p+w*q*b*(.5+yan)+u*b*.15,b*.15,b*.10) for q in(1,-1)]
    def el(s,c,r,rot=None,op='+'): s.E.append((A(*c),A(*r),rot,op))
    def __call__(s,P,k=.02):
        d=_kon(np.ascontiguousarray(P),np.array(s.K,float))[0]
        for c,r,M,op in s.E:
            q=P-c;q=q if M is None else q@M;k0=np.linalg.norm(q/r,axis=1);k1=np.linalg.norm(q/r**2,axis=1)+1e-9;e=k0*(k0-1)/k1;d=smin(d,e,k) if op=='+' else smax(d,-e,k*.6)
        return d
def donM(y=0,p=0,r=0):
    cy,sy,cp,sp,cr_,sr=*[f(a) for a in(y,) for f in(math.cos,math.sin)],*[f(a) for a in(p,) for f in(math.cos,math.sin)],*[f(a) for a in(r,) for f in(math.cos,math.sin)];return np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cp,-sp],[0,sp,cp]])@np.array([[cr_,-sr,0],[sr,cr_,0],[0,0,1]])
def r_kemik(zem,gom,ren,esik=.012,s=0):
    def renk(P,N,kim):
        dz=zem(P);b=yum(esik*.3,esik*1.6,gom(P));l=gur(P,2.,4,s+5);l2=gur(P,16,4,s+6);c=kar(A(*ren[0]),A(*ren[1]),yum(-.35,.4,l+.35*l2));c=kar(c,A(*ren[2]),yum(.1,.5,l2)*.55);q=ren[3](P,N,kim);ust=yum(.55,.95,N[:,1]+.3*l2)*ren[4];c=kar(c,q['c'],np.maximum(b,ust));w=wor(P,[60,60,60],s+8);return dict(c=c,r=.72+.24*b,hf=lambda Q,k:gur(Q,30,4,20,.6)*.0035*ren[5]+gur(Q,10,3,21)*.006*ren[5],ao=aok(.3))
    return renk
def triseratops():
    """yan yatmış, yarı küle gömülü Triceratops iskeleti; +x baş"""
    K=Kem();R=np.random.default_rng(8);om=lambda t:A(-2.0+3.9*t,.72+.20*math.sin(t*2.6)-.18*t,.10*math.sin(t*4))
    for i in range(21): t=i/20;K.omur(om(t),om(min(1,t+.02))-om(max(0,t-.02)),.155+.03*math.sin(t*3),1.25 if t<.8 else .8,.9)
    for i in range(20): t=i/19;K.omur((-2.15-1.9*t,.66-.60*t,.06+.55*t*t),(-1,-.32,.5*t),.13*(1-.72*t),.9*(1-t*.6),.6*(1-t))
    for i in range(12):   # kaburgalar: üst yan dik, bazıları kırık
        t=.16+.62*i/11;p=om(t);b=1.20*math.sin(.45+2.2*(i+1)/13)+.12
        for q in(1,-1):
            kr=R.random()<(.20 if q>0 else .45);u=b*(R.uniform(.35,.6) if kr else 1);P=[p+A(0,.05,q*.10),p+A(-.06,.16*u,q*.50*u),p+A(-.14,-.16*u,q*.86*u),p+A(-.18,-.62*u,q*.80*u)];P=P if q<0 else [p+A(0,.05,.10),p+A(-.05,.30*u,.42*u),p+A(-.12,.20*u,.88*u),p+A(-.16,-.36*u,1.05*u)];K.yay(P,[.055,.05,.045,.032],5)
    K.el((-1.95,.62,.42),(.55,.13,.16),donM(.1,.25,.25));K.el((-1.95,.62,-.30),(.55,.13,.16),donM(-.1,-.25,.2));K.uzun((-1.75,.50,.55),(-1.05,.20,1.30),.095);K.uzun((-1.05,.20,1.30),(-1.60,.04,1.75),.07);K.uzun((1.45,.42,.62),(1.30,.10,1.30),.085);K.uzun((1.30,.10,1.30),(1.85,.02,1.55),.06);K.el((1.25,.55,.50),(.42,.20,.05),donM(.2,.5,.5))
    # kafatası: fırfır, boynuzlar, gaga
    M=donM(.35,-.30,-.12);o=A(2.35,.52,-.05);B=lambda p:o+M@A(*p)
    fr=[B((-.50-.42*math.cos(a)*1.25-.18,.30+.72*abs(math.sin(a))**.9*.55+.22*math.cos(a),.88*math.sin(a)*1.05)) for a in np.linspace(-1.75,1.75,17)];K.yay(fr,[.055]*17,3)
    for a in np.linspace(-1.7,1.7,27): e=B((-.50-.42*math.cos(a)*1.25-.18,.30+.72*abs(math.sin(a))**.9*.55+.22*math.cos(a),.88*math.sin(a)*1.05));g=B((-.05,.18,.26*math.sin(a)));m=(e+g)/2+M@A(-.06,.05,0);K.yay([g,m,e],[.06,.030,.045],3)
    K.el(B((.20,.06,0)),(.58,.26,.25),M.copy());K.el(B((.78,-.06,0)),(.42,.22,.13),M@donM(0,0,-.18));K.yay([B((1.02,.0,0)),B((1.20,-.12,0)),B((1.20,-.33,0))],[.13,.09,.03],4)
    for q in(1,-1): K.yay([B((.10,.24,q*.17)),B((.30,.55,q*.24)),B((.66,.82,q*.28)),B((1.02,.98,q*.25))],[.105,.085,.055,.014],5);K.el(B((.22,.10,q*.25)),(.11,.10,.10),None,'-');K.el(B((.72,.0,q*.14)),(.15,.09,.08),None,'-');K.yay([B((-.20,-.22,q*.24)),B((.35,-.36,q*.20)),B((.95,-.36,q*.05))],[.09,.10,.06],4)
    K.k(B((.74,.10,0)),B((.86,.36,0)),.09,.025)
    def zem(P): r=np.hypot(P[:,0]*.62,P[:,2]);return P[:,1]-(.06*gur(P*[1,0,1],.8,4,3)+.20*np.exp(-((P[:,0]+.2)/1.9)**2-(P[:,2]/.9)**2)+.13*np.exp(-((P[:,0]-2.4)/.7)**2-(P[:,2]/.7)**2)-.22*yum(1.75,2.5,r))
    dn=lambda P:K(P,.03)+.008*gur(P,7,3,4)
    f=lambda P:smin(dn(P),zem(P),.055)
    d=sm('Triceratops_iskeleti',f,(-4.4,-.25,-2.45),(4.1,1.85,2.45),.0155,15000,r_kemik(zem,dn,((.40,.35,.27),(.58,.53,.43),(.20,.165,.12),r_kul(0,4),.55,1.),.012),2048,.8,az=.01,kes=lambda v:v[:,1]>-.235);return d
def kucukiskelet():
    """kül altında kalmış küçük sürüngen: ~1,1 m, kıvrık ölüm duruşu"""
    K=Kem();R=np.random.default_rng(4);om=lambda t:A(-.18+.40*t,.030+.012*math.sin(t*3),.05*math.sin(t*3.2));
    for i in range(17): t=i/16;K.omur(om(t),om(t+.02)-om(t-.02),.020,.8,.8)
    for i in range(8): t=(i+1)/8;a=t*2.1;K.omur(om(1)+A(.16*math.sin(a),.012*t,-.16*(1-math.cos(a))),(math.cos(a),0,-math.sin(a)),.016,.5,.7)
    for i in range(24): t=(i+1)/24;a=t*2.6;K.omur(om(0)-A(.26*math.sin(a)*(1+.3*t),.010*t,.22*(1-math.cos(a))),(-math.cos(a),0,-math.sin(a)),.017*(1-.72*t),.6*(1-t),.5*(1-t))
    for i in range(12):
        t=.22+.66*i/11;p=om(t);b=.105*math.sin(.5+2.1*(i+1)/13)
        for q in(1,-1): u=b*(.5 if R.random()<.25 else 1);K.yay([p+A(0,.008,q*.012),p+A(-.010,.040*(u/b),q*.055*(u/b)),p+A(-.02,.010,q*.105*(u/b))],[.0060,.0055,.0035],4)
    K.uzun((-.17,.03,.05),(-.09,.022,.17),.011);K.uzun((-.09,.022,.17),(-.21,.010,.235),.0085);K.uzun((-.21,.010,.235),(-.15,.006,.30),.006);K.uzun((-.17,.03,-.03),(-.27,.022,-.13),.011);K.uzun((-.27,.022,-.13),(-.15,.010,-.20),.0085);K.uzun((.17,.03,.06),(.22,.020,.15),.009);K.uzun((.22,.020,.15),(.14,.008,.20),.007)
    for q in range(4): K.yay([(-.15+.004*q,.006,.30),(-.12+.012*q,.008,.345-.004*q),(-.10+.018*q,.004,.38-.010*q)],[.0045,.004,.002],3);K.yay([(.14,.008,.20),(.12-.010*q,.008,.235),(.11-.016*q,.004,.26-.005*q)],[.004,.0035,.0018],3)
    o=om(1)+A(.16*math.sin(2.1),.022,-.16*(1-math.cos(2.1)));M=donM(2.5,0,.10);B=lambda p:o+M@A(*p);K.el(B((.035,.022,0)),(.052,.034,.032),M);K.el(B((.095,.010,0)),(.060,.020,.018),M)
    for q in(1,-1): K.el(B((.040,.030,q*.026)),(.018,.017,.016),None,'-');K.el(B((.085,.018,q*.018)),(.016,.009,.010),None,'-');K.el(B((.008,.020,q*.030)),(.014,.014,.012),None,'-');K.yay([B((-.01,-.012,q*.028)),B((.07,-.020,q*.022)),B((.150,-.012,q*.004))],[.008,.009,.005],4)
    [K.k(B((.060+.012*i,.000,q*(.019-.0016*i))),B((.061+.012*i,-.012,q*(.019-.0016*i))),.0024,.0008) for i in range(8) for q in(1,-1)]
    def zem(P): r=np.hypot(P[:,0],P[:,2]);return P[:,1]-(.016*gur(P*[1,0,1],5,4,3)+.014*yum(.40,.1,r)-.05*yum(.46,.62,r)+.022*yum(.05,.35,gur(P*[1,0,1],3.,2,9)))
    dn=lambda P:K(P,.006)+.0012*gur(P,40,3,4);f=lambda P:smin(dn(P),zem(P),.010)
    return sm('Kucuk_iskelet',f,(-.66,-.055,-.60),(.66,.13,.60),.0028,9000,r_kemik(zem,dn,((.42,.37,.28),(.60,.55,.45),(.21,.17,.12),r_kul(.1,7),.35,.12),.0022,3),2048,.15,az=.01,kes=lambda v:v[:,1]>-.052)
if __name__=='__main__':
    KH=['#2b2824','#3b352e','#4b443b'];SR=['#8f7a34','#a08a45','#6b4a26']
    for h in sys.argv[1:]:
        if h=='k1': karo('yanmis_1',dict(ad='Kömürleşmiş kozalaklı gövdesi',olcek='1 birim = 1 m'),agac('Yanik_agac','komur',11.5,.30,5,30,1,.16,1,renk=r_komur(.45),uzun=.11),zemin('Kul_zemin',1.9,lambda P:.10*np.exp(-(np.hypot(P[:,0],P[:,2])/.8)**2)+.05*gur(P,1.4,4,3)+.02,r_kul(.05,1)))
        if h=='k2': karo('yanmis_2',dict(ad='Devrilmiş yanık kütük',olcek='1 birim = 1 m'),agac('Yanik_kutuk','komur',7.5,.36,12,14,1,.12,0,True,.01,renk=r_komur(.85),uzun=.07))
        if h=='k3':
            d,c=yaprakdoku('Kullu_egrelti','egrelti',KH,.10,.55,3);L=[yaprakag('Egrelti_1','egr1',d,c,.42,.2,1.,.12,1,kiv=.05),yaprakag('Egrelti_2','egr2',d,c,.55,-.3,.85,.25,2,kiv=.06,yer=(.75,0,.35)),yaprakag('Egrelti_3','egr3',d,c,.6,.3,.7,.3,3,kiv=.06,yer=(-.5,0,.65))];karo('yanmis_3',dict(ad='Kül kaplı eğrelti öbeği',olcek='1 birim = 1 m'),zemin('Kul_zemin',1.35,lambda P:.05*gur(P,2.,4,3)+.05,r_kul(0,2)),*L)
        if h=='k4': karo('yanmis_4',dict(ad='Külle örtülü kayalar',olcek='1 birim = 1 m'),kayakul())
        if h=='k5': karo('yanmis_5',dict(ad='Yarı küle gömülü Triceratops iskeleti',olcek='1 birim = 1 m',boy='yaklaşık 7,5 m'),triseratops())
        if h=='t1': karo('olen_1',dict(ad='Yapraksız kurumuş kozalaklı',olcek='1 birim = 1 m'),agac('Kuru_kozalakli','oluk',14.,.30,9,46,0,.18,2,renk=r_kuru(.1,.25),uzun=.13,ucg=14000),zemin('Kul_zemin',1.7,lambda P:.08*np.exp(-(np.hypot(P[:,0],P[:,2])/.8)**2)+.04*gur(P,1.4,4,3)+.02,r_kul(.1,5)))
        if h=='t2':
            d,c=yaprakdoku('Sararmis_egrelti','egrelti',SR,.12,.10,5);L=[yaprakag('Egrelti_1','egr1',d,c,.25,.2,1.,.08,1,kiv=.04),yaprakag('Egrelti_2','egr3',d,c,.35,-.3,.95,.15,2,kiv=.05,yer=(.85,0,.25)),yaprakag('Egrelti_3','egr2',d,c,.5,.3,.8,.25,3,kiv=.06,yer=(-.35,0,.8))];karo('olen_2',dict(ad='Sararmış eğrelti öbeği',olcek='1 birim = 1 m'),zemin('Kul_zemin',1.35,lambda P:.05*gur(P,2.,4,3)+.04,r_kul(.15,2)),*L)
        if h=='t3':
            d,c=yaprakdoku('Kullu_sikas','sikas',['#5c5334','#6f6440','#4a3a22'],.02,.62,7);karo('olen_3',dict(ad='Kül kaplı sikas',olcek='1 birim = 1 m'),zemin('Kul_zemin',1.5,lambda P:.05*gur(P,1.8,4,3)+.05*np.exp(-(np.hypot(P[:,0],P[:,2])/.5)**2)+.03,r_kul(0,4)),sikasgovde(.9,.17,.6),yaprakag('Sikas_yapraklari','sikas1',d,c,.38,.1,1.1,.10,2,kiv=.03,yer=(0,.0,0)))
        if h=='t4': karo('olen_4',dict(ad='Devrilmiş gövde',olcek='1 birim = 1 m'),agac('Devrik_govde','oluk',9.,.34,15,18,1,.15,1,True,.01,renk=r_kuru(.05,.75),uzun=.08))
        if h=='t5': karo('olen_5',dict(ad='Kül altında kalmış küçük hayvan kemikleri',olcek='1 birim = 1 m',boy='yaklaşık 1,1 m'),kucukiskelet())
