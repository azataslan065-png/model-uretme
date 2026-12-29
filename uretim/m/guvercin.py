import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from _kusgovde import *
yeni()
GO=dict(govde=(0,.015,.128),sirt=(0,.06,.135),boyun=(0,-.050,.150),bas=(0,-.086,.216),gaga=(0,-.128,.212),cene=(0,-.100,.210),kuyruk=(0,.100,.118),kuyrukuc=(0,.20,.108),omuz=(.030,-.030,.152),dirsek=(.080,.010,.158),bilek=(.158,-.030,.160),el=(.222,-.006,.159),kalca=(.020,.022,.098),dizk=(.022,.034,.047),ayakb=(.022,.022,.010),parmak=(.022,-.010,.003))
GR=np.array([.25,.275,.33]);KG=np.array([.085,.095,.125]);SI=np.array([.020,.021,.025]);BE=np.array([.70,.71,.72])
def kar2(a,b,t): return a*(1-t[...,None])+b*t[...,None]
def renk(tr,u,a,c,d,g):
    o=np.ones(a.shape+(3,))
    if tr=='alt': return o*BE*.92
    if tr=='ort': return kar2(o*GR,SI,yum(.50,.58,a)*yum(.86,.80,a)*(.18<u<.70))
    if tr=='kuy': return kar2(kar2(o*GR*.85,SI,yum(.78,.86,a)),BE*.6,0*a)
    if tr in('sec','ter'): return kar2(o*GR,SI,yum(.60,.66,a)*yum(.90,.84,a))
    return kar2(o*KG*1.3,SI*1.4,yum(.35,.95,a))
def govde(Y,o):
    k,e=Y.kon,Y.eli
    e((0,.012,.124),(.048,.088,.046),'Govde',.02);e((0,-.034,.130),(.047,.050,.049),'Govde',.02);k(A(0,.065,.126),A(0,.110,.118),.036,.014,'Govde',.02)
    k(A(0,-.045,.146),A(0,-.070,.186),.036,.023,'Boyun',.02);k(A(0,-.070,.186),A(0,-.086,.212),.023,.0185,'Boyun2',.012);e((0,-.088,.219),(.0175,.0215,.0180),'Bas',.008)
    k(A(0,-.104,.2145),A(0,-.1245,.2100),.0046,.0024,'Bas',.003);k(A(0,-.103,.2105),A(0,-.1225,.2082),.0032,.0019,'Cene',.0014);e((.0024,-.1095,.2178),(.0032,.0052,.0026),'Bas',.001,ayna=True)
    e((.0178,-.0945,.2215),(.0040,.0040,.0038),'Bas',.001,ayna=True,op='-')
    P=lambda n:A(*o[n]);k(P('omuz')-A(.012,-.008,.006),P('dirsek'),.018,.0098,'SolKol',.015,True);k(P('dirsek'),P('bilek'),.0098,.0068,'SolOnkol',.005,True);k(P('bilek'),P('el'),.0068,.0030,'SolEl',.003,True)
    k(P('kalca')+A(0,0,.010),P('dizk')+A(0,0,.006),.019,.0062,'SolBacak',.008,True);k(P('dizk')+A(0,0,.004),P('ayakb')+A(0,0,.003),.0036,.0032,'SolIncik',.002,True)
    for x,y in((-.016,-.026),(.0,-.034),(.016,-.027),(.002,.018)): k(P('ayakb')+A(0,-.001,-.002),P('ayakb')+A(x,y,-.0072),.0034,.0020,'SolAyak',.0015,True)
def cizim(P,N,q):
    x,y,z=P.T;ax=np.abs(x);g=gur(P,(420,95,320),3,4);c=np.ones((len(x),1))*GR*(.86+.26*g)[:,None];bs=yum(.150,.185,z+.25*(y+.05));c=kar(c,KG*(.8+.4*g)[:,None],bs*.95)
    by=yum(.148,.160,z)*yum(.202,.190,z)*(y<-.02)*yum(.046,.036,ax);ir=yum(.35,.65,.5+(.176-z)*22+(gur(P,(60,60,40),3,9)-.5)*1.6);c=kar(c,kar(np.array([.045,.20,.11]),np.array([.165,.070,.145]),ir)*(.6+.8*g)[:,None],by*.85);q['r']=np.where(by>.4,.38,.78);kr=yum(.045,.075,y)*yum(.128,.140,z)*(ax<.03);c=kar(c,BE*.85,kr*.8)
    ga=(y<-.1055)&(z>.2);c=np.where(ga[:,None],np.array([.035,.032,.035]),c);ce=ga&(z>.2168)&(ax<.0062)&(y>-.1150);c=np.where(ce[:,None],np.array([.62,.60,.57]),c);q['r']=np.where(ga,.42,q['r'])
    ge=np.sqrt((ax-.0158)**2+(y+.0942)**2+(z-.2215)**2);c=kar(c,np.array([.36,.34,.36]),yum(.0060,.0050,ge)*(z>.21));b=z<.052;c=np.where(b[:,None],np.array([.48,.095,.075])*(.7+.6*gur(P,(500,500,800),3,2))[:,None],c);q['r']=np.where(b,.6,q['r']);q['h']=(g-.5)*.0009*(~b)*(~ga)-np.abs(np.sin(z*1500))*b*.0002;q['c']=c;return q
M('kusg','deri',(.3,.3,.35),pur=.75,kir=.05,esk=0,fn=cizim)
def gzf(P,N,q):
    sg=np.sign(P[:,0]);d=P-np.stack([.0133*sg,-.0940+0*sg,.2215+0*sg],1);d/=np.linalg.norm(d,axis=1,keepdims=True);r=np.arccos(np.clip(d[:,0]*sg*.95-d[:,1]*.31,-1,1));c=np.where((r<.48)[:,None],np.array([.006,.006,.006]),kar(np.array([.80,.42,.05]),np.array([.62,.10,.02]),yum(.5,.95,r)));q['c']=c;q['r']=.04+0*r;return q
M('goz','ekran',(.8,.3,.05),pur=.05,fn=gzf)
def ek(): return [birles([kure(.0042,(s*.0133,-.0940,.2215),'goz',12) for s in(1,-1)],'gozler')]
o=dict(GO,npri=10,nsec=12,nter=5,nc=22,nkuy=10,uca=60,lp0=.088,lp1=.120,gp=.0150,ls0=.082,ls1=.084,gs=.0195,lt=.080,c1=.062,ol=.55,ol2=.60,kuya=15,kuyg=.013,lk=.112,gk=.0165,renk=renk,kutu=((-.245,-.135,-.003),(.245,.135,.246)),ptf=(260,75,190),ptu=.0026,bz=.050,gy=-.103,mat='kusg',ek=ek,ekkemik=dict(gozler='Bas'),tau=.0035,topla=(22,60,70),topukk=.002,boyunL=.07,sap=(.10,.10,.11),
 kapali=dict(roll=66,one=-7,Kol=(0,0,72),Onkol=(0,0,-146),El=(0,0,156),elf=(-74,-62,-49,-36,-24),onf=(68,69,70,71),ony=0,ust=-70))
def klip(K):
    p=K.p;ay={t:(tuple(p('ayakb')*A(m*.95,1,1)),0) for t,m in(('Sol',1),('Sag',-1))};du=dict(katla=(1,1),ayak=ay,govde=(-10,0,0),boyun=(2,0,0),bas=(8,0,0),kuyruk=4,yelpaze=10);S,C=math.sin,math.cos;P2=2*PI;kl={}
    kl['walk']=K.yuru(.56,.070,.018,dict(du,ayak=None),.030,2.4,.0022)
    def gz_(e): D,H=K.poz(**e);P=konum(K.I,D[None],H[None])[0];i=K.I.ix['Bas'];return (P[i]+D[i]@(p('gaga')-K.I.J[i]))[2]
    en=min(((abs(gz_(dict(du,kok=(0,.004,-.012),govde=(-10+g,0,0),boyun=(2+b_,0,0),bas=(14,0,0)))-.002),g,b_) for g in range(38,58,3) for b_ in range(55,120,4)));print('gaga',en);GG,BB=en[1],en[2]
    def gaga(u):   # eğil–vur–kalk ×2
        v=(u*2)%1;d=yum(.05,.30,v)-yum(.50,.80,v);h=.5*(yum(.30,.35,v)-yum(.36,.41,v)+yum(.42,.46,v)-yum(.47,.52,v));return dict(du,kok=(0,.004*d,-.012*d),govde=(-10+GG*d-1.5*h,0,0),boyun=(2+BB*d-4*h,0,0),bas=(8+6*d+4*h,0,10*(1-d)*S(P2*u)),cene=9*h,kuyruk=4-10*d)
    kl['peck']=K.klip(gaga,2.)
    uc=dict(topla=1,govde=(0,0,0),boyun=(40,0,0),bas=(-34,0,0))
    def cirp(w,g=1.,b=0): return dict(kaldir=(10+46*g*C(w),-2+18*g*C(w-1.),-4+22*g*C(w-1.5)),burk=(8*g*S(w),-6*g*S(w-.4),-14*g*S(w-.8)),uzat=20*g*max(0,-S(w))**1.3,sup=8*g*S(w+.5))
    kl['fly']=K.klip(lambda u:dict(uc,**cirp(P2*u),kok=(0,0,-.013*S(P2*u+.35)),kuyruk=3*S(P2*u+2),yelpaze=-3),1/6*1.2)
    def kalk(u):
        t=u*1.4;c=yum(.0,.20,t)-yum(.22,.36,t);z=1.0*max(0,t-.28)**1.55;y=-.75*max(0,t-.28)**1.5;ac=1-yum(.12,.30,t);w=P2*(t-.26)/.19;g=yum(.22,.34,t);f=yum(.30,.95,t);go=-10+14*c-44*g*(1-f)+10*f;d=dict(katla=(ac,ac),kok=(0,y,z-.024*c),govde=(go,0,0),boyun=(2+10*c+22*g*(1-f)+38*f,0,0),bas=(8-6*c+16*g*(1-f)-42*f,0,0),kuyruk=4-14*g*(1-f)-4*f,yelpaze=10*(1-g)-16*g*(1-f)-3*f);q=cirp(w,1.12);d.update({k:(tuple(A(*v)*g) if hasattr(v,'__len__') else v*g) for k,v in q.items()})
        tp=yum(.40,.75,t)
        if tp>=1: d['topla']=1
        else:
            G=Ro.from_euler('x',go,degrees=True).as_matrix();hp=p('govde')+A(*d['kok'])+G@(p('kalca')-p('govde'));q={}
            for t_,m in(('Sol',1),('Sag',-1)): hd=p('ayakb')*A(m*.95,1,1);s_=hp*A(m,1,1)+A(0,.045+.02*tp,-.075+.05*tp);h=hd if t<.30 else hd*(1-yum(.30,.42,t))+s_*yum(.30,.42,t);q[t_]=(tuple(h),70*yum(.30,.5,t))
            d['ayak']=q
        return d
    kl['take_off']=K.klip(kalk,1.4,False)
    kl['idle']=K.klip(lambda u:dict(du,kok=(0,0,.0008*S(P2*3*u)),bas=(8,6*(yum(.2,.24,u)-yum(.45,.49,u)),30*(yum(.2,.24,u)-yum(.45,.49,u))-36*(yum(.6,.64,u)-yum(.85,.89,u)))),3.);return kl
kur('guvercin',o,govde,None,klip,h=(.0022,.0015),kare=((62,14),),yakin=[((25,14),(0,-.02,.14),.17),((70,6),(0,-.075,.20),.07),((200,40),(0,.05,.14),.24)])
