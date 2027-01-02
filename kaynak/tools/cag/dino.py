# Geç Triyas dinozorları: kafatası profili, boyun eğrisi, el, ayak ve duruş türe göre. Birim: kalça yüksekliği H=1, ön −Y
from can import *
from arac import _sil,_bom
from hayvan import yuzeyden_v
from scipy.spatial.transform import Rotation as Rot_
class Can2(Can):
    """seyrek ızgara: kaba taramada yüzeye yakın bloklar ince hesaplanır"""
    def lev(s,b,yat,kay,w,h,t,km,k=.01):
        """keskin kenarlı yaprak levha: b kök, yat yana (derece), kay geriye (derece); w×h, t yarı kalınlık"""
        s.L.append(('lev',np.array(b,float),(w,h,t),Rot_.from_euler('yx',[yat,-kay],degrees=True).as_matrix(),None,km,k,'+',None))
    def ibik(s,O,f,u,T,alt,ust_,x0,th,km='Bas',k=.006,ayna=True):
        """ince, düzgün kenarlı ibik: T boyunca alt ve üst sınır, x0 yana uzaklık; f ileri, u yukarı yön (metre)"""
        for sg in((1,-1) if ayna else (1,)): s.L.append(('ibk',np.array(O,float),np.stack([A(sg,0,0),f,u],1),(np.array(T,float),np.array(alt,float),np.array(ust_,float),np.array(x0,float)),th,km,k,'+',None))
    def bir(s,P,e):
        if e[0]=='ibk':
            T,al,us,x0=e[3];q=(P-e[1])@e[2];t=q[:,1];a_=np.interp(t,T,al);b_=np.interp(t,T,us);eg=np.gradient(us,T);c_=1/np.sqrt(1+np.interp(t,T,eg)**2);h_=np.maximum(b_-a_,1e-5);th=e[4]*(1.5-1.05*np.clip((q[:,2]-a_)/h_,0,1))
            d2=np.maximum((q[:,2]-b_)*c_,a_-q[:,2]);d2=np.maximum(d2,np.maximum(T[0]-t,t-T[-1]));return np.maximum(np.abs(q[:,0]-np.interp(t,T,x0))-th,d2)
        if e[0]!='lev': return super().bir(P,e)
        w,h,t=e[2];q=(P-e[1])@e[3];u=q[:,2]/h;v=np.clip(u,0,1);g=np.where(v<.40,.60+.40*np.sin(v/.40*1.5708),np.clip(1-((v-.40)/.60)**1.55,0,1))*w*.5;th=t*(1.15-.80*v)*np.clip(1.15-(np.abs(q[:,1])/(g+1e-4))**2*.55,.35,1.2)
        d2=(np.abs(q[:,1])-g)*.80;return np.maximum(np.maximum(np.abs(q[:,0])-th,d2),np.maximum((u-1)*h*.6,(-.10-u)*h))
    def ag(s,lo,hi,h,puruz=None):
        lo=np.array(lo,float);n=(np.ceil((np.array(hi)-lo)/h/4).astype(int))*4+1;B=4;nc=(n-1)//B+1;ax=[lo[i]+np.arange(nc[i])*h*B for i in range(3)];C=np.empty(nc,np.float32);YZ=np.stack(np.meshgrid(ax[1],ax[2],indexing='ij'),-1).reshape(-1,2)
        for i,x in enumerate(ax[0]): C[i]=s(np.c_[np.full(len(YZ),x),YZ]).reshape(nc[1],nc[2])
        zo=lambda c,i,a:c.repeat(B,0).repeat(B,1).repeat(B,2)
        I=[np.minimum(np.arange(n[i])//B,nc[i]-1) for i in range(3)];D=C[np.ix_(*I)].copy();D=np.where(D>0,np.maximum(D,h*3),np.minimum(D,-h*3)).astype(np.float32);ya=np.abs(C)<h*B*2.1;from scipy.ndimage import maximum_filter as mf;ya=mf(ya,3);M_=ya[np.ix_(*I)];q=np.argwhere(M_)
        for a in range(0,len(q),400000):
            r=q[a:a+400000];P=lo+r*h;d=s(P)
            if puruz is not None: d=d+puruz(P)
            D[r[:,0],r[:,1],r[:,2]]=d
        v,f,_,_=marching_cubes(D,0,spacing=(h,h,h));return v+lo,f
def azalt2(o,n,w):
    k=kop(o);g=k.vertex_groups.new(name='w')
    for i in range(0,11):
        ix=np.nonzero(np.round(w*10)==i)[0].tolist()
        if ix: g.add(ix,i/10,'REPLACE')
    m=k.modifiers.new('d','DECIMATE');m.ratio=min(1,n/max(1,len(o.data.polygons)));m.use_collapse_triangulate=True;m.vertex_group='w';m.vertex_group_factor=1.;uygula(k);bm=bmesh.new();bm.from_mesh(k.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6);e=[x for x in bm.edges if len(x.link_faces)==1];r=bmesh.ops.holes_fill(bm,edges=e,sides=0) if e else {'faces':[]};bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3]);bm.to_mesh(k.data);bm.free();return k
R3=lambda *L:Pc([a for a,_ in L],[b for _,b in L])
def parmak(Y,tr,p0,yn,L,r,pn,km,k,zt=None):
    """yerdeki ayak parmağı: eklem yastıkları ve kavisli tırnak. yn yatay yön"""
    yn=A(yn[0],yn[1],0);yn/=np.linalg.norm(yn);z0=p0[2];P=[A(*p0)];T=((.34,1.12),(.66,1.0),(.95,.86))
    for t,z in T: P.append(A(p0[0]+yn[0]*L*t,p0[1]+yn[1]*L*t,r*z))
    RR=[r*1.15,r*.98,r*.90,r*.78]
    for i in range(3): Y.kon(P[i],P[i+1]*.5+P[i]*.5,RR[i],RR[i]*.84,km,k,True);Y.kon(P[i+1]*.5+P[i]*.5,P[i+1],RR[i]*.84,RR[i+1],km,k*.5,True)
    a=P[3]+A(0,0,r*.16);b=a+yn*pn*.55+A(0,0,-r*.10);c=a+yn*pn-A(0,0,a[2]-r*.14);Y.kon(a,b,r*.58,r*.36,km,k*.25,True);Y.kon(b,c,r*.36,r*.05,km,k*.12,True);tr.append((b*.6+c*.4,pn*.60))
def el_par(Y,tr,p0,d,L,r,pn,ic,k):
    """serbest el parmağı: iki boğum + kancalı tırnak; ic tırnağın kıvrıldığı yön"""
    d=d/np.linalg.norm(d);p1=p0+d*L*.5;p2=p0+(d*.94+ic*.10)*L;Y.kon(p0,p1,r,r*.86,'SolEl',k,True);Y.kon(p1,p2,r*.9,r*.74,'SolEl',k*.4,True);e=d*.72+ic*.55;e/=np.linalg.norm(e);q=p2+e*pn*.5;f=d*.25+ic;f/=np.linalg.norm(f);u=q+f*pn*.62
    Y.kon(p2,q,r*.66,r*.46,'SolEl',k*.2,True);Y.kon(q,u,r*.46,r*.05,'SolEl',k*.1,True);tr.append((q,pn*.60))
# ---- kafatası profilleri (kafa boyuna oran): hO göz hizası yükseklik, hS burun yüksekliği, wO, wS, çene derinliği, uç kütlüğü, göz yeri ve yarıçapı
KAFA=dict(
 her=dict(hO=.37,hS=.27,wO=.155,wS=.085,cd=.125,ut=.62,te=.33,gr=.046,kas=1.,kan=0,dis=.085,nd=15),
 erk=dict(hO=.34,hS=.21,wO=.150,wS=.070,cd=.095,ut=.52,te=.36,gr=.070,kas=.6,kan=.4,dis=.055,nd=18),
 coe=dict(mb=.30,hO=.29,hS=.175,wO=.125,wS=.055,cd=.085,ut=.50,te=.33,gr=.058,kas=.7,kan=1.,dis=.050,nd=24),
 dae=dict(hO=.50,hS=.37,wO=.200,wS=.110,cd=.130,ut=.70,te=.40,gr=.095,kas=.8,kan=.7,dis=.110,nd=10),
 sau=dict(hO=.36,hS=.22,wO=.165,wS=.080,cd=.100,ut=.58,te=.36,gr=.078,kas=.4,kan=.3,dis=.034,nd=22),
 pla=dict(hO=.37,hS=.285,wO=.160,wS=.100,cd=.115,ut=.84,te=.33,gr=.056,kas=.5,kan=0,dis=.032,nd=26),
 les=dict(hO=.43,hS=.35,wO=.195,wS=.135,cd=.130,ut=.92,te=.32,gr=.050,kas=.4,kan=0,dis=.036,nd=22),
 dip=dict(mb=.42,kare=.9,agk=.006,io=.95,hO=.31,hS=.165,wO=.150,wS=.112,cd=.090,ut=.96,te=.30,gr=.044,kas=.3,kan=0,dis=.050,nd=9,dt=.74),
 kam=dict(mb=.42,kare=.55,agk=.008,io=.92,hO=.53,hS=.43,wO=.225,wS=.170,cd=.165,ut=1.0,te=.33,gr=.058,kas=.5,kan=0,dis=.080,nd=10,dt=.46),
 bra=dict(mb=.40,kare=.45,agk=.008,io=.92,hO=.46,hS=.27,wO=.200,wS=.155,cd=.140,ut=.96,te=.31,gr=.050,kas=.4,kan=0,dis=.062,nd=11,dt=.50),
 mam=dict(mb=.40,kare=.35,agk=.008,io=.90,hO=.43,hS=.31,wO=.185,wS=.125,cd=.130,ut=.92,te=.32,gr=.054,kas=.4,kan=0,dis=.052,nd=14,dt=.46),
 all=dict(mb=.31,hO=.400,hS=.295,wO=.150,wS=.088,cd=.135,ut=.72,te=.33,gr=.040,kas=1.3,kan=0,dis=.054,nd=18),
 orn=dict(mb=.50,agk=.004,io=.62,gaga=1,du=.80,hO=.43,hS=.23,wO=.185,wS=.075,cd=.110,ut=.50,te=.40,gr=.092,kas=.4,kan=0,dis=.028,nd=15),
 kmp=dict(mb=.46,agk=.004,io=.60,gaga=1,du=.80,hO=.37,hS=.235,wO=.150,wS=.085,cd=.120,ut=.60,te=.34,gr=.052,kas=.3,kan=0,dis=.024,nd=18),
 ste=dict(mb=.50,agk=.003,io=.58,gaga=1,du=.80,hO=.33,hS=.20,wO=.155,wS=.078,cd=.110,ut=.62,te=.38,gr=.048,kas=.4,kan=0,dis=.020,nd=18),
 zir=dict(mb=.50,agk=.004,io=.60,gaga=1,du=.80,hO=.43,hS=.30,wO=.245,wS=.145,cd=.130,ut=.74,te=.38,gr=.054,kas=.9,kan=0,dis=.022,nd=16),
 kus=dict(mb=.34,agk=.008,hO=.42,hS=.175,wO=.170,wS=.055,cd=.080,ut=.42,te=.37,gr=.105,kas=.2,kan=0,dis=.026,nd=10),
 yi=dict(mb=.40,hO=.66,hS=.43,wO=.290,wS=.150,cd=.140,ut=.66,te=.42,gr=.150,kas=.2,kan=0,dis=.050,nd=5),
 pis=dict(hO=.40,hS=.24,wO=.180,wS=.075,cd=.110,ut=.45,te=.40,gr=.088,kas=.3,kan=0,dis=.030,nd=14))
VAR=dict(tb=1,gk=1,gv=1,kuy=1,kuyk=1,boy=.45,ba=(28,60,58,30),bk=1,bkb=1,bku=1,bac=1,by=1,uy=.60,to=.265,kk=1,kr=1,el='ter',ay='ter',par=.21,egk=12,eg=0.,pul=.010,dort=0,kirik=1.,penc=1.,sb=0.,omz=1.,sirtk=0.,duz=0.,sut=0,yol=0,tuy=0,gog=1.,kar=1.,kav=0.,kkas=1.,bkas=1.)
def dino(p_):
    def g():
        p={**VAR,**p_};Kf={**KAFA[p['kf']],**p.get('kfo',{})};gv,gk,tb,kt=p['gv'],p['gk'],p['tb'],p['kuy'];eg=p['eg']
        # boyun yolu
        yb,zb=-.90*gv,1.005+eg*.95;ba=[math.radians(a) for a in p['ba']];Lb=p['boy'];N_=[];y,z=yb,zb
        for a in ba: y-=math.cos(a)*Lb/4;z+=math.sin(a)*Lb/4;N_.append((y,z))
        th=math.radians(p['egk']);uz=2.30*kt-y;H=((p['L']-p['kafa'])/(2.30*kt+.90*gv+Lb) if p['yol'] else (p['L']-p['kafa']*math.cos(th))/uz);Ls=p['kafa']/H
        kk_=p['kuyk'];yy=lambda v:v*gv if v<0 else v
        S=[(2.30*kt,.945,.006,.007,.007),(1.90*kt,.925,.017*kk_,.019*kk_,.019*kk_),(1.40*kt,.915,.036*kk_,.042*kk_,.044*kk_),(.95*kt,.925,.058*kk_,.070*kk_,.082*kk_),(.52*kt,.950,.086*gk,.105,.150*tb),(.20,.985,.116*gk,.150,.195*tb),(yy(-.06),1.0,.130*gk,.162,.205*tb),(yy(-.36),.995+eg*.3,.150*gk,.160*tb**.5,.245*tb),(yy(-.66),.985+eg*.68,.142*gk,.155*tb**.5,.262*tb),(yb,zb,.100*gk,.128*p['bkb'],.190*tb)]
        # aile profili: göğüs derinliği (gog), karın (kar), sırt kavisi (kav), kuyruk kökü kası (kkas)
        g_,kr_,kv_,km_=p['gog'],p['kar'],p['kav'],p['kkas'];F=[(1,1,0),(1,1,0),(1,1,0),((1+km_)/2,(1+km_)/2,-kv_*.1),(km_,km_,kv_*.15),((1+km_)/2,km_,kv_*.55),(1,.5+.5*kr_,kv_*.9),(kr_**.7,kr_,kv_),(g_**.5,g_,kv_*.55),(1,(1+g_)/2,0)]
        S=[(y_,z_+c,wx*a,ru,rd*b+c*.8) for (y_,z_,wx,ru,rd),(a,b,c) in zip(S,F)]
        if p.get('Sfn'): S=p['Sfn'](S)
        w0,w1=.072*p['bk']*p['bkb'],.050*p['bk']*p['bku'];wk=min(w1,Ls*Kf['wO']*.80) if Ls<.5 else w1
        for i,(a,b) in enumerate(N_): t=(i+1)/4;w=w0*(1-t)**1.0+wk*t;S.append((a,b,w,w*1.10*(1+.25*(1-t)),w*(1.15+.35*(1-t))))
        O=A(0,N_[-1][0],N_[-1][1]);f=A(0,-math.cos(th),-math.sin(th));u=A(0,-math.sin(th),math.cos(th));hO,hS,wO,wS,cd,ut,te=[Kf[k] for k in('hO','hS','wO','wS','cd','ut','te')]
        O=O-u*hO*.45*Ls-f*.05*Ls
        lp=lambda t,x,z:O+f*t*Ls+u*z*Ls+A(x*Ls,0,0)
        kare=Kf.get('kare',0.);mb=Kf.get('mb',.20)
        top=R3((-.05,hO*.74),(.08,hO*.90),(te-.08,hO*1.0),(te+.06,hO*.985),(.56,hO*.42+hS*.58),(.74,hS*.92),(.88,hS*(.52+.34*ut)),(.965,hS*ut*.66),(1.0,hS*ut*.34));gen=R3((-.05,wO*.70),(.08,wO*.93),(te-.05,wO),(te+.10,wO*.80),(.60,wO*.35+wS*.65),(.78,wS*.93),(.92,wS*(.78+.20*kare)),(.98,wS*(.52+.36*kare)),(1.0,wS*(.26+.40*kare)))
        kv=Kf.get('agk',.018);ag=lambda t:kv*np.sin(np.clip((np.asarray(t,float)-.15)/.85,0,1)*6.28)-.012*np.clip((.3-np.asarray(t,float))/.2,0,1);k=.45
        def ist(t,a,b,w,kes=.42): c=b+(a-b)*kes;q=lp(t,0,c);return (q[1],q[2],w*Ls,(a-c)*Ls,(c-b)*Ls)
        Tb=[-.05,.08,te-.06,te+.08,.60,.76,.90,.97,1.0];Bs=[ist(t,float(top(t)),float(ag(t))+.001-(.045 if t<.2 else 0),float(gen(t))) for t in Tb]
        ce=R3((-.02,cd*.55),(.14,cd*1.0),(.34,cd*.86),(.62,cd*.60),(.86,cd*.50),(.96,cd*.36),(.985,cd*.16));Tc=[-.02,.14,.34,.62,.86,.955,.985];Cs=[ist(t,float(ag(t))+.004+.012*max(0,1-abs(t-.30)/.16),float(ag(t))-float(ce(t)),float(gen(t))*(.93 if t>.3 else .98),.55) for t in Tc]
        sc=lambda L:[tuple(np.array(q)*H) for q in L];S,Bs,Cs=sc(S),sc(Bs),sc(Cs);Y=Can2();k=Y.kon;e=Y.eli;tr=[]
        Y.spi(S,[(0,'K6'),(1,'K5'),(2,'K4'),(3,'K3'),(4,'K2'),(4.9,'K1'),(5.6,'Kalca'),(6.7,'Bel'),(8.1,'Gogus'),(9.2,'Boyun1'),(10.8,'Boyun2'),(12.3,'Boyun3')],.02*H);Y.spi(Bs,[(0,'Bas')],.05*Ls*H);Y.spi(Cs,[(0,'Cene')],.010*Ls*H)
        tg=np.linspace(-.05,1.02,60);GY=np.array([lp(t,0,float(ag(t))) for t in tg])*H;cz=lambda yv:np.interp(-np.asarray(yv),-GY[:,1],GY[:,2])
        q=lambda t,x,z:lp(t,x,z)*H;LH=Ls*H;td=math.degrees(th)
        # boyun kökü: ense ve göğüs önü kası gövdeye eğimle karışır (sırtta kırık açı kalmaz)
        bs_=p['bkas'];n1,n2=S[10],S[11];yb_,zb_=yb*H,zb*H
        k(A(0,yb_/H+.34,zb+.052*tb)*H,np.array([0,n1[0],n1[1]+n1[3]*.22]),.050*tb*H,n1[2]*.90*bs_,'Gogus',.15*H);k(np.array([0,n1[0],n1[1]+n1[3]*.22]),np.array([0,n2[0],n2[1]+n2[3]*.08]),n1[2]*.90*bs_,n2[2]*.92,'Boyun1',.10*H)
        k(A(0,yb_/H+.10,zb-.085*tb)*H,np.array([0,n2[0],n2[1]-n2[4]*.14]),.085*tb*bs_*H,n2[2]*.88,'Gogus',.13*H)
        # boğaz, çene açısı, çiğneme kası
        bu_=A(*S[13][:5]);bh_=A(*S[12][:5]);ko_=min(1,1.15*LH/max(1e-6,math.hypot(bh_[0]-bu_[0],bh_[1]-bu_[1])));bh_=bu_+(bh_-bu_)*ko_   # uzun, kavisli boyunda boğaz kirişi boyundan ayrılmasın
        k(q(.20,0,-cd*.45),np.array([0,bh_[0],bh_[1]-bh_[4]*.06]),.070*LH*(wO/.15),bh_[2]*.58,'Boyun3',.06*LH);k(q(.02,wO*.62,.02),q(.16,wO*.74,-cd*.35),.050*LH,.045*LH,'Cene',.03*LH,True);e(q(.10,wO*.66,hO*.52),A(wO*.42,.10,hO*.34)*LH,'Bas',.05*LH,ayna=True);e(q(.22,wO*.80,.055),A(wO*.28,.11,.050)*LH,'Bas',.04*LH,ayna=True)
        # burun kemeri, gözyaşı çıkıntısı, göz önü çukuru, burun altı çentiği
        for s0,s1 in((te+.07,.62),(.62,.90)): k(q(s0,float(gen(s0))*.60,float(top(s0))*.90),q(s1,float(gen(s1))*.56,float(top(s1))*.88),.022*LH*(1 if s0<.5 else .8),.016*LH,'Bas',.022*LH,True)
        e(q(te+.22,float(gen(te+.22))*1.05,float(top(te+.22))*.46),A(wO*.24,.105,hO*.21)*LH,'Bas',.022*LH,ayna=True,op='-')
        if Kf['kan']: e(q(.835,float(gen(.835))*1.0,float(ag(.835))+.004),A(wS*.42,.030,.030*Kf['kan'])*LH,'Bas',.022*LH,ayna=True,op='-')
        gt=.92;e(q(gt,float(gen(gt))*.80,float(top(gt))*.62),A(.026,.034,.030)*LH*Kf.get('bd',1.),'Bas',.014*LH,ayna=True);e(q(gt+.004,float(gen(gt))*.98,float(top(gt))*.62),A(.022,.027,.0165)*LH*Kf.get('bd',1.),'Bas',.005*LH,ayna=True,op='-',rot=(td+18,0,0))
        # göz: çukur, kapaklar, kaş
        gr=Kf['gr'];gx=float(gen(te))*.985-gr*.52;gz=hO*.655;ge=q(te,gx,gz);yn=A(.93,-.33,.14);yn/=np.linalg.norm(yn);r_=gr*LH;e(ge-yn*r_*.1,A(1.25,1.35,1.30)*r_,'Bas',.03*LH,ayna=True);e(ge+yn*r_*.62,A(.80,1.02,.84)*r_,'Bas',.010*LH,ayna=True,op='-')
        yan=np.cross(yn,A(0,0,1));yan/=np.linalg.norm(yan);yuk=np.cross(yan,yn)
        for sg,(yk,rk) in((1,(.86,.25)),(-1,(.80,.20))):
            P_=[ge+(yan*math.cos(a)*1.10+yuk*sg*math.sin(a)*yk)*r_+yn*(.50+.20*math.sin(a))*r_ for a in np.linspace(.05,math.pi-.05,6)]
            for i in range(5): k(P_[i],P_[i+1],rk*r_,rk*r_,'Bas',.10*r_,True)
        ks=Kf['kas'];k(q(te+.13,gx+gr*.22,gz+gr*.90),q(te-.02,gx+gr*.38,gz+gr*1.26),.024*LH*(.6+ks*.6),.030*LH*(.6+ks*.6),'Bas',.024*LH,True);k(q(te-.02,gx+gr*.38,gz+gr*1.26),q(te-.17,gx+gr*.1,gz+gr*.95),.030*LH*(.6+ks*.6),.018*LH,'Bas',.03*LH,True)
        e(q(.055,float(gen(.055))*.99,hO*.38),A(.022,.021,.030)*LH,'Bas',.016*LH,ayna=True,op='-')
        # yanak: ağız köşesinin arkası çeneyle birlikte hareket eden etle kapalıdır (ağız göze dek yırtık durmasın)
        if mb>.21:
            za_=lambda t:float(ag(t))
            k(q(.15,float(gen(.15))*.74,za_(.15)-.030),q(mb-.015,float(gen(mb))*.80,za_(mb)-.016),.058*LH*(hO/.38)**.5,.046*LH*(hO/.38)**.5,'Cene',.018*LH,True)
            k(q(mb-.015,float(gen(mb))*.80,za_(mb)-.016),q(mb+.05,float(gen(mb+.05))*.80,za_(mb+.05)-.030),.046*LH*(hO/.38)**.5,.022*LH,'Cene',.014*LH,True)
        # ağız içi: damak kubbesi ve çene oluğu (ağız açılınca görünür)
        for t in np.linspace(mb+.07,.90,12): e(q(t,0,float(ag(t))+.004),A(float(gen(t))*.56,.050,.021*(1 if t<.8 else .7))*LH,'Bas',.006*LH,op='-',rot=(td,0,0));e(q(t,0,float(ag(t))-.012),A(float(gen(t))*.54,.050,.019*(1 if t<.8 else .6))*LH,'Cene',.006*LH,op='-',rot=(td,0,0))
        # kuşak, göğüs, kuyruk kası
        omy=-.83*gv;gz_=eg*.8;e(A(.096*gk*p['omz'],omy+.05,.95+gz_)*H,A(.046,.125,.125)*H*p['omz'],'Gogus',.05*H,ayna=True);k(A(.050*gk,.10,.90)*H,A(.030*gk,.70*kt,.895)*H,.092*gk*H,.040*gk*H,'K1',.05*H,True);e(A(0,yb-.02,.90+eg*.9)*H,A(.070*gk,.08,.10*tb)*H,'Gogus',.05*H);e(A(.072*gk,-.02*gv,1.055)*H,A(.040*gk,.20,.085)*H,'Kalca',.05*H,ayna=True)
        # arka bacak
        bk,by,uy,to=p['bac'],p['by'],p['uy'],p['to'];dk=p['dort'];hip=A(.100*gk,.0,.92);diz=A(.140*gk,-.245+.10*dk,uy);tp=A(.122*gk,.125-.05*dk,to);tar=A(.116*gk,(-.005 if not dk else .005),.055+.012*dk);du_=p['duz'];diz=diz*A(1-.10*du_,1-.62*du_,1);tp=tp*A(1-.06*du_,1-.66*du_,1);tar=tar*A(1-.06*du_,1,1)
        k((hip+A(-.02,.03,-.03))*H,(hip*.35+diz*.65+A(0,.02,0))*H,.132*bk*H,.088*bk*H,'SolUyluk',.05*H,True);k((hip*.35+diz*.65)*H,diz*H,.088*bk*H,.055*bk*H,'SolUyluk',.03*H,True);e((hip*.62+diz*.38+A(.012,.085,-.015))*H,A(.060*bk,.085*bk,.15)*H,'SolUyluk',.05*H,ayna=True,rot=(-22,0,0));e((diz+A(.004,-.022,.012))*H,A(.040,.040,.046)*bk*H,'SolBaldir',.02*H,ayna=True)
        m=diz*.72+tp*.28+A(0,.034,0);k((diz+A(0,.008,-.01))*H,m*H,.058*bk*H,.065*bk*H,'SolBaldir',.025*H,True);k(m*H,tp*H,.060*bk*H,.0265*by*H,'SolBaldir',.03*H,True);k((tp+A(0,.012,.004))*H,tar*H,.0285*by*H,.0270*by*H,'SolTarak',.016*H,True);k((m+A(0,.03,-.02))*H,(tp+A(0,.022,.01))*H,.028*bk*H,.012*by*H,'SolBaldir',.02*H,True)
        pr=p['par'];tz=tar*H
        AY=dict(ter=[(2,1.,.022,0),(25,.80,.021,.006),(-22,.82,.0195,-.006)],sau=[(3,1.,.0225,.000),(24,.88,.0225,.012),(-19,.83,.0205,-.012),(46,.62,.0215,.024)],dort=[(4,1.,.034,.0),(24,.95,.036,.016),(-16,.88,.032,-.016),(44,.80,.036,.030),(-36,.62,.026,-.030)])[p['ay']]
        for a,t,r,dx in AY: a=math.radians(a);parmak(Y,tr,tz+A(dx,0,-.008)*H,A(-math.sin(a)*1,-math.cos(a),0),pr*t*H,r*min(by,1.45)*H,.050*H*p['penc']*(1.15 if p['ay']!='ter' else 1)*(1.1 if r>.022 else 1),'SolAyak',.010*H)
        if p['ay']=='ter': b=tar+A(-.020,.022,.040);c=b+A(-.018,-.050,-.030);k(b*H,c*H,.0115*by*H,.009*by*H,'SolTarak',.006*H,True);k(c*H,(c+A(-.002,-.022,-.016))*H,.007*by*H,.001*H,'SolTarak',.002*H,True);tr.append(((c+A(-.001,-.012,-.008))*H,.013*H))
        if p['sut']: e(tz*A(1,1,0)+A(0,-.012,.052)*H,A(.066,.086,.062)*min(by,2.2)/1.9*H*p['sut'],'SolAyak',.03*H,ayna=True)
        # ön bacak
        kk,kr=p['kk'],p['kr']
        if dk: om=A(.112*gk,omy-.01,.80+gz_);di=A(.158*gk,omy+.10,.47+gz_*.4);bi=A(.148*gk,omy-.015,.105)
        else: om=A(.106*gk,omy-.01,.855+gz_);di=om+A(.024,.115,-.185)*kk;bi=di+A(-.006,-.135,-.085)*kk
        if p.get('katla'): di=om+A(.034,.150,-.030)*kk;bi=di+A(.012,-.150,-.058)*kk   # kuş gibi katlı kol
        k((om+A(-.02,.03,.03))*H,(om*.5+di*.5)*H,.052*kr*H,.042*kr*H,'SolPazu',.03*H,True);k((om*.5+di*.5)*H,di*H,.042*kr*H,.030*kr*H,'SolPazu',.02*H,True);k(di*H,(di*.65+bi*.35)*H,.031*kr*H,.032*kr*H,'SolOnkol',.016*H,True);k((di*.65+bi*.35)*H,bi*H,.032*kr*H,.0185*kr*H*(1.35 if dk else 1),'SolOnkol',.02*H,True)
        if dk:
            bh=bi*H
            if p['sut']: e(bh*A(1,1,0)+A(0,-.004,.056)*H,A(.050,.056,.064)*min(kr,2.3)/2*H*p['sut'],'SolEl',.03*H,ayna=True)
            for a,t,r in(((70,.62,.026),) if p['sut'] else ((6,1.,.026),(30,.95,.029),(-16,.88,.025),(-38,.66,.022),(56,.85,.032))): a=math.radians(a);parmak(Y,tr,bh*A(1,1,0)+A(math.sin(a)*-.010,-.012,.058)*H,A(-math.sin(a),-math.cos(a),0),.125*t*H,r*min(kr,1.5)*.72*H,(.055 if abs(a)>.9 else .030)*H,'SolEl',.012*H)
            if p['sut']>=1: k(bh*A(1,1,0)+A(-.030,-.026,.060)*H*min(kr,2.3)/2,bh*A(1,1,0)+A(-.058,-.086,.026)*H*min(kr,2.3)/2,.0165*kr*H*.7,.0030*H,'SolEl',.008*H,True);tr.append((bh*A(1,1,0)+A(-.050,-.066,.036)*H*min(kr,2.3)/2,.030*H))
            k(bh,bh*A(1,1,0)+A(0,-.008,.055)*H,.024*kr*H,.030*kr*H,'SolEl',.015*H,True)
        else:
            dd=A(-.04,.22,-.95) if p.get('katla') else A(-.10,-.80,-.60);dd/=np.linalg.norm(dd);sp=A(.05,.97,.22) if p.get('katla') else A(.05,.60,-.80);ic=A(-.25,.90,-.20) if p.get('katla') else A(-.25,.50,-.85);ic/=np.linalg.norm(ic);ep=.075*kk*p.get('els',1.);av=bi+dd*ep*.95;k(bi*H,av*H,.0175*kr*H,.0200*kr*H,'SolEl',.010*H,True);e((bi*.45+av*.55)*H,A(.014,.030,.030)*kr*H,'SolEl',.012*H,ayna=True)
            # (yayılma, boy, yarıçap, tırnak): sıra baş parmaktan dışa
            EL=dict(ter=[(-.42,.85,.0100,.040),(-.10,1.28,.0098,.042),(.20,1.10,.0088,.036),(.46,.42,.0062,.006)],her=[(-.42,1.05,.0112,.052),(-.10,1.62,.0112,.058),(.20,1.55,.0102,.054),(.44,.40,.0060,.004),(.60,.25,.0052,.003)],sau=[(-.52,.62,.0150,.066),(-.14,1.02,.0122,.038),(.16,.98,.0112,.032),(.42,.66,.0088,.008),(.62,.48,.0078,.006)])[p['el']]
            for s_,l,r,pn in EL: b0=av+sp*s_*.050*kr;d_=dd+sp*s_*(.62 if s_>-.5 else .95)+(A(-.35,0,0) if s_<-.5 else 0);el_par(Y,tr,b0*H,d_,l*.082*kk*H,r*kr*H,pn*p['penc']*H,ic,.004*H)
        if p.get('ek'): p['ek'](Y,H,q,LH,dict(top=top,gen=gen,S=S,te=te,hO=hO,hS=hS,Ls=Ls))
        # alt çene menteşe çevresinde açılır; pişince kapatılır
        TH=math.radians(20);Mh=q(.10,0,-.02)
        def don_(P,a):
            P=np.array(P,float);y_,z_=P[...,1]-Mh[1],P[...,2]-Mh[2];c_,s_=np.cos(a),np.sin(a);R=P.copy();R[...,1]=Mh[1]+y_*c_-z_*s_;R[...,2]=Mh[2]+y_*s_+z_*c_;return R
        L2=[]
        for e_ in Y.L:
            if e_[5]!='Cene': L2.append(e_);continue
            e_=list(e_)
            if e_[0]=='spi': Z=e_[1].copy();G_=don_(np.c_[Z[:,5],Z[:,0],Z[:,1]],TH);Z[:,0],Z[:,1]=G_[:,1],G_[:,2];e_[1]=Z
            elif e_[0]=='kon': e_[1]=don_(e_[1],TH);e_[2]=don_(e_[2],TH)
            else: e_[1]=don_(e_[1],TH);r0=e_[3] or (0,0,0);e_[3]=(r0[0]+math.degrees(TH),r0[1],r0[2])
            L2.append(tuple(e_))
        Y.L=L2
        bi_=don_(np.c_[0*GY[:,1],GY[:,1],GY[:,2]],TH*.5);zm=lambda yv:np.interp(-np.asarray(yv),-bi_[:,1],bi_[:,2])
        yA=q(.17,0,0)[1]
        def alt_(V): return yum(yA,yA-.10*LH,V[:,1])*(V[:,2]<zm(V[:,1]))*(np.abs(V[:,0])<wO*1.35*LH)
        def kapa(V): u_=alt_(V);return don_(V,-TH*u_)
        if p['sirtk']:   # yüksek sırt dikenleri (Lessemsaurus)
            for t in np.linspace(-.92*gv,1.15,110): zz=np.interp(t,[yb,-.36*gv,-.06,.2,.52,.95,1.3],[zb+.11,1.13,1.14,1.115,1.035,.985,.95]);yk_=p['sirtk']*math.sin(math.pi*np.clip((t+.92*gv)/(1.15+.92*gv),0,1))**1.3;sa_=math.sin(math.pi*np.clip((t+.92*gv)/(1.15+.92*gv),0,1))**1.3;k(A(0,t,zz-.045-.10*sa_)*H,A(0,t+.01,zz-.040+yk_)*H,(.012+.10*sa_)*H,(.012+.026*sa_)*H,'Gogus' if t<-.6*gv else 'Bel' if t<-.1 else 'Kalca' if t<.25 else 'K1' if t<.52 else 'K2' if t<.95 else 'K3',(.03+.07*sa_)*H)
        n=len(S)-1;o_=lambda i:orta(S,i);N=dict(hip=hip*H,diz=diz*H,top=tp*H,tar=tar*H,om=om*H,di=di*H,bi=bi*H)
        K=[('Kalca',None,o_(6),o_(7)),('Bel','Kalca',o_(6.7),o_(8)),('Gogus','Bel',o_(8.1),o_(9.2)),('Boyun1','Gogus',o_(9.2),o_(10.8)),('Boyun2','Boyun1',o_(10.8),o_(12.3)),('Boyun3','Boyun2',o_(12.3),o_(n)),('Bas','Boyun3',o_(n),A(0,Bs[-1][0],Bs[-1][1])),('Cene','Bas',q(.06,0,-.01),A(0,Cs[-1][0],Cs[-1][1]))];u_='Kalca'
        for n_,i,j in(('K1',5.5,4.5),('K2',4.5,3.5),('K3',3.5,2.5),('K4',2.5,1.5),('K5',1.5,.8),('K6',.8,0)): K.append((n_,u_,o_(i),o_(j)));u_=n_
        for t,mm in(('Sol',A(1,1,1)),('Sag',A(-1,1,1))): K+=[(t+'Uyluk','Kalca',N['hip']*mm,N['diz']*mm),(t+'Baldir',t+'Uyluk',N['diz']*mm,N['top']*mm),(t+'Tarak',t+'Baldir',N['top']*mm,N['tar']*mm),(t+'Ayak',t+'Tarak',N['tar']*mm,(N['tar']+A(0,-.2*H,0))*mm),(t+'Pazu','Gogus',N['om']*mm,N['di']*mm),(t+'Onkol',t+'Pazu',N['di']*mm,N['bi']*mm),(t+'El',t+'Onkol',N['bi']*mm,(N['bi']+A(0,-.05*H,-.05*H))*mm)]
        # boyun altı kası da gövde rengi bölgesine girer (yoksa bacak sanılıp koyulaşır)
        ga_,gb_=(yb_+.10*H,(zb-.085*tb*(1+bs_))*H),(n2[0],n2[1]-n2[4]*.14-n2[2]*.88);alt_z=lambda s:min(s[1]-s[4],(np.interp(-s[0],[-ga_[0],-gb_[0]],[ga_[1],gb_[1]])-.045*H) if gb_[0]-.02*H<=s[0]<=ga_[0]+.06*H else 9)
        Sa=np.array(sorted([(s[0],alt_z(s),s[1]+s[3]) for s in S]+[(Bs[3][0],Cs[2][1]-Cs[2][4],Bs[3][1]+Bs[3][3]),(Bs[-1][0],Cs[-2][1]-Cs[-2][4],Bs[-2][1]+Bs[-2][3])]));zu=lambda v:(np.interp(v,Sa[:,0],Sa[:,1]),np.interp(v,Sa[:,0],Sa[:,2])+.001)
        def ufn(P,u):   # dik boyunda açık karın rengi boynun önünü izler: u, boyun ekseninin kendi düzleminde ölçülür
            D_=[S[i] for i in(9,10,11,12,13)];bu=np.full(len(P),1e9);uu=u.copy()
            for a_,b_ in zip(D_[:-1],D_[1:]):
                a2,b2=A(a_[0],a_[1]),A(b_[0],b_[1]);t_=b2-a2;L_=np.linalg.norm(t_)+1e-9;t_=t_/L_;n_=A(t_[1],-t_[0]);n_=n_*(1 if n_[1]>0 else -1);w_=P[:,1:3]-a2;v_=np.clip(w_@t_/L_,0,1);d_=w_-np.outer(v_*L_,t_);s_=d_@n_;r1=a_[3]+(b_[3]-a_[3])*v_;r2=a_[4]+(b_[4]-a_[4])*v_;dd_=np.linalg.norm(d_,axis=1);j=dd_<bu;bu=np.where(j,dd_,bu);uu=np.where(j,np.where(s_>0,.5+.5*s_/r1,.5+.5*s_/r2),uu)
            m=yum(yb_-.04*H,yb_-.22*H,P[:,1])*yum(S[13][0]-.10*LH,S[13][0]+.10*LH,P[:,1]);return u*(1-m)+np.clip(uu,0,1)*m
        r=boyama(p['renk'],H);r['bck']=p.get('bck',1.);bw_=n1[2]*max(bs_,1)*.95;r.update(boyun=lambda y,z,ax:np.maximum(yum(yb_+.07*H,yb_+.01*H,y)*yum(.60*H,.68*H,z)*yum(bw_+.030*H,bw_+.010*H,ax),yum(yb_-.06*H,yb_-.16*H,y)*yum(.66*H,.74*H,z)),S=H,zo=zu,ufn=ufn if p['boy']>1.0 else None,tir=tr,pul=p['pul']*H,pk=.26,pc=.12);ek0=r.get('ek');y0b=q(.17,0,0)[1]
        def ek(P,N1,c,qq,l,l2):
            x,yv,z=P.T;ax=np.abs(x);a=(np.abs(z-cz(yv))<.0085*LH)&(yv<y0b)&(-((P-O*H)@f)*-1/LH>mb+.005)&(ax<wO*1.05*LH)&(np.abs(N1[:,2])>.45);qq['c']=np.where(a[:,None],A(.085,.026,.024),qq['c']);tt=-((P-O*H)@f)*-1/LH;ici=(np.abs(z-cz(yv))<.040*LH)&(ax<np.interp(tt,tg,[float(gen(v)) for v in tg])*.66*LH)&(tt>mb)&(tt<.935);etc=kar(A(.30,.095,.080)*np.ones((len(x),1)),A(.13,.035,.032),yum(.55,.22,tt))*(.75+.5*gur(P,40/LH,3,9))[:,None];qq['c']=np.where(ici[:,None],etc,qq['c']);qq['r']=np.where(ici,.32,qq['r']);qq['h']=np.where(ici,(np.sin(tt*260)*.5)*.0025*LH,qq['h']);d=np.linalg.norm(np.c_[ax,yv,z]-ge,axis=1)/r_;m_=yum(1.50,1.12,d);qq['c']=kar(qq['c'],A(.020,.016,.013),m_*.85)
            ba_=yum(q(.12,0,0)[1]+.02*H,q(.30,0,0)[1],yv);qq['h']=qq['h']*(1-.45*ba_)   # başta pullar küçülür
            t_=np.clip((z-.02*H)/(.24*H),0,1);on=np.clip(-N1[:,1]*1.3+.2,0,1)*yum(.055*H,.075*H,ax)*yum(.30*H,.24*H,z)*(yv>-.45*H*gv);bnt=np.abs(np.sin(z/H*190+ax/H*25));qq['h']+=on*(np.clip(bnt*2.2,0,1)-.5)*.0042*H*(1-m_);qq['c']=qq['c']*(1-.16*on*(bnt<.35))[:,None]
            kv_=np.sin(yv/H*95+np.sin(z/H*22)*1.6+gur(P,6/H,2,4)*5)*yum(yb*H+.06*H,yb*H-.05*H,yv)*(1-ba_)*yum(.0,.12*H,np.abs(yv-yb*H));qq['h']+=kv_*.0022*H
            if Kf.get('gaga'): gb_=yum(.845,.885,tt+(gur(P,22/LH,3,13)-.5)*.05)*(yv<y0b)*(1-ici);qq['c']=kar(qq['c'],A(.085,.066,.046)*(.7+.6*gur(P,(14/LH,60/LH,60/LH),3,14))[:,None],gb_);qq['h']=qq['h']*(1-gb_);qq['r']=qq['r']*(1-gb_)+.36*gb_
            if p['tuy']:   # tüy: gövde boyunca uzanan ince teller (pul yerine)
                ty=p['tuy']*(1-.75*yum(te+.05,te+.35,tt)*(yv<y0b))*yum(.10*H,.26*H,z);t1=gur(P,(95/H,15/H,70/H),3,21);t2=gur(P,(230/H,34/H,170/H),2,22);qq['h']=qq['h']*(1-ty)+ty*((t1-.5)*.016+(t2-.5)*.008)*H;qq['c']=qq['c']*(1+ty*((t1-.5)*.85+(t2-.5)*.55))[:,None];qq['r']=qq['r']*(1-ty)+.86*ty
            if p.get('boya_ek'): qq=p['boya_ek'](P,N1,qq,H,dict(ax=ax,l=l,l2=l2,S=Sa,q=q,LH=LH,tt=tt))
            return ek0(P,N1,qq['c'],qq,l,l2) if ek0 else qq
        r['ek']=ek;kb=p.get('kabur',1.)
        def puruz(P):
            x,yv,z=P.T;a=yum(-.80*gv*H,-.66*gv*H,yv)*yum(-.02*H,-.16*gv*H,yv)*yum(.045*H,.095*gk*H,np.abs(x))*yum(.74*H,.84*H,z)*yum(1.10*H,1.03*H,z);return -a*np.clip(np.sin((yv+.35*(z-H))/H*62/gv),-.2,1)*.0034*H*kb+(gur(P,7/H,3,5)-.5)*.0042*H+(p['puruz_ek'](P,H) if p.get('puruz_ek') else 0)
        ds=Kf['dis']*LH;dl=[];nd=Kf['nd'];di_=lambda t,x,dz:tuple(q(t,float(gen(t))*x,float(ag(t))+dz));ust=Kf.get('bes',0)
        io=Kf.get('io',.84 if ds<.045*LH else 1.);dt_=max(Kf.get('dt',.36),mb+.07);dl=[(di_(dt_,.70*io,0),di_(Kf.get('du',.94),.52*io,0),nd,ds,'Bas',-1),(di_(dt_+.02,.60*io,0),di_(Kf.get('du',.94)+.015,.44*io,0),nd,ds*.78,'Cene',1)]
        if Kf.get('kopek'): dl+=[(di_(.795,.66,0),di_(.805,.66,0),1,.150*LH,'Cene',1),(di_(.845,.66,0),di_(.855,.66,0),1,.110*LH,'Bas',-1)]   # Heterodontosaurus köpek dişleri
        mx=max(gk,1)*.19+(.04 if dk else .0);zt=max(S[-1][1]+S[-1][3],(q(te,0,hO)[2]),1.18*H+p['sirtk']*H)+.05*H;yk=q(.45,0,hO*.35);bitis=q(1.03,0,0)[1]
        o=dict(K=K,Y=Y,lo=(-(mx+.05)*H,bitis-.03*H,-.012*H),hi=((mx+.05)*H,2.33*kt*H,zt+p.get('ust',0)*H),h=p.get('h',.0062)*H,hb=LH/95,yb=S[12][0],renk=(lambda bf:lambda P,N1,qq:bf(kapa(P),N1,qq))(boya(r)),kapa=kapa,alt=alt_,goz=(tuple(ge),r_,tuple(yn),p.get('iris',(.45,.22,.04)))+((1,) if p.get('dik',1) else ()),dis=dl,agiz=(y0b,cz,wO*.98*LH),yakin=((.02*H,yk[1],yk[2]),.95*LH),tau=.020*H,puruz=puruz,H=H,Ls=LH)
        if p.get('dis0'): o['dis']=[]
        def dil():
            L=[];T=np.linspace(.26,.80,9);G=np.array([[q(t,sx*float(gen(t))*.40*math.sin(math.pi*min(1,(t-.20)/.64+.02))**.5,float(ag(t))-.016-.008*abs(sx)+.006*math.sin(math.pi*(t-.26)/.54)) for sx in(-1,-.5,0,.5,1)] for t in T]);v=np.r_[G.reshape(-1,3),G.reshape(-1,3)-A(0,0,.008*LH)];n=len(T)*5;F=[]
            for i in range(len(T)-1):
                for j in range(4): a=i*5+j;F+=[(a,a+1,a+6,a+5),(n+a,n+a+5,n+a+6,n+a+1)]
            m=mesh(v,np.array(F),'dil');_bom(m,'dil');return [(m,'Cene')]
        o['dil']=(lambda:dil()+p['ekler'](dict(H=H,N=N,S=S,q=q,LH=LH,gk=gk))) if p.get('ekler') else dil
        o['ucg']=p.get('ucg')
        return o
    return g
def egri_ag(Y,lo,hi,h,d,sm):
    """alçak ağ: ızgara başa doğru sıkışır (tek parça, dikişsiz). v,u,w → y=f(v), x=u·s, z=zc+w·s"""
    yb=d['yb'];L=d['Ls'];ys=np.linspace(lo[1],hi[1],4000);sf=lambda y:1-(1-sm)*yum(yb+.10*d['H'],yb-.10*d['H'],y);dv=np.cumsum(np.r_[0,np.diff(ys)/sf((ys[1:]+ys[:-1])/2)]);zk=np.array([(k[2][1],k[2][2]) for k in d['K'] if k[0] in('Gogus','Boyun1','Boyun2','Boyun3','Bas')]+[(d['yakin'][0][1],d['yakin'][0][2])]);zk=zk[np.argsort(zk[:,0])];zc=lambda y:np.interp(y,zk[:,0],zk[:,1])
    def ac(Q): y=np.interp(Q[:,1],dv,ys);s=sf(y);return np.c_[Q[:,0]*s,y,zc(y)+Q[:,2]*s]
    z0=zk[0,1];zg=zc(ys);s_=sf(ys);wl=((lo[2]-zg)/s_)[s_>.9].min();wh=((hi[2]-zg)/s_).max();wl=min(wl,-(L*1.1+.3*d['H'])/sm*.6);xw=hi[0]
    class T_:
        pass
    t=Can2();t.L=[];f=lambda Q:Y(ac(Q));A_=type('Z',(Can2,),{'__call__':lambda s,Q:f(Q)})();v,ff=A_.ag(A(-xw,0,wl),A(xw,dv[-1],wh),h);return ac(v),ff
# ---- renk: sırt, yan, karın, desen koyusu, vurgu + desen adı
def boyama(R,H):
    s,y,k,d,v,ad=R[:6];h=1/H;se=lambda f,a,b,ke,u0=.38:(lambda P,N,l,l2,u:(yum(a,b,np.sin(P[:,1]*f*h+(l-.5)*5+np.abs(P[:,0])*f*h*.5)*.5+.5)*yum(u0,u0+.24,u)*ke));be=lambda f,a,b,ke,u0=.3:(lambda P,N,l,l2,u:yum(a,b,gur(P,f*h,3,15))*yum(u0,u0+.25,u)*ke)
    ku=lambda f,ke:(lambda P,N,l,l2,u:yum(.35*H,1.0*H,P[:,1])*yum(.45,.62,np.sin(P[:,1]*f*h+(l-.5)*2)*.5+.5)*ke)   # kuyruk halkaları
    yo=lambda a,b,ke:(lambda P,N,l,l2,u:yum(a,a+.08,u+(l2-.5)*.1)*yum(b+.08,b,u+(l2-.5)*.1)*ke)   # yan şerit
    D=dict(serit=[(se(24,.50,.76,.80),d),(be(40,.62,.70,.5),d)],benek=[(be(13,.55,.64,.80),d),(be(36,.62,.69,.55),v)],halka=[(ku(17,.85),d),(yo(.60,.74,.7),v),(be(22,.58,.66,.5),d)],yanserit=[(yo(.52,.66,.85),v),(yo(.70,.90,.6),d),(be(30,.60,.68,.45),d)],bulut=[(be(6.5,.48,.66,.60,.15),d),(be(26,.60,.69,.45),d)],ag=[(be(18,.50,.55,.55),d),(be(18,.44,.49,-0.),d),(se(38,.62,.82,.5),v)],dal=[(se(11,.44,.70,.70,.28),d),(be(50,.60,.70,.4),v)])[ad]
    return dict(sirt=s,yan=y,karin=k,desen=[((lambda f,c:lambda P,N,l,l2,u:(f(P,N,l,l2,u),c))(f,c)) for f,c in D],kb=R[6] if len(R)>6 else 1.)
def yap2(ad,g,ucg=11000,doku=2048):
    """can.yap ile aynı akış; baş ayrı ve ince pişer, başta ve ayakta üçgen sık"""
    yeni();d=g();ucg=d.get('ucg') or ucg;Y=d['Y'];I=Iskelet(d['K']);HZ=os.environ.get('HIZLI');lo_,hi_=A(*d['lo']),A(*d['hi']);h=d['h']*(1.5 if HZ else 1);hb=d['hb']*(1.5 if HZ else 1);H=d['H']
    lb=lo_.copy();lb[1]=d['yb']-.02*H;v,f=Y.ag(lb,hi_,h,d['puruz']);g1=mesh(v,f,'hi');hb_=hi_.copy();hb_[1]=d['yb']+.02*H;zb=d['K'][5][2][2];bl=lo_.copy();bl[2]=max(0,min(zb,d['yakin'][0][2])-d['Ls']*.9-.15*H);bx=max(d['Ls']*.30,.12*H);bl[0]=-bx;hb_[0]=bx;v2,f2=Y.ag(bl,hb_,hb,lambda P:(gur(P,26/d['Ls'],3,5)-.5)*.006*d['Ls']);g2=mesh(v2,f2,'hi2')
    hl=h*1.25;v0,f0=egri_ag(Y,lo_,hi_,hl,d,min(1,hb*1.45/hl));v0[:,2]=np.maximum(v0[:,2],0.);dn=mesh(v0,f0,'on');ax=np.abs(v0[:,0]);w=np.ones(len(v0));w=np.where(v0[:,1]<d['yb'],.30,w);w=np.where((v0[:,2]<.12*H),.55,w);lo=azalt2(dn,ucg,w);_sil(dn);lo.name=ad;nb=sum(1 for p in lo.data.vertices if p.co.y<d['yb']);print(ad,'H %.2f'%H,'yüksek',len(f)+len(f2),'düşük',len(lo.data.polygons),'baş köşe',nb,flush=True)
    M('deri','deri',(.3,.25,.2),pur=.7,kir=.15,esk=0,fn=lambda P,N,q:d['renk'](P,N,q));_bom(lo,'deri')
    def gz(P,N,q):
        k=d['goz'];sg=np.sign(P[:,0]);p0,r0,yn=A(*k[0]),k[1],A(*k[2]);e=P-p0*np.stack([sg,sg*0+1,sg*0+1],1);e/=np.linalg.norm(e,axis=1,keepdims=True)+1e-9;n_=np.stack([yn[0]*sg,yn[1]+0*sg,yn[2]+0*sg],1);r=np.arccos(np.clip((e*n_).sum(1),-1,1));ir=A(*k[3]);c=kar(ir*np.ones((len(r),1)),ir*.35,yum(.35,.95,r))*(.7+.6*gur(P/r0,(18,18,18),2,3))[:,None];c=np.where((r>1.0)[:,None],A(.05,.04,.035),c)
        pu=np.abs((e*np.stack([-n_[:,1],n_[:,0],0*sg],1)).sum(1))/(.17 if len(k)>4 else .40);pv=np.abs(e[:,2]-n_[:,2])/(.60 if len(k)>4 else .40);c=np.where((pu**2+pv**2<1)[:,None],A(.004,.004,.004),c);q['c']=c;q['r']=.05+0*r;return q
    M('goz','ekran',(.2,.1,.02),pur=.05,fn=gz);M('dis','plastik',(.60,.54,.40),pur=.3);M('dil','deri',(.30,.10,.09),pur=.4,kir=.1,esk=0)
    ob=[lo];kem={};E=[];gl=[kure(d['goz'][1],tuple(A(*d['goz'][0])*A(s,1,1)),'goz',14) for s in(1,-1)];o=birles(gl,'gozler');kem['gozler']='Bas';E.append(o);R=np.random.default_rng(5)
    for w_,(a,b,n,boy,km,yn) in enumerate(d['dis']):
        L=[]
        for s in(1,-1):
            for i in range(n):
                t=(i+.5)/n;p=(A(*a)*(1-t)+A(*b)*t)*A(s,1,1);z=cz_=d['agiz'][1](p[1]);l=boy*(.62+.45*R.random())*(1-.35*abs(t-.6));p[2]=z-yn*l*.42;L.append(sil(l*.17,l,tuple(p+A(0,0,yn*l*.5)),'dis',5,r2=l*.02,rot=(180 if yn<0 else 0,0,0)))
        o=birles(L,f'dis{w_}');kem[o.name]=km;E.append(o)
    for x,k_ in (d['dil']() if 'dil' in d else []): E.append(x);kem[x.name]=k_
    pisir(ad,ad,[lo],doku if not HZ else 1024,0,hi=[g1,g2],cage=h*2.0,pay=.003);pisir(ad,'ek',E,512,0,pay=.01);_sil(g1);_sil(g2);KM_=I.ad
    def Wf(o,V):
        m=kem.get(o.name)
        if m: W=np.zeros((len(V),len(KM_)));W[:,I.ix[m]]=1;return W
        if 'W' in d: return d['W'][d['agac'].query(V)[1]]
        W=Y.agirlik(V,KM_,d['tau']);u=d['alt'](V);j=V[:,1]<d['agiz'][0];c_=I.ix['Cene'];W[:,c_]=np.where(j|(V[:,1]<d['yb']),0,W[:,c_]);W/=W.sum(1,keepdims=True)+1e-12;bo=W.sum(1)<.5;W[bo]=0;W[bo,I.ix['Bas']]=1;W*=(1-u)[:,None];W[:,c_]+=u;return W
    V0=yuzeyden_v(lo);d['W']=Wf(lo,V0);from scipy.spatial import cKDTree;Vk=d['kapa'](V0).astype(np.float32);d['agac']=cKDTree(Vk);lo.data.vertices.foreach_set('co',Vk.ravel());lo.data.update();ob+=E;n=len(KM_);D=np.tile(np.eye(3),(2,n,1,1));Hk=np.tile(I.J[0],(2,1));yaz(f'/root/tri/can/{ad}.glb',ob,I,Wf,{'dur':(D,Hk)})
    json.dump(dict(H=H,goz=list(d['goz'][0]),boy=float(v[:,1].max()-v2[:,1].min()),yuk=float(max(v[:,2].max(),v2[:,2].max())),gen=float(v[:,0].max()-v[:,0].min())),open(f'/root/tri/can/{ad}.json','w'))
    dunya(1.);ur.studyo();L=[]
    for g_,hd,r in [((78,5),None,None),((28,16),None,None),((62,6),tuple(d['yakin'][0]),d['yakin'][1])]:
        kamera(g_,30,ob) if hd is None else kamera(g_,30,ob,hedef=hd,boy=r);y=f'/root/fab/tmp/_c{ad}.jpg';ciz(y,760,430,10);L.append(cv2.imread(y))
    cv2.imwrite(f'/root/tri/w/can_{ad}.jpg',np.vstack(L),[1,88]);print(ad,'bitti',flush=True)
