import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
def yat(P,N,q):
    c,h=q['c'],q['h'];x=np.abs(P[:,0]);dk=np.exp(-((x-.188)/.0016)**2)+np.exp(-((x-.180)/.0016)**2);h=h-dk*.0008;c=c*(1-.18*dk)[:,None];return dict(c=c,h=h+np.sin(P[:,1]*11+gur(P,3.,2,4)*7)*.0016)
M('alu','metal',(.70,.71,.72),pur=.33,firca='y');M('bez','kumas',onalti('e2570e'),fn=yat,ip=900,kivrim=.004);M('kemer','kumas',(.03,.03,.034),ip=1500);M('toka','plastik',(.03,.03,.03),pur=.35);M('tutma','kaucuk',(.025,.025,.027));M('mafsal','plastik',(.10,.10,.11),pur=.45)
L=2.0;x0=.235;zk=.165;I=[]
for s in(-1,1):
    I.append(sil(.0165,L-.02,(s*x0,0,zk),'alu',10,'y'))
    for e in(-1,1):
        P=[(s*x0,e*(L/2-a),zk) for a in(.0,.012,.066,.12,.132)];I.append(boru(P[::e],[.0155,.0212,.0200,.0212,.0170][::e],'tutma',8))
    I.append(kut((.045,.085,.046),(s*x0,0,zk),'mafsal',.008));I.append(sil(.010,.052,(s*x0,0,zk),'alu',6,'x'))
    for y in(-.62,.62):
        I.append(boru(egri([(s*x0,y-.045,zk-.010),(s*x0,y-.042,.040),(s*x0,y-.026,.016),(s*x0,y+.026,.016),(s*x0,y+.042,.040),(s*x0,y+.045,zk-.010)],2),.0085,'alu',5));I.append(kut((.022,.050,.014),(s*x0,y,.007),'tutma',0))
        I.append(kut((.040,.028,.040),(s*x0,y+.045,zk),'mafsal',0));I.append(kut((.040,.028,.040),(s*x0,y-.045,zk),'mafsal',0))
for y in(-.62,.62): I.append(sil(.0075,2*x0,(0,y+.045,zk-.035),'alu',6,'x'))
# sarkan yatak: borulara sarılı
G=[]
for v in np.linspace(-.80,.80,10):
    r=[]
    for u in np.linspace(-1,1,9):
        x=u*x0;sa=.030*(1-u**4)+.006*math.sin(v*7+u*2)*(1-u*u);r.append((x,v,zk+.0175-sa))
    ek=[( -x0-.0175,v,zk),(-x0,v,zk-.0185)];G.append([ek[1],ek[0]]+r+[(x0+.0175,v,zk),(x0,v,zk-.0185)])
I.append(yuzey(G,'bez',.004,aci=80))
for y in(-.48,.02,.50):
    p=[(-x0-.021,zk-.002),(-x0-.010,zk+.0205),(-.15,zk+.012),(-.07,zk-.002),(0,zk-.0045),(.07,zk-.002),(.15,zk+.012),(x0+.010,zk+.0205),(x0+.021,zk-.002)]
    I.append(yuzey([[(x,y-.024,z) for x,z in p],[(x,y+.024,z) for x,z in p]],'kemer',.003,aci=80))
    I.append(kut((.062,.056,.012),(.0,y,zk+.004),'toka',.003));I.append(kut((.036,.030,.005),(.0,y,zk+.0115),'mafsal',0))
g=birles(I,'sedye');pisir('saha_sedye','sedye',[g],2048,.002);bitir('saha_sedye','saha',2500,gor=((35,16),(120,30)),yakin=[((20,25),(.1,-.7,.15),.30)])
