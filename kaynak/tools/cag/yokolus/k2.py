from cek import *
from yer import asin,kay
def yuzeyag(H,x,z):
    """yükseklik ızgarası → ağ (y yukarı)"""
    n,m=H.shape;X,Z=np.meshgrid(x,z);v=np.stack([X,H,Z],-1).reshape(-1,3);i=np.arange(n*m).reshape(n,m);a,b,c,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();return v,np.concatenate([np.stack([a,c,b],1),np.stack([b,c,d],1)])
from scipy.ndimage import map_coordinates as mc,gaussian_filter as gf
def krater():
    """180 km çap; 1 birim = 1 km, düşey 7,5 kat"""
    Y=150;N=500 if HIZ else 1100;x=np.linspace(-Y,Y,N);X,Z=np.meshgrid(x,x);P=np.stack([X,0*X,Z],-1).reshape(-1,3);g=lambda f,o=4,s=0,**k:gur(P,f,o,s,**k).reshape(N,N)
    th=np.arctan2(Z,X);r0=np.hypot(X,Z);r=r0+g(.018,4,1)*9+g(.05,3,2)*4.2+g(.13,3,8)*1.5;K=7.5
    cs=np.stack([np.cos(th),np.sin(th),0*th],-1).reshape(-1,3);tg=lambda f,o,sd:gur(cs*f,1,o,sd).reshape(N,N)
    h=np.full((N,N),0.);tab=-1.0
    h=tab+.13*g(.05,4,3)
    hk=np.exp(-((r-40-3*g(.03,2,4))/5.4)**2);en=np.clip(.62+.95*g(.035,3,5),.06,1.3);h+=hk*en*(.50+.95*g(.16,5,6,rid=True))
    yuk=np.zeros((N,N));kat=[(61,.13,1),(69,.19,2),(78,.26,3),(90.5,.52,4)]
    for i,(R,d,q) in enumerate(kat):
        Ri=R+(6.5 if i<3 else 3.2)*tg(2.1,4,20+i)+2.2*tg(7,3,24+i)+1.4*g(.11,3,30+i);va=np.clip(.95+1.25*tg(1.7,3,40+i),.12,1.7) if i<3 else 1+.25*tg(2.2,3,44);b=yum(-.9,.9,r-Ri);ge=np.clip((r-Ri)/9,0,1);yuk+=d*va*b-.13*ge*b*(r<97)*va
    tz=yum(56,64,r)*yum(97,90,r);yuk+=tz*(.16*g(.13,5,46,rid=True)-.05+.05*g(.3,3,47))
    h+=yuk;kn=np.exp(-((r-91)/3.6)**2);h+=.26*kn*(.8+.9*g(.10,3,7)+.5*tg(5,3,48))
    dis=yum(88,94,r);ak=(r/91).clip(1)**-3.;
    # saçılmış moloz ışınları
    Q=np.stack([np.cos(th)*7,np.sin(th)*7,np.log(r0+1)*.55],-1).reshape(-1,3);isn=gur(Q,1.,4,9).reshape(N,N);isn2=gur(Q*[2.7,2.7,1.5],1.,3,10).reshape(N,N);ray=yum(.02,.42,isn+.35*isn2)*dis*yum(150,105,r0);h+=dis*ak*(.20+.34*isn2+.26*g(.14,5,11,rid=True))+ray*.26*ak**.55
    # ikincil çukurlar
    R=np.random.default_rng(3)
    for _ in range(40 if HIZ else 230):
        a=R.uniform(0,2*PI);q=R.uniform(99,146);c=R.uniform(.5,1.7)*(1.5 if R.random()<.1 else 1);d=np.hypot(X-math.cos(a)*q,Z-math.sin(a)*q)/c;h+=np.where(d<1,-.055*c*(1-d*d),.018*c*np.exp(-(d.clip(1)-1)*3))*(d<4)
    h=h*K;hm=h.copy()
    if not HIZ: pur=np.ones((N,N));h=np.ascontiguousarray(h*3.2);asin(h,pur*.5,260000,5,1.);h/=3.2;kay(h,np.full((N,N),.34),6)
    # erimiş kaya: en alçak yerlere dolar, yüzeyi düz
    sv=(tab-.015)*K;er=yum(.0,.5,sv+.75-gf(h,1.2))*(r<60);h=np.where(er>0,np.maximum(h,sv*er+h*(1-er)),h)
    v,f=yuzeyag(h,x,x);k=(r0.reshape(-1)[f]<147).all(1);v,f=kirp(v,f[k]);return v,f,dict(x=x,h=h,er=er,ray=ray,r=r,yuk=yuk)
def renk_k(G):
    x=G['x'];s=x[1]-x[0]
    def al(a,P): return mc(a,[(P[:,2]-x[0])/s,(P[:,0]-x[0])/s],order=1,mode='nearest')
    def f(P,N,kim):
        r=al(G['r'],P);er=al(G['er'],P);ray=al(G['ray'],P);eg=1-N[:,1];h=P[:,1];l=gur(P,.07,4,51);l2=gur(P,.5,4,52);l3=gur(P,2.,3,53)
        dok=kar(A(.125,.112,.092),A(.052,.050,.046),yum(-.3,.35,l))*(1+.35*l2+.2*l3)[:,None]   # döküntü: gri-boz
        c=dok;c=kar(c,A(.27,.24,.19),ray*(.55+.5*l2).clip(0,1)*.85)
        gr=kar(A(.20,.145,.12),A(.115,.10,.095),yum(-.3,.3,l2));hk=np.exp(-((r-40)/8)**2)*yum(.02,.12,eg+.05*l2);c=kar(c,gr,hk*.9)   # tepe halkası: pembemsi granit
        # basamak dikliklerinde açık kireçtaşı katmanları
        bd=(h*1.55+.30*l2+.12*l3);ka=np.abs((bd%1)-.5)*2;kt=kar(A(.47,.42,.32),A(.27,.225,.16),yum(.35,.65,ka));kt=kar(kt,A(.22,.15,.10),((np.floor(bd)%4)==1)*.55);m=yum(.10,.30,eg+.07*l3+.05*l2)*yum(56,62,r)*yum(98,93,r);c=kar(c,kt*(1+.25*l3)[:,None],m)
        duz=yum(56,64,r)*yum(96,90,r)*(1-m);c=kar(c,A(.175,.145,.108)*(1+.3*l2)[:,None],duz*.55)
        ic=yum(60,52,r)*(1-hk);c=kar(c,A(.060,.055,.052)*(1+.5*l2)[:,None],ic*.85)   # iç taban: koyu eriyik kayası
        b=P+np.stack([gur(P,.35,4,61+i) for i in range(3)],1)*1.3;b[:,1]=0;w=wor(b,.30,62);e1=w[:,1]-w[:,0];w2=wor(b,.95,63);e2=w2[:,1]-w2[:,0];cat=np.maximum(yum(.11,.0,e1),yum(.07,0,e2)*.7);ac=yum(-.02,.50,gur(P,.085,3,64)+.15*l2);er_=er.clip(0,1)
        t=er_*(cat*.60*(.35+.8*ac)+ac**2.2*.50*(.55+.9*(w2[:,2]-.3).clip(0)));t=np.maximum(t,ic*(1-er_)*yum(.05,0,e2)*.30*yum(.0,.4,l));c=kar(c,A(.022,.018,.016),er_*.95)
        return dict(c=c,r=.92-.32*er_*(1-cat)+.04*l2,e=kor(t)*.9,hf=lambda Q,k:gur(Q,1.1,5,71,.6)*.16+gur(Q,.55,4,72,.5,True)*.10,ao=lambda c,AO,H,N:(c*(.42+.58*AO)[:,None],{}))
    return f
def boncuk():
    """5: cam boncuklar (büyütülmüş, 1 birim = 1 cm) ve avuç içi kızgın taşlar"""
    T,G=ico(5 if HIZ else 6);R=np.random.default_rng(12);L=[];tip=['kure','damla','dambil','kure','damla','dambil','kure','damla']
    def g_(r,F_):   # dönel gövde: merkez eksen y
        y=T[:,1];return r
    for i,t in enumerate(tip):
        y=T[:,1];q=np.hypot(T[:,0],T[:,2])+1e-9;b=[.32,.27,.26,.20,.22,.20,.14,.17][i];V=T.copy()
        if t=='damla': u=(y+1)/2;rr=np.sin(PI*np.clip(u,0,1)**.62)**1.0*(1-u*.35);yy=(u*3.0-1.);V=np.stack([T[:,0]/q*rr*.92,yy,T[:,2]/q*rr*.92],1)
        if t=='dambil': u=(y+1)/2;rr=np.sqrt(np.clip(1-(np.abs(y*2.1)-1.15).clip(-1.15,.95)**2/.95**2,0,1))*.0;k=np.abs(y);rr=np.where(k>.42,np.sqrt(np.clip(1-((k-.70)/.30)**2,0,1)),.36+.0*k)
        if t=='dambil': k=np.abs(y);a=np.sqrt(np.clip(.27**2-(k*1.25-.98).clip(-.27*3.7,.27)**2,0,1));yy=y*1.9;s=lambda z:np.sqrt(np.clip(.78**2-(np.abs(z)-1.12)**2,0,None));bo=.24+.34*(np.abs(yy)/1.1)**3.5;rr=np.maximum(s(yy),np.where(np.abs(yy)<1.1,bo,0));rr=np.sqrt(rr**2+.0);V=np.stack([T[:,0]/q*rr,yy,T[:,2]/q*rr],1)
        V=V*(1+.05*gur(T,1.2,2,i))[:,None]
        for _ in range(3): c=bir(R.normal(size=3));d=np.linalg.norm(V-c*np.linalg.norm(V,axis=1).max()*.9,axis=1);V=V-c*(.05*yum(.16,0,d))[:,None]
        V=don(V,R.normal(size=3),[0,1.35,1.2,0,.5,1.5,0,2.][i])*b;yr=[(-1.25,.5),(-.42,.62),(.55,.55),(1.35,.45),(-.95,-.25),(-.05,-.35),(.62,-.42),(1.2,-.2)][i];V=V-[0,V[:,1].min(),0]+[yr[0],0,yr[1]];L.append((V,G,i))
    v,f,k=birles(L);lo=birles([(*azalt(a,b,2200),c) for a,b,c in L])
    def renk(P,N,kim):
        l=gur(P,5,4,5);l2=gur(P,24,3,6);c=kar(A(.004,.0085,.0055),A(.011,.020,.009),yum(-.2,.5,l));c=kar(c,A(.055,.045,.020),yum(.25,.6,gur(P,9,3,7))*.6);w=wor(P,26,8);p=(w[:,2]>.72)*yum(.36,.22,w[:,0])
        return dict(c=c*(1-.5*p)[:,None],r=.10+.10*(l2+.4).clip(0)+.35*p+.25*yum(.3,.6,gur(P,9,3,7)),hf=lambda Q,k:-.006*(lambda w:(w[:,2]>.72)*yum(.36,.15,w[:,0]))(wor(Q,26,8))+.003*gur(Q,14,3,9),ao=lambda c,AO,H,N:(c*(.5+.5*AO)[:,None],{}))
    return pisir('Cam_boncuklar',(v,f),lo,renk,1024,.012,.25)
def kizgin(i):
    from k1 import kirikkaya
    R=np.random.default_rng(700+i);el=[(1.2,.8,.95),(1.,.75,1.2),(1.3,.62,.8),(.9,.85,1.)][i];g=kirikkaya(R,[16,19,13,22][i],el,(.62,.9),400+20*i,.06,.10);v,q=sdfag(g,(-1.8,)*3,(1.8,)*3,.0105);v,q=enbuyuk(v,q,.5);B=[.085,.10,.075,.065][i]/np.ptp(v,axis=0).max();v-=v.mean(0);v[:,1]-=v[:,1].min()
    def renk(P,N,kim):
        p=P/B;d=p+.18*np.stack([gur(p,2.6,4,41+j) for j in range(3)],1);w=wor(d,1.5,60+i);x=w[:,1]-w[:,0];ka=.018+.060*gur(p,1.3,3,61);ca=yum(ka.clip(.002),0,x)*yum(0,.015,ka);hal=yum(.24,0,x)*yum(-.01,.04,ka);l=gur(p,3,5,8);w4=wor(p,13,5);go=(w4[:,2]>.45)*yum(.42,.28,w4[:,0]);c=kar(A(.040,.036,.034),A(.10,.085,.072),yum(-.3,.4,l))*(1-.6*go)[:,None];c=kar(c,A(.06,.018,.008),hal*.7)
        return dict(c=c,r=.88+.05*l,e=kor(ca*.86+hal*.16*(1+l))*.9,hf=lambda Q,k:B*(gur(Q/B,10,5,67,.6)*.016-(lambda w:(w[:,2]>.45)*yum(.42,.22,w[:,0]))(wor(Q/B,13,5))*.022),ao=lambda c,AO,H,N:(c*(.35+.65*AO)[:,None],{}))
    v=v*B;return pisir(f'Kizgin_tas_{i+1}',(v,q),azalt(v,q,1600),renk,1024,B*.05,B*.5)
if __name__=='__main__':
    for h in sys.argv[1:]:
        if h=='k': v,f,G=krater();d=pisir('Krater',(v,f),azalt(v,f,60000,5),renk_k(G),2048,1.2,14,uv=None if 0 else 'duz');glb(CIK+'krater.glb',[d],dict(ad='Chicxulub krateri, deniz dolmadan önce',olcek='1 birim = 1 km',dusey='7,5 kat abartılı',cap='180 km'))
        if h=='b': glb(CIK+'cam_boncuk.glb',[boncuk()],dict(olcek='1 birim = 1 cm',not_='gerçek boncuk 1 mm dolayında; model büyütülmüş'))
        if h=='t':
            L=[kizgin(i) for i in range(4)]
            for i,d in enumerate(L): glb(CIK+f'kizgin_tas_{i+1}.glb',[d])
