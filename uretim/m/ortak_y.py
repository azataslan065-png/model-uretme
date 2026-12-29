# Yalıkent insanları için ortak malzeme ve başlıklar
from kisi import *
def temel(s):
    M('metal','metal',(.62,.62,.63),pur=.28);M('altin','metal',(.80,.58,.24),pur=.3);M('lastik','kaucuk',(.02,.02,.022),pur=.55);M('cam_s','ekran',(.01,.012,.016),pur=.08);M('siyahp','plastik',(.02,.02,.022),pur=.35);M('deri_k','deri',(.022,.02,.019),pur=.4)
def kep(s,mk,mb,ms,altin='altin'):
    """polis kasketi: geniş tabla, bant, parlak siperlik, yazısız arma"""
    b=s.bas();c=(0,b['cy'],b['kas']+.016);rx,ry=b['rx']+.010,b['ry']+.012;n=26;A=np.arange(n)/n*2*PI
    def r(kx,z,oy=0,eg=0,egy=0): return [(math.sin(a)*(rx+kx),c[1]-math.cos(a)*(ry+kx)+oy,c[2]+z+eg*math.cos(a)) for a in A]
    band=yuzey([r(0,0),r(.001,.018,0,.004),r(.002,.040,0,.008)],mb,kapaliv=True,aci=70)
    tab=yuzey([r(.002,.040,0,.008),r(.020,.052,0,.016),r(.036,.066,.0,.022),r(.034,.076,0,.020),r(.018,.081,0,.014),r(-.02,.084,0,.008),r(-.05,.0835,0,.003),[(0,c[1],c[2]+.082)]*n],mk,kapaliv=True,aci=60)
    an=np.linspace(-1.12,1.12,13);G=[]
    for t in np.linspace(0,1,4): G.append([(math.sin(a)*(rx+.002+t*.012*math.cos(a)),c[1]-math.cos(a)*(ry+.002)-t*.052*math.cos(a)**.8,c[2]+.006-t*.030*math.cos(a)-.004*t) for a in an])
    sip=yuzey(G,ms,.0028,aci=60);ks_=boru([(math.sin(a)*(rx+.004),c[1]-math.cos(a)*(ry+.005),c[2]+.014) for a in an],.0026,altin,5)
    ar=birles([torna([(.015,0),(.014,.004),(.006,.006),(0,.0065)],altin,8,(0,c[1]-ry-.022,c[2]+.052),(68,0,0)),torna([(.008,.004),(.007,.008),(0,.009)],'metal',10,(0,c[1]-ry-.022,c[2]+.052),(68,0,0))])
    return s.par(birles([band,tab,sip,ks_,ar]),'Head')
def kask_sert(s,mat,mb='siyahp',kenar_=.018,siper=.05,yuk=.0):
    """şantiye bareti"""
    b=s.bas();c=(0,b['cy']+.004,b['kas']+.020+yuk);rx,ry=b['rx']+.022,b['ry']+.022;H=b['tp']-c[2]+.032;n=28;A=np.arange(n)/n*2*PI
    def r(k,z,ek=0): return [(math.sin(a)*(rx*k+ek),c[1]-math.cos(a)*(ry*k+ek+siper*max(0,math.cos(a))**3*(ek>0)),c[2]+z-(.010*max(0,math.cos(a))**2 if ek>0 else 0)) for a in A]
    G=[r(1,.004,kenar_),r(1,.009,kenar_+.001),r(1.0,.016)]+[r(math.cos(t),.016+(H-.016)*math.sin(t)) for t in(.25,.5,.75,1.,1.25,1.45)]+[[(0,c[1],c[2]+H)]*n];k=yuzey(G,mat,.003,kapaliv=True,aci=50);L=[k]
    P=[(0,c[1]-ry*math.cos(t)*1.0*(1 if 1 else 0),c[2]+.016+(H-.010)*math.sin(t)) for t in np.linspace(.35,PI-.35,13)];L.append(boru(P,1,mat,profil=[(-.013,-.004),(-.009,.006),(.009,.006),(.013,-.004)],yukari=np.array([[0,p[1]-c[1],p[2]-c[2]] for p in P])))
    for sx in(-1,1): L.append(boru([(sx*.030*1,c[1]-ry*math.cos(t)*.97,c[2]+.016+(H-.016)*math.sin(t)*.965) for t in np.linspace(.5,PI-.5,9)],1,mat,profil=[(-.006,-.004),(-.004,.004),(.004,.004),(.006,-.004)],yukari=np.array([[sx*.02,-math.cos(t),math.sin(t)] for t in np.linspace(.5,PI-.5,9)])))
    k2=bl(kulak(s,1))
    for sx in(-1,1): L.append(boru(s.disari(egri([(sx*(rx-.006),c[1]-.01,c[2]+.01),(sx*(b['rx']+.004),k2[1]-.022,k2[2]-.02),(sx*.045,s.goz()[1]+.035,s.goz()[2]-.108),(0,s.goz()[1]+.030,s.goz()[2]-.122)],3)),1,mb,profil=[(-.007,-.001),(.007,-.001),(.007,.001),(-.007,.001)],yukari=(0,-1,0)))
    return s.par(birles(L),'Head')
def apolet(s,mat,ma='metal',T=None):
    T=T or agac(s.hi)
    for sx in(-1,1):
        P=[indir(T,(sx*x,.004,2.),(0,0,-1),.0035,2.) for x in np.linspace(.082,s.omuz[0]-.012,6)];s.par(boru(P,1,mat,profil=[(-.021,-.0015),(.021,-.0015),(.021,.0025),(-.021,.0025)],yukari=(0,0,1)),None);p=P[1]+np.array([0,0,.004]);s.par(sil(.005,.003,tuple(p),ma,8),None)
def rozet(s,x,z,mat='altin',T=None): 
    T=T or agac(s.hi);o=dugme(T,(x,-.6,z),.014,mat,n=8,kal=.004);s.par(o);s.par(dugme(T,(x,-.6,z),.0075,'metal',n=10,kal=.0095))

def bot(s,mat='bot',hedef=1500,renk=(.02,.017,.015),boyun_=0,alt='shoes04',tb=(.02,.02,.02)):
    M(mat,'deri',renk,pur=.5,fn=s.ayk_boya('bag',g=renk,tb=tb,bagr=(.05,.04,.03),tabh=.022),kir=.3);o=s.ayakkabi('bot',mat,hedef,alt=alt)
    if boyun_:
        f=lambda V:np.where(s.gv,np.minimum(s.bilek+boyun_-V[:,1],V[:,1]-(s.bilek-.03)),-9.);s.siki('konc',mat,f,.012,500,6)
    return o
def pantolon_boya(s,kargo=True,dz=1.):
    def pb(P,N,q):
        x,y,z=P[:,0],P[:,1],P[:,2];w=(N[:,0]*np.sign(x)>.5);q['h']=cizgi(q['h'],y-.005,m=w)
        if kargo: q=cep(q,y+.0,z-(s.diz+.15),.075,.09,w,.04)
        else: q['h']=cizgi(q['h'],np.abs(np.abs(x)-s.fx),.0012,.0010*dz,(N[:,1]<-.5)*(z<.85))
        on=N[:,1]<-.3;u=np.abs(x)-.095-(s.hip+.02-z)*.25;q['h']=cizgi(q['h'],u,.0014,.0014,on*(np.abs(z-s.hip-.02)<.06));return q
    return pb
def kot(P,N,q):
    n=gur(P,(900,900,60),2,31);z=P[:,2];q['c']=q['c']*(.75+n*.5)[:,None]*(1+.9*np.exp(-((z-.72)/.16)**2)*(N[:,1]<-.2)*(q['n1']-.2))[:,None];return q
