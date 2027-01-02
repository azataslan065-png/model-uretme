# Geç Triyas arazileri: bölge tasarımı → aşınma → nehir/göl oyma → doku ağırlıkları. 1024 m iç harita (1 m), 8192 m dış halka (16 m)
import numpy as np,json,os,sys,gzip,cv2,math
from numba import njit
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as dte
from scipy.interpolate import CubicSpline
N=1024
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def perlin(n,m,f,rng):
    G=rng.random((int(f)+3,int(f)+3))*2*np.pi;y=np.linspace(0,f,n,endpoint=False);x=np.linspace(0,f,m,endpoint=False);i=y.astype(int);j=x.astype(int);v=(y-i)[:,None];u=(x-j)[None];
    g=lambda a,b,du,dv:np.cos(G[np.ix_(i+a,j+b)])*(u-du)+np.sin(G[np.ix_(i+a,j+b)])*(v-dv)
    U=u*u*u*(u*(u*6-15)+10);V=v*v*v*(v*(v*6-15)+10);return ((g(0,0,0,0)*(1-U)+g(0,1,1,0)*U)*(1-V)+(g(1,0,0,1)*(1-U)+g(1,1,1,1)*U)*V)*1.5
def fbm(n,f,o,rng,g=.5,rid=False):
    s=np.zeros((n,n));a=1.;w=1.
    for k in range(o):
        p=perlin(n,n,f*2**k,rng)
        if rid: p=1-np.abs(p)*2;p=p*w;w=np.clip(p*1.4,0,1)
        s+=p*a;a*=g
    return s
@njit(cache=True)
def asin(h,sert,n,seed,cap=3.):
    """damla aşınması"""
    np.random.seed(seed);S=h.shape[0]
    for d in range(n):
        x=np.random.random()*(S-3)+1;y=np.random.random()*(S-3)+1;dx=dy=0.;v=1.;w=1.;s=0.
        for k in range(70):
            i=int(y);j=int(x);u=x-j;t=y-i;a=h[i,j];b=h[i,j+1];c=h[i+1,j];e=h[i+1,j+1];gx=(b-a)*(1-t)+(e-c)*t;gy=(c-a)*(1-u)+(e-b)*u;H=a*(1-u)*(1-t)+b*u*(1-t)+c*(1-u)*t+e*u*t
            dx=dx*.25-gx*.75;dy=dy*.25-gy*.75;l=math.sqrt(dx*dx+dy*dy)
            if l<1e-5: break
            dx/=l;dy/=l;X=x+dx;Y=y+dy
            if X<1 or Y<1 or X>=S-2 or Y>=S-2: break
            i2=int(Y);j2=int(X);u2=X-j2;t2=Y-i2;H2=h[i2,j2]*(1-u2)*(1-t2)+h[i2,j2+1]*u2*(1-t2)+h[i2+1,j2]*(1-u2)*t2+h[i2+1,j2+1]*u2*t2;dh=H2-H;kap=max(-dh,.006)*v*w*cap
            if s>kap or dh>0:
                q=min(dh,s) if dh>0 else (s-kap)*.28
                s-=q;h[i,j]+=q*(1-u)*(1-t);h[i,j+1]+=q*u*(1-t);h[i+1,j]+=q*(1-u)*t;h[i+1,j+1]+=q*u*t
            else:
                q=min((kap-s)*.28*sert[i,j],-dh);s+=q
                for a_ in range(-1,3):
                    for b_ in range(-1,3):
                        r=math.sqrt((a_-t)**2+(b_-u)**2);z=max(0.,2.-r)
                        h[i+a_,j+b_]-=q*z/7.2
            v=math.sqrt(max(0.,v*v-dh*4.));w*=.985;x=X;y=Y
@njit(cache=True)
def kay(h,esik,n):
    """yamaç döküntüsü: esikten dik yerler yumuşar"""
    S=h.shape[0]
    for _ in range(n):
        for i in range(1,S-1):
            for j in range(1,S-1):
                for a,b in((0,1),(1,0),(0,-1),(-1,0)):
                    d=h[i,j]-h[i+a,j+b]-esik[i,j]
                    if d>0: h[i,j]-=d*.22;h[i+a,j+b]+=d*.22
@njit(cache=True)
def birik(h):
    S=h.shape[0];o=np.argsort(-h.ravel());A=np.ones(S*S)
    for q in o:
        i=q//S;j=q%S
        if i<1 or j<1 or i>=S-1 or j>=S-1: continue
        b=0.;c=-1
        for a in range(-1,2):
            for e in range(-1,2):
                if a or e:
                    d=(h[i,j]-h[i+a,j+e])/math.sqrt(a*a+e*e)
                    if d>b: b=d;c=(i+a)*S+j+e
        if c>=0: A[c]+=A[q]
    return A.reshape(S,S)
def yakin(P,Q):
    """her hücre için nehir eğrisine uzaklık, yay, taraf"""
    from scipy.spatial import cKDTree
    d,i=cKDTree(Q).query(P);return d,i
def dunya(ad,c):
    rng=np.random.default_rng(c['tohum']);a=np.arange(N)-N/2+.5;X,Z=np.meshgrid(a,a);P=np.c_[X.ravel(),Z.ravel()]   # Z satır: kuzey −
    # nehir: kuzeyden göle kıvrılır
    K=np.array(c['nehir'],float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(K,axis=0).T))];C=CubicSpline(t,K);T=np.linspace(0,t[-1],6000);Q=C(T);D=C(T,1);D/=np.linalg.norm(D,axis=1,keepdims=True);egr=gf((D[:,0]*np.roll(D,-1,0)[:,1]-D[:,1]*np.roll(D,-1,0)[:,0])*6000/t[-1],40);egr[-40:]=0
    d,i=yakin(P,Q);d=d.reshape(N,N);i=i.reshape(N,N);yan=np.sign((X-Q[i,0])*D[i,1]-(Z-Q[i,1])*D[i,0]);ke=egr[i]*yan   # + dış kıyı
    u=i/5999.;gol=np.array(c['gol'],float);gn=fbm(N,5,4,rng);gd=np.hypot((X-gol[0])/gol[2],(Z-gol[1])/gol[3])+gn*.16   # <1 göl
    su0=c['egim']*(1-u)**1.15;W=c['gen']*(.8+.5*u)*(1+.25*np.sin(u*37+1))*(1-.35*np.clip(ke*14,-1,1))
    yb=ss(12,70,d);su0=su0*(1-yb)+gf(su0,26)*yb;W=W*(1-yb)+gf(W,26)*yb;ke=ke*(1-ss(14,60,d))
    # bölge ağırlıkları
    n1=fbm(N,4,4,rng)*60;n2=fbm(N,4,4,rng)*60;B={}
    def leke(m): return np.clip(sum(1.-ss(.55,1.15,np.hypot((X+n1-q[0])/q[2],(Z+n2-q[1])/q[3])) for q in m),0,1)
    B['kurak']=leke(c['kurak']);B['orman']=leke(c['orman'])*(1-B['kurak']);B['volkan']=leke(c['volkan'])*(1-B['kurak'])*(1-B['orman']);B['egrelti']=np.clip(1-B['kurak']-B['orman']-B['volkan'],0,1)
    tas=1-ss(W*.5+18,W*.5+95,d+n1*.35);B['tasma']=tas*(1-.5*B['kurak'])
    # yükseklik
    r1=fbm(N,6,6,rng,.5,True);r2=fbm(N,11,5,rng,.52);r3=fbm(N,3,3,rng);kn=ss(40,260,d)
    h=su0*.9+2.2+kn*(5+r3*4)+r2*(.9+1.6*kn)
    h+=B['kurak']*kn*(c['bad']*(.35+.65*np.clip(r1,0,2))*.8+r2*4);h+=B['orman']*kn*(4+r2*3.2);h+=B['volkan']*kn*(6+np.clip(r1,0,2)*6)
    ken=ss(330,512,np.maximum(np.abs(X),np.abs(Z)));h+=ken*(6+np.clip(r1,0,2)*9)*kn
    h-=8*(1-ss(.9,1.9,gd))*kn
    ser=.35+.65*B['kurak'];h0=h.copy();asin(h,ser,int(520000*c.get('asin',1)),c['tohum']);h=np.maximum(h,h0-14);kay(h,.62+.35*B['kurak']+.4*B['volkan'],14)
    if c.get('mesa'):   # sert tabaka basamakları
        q=h/c['mesa'];f=q-np.floor(q);bas=(np.floor(q)+ss(.55,.93,f)*.75+f*.25)*c['mesa'];h=h*(1-.75*B['kurak'])+bas*.75*B['kurak']
    # nehir yatağı
    ds=d-W*.5;kiy=su0+.95+.5*r2;tas2=1-ss(6,110,ds);hf=su0+1.25+r2*.55+.35*ss(3,14,ds)+np.clip(ds,0,80)*.012
    h=h*(1-tas2)+np.minimum(h,hf+.35*(h-hf))*tas2
    ic=np.clip(-ke*14,0,1);dis=np.clip(ke*14,0,1);gk=1.2+2.6*dis+9*ic   # iç kıyı uzun kum burnu, dış kıyı dik
    k=ss(-.5,1,ds/gk);der=(.35+1.25*(1-ss(0,.5,1+ds/(W*.5)))+.5*dis)*(1-.45*ic);yat=su0-der*ss(0,2.5,-ds)-.12
    h=np.where(ds<gk,yat*(1-k)+h*k,h);h+=(ds>-1)*(ds<gk)*r2*.10
    # göl
    gl=c['gol'][4];g1=ss(.80,1.28,gd);tb=gl-3.6*(1-ss(.1,1.0,gd))-.05;h=np.where(gd<1.28,tb*(1-g1)+h*g1,h);h=np.where((gd<1.5)&(gd>=.98)&(ds>gk),np.maximum(h,gl+.04+(gd-.98)*1.5*.6),h)
    # küçük birikintiler ve eski kıvrım
    for q in c.get('biri',[]):
        r=np.hypot((X-q[0])/q[2],(Z-q[1])/q[3])+gn*.22;m=1-ss(.55,1.2,r);zz=np.median(h[r<1.2]) if (r<1.2).any() else 0;h=h*(1-m)+(zz-.55-.35*(1-ss(0,.7,r)))*m
    h=gf(h,.55)
    if c.get('ada'):   # takımada: adaların dışı sığ lagün, kenarda derin deniz
        am=np.full((N,N),-3.)
        for q in c['ada']: am=np.maximum(am,1-np.hypot((X+n1*.55-q[0])/q[2],(Z+n2*.55-q[1])/q[3]))
        am+=fbm(N,16,4,rng)*.05;kk=ss(-.01,.16,am);dep=-.5-2.3*ss(.0,-.45,am)-3.5*ss(-.5,-1.2,am)+fbm(N,10,4,rng)*.35;yer=.15+ss(.0,.10,am)*1.0+ss(.06,.5,am)*(h-h.min()).clip(0,30)*c.get('adayuk',.55);h=dep*(1-kk)+yer*kk
    # su yüzeyi: nehir + göl + birikinti
    su=np.full((N,N),-50.);r=(ds<gk*1.0+2);su[r]=su0[r];su=np.where(gd<1.3,np.maximum(gl,np.where(r,su0,-50)),su)
    if ad[0]=='j' and not c.get('ada'):   # ırmak göle basamakla değil eğimle iner
        from scipy.ndimage import distance_transform_edt as edt
        sg=(su>-40)&(gd<1.3);du=edt(~sg);yk=su>-40;su[yk]=np.where(sg[yk],gl,np.minimum(su[yk],gl+.035*du[yk]))
    for q in c.get('biri',[]):
        r=np.hypot((X-q[0])/q[2],(Z-q[1])/q[3])+gn*.22;m=r<1.25;su[m]=np.maximum(su[m],np.percentile(h[m],12)+.22)
    if c.get('ada'): su=np.where(h<.6,0.,-50.);d=np.full((N,N),300.);ds=d-W*.5;ic=ic*0;gd=np.full((N,N),3.)
    isl=su-h;ak=birik(h+rng.random((N,N))*.01);ak=np.log1p(gf(ak,.8));gy,gx=np.gradient(h);eg=np.hypot(gx,gy);oy=gf(h,5)-h
    sd=dte(isl<.02);nem=np.clip(1-sd/70,0,1)**1.3*.8+.25*ss(4,8,ak)+.2*B['orman']+.1;nem=np.clip(nem*(1-.55*B['kurak'])*c['nem'],0,1)
    # dokular 0 çamur 1 kum 2 çakıl 3 orman döküntüsü 4 yosun 5 silt 6 çatlak 7 kurak 8 kaya
    m=[fbm(N,f,4,rng) for f in(9,14,22,30)];w=np.zeros((9,N,N));yk=np.clip(1-sd/9,0,1)
    w[0]=1.3*ss(.0,.5,yk+m[1]*.35)*(1-.7*ic*(ds<gk*1.4))+.5*ss(.25,.7,m[0]+nem-.45)*B['tasma']+1.6*(isl>.25)
    w[1]=2.6*ic*(ds<gk*1.5)*(ds>-W*.3)*(1-ss(.45,.9,eg))+1.5*ss(.96,1.02,gd)*(1-ss(1.10,1.30,gd))*ss(-.35,.2,m[1])
    w[2]=1.5*ss(.1,.55,m[2]+.1)*(ds<2)*(isl<.9)*(isl>-.35)+.9*ss(5.5,7.5,ak)*(d>60)*B['kurak']
    w[3]=1.5*B['orman']*ss(-.5,.3,m[0]+.35);w[4]=c['yosun']*(1.0*ss(.35,.75,nem+m[2]*.3)*(.35+B['orman']+.35*B['egrelti'])*ss(-.25,.35,m[1])*(1-ss(.5,.9,eg)))
    w[5]=1.0*B['egrelti']+.95*B['tasma']*(1-yk)+.25;w[6]=c['catlak']*1.9*B['tasma']*ss(.05,.5,m[1]+.05)*ss(5,26,sd)*(1-ss(.12,.3,eg))+c['catlak']*1.2*B['kurak']*ss(.3,.7,m[0]+.25)*(1-ss(.1,.25,eg))
    if c.get('ada'): w[1]+=3.*ss(2.6,1.1,h)*ss(-3.,-.2,h+1.5)*(1-ss(.5,.9,eg));w[2]+=1.2*ss(.1,.5,m[2])*ss(1.4,.5,np.abs(h-.3));w[0]*=.25
    w[7]=1.9*B['kurak']*(1-.3*w[6].clip(0,1));w[8]=2.4*ss(.85,1.35,eg)*(.35+B['kurak']*.5+B['volkan'])+2.2*B['volkan']*ss(-.3,.3,m[0]+.1)
    w[:,isl>.25]*=np.array([1,.6,1,.1,.1,.35,0,.2,.6])[:,None];w/=w.sum(0)+1e-6;w=gf(w,(0,.6,.6))
    # akış yönü
    v=np.zeros((N,N,2));g=np.clip(1-np.maximum(ds,0)/6,0,1)*(1-ss(.6,1.,1-np.clip(gd,0,1)));hiz=g*(1-.55*np.clip(np.abs(d)/(W*.5+.1),0,1)**2);v[...,0]=D[i,0]*hiz;v[...,1]=D[i,1]*hiz;v*=ss(.55,1.1,gd)[...,None]
    # dış halka
    M=512;b=(np.arange(M)-M/2+.5)*16;XX,ZZ=np.meshgrid(b,b);R=np.hypot(XX,ZZ);f1=fbm(M,7,7,rng,.5,True);f2=fbm(M,5,5,rng);aci=np.arctan2(ZZ,XX);dag=c['dag'];yo=np.array([math.cos(math.radians(dag[2])),math.sin(math.radians(dag[2]))]);yn=(XX*yo[0]+ZZ*yo[1])/np.maximum(R,1)
    H=8+f2*14+ss(900,3400,R)*(dag[0]+(dag[1]-dag[0])*ss(-.2,.9,yn))*(.25+.75*np.clip(f1,0,2)*.7)
    for q in c.get('koni',[]):
        rr=np.hypot(XX-q[0],ZZ-q[1]);kk=q[3]*np.exp(-rr/q[2])*1.25;kr=q[3]*.93;H=np.maximum(H,np.where(kk>kr,kr-(kk-kr)*.8,kk)*(1+.05*f1)+6)
    asin(H,np.full((M,M),.8),160000,7,2.);H=gf(H,.7)
    ih=cv2.resize(h.astype(np.float32),(64,64),interpolation=cv2.INTER_AREA);ic_=np.zeros((M,M));ic_[224:288,224:288]=ih;kx=np.maximum(np.abs(XX),np.abs(ZZ));kl=h[np.clip((np.clip(ZZ,-511,511)+512).astype(int),0,N-1),np.clip((np.clip(XX,-511,511)+512).astype(int),0,N-1)];kl=gf(kl,2);q=ss(520,1000,kx);H=(np.minimum(gf(H,3.2)-c['deniz'],26) if c.get('deniz') else H);H=kl*(1-q)+H*q;H[224:288,224:288]=ic_[224:288,224:288]
    if c.get('deniz'): H=np.clip(H,-60,None)
    # kayıt: cm çözünürlük, iki yönlü fark
    def s16(x,y):
        z=np.round(x*100).astype(np.int32);z=np.diff(z,axis=0,prepend=0);z=np.diff(z,axis=1,prepend=0);assert abs(z.ravel()[1:]).max()<32767;open(y,'wb').write(gzip.compress(z.astype('<i2').tobytes(),9))
    o=f'out/{ad}';os.makedirs(o,exist_ok=True);s16(h,o+'/h.gz');s16(H,o+'/dis.gz');s16(np.where(su<-40,-50,su),o+'/su.gz')
    I=lambda L,y,ql=92:cv2.imwrite(y,(np.dstack(L[::-1]).clip(0,1)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,ql])
    I([w[0],w[1],w[2]],o+'/w0.webp');I([w[3],w[4],w[5]],o+'/w1.webp');I([w[6],w[7],w[8]],o+'/w2.webp');I([v[...,0]*.5+.5,v[...,1]*.5+.5,nem],o+'/a0.webp');I([B['orman'],B['egrelti'],B['kurak']],o+'/b0.webp');I([B['tasma'],B['volkan'],np.clip(oy*.3+.5,0,1)],o+'/b1.webp')
    json.dump(dict(nehir=np.round(C(np.linspace(0,t[-1],160)),1).tolist(),gol=c.get('golb',c['gol']),max=float(h.max()),min=float(h.min())),open(o+'/bilgi.json','w'))
    # önizleme
    L=np.array([-.5,.7,-.5]);L/=np.linalg.norm(L);nn=np.dstack([-gx,np.ones_like(h),-gy]);nn/=np.linalg.norm(nn,axis=2,keepdims=True);sh=np.clip(nn@L,0,1)
    pal=np.array([[70,55,42],[176,150,112],[120,112,104],[72,48,34],[72,92,40],[128,98,70],[150,124,98],[168,112,84],[96,80,72]])/255.;cc=np.tensordot(w,pal,(0,0))*(sh[...,None]*1.3);cc[isl>0]=cc[isl>0]*.3+np.array([.08,.16,.18]);cv2.imwrite(f'w/{ad}.jpg',(cc.clip(0,1)*255).astype(np.uint8)[...,::-1]);gy2,gx2=np.gradient(H/16);n2_=np.dstack([-gx2,np.ones_like(H),-gy2]);n2_/=np.linalg.norm(n2_,axis=2,keepdims=True);cv2.imwrite(f'w/{ad}_dis.jpg',(np.clip(n2_@L,0,1)*220).astype(np.uint8))
    print(ad,'yükseklik',h.min().round(1),h.max().round(1),'su oranı',(isl>0).mean().round(3),'dış',H.max().round(),{k:float(x.mean().round(2)) for k,x in B.items()},[os.path.getsize(f'{o}/{k}')>>10 for k in sorted(os.listdir(o))])
S={
 # Santa Maria / Ischigualasto: geniş, çok kıvrımlı, ıslak
 'g1':dict(tohum=11,nehir=[(-130,-620),(-90,-430),(40,-330),(20,-210),(-120,-150),(-130,-20),(10,40),(130,0),(210,90),(190,230),(260,330)],gol=(330,360,190,140,0.),egim=7.5,gen=17,kurak=[(330,-300,260,210)],orman=[(-330,-60,210,330),(-60,330,210,130)],volkan=[(-400,-430,190,150)],bad=26,nem=1.25,yosun=1.5,catlak=.25,biri=[(-10,-90,34,17),(-190,180,26,16),(120,190,30,20),(60,-180,18,12)],dag=(90,520,-120),koni=[(-2300,-2700,620,900)]),
 # Chinle: alacalı kırgıbayır, mevsimlik geniş nehir
 'g2':dict(tohum=23,nehir=[(520,-420),(360,-330),(200,-360),(90,-250),(150,-110),(60,0),(-90,-20),(-170,90),(-90,210),(-180,310),(-300,350)],gol=(-370,370,170,150,0.),egim=8.5,gen=21,kurak=[(-280,-230,300,250),(390,330,200,190)],orman=[(330,40,230,210)],volkan=[(430,-460,120,90)],bad=34,mesa=6.5,nem=.85,yosun=.55,catlak=1.,biri=[(20,140,30,18),(160,210,26,18)],dag=(60,420,60),koni=[(3100,-2400,560,760)]),
 # Trossingen: düz, kırmızı çamur ovası
 'g3':dict(tohum=37,nehir=[(-540,160),(-400,90),(-290,170),(-160,110),(-60,-20),(80,10),(150,130),(260,110),(340,-20)],gol=(390,-170,180,200,0.),egim=4.,gen=15,kurak=[(-300,-340,280,170)],orman=[(120,380,330,150),(-60,-260,150,110)],volkan=[(-470,470,90,90)],bad=15,mesa=5.,nem=.95,yosun=.8,catlak=1.2,biri=[(-120,230,36,20),(40,-110,28,18),(230,-60,24,15)],dag=(40,300,100),asin=.8),
 # yarık havzası: göl, faylı yamaç, lav tarlası
 'g4':dict(tohum=51,nehir=[(-560,-120),(-420,-190),(-290,-120),(-180,-180),(-60,-90),(40,-130),(120,-10),(90,110),(190,190)],gol=(290,300,230,170,0.),egim=8.,gen=14,kurak=[(-330,300,230,190)],orman=[(-250,80,190,140),(330,-60,150,150)],volkan=[(120,-400,420,200)],bad=24,nem=.8,yosun=.5,catlak=.7,biri=[(0,70,26,18)],dag=(120,640,-90),koni=[]),
 # ---- JURA
 # Kayenta (Arizona): mevsimlik geniş nehir, kırmızı silt, uzakta kumul kuşağı
 'j1':dict(tohum=71,nehir=[(540,330),(390,250),(250,300),(120,210),(150,70),(30,-20),(-100,20),(-190,-90),(-120,-220),(-220,-320),(-340,-360)],gol=(-380,-370,160,140,0.),egim=7.5,gen=19,kurak=[(290,-260,290,230),(-330,300,230,200)],orman=[(-40,330,230,140),(-330,10,130,150)],volkan=[(470,60,90,90)],bad=30,mesa=7.5,nem=.80,yosun=.45,catlak=1.1,biri=[(60,120,30,18),(-60,-110,26,18),(230,90,22,14)],dag=(50,330,20),asin=1.),
 # Aşağı Shaximiao (Sichuan): göl kıyısı, sık orman, yağışlı
 'j2':dict(tohum=83,nehir=[(-60,-620),(-130,-450),(-20,-340),(110,-280),(90,-140),(-50,-90),(-110,30),(10,110),(150,90),(230,190),(210,300)],gol=(250,350,250,170,0.),egim=8.,gen=20,kurak=[(-430,-380,120,110)],orman=[(300,-110,230,260),(-310,120,220,300)],volkan=[(430,-430,120,110)],bad=20,nem=1.3,yosun=1.35,catlak=.2,biri=[(-10,20,34,20),(160,-40,26,16),(-170,-150,30,18),(60,220,24,14)],dag=(160,620,-50)),
 # Solnhofen (Bavyera): alçak adalar, sığ lagün, kireçtaşı; neredeyse ağaçsız
 'j3':dict(tohum=97,nehir=[(285,-105),(284,-10),(237,79),(151,149),(36,192),(-91,201),(-213,175),(-316,119),(-385,38),(-410,-55)],golb=(60,250,150,90,0.),gol=(-900,-900,40,40,0.),egim=1.,gen=6,kurak=[(-60,-60,420,330)],orman=[(-120,-120,90,70),(330,290,80,70)],volkan=[(-520,520,20,20)],bad=16,nem=.45,yosun=.15,catlak=.15,ada=[(-60,-60,330,240),(330,300,170,140),(-360,330,130,110),(420,-330,120,140),(-470,-420,120,100)],adayuk=.42,deniz=46,dag=(10,60,200),asin=.7),
 # Morrison (Batı ABD): uçsuz taşkın ovası, çok kollu sığ nehir, göletler, nehir boyu orman
 'j4':dict(tohum=109,nehir=[(-560,240),(-420,170),(-300,230),(-170,180),(-120,60),(0,0),(120,40),(210,-60),(330,-90),(400,-200),(380,-320)],gol=(330,-370,230,150,0.),egim=6.,gen=24,kurak=[(-330,-330,260,190)],orman=[(-160,330,260,130),(200,160,210,130),(60,-180,140,80)],volkan=[(-480,480,80,80)],bad=20,mesa=5.5,nem=.95,yosun=.65,catlak=.7,biri=[(-60,110,40,24),(90,130,32,20),(-210,40,30,18),(240,40,26,18),(20,-110,30,18)],dag=(40,260,170),asin=.85),
 # aynı ova, yağmursuz yıllardan sonra: nehir daralmış, göl çekilmiş
 'j5':dict(tohum=109,nehir=[(-560,240),(-420,170),(-300,230),(-170,180),(-120,60),(0,0),(120,40),(210,-60),(330,-90),(400,-200),(380,-320)],gol=(330,-370,105,66,-1.5),egim=5.2,gen=8.5,kurak=[(-330,-330,260,190),(-40,-20,190,120)],orman=[(-160,330,240,120),(200,160,190,120),(60,-180,120,70)],volkan=[(-480,480,80,80)],bad=20,mesa=5.5,nem=.42,yosun=.05,catlak=2.3,biri=[(-60,110,15,9)],dag=(40,260,170),asin=.85)
}
if __name__=='__main__':
    for k in(sys.argv[1:] or S): dunya(k,S[k])
