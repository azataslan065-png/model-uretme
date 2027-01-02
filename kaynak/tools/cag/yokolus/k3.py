from cek import *
from k2 import yuzeyag
def agac(R,boy,r,dal=True,kok=True):
    """köklü, dalları kırık sürüklenen gövde; +x boyunca"""
    n=14;t=np.linspace(0,1,n);P=np.stack([t*boy,.012*boy*np.sin(t*3+R.random()*6),.015*boy*np.cos(t*2.3+R.random()*6)],1);q=r*(1-.62*t);q[0]*=1.5;q[1]*=1.18;L=[boru(P,q,14)]
    if dal:
        for i in range(R.integers(5,10)):
            s=R.uniform(.35,.97);p=A(*[np.interp(s,t,P[:,j]) for j in range(3)]);a=R.uniform(0,2*PI);l=boy*R.uniform(.05,.17);d=A(.55,math.cos(a),math.sin(a));d/=np.linalg.norm(d);rr=np.interp(s,t,q)*R.uniform(.28,.5);L.append(boru([p,p+d*l*.5+A(.04*l,0,0),p+d*l+A(.18*l,0,0)],[rr,rr*.7,rr*.28],7))
    if kok:
        for i in range(9): a=i/9*2*PI+R.uniform(-.2,.2);l=r*R.uniform(2.2,4.2);d=A(-.35,math.cos(a),math.sin(a));p=A(0,math.cos(a)*r*.7,math.sin(a)*r*.7);L.append(boru(cr([p,p+d*l*.5,p+d*l+A(-.3*l,R.uniform(-.2,.2)*l,0)],3),np.linspace(r*.42,r*.06,7),7))
    v,f,_=birles([(a,b,0) for a,b in L]);return v,f
def balik(boy,tip=0):
    """mersin balığı / kaşık burunlu balık biçimi; +x burun"""
    n=40;t=np.linspace(0,1,n);g=np.interp(t,[0,.06,.2,.34,.6,.82,.95,1],[.004,.018,.050,.066,.056,.026,.014,.004]);h=np.interp(t,[0,.06,.2,.34,.6,.82,.95,1],[.006,.016,.055,.080,.066,.032,.022,.006])
    if tip: g=np.where(t<.16,.018,g);h=np.where(t<.16,.006,h)
    a=np.arange(16)/16*2*PI;V=np.stack([np.repeat(.5-t,16)*boy,(np.sin(a)[None]*h[:,None]).ravel()*boy,(np.cos(a)[None]*g[:,None]).ravel()*boy+np.repeat(.05*np.sin(t*5)*boy*t,16)],1);F=[]
    for i in range(n-1):
        for k in range(16): p,q=i*16+k,i*16+(k+1)%16;F+=[(p,q,q+16),(p,q+16,p+16)]
    L=[(V,np.array(F),0)]
    def yuzgec(P): 
        P=np.array(P,float)*boy;k=.004*boy;m=len(P);V=np.vstack([P+[0,0,k],P-[0,0,k]]) if np.ptp(P[:,2])<1e-6 else np.vstack([P+[0,k,0],P-[0,k,0]]);F=[(0,i,i+1) for i in range(1,m-1)]+[(m,m+i+1,m+i) for i in range(1,m-1)]+[x for i in range(m) for x in((i,m+i,(i+1)%m),((i+1)%m,m+i,m+(i+1)%m))];L.append((V,np.array(F),0))
    z=.05*math.sin(5)*1.;yuzgec([(-.44,.01,z*.95),(-.66,.17,z),(-.60,.06,z),(-.58,-.05,z),(-.50,-.03,z)]);yuzgec([(-.20,.05,0),(-.33,.12,0),(-.32,.035,0)]);yuzgec([(.24,-.03,.05),(.10,-.07,.17),(.12,-.045,.05)]);yuzgec([(.24,-.03,-.05),(.10,-.07,-.17),(.12,-.045,-.05)])
    v,f,_=birles(L);return v,f
def dalga():
    """150 m genişlik, 46 m yükseklik; +z kıyıya doğru ilerler. tek parça kapalı su gövdesi"""
    R=np.random.default_rng(21);W=150;nu,ns=(260,300) if HIZ else (900,900);u=np.linspace(-W/2,W/2,nu);s=np.linspace(0,1,ns)
    # profil (z,y): arkada uzun sırt → tepe → kıvrılan dudak → içbükey yüz → dipte taşkın dil
    Pr=cr([(-75,3),(-52,13),(-30,27),(-13,39.5),(-2,44.6),(7,45.2),(13.5,42.2),(15.2,38.2),(12.2,36.6),(7.5,34.6),(3.2,28),(2.2,20),(5,11.5),(12,5.6),(22,3.6),(31,2.9),(37.5,1.8),(40,0)],60);from scipy.interpolate import interp1d;d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Pr,axis=0),axis=1))];d/=d[-1];pz=interp1d(d,Pr[:,0])(s);py=interp1d(d,Pr[:,1])(s);ti=s[np.argmax(py)]
    U,S=np.meshgrid(u,s,indexing='ij');q=lambda f,o=3,sd=0:gur(np.stack([U*f,0*U,0*U],-1).reshape(-1,3),1,o,sd).reshape(U.shape)
    yk=.96+.24*q(.020,3,1)+.10*q(.06,3,2);il=10*q(.014,3,3)+4.5*q(.05,3,4);kv=np.clip(.50+1.15*q(.026,3,5),-.25,1.2)     # kıvrılma yer yer: bazı kesimler dik duvar
    z0=np.broadcast_to(pz,U.shape);y0=np.broadcast_to(py,U.shape);du=yum(ti-.07,ti+.02,S)*yum(ti+.22,ti+.10,S);zd=z0-du*(1-kv)*(z0-1.5)*.85;yd=y0
    Z=zd+il*yum(0,.25,S)*(1-.25*yum(.75,1,S));Y=yd*yk;X=U.copy();P=np.stack([X,Y,Z],-1).reshape(-1,3);f0=np.array([0]);i=np.arange(nu*ns).reshape(nu,ns);a,b,c,e=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();F=np.concatenate([np.stack([a,b,c],1),np.stack([c,b,e],1)]);N=vn(P,F)
    if N[len(N)//2+10,1]<0 and N.reshape(nu,ns,3)[nu//2,ns//8,1]<0: F=F[:,::-1];N=-N
    sf=S.ravel();yuz=yum(ti+.10,ti+.22,sf)*yum(.86,.74,sf);te=yum(ti-.16,ti-.02,sf)*yum(ti+.16,ti+.05,sf);di=yum(.74,.86,sf);ar=yum(ti-.05,ti-.25,sf)
    akU=np.stack([P[:,0],P[:,1]*.16,P[:,2]*.16],1);h=(gur(akU,.11,5,6,.55)*2.3+gur(akU,.34,4,7,.5,True)*1.1)*yuz+(gur(P,.10,5,8,.55)*1.9+gur(P*[1,1,.6],.25,4,9,.5,True)*1.0)*ar
    kö=gur(P,.16,5,10,.58);w=wor(P,.33,11);kob=(1-w[:,0]).clip(0);w2=wor(P,.95,12);ko2=(1-w2[:,0]).clip(0);w5=wor(P+1.2*np.stack([gur(P,.2,3,61+i) for i in range(3)],1),.17,15);ko5=(1-w5[:,0]).clip(0);yg=.45+1.1*yum(-.35,.45,gur(P,.055,3,16));h+=te*yg*(ko5*3.6+kob*1.5+ko2*.55+kö*2.6-1.6)+di*(kob*.8+ko2*.45+kö*1.3)*yum(1.,.9,sf);h*=yum(0,.02,sf)*yum(1,.985,sf);kn=yum(W/2,W/2-4,np.abs(P[:,0]));V=P+N*h[:,None]*(.25+.75*kn)[:,None];V[:,1]=np.maximum(V[:,1],-.2)
    # yan ve alt kapak
    G=V.reshape(nu,ns,3);L=[(V,F,0)]
    for j,kn_ in((0,1),(-1,-1)):
        E=G[j];m=60;t=np.linspace(0,1,m)[:,None,None];bt=E.copy();bt[:,1]=-.2;bt[:,2]=np.interp(s,[0,1],[E[0,2],E[-1,2]])
        T=E[None]*(1-t)+bt[None]*t;I=np.arange(m*ns).reshape(m,ns);a,b,c,e=I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel();Fk=np.concatenate([np.stack([a,b,c],1),np.stack([c,b,e],1)]);Fk=Fk[:,::-1] if kn_>0 else Fk;L.append((T.reshape(-1,3),Fk,0))
    al=np.array([G[0,0],G[-1,0],G[0,-1],G[-1,-1]]);al[:,1]=-.2;L.append((al,np.array([(0,2,1),(1,2,3)]),0))
    # fırlayan su topakları (tepede)
    T,K=ico(4);tp=V.reshape(nu,ns,3)[:,int(ti*ns)+ns//40]
    for j in range(70 if not HIZ else 30):
        c=tp[R.integers(4,nu-4)]+A(R.normal(0,2),R.gamma(1.6,1.3)+.3,R.normal(3.5,3.2));r=R.gamma(1.3,.16)+.08;q_=T*(1+.45*gur(T,1.6,3,j))[:,None]*[1,.8,1.25]*r;L.append((q_+c,K,1))
    # sürüklenenler
    yzi=lambda x,ss:(lambda a,b:(G[a,b],N.reshape(nu,ns,3)[a,b]))(int(np.clip((x+W/2)/W*(nu-1),3,nu-4)),int(ss*(ns-1)))
    D=[]
    for j in range(34):
        x=R.uniform(-66,66);ss=R.choice([ti+.13,ti+.17,ti+.21,ti+.27,.80,.86,.9]);ss+=R.uniform(-.015,.015);p,nn=yzi(x,ss);b=R.uniform(12,26);v,f=agac(R,b,b*.034,True,R.random()<.65);v=v-[b/2,0,0];a=R.uniform(-.9,.9)+(0 if R.random()<.5 else PI);v=don(v,[0,0,1],a) if ss<.75 else don(v,[0,1,0],a);v=don(v,[1,0,0],R.uniform(-.25,.25));D.append((v+p+nn*b*.012,f,2))
    for j in range(90):
        x=R.uniform(-70,70);ss=R.uniform(ti+.02,.93);p,nn=yzi(x,ss);b=R.uniform(2,5.5);v,f=agac(R,b,b*.022,True,False);v=don(v-[b/2,0,0],R.normal(size=3),R.uniform(0,6));D.append((v+p+nn*.25,f,2))
    for j in range(26):
        x=R.uniform(-62,62);ss=R.uniform(ti+.12,ti+.30);p,nn=yzi(x,ss);b=R.uniform(2.2,4.6);v,f=balik(b,j%3==0);v=don(v,[1,0,0],R.uniform(-.7,.7));v=don(v,[0,0,1],R.uniform(.1,1.3)*(1 if j%2 else -1));v=don(v,[0,1,0],0 if j%2 else PI);D.append((v+p+nn*b*.055,f,3))
    return L,D
def renk_d(P,N,kim):
    n=len(P);x,y,z=P.T;l=gur(P,.05,4,21);ak=np.stack([x,y*.14,z*.14],1);l2=gur(ak,.28,5,22,.58);l3=gur(P,.5,5,23,.6);c=kar(A(.040,.034,.017),A(.082,.063,.034),yum(-.3,.35,l));c=kar(c,A(.026,.036,.019),yum(.05,.5,l2)*.7);c=c*(1+.35*l2)[:,None]
    tep=yum(31,41,y+6*l2+4*l)*yum(-20,-6,z)*.95;dip=yum(8,2.,y)*yum(-8,6,z)*.62;w=wor(ak+.35*np.stack([gur(P,.35,3,24+i) for i in range(3)],1),.42,25);ag=yum(.16,.01,w[:,1]-w[:,0]);w2=wor(ak,1.3,26);ag2=yum(.14,.0,w2[:,1]-w2[:,0]);ser=yum(.10,.55,l2+.25*l3)
    yz=yum(6,20,y)*yum(-4,1,z);ko=np.clip(tep*(.75+.9*l3)+dip*(.45+.9*l3+.3*ag)+yz*(ag*.42*yum(-.2,.3,l3)+ag2*.22*yum(0,.4,l3)+ser*.30)+(1-yz)*(1-tep)*(1-dip)*yum(-1,-20,z)*(ag*.5*yum(-.1,.35,l3)+ser*.25),0,1);ko=np.where(kim==1,.9,ko)
    fo=kar(A(.36,.315,.235),A(.66,.61,.50),yum(-.3,.4,l3));c=kar(c,fo,yum(.12,.72,ko));r=.14+.55*yum(.1,.6,ko)+.06*l3
    od=kim==2;t=gur(P,[1.2,1.2,1.2],4,27);o=kar(A(.060,.038,.022),A(.15,.105,.062),yum(-.3,.4,t));c=np.where(od[:,None],o,c);r=np.where(od,.55+.1*t,r);ba=kim==3;yk=N[:,1];bc=kar(A(.30,.29,.24),A(.055,.060,.050),yum(-.35,.45,yk+.3*t));c=np.where(ba[:,None],bc,c);r=np.where(ba,.28,r)
    def hf(Q,k): k0=k==0;a=np.stack([Q[:,0],Q[:,1]*.2,Q[:,2]*.2],1);return np.where(k<2,gur(a,.9,5,28,.6)*.28+gur(Q,1.4,4,29,.62)*.12+gur(Q,2.6,4,33,.6,True)*.16*yum(.25,.8,yum(28,40,Q[:,1])+yum(7,2,Q[:,1])*.5),np.where(k==2,gur(Q,[9,9,9],3,30)*.02,gur(Q,14,2,31)*.006))
    return dict(c=c,r=r,hf=hf,ao=lambda c,AO,H,N:(np.where((c.mean(1)>.2)[:,None],c*kar(A(.34,.27,.18)*np.ones((len(c),1)),A(1,1,1),yum(.35,.95,AO)),c*(.5+.5*AO)[:,None]),{}))
def perde(a,t):
    """açı ve yükseklik ızgarası → dış, iç yüz ve yırtık maskesi"""
    na,nh=len(a),len(t);AA,T=np.meshgrid(a,t,indexing='ij');yn=np.stack([np.cos(AA)*2.2,np.sin(AA)*2.2,T*.5],-1).reshape(-1,3);g=lambda c,o,sd,k=.5:gur(yn*c,1.0,o,sd,k).reshape(na,nh)
    par=g([1,1,1.3],4,1);isn=g([4.2,4.2,.9],4,2,.55);is2=g([13,13,2.6],3,3);par2=g([26,26,9],3,6)
    ust=(1+.26*gur(np.stack([np.cos(a)*1.6,np.sin(a)*1.6,0*a],1),1,3,4)+.24*gur(np.stack([np.cos(a)*9,np.sin(a)*9,0*a],1),1,4,5,.6))[:,None]
    H=95*T**1.06*ust;r=46+H*.86*(1+.06*par)+6*T**2;kal=(5.2*(1-T)**.8+.9)*(1+.5*isn);di=r+kal*.5+isn*3.4*T**.5+is2*.9+par2*.25;ic=r-kal*.5+isn*3.0*T**.5-is2*.5+par2*.4
    f=lambda q:np.stack([np.cos(AA)*q,H,np.sin(AA)*q],-1).reshape(-1,3);yir=1.25-1.18*np.clip((T-.52)/.48,0,1)*.98-(is2*.62+isn*.72+par*.3+par2*.5);yir=np.where(T<.5,1,yir);return f(di),f(ic),yir
def izg(na,nh,ters):
    I=np.arange(na*nh).reshape(na,nh);p,q,u,w=I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel();F=np.concatenate([np.stack([p,q,u],1),np.stack([u,q,w],1)]);return F[:,::-1] if ters else F
def moloz():
    """moloz perdesi: 1 birim = 1 km; koni biçimli, içi akkor"""
    R=np.random.default_rng(77);al=lambda n,m:perde(np.linspace(0,2*PI,n),np.linspace(0,1,m));n,m=1501,620;d,i,_=al(n,m);hi=(np.vstack([d,i]),np.vstack([izg(n,m,0),izg(n,m,1)+len(d)]))
    n2,m2=161,46;d2,i2,_=al(n2,m2);U,V=np.meshgrid(np.linspace(0,1,n2),np.linspace(0,1,m2),indexing='ij');uv=np.vstack([np.stack([U.ravel(),.004+V.ravel()*.49],1),np.stack([U.ravel(),.506+V.ravel()*.49],1)]);lo=(np.vstack([d2,i2]),np.vstack([izg(n2,m2,0),izg(n2,m2,1)+len(d2)]))
    _,_,y=al(2048,1004);im=np.zeros((2048,2048),np.float32);yy=np.clip(.5+y.T*6,0,1);im[8:1012]=yy;im[1036:2040]=yy
    from k1 import duzlem
    S,K=ico(3);L=[]
    for j in range(520):
        q=R.uniform(0,2*PI);h=95*(R.beta(3.2,1.5)*1.35+.05);x=46+h*.86+R.normal(0,3)+max(0,h-80)*.16;b=R.gamma(1.5,.55)+.35;U,e=duzlem(9,R,(1,1,1),(.6,1));s=np.full(len(S),9.)
        for u_,e_ in zip(U,e): s=np.minimum(s,np.where(S@u_>.05,e_/np.maximum(S@u_,.05),9))
        v=don(S*np.minimum(s,1.15)[:,None]*b*[1,1.3,1],R.normal(size=3),R.uniform(0,6));L.append((v+A(math.cos(q)*x,h,math.sin(q)*x),K,1))
    return hi,lo,uv,im,L
def renk_m(P,N,kim):
    y=P[:,1];q=np.hypot(P[:,0],P[:,2])+1e-9;ra=np.stack([P[:,0]/q,0*q,P[:,2]/q],1);ic=-(N*ra).sum(1);t=np.clip(y/95,0,1.3);yn=np.stack([P[:,0]/q*9,y*.035,P[:,2]/q*9],1);l=gur(yn,1,5,11,.58);l2=gur(P,.35,4,12);T=yum(-.05,.45,ic)*(1.02-.72*t**.8)+.10*(1-t)*yum(.1,-.5,ic)
    c=kar(A(.050,.043,.038),A(.17,.145,.12),yum(-.35,.45,l+.3*l2))*(1+.3*l2)[:,None];c=kar(c,A(.30,.27,.22),yum(.25,.6,gur(yn*[1,2,1],2,3,13))*.5);w=wor(yn*[1,2.2,1]+.2*l[:,None],1.1,14);kat=yum(.14,0,w[:,1]-w[:,0]);s=np.where(kim==0,T*(.78+.75*l)+kat*.22*yum(.1,.5,T)+kat*.34*yum(.6,.0,t)*(l>-.1),.42*yum(1.,.25,t)*yum(-.1,.4,l2)+.10)
    return dict(c=c*(1-.6*yum(.2,.7,s))[:,None],r=.9+0*y,e=kor(np.clip(s,0,.93))*.75,hf=lambda Q,k:gur(Q,.30,4,15,.5)*.55,ao=lambda c,AO,H,N:(c*(.4+.6*AO)[:,None],{}))
if __name__=='__main__':
    for h in sys.argv[1:]:
        if h=='d':
            L,D=dalga();su=birles(L);lo=birles([(*azalt(*L[0][:2],30000),0)]+[(*azalt(a,b,1200),0) for a,b,_ in L[1:3]]+[L[3]]+[(*azalt(a,b,70),1) for a,b,_ in L[4:]]);d1=pisir('Dalga',su,lo,renk_d,2048,1.6,9);sl=birles(D);l2=birles([(*azalt(a,b,420 if len(b)>900 else 260),k) for a,b,k in D]);d2=pisir('Suruklenenler',sl,l2,renk_d,2048,.12,3);glb(CIK+'dev_dalga.glb',[d1,d2],dict(ad='Dev dalga duvarı',olcek='1 birim = 1 m',yon='+Z kıyıya doğru',boyut='150 m geniş, yaklaşık 46 m yüksek'))
        if h=='m':
            hi,lo,uv,im,L=moloz();d=pisir('Moloz_perdesi',hi,lo,renk_m,2048,2.2,26,uv=uv);k=len(d['c']);d['a']=cv2.resize(im,(k,k));d2=pisir('Savrulan_bloklar',birles(L),birles([(*azalt(a,b,26,5),1) for a,b,_ in L]),renk_m,2048,.3,6);glb(CIK+'moloz_perdesi.glb',[d,d2],dict(ad='Moloz perdesi',olcek='1 birim = 1 km',boyut='taban çapı yaklaşık 95 km, yükseklik yaklaşık 95 km'))
