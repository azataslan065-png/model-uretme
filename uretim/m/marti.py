import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from _kusgovde import *
yeni()
GO=dict(govde=(0,.03,.235),sirt=(0,.10,.245),boyun=(0,-.085,.275),bas=(0,-.140,.360),gaga=(0,-.228,.345),cene=(0,-.168,.348),kuyruk=(0,.185,.232),kuyrukuc=(0,.30,.22),omuz=(.040,-.045,.272),dirsek=(.155,.020,.285),bilek=(.330,-.050,.288),el=(.445,.005,.285),kalca=(.026,.045,.190),dizk=(.030,.062,.098),ayakb=(.032,.045,.016),parmak=(.032,-.010,.004))
BE=np.array([.80,.80,.79]);GR=np.array([.30,.33,.37]);SI=np.array([.018,.018,.020])
def renk(tr,u,a,c,d,g):
    o=np.ones(a.shape+(3,));
    if tr in('kuy','alt'): return o*BE
    if tr=='ort': return o*GR
    if tr in('sec','ter'): return kar2(o*GR,BE,yum(.86,.92,a))
    s=yum(.98-.62*yum(.35,1,u),1.02-.62*yum(.35,1,u),a+.06*np.abs(d))*(u>.38);q=kar2(o*GR,SI,s);n_=np.exp(-((a-.955)/.03)**2)*(u>.35)+np.exp(-((a-.80)/.05)**2)*(u>.93)*(c>.1);return kar2(q,BE,np.clip(n_,0,1))
def kar2(a,b,t): return a*(1-t[...,None])+b*t[...,None]
def govde(Y,o):
    k,e=Y.kon,Y.eli
    e((0,.030,.232),(.062,.150,.060),'Govde',.03);e((0,-.055,.236),(.058,.080,.062),'Govde',.03);k(A(0,.120,.235),A(0,.205,.232),.046,.018,'Govde',.03)
    k(A(0,-.075,.262),A(0,-.112,.318),.044,.034,'Boyun',.03);k(A(0,-.112,.318),A(0,-.142,.360),.034,.031,'Boyun2',.02);e((0,-.146,.366),(.030,.038,.030),'Bas',.012)
    # gaga
    k(A(0,-.172,.3595),A(0,-.213,.3560),.0098,.0062,'Bas',.006);k(A(0,-.215,.356),A(0,-.229,.348),.0062,.0028,'Bas',.002);k(A(0,-.168,.3515),A(0,-.216,.3465),.0082,.0046,'Cene',.002);e((0,-.212,.3435),(.0042,.0075,.0040),'Cene',.003)
    e((.0305,-.1605,.3712),(.0060,.0056,.0052),'Bas',.0015,ayna=True,op='-')
    # kanat kemik eti
    P=lambda n:A(*o[n]);k(P('omuz')-A(.02,-.015,.01),P('dirsek'),.026,.0150,'SolKol',.025,True);k(P('dirsek'),P('bilek'),.0150,.0110,'SolOnkol',.008,True);k(P('bilek'),P('el'),.0110,.0045,'SolEl',.004,True)
    k(P('kalca')+A(0,0,.018),P('dizk')+A(0,0,.012),.028,.0085,'SolBacak',.014,True);k(P('dizk')+A(0,0,.010),P('ayakb')+A(0,0,.006),.0056,.0050,'SolIncik',.003,True)
    for x,y in((-.028,-.046),(.0,-.058),(.026,-.050)): k(P('ayakb')+A(0,-.002,-.002),P('ayakb')+A(x,y,-.0115),.0058,.0032,'SolAyak',.003,True)
    k(P('ayakb')+A(0,.004,-.001),P('ayakb')+A(0,.016,-.006),.0042,.0022,'SolAyak',.002,True)
def cizim(P,N,q):
    x,y,z=P.T;ax=np.abs(x);g=gur(P,(260,60,200),3,4);c=np.ones((len(x),1))*BE*(.90+.16*g)[:,None];st=yum(.262,.275,z+.02*(g-.5))*yum(-.085,-.05,y)*(ax<.2)*yum(.215,.19,y);kn=yum(.055,.075,ax)*yum(-.75,-.2,N[:,2]);c=kar(c,GR*(.88+.24*g)[:,None],np.clip(np.maximum(st,kn),0,1))
    ga=(y<-.1775+.004*(np.abs(z-.357)<.004))*(z>.33);SR=np.array([.80,.50,.03]);c=np.where(ga[:,None],SR*(.92+.16*g)[:,None],c);kn=ga*(z<.3475)*np.exp(-((y+.211)/.0065)**2);c=kar(c,np.array([.62,.04,.02]),kn);ag=ga*np.exp(-((z-(.3535+.05*(y+.2)*-1*.0))/.0009)**2);c=kar(c,np.array([.12,.05,.02]),ag*.8);bu=ga*np.exp(-(((y+.192)/.005)**2+((z-.3605)/.0011)**2));c=kar(c,np.array([.1,.05,.02]),bu)
    ge=np.sqrt((ax-.0262)**2+(y+.1600)**2+(z-.3712)**2);c=kar(c,np.array([.50,.10,.03]),yum(.0076,.0064,ge)*(y<-.12)*(z>.35))
    b=z<.112;PE=np.array([.68,.36,.30]);c=np.where(b[:,None],PE*(.75+.5*gur(P,(300,300,500),3,2))[:,None],c);q['r']=np.where(b,.55,np.where(ga,.32,.78));pul=np.abs(np.sin(z*900))*b;q['h']=(g-.5)*.0016*(~b)*(~ga)-pul*.0003;q['c']=c;return q
M('kusg','deri',(.8,.8,.8),pur=.75,kir=.06,esk=0,fn=cizim)
def gzf(P,N,q):
    sg=np.sign(P[:,0]);m=A(.0222,-.1590,.3712);d=P-np.stack([m[0]*sg,m[1]+0*sg,m[2]+0*sg],1);d/=np.linalg.norm(d,axis=1,keepdims=True);r=np.arccos(np.clip(d[:,0]*sg*.93-d[:,1]*.36,-1,1));c=np.where((r<.50)[:,None],np.array([.006,.006,.006]),np.array([.72,.62,.22]));c=np.where((r>1.05)[:,None],np.array([.1,.02,.01]),c);q['c']=c;q['r']=.04+0*r;return q
M('goz','ekran',(.7,.6,.2),pur=.05,fn=gzf);M('perde','deri',(.66,.35,.30),pur=.55)
def ek():
    g=[kure(.0064,(s*.0222,-.1590,.3712),'goz',12) for s in(1,-1)];p=[]
    for s in(1,-1):
        a=A(.032*s,.043,.013);u=[a+A(x*s,y,-.0095) for x,y in((-.028,-.046),(-.013,-.045),(0,-.058),(.013,-.047),(.026,-.050))];bm=bmesh.new();v=[bm.verts.new(tuple(a))]+[bm.verts.new(tuple(q)) for q in u]
        for i in range(4): bm.faces.new((v[0],v[i+1],v[i+2]) if s>0 else (v[0],v[i+2],v[i+1]))
        o=ur._ob(bm,'perde',duz=False);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.002;m.offset=0;uygula(o);p.append(o)
    a=birles(g,'gozler');b=birles(p,'perde');return [a,b]
def pw(V,W,I): W[V[:,0]>0,I.ix['SolAyak']]=1;W[V[:,0]<=0,I.ix['SagAyak']]=1;return W
o=dict(GO,npri=10,nsec=15,nter=5,nc=24,nkuy=10,uca=66,lp0=.150,lp1=.235,gp=.0215,ls0=.125,ls1=.135,gs=.0300,lt=.125,c1=.095,ol=1.,ol2=1.,kuya=16,kuyg=.016,lk=.125,gk=.0230,renk=renk,kutu=((-.47,-.245,-.004),(.47,.235,.415)),ptf=(150,45,110),ptu=.0045,bz=.12,gy=-.168,mat='kusg',ek=ek,ekkemik=dict(gozler='Bas',perde=pw),tau=.0055,topla=(22,62,66),topukk=.004,boyunL=.12,
 kapali=dict(roll=66,one=-7,Kol=(0,0,72),Onkol=(0,0,-146),El=(0,0,156),elf=(-74,-62,-49,-36,-24),onf=(68,69,70,71),ony=0,ust=-70))
def klip(K):
    p=K.p;ay=lambda dz=0:{t:(tuple(p('ayakb')*A(m*.9,1,1)),0) for t,m in(('Sol',1),('Sag',-1))};ka=(1,1);du=dict(katla=ka,ayak=ay(),govde=(-6,0,0),boyun=(-4,0,0),bas=(8,0,0),kuyruk=2,yelpaze=9)
    S=math.sin;C=math.cos;PI2=2*PI;kl={}
    uc=dict(topla=1,govde=(4,0,0),boyun=(52,0,0),bas=(-46,0,0))
    kl['glide']=K.klip(lambda u:dict(uc,kok=(0,0,.010*S(PI2*u)),govde=(4+1.*S(PI2*u+.6),3.5*S(PI2*u),0),kaldir=(9+1.2*S(PI2*u+1),-5+1.5*S(PI2*u+.4),-7+2*S(PI2*u)),burk=(2,0,-2+1.5*S(PI2*u+2)),kuyruk=2*S(PI2*u+1),yelpaze=-6),3.)
    def cirp(g,f=0): return lambda u:dict(uc,kok=(0,0,-.022*g*S(PI2*u+.35)),govde=(4+2*g*S(PI2*u+1.2),0,0),kaldir=(8+34*g*C(PI2*u),-4+16*g*C(PI2*u-1.05),-6+20*g*C(PI2*u-1.55)),burk=(6*g*S(PI2*u),-5*g*S(PI2*u-.4),-13*g*S(PI2*u-.8)),uzat=16*g*max(0,S(-(PI2*u)))**1.3,sup=5*g*S(PI2*u+.5),kuyruk=4*S(PI2*u+2),yelpaze=-3)
    kl['flap']=K.klip(cirp(1.),.60)
    def kon(u):   # iniş: süzül → fren (gövde dik, kanat geniş çırpış) → değ → katla
        t=u*2.0;f=yum(0,.55,t);n=yum(1.05,1.25,t);kt=yum(1.35,1.85,t);z=.62*(1-yum(0,1.12,t));y=.75*(1-yum(0,1.12,t))**1.;w=PI2*(t-.25)/.36;g=yum(.25,.45,t)*(1-yum(1.12,1.35,t));go=4*(1-f)-46*f*(1-n)-6*n
        a=ay();inis=yum(.55,1.02,t);d=dict(katla=(kt,kt),kok=(0,y,z+.0-.014*S(PI*np.clip((t-1.1)/.3,0,1))),govde=(go,0,0),boyun=(52*(1-f)+22*f*(1-n)-4*n,0,0),bas=(-46*(1-f)+24*f*(1-n)+8*n,0,0),kaldir=tuple(A(8,-4,-6)*(1-kt)+A(30,14,18)*g*A(C(w),C(w-1),C(w-1.5))+A(14,0,0)*f*(1-kt)),burk=(14*f*(1-n),0,-10*g*S(w-.8)),kuyruk=-16*f*(1-n)+2*n,yelpaze=-20*f*(1-n)+9*kt,sup=12*f*(1-n))
        if inis<=0: d['topla']=1
        else:
            G=Ro.from_euler('x',go,degrees=True).as_matrix();hp=p('govde')+A(*d['kok'])+G@(p('kalca')-p('govde'));q={}
            for t_,m in(('Sol',1),('Sag',-1)):
                hd=p('ayakb')*A(m*.9,1,1);as_=hp*A(m,1,1)+A(0,-.045*inis,-.150*inis);h=as_*(1-n)+hd*n;h[2]=max(h[2],hd[2]);q[t_]=(tuple(h),-30*(1-n))
            d['ayak']=q
        return d
    kl['land']=K.klip(kon,2.0,False)
    kl['walk']=K.yuru(.80,.105,.030,dict(du,ayak=None),.016,3.,.004)
    def bekle(u):
        a=yum(.12,.18,u)-yum(.40,.46,u);b=yum(.52,.58,u)-yum(.84,.90,u);n=S(PI2*2*u);return dict(du,kok=(0,0,.0012*n),govde=(-6+.5*n,0,0),boyun=(-4-3*b,0,14*a-12*b),bas=(8+4*b,8*a,34*a-40*b),kuyruk=2+3*max(0,S(PI2*3*u))*(u>.6)*(u<.75))
    kl['idle']=K.klip(bekle,4.);return kl
kur('marti',o,govde,None,klip,kare=((62,14),),yakin=[((20,14),(0,-.03,.28),.30),((70,6),(0,-.12,.34),.12),((200,40),(0,.1,.28),.42)])
