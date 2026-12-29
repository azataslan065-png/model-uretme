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
    if r==0: continue
    x=-W+.13;k=r*2
    while x<W-.10:
        m='i_'+ks[k%len(ks)]
        for i in range(3):
            if x>W-.10: break
            for j in range(1):
                if rg.random()<.10: continue
                if r==0: D.append(sise(x,-.15+j*.13,z+.009,m,.31,.048))
                elif r in(1,2): D.append(sise(x,-.16+j*.11,z+.009,m,.235,.034))
                else: D.append(kutu_(x,-.16+j*.11,z+.009,m));D.append(kutu_(x,-.16+j*.11,z+.129,m)) if j==0 else 0
            x+=.104 if r==0 else .078 if r<3 else .072
        k+=1;x+=.012
# açık (kapaksız) duvar tipi dolap: öne çıkan alt hazne, yan cam panolar, fiyat rayları, gece perdesi kasası
D+=[yan(yv([(-L-.02,.32),(-L-.30,.36),(-L-.30,.62),(-L-.26,.66),(-L-.24,.62),(-L-.24,.42),(-L-.02,.38)],[0,.03,.02,.01,.01,.03,0]),-W,W,'beyaz',pah=.0),kut((2*W,.30,.26),(0,-L-.15,.21),'gri',.02),sil(.018,2*W-.04,(0,-L-.27,.67),'krom',10,'x'),kut((2*W-.08,.22,.02),(0,-L-.13,.40),'raf',0),kut((2*W,.10,.09),(0,-L-.05,H-.26),'gri',.02,seg=2)]
D+=[kut((1.6,.012,.016),(0,-L-.303,.13+i*.035),'siyah',0) for i in range(5)]
for q in(-1,1):
    D+=[yan(yv([(-L+.02,.32),(-L-.30,.32),(-L-.30,.70),(-L-.02,1.02),(-L+.02,1.02)],[0,.03,.05,.1,0]),q*(W-.022),q*W,'beyaz')];g=yan([(-L-.02,1.02),(-L-.02,H-.30),(-L+.0,H-.30),(-L+.0,1.02)],q*(W-.014),q*(W-.006),'cam')
    p_=yan([(-L-.03,1.02),(-L-.22,.80),(-L-.10,1.62),(-L-.03,1.75)],q*(W-.014),q*(W-.006),'cam');T.CM.append(p_);bpy.data.objects.remove(g)
rg=np.random.default_rng(7);x=-W+.10;k=0
while x<W-.08: D.append(sise(x,-L-.13,.41,'i_'+ks[(k//5+3)%len(ks)],.215,.034));x+=.086;k+=1
T.bitir(8000,cam=((.10,.13,.13),.14,.03),pahr=.003,yakin=[((18,8),(0,-.3,1.1),.95)])
