# Jura dinozorları: dino.py üreteci üzerine tepe, boynuz, levha, diken, zırh, tüy ve dev sauropod gövdesi. Renkler tasarım yorumudur
from dino import *
from arac import _bom
from dinolar import r_,C,HER,ERK,COE,SAU,PLA,DRT
import zlib
D={}
# ---- yardımcılar (birim: metre; S gövde istasyonları kuyruktan başa)
def sirt(S,y): Z=np.array(S,float);o=np.argsort(Z[:,0]);return float(np.interp(y,Z[o,0],(Z[:,1]+Z[:,3])[o]))
def orta_(S,y): Z=np.array(S,float);o=np.argsort(Z[:,0]);return float(np.interp(y,Z[o,0],Z[o,1])),float(np.interp(y,Z[o,0],Z[o,2])),float(np.interp(y,Z[o,0],Z[o,3]))
KE=[(1,'K6'),(2,'K5'),(3,'K4'),(4,'K3'),(4.9,'K2'),(5.6,'K1'),(6.7,'Kalca'),(8.1,'Bel'),(9.2,'Gogus'),(10.8,'Boyun1'),(12.3,'Boyun2'),(99,'Boyun3')]
def kemik(S,y):
    Z=np.array(S,float)[:,0];i=float(np.interp(-y,-Z,np.arange(len(Z))))
    return next(b for a,b in KE if i<a)
def levha(Y,S,H,y,x,w,h,t,yat=0.,kay=0.):
    """yaprak biçimli sırt levhası; yat yana yatma (derece), kay geriye eğim"""
    z=sirt(S,y)-.030*H;Y.lev(A(x,y,z),yat*(1 if x>0 else -1) if x else 0,kay,w,h,t,kemik(S,y),.008*H)
def diken(Y,a,b,r,km,k,ayna=True,or_=.55): m=a*.45+b*.55;Y.kon(a,m,r,r*or_,km,k,ayna);Y.kon(m,b,r*or_,r*.04,km,k*.4,ayna)
def sira(S,a,b,n): Z=np.array(S,float);yy=lambda i:float(np.interp(i,np.arange(len(Z)),Z[:,0]));return [yy(a+(b-a)*i/(n-1)) for i in range(n)]
def zirh(s=.085,h=.018,zm=.80,ya=-1.15,yb=1.5,ser=.34):
    """sırtta sıra sıra kemik düğmeler (osteoderm)"""
    def f(P,H):
        x,y,z=P.T/H;ax=np.abs(x);v=np.arctan2(ax,np.maximum(z-.66,.02))*.30/s;u=y/s;iv=np.round(v);fu=u-np.round(u+.5*(iv%2))+.5*(iv%2);fv=v-iv;r2=(fu/.46)**2+(fv/.40)**2;b=np.clip(1-r2,0,1)**.7+.35*np.clip(1-((fu/.5)**2*.6+(fv/.10)**2),0,1);m=yum(zm,zm+.08,z)*yum(ya,ya+.1,y)*yum(yb,yb-.3,y)*(iv*s/.30<1.35);return -b*m*h*H
    return f
def sutun(S,H_=1): return S
def kirbac(S):   # diplodokid kuyruğu: uç üçte bir kırbaç gibi incelir
    S=[list(a) for a in S]
    for i,k in((0,.45),(1,.42),(2,.55),(3,.80)):
        for j in(2,3,4): S[i][j]*=k
    return [tuple(a) for a in S]
def zboya(rk,rk2,ofs=.035):
    """gövde sırt çizgisinin üstündeki levha ve dikenlere ayrı renk"""
    def f(P,N,qq,H,o):
        Sa=o['S'];z0=np.interp(P[:,1],Sa[:,0],Sa[:,2]);u=(P[:,2]-z0)/H;m=yum(ofs,ofs+.05,u)*(P[:,1]>Sa[:,0].min()+.3*H);v=gur(P,(6/H,9/H,26/H),3,31)
        # damarlı boynuzsu yüzey: dipten uca inen oluk, dallanan ince damar, dipte gövde rengine karışma, lekeli uç
        ol=1-np.abs(2*gur(P,(5/H,26/H,7/H),3,33)-1);da=yum(.86,.97,1-np.abs(2*gur(P,(9/H,17/H,11/H),4,34)-1));lk=yum(.45,.68,gur(P,(3/H,5/H,5/H),3,35))
        c=kar(A(*rk)*np.ones((len(u),1)),A(*rk2),yum(.35,.7,v)*.45+yum(.20,.48,u)*.35+lk*.35);c=c*(.70+.45*ol)[:,None];c=kar(c,A(*rk2)*.62,da*.55);mr=m*(.45+.55*yum(ofs+.03,ofs+.20,u))
        qq['c']=kar(qq['c'],c*(.85+.3*v)[:,None],mr);qq['h']=qq['h']*(1-.6*m)+m*((ol-.5)*.007-da*.004+(gur(P,(20/H,24/H,60/H),2,32)-.5)*.006)*H;return qq
    return f
def s(ad,B,L,kafa,renk,**o):
    h=zlib.crc32(ad.encode());u=lambda i:((h>>(i*6))&63)/31.5-1;v={**B,**o}
    f=dict(gog=v.get('gog',1)*(1+.05*u(0)),kar=v.get('kar',1)*(1+.05*u(1)))
    renk=(*renk[:2],tuple(min(.40,c*.84) for c in renk[2]),*renk[3:]);v.setdefault('bck',.45);v['kfo']={**({} if v.get('kf') else dict(mb=.31)),**v.get('kfo',{})}   # karın beyaza kaçmasın; uyluktaki açık leke kısılır
    D[ad]=(dino({**v,**f,'L':L,'kafa':kafa,'renk':renk,'yol':1}),{**VAR,**v})
def topl(*F):
    def f(Y,H,q,LH,k):
        for g in F: g(Y,H,q,LH,k)
    return f
# ---- aileler
TER=dict(HER,kf='all',el='ter',boy=.46,ba=(26,58,56,26),bk=1.05,bkb=1.10,bku=1.02,bac=1.14,by=1.14,uy=.600,to=.240,kk=.84,kr=1.12,tb=1.10,gk=1.10,kuy=1.02,kuyk=1.12,gog=1.20,kar=.90,kkas=1.20,bkas=1.15,pul=.0068,egk=9,penc=1.1,par=.20)
KUC=dict(ERK,kf='erk',boy=.50,pul=.012,tuy=.0)
SPD=dict(DRT,kf='mam',boy=1.55,ba=(20,24,20,10),bk=1.05,bkb=1.22,bku=.86,bac=1.72,by=2.3,uy=.520,to=.135,kr=2.30,kk=1,tb=1.52,gk=1.62,gv=1.18,kuy=1.30,kuyk=1.35,par=.120,penc=1.05,pul=.0046,eg=.0,egk=10,duz=.90,sut=1.,gog=1.06,kar=1.14,kav=.045,kkas=1.20,bkas=1.15,omz=1.20,kabur=.2)
STG=dict(DRT,kf='ste',boy=.50,ba=(-6,8,12,0),bk=.82,bkb=1.05,bku=.82,bac=1.42,by=1.8,uy=.545,to=.150,kr=1.75,tb=1.45,gk=1.40,gv=1.05,eg=-.26,kuy=.98,kuyk=1.25,kav=.10,kar=1.20,gog=1.04,kkas=1.25,par=.120,pul=.0078,egk=14,duz=.55,sut=.9,omz=1.05,kabur=.3,el='sau')
ORN=dict(ERK,kf='orn',el='sau',ay='sau',boy=.42,ba=(26,54,54,26),bac=.90,by=.90,uy=.625,to=.285,tb=.96,gk=.92,kk=.80,kr=.86,kuy=1.10,kuyk=1.0,pul=.013,penc=.85,gog=.96,kar=1.10,bkas=.92)
# ---- süsler
def gaga(a=.045): return lambda Y,H,q,LH,k:(Y.eli(q(.965,0,k['hS']*.30),A(a*.95,.055,.048)*LH,'Bas',.02*LH),Y.eli(q(.950,0,-.034),A(a*.80,.050,.026)*LH,'Cene',.012*LH))
def _ib(Y,q,LH,k,a,b,prof,x0,x1,th,ayna=True,gom=.10):
    """kafatası çizgisine oturan ibik; prof(v) yükseklik (kafa boyuna oran)"""
    O=q(0,0,0);f=q(1,0,0)-O;f/=np.linalg.norm(f);u=q(0,0,1)-O;u/=np.linalg.norm(u);v=np.linspace(0,1,40);t=a+(b-a)*v;top=np.array([float(k['top'](w)) for w in t]);h=np.array([prof(w) for w in v]);Y.ibik(O,f,u,t*LH,(top*.80-gom*.3)*LH,(top*.94+h)*LH,(x0+(x1-x0)*v)*LH,th*LH,ayna=ayna,k=.014*LH)
def cift_ibik(Y,H,q,LH,k): _ib(Y,q,LH,k,.26,.86,lambda v:.235*math.sin(math.pi*min(1,.06+.92*(1-v)**.85))**.75*(.35+.65*(1-v)**.6)+.004,.062,.036,.0105)   # Dilophosaurus: gözden burna iki ince yay
def enine_ibik(Y,H,q,LH,k):  # Cryolophosaurus: gözlerin üstünde enine duran, öne kıvrık, oluklu yelpaze tepe
    z0=float(k['top'](.37))*.90
    for x in np.linspace(-1,1,11):
        h=.215*(1-.40*abs(x)**1.8);al=q(.36,x*.060,z0);or_=q(.375,x*.094,z0+h*.55);uc=q(.412,x*.126,z0+h)
        Y.kon(al,or_,.0185*LH,.0165*LH,'Bas',.016*LH);Y.kon(or_,uc,.0165*LH,.0135*LH,'Bas',.014*LH)
    Y.eli(q(.37,0,z0+.02),A(.095,.030,.045)*LH,'Bas',.02*LH)
def orta_ibik(h0=.15,a=.28,b=.90,g=.030):   # Monolophosaurus, Guanlong, Proceratosaurus
    return lambda Y,H,q,LH,k:_ib(Y,q,LH,k,a,b,lambda v:h0*math.sin(math.pi*min(1,.10+v*.86))**.6,0,0,g*.5,False)
def sino_ibik(Y,H,q,LH,k): _ib(Y,q,LH,k,.30,.84,lambda v:.120*math.sin(math.pi*(.10+.84*(1-v)))**.7,.046,.034,.0115)
def boynuz(Y,H,q,LH,k):      # Ceratosaurus: burun boynuzu, göz önü çıkıntıları
    for t in np.linspace(.70,.84,5): Y.eli(q(t,0,float(k['top'](t))*.92+.085*(1-abs(t-.77)/.10)),A(.013,.034,.085*(1-abs(t-.77)/.11)+.012)*LH,'Bas',.010*LH)
    diken(Y,q(.40,.085,float(k['top'](.40))*.90),q(.37,.108,float(k['top'](.40))+.10),.022*LH,'Bas',.014*LH)
def gozyasi(h=.060): return lambda Y,H,q,LH,k:(Y.eli(q(.44,.072,float(k['top'](.44))*.94+h*.30),A(.018,.048,h*.72)*LH,'Bas',.014*LH,ayna=True,rot=(12,-14,0)),)
def sirt_dugme(Y,H,q,LH,k):  # Ceratosaurus orta sırt kemikleri
    for y in sira(k['S'],2,12,46): z=sirt(k['S'],y);Y.eli(A(0,y,z+.004*H),A(.010,.018,.018)*H,kemik(k['S'],y),.006*H)
def stego(Y,H,q,LH,k):       # 17-19 levha, iki sıra almaşık; kuyrukta dört diken
    S=k['S'];n=17
    for i,y in enumerate(sira(S,12.6,2.1,n)):
        v=i/(n-1);b=max(.20,math.sin(math.pi*min(1,.03+v**1.45*.93))**1.25);levha(Y,S,H,y,(.034 if i%2 else -.034)*H,(.10+.30*b)*H,(.07+.43*b)*H,.0135*H,yat=10,kay=8+14*v)
    for y,l in zip(sira(S,1.15,.62,2),(.36,.33)): zc,w,hu=orta_(S,y);a=A(w*.5,y,zc+hu*.4);diken(Y,a,a+A(.72,.62,.30)*l*H*1.02,.026*H,kemik(S,y),.012*H)
def huay(Y,H,q,LH,k):        # küçük, dikensi çift levhalar; omuz ve kuyruk dikeni
    S=k['S'];n=16
    for i,y in enumerate(sira(S,12.4,1.9,n)):
        v=i/(n-1);b=.55+.45*math.sin(math.pi*min(1,.05+v*.95))
        for sx in(1,-1): levha(Y,S,H,y,sx*.040*H,.135*b*H*(1.15 if v<.4 else .8),.235*b*H,.0125*H,yat=14)
    for y,l in zip(sira(S,1.2,.6,2),(.27,.25)): zc,w,hu=orta_(S,y);a=A(w*.5,y,zc+hu*.4);diken(Y,a,a+A(.66,.60,.42)*l*H,.022*H,kemik(S,y),.012*H)
    diken(Y,A(.150*k_gk,-.80,.66)*H,A(.34,-.62,.72)*H,.030*H,'Gogus',.02*H)
k_gk=1.40
def kent(Y,H,q,LH,k):        # önde küçük levhalar, belden sonra uzun diken çiftleri; omuz dikeni
    S=k['S']
    for i,y in enumerate(sira(S,12.4,8.0,8)):
        for sx in(1,-1): levha(Y,S,H,y,sx*.034*H,(.11+.010*i)*H,(.15+.014*i)*H,.0125*H,yat=10)
    for i,y in enumerate(sira(S,7.2,.7,9)):
        zc,w,hu=orta_(S,y);l=(.34+.16*math.sin(math.pi*i/8))*(1 if i<7 else .85);a=A(.030*H,y,sirt(S,y)-.02*H) if i<7 else A(w*.4,y,zc+hu*.5);diken(Y,a,a+A(.34,.42+.05*i,.84-.05*i)*l*H,.027*H,kemik(S,y),.014*H)
    diken(Y,A(.150*k_gk,-.82,.60)*H,A(.52,-.44,.60)*H,.036*H,'Gogus',.02*H)
def skelido(Y,H,q,LH,k):
    S=k['S']
    for y in sira(S,12.4,1.5,30): z=sirt(S,y);Y.eli(A(0,y,z),A(.012,.030,.026)*H,kemik(S,y),.008*H)
    diken(Y,q(.06,.095,k['hO']*.80),q(-.08,.150,k['hO']*1.12),.030*LH,'Bas',.02*LH)
def gargo(Y,H,q,LH,k):       # yanlarda yassı üçgen dikenler, ensede zırh halkaları
    S=k['S']
    for i,y in enumerate(sira(S,10.6,1.6,11)):
        zc,w,hu=orta_(S,y);l=(.26 if 1<i<6 else .18);a=A(w*.92,y,zc+hu*.15);b=a+A(.86,.40,.10)*l*H
        for t in(0,.5): Y.kon(a+A(0,t*.05*H,0),b,.036*H*(1-.3*t),.004*H,kemik(S,y),.016*H,True)
    for sx,z,l in((.135,k['hO']*.84,1.),(.165,k['hO']*.16,.85)): diken(Y,q(.07,sx,z),q(-.13*l,sx*1.85,z*1.12),.064*LH,'Bas',.02*LH)   # ense ve elmacık boynuzları
    for no,t in enumerate(np.linspace(.04,.62,6)):   # kafa çatısını örten kaynaşmış levhalar
        g_=float(k['gen'](t));zt=float(k['top'](t))
        for xx in((0,.62) if no%2 else (.32,.86)): Y.eli(q(t,g_*xx,zt*(1-.30*xx**2.2)*.985),A(.052*(1-.3*t),.050,.020)*LH,'Bas',.006*LH,ayna=xx>.01)
    for i in(0,1): y=sira(S,11.6,9.6,2)[i];zc,w,hu=orta_(S,y);[Y.eli(A(w*math.sin(a)*1.02,y,zc+hu*math.cos(a)*1.02),A(.046,.040,.046)*H,kemik(S,y),.012*H,ayna=a>.1) for a in(0,.62,1.25)]
def scutel(Y,H,q,LH,k): pass
def topuz(Y,H,q,LH,k):       # Shunosaurus: kuyruk ucunda kemik topuz ve iki çift diken
    S=k['S'];y0=S[0][0];zc=S[0][1];Y.eli(A(0,y0-.075*H,zc),A(.062,.110,.055)*H,'K6',.03*H)
    for y in(.04,.13): diken(Y,A(.030*H,y0-y*H,zc+.03*H),A(.085*H,y0-y*H+.05*H,zc+.11*H),.022*H,'K6',.010*H)
def burun_kemeri(h=.20,a=.36,b=.80):   # Brachiosaurus ve Giraffatitan: göz önünde yükselen burun kemeri
    def f(Y,H,q,LH,k):
        for t in np.linspace(a,b,9): v=(t-a)/(b-a);z=h*math.sin(math.pi*min(1,.16+v*.80))**1.2;Y.eli(q(t,0,float(k['top'](t))*.80+z*.45),A(.070*(1-.35*v),.075,z*.60+.03)*LH,'Bas',.035*LH)
    return f
def egri_sirt(h=.03,n=70):   # sauropod diken sırası (diplodokid)
    def f(Y,H,q,LH,k):
        S=k['S']
        for y in np.linspace(sira(S,13.4,1.2,2)[0],sira(S,13,1.1,2)[1],n): z=sirt(S,y);b=.55+.45*math.sin(math.pi*min(1,max(0,(y-S[13][0])/(S[1][0]-S[13][0]))));Y.kon(A(0,y,z-.010*H),A(0,y+.014*H,z+h*b*H),.009*H,.0025*H,kemik(S,y),.005*H)
    return f
# ---- tüylü kanat ve kuyruk yelpazesi: ayrı ince ağ
def tuy_ag(ad,L,mat,don=14.,kav=.10):
    """L: [(kök, uç, genişlik, normal)] → tek ağ. Tüy eksen sapı çevresinde dönük durur, üst üste biner; dış bayrak dar, iç bayrak geniş"""
    V=[];F=[];P=((0,.22),(.10,.55),(.28,.90),(.50,1.),(.70,.96),(.86,.76),(.95,.46),(1.,.06))
    for no,(a,b,w,n) in enumerate(L):
        a,b,n=A(*a),A(*b),A(*n);d=b-a;n=n/np.linalg.norm(n);yan=np.cross(d,n);yan/=np.linalg.norm(yan)+1e-9;t_=math.radians(don+5*math.sin(no*2.4));yan,n=yan*math.cos(t_)+n*math.sin(t_),n*math.cos(t_)-yan*math.sin(t_);i=len(V);l=np.linalg.norm(d)
        for t,g in P:
            m=a+d*t-n*kav*l*t*t*.5;g*=1+.05*math.sin(no*1.7+t*9);V+=[m-yan*w*g*.34-n*w*.05*g,m+n*w*.075*(1-t*.7),m+yan*w*g*.30,m+yan*w*g*.66-n*w*.09*g]
        for s_ in range(len(P)-1):
            for j in range(3): q=i+s_*4+j;F+=[(q,q+1,q+5,q+4)]
    V=np.array(V);n=len(V);F=F+[tuple(x+n for x in f[::-1]) for f in F];V=np.r_[V,V-A(0,0,.0004)];m=mesh(V,np.array(F),ad);_bom(m,mat);return m
def kanat(renk,uzun=1.,ayak=0):   # dinlenirken gövdeye katlı kanat: birincil, ikincil ve iki sıra örtü tüyü üst üste
    def f(o):
        H,N=o['H'],o['N'];M('tuy','deri',renk,pur=.80,kir=.12,esk=0);M('ortu','deri',tuple(c*1.9+.008 for c in renk),pur=.85,kir=.2,esk=0);L=[]
        for t,sg in(('Sol',1),('Sag',-1)):
            g=A(sg,1,1);di,bi=N['di']*g,N['bi']*g;nn=A(sg*1.,.02,.30);U=H*uzun
            yon=lambda v:A(sg*(.04+.05*v),.985,-.10-.30*v)   # ikincilden birincile aşağı açılır
            kat=lambda ad,km,n,a,b,l0,l1,w,dis,mt,v0,v1:L.append((tuy_ag(ad+t,[((q0:=a+(b-a)*v+A(sg*dis*H,0,0)),q0+(d:=yon(v0+(v1-v0)*v))/np.linalg.norm(d)*(l0+(l1-l0)*v)*U,w*H,nn) for v in np.linspace(0,1,n)],mt),t+km))
            ue=bi+A(-sg*.004,.022,-.095)*H
            kat('tuyk','Onkol',12,di+A(0,-.01,.035)*H,bi+A(0,0,.005)*H,.44,.56,.066,.012,'tuy',0,.42)
            kat('tuye','El',12,bi,ue,.74,.46,.050,.006,'tuy',.30,1.05)
            kat('ortk','Onkol',11,di+A(0,-.01,.050)*H,bi+A(0,0,.018)*H,.25,.31,.058,.026,'ortu',0,.38)
            kat('orte','El',10,bi+A(0,0,.012)*H,ue+A(0,.01,.014)*H,.33,.22,.046,.018,'ortu',.28,.9)
            kat('ust','Onkol',10,di+A(0,-.015,.062)*H,bi+A(0,0,.030)*H,.12,.15,.050,.036,'tuy',0,.34)
            bl=N['hip']*g;L.append((tuy_ag('tuyb'+t,[(bl+(N['diz']*g-bl)*v+A(sg*.045,.02+.03*v,0)*H,bl+(N['diz']*g-bl)*v+A(sg*.060,.17-.05*v,-.12)*H,.050*H,nn) for v in np.linspace(.15,.95,8)],'ortu'),t+'Uyluk'))
            if ayak: tp,tar=N['top']*g,N['tar']*g;L.append((tuy_ag('tuya'+t,[(tp+(tar-tp)*v,tp+(tar-tp)*v+A(sg*.08,.20,-.02)*H*ayak,.045*H,nn) for v in np.linspace(0,1,6)],'tuy'),t+'Tarak'))
        return L
    return f
def kuyruk_yel(renk,boy=.24,a=.25):
    def f(o):
        H,S=o['H'],o['S'];M('tuy','deri',renk,pur=.85,kir=.1,esk=0);Q={}
        for y in np.linspace(S[0][0]*a,S[0][0]*1.0,26):
            zc,w,hu=orta_(S,y);km=kemik(S,y)
            for sx in(1,-1): Q.setdefault(km,[]).append(((sx*w*.4,y,zc),(sx*(w*.4+boy*.62*H),y+boy*.80*H,zc-.01*H),.098*H,(0,.02,1)))
        y=S[0][0];Q.setdefault('K6',[]).append(((0,y-.02*H,S[0][1]),(0,y+boy*H*1.0,S[0][1]),.095*H,(0,.02,1)))
        return [(tuy_ag('tuyq'+k,v,'tuy'),k) for k,v in Q.items()]
    return f
def zar(renk):               # Yi: uzun üçüncü parmak, bilekten çıkan çubuk ve böğür arasında gergin, kıvrımlı zar. Dinlenirken geriye katlı
    def f(o):
        H,N=o['H'],o['N'];M('tuy','deri',renk,pur=.55,kir=.25,esk=0);L=[]
        for t,sg in(('Sol',1),('Sag',-1)):
            g=A(sg,1,1);om,di,bi=N['om']*g,N['di']*g,N['bi']*g;ic=lambda a,b,v:a*(1-v)+b*v
            uc=bi+A(sg*.16,.46,-.34)*H;cu=bi+A(sg*.20,.86,.02)*H;gv=om+A(sg*.05,.74,-.02)*H
            def arka(v):   # uç → çubuk → böğür; aralarda içe çökük kenar
                if v<.5: w=v*2;q=ic(uc,cu,w);m=bi
                else: w=v*2-1;q=ic(cu,gv,w);m=di
                return q+(m-q)*.20*math.sin(math.pi*w)
            def on(v): return ic(uc,bi,min(1,v/.30)) if v<.30 else ic(bi,di,(v-.30)/.35) if v<.65 else ic(di,ic(om,gv,.28),(v-.65)/.35)
            n,m_=44,14;V=[];F=[]
            for i in range(n+1):
                v=i/n;p,q_=on(v),arka(v)
                for e in range(m_+1):
                    r=e/m_;kir=math.sin(v*46+2.2*math.sin(r*3))*.006*math.sin(math.pi*min(1,r*1.15))+math.sin(v*19+1)*.008*r*(1-r)
                    V.append(ic(p,q_,r)+A(sg*(.045*math.sin(math.pi*r)*math.sin(math.pi*v)+kir),0,0)*H)
            for i in range(n):
                for e in range(m_): q=i*(m_+1)+e;F.append((q,q+1,q+m_+2,q+m_+1))
            V=np.array(V);nv=len(V);F+=[tuple(x+nv for x in f_[::-1]) for f_ in F];V=[*V,*(V+A(sg*.0006,0,0))]
            def boru(a,b,r0,r1,eg=0.):   # parmak ve çubuk: hafif eğri, incelen boru
                i0=len(V);d=b-a;u=np.cross(d,A(1,0,0));u/=np.linalg.norm(u);w=np.cross(d,u);w/=np.linalg.norm(w);K_=8;S_=7
                for k in range(K_+1):
                    c=ic(a,b,k/K_)+u*eg*H*math.sin(math.pi*k/K_);rr=(r0+(r1-r0)*k/K_)*(1.25 if k in(3,6) else 1.)*H
                    for z in range(S_): an=2*math.pi*z/S_;V.append(c+(u*math.cos(an)+w*math.sin(an))*rr)
                for k in range(K_):
                    for z in range(S_): q=i0+k*S_+z;q2=i0+k*S_+(z+1)%S_;F.append((q,q2,q2+S_,q+S_))
            boru(bi,uc,.020,.006,.03);boru(bi,cu,.017,.005,-.02)
            m=mesh(np.array(V),np.array(F),'tuyz'+t);_bom(m,'tuy');L.append((m,t+'Onkol'))
        return L
    return f
def iki(*F): return lambda o:sum([f(o) for f in F],[])
# ================= ERKEN JURA
s('dilophosaurus',TER,7.0,.56,r_('kizil','dal'),kf='coe',kfo=dict(hO=.345,hS=.215,wO=.140,ut=.56,gr=.046,kas=.5,kan=1.7,dis=.048,nd=20),boy=.60,ba=(26,60,60,30),bac=1.00,by=1.02,kr=1.05,tb=.96,gk=.94,bk=.98,ek=cift_ibik,iris=(.60,.34,.04))
s('cryolophosaurus',TER,6.5,.62,r_('yesil','serit',1.1),kfo=dict(hO=.37,hS=.25),boy=.54,bac=1.06,by=1.08,ek=enine_ibik,iris=(.62,.40,.06))
s('sinosaurus',TER,5.6,.52,r_('koyu','halka'),kfo=dict(hO=.40,hS=.27),boy=.52,bac=1.04,by=1.05,ek=sino_ibik,pul=.0080,iris=(.60,.24,.04))
s('megapnosaurus',COE,2.6,.215,r_('kum','serit'),kfo=dict(hO=.31,gr=.066),boy=.60,tuy=.0,pul=.012,iris=(.58,.36,.06))
s('massospondylus',PLA,4.5,.22,r_('pas','benek'),kfo=dict(hO=.40,hS=.26,gr=.068),boy=.96,ba=(24,52,54,28),bk=.98,bac=1.10,by=1.20,to=.218,tb=1.06,gk=1.08,kr=1.24,pul=.0082,iris=(.38,.22,.06))
s('lufengosaurus',PLA,6.2,.30,r_('kahve','yanserit'),kfo=dict(hO=.42,hS=.28,gr=.060),boy=.98,ba=(22,46,48,26),bac=1.24,by=1.42,tb=1.16,gk=1.24,kr=1.50,pul=.0068,iris=(.36,.20,.05))
s('anchisaurus',SAU,2.4,.145,r_('yesil','dal'),kfo=dict(hO=.36,wO=.180),boy=.66,bac=1.02,by=1.10,kr=1.16,tb=1.02,pul=.012,iris=(.40,.24,.06))
s('vulcanodon',SPD,8.0,.38,r_('pas','bulut'),boy=1.20,bac=1.55,by=2.1,kr=2.05,kuy=1.20,tb=1.42,gk=1.50,iris=(.32,.18,.05))
s('barapasaurus',SPD,12.5,.50,r_('zeytin','bulut'),boy=1.50,bac=1.60,by=2.15,uy=.535,to=.145,kr=2.10,iris=(.32,.19,.05))
s('scutellosaurus',ORN,1.3,.095,r_('kahve','benek'),kfo=dict(hO=.40,hS=.24),ba=(18,38,38,16),boy=.38,kuy=1.34,kk=.92,kr=1.0,tb=1.02,gk=1.06,puruz_ek=zirh(.062,.018,.86),ek=gaga(.040),iris=(.44,.28,.06))
s('scelidosaurus',DRT,3.9,.21,r_('gri','bulut'),kf='zir',kfo=dict(hO=.40,hS=.24,wO=.20,wS=.095,gr=.060),boy=.52,ba=(6,18,20,4),bk=.92,bac=1.36,by=1.7,kr=1.70,tb=1.38,gk=1.66,eg=-.12,kuy=1.22,duz=.35,sut=.8,puruz_ek=zirh(.100,.030,.74,yb=2.3),ek=topl(gaga(.055),skelido),pul=.0095,iris=(.36,.22,.05))
s('heterodontosaurus',ORN,1.2,.108,r_('pas','yanserit'),kfo=dict(hO=.45,hS=.27,gr=.100,kas=1.,dis=.040,nd=11,mb=.42,io=.8,kopek=1),el='ter',kk=1.02,kr=.96,tb=.90,gk=.86,tuy=.75,ek=gaga(.040),iris=(.52,.34,.06))
s('lesothosaurus',ORN,1.6,.100,r_('zeytin','serit'),bac=.84,by=.84,kk=.70,kr=.74,tb=.88,gk=.84,ek=gaga(.040),iris=(.46,.30,.06))
# ================= ORTA JURA
s('megalosaurus',TER,6.5,.66,r_('zeytin','bulut',1.1),kfo=dict(hO=.37,hS=.27,wO=.150,dis=.060,nd=17),boy=.42,bac=1.18,by=1.20,kr=1.35,kk=.86,tb=1.16,gk=1.16,iris=(.56,.32,.04))
s('monolophosaurus',TER,5.5,.67,r_('kizil','serit',1.1),kfo=dict(hO=.36,hS=.26),boy=.48,bac=1.06,by=1.08,ek=orta_ibik(.150,.24,.93,.040),pul=.0080,iris=(.60,.38,.05))
s('proceratosaurus',KUC,3.0,.30,r_('gri','halka'),kf='all',kfo=dict(hO=.39,hS=.29,gr=.058,kas=.8,dis=.046,nd=22),boy=.46,bac=.88,by=.90,kr=.96,kk=.96,tb=.92,gk=.88,tuy=.8,ek=orta_ibik(.090,.52,.95,.026),iris=(.58,.34,.05))
s('shunosaurus',SPD,9.5,.46,r_('kahve','dal'),kfo=dict(hO=.42,hS=.33),boy=1.02,ba=(14,22,20,8),bac=1.55,by=2.1,kr=2.05,kuy=1.22,ek=topuz,iris=(.32,.19,.05))
s('cetiosaurus',SPD,16.0,.60,r_('gri','bulut'),boy=1.42,ba=(18,22,18,8),kuy=1.30,eg=.03,pul=.0042,iris=(.30,.18,.05))
s('patagosaurus',SPD,16.0,.60,r_('kum','bulut'),boy=1.62,ba=(24,30,24,10),kuy=1.34,eg=.04,pul=.0042,iris=(.32,.18,.05))
s('huayangosaurus',STG,4.5,.34,r_('zeytin','dal'),kfo=dict(hO=.40,hS=.25,wO=.175),boy=.46,eg=-.13,kav=.07,kuy=1.02,ek=topl(gaga(.045),huay),boya_ek=zboya((.25,.11,.05),(.12,.065,.04)),ust=.30,ucg=14000,iris=(.36,.22,.05))
s('agilisaurus',ORN,1.4,.110,r_('yesil','yanserit'),kfo=dict(hO=.46,gr=.104),bac=.88,by=.88,kk=.72,ek=gaga(.042),iris=(.48,.30,.06))
# ================= GEÇ JURA
s('allosaurus',TER,8.5,.85,r_('kahve','serit',1.15),kfo=dict(hO=.385,hS=.290),boy=.48,bac=1.20,by=1.20,kr=1.30,kk=.90,penc=1.35,ek=gozyasi(.075),iris=(.62,.30,.03))
s('ceratosaurus',TER,6.0,.62,r_('kizil','dal',1.15),kfo=dict(hO=.41,hS=.34,wO=.140,dis=.080,nd=15),boy=.44,bac=1.06,by=1.08,kr=1.05,kk=.72,kuy=1.12,kuyk=1.35,ek=topl(boynuz,sirt_dugme),iris=(.64,.24,.03))
s('torvosaurus',TER,9.5,1.15,r_('koyu','bulut',1.15),kfo=dict(hO=.355,hS=.265,dis=.072,nd=13),boy=.44,bac=1.24,by=1.26,kr=1.55,kk=.80,penc=1.5,tb=1.22,gk=1.24,iris=(.58,.20,.03))
s('yangchuanosaurus',TER,8.0,.80,r_('pas','halka',1.1),kfo=dict(hO=.42,hS=.31),boy=.48,bac=1.16,by=1.18,ek=topl(gozyasi(.05),orta_ibik(.045,.50,.94,.050)),iris=(.60,.34,.04))
s('eustreptospondylus',TER,4.8,.48,r_('gri','serit'),kfo=dict(hO=.36,hS=.25,dis=.052),boy=.50,bac=1.0,by=1.0,kr=1.05,tb=1.0,gk=.98,pul=.0090,iris=(.58,.36,.05))
s('guanlong',KUC,3.0,.30,r_('kizil','halka'),kf='all',kfo=dict(hO=.38,hS=.27,gr=.060,kas=.7,dis=.044,nd=22),boy=.52,bac=.88,by=.90,kr=1.0,kk=1.10,tb=.90,gk=.86,tuy=.9,ek=orta_ibik(.215,.40,.95,.020),iris=(.60,.40,.05))
s('compsognathus',KUC,1.1,.082,r_('kum','halka'),kf='coe',kfo=dict(hO=.33,hS=.18,gr=.088,dis=.036),boy=.52,bac=.76,by=.78,uy=.625,to=.310,tb=.74,gk=.72,kk=.74,kuy=1.22,tuy=.9,pul=.016,iris=(.54,.34,.05))
s('ornitholestes',KUC,2.0,.150,r_('koyu','yanserit'),kfo=dict(hO=.40,hS=.26,gr=.084,dis=.040),boy=.52,bac=.84,by=.86,kk=1.06,kr=.92,kuy=1.20,tuy=.95,pul=.013,iris=(.58,.36,.05))
SIY=(.030,.030,.037)
s('archaeopteryx',dict(KUC,katla=1),.48,.046,((.038,.038,.046),(.056,.054,.060),(.15,.14,.13),(.020,.020,.025),(.20,.19,.19),'bulut',.6),kf='kus',boy=.52,ba=(34,62,60,26),bk=1.05,bac=.84,by=.72,uy=.64,to=.330,tb=.84,gk=.84,kk=1.45,kr=.78,kuy=.92,kuyk=.62,tuy=1.,penc=.9,kabur=.0,ekler=iki(kanat(SIY,1.15),kuyruk_yel(SIY,.30,.22)),iris=(.20,.12,.05))
s('yi',KUC,.36,.044,((.060,.045,.034),(.105,.078,.055),(.24,.19,.14),(.024,.019,.015),(.26,.16,.08),'benek',.6),kf='yi',boy=.48,ba=(34,60,58,26),bk=1.20,bac=.80,by=.72,uy=.64,to=.325,tb=.92,gk=.96,kk=1.40,kr=.74,kuy=.56,kuyk=.8,tuy=1.,kabur=.0,ekler=iki(zar((.150,.078,.046)),kuyruk_yel((.05,.036,.026),.34,.75)),iris=(.44,.26,.05))
s('diplodocus',SPD,25.0,.60,r_('kum','dal'),kf='dip',boy=2.05,ba=(20,14,6,-6),kuy=2.05,kuyk=1.05,Sfn=kirbac,bk=.94,bac=1.50,by=2.1,kr=2.0,tb=1.38,gk=1.44,eg=-.05,egk=24,ek=egri_sirt(.034,120),pul=.0036,iris=(.34,.20,.06))
s('apatosaurus',SPD,22.0,.58,r_('koyu','bulut'),kf='dip',kfo=dict(hO=.34),boy=1.78,ba=(20,18,10,-4),kuy=1.85,kuyk=1.25,Sfn=kirbac,bk=2.30,bkb=1.45,bku=1.45,bac=1.85,by=2.5,kr=2.5,tb=1.58,gk=1.75,eg=-.03,egk=22,pul=.0038,iris=(.32,.18,.05))
s('brontosaurus',SPD,21.0,.56,r_('zeytin','bulut'),kf='dip',boy=1.80,ba=(26,24,14,-4),kuy=1.85,kuyk=1.15,Sfn=kirbac,bk=1.95,bkb=1.40,bku=1.30,bac=1.70,by=2.35,kr=2.3,tb=1.50,gk=1.62,eg=-.04,egk=22,pul=.0038,iris=(.32,.19,.05))
s('brachiosaurus',SPD,21.0,.82,r_('yesil','bulut'),kf='bra',boy=2.15,ba=(48,62,60,34),kuy=1.02,kuyk=1.15,bk=1.15,bkb=1.30,eg=.20,bac=1.50,by=2.1,kr=2.1,tb=1.60,gk=1.62,gv=1.22,egk=16,ek=burun_kemeri(.235,.36,.77),pul=.0036,iris=(.32,.20,.06))
s('giraffatitan',SPD,22.0,.84,r_('gri','dal'),kf='bra',kfo=dict(hO=.44,hS=.24),boy=2.30,ba=(54,70,66,36),kuy=1.0,kuyk=1.05,bk=1.05,bkb=1.22,eg=.24,bac=1.42,by=2.0,kr=2.0,tb=1.52,gk=1.50,gv=1.16,egk=16,ek=burun_kemeri(.26,.36,.78),pul=.0036,iris=(.32,.20,.06))
s('camarasaurus',SPD,15.0,.56,r_('pas','dal'),kf='kam',kfo=dict(hO=.56,hS=.48,wS=.19),boy=1.42,ba=(38,52,48,24),kuy=1.12,bk=1.30,bkb=1.28,eg=.06,bac=1.65,by=2.25,kr=2.25,tb=1.58,gk=1.68,egk=12,pul=.0042,iris=(.34,.20,.05))
s('mamenchisaurus',SPD,22.0,.60,r_('kizil','bulut'),kfo=dict(hO=.42,hS=.30),boy=3.30,ba=(26,24,18,2),kuy=1.34,kuyk=1.0,bk=.92,bkb=1.15,bku=.90,eg=.06,bac=1.55,by=2.1,kr=2.1,egk=14,pul=.0038,iris=(.32,.18,.05))
s('europasaurus',SPD,6.2,.42,r_('kum','benek'),kf='bra',kfo=dict(hO=.50,hS=.32,gr=.062),boy=1.45,ba=(42,56,54,28),kuy=1.10,eg=.10,bac=1.42,by=1.9,kr=1.9,tb=1.42,gk=1.46,ek=burun_kemeri(.12,.40,.76),pul=.0062,iris=(.38,.24,.06))
s('stegosaurus',STG,6.5,.44,r_('kahve','bulut'),ek=topl(gaga(.040),stego),boya_ek=zboya((.27,.115,.050),(.115,.062,.040)),ust=.52,ucg=15000,iris=(.34,.20,.05))
s('kentrosaurus',STG,4.5,.34,r_('pas','benek'),eg=-.22,bac=1.30,by=1.7,kuy=1.10,ek=topl(gaga(.042),kent),boya_ek=zboya((.30,.24,.15),(.13,.10,.07)),ust=.46,ucg=14000,iris=(.34,.20,.05))
s('gargoyleosaurus',DRT,3.3,.29,r_('zeytin','bulut'),kf='zir',kfo=dict(wO=.275,wS=.165),boy=.32,ba=(8,16,14,0),bk=1.15,bac=1.55,by=1.9,kr=1.90,tb=1.62,gk=2.75,eg=-.22,kuy=1.12,kuyk=1.35,duz=.35,sut=.85,puruz_ek=zirh(.115,.034,.72,yb=2.2),ek=topl(gaga(.060),gargo),pul=.0110,ucg=13000,iris=(.36,.22,.05))
s('dryosaurus',ORN,3.2,.20,r_('kum','dal'),kf='kmp',kfo=dict(hO=.42,hS=.25,gr=.078),boy=.52,bac=.96,by=.96,kk=.66,kr=.82,tb=1.0,gk=.94,pul=.0095,ek=gaga(.050),iris=(.44,.28,.06))
s('camptosaurus',ORN,5.5,.40,r_('zeytin','yanserit'),kf='kmp',boy=.58,ba=(20,46,46,20),bac=1.26,by=1.34,uy=.585,to=.225,kk=.94,kr=1.35,tb=1.26,gk=1.24,kuyk=1.15,kkas=1.15,pul=.0072,ek=gaga(.052),iris=(.36,.22,.05))
if __name__=='__main__':
    if sys.argv[1]=='--el': json.dump({a:{k:(v[1][k] if k in v[1] else 1.) for k in('kr','kk','penc','els','el','dort')} for a,v in D.items()},open('el_jura.json','w'))
    elif sys.argv[1]=='--ad': print(' '.join(D))
    else:
        for a in sys.argv[1:]: yap2(a,D[a][0],11000,2048)
