import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from tekne import *
yeni();mal()
def kf(P,N,q): z=P[:,2];b=((z>.40)*(z<.55))|((z>.24)*(z<.34));q['c']=np.where(b[:,None],np.array([.80,.80,.78]),q['c']);q['r']=np.where(b,.32,q['r']);pa=yum(.55,.8,gur(P,[9,9,4],4,2));q['c']=kar(q['c'],np.array([.09,.08,.075]),pa*.35);return q
M('turuncu','kaucuk',(.80,.17,.015),kir=.4,fn=kf);M('taban','kaucuk',(.030,.030,.032),kir=.6)
T=Tasit('trafik_konisi',None);D=T.D
D.append(torna([(.150,.035),(.150,.050),(.138,.066),(.132,.075),(.112,.225),(.110,.236),(.1095,.240),(.097,.345),(.0955,.35),(.088,.398),(.0865,.40),(.068,.55),(.0665,.552),(.040,.735),(.034,.748),(.027,.75),(.024,.742),(.040,.60),(.118,.06)],'turuncu',40,alt=False,ust=False,aci=50))
pb=cek(yv([(-.21,-.21),(.21,-.21),(.21,.21),(-.21,.21)],.05,4),.032,'taban',(0,0,.024),pah=.007,seg=2);D.append(pb);D+=[kut((.07,.07,.012),(a*.16,b*.16,.006),'taban',.003) for a in(-1,1) for b in(-1,1)]
T.bitir(8000,atlas=2048,pahr=.002,yakin=[((25,18),(0,0,.4),.3)])
