import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from ortak_y import *
s=Kisi('yasli_kadin',1.60,'female',yas=72,kas=.36,kilo=.68,boy=.42,ek={'nose/nose-hump-incr':.25,'chin/chin-prominent-incr':.2});temel(s)
def cicek(P,ol,sd,ren,zem):
    """dağınık çiçek deseni: 3B hücrelerde yapraklı daireler"""
    c=np.tile(np.array(zem,np.float32),(len(P),1));Q=P/ol
    for k,(rr,bo) in enumerate(((ren[0],.42),(ren[1],.30),(ren[2],.20))):
        S=Q*(1+k*.55)+k*7.3+sd;I=np.floor(S);F=S-I;h=np.modf(np.sin((I*np.array([12.99,78.23,37.72])).sum(1)+k)*43758.5)[0];h=np.abs(h);m=np.stack([.35+.3*h,.35+.3*np.modf(h*7.1)[0],.35+.3*np.modf(h*13.7)[0]],1);d=F-m;r=np.linalg.norm(d,axis=1);a=np.arctan2(d[:,2]+d[:,1]*.4,d[:,0]);R=bo*(.78+.22*np.abs(np.cos(a*2.5+h*6)))*(h>.18);c=kar(c,np.array(rr),yum(R,R-.05,r));c=kar(c,np.array(ren[3]),yum(R*.34,R*.34-.05,r)*(h>.18))
    return c
def bb(P,N,q): e=s.ag('bas','yaka',P) if 0 else None;c=cicek(P,.040,3,((.55,.03,.06),(.62,.24,.05),(.05,.16,.10),(.75,.55,.12)),(.70,.66,.58));k=TB.query(P)[0];c=kar(c,np.array([.40,.03,.05]),yum(.012,.011,k));q['c']=c*(.94+q['n1'][:,None]*.12);return q
def hb(P,N,q):
    a,b,k=[s.ag('hirka',j,P) for j in('yaka','etek','kol')];u,v=duz2(P,N);rb=np.maximum(np.maximum(yum(.034,.032,a),yum(.05,.048,b)),yum(.05,.048,k));ha=np.abs(np.sin(u*PI/.009+np.sin(v*PI/.030)*.8));q['h']=q['h']+(ha*(1-rb)*.0012+np.sin(u*2*PI/.006)*rb*.0006);q['c']=q['c']*(.80+.28*ha)[:,None];return dug_sira(q,P[:,0]-.045,P[:,2],np.arange(s.hip-.02,s.omuz[1]-.10,.10),N[:,1]<-.05,(.05,.03,.03),.009)
def eb(P,N,q): q['c']=cicek(P,.055,9,((.10,.05,.16),(.16,.06,.10),(.05,.07,.12),(.3,.22,.25)),(.030,.030,.042))*(.9+q['n1'][:,None]*.2);q['h']=cizgi(q['h'],s.ag('etek','etek',P)-.03);return q
M('basm','kumas',(.7,.66,.58),ip=1800,kivrim=.003,fn=bb,kir=.03,pur=.62);M('hirkam','orgu',onalti('6d2b3b'),ip=900,kivrim=.004,fn=hb,kir=.05);M('etekm','kumas',(.03,.03,.04),ip=1400,kivrim=.007,fn=eb,kir=.08);M('bluzm','kumas',(.50,.46,.40),ip=1600,kivrim=.004,kir=.04);M('corapm','kumas',(.17,.11,.08),ip=2200,kivrim=.0,kir=.06)
M('ayk','deri',(.018,.016,.016),pur=.5,fn=s.ayk_boya('duz',g=(.018,.016,.016),tb=(.02,.02,.02),tabh=.012))
s.ayakkabi('duz','ayk',1200,alt='shoes03');s.corap('corapm',s.diz+.02,500);s.uzunetek('etek','etekm',boy=s.hip-.17,acil=.085,hedef=2000);s.ust('bluz','bluzm',kol=.05,yaka=.012,etek_=0,alt=.02,hedef=1100,bol=(.012,.014),katman=.004)
u=s.ust('hirka','hirkam',kol=s.kollen-.006,yaka=.006,etek_=.24,hedef=3300,bol=(.020,.022),on=.045,acil=.045,katman=.010,kare=40)
# çiçekli başörtüsü: yüz ovalinin dışı, boyun ve omuz üstü
g=s.goz();h=s.E['Head'];v0=s.V0[:13380];hw=s.W[:13380,mh.SIRA.index('Head')];nw=s.W[:13380,mh.SIRA.index('Neck')];gm=np.array([0,(g[2]-.030)]);ek_=lambda V:np.sqrt((V[:,0]/.066)**2+((V[:,1]-gm[1])/np.where(V[:,1]>gm[1],.088,.092))**2)
def fb_(V):
    yz=(ek_(V)-1)*.075;yz=np.where(V[:,2]>h[2]+np.interp(V[:,1],[g[2]-.095,g[2]-.055],[.062,.012]),yz,9.);om=np.interp(np.abs(V[:,0]),[0,.10,.16],[-.10,-.085,-.03]);al=V[:,1]-(s.boyun[1]+om+np.where(V[:,2]>s.boyun[2],-.035,0));return np.where(np.abs(V[:,0])<.150,np.minimum(yz,al),-9.)
o=kabuk(s,'bas','basm',fb_,lambda V:np.where(V[:,1]>g[2]-.02,.011,np.interp(V[:,1],[s.boyun[1]-.03,s.boyun[1]+.05,g[2]-.09,g[2]-.02],[.036,.014,.007,.009])),26);v=ks(o)
from scipy.spatial import cKDTree
benzet(o,[s.carp]+s.alt_,tut=np.maximum(yum(g[2]+.01,g[2]+.05,v[:,1]),yum(.016,.004,np.abs(fb_(v))*(v[:,1]>s.boyun[1]+.02)+(v[:,1]<=s.boyun[1]+.02))),kare=26,bol=BOL,sert=10,bukul=.04);disa_it(o,[s.carp],.006,2);bm=bmesh.new();bm.from_mesh(o.data);TB=cKDTree(np.array([x.co for x in bm.verts if x.is_boundary]));bm.free();s.gizle|=(fb_(v0)>.014)|((hw>.5)&(v0[:,2]<h[2]-.03)&(v0[:,1]>s.boyun[1]+.03))
ku=(hw>.5)&(np.abs(v0[:,0])>.064)&(v0[:,2]<h[2]+.045)&(v0[:,1]>s.boyun[1]+.03);s.gizle|=ku;s._son(o,2400,.003,.010);kn=np.array([0,-(h[2]+.082),g[2]-.142]) ;T=agac(o);p=indir(T,(0,-.6,s.boyun[1]+.028),(0,1,0),-.002);s.par(birles([kure(.017,tuple(p),'basm',9,s=(1.15,.8,.85)),yuzey([[(sx,p[1]-.006-abs(t)*.004,p[2]-.004-t*.075) for sx in(-.008-t*.022,-.0-t*.030)] for t in(0,.4,.8,1)],'basm',.003),yuzey([[(sx,p[1]-.007-abs(t)*.004,p[2]-.004-t*.066) for sx in(.008+t*.034,.0+t*.012)] for t in(0,.4,.8,1)],'basm',.003)]),'Neck')
s.bitir_kisi('skin_old_caucasian_female.jpg',20000,'yalikent',sac=None,kas='eyebrow001',kasrenk=(.14,.12,.11),kasc=.8,kirp='eyelashes03',tenhedef=5200,ekyakin=[((25,6),(0,0,1.10),.42),((160,8),(0,0,1.1),.5)])
