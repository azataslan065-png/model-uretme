from cek import *
S=ico(8 if HIZ or 'a' not in sys.argv[1:] else 9);D=S[0];F=S[1];R=np.random.default_rng(66)
@njit(parallel=True,cache=True)
def krater(D,C,r,de,q):
    """C: yön, r: açısal yarıçap; çanak + kalkık kenar + örtü"""
    o=np.zeros(len(D));
    for n in prange(len(D)):
        s=0.
        for i in range(len(C)):
            c=D[n,0]*C[i,0]+D[n,1]*C[i,1]+D[n,2]*C[i,2]
            if c<math.cos(min(3.1,r[i]*2.4)): continue
            a=math.acos(min(1.,c))/r[i]*(1+.10*math.sin(7.3*D[n,0]/r[i]*.3+i)+.07*math.sin(5*D[n,1]/r[i]*.4+2*i))
            if a<1: s+=-de[i]*(1-a*a)*(1. if a>.35 else 1.)+de[i]*q[i]*a**6
            else: s+=de[i]*q[i]*math.exp(-(a-1)*3.6)
        o[n]=s
    return o
def sekil(tohum=66):
    R=np.random.default_rng(tohum);ek=A(5.75,4.55,4.75);P=D*ek;r=1/np.sqrt(((D/ek)**2).sum(1));P=D*r[:,None]
    # iri biçim: düz kırık yüzler + loblar
    g=gur(D,1.0,2,2)*.60+gur(D,2.3,2,5)*.14
    dz=np.zeros(len(D))
    for i in range(15): u=bir(R.normal(size=3)*[1,1.15,1.1]);h=(1/np.sqrt(((u/ek)**2).sum()))*R.uniform(.84,.97);c=D@u;lim=np.where(c>.05,h/np.maximum(c,.05),99);k=r+g+dz;dz+=smin(k,lim,.35)-k
    r=r+g+dz
    # kraterler: büyükten küçüğe güç yasası
    n=150 if HIZ else 1500;ra=.036*(1-R.random(n))**(-1/1.8);ra=np.sort(np.clip(ra,0,.52))[::-1];ra=np.where(ra>.17,np.where(np.arange(n)<7,ra,.13),ra);ra[:6]=[.50,.36,.30,.26,.22,.19];C=bir(R.normal(size=(n,3)));C[0]=bir(A(.35,.25,.95));C[1]=bir(A(-.85,.45,.2));C[2]=bir(A(.8,-.35,-.3));es=R.random(n);de=ra*4.9*np.where(ra>.18,.26,.235)*(1-.6*es);q=.15*(1-.5*es)+.05
    kr=krater(D,C,ra,de,q);kr=np.maximum(kr,-1.5);r=r+kr
    # derin yarık: kıvrımlı büyük çember yayı
    u=bir(A(.25,.93,-.28));v=bir(np.cross(u,A(0,0,1)));w=np.cross(u,v);la=np.arcsin(np.clip(D@u,-1,1));lo=np.arctan2(D@w,D@v);yol=.10*np.sin(lo*2.3+.6)+.05*np.sin(lo*6.1)+.035*gur(D,6,3,9);gen=(.035+.03*gur(D,3,2,11))*yum(-1.55,-.9,lo)*yum(1.9,1.1,lo);gen=np.maximum(gen,0);x=np.abs(la-yol+.12);ya=np.where(gen>1e-3,np.clip(1-x/np.maximum(gen*1.9,1e-4),0,1),0);r=r-(.95*yum(0,.55,ya)+.25*ya)
    r=r+.10*np.exp(-((x-gen*2.1)/.03)**2)*(gen>.004)
    # iri kayalar ve orta pürüz
    w1=wor(D*5,1.5,3);ky=yum(.34,.12,w1[:,0])*(w1[:,2]>.90)*.11;w2=wor(D*5,3.6,4);k2=yum(.34,.15,w2[:,0])*(w2[:,2]>.80)*.038;w3=wor(D*5,8.,5);k3=yum(.36,.14,w3[:,0])*(w3[:,2]>.66)*.022
    duz=yum(-.05,-.45,kr)*.8;r=r+(ky+k2+k3)*(1-duz*.6)+gur(D*5,1.3,6,13,.48)*.04*(1-duz*.7)
    r=r*1.058;return D*r[:,None],dict(kr=kr,ya=ya,ky=ky+k2)
def tas(P,N,kim):
    """karbonlu kondrit yüzeyi: çok koyu, kahve lekeli, çukurlarda ince toz"""
    n=len(P);l=gur(P,.55,5,31);l2=gur(P,2.6,4,32);y=(bir(P)*N).sum(1);c=A(.030,.029,.029)*np.ones((n,1));c=kar(c,A(.046,.037,.030),yum(.16,.5,l)*.7);c=kar(c,A(.019,.020,.023),yum(-.05,-.4,l)*.8);c=c*(1+.38*l2+.25*gur(P,9,3,33))[:,None]
    w=wor(P,7.5,41);par=(w[:,2]>.80)*yum(.5,.25,w[:,0]);c=c*(1+.55*par)[:,None];toz=yum(.90,.985,y+.04*l2);c=kar(c,A(.050,.047,.044),toz*.62)
    hf=lambda Q,k:gur(Q,5.5,5,51,.58)*.020+gur(Q,4,4,52,.5,True)*.010+yum(.36,.12,(lambda w:w[:,0]+(w[:,2]<.5)*9)(wor(Q,14,53)))*.014-yum(.30,.12,(lambda w:w[:,0]+(w[:,2]<.6)*9)(wor(Q,9,54)))*.012+yum(.38,.14,(lambda w:w[:,0]+(w[:,2]<.35)*9)(wor(Q,30,55)))*.005
    def ao(c,AO,H,N): return c*(.45+.55*AO)[:,None],{}
    return dict(c=c,r=.93-.06*toz+.03*l2,hf=hf,ao=ao)

def giris():
    """atmosfere girerken: ön yüz (+z) akkor, erimiş; arka koyu"""
    V,_=sekil();y=bir(V);z=y[:,2];on=yum(.05,.75,z+.10*gur(y,2.5,3,71));a=np.arctan2(y[:,1],y[:,0]);P2=np.c_[np.cos(a)*3.2,np.sin(a)*3.2,z*1.1]   # merkezden geriye akan oluklar
    r=np.linalg.norm(V,axis=1);yu=r.copy();m=trimesh.Trimesh(V,F,process=False)
    akis=gur(P2*[1.6,1.6,.55],1.3,4,72)*.20+gur(P2*[3.5,3.5,.9],1.3,3,73,.5,True)*.10;ort=5.2+.55*gur(y,1.0,2,2)+.3*np.abs(y[:,0]);r=r*(1-on*.62)+(ort+akis)*on*.62
    w=wor(y*5,1.7,74);r-=on*.10*yum(.10,.0,w[:,1]-w[:,0]);return y*r[:,None]
def renk_g(P,N,kim):
    q=tas(P,N,kim);y=bir(P);z=y[:,2];n1=gur(P,.5,4,75);n2=gur(P,1.9,4,76);b=kim>0;on=(y*N).sum(1)*.35+z*.9;on=np.where(b,N[:,2]*.8+.1,on);T=yum(.02,1.15,on+.22*n1+.10*n2)
    w=wor(P+.25*np.stack([gur(P,1.2,3,77),gur(P,1.2,3,78),gur(P,1.2,3,79)],1),.95,80);c1=yum(.085,.0,w[:,1]-w[:,0]);w2=wor(P,2.6,81);c2=yum(.07,.0,w2[:,1]-w2[:,0]);cat=np.maximum(c1,c2*.75)
    kab=yum(.25,-.25,n2+.5*n1)*yum(.95,.55,T)   # soğuyan kabuk adaları
    s=T*(1-.62*kab)+cat*.45*yum(.10,.45,T)+cat*.30*yum(-.25,.15,on)*(T<.5)*(n1>-.2);ak=yum(.04,.35,T);q['c']=kar(q['c'],A(.020,.016,.014),ak)*(1-.6*yum(.5,1,T))[:,None];q['r']=q['r']*(1-ak)+ak*(.42+.35*kab);s=np.where(s>.62,.62+(s-.62)*.45,s)+.20*yum(.72,1.0,z)*(1+.6*n1);w3=wor(P+.2*gur(P,2,3,83)[:,None],1.5,84);pl=yum(.03,.16,w3[:,1]-w3[:,0]);s=s*(1-.26*pl*yum(.30,.6,T)*yum(1.02,.70,z+.2*n1)*(.3+w3[:,2]));q['e']=kor(s)*.62*(.9+.45*n2)[:,None].clip(.3)
    h0=q['hf'];q['hf']=lambda Q,k:h0(Q,k)*.8-.02*yum(.10,0,(lambda w:w[:,1]-w[:,0])(wor(Q,2.6,81)));e0=q['e']
    q['ao']=lambda c,AO,H,N:(c*(.45+.55*AO)[:,None],dict(e=e0*(.72+.28*(1-AO)*2)[:,None]))
    return q
def duzlem(n,R,el=(1,1,1),ic=(.55,.95)): u=bir(R.normal(size=(n,3)));d=R.uniform(*ic,n);e=A(*el);return u/e,d
def kirikkaya(R,n=16,el=(1,1,1),ic=(.6,.95),sf=71,pur=.05,yuv=.03):
    U,d=duzlem(n,R,el,ic);L=np.linalg.norm(U,axis=1)
    def f(P):
        Q=P+np.stack([gur(P,1.5,3,sf+i) for i in range(3)],1)*.10;x=np.full(len(P),-9.)
        for u,a,l in zip(U,d,L): x=smax(x,(Q@u-a)/l,yuv)
        return x+gur(P,2.6,5,sf+9,.55)*pur
    return f
def parca(i):
    R=np.random.default_rng(300+i);el=[(1.25,.85,.95),(1.5,.65,.8),(.9,1.15,.9),(1.7,.75,.6),(1,1,.75),(1.2,.6,1.15)][i];kab=bir(R.normal(size=3));g=kirikkaya(R,[14,13,17,12,11,15][i],el,(.58,.92),90+10*i,.045)
    yar=[.95,1.05,.9,1.1,.95,1.0][i]
    def f(P):
        x=g(P);k=np.linalg.norm(P/A(*el)*1.,axis=1)-.80*yar;w=wor(P,3.1,20+i);kub=(k*.72+.05*yum(0,.5,w[:,0])-.03);t=yum(-.10,.16,P@kab+.10*gur(P,2,3,5+i));return np.maximum(x,kub*t+x*(1-t))   # bir yüz yuvarlak erime kabuğu
    v,q=sdfag(f,(-2.1,)*3,(2.1,)*3,.0105);v,q=enbuyuk(v,q,.5);v=v-v.mean(0);B=[9,14,6,18,7.5,11][i]/np.ptp(v,axis=0).max()
    def renk(P,N,kim):
        p=P/B;t=yum(.0,.14,p@kab+.08*gur(p,3,4,7+i)+.10*(N@kab-.3));l=gur(p,2.2,5,8+i);ic=kar(A(.085,.083,.082),A(.15,.14,.13),yum(-.3,.4,l));kn=wor(p,17,9);ic=kar(ic,A(.27,.25,.22),(kn[:,2]>.72)*yum(.42,.30,kn[:,0])*.8);ic=kar(ic,A(.10,.055,.03),(kn[:,2]<.07)*yum(.40,.3,kn[:,0])*.7);ic=ic*(.8+.4*gur(p,20,3,11)+.2*l)[:,None]
        di=A(.012,.011,.011)*np.ones((len(P),1));di=kar(di,A(.05,.028,.018),yum(.1,.5,l)*.6);c=kar(ic,di,t);d=p+.16*np.stack([gur(p,2.4,4,41+j) for j in range(3)],1)
        w=wor(d,1.25,60+i);x=w[:,1]-w[:,0];ka=.006+.050*gur(p,1.3,3,61);ca=yum(ka.clip(.001),.0,x)*yum(.0,.012,ka);hal=yum(.10,.0,x)*yum(.0,.02,ka);w2=wor(d,3.1,65+i);c2=yum(.016,.0,w2[:,1]-w2[:,0])*yum(.20,.02,x)*yum(.0,.02,ka);ca=np.maximum(ca,c2*.6);e=kor(ca*.80+hal*.10*yum(-.2,.4,l))*(.9+.5*gur(p,7,3,66))[:,None].clip(.2);c=kar(c,A(.016,.012,.010),hal*.8)
        hf=lambda Q,k:B*((lambda p:gur(p,9,5,67,.6)*.014+gur(p,34,3,68)*.004-.022*yum(.05,0,(lambda w:w[:,1]-w[:,0])(wor(p+.16*np.stack([gur(p,2.4,4,41+j) for j in range(3)],1),1.25,60+i))))(Q/B))
        return dict(c=c,r=kar(np.full((len(P),1),.86),np.full((len(P),1),.50),t)[:,0]+.1*l,hf=hf,e=e,ao=lambda c,AO,H,N:(c*(.4+.6*AO)[:,None],{}))
    v=v*B;return pisir(f'Parca_{i+1}',(v,q),azalt(v,q,3600),renk,1024,B*.05,B*.5)
if __name__=='__main__':
    h=sys.argv[1:] or ['a','g','p']
    if 'a' in h: V,_=sekil();d=pisir('Asteroit',(V,F),azalt(V,F,26000),tas,2048,.18,2.2);glb(CIK+'asteroit.glb',[d],dict(ad='Asteroit, uzayda',olcek='1 birim = 1 km',cap='10 km'));print(np.ptp(V,axis=0),(trimesh.Trimesh(V,F,process=False).volume*6/PI)**(1/3))
    if 'g' in h:
        V=giris();hi=[(V,F,0)];R=np.random.default_rng(8);T,G=ico(6);L=[];  # yanlardan kopan küçük parçalar
        for j in range(16):
            a=R.uniform(0,2*PI);z=R.uniform(-3.4,2.2);ro=math.sqrt(max(1,1-(z/5.2)**2)*27)*R.uniform(1.04,1.32)+.35*max(0,-z)*.4;b=R.choice([.16,.22,.3,.42,.62],p=[.3,.28,.2,.14,.08]);U,d=duzlem(11,R,(1,1,1),(.6,1));s=np.full(len(T),9.)
            for u,e in zip(U,d): s=np.minimum(s,np.where(T@u>.05,e/np.maximum(T@u,.05),9))
            s=np.minimum(s,1.1)*(1+.12*gur(T,2.2,4,j));L.append((T*s[:,None]*b*[1,1,1.3]+A(math.cos(a)*ro*1.05,math.sin(a)*ro*.9,z),G,1+j))
        D0=pisir('Asteroit_giris',(V,F),azalt(V,F,24000),renk_g,2048,.22,2.2);v,f,k=birles(L);lo=birles([(*azalt(x[0],x[1],360),x[2]) for x in L]);D1=pisir('Kopan_parcalar',(v,f,k),lo,renk_g,1024,.05,.4);glb(CIK+'asteroit_giris.glb',[D0,D1],dict(ad='Asteroit, atmosfere girerken',olcek='1 birim = 1 km',yon='akkor yüz +Z, hareket yönü +Z'))
    if 'p' in h:
        L=[parca(i) for i in range(6)];[glb(CIK+f'parca_{i+1}.glb',[d]) for i,d in enumerate(L)]
