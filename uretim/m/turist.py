import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from ortak_y import *
s=Kisi('turist',1.79,'male',yas=33,kas=.52,kilo=.56,boy=.55,ek={'head/head-oval':.3,'nose/nose-point-up':.3});temel(s)
def yaprak(P,ol,sd):
    """palmiye yaprağı deseni maskesi"""
    Q=P/ol+sd;I=np.floor(Q);F=Q-I-.5;h=np.abs(np.modf(np.sin((I*np.array([12.99,78.23,37.72])).sum(1)+sd)*43758.5)[0]);a=h*6.283;x=F[:,0]*np.cos(a)+(F[:,2]+F[:,1]*.5)*np.sin(a);y=-F[:,0]*np.sin(a)+(F[:,2]+F[:,1]*.5)*np.cos(a);w=.24*np.sqrt(np.clip(1-(x/.52)**2,0,1))*(.75+.25*np.cos(x*42));m=yum(w,w-.04,np.abs(y))*(np.abs(x)<.52);dm=yum(.022,.008,np.abs(y))*m;return m,dm,h
def ub(P,N,q):
    c=q['c']
    for ol,sd,r in((.105,1.3,(.02,.16,.13)),(.085,5.1,(.10,.28,.16)),(.070,9.7,(.72,.20,.10)),(.060,13.1,(.85,.55,.18))):
        m,dm,h=yaprak(P,ol,sd);r=np.array(r);w=m*(h>(.25 if ol>.08 else .55));c=kar(c,r*(.85+.3*h[:,None]),w);c=kar(c,r*1.7,dm*w*.6)
    q['c']=c*(.94+.12*q['n1'][:,None]);on=N[:,1]<-.1;q['h']=cizgi(cizgi(q['h'],s.ag('gomlek','kol',P)-.022),s.ag('gomlek','etek',P)-.018);q['h']=q['h']+on*yum(.001,-.001,np.abs(P[:,0])-.015)*.0012;return dug_sira(q,P[:,0],P[:,2],np.arange(E1+.05,s.boyun[1]-.04,.085),on,(.75,.72,.62),.006)
def sb(P,N,q): x,y,z=P[:,0],P[:,1],P[:,2];w=(N[:,0]*np.sign(x)>.5);q=cep(q,y+.0,z-(s.diz+.17),.070,.075,w,.032);q['h']=cizgi(cizgi(q['h'],y-.005,m=w),z-s.diz-.055);return q
M('gomlekm','kumas',(.62,.68,.66),ip=1700,kivrim=.006,fn=ub,kir=.04,pur=.7);M('ykm','kumas',(.40,.52,.47),ip=1700,kir=.03,pur=.7);M('sortm','kumas',onalti('c2ab84'),ip=1200,kivrim=.007,fn=sb,kir=.08)
M('ayk','deri',(.20,.21,.22),pur=.55,fn=s.ayk_boya('bag',g=(.20,.21,.22),tb=(.6,.6,.58),bagr=(.6,.35,.05),cizgi=(.6,.30,.05)));M('corapm','kumas',(.62,.62,.61),ip=2000,kir=.08)
def cb(P,N,q): z=P[:,2];q['h']=q['h']+(gur(P,220.,2,4)-.5)*.0006;return q
M('canta','kumas',onalti('2c4a63'),ip=1100,kivrim=.006,fn=cb,kir=.12);M('canta2','kumas',onalti('d0762a'),ip=1100,kir=.1);M('kayis','kumas',(.03,.035,.04),ip=1800,kir=.05);M('ferm','metal',(.4,.4,.42),pur=.35)
s.ayakkabi('spor','ayk',1400);s.corap('corapm',s.bilek+.085,350);s.alt('sort','sortm',paca=s.diz+.045,bol=(.010,.040),us=.8,hedef=1900);u=s.ust('gomlek','gomlekm',kol=.23,yaka=.010,etek_=.060,hedef=3300,bol=(.018,.026),katman=.003);E1=u['etek'];s.yakacik(u,'ykm',dik=.014,kat=.042,ac=.010,uc=.022,on=.020,n=22)
# sırt çantası
T=agac(s.hi);by=s.boyun[1];ar=indir(T,(0,.8,s.omuz[1]-.16),(0,-1,0),0)[1]
def yst(a,b,c,p,mat,r,sis=.03,n=4,ek=0):
    ks_=[]
    for t,k in((-1,.86),(-.86,.97),(-.4,1+sis),(.1,1+sis),(.55,.98),(.86,.88),(1,.66)):
        L=[]
        for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
            for q in np.linspace(0,90,n): w=math.radians(a0+q);L.append((p[0]+k*(sx*(a/2-r)+r*math.cos(w)),p[1]+(k if sy>0 else 1)*(sy*(b/2-r)+r*math.sin(w)),p[2]+t*c/2))
        ks_.append(L)
    return loft(ks_,mat,aci=75)
zc=s.omuz[1]-.215;C=[yst(.29,.145,.46,(0,ar+.082,zc),'canta',.045),yst(.225,.055,.21,(0,ar+.175,zc-.095),'canta',.022,n=3),yst(.215,.040,.12,(0,ar+.162,zc+.10),'canta2',.018,n=3)]
for z,w,yy in((zc-.01,.205,ar+.198),(zc+.145,.19,ar+.176)): C.append(boru([(-w/2,yy-.006,z),(0,yy,z+.002),(w/2,yy-.006,z)],.003,'ferm',4));C.append(kut((.008,.004,.022),(w/2-.02,yy+.001,z-.012),'canta2',0))
for sx in(-1,1): C.append(yst(.045,.10,.16,(sx*.160,ar+.075,zc-.13),'canta',.018,n=2));
C.append(boru(egri([(-.035,ar+.04,zc+.222),(-.03,ar+.045,zc+.262),(.03,ar+.045,zc+.262),(.035,ar+.04,zc+.222)],3),.006,'kayis',5));s.par(birles(C),'Spine2')
Y=[(.088,.030,zc+.20)]+[indir(T,p,d_,.006,2) for p,d_ in(((.098,.030,2.),(0,0,-1)),((.104,-.010,2.),(0,0,-1)),((.108,-.045,2.),(0,0,-1)),((.112,-.8,by-.115),(0,1,0)),((.118,-.8,by-.180),(0,1,0)),((.135,-.8,by-.260),(0,1,0)))]+[indir(T,(.8,.0,by-.335),(-1,0,0),.006,2),(.140,ar+.03,zc-.185)];Y[0]=np.array([.088,ar+.012,zc+.19]);Q=egri(Y,4);nn=np.array([np.array(T.find_nearest(Vc(p))[1]) for p in Q]);b=boru(Q,1,'kayis',profil=[(-.024,-.004),(.024,-.004),(.024,.004),(-.024,.004)],yukari=nn,aci=70);s.par(b);s.par(ayna(b))
s.bitir_kisi('skin_young_caucasian_male2.jpg',20000,'yalikent',sac='short02',sacrenk=(.16,.090,.040),sachedef=1500,kasrenk=(.10,.06,.03),goz='blue',sakal=sakalci(s,.30,(72,66,84),0),tenhedef=7000,ekyakin=[((25,6),(0,0,1.15),.42),((160,8),(0,0,1.15),.45)])
