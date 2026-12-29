import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from tekne import *
yeni();mal()
def sr(P,N,q): x,y,z=P.T;b=(z<.42)*(z>.06);s=np.floor((z+np.where(np.abs(N[:,0])>.5,y,x))/.09)%2==0;q['c']=np.where((b*s)[:,None]>0,np.array([.02,.02,.02]),np.where((b*~s)[:,None]>0,np.array([.75,.50,.02]),q['c']));return q
M('mavi','boya',(.02,.10,.32),pur=.35,kir=.6,esk=.35,fn=sr);M('kol','boya',(.70,.45,.02),pur=.4,kir=.7,esk=.4);M('celik','metal',(.42,.43,.44),pur=.4,kir=.7)
T=Tasit('arac_lifti',None);D=T.D;X=1.62;H=2.85
for q in(-1,1):
    # C profil sütun (içe açık)
    D.append(cek([(q*(X+.16),-.15),(q*(X+.16),.15),(q*(X-.10),.15),(q*(X-.10),.10),(q*(X-.085),.10),(q*(X-.085),.135),(q*(X+.145),.135),(q*(X+.145),-.135),(q*(X-.085),-.135),(q*(X-.085),-.10),(q*(X-.10),-.10),(q*(X-.10),-.15)],H,'mavi',(0,0,H/2+.02)))
    D+=[kut((.50,.52,.02),(q*(X+.03),0,.010),'mavi',.004)]+[sil(.014,.03,(q*(X+a),b,.035),'krom',6) for a in(-.17,.23) for b in(-.21,.21)]+[yan([(b*.15,.02),(b*.25,.02),(b*.15,.24)],q*(X+.10),q*(X+.115),'mavi') for b in(-1,1)]
    D+=[kut((.30,.34,.03),(q*(X+.03),0,H+.03),'mavi',.005),sil(.030,H-.15,(q*(X+.05),0,H/2),'krom',12),boru([(q*(X+.02),.09,.1),(q*(X+.02),.09,H-.05)],.007,'celik',5)]
    zc=.52   # taşıyıcı
    D.append(kut((.17,.22,.62),(q*(X-.03),0,zc+.10),'celik',.008));D.append(kut((.05,.36,.16),(q*(X-.145),0,zc-.12),'kol',.008));D.append(kut((.02,.10,.42),(q*(X-.13),0,zc+.24),'siyah',.004))
    for a in(-1,1):   # teleskopik kollar
        p0=np.array([q*(X-.17),a*.13,zc-.14]);yn=np.array([-q*.62,a*.78,0]);yn/=np.linalg.norm(yn);p1=p0+yn*.62;p2=p0+yn*1.02;pf=lambda w,h:[(-w,-h),(w,-h),(w,h),(-w,h)]
        D+=[sil(.045,.20,tuple(p0),'celik',12),boru([p0,p1],1,'kol',profil=pf(.05,.045),yukari=(0,0,1)),boru([p1-yn*.05,p2],1,'celik',profil=pf(.038,.033),yukari=(0,0,1)),sil(.032,.12,tuple(p2+[0,0,.04]),'celik',12),sil(.062,.028,tuple(p2+[0,0,.115]),'siyah',18,pah=.005),sil(.02,.14,tuple(p0+yn*.10+[0,0,.05]),'krom',8)]
D+=[kut((2*X+.30,.18,.07),(0,0,H+.075),'mavi',.008),kut((2*X-.2,.30,.03),(0,0,.018),'kol',.006) if 0 else kut((2*X-.24,.26,.022),(0,0,.011),'celik',.006),sil(.02,2*X-.14,(0,-.12,H-.05),'siyah',8,'x')]
# hidrolik ünite, kumanda kutusu, hortum
x=X+.16;D+=[kut((.10,.20,.10),(x+.05,-.02,1.55),'siyah',.01),sil(.075,.24,(x+.12,-.02,1.74),'siyah',16,pah=.01),kut((.13,.24,.36),(x+.09,-.02,1.28),'siyah',.02),kut((.10,.16,.24),(x+.05,-.02,2.08),'kol',.012),sil(.020,.02,(x+.107,-.05,2.12),'stop',12,'x'),sil(.020,.02,(x+.107,.02,2.12),'far',12,'x'),boru([(x+.07,.06,1.545),(x+.12,.12,1.50),(x+.16,.16,1.36)],.009,'krom',6),kure(.018,(x+.165,.165,1.35),'siyah',8),boru(egri([(x+.05,.05,1.50),(x+.03,.12,1.7),(x+.02,.13,2.4),(x-.05,.13,H-.02)],4),.010,'siyah',6)]
T.bitir(8000,dilim=2.0,pahr=.004,yakin=[((25,12),(1.2,0,.6),1.0),((60,8),(1.7,0,1.7),.7)])
