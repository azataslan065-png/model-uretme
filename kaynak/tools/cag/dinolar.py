from dino import *
# renkler tasarım yorumudur: (sırt, yan, karın, koyu desen, vurgu, desen, pul kabartısı)
C=dict(
 kahve=((.110,.078,.050),(.220,.160,.095),(.46,.38,.27),(.040,.029,.021),(.33,.20,.08)),
 kizil=((.150,.066,.038),(.255,.130,.066),(.50,.40,.28),(.045,.026,.020),(.42,.24,.09)),
 zeytin=((.082,.078,.044),(.170,.150,.082),(.42,.38,.26),(.032,.032,.020),(.30,.26,.10)),
 gri=((.090,.086,.080),(.180,.168,.148),(.44,.41,.35),(.034,.032,.030),(.30,.25,.18)),
 kum=((.215,.155,.090),(.335,.255,.150),(.56,.48,.35),(.085,.055,.034),(.46,.30,.12)),
 koyu=((.050,.044,.038),(.115,.094,.070),(.34,.29,.22),(.020,.018,.016),(.36,.16,.06)),
 pas=((.125,.070,.046),(.205,.135,.090),(.40,.33,.24),(.055,.034,.026),(.30,.17,.09)),
 yesil=((.060,.074,.044),(.135,.140,.080),(.40,.38,.26),(.026,.034,.022),(.34,.30,.12)))
r_=lambda a,d,kb=1.:(*C[a],d,kb)
HER=dict(kf='her',boy=.36,ba=(25,58,52,22),bk=1.12,el='her',kk=1.02,kr=1.05,kuy=.95,egk=8,penc=1.15,gog=1.24,kar=.82,kav=0.,kkas=1.08,bkas=1.15)
ERK=dict(kf='erk',boy=.44,bk=.90,kk=.86,kr=.84,bac=.83,by=.89,uy=.615,to=.285,tb=.82,gk=.82,kuy=1.06,kuyk=.90,pul=.013,egk=10,gog=1.0,kar=.88,kav=.018,kkas=1.,bkas=.95)
COE=dict(kf='coe',boy=.62,ba=(24,62,64,34),bk=.80,bku=.95,kk=.84,kr=.80,bac=.78,by=.86,uy=.61,to=.295,tb=.74,gk=.73,kuy=1.08,kuyk=.82,pul=.010,egk=12,gog=.92,kar=.78,kav=.030,kkas=.92,bkas=.85)
SAU=dict(kf='sau',boy=.50,ba=(24,58,60,34),bk=.90,el='sau',ay='sau',kk=.88,kr=.98,bac=.96,by=1.02,to=.235,tb=1.0,gk=.95,kuy=1.02,par=.19,pul=.014,egk=14,dik=0,gog=.94,kar=1.12,kav=.020,kkas=1.02,bkas=.95)
PLA=dict(kf='pla',boy=.84,ba=(22,46,50,26),bk=1.12,bkb=1.18,bku=.76,el='sau',ay='sau',kk=.96,kr=1.55,bac=1.30,by=1.50,uy=.585,to=.190,tb=1.22,gk=1.34,gv=1.12,kuy=1.00,kuyk=1.15,par=.185,penc=1.05,pul=.0068,eg=.05,egk=9,dik=0,kabur=.45,gog=.95,kar=1.26,kav=.062,kkas=1.26,bkas=1.15)
DRT=dict(kf='pla',boy=.92,ba=(18,38,42,22),bk=1.22,bkb=1.30,bku=.78,el='sau',ay='dort',dort=1,kk=1,kr=2.05,bac=1.50,by=2.05,uy=.555,to=.150,tb=1.30,gk=1.58,gv=1.22,kuy=1.0,kuyk=1.35,par=.150,penc=.95,pul=.0058,eg=-.03,egk=9,dik=0,kabur=.3,omz=1.15,gog=1.06,kar=1.30,kav=.078,kkas=1.36,bkas=1.35)
D={}
def s(ad,B,L,kafa,renk,**o):
    # türler arası küçük yapı farkı (tasarım yorumu): boy ve kütle listedeki değere ayrıca ölçeklenir
    import zlib;h=zlib.crc32(ad.encode());u=lambda i:((h>>(i*6))&63)/31.5-1;v={**B,**o}
    f=dict(gog=v.get('gog',1)*(1+.07*u(0)),kar=v.get('kar',1)*(1+.08*u(1)),kav=max(0,v.get('kav',0)+.014*u(2)),bkas=v.get('bkas',1)*(1+.12*u(3)),ba=tuple(a*(1+.10*u(4)*(1 if i<2 else -1)) for i,a in enumerate(v.get('ba',(28,60,58,30)))))
    D[ad]=(dino({**v,**f,'L':L,'kafa':kafa,'renk':renk}),)
# --- erken etçiller
s('herrerasaurus',HER,4.5,.50,r_('kahve','serit',1.1),iris=(.55,.20,.02))
s('staurikosaurus',HER,2.25,.225,r_('pas','benek'),kfo=dict(hO=.34,hS=.24,gr=.056),boy=.42,bac=.90,by=.90,bk=1.0,kk=.90,kr=.90,uy=.615,to=.285,pul=.012,iris=(.50,.34,.05))
s('sanjuansaurus',HER,3.1,.33,r_('zeytin','dal'),kfo=dict(hO=.36,gr=.050),boy=.38,bac=.95,to=.275,pul=.0105,iris=(.60,.36,.04))
s('gnathovorax',HER,3.2,.36,r_('koyu','serit',1.15),kfo=dict(hO=.39,hS=.29,kas=1.2,kan=.5),boy=.33,bk=1.20,kr=1.12,penc=1.25,pul=.010,iris=(.62,.16,.02))
s('eodromaeus',ERK,1.2,.122,r_('kum','yanserit'),kfo=dict(gr=.082),pul=.016,iris=(.44,.26,.05))
s('chindesaurus',HER,2.2,.215,r_('kizil','halka'),kfo=dict(hO=.34,hS=.23,gr=.056),boy=.44,bac=.86,by=.86,kk=.88,kr=.86,tb=.90,gk=.90,uy=.62,to=.295,kuy=1.06,pul=.012,iris=(.58,.40,.06))
s('daemonosaurus',ERK,1.9,.165,r_('koyu','halka'),kf='dae',boy=.46,bk=1.05,egk=12,iris=(.66,.30,.03))
s('tawa',ERK,2.4,.235,r_('kizil','ag'),kfo=dict(hO=.33,hS=.20,kan=.9,gr=.066),boy=.52,pul=.012,iris=(.60,.44,.08))
# --- theropodlar
s('coelophysis',COE,3.0,.27,r_('kahve','halka'),iris=(.62,.42,.06))
s('camposaurus',COE,2.7,.245,r_('gri','benek'),kfo=dict(hO=.30),boy=.58,iris=(.58,.30,.05))
s('procompsognathus',COE,1.1,.078,r_('kum','serit'),kfo=dict(hO=.33,hS=.19,gr=.085,dis=.040),boy=.52,bac=.72,by=.78,uy=.63,to=.315,tb=.68,gk=.66,pul=.018,iris=(.50,.30,.06))
def lil(Y,H,q,LH,k): [Y.kon(q(a,.035,float(k['top'](a))*.97),q(b,.030,float(k['top'](b))*.97+.0),.018*LH,.016*LH,'Bas',.02*LH,True) for a,b in((.46,.62),(.62,.84))]
s('liliensternus',COE,5.2,.42,r_('kahve','dal',1.1),kfo=dict(hO=.30,hS=.19,gr=.046,kas=.9,dis=.062,nd=20),boy=.60,bac=.84,by=.90,tb=.80,gk=.78,kr=.86,pul=.0085,ek=lil,iris=(.60,.22,.03))
s('lophostropheus',COE,4.2,.34,r_('zeytin','yanserit'),kfo=dict(hO=.30,gr=.050,dis=.058),boy=.60,bk=.90,bkb=1.08,bac=.84,by=.88,tb=.80,gk=.78,pul=.009,iris=(.52,.36,.06))
def zup(Y,H,q,LH,k): [Y.kon(q(a,x0,float(k['top'](a))*.95),q(b,x1,float(k['top'](b))*.96),.017*LH,.015*LH,'Bas',.018*LH,True) for a,b,x0,x1 in((.40,.55,.060,.050),(.55,.72,.050,.042),(.72,.88,.042,.034))];Y.eli(q(.43,.085,k['hO']*.90),A(.022,.045,.030)*LH,'Bas',.02*LH,ayna=True)
s('zupaysaurus',COE,4.2,.45,r_('kizil','serit',1.1),kfo=dict(hO=.33,hS=.235,wO=.135,gr=.044,kas=1.,dis=.066,nd=17),boy=.52,bk=.94,bac=.87,by=.92,tb=.84,gk=.82,kr=.90,pul=.0085,ek=zup,iris=(.64,.34,.04))
s('lepidus',COE,2.1,.19,r_('pas','ag'),boy=.58,pul=.012,iris=(.56,.36,.05))
s('powellvenator',COE,1.8,.165,r_('yesil','benek'),kfo=dict(gr=.064),boy=.56,bac=.82,by=.84,pul=.013,iris=(.60,.46,.08))
s('gojirasaurus',COE,5.6,.47,r_('koyu','bulut',1.15),kfo=dict(hO=.32,hS=.21,gr=.042,kas=1.,dis=.070,nd=18),boy=.54,bk=.96,bac=.88,by=.92,tb=.84,gk=.82,kr=.90,pul=.008,iris=(.58,.18,.03))
# --- küçük sauropodomorflar
s('eoraptor',SAU,1.3,.123,r_('kahve','serit'),el='ter',kfo=dict(hO=.35,gr=.084),boy=.42,bac=.88,by=.90,to=.265,kk=.86,kr=.86,gk=.90,tb=.92,pul=.017,iris=(.50,.26,.04),dik=1)
s('buriolestes',SAU,1.5,.125,r_('kizil','yanserit'),el='ter',kfo=dict(hO=.33,hS=.20,dis=.048,gr=.078),boy=.42,bac=.88,by=.90,to=.265,kk=.84,kr=.84,gk=.88,tb=.90,pul=.016,iris=(.58,.38,.05),dik=1)
s('panphagia',SAU,1.3,.108,r_('zeytin','benek'),boy=.46,bac=.90,by=.94,to=.250,pul=.017,iris=(.42,.26,.07))
s('saturnalia',SAU,1.7,.105,r_('pas','halka'),kfo=dict(gr=.088),boy=.54,pul=.015,iris=(.46,.24,.05))
s('chromogisaurus',SAU,1.9,.118,r_('kum','dal'),boy=.54,bac=1.0,by=1.08,tb=1.04,pul=.014,iris=(.40,.22,.06))
s('pampadromaeus',SAU,1.5,.135,r_('gri','yanserit'),kfo=dict(hO=.37,gr=.086),boy=.46,bac=.86,by=.88,to=.260,gk=.90,tb=.92,kr=.90,pul=.016,iris=(.60,.42,.08))
s('bagualosaurus',SAU,2.5,.155,r_('kahve','bulut'),boy=.56,bac=1.10,by=1.14,to=.225,tb=1.06,gk=1.02,kr=1.08,pul=.011,iris=(.38,.20,.05))
s('nhandumirim',SAU,1.4,.108,r_('kizil','ag'),el='ter',boy=.46,bac=.82,by=.82,uy=.63,to=.290,gk=.86,tb=.88,kr=.82,kk=.84,pul=.016,iris=(.54,.34,.06))
s('mbiresaurus',SAU,1.8,.135,r_('yesil','serit'),kfo=dict(hO=.37,hS=.23),boy=.50,bac=.94,by=.96,pul=.014,iris=(.56,.34,.05))
s('guaibasaurus',SAU,2.6,.17,r_('pas','benek'),boy=.52,bac=1.02,by=1.0,to=.245,kk=.80,tb=1.02,pul=.011,iris=(.44,.26,.05))
s('thecodontosaurus',SAU,2.0,.135,r_('zeytin','serit'),boy=.54,bac=.98,by=1.02,kr=1.02,pul=.013,iris=(.40,.24,.06))
s('pantydraco',SAU,1.5,.110,r_('kum','benek'),kfo=dict(hO=.40,hS=.23,gr=.096),boy=.50,bac=.92,by=.96,pul=.016,iris=(.44,.24,.05))
s('asylosaurus',SAU,2.1,.135,r_('gri','bulut'),boy=.54,kr=1.22,kk=.94,omz=1.06,pul=.013,iris=(.38,.22,.06))
# --- iri otçullar
s('plateosaurus',PLA,6.5,.36,r_('kahve','bulut'),iris=(.34,.19,.06))
s('plateosauravus',PLA,8.0,.40,r_('pas','dal'),bac=1.40,by=1.65,tb=1.30,gk=1.42,kr=1.70,pul=.0060,iris=(.30,.17,.05))
s('efraasia',PLA,5.5,.27,r_('kum','serit'),kfo=dict(hO=.38,hS=.25,gr=.064),boy=.74,bac=1.10,by=1.22,to=.215,tb=1.10,gk=1.14,kr=1.28,pul=.0078,iris=(.36,.22,.07))
s('ruehleia',PLA,7.6,.38,r_('zeytin','bulut'),boy=.90,bac=1.36,by=1.56,kr=1.70,pul=.0062,iris=(.34,.20,.05))
s('unaysaurus',PLA,2.5,.17,r_('kizil','dal'),kfo=dict(hO=.39,hS=.27,gr=.070),boy=.70,bac=1.08,by=1.20,to=.220,tb=1.08,gk=1.10,kr=1.25,pul=.0115,iris=(.38,.22,.05))
s('macrocollum',PLA,3.5,.185,r_('yesil','yanserit'),kfo=dict(hO=.38,hS=.25,gr=.068),boy=1.22,ba=(26,54,58,30),bk=.92,bkb=1.12,bac=1.06,by=1.18,to=.225,tb=1.06,gk=1.08,kr=1.20,kuy=1.02,pul=.0095,iris=(.36,.24,.06))
s('jaklapallisaurus',PLA,5.0,.27,r_('pas','halka'),boy=.80,bac=1.20,by=1.45,pul=.0075,iris=(.34,.18,.05))
s('nambalia',PLA,4.0,.225,r_('gri','dal'),boy=.74,bac=1.14,by=1.34,to=.205,tb=1.12,gk=1.18,kr=1.35,pul=.0085,iris=(.36,.22,.06))
s('coloradisaurus',PLA,4.0,.235,r_('kizil','bulut'),kfo=dict(hO=.42,hS=.30,wO=.170,gr=.064),boy=.78,bac=1.16,by=1.34,to=.205,tb=1.14,gk=1.20,kr=1.35,pul=.0085,iris=(.42,.24,.05))
s('riojasaurus',DRT,7.0,.28,r_('kahve','dal'),kfo=dict(hO=.38,hS=.26),boy=.98,bac=1.44,by=1.95,kr=1.95,pul=.0062,iris=(.32,.18,.05))
s('mussaurus',PLA,6.5,.34,r_('koyu','benek'),kfo=dict(hO=.39,hS=.29),boy=.80,bac=1.34,by=1.60,to=.180,tb=1.24,kr=1.60,pul=.0064,iris=(.34,.20,.05))
s('eucnemesaurus',PLA,6.0,.30,r_('zeytin','halka'),boy=.82,bac=1.42,by=1.68,tb=1.24,kr=1.62,pul=.0066,iris=(.32,.19,.05))
s('melanorosaurus',DRT,8.0,.30,r_('koyu','bulut'),boy=.94,gk=1.56,iris=(.28,.16,.05))
s('lessemsaurus',DRT,10.0,.46,r_('pas','bulut'),kf='les',boy=.78,ba=(20,40,38,18),bk=1.42,bkb=1.36,bac=1.60,by=2.25,kr=2.30,tb=1.52,gk=1.84,sirtk=.075,ust=.06,pul=.0050,iris=(.28,.16,.05))
s('ingentia',DRT,9.0,.43,r_('gri','bulut'),kf='les',boy=.74,ba=(20,42,38,16),bk=1.46,bkb=1.36,bac=1.58,by=2.25,kr=2.30,tb=1.50,gk=1.80,sirtk=.04,pul=.0052,iris=(.30,.18,.05))
s('blikanasaurus',DRT,4.5,.24,r_('kum','bulut'),boy=.78,bac=1.56,by=2.30,to=.135,kr=2.10,gk=1.55,tb=1.30,pul=.0085,iris=(.34,.20,.05))
s('camelotia',DRT,9.5,.38,r_('yesil','bulut'),boy=.96,bac=1.48,by=2.0,pul=.0052,iris=(.30,.18,.05))
# --- tartışmalı
def pis_g(Y,H,q,LH,k): Y.eli(q(.965,0,.045),A(.042,.060,.050)*LH,'Bas',.02*LH);Y.eli(q(.950,0,-.036),A(.034,.050,.026)*LH,'Cene',.012*LH)
s('pisanosaurus',ERK,1.2,.105,r_('zeytin','yanserit'),kf='pis',boy=.38,el='sau',ay='sau',to=.275,bac=.86,by=.86,tb=.90,gk=.84,kk=.78,kuy=1.10,ek=pis_g,pul=.017,iris=(.42,.28,.08),dik=0)
UC=lambda a:12000 if D[a][0] else 11000
if __name__=='__main__':
    for a in sys.argv[1:]: yap2(a,D[a][0],11000,2048)
