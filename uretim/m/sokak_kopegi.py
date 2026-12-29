import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from dort import *
from arac import _sil,_bom
yeni()
N=dict(kalca=(0,.270,.560),bel1=(0,.130,.575),bel2=(0,-.040,.575),gogus=(0,-.190,.565),boyun=(0,-.290,.590),bas=(0,-.400,.700),burun=(0,-.575,.675),cene=(0,-.440,.665),ceneuc=(0,-.560,.640),kulak=(.055,-.400,.755),kulakuc=(.088,-.425,.700),
 goz=(.0345,-.4760,.7175),k0=(0,.350,.565),k1=(0,.425,.520),k2=(0,.480,.455),k3=(0,.520,.390),k4=(0,.550,.330),k5=(0,.585,.280),kurek=(.050,-.215,.590),omuz=(.075,-.290,.440),dirsek=(.075,-.205,.330),bilek=(.070,-.235,.085),onparmak=(.070,-.300,.022),uyluk=(.062,.275,.500),diz=(.080,.185,.330),topuk=(.072,.365,.175),ayak=(.072,.335,.040),arkaparmak=(.072,.262,.020))
K=Dort(N);I=K.I;n=K.N;Y=Yogur();k=Y.kon;e=Y.eli
e((0,.250,.500),(.092,.135,.105),'Kalca',.05);e((0,.110,.480),(.088,.170,.098),'Bel1',.06);e((0,-.050,.460),(.100,.170,.125),'Bel2',.06);e((0,-.180,.450),(.102,.140,.142),'Gogus',.06);e((0,-.270,.470),(.080,.075,.105),'Gogus',.05)
k(A(0,-.245,.540),A(0,-.390,.685),.092,.068,'Boyun',.05);k(A(0,.330,.552),n['k1'],.036,.026,'Kuyruk1',.04)
for i in range(1,5): k(n[f'k{i}'],n[f'k{i+1}'],[.026,.029,.030,.026][i-1],[.029,.030,.026,.012][i-1],f'Kuyruk{i+1}',.012)
# baş
e((0,-.405,.712),(.073,.080,.062),'Bas',.03);e((0,-.450,.690),(.056,.060,.050),'Bas',.03);k(A(0,-.470,.682),A(0,-.568,.672),.041,.0275,'Bas',.022);e((.017,-.545,.660),(.017,.034,.018),'Bas',.012,ayna=True);e((.046,-.425,.680),(.026,.040,.032),'Bas',.025,ayna=True)
e((0,-.590,.684),(.0165,.0125,.0125),'Bas',.004);e((.0095,-.6015,.681),(.0042,.006,.0036),'Bas',.0015,ayna=True,op='-')
Y.L.append(('eli',A(0,-.550,.6465),A(.060,.072,.0032),None,None,'Bas',.002,'-',None))
k(A(0,-.440,.652),A(0,-.556,.6345),.027,.0165,'Cene',.008)
BM=A(.0345,-.4760,.7175);e(BM+A(-.001,.003,0),(.0170,.0150,.0160),'Bas',.010,ayna=True);e(BM+A(.0030,-.0135,-.0005),(.0125,.0130,.0072),'Bas',.0022,rot=(0,-8,24),ayna=True,op='-')
# sarkık kulak
k(A(.052,-.402,.750),A(.082,-.412,.742),.024,.022,'SolKulak',.014,True,bas=None);e((.090,-.424,.712),(.0105,.031,.043),'SolKulak',.014,rot=(8,-12,-14),ayna=True)
# ön bacak
k(n['kurek']-A(.006,0,.02),n['omuz']-A(.012,-.02,0),.060,.060,'SolKurek',.04,True);k(n['omuz']-A(.004,0,0),n['dirsek'],.054,.038,'SolPazu',.03,True);k(n['dirsek'],n['bilek']+A(0,0,.03),.035,.0225,'SolOnkol',.018,True);k(n['bilek']+A(0,0,.03),n['bilek']+A(0,-.012,-.035),.0235,.0235,'SolOnPati',.010,True);e((.070,-.272,.028),(.030,.040,.025),'SolOnPati',.012,ayna=True)
for x in(-.0205,-.007,.007,.0205): e((.070+x,-.300+abs(x)*.55,.0205),(.0098,.0195,.0175),'SolOnPati',.0035,ayna=True);e((.070+x,-.3205+abs(x)*.55,.0150),(.0032,.0085,.0040),'SolOnPati',.001,ayna=True)
k(n['uyluk']+A(-.012,.012,-.01),n['diz']+A(-.010,.02,.01),.092,.050,'SolUyluk',.04,True);k(n['diz']+A(-.002,.010,0),n['topuk'],.039,.0205,'SolBaldir',.022,True);k(n['topuk'],n['ayak'],.0215,.0215,'SolTarak',.010,True);e((.072,.290,.026),(.028,.044,.0235),'SolArkaPati',.012,ayna=True)
for x in(-.0195,-.0066,.0066,.0195): e((.072+x,.262+abs(x)*.55,.0195),(.0094,.0190,.0165),'SolArkaPati',.0035,ayna=True);e((.072+x,.242+abs(x)*.55,.0140),(.0031,.0082,.0039),'SolArkaPati',.001,ayna=True)
def tuy(P): return (gur(P,(75,20,45),3,4)-.5)*.0075*yum(.06,.25,P[:,2])*np.where(P[:,1]<-.46,.2,1)*np.where(P[:,1]>.36,1.6,1)
lo_,hi_=A(-.14,-.625,-.006),A(.14,.625,.80);v,f=Y.ag(lo_,hi_,.0056 if ur.T_ else .0036,tuy);hi=mesh(v,f,'hi');v0,f0=Y.ag(lo_,hi_,.0060);v0[:,2]=np.maximum(v0[:,2],0);dn=mesh(v0,f0,'on');lo=azalt(dn,8600);_sil(dn);lo.name='kopek'
def kopek(P,N,q):
    x,y,z=P.T;ax=np.abs(x);g1=gur(P,(190,26,130),3,7);g2=gur(P,(140,140,30),3,8);bac=((z<.33)&(np.abs(y+.22)<.14)|(z<.30)&(y>.14));tel=np.where(bac|(y>.36),g2,g1);l=gur(P,7.,4,5)
    ta=np.array([.47,.295,.135]);ko=np.array([.19,.105,.050]);ac=np.array([.66,.52,.35]);c=kar(ta*np.ones((len(x),1)),ko,np.clip(yum(.50,.62,z+(l-.5)*.10)*(np.abs(y)<.40)*.55*yum(.09,.02,ax)+(l-.5)*.35,0,1));c=kar(c,ac,np.clip(yum(.40,.33,z+(l-.5)*.06)*yum(.10,.055,ax)*yum(.2,-.35,N[:,2])*(np.abs(y)<.33),0,1)*.8);c=kar(c,ac,bac*yum(.20,.05,z)*.65)
    kt=y>.36;c=kar(c,ko,kt*yum(.50,.62,y)*.8);gg=yum(.115,.06,np.sqrt(x**2+(y+.335)**2*1.2+(z-.47)**2*.45));c=kar(c,np.array([.70,.62,.50]),gg*.75)
    ma=yum(-.485,-.535,y+(l-.5)*.05)*(z>.60);bs=(y<-.36)&(z>.60);c=kar(c,np.array([.035,.026,.022]),ma*.92);kl=bs*yum(.066,.078,ax)*(z<.77);c=kar(c,np.array([.09,.055,.035]),kl*.8)
    c*=(.60+.80*tel)[:,None];q['h']=(tel-.5)*.0026*np.where(ma>.5,.35,1);q['r']=.80+(tel-.5)*.2
    sg=np.sign(x);ge=np.sqrt((ax-BM[0])**2+(y-BM[1])**2*.6+((z-BM[2])*1.2)**2);lk=yum(.0195,.0145,ge)*(y<-.465);c=kar(c,np.array([.018,.013,.010]),lk);bu=(y<-.5785)*(z>.669)*(ax<.0175);c=np.where(bu[:,None],np.array([.014,.012,.012])*(1+.5*gur(P,(600,600,600),2,2))[:,None],c);q['r']=np.where(bu,.32,q['r']);q['h']=np.where(bu,gur(P,(700,700,700),2,2)*.0006,q['h'])
    ic=(np.abs(z-.6465)<.0042)*(y<-.500)*(ax<.030)*(np.abs(N[:,2])>.55);c=np.where(ic[:,None],np.array([.07,.022,.022]),c);tr=(y<-.316)*(y>-.36)*(z<.022)*1.+(y<.249)*(y>.2)*(z<.021);c=np.where((tr>0)[:,None],np.array([.045,.038,.034]),c);q['c']=c;return q
M('kopek','deri',(.4,.25,.12),pur=.8,kir=.25,esk=0,fn=kopek)
def gz(P,N,q):
    sg=np.sign(P[:,0]);d=P-BM*np.stack([sg,sg*0+1,sg*0+1],1);yn=A(.26,-1,.03);yn/=np.linalg.norm(yn);d/=np.linalg.norm(d,axis=1,keepdims=True);n_=np.stack([yn[0]*sg,yn[1]+0*sg,yn[2]+0*sg],1);r=np.arccos(np.clip((d*n_).sum(1),-1,1));ir=kar(np.array([.20,.085,.018]),np.array([.10,.040,.010]),yum(.35,.72,r))*(.7+.6*gur(P,(1500,1500,1500),2,3))[:,None];c=np.where((r<.74)[:,None],ir,np.array([.30,.24,.21]));c=np.where((r<.34)[:,None],np.array([.004,.004,.004]),c);q['c']=c;q['r']=.04+0*r;return q
M('goz','ekran',(.2,.1,.02),pur=.05,fn=gz);M('dis','plastik',(.72,.68,.56),pur=.3);M('dil','deri',(.48,.14,.14),pur=.35);M('kupe','plastik',(.80,.55,.02),pur=.4,kir=.3)
gl=[kure(.0135,tuple(BM*A(s,1,1)),'goz',16) for s in(1,-1)];L=[]
for s in(1,-1): L+=[sil(.0032,.016,(s*.0155,-.553,.6455),'dis',6,r2=.0006,rot=(180,0,0))]
Lc=[sil(.0030,.013,(s*.0125,-.549,.6480),'dis',6,r2=.0006) for s in(1,-1)]+[loft([[(w*c_,y,z+.0028*s_) for c_,s_ in((-1,0),(-.5,.8),(.0,.35),(.5,.8),(1,0),(.5,-.7),(-.5,-.7))] for y,z,w in((-.455,.6445,.012),(-.49,.6440,.0145),(-.53,.6440,.0135),(-.550,.6438,.007))],'dil',aci=70)]
kp=birles([kut((.0026,.027,.031),(.0,0,-.006),'kupe',.0013,seg=1),sil(.0052,.008,(0,0,.006),'kupe',12,'x')]);koy(kp,(.1050,-.4235,.700),(8,-12,-14))
_bom(lo,'kopek');gz_=birles(gl,'gozler');ds=birles(L,'dis_ust');al_=birles(Lc,'dis_alt');kp.name='kupe'
pisir('sokak_kopegi','kopek',[lo],2048,0,hi=[hi],cage=.012,pay=.003);M('kapakm','deri',(.17,.095,.042),pur=.7,kir=0,esk=0);kpk=kapaklar(BM,.0147,'kapakm');kpk.name='kapaklar'
pisir('sokak_kopegi','ek',[gz_,ds,al_,kp,kpk],1024,0,pay=.01);_sil(hi);KM_=I.ad
def Wf(o,V):
    m={'gozler':'Bas','dis_ust':'Bas','dis_alt':'Cene','kupe':'SolKulak'}.get(o.name)
    if o.name=='kapaklar': return kapakW(V,np.zeros((len(V),len(KM_))),I)
    if m: W=np.zeros((len(V),len(KM_)));W[:,I.ix[m]]=1;return W
    W=Y.agirlik(V,KM_,.013);a=(V[:,1]<-.452)&(V[:,2]>.6465)&(V[:,2]<.70);W[a,I.ix['Cene']]=0;a=(V[:,1]<-.452)&(V[:,2]<=.6465)&(V[:,2]>.59)&(np.abs(V[:,0])<.05);t=yum(-.452,-.480,V[:,1])[a];W[a]*=(1-t)[:,None];W[a,I.ix['Cene']]+=t;return W
ob=[lo,gz_,ds,al_,kp,kpk]
ks=lambda *a:[(x,0,0) for x in a];fz=lambda a,b,c,d:dict(SolArka=a,SolOn=b,SagArka=c,SagOn=d);kl={}
kl['walk']=K.yuru(.93,.40,fz(0,.75,.5,.25),(.62,.62),(.070,.060),sal=.006,bob=(.006,.4),egil=1.,bel_=3.5,bas_=2,kuyruk=([16,10,12,12,10],5,14),gen=.80,cok=.012)
kl['run']=K.yuru(.44,.72,fz(0,.62,.10,.50),(.34,.34),(.13,.12),bob=(0,0),egil=0,bel_=1,bas_=0,kuyruk=([40,8,2,0,0],12,5),gen=.80,cok=.030,ko=.032,spine=1.9,flex=13,kf=(16,-8),kulak=(-22,-14),uc=True)
S0=dict(kuyruk=ks(-4,0,4,6,6));b=lambda a,dx=0,dy=0,dz=0:tuple(n['bilek' if a.endswith('On') else 'ayak']*A(1 if a[:3]=='Sol' else -1,1,1)+A(dx,dy,dz))
def otr(ne=0,bs=0,dn=0,cn=0,kv=0,dz=0): return kuyruk_yere(K,dict(kok=(0,.075,-.335+dz),kalca=(-46,0,0),bel=((7,0,0),(5,0,0)),gogus=(4,0,0),boyun=(12+ne,0,dn*.5),bas=(18+bs,0,dn),cene=cn,kuyruk=[(66,0,kv),(8,0,kv),(16,0,kv),(16,0,kv*.6),(12,0,0)],pati=dict(SolOn=(b('SolOn',-.012,.045),0,0),SagOn=(b('SagOn',.012,.045),0,0),SolArka=(b('SolArka',.035,-.030),0,-58,16),SagArka=(b('SagArka',-.035,-.030),0,-58,-16))),.03,2.)
ara=dict(kok=(0,.065,-.18),kalca=(-22,0,0),bel=((4,0,0),(3,0,0)),gogus=(3,0,0),boyun=(4,0,0),bas=(8,0,0),kuyruk=ks(34,8,6,4,2),pati=dict(SolOn=(b('SolOn',-.006,.015),0,0),SagOn=(b('SagOn',.006,.045),0,0),SolArka=(b('SolArka',.02,-.012),0,-26,8),SagArka=(b('SagArka',-.02,-.012),0,-26,-8)))
kl['sit']=K.anahtar([(0,S0),(.5,ara),(1.1,otr(2,3)),(1.4,otr()),(1.7,otr())],1.7)
kl['sit_idle']=K.anahtar([(0,otr(cn=9,kv=-9)),(.25,otr(.6,0,2,13,9,.002)),(.5,otr(0,0,4,9,-9)),(.75,otr(.6,0,8,13,9,.002)),(1.,otr(0,0,10,9,-9)),(1.25,otr(.6,0,10,13,9,.002)),(1.5,otr(0,0,8,9,-9)),(1.75,otr(.6,0,2,13,9,.002)),(2.,otr(cn=9,kv=-9))],2.,dongu=True)
hv=lambda dz=0,ne=0,cn=0,ku=0,dy=0:dict(kok=(0,dy,dz),kalca=(-2+ne*.12,0,0),boyun=(-10+ne,0,0),bas=(4-ne*.6,0,0),cene=cn,kuyruk=[(52,0,ku),(20,0,ku),(14,0,ku),(10,0,0),(6,0,0)],kulak=(-8,0),pati={a:(b(a),0,0) for a in('SolOn','SagOn','SolArka','SagArka')})
kl['bark']=K.anahtar([(0,hv()),(.12,hv(-.010,5,2,0,.008)),(.20,hv(.004,-9,27,3,-.012)),(.32,hv(-.002,-3,6,0,-.002)),(.42,hv(-.010,4,2,-3,.008)),(.50,hv(.004,-10,29,-3,-.012)),(.64,hv(-.002,-3,6,0)),(.85,hv(0,-1,2)),(1.2,hv())],1.2,dongu=True)
def yat(bs=0,dn=0,dz=0,ne=0,cn=0): return dict(kok=(0,.0,-.312+dz),kalca=(-3,0,0),bel=((2,0,0),(2,0,0)),gogus=(1,0,0),boyun=(-4+ne,0,dn*.4),bas=(8+bs,0,dn*.6),cene=cn,kuyruk=[(-4,0,10),(6,0,14),(12,0,18),(14,0,16),(10,0,12)],pati=dict(SolOn=(b('SolOn',-.004,-.150,-.040),0,-38),SagOn=(b('SagOn',.004,-.125,-.040),0,-38),SolArka=(b('SolArka',.050,-.190),0,-66,14),SagArka=(b('SagArka',-.050,-.190),0,-66,-14)))
UP=dict(yat()['pati'],SolOn=(b('SolOn',-.030,-.215,-.040),0,-38),SagOn=(b('SagOn',.030,-.195,-.040),0,-38))
def _uy(dz):
    b_=None
    for a in np.arange(10,95,1.):
        e=dict(yat(0,0,0),boyun=(a,0,8),bas=(4-a,0,6),kulak=(2,0),kok=(0,.0,-.312+dz),gogus=(9,0,0),pati=UP,goz=1.);D,H=K.poz(**e);P=konum(I,D[None],H[None])[0];i=I.ix['Cene'];q=P[i]+D[i]@(I.U[i]-I.J[i]);z=min(q[2],P[i][2])-.021-.040
        if b_ is None or abs(z)<b_[0]: b_=(abs(z),e)
    return b_[1]
U0,U1=_uy(0.),_uy(.0075)
uy=lambda dz=0,k_=0:kuyruk_yere(K,U1 if dz else U0)
kl['lie_down']=K.anahtar([(0,S0),(.55,dict(kok=(0,.03,-.13),kalca=(-6,0,0),gogus=(6,0,0),boyun=(-4,0,0),bas=(10,0,0),kuyruk=ks(4,4,4,4,4),pati=dict(SolOn=(b('SolOn',0,-.05),0,0),SagOn=(b('SagOn'),0,0),SolArka=(b('SolArka'),0,-18),SagArka=(b('SagArka'),0,-18)))),(1.2,yat(4)),(1.7,yat()),(2.,yat())],2.)
kl['sleep']=K.anahtar([(0,uy()),(1.5,uy(.0075,-1.5)),(1.8,uy(.0075,-1.5)),(3.6,uy())],3.6,dongu=True)
kl['idle']=K.anahtar([(0,S0),(1.,dict(kok=(.006,0,-.003),boyun=(0,0,8),bas=(0,0,12),cene=6,kuyruk=[(-4,0,10),(0,0,12),(4,0,12),(6,0,6),(6,0,0)])),(1.7,dict(kok=(0,0,-.004),bas=(3,0,3),cene=8,kuyruk=ks(-7,0,4,6,6))),(1.78,dict(kok=(0,0,-.004),bas=(3,0,2),cene=8,goz=1.,kuyruk=ks(-7,0,4,6,6))),(1.88,dict(kok=(0,0,-.004),bas=(3,0,0),cene=8,kuyruk=ks(-7,0,4,6,6))),(3.,dict(kok=(-.006,0,-.003),boyun=(0,0,-8),bas=(0,0,-12),cene=6,kuyruk=[(-4,0,-10),(0,0,-12),(4,0,-12),(6,0,-6),(6,0,0)])),(4.,S0)],4.,dongu=True)
Vl=yuzeyden_v(lo);Wl=Wf(lo,Vl);Wl/=Wl.sum(1,keepdims=True);kl=otur_zemine(I,Vl,Wl,kl)
yaz('/root/fab/cikti/yalikent/sokak_kopegi.glb',ob,I,Wf,kl);print('sokak_kopegi:',sum(ucgen([o]) for o in ob),'üçgen / 10000')
kareler('kopek',ob,I,Wf,kl,'/root/fab/tmp/h_kopek.jpg',((70,10),),6,300)
bitir('sokak_kopegi','_t',10000,disa=False,yakin=[((25,8),(0,-.47,.69),.17),((75,10),(0,-.02,.42),.50),((60,6),(.05,-.45,.70),.15)])
