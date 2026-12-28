import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from tekne import *
yeni();mal()
M('raf','boya',(.03,.10,.26),pur=.4,kir=.5,esk=.35);M('celik','metal',(.45,.46,.47),pur=.4,kir=.5)
T=Tasit('lastik_rafi',None);D=T.D;W=1.25;H=2.1;rg=np.random.default_rng(1)
for q in(-1,0,1):
    for y in(-.24,.24): D.append(kut((.045,.045,H),(q*W,y,H/2),'raf',.004));D.append(kut((.09,.09,.008),(q*W,y,.004),'raf',0))
    for z in(.28,1.0,1.72): D.append(kut((.03,.46,.04),(q*W,0,z),'raf',.003))
    D.append(boru([(q*W,-.23,.35),(q*W,.23,.95)],.010,'raf',5));D.append(boru([(q*W,.23,1.05),(q*W,-.23,1.65)],.010,'raf',5))
Z=(.22,.94,1.66)
for z in Z:
    for y in(-.20,.20): D.append(sil(.021,2*W,(0,y,z),'celik',8,'x'))
# lastikler: yan yana ayakta
def las(R,g,jr):
    ur._LR=R;h=g/2;return torna([(jr,-h*.80),(R*.86,-h),(R*.955,-h*.90),(R,-h*.60),(R,h*.60),(R*.955,h*.90),(R*.86,h),(jr,h*.80),(jr*1.08,0),(jr,-h*.80)],'lastik',14,rot=(0,90,0),alt=False,ust=False,aci=50)
R=.315;g=.20;t=las(R,g,.20);x=-W+.14;L=[]
for r,z in enumerate(Z):
    x=-W+.15;s=0
    while x<W-.10:
        if abs(x)<.13: x=.135;continue
        if not(r==2 and x>.75) and not(r==1 and -.75<x<-.45): L.append(kop(t,(x,rg.normal(0,.004),z+.012+math.sqrt((R+.021)**2-.20**2)),(rg.random()*360,0,rg.normal(0,1.2))))
        x+=g+.018+abs(rg.normal(0,.006))
bpy.data.objects.remove(t);D+=L;print('lastik',len(L))
D.append(kut((2*W+.05,.012,.10),(0,.27,H-.10),'raf',.003))
T.bitir(8000,pahr=.003,yakin=[((25,8),(-.5,0,1.1),.8)])
