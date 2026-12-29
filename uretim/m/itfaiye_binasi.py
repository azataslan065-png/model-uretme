import sys;sys.path[:0]=["/root/fab","/root/fab/m"]
from bina import *
yeni();mal()
k_tugla('tugla',(.40,.115,.065));k_siva('siva_ic',(.66,.64,.58));k_siva('siva_kr',(.70,.66,.56));k_beton('epoksi',(.30,.31,.32),3.,True,pur=.35);k_karo('fayans',(.62,.62,.58),2.4,.40);k_beton('cati',(.20,.20,.20),3.,True,pur=.9);k_beton('beton',(.44,.43,.41));k_karo('tavank',(.70,.70,.68),2.4,.60,(.35,.35,.35),True,.8,.004)
def ks(P,N,q): z=P[:,2];q['h']=cz(q['h'],(z/.55%1-.5)*.55,np.abs(N[:,1])>.5,.008,.006);return q
M('kirmizi','boya',(.50,.015,.012),pur=.32,kir=.3,fn=ks);M('kirm','boya',(.50,.015,.012),pur=.35,kir=.2);M('beyaz','boya',(.75,.75,.73),pur=.35,kir=.2);M('sari','boya',(.75,.50,.02),pur=.4,kir=.4);M('led','isik',(.8,.85,.9),isik=(.8,.85,.9));M('gri','boya',(.20,.21,.22),pur=.4,kir=.3);M('ahs','ahsap',(.36,.22,.11),pur=.5);M('mont','kumas',(.10,.09,.06),ip=300);M('serit','boya',(.75,.78,.05),pur=.4);M('hort','kumas',(.55,.50,.36),ip=300);M('mavi','isik',(.02,.1,.75),isik=(.004,.05,.50))
B=Bina('itfaiye_binasi');D=B.D
# plan: garaj x −7.2..4.2 (iki bölme), ofis x 4.2..9.6 (iki kat); derinlik y −6..6
X0,X1,X2=-7.2,4.2,9.6;Y0,Y1=-6.,6.;HG,HO=5.6,7.0
# garaj ön: iki 4.4x4.5 kapı
b1=(.75,0,5.15,4.5);b2=(6.25,0,10.65,4.5)
P=B.duvar((X0,Y0),(X1,Y0),0,HG+.7,'tugla','siva_ic',.35,[b1,b2],'siva_kr',uc=(1,0))
B.duvar((X0,Y1),(X0,Y0),0,HG+.7,'tugla','siva_ic',.35,[(2.,2.6,4.4,4.2),(5,2.6,7.4,4.2),(8,2.6,10.4,4.2)],'siva_kr',uc=(1,1));Pl=lambda u,d,z:(X0+d,Y1-u,z)
for a in(2.,5.,8.): B.pencere(Pl,a,2.6,a+2.4,4.2,3,1)
Pa=B.duvar((X1,Y1),(X0,Y1),0,HG+.7,'tugla','siva_ic',.35,[(1.2,0,2.2,2.15),(4.5,2.6,8.5,4.2)],'siva_kr',uc=(0,1));B.pencere(Pa,4.5,2.6,8.5,4.2,4,1)
# ofis bloğu
OP=[(.55,0,2.25,2.5),(2.95,.9,4.85,2.5),(.55,4.2,2.25,5.9),(2.95,4.2,4.85,5.9)];Po=B.duvar((X1,Y0),(X2,Y0),0,HO+.6,'siva_kr','siva_ic',.30,OP,'beton',uc=(0,1))
B.pencere(Po,2.95,.9,4.85,2.5,2);B.pencere(Po,.55,4.2,2.25,5.9,2);B.pencere(Po,2.95,4.2,4.85,5.9,2);B.pencere(Po,.55,2.2,2.25,2.5,1)
Pr=B.duvar((X2,Y0),(X2,Y1),0,HO+.6,'tugla','siva_ic',.30,[(1.2,.9,3.6,2.5),(5,.9,7.4,2.5),(1.2,4.2,3.6,5.9),(5,4.2,7.4,5.9),(8.8,4.2,11.2,5.9)],'siva_kr',uc=(1,1))
for a,z in((1.2,.9),(5,.9),(1.2,4.2),(5,4.2),(8.8,4.2)): B.pencere(Pr,a,z,a+2.4,z+(1.6 if z<1 else 1.7),2)
Pb=B.duvar((X2,Y1),(X1,Y1),0,HO+.6,'tugla','siva_ic',.30,[(1.4,4.2,3.8,5.9)],'siva_kr',uc=(1,0));B.pencere(Pb,1.4,4.2,3.8,5.9,2)
# ara duvar (garaj–ofis), kapılı; üstte dışa bakan kısım
B.duvar((X1+.12,Y1-.3),(X1+.12,Y0+.3),0,HO+.6,'siva_ic','siva_ic',.24,[(8.2,0,9.2,2.15)],'siva_kr',ust=True)
for q in((X0+.35,Y0+.35,X1-.12,Y1-.35),): B.zemin(*q,.02,'epoksi');B.tavan(*q,HG,'siva_ic');
B.zemin(X0+.35,Y0+.35,X1-.12,Y1-.35,HG+.25,'cati')
B.zemin(X1+.12,Y0+.3,X2-.3,Y1-.3,.03,'fayans');B.tavan(X1+.12,Y0+.3,X2-.3,Y1-.3,3.1,'tavank');B.zemin(X1+.12,Y0+.3,X2-.3,Y1-.3,3.4,'fayans');B.tavan(X1+.12,Y0+.3,X2-.3,Y1-.3,HO-.15,'tavank');B.zemin(X1+.12,Y0+.3,X2-.3,Y1-.3,HO+.15,'cati')
# su basman, harpuşta, saçaklar, silmeler
for x0,x1 in((X0-.04,X0+.70),(X0+5.2,X0+6.2),(X0+10.7,X1)): B.kk((x1-x0,.10,.5),((x0+x1)/2,Y0-.03,.25),'beton','xXyZ')
B.kk((.10,12.1,.5),(X0-.03,0,.25),'beton','xyYZ');B.kk((X1-X0+.16,.47,.12),((X0+X1)/2-.03,Y0+.17,HG+.75),'beton');B.kk((X1-X0+.16,.47,.12),((X0+X1)/2-.03,Y1-.17,HG+.75),'beton');B.kk((.47,11.6,.12),(X0+.17,0,HG+.75),'beton');B.kk((X2-X1+.30,.42,.12),((X2+X1)/2+.05,Y0+.13,HO+.65),'beton');B.kk((X2-X1+.30,.42,.12),((X2+X1)/2+.05,Y1-.13,HO+.65),'beton');B.kk((.42,11.6,.12),(X2-.13,0,HO+.65),'beton')
B.kk((11.4,.12,.45),((X0+X1)/2,Y0-.05,4.85),'siva_kr','xXyzZ');B.kk((2.6,1.4,.16),(X1+1.4,Y0-.7,2.85),'beton')
D.append(kut((10.6,.03,.62),((X0+X1)/2,Y0-.02,5.55),'kirm',.01))
# seksiyonel kapılar: biri açık (tavana kaydırılmış), biri kapalı yarı
def seks(x0,x1,z0,acik):
    w=x1-x0
    if not acik:
        for i in range(8): 
            z=z0+(i+.5)*.5625
            if i in(4,5): D.extend([kut((w,.05,.10),((x0+x1)/2,Y0+.25,z+q*.23),'kirmizi',.006) for q in(-1,1)]+[kut((.12,.05,.37),(x0+.06+k*(w-.12)/4,Y0+.25,z),'kirmizi',.004) for k in range(5)]);B.camd([(x0,Y0+.25,z-.19),(x1,Y0+.25,z-.19),(x1,Y0+.25,z+.19),(x0,Y0+.25,z+.19)])
            else: D.append(kut((w,.05,.555),((x0+x1)/2,Y0+.25,z),'kirmizi',.008))
    else: D.extend([kut((w,.555,.05),((x0+x1)/2,Y0+.75+(i+.5)*.5625,4.95),'kirm',.008) for i in range(7)]);D.append(kut((w,.05,.5),((x0+x1)/2,Y0+.42,4.66),'kirmizi',.008))
    for x in(x0-.05,x1+.05): B.dogr((x,Y0+.36,0),(x,Y0+.36,4.7),'alum',.08,.05);B.dogr((x,Y0+.6,4.9),(x,Y0+4.8,4.9),'alum',.05,.08)
seks(X0+.75,X0+5.15,0,True);seks(X0+6.25,X0+10.65,0,False)
for x in(X0+.75,X0+5.15,X0+6.25,X0+10.65): D.append(kut((.05,.02,1.4),(x+(.03 if x in(X0+.75,X0+6.25) else -.03)*0,Y0-.02,.75),'sari',.004));D.append(sil(.09,.9,(x,Y0-.45,.45),'sari',14,pah=.02))
# ofis girişi: çift cam kapı (bir kanat açık) — yürünür açıklık
D+=[kut((.05,.06,2.18),(X1+.58,Y0+.12,1.09),'gri',.004),kut((.05,.06,2.18),(X1+2.22,Y0+.12,1.09),'gri',.004)]
def kanat(x,y,w,yon):
    L=[kut((.07,.045,2.12),(w*.0+.035,0,1.08),'gri',.004),kut((.07,.045,2.12),(w-.035,0,1.08),'gri',.004),kut((w,.045,.09),(w/2,0,2.10),'gri',.004),kut((w,.045,.20),(w/2,0,.12),'gri',.004),sil(.014,.7,(w-.12,-.06,1.1),'krom',8)];o=koy(birles(L),(x,y,0),(0,0,yon));D.append(o);g=kut((w-.1,.010,1.85),(w/2,0,1.13),'cam',0);B.CM.append(koy(g,(x,y,0),(0,0,yon)))
kanat(X1+.61,Y0+.12,.79,78);kanat(X1+2.19,Y0+.12,.79,180)
# garaj arka kapısı + iç geçiş kapıları
D+=[kut((.95,.05,2.1),(X1-1.7,Y1-.18,1.06),'gri',.008),kut((.05,.07,.12),(X1-1.35,Y1+.0-.22,1.05),'krom',.01)]
# garaj içi: dolaplar + montlar, çizgiler, hortum makarası, tavan lambaları, kayma direği
for i in range(9):
    y=-1.0+i*.72;D+=[kut((.55,.03,2.0),(X0+.63,y-.35,1.02),'gri',.004)]
    if i<8: D+=[kut((.5,.70,.03),(X0+.63,y,z),'gri',.0) for z in(.06,1.75)]+[sil(.010,.68,(X0+.63,y,1.66),'krom',6,'y'),loft([[(X0+.63+a*w,y+b*h,z) for a,b in((-1,-.8),(1,-.8),(1,.8),(-1,.8))] for z,w,h in((.78,.13,.26),(1.2,.12,.24),(1.52,.09,.22),(1.60,.05,.08))],'mont'),kut((.27,.47,.05),(X0+.63,y,1.0),'serit',.004),torna([(0,.0),(.13,.0),(.155,.02),(.13,.08),(.07,.15),(0,.17)],'kirm',12,(X0+.63,y,1.77)),kut((.12,.24,.16),(X0+.55,y,.16),'siyah',.02)]
D.append(kut((.5,.03,2.0),(X0+.63,-1.35,1.02),'gri',0)) if 0 else 0
for x in(X0+.75,X0+5.15,X0+6.25,X0+10.65): D.append(kut((.12,10.6,.006),(x,.1,.024),'sari',0))
for x in(X0+3,X0+8.5):
    for y in(-3.2,0,3.2): D+=[kut((.22,2.2,.09),(x,y,HG-.25),'beyaz',.01),kut((.17,2.1,.02),(x,y,HG-.30),'led',0)]
D+=[torna([(.10,-.12),(.42,-.12),(.42,-.10),(.14,-.09),(.14,.09),(.42,.10),(.42,.12),(.10,.12)],'kirm',20,(X1-.34,2.6,1.9),(0,90,0)),torna([(.14,-.09),(.34,-.09),(.34,.09),(.14,.09)],'hort',20,(X1-.34,2.6,1.9),(0,90,0)),kut((1.6,.6,.9),(X1-.6,-3.2,.45),'ahs',.02) if 0 else kut((.6,1.8,.9),(X1-.5,-3.4,.46),'gri',.02),kut((.66,1.9,.05),(X1-.5,-3.4,.93),'ahs',.01)]
for z in(1.5,2.1): D+=[kut((.30,1.8,.03),(X1-.30,-3.4,z),'gri',.004)]+[kut((.22,.26,.22),(X1-.32,-3.4+k*.42,z+.13),('kirm','sari','beyaz','gri')[k%4],.02) for k in(-2,-1,0,1,2)]
# ofis zemin: danışma, bank, merdiven; üst kat yatak ve masa
D+=[kut((.7,2.4,1.05),(X1+3.4,-1.6,.55),'ahs',.02),kut((.8,2.5,.05),(X1+3.4,-1.6,1.10),'beyaz',.01),kut((.05,.5,.32),(X1+3.45,-1.9,1.36),'siyah',.01),koltuk((X1+4.2,-1.7,.03),'mont' if 0 else 'koltuk',yon=-90),kut((.45,1.8,.45),(X1+.6,-2.6,.28),'koltuk',.04,seg=2)]
D+=merdiven((X1+.85,-.2,.03),(X1+.85,3.8,3.4),1.1,18,'gri','kirm',.04,.27);D+=korkuluk([(X1+1.42,-.2,.03),(X1+1.42,3.8,3.4)],1.0,'krom',1.0,.02,(.5,))
for i in range(3): y=-4.4+i*2.3;D+=[kut((2.0,.95,.30),(X2-1.5,y,3.62),'ahs',.02),kut((1.95,.90,.16),(X2-1.5,y,3.85),'beyaz',.05,seg=2),kut((1.3,.94,.05),(X2-1.8,y,3.94),'kirm',.02),kut((.4,.7,.12),(X2-.75,y,3.97),'beyaz',.05,seg=2)]
for z in(3.02,HO-.2): 
    for y in(-3.5,0,3.5): D.append(kut((.58,.58,.03),(X1+2.7,y,z+.05),'led',0))
# dış: siren direği, tepe lambası, duvar aplikleri, yağmur borusu, klima, bayrak direği yok (yazısız)
D+=[sil(.06,2.6,(X2-1.2,2.0,HO+1.4),'alum',10),torna([(.05,-.2),(.10,-.15),(.26,.25),(.24,.25),(.08,-.1)],'kirm',16,(X2-1.2,1.75,HO+2.6),(90,0,0),alt=False,ust=False),torna([(.05,-.2),(.10,-.15),(.26,.25),(.24,.25),(.08,-.1)],'kirm',16,(X2-1.2,2.25,HO+2.6),(-90,0,0),alt=False,ust=False),kut((.24,.5,.24),(X2-1.2,2.0,HO+2.6),'kirm',.03)]
for x in(X0+.38,X0+5.7,X1-.25): D+=[kut((.18,.22,.28),(x,Y0-.12,4.2),'gri',.03),kut((.14,.16,.03),(x,Y0-.12,4.05),'led',0)]
for x,y in((X0+.12,Y1+.07),(X2-.3,Y1+.07)): D.append(sil(.05,HG+.3,(x,y,(HG+.3)/2),'alum',8))
D+=[kut((.9,.7,.8),(X0+2.5+i*1.6,2.5,HG+.66),'beyaz',.03) for i in range(2)]+[torna([(.05,0),(.28,0),(.28,.03),(.25,.03)],'siyah',18,(X0+2.5+i*1.6,2.5,HG+1.06)) for i in range(2)]
B.bitir(40000,dilim=3.,pahr=.008,yakin=[((25,8),(1.5,-6,2.6),6.5),((8,4),(X0+3,-2,1.9),4.5),((20,6),(X1+2.4,-4,1.5),2.6),((205,25),(1,3,4),9)])
