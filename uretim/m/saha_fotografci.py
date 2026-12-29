import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from poz import *
s=Kisi('saha_fotografci',1.77,'male',yas=42,kas=.50,kilo=.58,boy=.5,ek={'head/head-round':.2})
def cb(P,N,q):
    V=np.stack([P[:,0],P[:,2],-P[:,1]],1);t,k=s.kolT(P);on=N[:,1]<-.15;q=fermuar(q,P[:,0],on,P[:,2],.005,(.05,.05,.05));q['h']=cizgi(cizgi(q['h'],t-.40,m=k),s.yk(V)-.02);return q
def yb(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.15;q=fermuar(q,x,on,z,.005,(.05,.05,.05))
    for sx in(-1,1): q=cep(q,x*sx-.095,z-s.omuz[1]+.35,.058,.070,on,.030)
    q['h']=cizgi(cizgi(q['h'],s.ag('yelek_','etek',P)-.018),s.ag('yelek_','kol',P)-.014);return q
M('ceket','kumas',(.030,.034,.042),ip=1300,kivrim=.008,fn=cb,kir=.08);M('yelek','kumas',(.30,.34,.10),ip=1100,kivrim=.005,fn=yb,kir=.08);M('alt','kumas',(.050,.055,.070),ip=1000,kivrim=.008,kir=.12);M('ayk','deri',(.05,.048,.045),pur=.55,fn=s.ayk_boya('bag',g=(.06,.05,.04),tb=(.03,.03,.03),bagr=(.12,.12,.12)))
s.ayakkabi('spor','ayk',600);s.alt('pant','alt',paca=s.bilek+.004,bol=(.014,.032),us=.55,hedef=950,kare=34);s.ust('ceket_','ceket',kol=.52,yaka=.016,etek_=.10,hedef=1400,bol=(.020,.030),katman=.002);s.ust('yelek_','yelek',kol=-.004,yaka=-.012,egim=.75,etek_=.06,hedef=850,bol=(.020,.028),katman=.020)
s.yakacik('ceket_','ceket',dik=.030,kat=.0,ac=.012) if 0 else None

cj=next(o for o in s.lo if o.name.startswith('ceket_'));co=np.zeros(len(cj.data.vertices)*3);cj.data.vertices.foreach_get('co',co);co=co.reshape(-1,3);nr=np.zeros_like(co).ravel();cj.data.vertices.foreach_get('normal',nr);nr=nr.reshape(-1,3);w=yum(s.omuz[0]*1.06,s.omuz[0]*.86,np.abs(co[:,0]))*yum(s.omuz[1]+.05,s.omuz[1]-.02,co[:,2]);co-=nr*(w*.016)[:,None];cj.data.vertices.foreach_set('co',co.ravel());cj.data.update()
H0=bA(s.E['Head']);L0=np.linalg.norm(np.array(s.E['Head'])-s.E['Hips']);RG=np.array(s.goz(),float)-H0
s.bitir_kisi('skin_middleage_caucasian_male.jpg',12000,sac='short02',sacrenk=(.06,.042,.028),sachedef=600,sakal=sakalci(s,.5,(56,48,48),.05),tenhedef=3300,koru=.55,yuzyakin=False)
ob=s.parca;G0=bA(s.E['Head'])+RG*np.linalg.norm(np.array(s.E['Head'])-s.E['Hips'])/L0;print('G0',G0)
# ---- oturuş
p=Poz(s);LR=(('Left',1),('Right',-1));a,b=kutu(ob);yuk=.36
hp=p.bas('Hips');p.pb('Hips').matrix=p.arm.matrix_world.inverted()@Mt.Translation((0,.02,yuk+.095-hp[2]))@p.arm.matrix_world@p.pb('Hips').matrix;p.g()
E_=lambda n,*k:p.e(n,*k)
E_('Hips',-6);E_('Spine',20);E_('Spine1',12);E_('Spine2',6);E_('Neck',-14);E_('Head',-14)
for t,m in LR:
    an=p.bas(t+'Foot');F0=bA(s.E[t+'Foot']);D0=bA(s.E[t+'ToeBase'])-F0;hz=float(np.hypot(D0[0],D0[1]));p.ik(t+'UpLeg',t+'Leg',t+'Foot',(m*.225,-.40+(m<0)*-.05,float(F0[2])),(m*.55,-1,.9));p.yon(t+'Foot',t+'ToeBase',(m*hz*.53,-hz*.85,float(D0[2])))
# göz ve makine
import itertools
goz=[p.nokta('Head',G0*A_) for A_ in(np.array([1,1,1]),np.array([-1,1,1]))];gs=goz[1] if goz[1][0]<goz[0][0] else goz[0]   # sağ göz (−x)
print('göz',goz);yn=np.array([0,-1,-.03]);yn/=np.linalg.norm(yn);C=gs+yn*.075
M('govde_k','plastik',(.022,.022,.024),pur=.55,kir=.1);M('mercek','boya',(.055,.057,.062),pur=.38,kir=.12);M('lastik_','kaucuk',(.02,.02,.021));M('camm','ekran',(.03,.02,.05),pur=.04);M('metal','metal',(.45,.46,.47),pur=.35);M('karbon','plastik',(.03,.03,.034),pur=.35);M('bez','kumas',(.035,.05,.09),ip=700);M('kirm','plastik',(.20,.21,.22),pur=.4)
K=[]
def ek_(o): K.append(o);return o
# makine: yerel eksen −y ileri; merkez = vizör
def cam():
    L=[kut((.142,.060,.100),(0,-.040,-.045),'govde_k',.012,seg=2),kut((.142,.052,.058),(0,-.040,-.120),'govde_k',.010,seg=2),kut((.060,.062,.040),(0,-.040,.018),'govde_k',.012,seg=2),kut((.040,.022,.030),(0,.0,0),'lastik_',.006),kut((.045,.045,.150),(-.062,-.058,-.075),'lastik_',.014,seg=2),sil(.011,.012,(-.052,-.050,.012),'metal',10),sil(.013,.012,(.050,-.045,.010),'govde_k',12),kut((.075,.004,.050),(0,-.008,-.050),'camm',.003)]
    pr=[(.034,-.068),(.036,-.085),(.042,-.095),(.044,-.150),(.046,-.152),(.046,-.200),(.050,-.215),(.054,-.290),(.0565,-.292),(.0565,-.345),(.060,-.360),(.067,-.420)];L.append(torna([(r,-y) for r,y in pr],'mercek',18,(0,0,-.045),(90,0,0),alt=False,ust=False));L.append(torna([(.069,.420),(.074,.426),(.077,.545),(.074,.545),(.070,.428)],'govde_k',18,(0,0,-.045),(90,0,0),alt=False,ust=False));L.append(sil(.066,.006,(0,-.424,-.045),'camm',18,'y'))
    for y0,y1,r in((-.100,-.146,.0455),(-.225,-.285,.0555),(-.300,-.340,.0580)): L.append(torna([(r,-y0),(r+.0015,-y0+.002),(r+.0015,-y1-.002),(r,-y1)],'lastik_',18,(0,0,-.045),(90,0,0),alt=False,ust=False))
    L+=[torna([(.0475,.165),(.0500,.167),(.0500,.185),(.0475,.187)],'metal',24,(0,0,-.045),(90,0,0),alt=False,ust=False),kut((.024,.075,.012),(0,-.180,-.112),'metal',.003),kut((.020,.022,.030),(0,-.176,-.098),'metal',.004),torna([(.068,.417),(.0695,.418),(.0695,.421),(.068,.422)],'kirm',18,(0,0,-.045),(90,0,0),alt=False,ust=False)]
    return L
eg=math.degrees(math.asin(-yn[2]));cm=birles(cam());koy(cm,(0,0,0),(eg,0,0));koy(cm,tuple(C+[0,.030,0]));K.append(cm);cz=lambda q:np.array(C+[0,.030,0])+Ro.from_euler('x',eg,degrees=True).as_matrix()@np.array(q)
ay=cz((0,-.180,-.118));K+=[sil(.021,.030,tuple(ay+[0,0,-.015]),'metal',14),boru([ay+[0,0,-.03],ay+[0,-.012,-.30]],.0155,'karbon',12),torna([(.0165,-.02),(.020,-.015),(.020,.015),(.0165,.02)],'lastik_',12,tuple(ay+[0,-.012,-.30]),alt=False,ust=False),boru([ay+[0,-.012,-.30],np.array([ay[0],ay[1]-.025,.35])],.0130,'karbon',12),torna([(.014,-.02),(.018,-.015),(.018,.015),(.014,.02)],'lastik_',12,(ay[0],ay[1]-.025,.35),alt=False,ust=False),boru([(ay[0],ay[1]-.025,.35),(ay[0],ay[1]-.040,.03)],.0105,'karbon',12),torna([(0,0),(.019,.0),(.018,.015),(.011,.035)],'lastik_',14,(ay[0],ay[1]-.040,0))]
# kollar: sağ el kabza, sol el mercek altı
sag=cz((-.095,-.030,-.105));sol=cz((.026,-.262,-.100))
p.ik('RightArm','RightForeArm','RightHand',sag+[-.02,.045,-.03],(-1,.25,-.9));p.ik('LeftArm','LeftForeArm','LeftHand',sol+[.030,.070,-.030],(.55,-.05,-1))
p.yon('RightHand','RightHandMiddle1',(.30,-.85,.40),burk=0);p.yon('LeftHand','LeftHandMiddle1',(-.25,-.80,.42),burk=0)
def avuc(t,hd,ek): # avuç içi normalini hedefe çevirecek burkma
    el=p.bas(t+'Hand');m=p.bas(t+'HandMiddle1')-el;m/=np.linalg.norm(m);y=p.bas(t+'HandIndex1')-p.bas(t+'HandPinky1');n=np.cross(y,m)*(1 if t=='Left' else -1);n-=m*(n@m);n/=np.linalg.norm(n);h=np.array(hd,float);h-=m*(h@m);h/=np.linalg.norm(h);a=math.degrees(math.atan2(np.cross(n,h)@m,n@h));p.don(t+'Hand',Ro.from_rotvec(m*math.radians(a)).as_matrix());return a
print('burk',avuc('RightHand'[:5],(1,-.1,-.05),0),avuc('Left',(0,0,1),0))
p.parmak('Right',52);p.parmak('Left',36)
# tabure
W,Dp=.19,.15;sz=yuk-.045;K+=[loft([[(x*W,y*Dp+.045,sz-.020*(1-abs(x)**2)+v) for y,v in((-1,0),(1,0),(1,.012),(-1,.012))] for x in np.linspace(-1,1,7)],'bez',aci=70)]
for q in(-1,1):
    y=.045+q*Dp;K+=[boru([(-W,y,sz),(W*.92,y,.012)],.0095,'metal',8),boru([(W,y,sz),(-W*.92,y,.012)],.0095,'metal',8)]
for x,z in((-W,sz),(W,sz),(-W*.92,.012),(W*.92,.012)): K.append(sil(.0095,2*Dp,(x,.045,z),'metal',8,'y'))
p.uygula(ob);ayir_=None
from arac import ayir
ayir(K);ekp=birles(K,'ekipman');pisir('saha_fotografci','ekipman',[ekp],2048,.002)
for o in list(bpy.data.objects):
    if o.get('stüdyo') or o.type in('LIGHT','CAMERA','EMPTY'): bpy.data.objects.remove(o)
bitir('saha_fotografci','saha',12000,yakin=[((30,8),(0,-.25,.95),.36),((-50,10),(-.05,-.2,.9),.42),((100,5),(0,-.1,.55),.62)])
