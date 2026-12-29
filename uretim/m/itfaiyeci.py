import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from ortak_y import *
s=Kisi('itfaiyeci',1.82,'male',yas=37,kas=.72,kilo=.54,boy=.55,ek={'head/head-rectangular':.3});temel(s);R=onalti('8d7748')
def bant(q,m,u):
    """sarı-gümüş-sarı bant"""
    q['c']=kar(q['c'],np.array([.75,.80,.05]),m*yum(.0385,.0375,np.abs(u)));q=reflektor(q,m*yum(.0155,.0145,np.abs(u)));q['h']=cizgi(cizgi(q['h'],np.abs(u)-.0385,m=m),np.abs(u)-.0155,m=m);return q
def ub(P,N,q):
    x,y,z=P[:,0],P[:,1],P[:,2];on=N[:,1]<-.1;t,k=s.kolT(P);g=1.-k
    g=g*yum(.262,.258,np.abs(x));q=bant(q,g,z-(s.omuz[1]-.20));q=bant(q,g,z-(ETK+.085));q=bant(q,1.*k,t-.40)
    d=np.abs(x)-.035;q['h']=q['h']+on*yum(.001,-.001,d)*.0022;q['h']=cizgi(q['h'],np.abs(x)-.030,m=on)
    for sx in(-1,1): q=cep(q,x*sx-.150,z-ETK-.215,.070,.075,on*g,.05)
    dr=np.clip(yum(s.omuz[1]-.045,s.omuz[1]-.043,z)*g+yum(.055,.053,s.ag('ceket','kol',P)),0,1);q['c']=kar(q['c'],np.array([.03,.03,.032]),dr);return q
def pb(P,N,q):
    q=pantolon_boya(s)(P,N,q);z=P[:,2];q=bant(q,np.ones(len(z)),z-s.diz+.20);dz=yum(.075,.073,np.abs(z-s.diz-.02))*(N[:,1]<-.1)*yum(.075,.073,np.abs(np.abs(P[:,0])-s.fx));q['c']=kar(q['c'],np.array([.03,.03,.032]),dz);q['h']=q['h']+dz*.0015;return q
M('ceketm','kumas',R,ip=700,kivrim=.008,fn=ub,kir=.25,pur=.85);M('pantm','kumas',R,ip=700,kivrim=.008,fn=pb,kir=.3,pur=.85);M('ykm','kumas',(.03,.03,.032),ip=800);M('kask','boya',onalti('b5121b'),pur=.22,esk=.25,kir=.2,altrenk=(.05,.02,.02));M('vizor','ekran',(.10,.075,.03),pur=.05);M('siyahp','plastik',(.02,.02,.022),pur=.4)
bot(s,renk=(.022,.021,.02),hedef=1300,boyun_=.26);s.alt('pant','pantm',paca=s.bilek+.105,bol=(.030,.030),us=.45,hedef=2100,kare=34,bukul=.3);u=s.ust('ceket','ceketm',kol=s.kollen-.004,yaka=.016,etek_=.150,hedef=3900,bol=(.028,.026),acil=.02,katman=.006,bukul=.3);ETK=u['etek'];s.yakacik(u,'ykm',dik=.050,kat=0)
# itfaiye kaskı
b=s.bas();c=(0,b['cy']+.004,b['kas']+.016);rx,ry=b['rx']+.028,b['ry']+.028;H=b['tp']-c[2]+.042;n=30;A=np.arange(n)/n*2*PI
def r(k,z,ek=0): return [(math.sin(a)*(rx*k+ek*(1+.1*abs(math.sin(a)))),c[1]-math.cos(a)*(ry*k+ek+(.045*max(0,-math.cos(a))**2+.010*max(0,math.cos(a))**2)*(ek>0)),c[2]+z-(.030*max(0,-math.cos(a))**2 if ek>0 else 0)) for a in A]
L=[yuzey([r(1,0,.030),r(1,.006,.032),r(1.0,.016)]+[r(math.cos(t),.016+(H-.016)*math.sin(t)) for t in(.25,.5,.75,1.,1.25,1.45)]+[[(0,c[1],c[2]+H)]*n],'kask',.004,kapaliv=True,aci=50)]
P=[(0,c[1]-ry*math.cos(t),c[2]+.016+(H-.012)*math.sin(t)) for t in np.linspace(1.02,PI-.15,12)];L.append(boru(P,1,'kask',profil=[(-.012,-.004),(-.006,.013),(.006,.013),(.012,-.004)],yukari=np.array([[0,p[1]-c[1],p[2]-c[2]] for p in P])))
an=np.linspace(-1.15,1.15,13);kb=lambda z:math.sqrt(max(.05,1-((z-.016)/(H-.012))**2))
L.append(yuzey([[(math.sin(a)*(rx*kb(z)+.013),c[1]-math.cos(a)*(ry*kb(z)+.018+.006*(1-j)),c[2]+z) for a in an] for j,z in((0,.034),(.33,.058),(.66,.082),(1,.104))],'vizor',.0028))
zr=.122;L.append(koy(birles([torna([(.024,0),(.022,.005),(.010,.008),(0,.0085)],'altin',10),torna([(.012,.006),(.010,.010),(0,.011)],'metal',10)]),(0,c[1]-ry*kb(zr)-.001,c[2]+zr),(math.degrees(math.atan2(1,ry*(kb(zr-.004)-kb(zr+.004))/.008)),0,0)))
for sx in(-1,1): L.append(sil(.014,.016,(sx*(rx+.010),c[1]-.055,c[2]+.050),'siyahp',10,'x',pah=.003));L.append(boru(s.disari(egri([(sx*(rx-.002),c[1]-.01,c[2]+.0),(sx*(b['rx']+.004),bl(kulak(s,1))[1]-.020,c[2]-.10),(sx*.045,s.goz()[1]+.035,s.goz()[2]-.108),(0,s.goz()[1]+.030,s.goz()[2]-.122)],3)),1,'siyahp',profil=[(-.009,-.001),(.009,-.001),(.009,.0015),(-.009,.0015)],yukari=(0,-1,0)))
L.append(yuzey([[(math.sin(a)*(rx+.004),c[1]-math.cos(a)*(ry+.006+j*.012),c[2]-.012-j*.085) for a in np.linspace(PI-1.15,PI+1.15,9)] for j in(0,.5,1)],'ykm',.003));s.par(birles(L),'Head')
s.bitir_kisi('skin_middleage_caucasian_male.jpg',20000,'yalikent',sac=None,sakal=sakalci(s,.4,(54,48,48),.03),tenhedef=5800,ekyakin=[((25,6),(0,0,1.15),.48),((160,8),(0,0,1.5),.4)])
