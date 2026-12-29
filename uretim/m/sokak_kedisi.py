import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from dort import *
from arac import _sil,_bom
yeni()
N=dict(kalca=(0,.120,.232),bel1=(0,.050,.240),bel2=(0,-.030,.240),gogus=(0,-.100,.232),boyun=(0,-.150,.246),bas=(0,-.190,.278),burun=(0,-.272,.276),cene=(0,-.206,.266),ceneuc=(0,-.262,.255),kulak=(.028,-.200,.316),kulakuc=(.040,-.199,.352),
 goz=(.0205,-.2425,.2935),k0=(0,.158,.236),k1=(0,.215,.222),k2=(0,.270,.196),k3=(0,.322,.172),k4=(0,.372,.160),k5=(0,.425,.162),kurek=(.024,-.108,.246),omuz=(.036,-.142,.178),dirsek=(.034,-.098,.128),bilek=(.032,-.122,.030),onparmak=(.032,-.152,.010),uyluk=(.030,.120,.210),diz=(.040,.070,.128),topuk=(.036,.156,.074),ayak=(.036,.140,.018),arkaparmak=(.036,.104,.010))
K=Dort(N);I=K.I;n=K.N;Y=Yogur();k=Y.kon;e=Y.eli
# gövde
e((0,.100,.198),(.056,.072,.062),'Kalca',.022);e((0,.030,.190),(.056,.085,.062),'Bel1',.03);e((0,-.045,.187),(.055,.085,.064),'Bel2',.03);e((0,-.105,.188),(.051,.066,.068),'Gogus',.03);e((0,-.142,.200),(.042,.040,.054),'Gogus',.024)
k(A(0,-.120,.216),A(0,-.190,.272),.050,.040,'Boyun',.024);k(A(0,.148,.228),n['k1'],.023,.0165,'Kuyruk1',.024)
for i in range(1,5): k(n[f'k{i}'],n[f'k{i+1}'],.0165-.0005*i,.0160-.0006*i,f'Kuyruk{i+1}',.004)
# baş (BM: göz merkezi)
BM=A(.0205,-.2425,.2935)
e((0,-.205,.288),(.0455,.046,.0395),'Bas',.014);e((0,-.232,.276),(.0370,.030,.0255),'Bas',.014);e((.0135,-.2565,.2690),(.0140,.0140,.0112),'Bas',.006,ayna=True);e((0,-.250,.2790),(.0105,.024,.0098),'Bas',.010);e((.031,-.220,.268),(.019,.024,.020),'Bas',.014,ayna=True)
k(A(0,-.220,.2590),A(0,-.257,.2565),.0150,.0092,'Cene',.005)
e((0,-.2718,.2775),(.0062,.0040,.0042),'Bas',.0025)
e(BM+A(-.0006,.0012,0),(.0138,.0122,.0130),'Bas',.005,ayna=True);e(BM+A(.0014,-.0100,-.0002),(.0098,.0100,.0050),'Bas',.0016,rot=(0,-16,24),ayna=True,op='-')
# kulak: geniş taban, kısa
k(A(.0265,-.198,.306),A(.0385,-.1985,.3500),.0215,.0045,'SolKulak',.008,True);e((.0345,-.2140,.330),(.0115,.0110,.0195),'SolKulak',.002,rot=(0,16,-14),ayna=True,op='-')
# ön bacak
k(n['kurek']-A(.003,0,.010),n['omuz']-A(.004,-.01,0),.026,.026,'SolKurek',.018,True);k(n['omuz'],n['dirsek'],.0265,.0185,'SolPazu',.012,True);k(n['dirsek'],n['bilek']+A(0,-.002,.012),.0178,.0112,'SolOnkol',.008,True);k(n['bilek']+A(0,-.002,.012),n['bilek']+A(0,-.010,-.012),.0115,.0125,'SolOnPati',.006,True);e((.032,-.143,.0125),(.0160,.0195,.0122),'SolOnPati',.006,ayna=True)
for x in(-.0095,-.0033,.0033,.0095): e((.032+x,-.1555+abs(x)*.45,.0098),(.0044,.0085,.0078),'SolOnPati',.0018,ayna=True)
# arka bacak
k(n['uyluk']+A(-.004,.008,-.004),n['diz']+A(-.004,.012,.004),.047,.028,'SolUyluk',.018,True);k(n['diz']+A(0,.006,0),n['topuk'],.0205,.0108,'SolBaldir',.010,True);k(n['topuk'],n['ayak'],.0112,.0115,'SolTarak',.005,True);e((.036,.118,.0120),(.0150,.0235,.0115),'SolArkaPati',.006,ayna=True)
for x in(-.009,-.0031,.0031,.009): e((.036+x,.1005+abs(x)*.45,.0095),(.0042,.0085,.0075),'SolArkaPati',.0018,ayna=True)
def tuy(P):   # tüy tutamı kabartısı
    return (gur(P,(150,42,95),3,4)-.5)*.0030*yum(.02,.10,P[:,2])*np.where(P[:,1]<-.24,.25,1)
v,f=Y.ag(A(-.080,-.29,-.004),A(.080,.455,.372),.0026 if ur.T_ else .0017,tuy);hi=mesh(v,f,'hi');v0,f0=Y.ag(A(-.080,-.29,-.004),A(.080,.455,.372),.0034);v0[:,2]=np.maximum(v0[:,2],0);dn=mesh(v0,f0,'on');lo=azalt(dn,8300);_sil(dn);lo.name='kedi'
# kaplama: tekir
def kedi(P,N,q):
    x,y,z=P.T;ax=np.abs(x);b=y<-.17;hb0=(y<-.172)&(z>.236);hx=np.where(hb0,ax*.86,ax);hy=np.where(hb0,-.2435+(y+.2425)*.90,y);hz=np.where(hb0,.3062+(z-.2935)*.90,z);wn=(gur(P,14.,3,5)-.5);g1=gur(P,(420,60,300),3,7);g2=gur(P,(300,300,70),3,8);bac=((z<.135)&(np.abs(y+.1)<.09)|(z<.12)&(y>.05));tel=np.where(bac,g2,g1);ze=np.array([.27,.205,.135]);ko=np.array([.060,.045,.034]);ac=np.array([.50,.42,.33])
    gv=np.sin((y+wn*.045+(z-.2)*.22*np.sign(y-.02))*2*PI/.034+wn*3.);s=yum(.15,.75,gv+(gur(P,55.,2,3)-.5)*1.1)*yum(.135,.165,z)*yum(.285,.20,z+0*x)   # yan çizgi
    sirt=yum(.014,.005,ax)*yum(.215,.23,z)*(y>-.12);s=np.maximum(s,sirt)
    bk=yum(.1,.7,np.sin((z+wn*.012)*2*PI/.030+wn*2))*bac*yum(.03,.05,z);s=np.where(bac,bk*.85,s)
    kt=y>.175;tk=np.hypot(0,y-.158);kt=kt&(np.abs(P[:,0])<.05);s=np.where(kt,yum(-.1,.5,np.sin(tk*2*PI/.043)),s);s=np.where(y>.392,1,s)
    # baş: alın M'si, yanak çizgileri
    ax,y,z=hx,hy,hz;hb=hb0;al=yum(.2,.8,np.sin(ax*2*PI/.0155+.6))*yum(.312,.325,z)*(y<-.195)*(ax<.024);yn=yum(.35,.85,np.sin((z+ (y+.23)*.35)*2*PI/.0165))*(ax>.024)*yum(-.243,-.232,y)*(z<.318);hw=yum(-.168,-.198,P[:,1])*(P[:,2]>.225);s=s*(1-hw)+hw*np.where(hb,np.maximum(al,yn*.9)*.9,s)
    c=kar(ze*np.ones((len(x),1)),ko,np.clip(s,0,1)*.88);kr=yum(.150,.130,P[:,2])*(np.abs(P[:,0])<.05)*(~bac)*(np.abs(P[:,1])<.17);c=kar(c,ac,np.clip(kr,0,1)*.85)
    ag=hb0*yum(.0195,.012,np.sqrt((ax-.010)**2*.6+(y+.262)**2+(z-.279)**2*1.1));ce=yum(.283,.279,z)*yum(-.232,-.244,y)*yum(.026,.016,ax)*hb0;gg=yum(.040,.024,np.sqrt(P[:,0]**2*1.2+(P[:,1]+.172)**2+(P[:,2]-.200)**2*.35));c=kar(c,np.array([.74,.70,.64]),np.clip(np.maximum(np.maximum(ag,ce),gg*.9),0,1));pt=yum(.024,.016,P[:,2]);c=kar(c,np.array([.70,.66,.60]),pt)
    c*=(.62+.76*tel)[:,None];q['h']=(tel-.5)*.0011*np.where(ag>.5,.4,1);q['r']=.78+(tel-.5)*.2
    ge=np.minimum(np.hypot(np.hypot(ax-.0190,y+.252),(z-.3062)*1.25),9);lk=hb0*yum(.0112,.0088,ge)*(y<-.238);c=kar(c,np.array([.020,.016,.013]),lk);kc=yum(.0190,.0135,ge)*(1-lk)*(z>.311)*(y<-.236);c=kar(c,np.array([.62,.55,.45]),kc*.55)
    bu=hb0*(y<-.2670)*(ax<.0062)*(z>.2885)*(z<.2965);c=np.where(bu[:,None],np.array([.42,.15,.13]),c);q['r']=np.where(bu,.35,q['r']);ag_=hb0*np.exp(-((z-(.2800+.18*ax*(ax<.02)-.0))/.0007)**2)*(y<-.244)*(ax<.018)+np.exp(-(ax/.0006)**2)*(z<.2890)*(z>.2800)*(y<-.264);c=kar(c,np.array([.05,.025,.022]),np.clip(ag_,0,1)*.9)
    rx,rz=np.abs(P[:,0]),P[:,2];ki=(rz>.314)*(N[:,1]<-.12);kn=ki*yum(.0,.006,.0125-np.abs(rx-.0345-(rz-.330)*.25));c=kar(c,np.array([.46,.25,.21])*(.6+.8*tel)[:,None],np.clip(kn,0,1)*.85)
    bi=hb0&(np.hypot(ax-.018,y+.262)<.007)*(gur(P,(900,900,900),1,3)>.72)*(z<.291)*(z>.281);c=np.where(bi[:,None],c*.35,c);q['c']=c;return q
M('kedi','deri',(.3,.22,.15),pur=.8,kir=.12,esk=0,fn=kedi)
def gz(P,N,q):
    m=BM;sg=np.sign(P[:,0]);d=P-m*np.stack([sg,sg*0+1,sg*0+1],1);yn=A(.18,-1,.04);yn/=np.linalg.norm(yn);d/=np.linalg.norm(d,axis=1,keepdims=True);n_=np.stack([yn[0]*sg,yn[1]+0*sg,yn[2]+0*sg],1);c=(d*n_).sum(1);r=np.arccos(np.clip(c,-1,1));u=d[:,0]*sg-yn[0];pu=np.hypot(u*2.3,(d[:,2]-yn[2])*.95)
    ir=kar(np.array([.36,.44,.08]),np.array([.62,.50,.10]),yum(.62,.28,r));ir=ir*(.75+.5*gur(P,(2500,2500,2500),2,3))[:,None];cc=np.where((r<.80)[:,None],ir,np.array([.04,.03,.025]));cc=np.where((pu<.56)[:,None],np.array([.004,.004,.004]),cc);q['c']=cc;q['r']=.04+0*r;return q
M('goz','ekran',(.4,.4,.1),pur=.05,fn=gz);M('biyik','plastik',(.75,.73,.70),pur=.5)
gl=[kure(.0112,tuple(BM*A(s,1,1)),'goz',16) for s in(1,-1)]
bw=[];rg=np.random.default_rng(3)
for s in(1,-1):
    for i in range(6): a=(i-2.5)*13+rg.normal(0,3);p=A(s*(.0205+.001*(i%2)),-.2610+.002*(i%3),.2680+.0018*(i%3));d=A(s*math.cos(math.radians(a)),.25+.1*rg.random(),math.sin(math.radians(a))*.8);L=.050+.016*rg.random();bw.append(boru([p,p+d*L*.5-A(0,0,.001),p+d*L+A(0,.006,-.006)],[.00042,.0003,.0001],'biyik',3))
_bom(lo,'kedi');by=birles(bw,'biyik');gz_=birles(gl,'gozler')
pisir('sokak_kedisi','kedi',[lo],2048,0,hi=[hi],cage=.006,pay=.003);M('kapakm','deri',(.20,.155,.105),pur=.7,kir=0,esk=0);kpk=kapaklar(BM,.0121,'kapakm');kpk.name='kapaklar'
pisir('sokak_kedisi','ek',[gz_,by,kpk],1024,0,pay=.01);_sil(hi)
KM_=I.ad
def Wf(o,V):
    if o.name=='kapaklar': return kapakW(V,np.zeros((len(V),len(KM_))),I)
    if o.name in('gozler','biyik'): W=np.zeros((len(V),len(KM_)));W[:,I.ix['Bas']]=1;return W
    return Y.agirlik(V,KM_,.0062)
ob=[lo,gz_,by,kpk]
# ---------------- hareketler
dk=[(-14,0,0),(-10,0,0),(6,0,0),(14,0,0),(16,0,0)];ks=lambda *a:[(x,0,0) for x in a]
fz=lambda a,b,c,d:dict(SolArka=a,SolOn=b,SagArka=c,SagOn=d)
kl={}
kl['walk']=K.yuru(1.0,.155,fz(0,.75,.5,.25),(.64,.64),(.030,.026),sal=.003,bob=(.0025,.4),egil=1.2,bel_=5,bas_=1.5,kuyruk=([-26,-20,2,18,24],6,9),gen=.72,cok=.004)
kl['run']=K.yuru(.44,.30,fz(0,.62,.12,.50),(.36,.36),(.055,.055),bob=(0,0),egil=0,bel_=1,bas_=0,kuyruk=([-8,-4,4,8,8],14,4),gen=.75,cok=.012,ko=.014,spine=1.9,flex=17,kf=(10,-6),kulak=(-14,0),uc=True)
S0=dict(kuyruk=ks(6,-4,-6,-4,-2));b=lambda a,dx=0,dy=0,dz=0:tuple(n['bilek' if a.endswith('On') else 'ayak']*A(1 if a[:3]=='Sol' else -1,1,1)+A(dx,dy,dz))
def otr(ne=0,bs=0,kq=(0,0),dn=0): 
    # oturuş: kalça yerde, gövde dik ~52°, ön patiler düz
    return dict(kok=(0,.030,-.122),kalca=(-50,0,0),bel=((8,0,0),(6,0,0)),gogus=(4,0,0),boyun=(14+ne,0,dn*.5),bas=(18+bs,0,dn),kuyruk=[(38,0,14),(4,0,26),(0,0,30),(2,0,30),(2,0,30)],kulak=kq,pati=dict(SolOn=(b('SolOn',-.008,.022),0,0),SagOn=(b('SagOn',.008,.022),0,0),SolArka=(b('SolArka',.012,-.010,.002),0,-58,16),SagArka=(b('SagArka',-.012,-.010,.002),0,-58,-16)))
ara=dict(kok=(0,.030,-.075),kalca=(-24,0,0),bel=((4,0,0),(3,0,0)),gogus=(3,0,0),boyun=(4,0,0),bas=(8,0,0),kuyruk=ks(16,0,-4,-4,-2),pati=dict(SolOn=(b('SolOn',-.004,.006),0,0),SagOn=(b('SagOn',.004,.022),0,0),SolArka=(b('SolArka',.006,-.004,.002),2,-32,6),SagArka=(b('SagArka',-.006,-.004,.002),2,-32,-6)))
kl['sit']=K.anahtar([(0,S0),(.45,ara),(1.05,otr(2,3)),(1.35,otr()),(1.6,otr())],1.6)
kl['sit_idle']=K.anahtar([(0,otr()),(.8,otr(1,-2)),(1.5,otr(0,2,(0,0),22)),(2.4,otr(0,1,(-8,4),24)),(3.0,otr(0,-1,(0,0),-14)),(3.6,otr(1,0,(6,0),-12)),(4.0,otr())],4.,dongu=True)
def yat(bs=0,dn=0,sol=0):
    return dict(kok=(0,.0,-.119+sol),kalca=(-4,0,0),bel=((2,0,0),(2,0,0)),gogus=(2-sol*200,0,0),boyun=(-6,0,dn*.4),bas=(8+bs,0,dn*.6),kuyruk=[(26,0,16),(4,0,28),(0,0,34),(-3,0,34),(-2,0,30)],pati=dict(SolOn=(b('SolOn',-.004,-.066,-.012),0,-30),SagOn=(b('SagOn',.004,-.052,-.012),0,-30),SolArka=(b('SolArka',.022,-.070,0),0,-66,12),SagArka=(b('SagArka',-.022,-.070,0),0,-66,-12)))
_yt=yat;_Y0=kuyruk_yere(K,yat());yat=lambda *a:dict(_yt(*a),kuyruk=_Y0['kuyruk'])
kl['lie_down']=K.anahtar([(0,S0),(.5,dict(kok=(0,.012,-.055),kalca=(-6,0,0),gogus=(6,0,0),boyun=(-6,0,0),bas=(10,0,0),kuyruk=ks(12,0,0,0,0),pati=dict(SolOn=(b('SolOn',0,-.020),0,0),SagOn=(b('SagOn',0,0),0,0),SolArka=(b('SolArka'),0,-18),SagArka=(b('SagArka'),0,-18)))),(1.1,dict(yat(4),kok=(0,.004,-.100))),(1.6,yat(0)),(2.0,yat(0))],2.0)
kl['lie_idle']=K.anahtar([(0,yat()),(.9,yat(1,0,.0022)),(1.8,yat(0,14)),(1.88,dict(yat(0,14),goz=1.)),(1.98,yat(0,14)),(2.7,yat(1,16,.0022)),(3.6,yat())],3.6,dongu=True)
# gerinme: ön aşağı, kalça yukarı
ger=dict(kok=(0,.050,.012),kalca=(27,0,0),bel=((8,0,0),(-6,0,0)),gogus=(-16,0,0),boyun=(-22,0,0),bas=(-2,0,0),kuyruk=ks(-46,-22,-8,8,18),kulak=(-10,0),pati=dict(SolOn=(b('SolOn',.004,-.092,-.010),0,0),SagOn=(b('SagOn',-.004,-.080,-.010),0,0),SolArka=(b('SolArka',0,.008),0,10),SagArka=(b('SagArka',0,.008),0,10)))
ger2=dict(ger,goz=1.,kok=(0,.058,.010),cene=22,bas=(-14,0,0))
arg=dict(kok=(0,-.036,.010),kalca=(-8,0,0),bel=((-8,0,0),(-4,0,0)),gogus=(2,0,0),boyun=(-14,0,0),bas=(6,0,0),kuyruk=ks(4,-6,-4,0,0),pati=dict(SolOn=(b('SolOn',0,-.01),0,0),SagOn=(b('SagOn',0,-.01),0,0),SolArka=(b('SolArka',0,.062,.010),26,34),SagArka=(b('SagArka'),0,8)))
kl['stretch']=K.anahtar([(0,S0),(.7,ger),(1.3,ger2),(1.7,ger),(2.4,arg),(2.8,arg),(3.4,S0)],3.4)
kl['idle']=K.anahtar([(0,S0),(1.0,dict(kok=(.004,0,-.002),kalca=(0,0,1),boyun=(0,0,8),bas=(0,0,14),kuyruk=[(6,0,5),(-4,0,8),(-6,0,10),(-4,0,10),(-2,0,8)],kulak=(4,0))),(1.8,dict(kok=(0,0,-.003),bas=(4,0,3),kuyruk=ks(8,-4,-6,-6,-4))),(1.88,dict(kok=(0,0,-.003),bas=(4,0,2),goz=1.,kuyruk=ks(8,-4,-6,-6,-4))),(1.98,dict(kok=(0,0,-.003),bas=(4,0,2),kuyruk=ks(8,-4,-6,-6,-4))),(3.0,dict(kok=(-.004,0,-.002),boyun=(0,0,-8),bas=(0,0,-12),kuyruk=[(6,0,-5),(-4,0,-8),(-6,0,-10),(-4,0,-10),(-2,0,-8)])),(4.0,S0)],4.,dongu=True)
Vl=yuzeyden_v(lo);Wl=Wf(lo,Vl);Wl/=Wl.sum(1,keepdims=True);kl=otur_zemine(I,Vl,Wl,kl)
yaz('/root/fab/cikti/yalikent/sokak_kedisi.glb',ob,I,Wf,kl);print('sokak_kedisi:',sum(ucgen([o]) for o in ob),'üçgen / 10000')
if len(sys.argv)<2 or 1: kareler('kedi',ob,I,Wf,kl,'/root/fab/tmp/h_kedi.jpg',((70,10),),6,300)
bitir('sokak_kedisi','_t',10000,disa=False,yakin=[((25,8),(0,-.23,.285),.09),((75,10),(0,-.02,.18),.22),((200,20),(0,.05,.2),.25)])
