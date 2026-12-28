import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
M('kasa','plastik',onalti('2a2c2f'),pur=.52,doku=2);M('acik','boya',onalti('8d8f8f'),pur=.4);M('koyu','plastik',(.016,.016,.018),pur=.5);M('kauc','kaucuk',(.02,.02,.021));M('metal','metal',(.5,.5,.52),pur=.35);M('mercek','ekran',(.010,.008,.022),pur=.05);M('karbon','plastik',(.03,.03,.033),pur=.32);M('ekran','ekran',(.004,.004,.005),pur=.1);M('kirmizi','boya',(.45,.02,.02),pur=.4);M('kablo','plastik',(.012,.012,.013))
I=[];zk=1.45
# üç ayak: çift tüplü kalın ayak
for a in(90,210,330):
    w=math.radians(a);d=np.array([math.cos(w),math.sin(w),0]);t=np.array([-d[1],d[0],0]);u=np.array([0,0,1.])
    top=d*.075+u*1.14;mid=d*.30+u*.60;bot=d*.545+u*.035
    for s in(-1,1): I.append(boru([top+t*.030*s,mid+t*.034*s],.0165,'karbon',8))
    I.append(boru([d*.255+u*.70,bot],.0155,'metal',8));I.append(boru([mid-(bot-mid)*.10,mid+(bot-mid)*.04],1,'koyu',profil=[(-.056,-.024),(.056,-.024),(.056,.024),(-.056,.024)],yukari=tuple(d)));I.append(boru([top+(top-mid)*.05,top-(top-mid)*.06],1,'koyu',profil=[(-.050,-.026),(.050,-.026),(.050,.026),(-.050,.026)],yukari=tuple(d)))
    I.append(kut((.075,.05,.034),tuple(d*.55+u*.017),'kauc',.008,rot=(0,0,a)));I.append(boru([d*.02+u*.33,d*.425+u*.30],.0085,'koyu',6))
    I.append(sil(.014,.03,tuple(mid+t*.066),'metal',8,rot=(90,0,a)))
I.append(sil(.034,.05,(0,0,.33),'koyu',10,pah=.004))
# kase ve sıvılı kafa
I.append(torna([(.05,1.10),(.095,1.12),(.102,1.15),(.102,1.175),(.085,1.185)],'koyu',20));I.append(sil(.022,.10,(0,0,1.06),'metal',10));I.append(sil(.035,.03,(0,0,1.01),'koyu',8,pah=.004))
I.append(torna([(.07,1.185),(.078,1.19),(.078,1.215),(.06,1.225)],'kasa',18));I.append(kut((.13,.15,.10),(0,0,1.265),'kasa',.012,seg=2))
for s in(-1,1): I.append(sil(.046,.026,(s*.077,0,1.268),'koyu',16,'x',pah=.004));I.append(sil(.030,.02,(s*.096,0,1.268),'kirmizi' if s>0 else 'metal',12,'x',pah=.003))
I.append(kut((.10,.34,.022),(0,-.01,1.328),'metal',.004));I.append(kut((.085,.24,.016),(0,.02,1.346),'koyu',.003))
# tutma kolları: arkaya uzanır
for s in(-1,1):
    P=[(s*.115,.02,1.262),(s*.135,.12,1.235),(s*.175,.50,1.115)];I.append(boru(P,.0088,'metal',8));q=np.array(P[2]);v=(q-np.array(P[1]));v/=np.linalg.norm(v);I.append(boru([q-v*.12,q-v*.11,q-v*.05,q,q+v*.012],[.0125,.017,.0162,.017,.012],'kauc',10))
    I.append(kut((.034,.04,.034),(s*.113,.02,1.262),'koyu',.004))
I.append(kut((.032,.055,.036),(.183,.44,1.158),'koyu',.006))
# gövde
I.append(kut((.135,.30,.175),(0,.075,zk),'kasa',.014,seg=2));I.append(kut((.145,.09,.150),(0,.235,zk-.004),'koyu',.010));I.append(kut((.11,.07,.13),(0,.305,zk-.005),'acik',.008));I.append(kut((.139,.16,.05),(0,.05,zk+.045),'acik',.004))
for i in range(5): I.append(sil(.0065,.007,(.0705,-.03+i*.028,zk-.035),'metal' if i%2 else 'koyu',6,'x'))
for i in range(4): I.append(sil(.009,.012,(-.0705,.19,zk-.05+i*.032),'metal',8,'x'))
I.append(kut((.004,.075,.048),(-.0695,.03,zk-.02),'ekran',0))
# üst tutamak, mikrofon yok; vizör
I.append(boru(egri([(0,-.055,zk+.085),(0,-.05,zk+.145),(0,-.02,zk+.165),(0,.13,zk+.165),(0,.16,zk+.145),(0,.165,zk+.085)],3),.0125,'koyu',8))
I.append(boru([(-.02,.0,zk+.16),(-.085,.0,zk+.16)],.009,'metal',6));I.append(kut((.125,.045,.085),(-.105,.03,zk+.168),'koyu',.008));I.append(kut((.105,.003,.066),(-.105,.054,zk+.168),'ekran',0))
I.append(yuzey([[(-.168,.052,zk+.127),(-.168,.052,zk+.21),(-.042,.052,zk+.21),(-.042,.052,zk+.127)],[(-.176,.118,zk+.140),(-.180,.125,zk+.224),(-.030,.125,zk+.224),(-.034,.118,zk+.140)]],'kauc',.004,aci=40))
# uzun mercek
def hal(pr,mat,n=24,**k): return torna([(r,-y) for r,y in pr],mat,n,(0,0,zk),(90,0,0),**k)
y0=-.075
for pr,m_ in (([(.045,.075),(.045,.10),(.058,.105),(.058,.15)],'metal'),([(.058,.15),(.074,.155),(.078,.165),(.078,.27),(.074,.275)],'kasa'),([(.076,.275),(.083,.278),(.083,.315),(.076,.318)],'kauc'),([(.074,.318),(.078,.322),(.084,.40),(.084,.43)],'kasa'),([(.084,.43),(.091,.433),(.091,.475),(.085,.478)],'kauc')):
    I.append(torna([(r,y) for r,y in pr],m_,22,(0,0,zk),(90,0,0)))
I.append(torna([(.0,.470),(.05,.4735),(.080,.466)],'mercek',22,(0,0,zk),(90,0,0),alt=False,ust=False))
a=[(-.108,-.076),(.108,-.076),(.108,.076),(-.108,.076)];b_=[(-.080,-.066),(.080,-.066),(.080,.066),(-.080,.066)]
I.append(yuzey([[(x,-.470,zk+z) for x,z in b_+b_[:1]],[(x,-.585,zk+z*1.05) for x,z in a+a[:1]]],'koyu',.006,aci=40))
I.append(kut((.05,.15,.07),(.092,-.215,zk-.01),'kasa',.010,seg=2));I.append(boru([(0,-.30,1.352),(0,-.30,zk-.08)],.010,'metal',6));I.append(kut((.03,.36,.014),(0,-.22,1.349),'metal',.002))
I.append(boru(egri([(.03,.34,zk-.04),(.05,.42,zk-.12),(.03,.36,1.15),(.05,.24,.85),(.06,.20,.62)],5),.007,'kablo',6))
g=birles(I,'kamera');pisir('saha_kamera','kamera',[g],2048,.003);bitir('saha_kamera','saha',6000,gor=((40,8),(215,14)),yakin=[((55,8),(0,-.05,1.45),.42)])
