import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from tekne import *
yeni();mal()
M('beyaz','boya',(.74,.75,.75),pur=.3,kir=.2);M('gri','boya',(.20,.21,.22),pur=.4,kir=.3);M('led','isik',(.9,.95,1.),isik=(1.,1.05,1.1));M('mavi','boya',(.03,.22,.42),pur=.3);M('raf','metal',(.6,.61,.62),pur=.35)
C=dict(kola=(.42,.02,.02),porta=(.80,.32,.02),su=(.45,.62,.72),limo=(.50,.60,.06),ayran=(.78,.78,.74),cay_=(.45,.18,.03),yes=(.03,.32,.10),mor=(.22,.04,.30))
for k,c in C.items(): M('i_'+k,'ekran',c,pur=.16)
def kt(P,N,q): z=P[:,2];return q
T=Tasit('market_dolabi',None);D=T.D;W,L,H=.94,.36,2.05
D+=[kut((2*W,.05,H-.12),(0,L-.025,H/2+.06),'beyaz',.004),kut((2*W,2*L,.24),(0,0,.20),'gri',.01),kut((2*W,2*L,.26),(0,0,H-.13),'beyaz',.015),kut((2*W-.04,.02,.20),(0,-L-.005,H-.13),'mavi',.006)]+[kut((.05,2*L,H-.12),(q*(W-.025),0,H/2+.06),'beyaz',.006) for q in(-1,1)]+[kut((.06,.05,.05),(a*(W-.1),b*(L-.08),.04),'siyah',.01) for a in(-1,1) for b in(-1,1)]
D+=[kut((1.6,.012,.018),(0,-L-.004,.13+i*.035),'siyah',.0) for i in range(5)]+[kut((.03,.03,1.42),(q*(W-.07),-L+.09,1.05),'led',.004) for q in(-1,1)]+[kut((1.7,.06,.02),(0,-L+.12,H-.27),'led',0)]
Z=(.34,.68,1.02,1.36);rg=np.random.default_rng(2);ks=list(C)
for z in Z: D.append(kut((2*W-.12,.52,.018),(0,.04,z),'raf',0));D.append(kut((2*W-.12,.012,.045),(0,-.225,z+.008),'beyaz',.002))
def sise(x,y,z,m,h,r_): return torna([(r_*.95,0),(r_,h*.60),(r_*.40,h*.86),(r_*.38,h*.93),(r_*.46,h*.935),(r_*.42,h),(0,h)],m,7,(x,y,z),alt=False,aci=50)
def kutu_(x,y,z,m): return torna([(.026,0),(.032,.01),(.032,.105),(.026,.118),(0,.116)],m,7,(x,y,z),alt=False)
for r,z in enumerate(Z):
    x=-W+.13;k=r*2
    while x<W-.10:
        m='i_'+ks[k%len(ks)]
        for i in range(3):
            if x>W-.10: break
            for j in range(1):
                if rg.random()<.07: continue
                if r==0: D.append(sise(x,-.15+j*.13,z+.009,m,.31,.048))
                elif r in(1,2): D.append(sise(x,-.16+j*.11,z+.009,m,.235,.034))
                else: D.append(kutu_(x,-.16+j*.11,z+.009,m));D.append(kutu_(x,-.16+j*.11,z+.129,m)) if j==0 else 0
            x+=.104 if r==0 else .078 if r<3 else .072
        k+=1;x+=.012
# sürgülü/menteşeli iki cam kapı (ayrı parça)
for q,n in((-1,'sol'),(1,'sag')):
    xm=q*(W/2-.012);w=W-.05;zc=1.075;h=1.50;K=[kut((.045,.035,h),(xm+s*(w/2-.0225),-L-.022,zc),'gri',.004) for s in(-1,1)]+[kut((w,.035,.05),(xm,-L-.022,zc+s*(h/2-.025)),'gri',.004) for s in(-1,1)]+[boru([(q*.055,-L-.04,.85),(q*.055,-L-.075,.88),(q*.055,-L-.075,1.32),(q*.055,-L-.04,1.35)],.010,'krom',6)]
    nm='kapi_sag' if q<0 else 'kapi_sol';o=ek_pisir(T,nm,K,(q*(W-.03),-L-.022,0),512);g=kut((w-.08,.008,h-.09),(xm,-L-.022,zc),'cam',0);g.name=nm+'_cam';g.data.transform(Mt.Translation((-q*(W-.03),L+.022,0)));g.data.materials[0]=cammat('camk'+n,(.75,.82,.84),.10,.03);g.parent=o
T.bitir(8000,pahr=.003,yakin=[((18,8),(0,-.3,1.1),.95)])
