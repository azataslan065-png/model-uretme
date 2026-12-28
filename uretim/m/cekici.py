import sys;sys.path[:0]=['/root/fab','/root/fab/m']
from arac import *
yeni();W=1.12;y0=-3.65;R=.44;yA=-2.42;yB=1.75;zt=2.52
SI=np.array([.02,.02,.02])
def bf(P,N,q):
    x,y,z=P.T;yn=np.abs(N[:,0])>.5;q['c']=np.where((yn*(z>1.02)*(z<1.10))[:,None]>0,SI,q['c']);return q
def pl(P,N,q):  # damalı sac
    x,y,z=P.T;u=(x+y)/.05;v=(x-y)/.05;a=(np.floor(u)+np.floor(v))%2;k=np.where(a>0,np.exp(-((u%1-.5)/.16)**2)*(np.abs(v%1-.5)<.38),np.exp(-((v%1-.5)/.16)**2)*(np.abs(u%1-.5)<.38));q['h']=q['h']+(N[:,2]>.7)*k*.0025;q['r']=np.clip(q['r']+gur(P,[1.5,.6,1],4)*.2-.1,.2,1);return q
def ikaz(P,N,q): s=np.floor((P[:,0]+P[:,1]+P[:,2])/.12)%2==0;q['c']=np.where(s[:,None],np.array([.75,.52,.02]),SI);return q
mal((.80,.50,.015),kir=.45,fn=bf);M('yatak','metal',(.50,.51,.52),pur=.42,kir=.6,esk=.3,fn=pl);M('ikaz','boya',(.7,.5,.02),pur=.4,fn=ikaz);M('tepe','isik',(.9,.42,.02),isik=(1.,.38,.02));M('halat','metal',(.35,.35,.36),pur=.4);M('sari','boya',(.80,.50,.015),pur=.35,kir=.6,esk=.3)
T=Tasit('cekici',kabin_govde(y0,1.85,W,zt,1.45,.44,.40));kabin(T,y0,1.85,W,z0=.44,zt=zt,zc=1.45,R=R,ay=yA,zemin=.96);D=T.D;D+=sasi_kamyon(y0+.4,3.3,R,[yB],W=1.1)
# yatak
b0,b1=-1.55,3.55;zy=1.12
D.append(kut((2.36,b1-b0,.05),(0,(b0+b1)/2,zy),'yatak',.004));D.append(yan([(b1,zy+.025),(b1+.55,zy-.20),(b1+.55,zy-.24),(b1,zy-.10)],-1.18,1.18,'yatak',pah=.006))
for q in(-1,1):
    D.append(kut((.07,b1-b0,.20),(q*1.165,(b0+b1)/2,zy-.02),'sari',.012));D.append(kut((.10,b1-b0,.16),(q*.50,(b0+b1)/2,zy-.11),'sasi',.01))
    for y in np.arange(b0+.4,b1,.8): D.append(kut((.012,.14,.045),(q*1.203,y,zy+.0),'siyah',.0))
    D+=stop_kutu((q*.92,b1+.10,.76),.34,.12,False);D+=[camurluk(yB,R,q,1.14,.50,aci0=.35)]
    # takım dolapları
    D.append(kut((.42,1.3,.46),(q*.92,-.72,.76),'sari',.03,seg=2));D.append(kut((.02,.16,.04),(q*1.135,-.72,.84),'krom',.008));D.append(kut((.012,1.2,.36),(q*1.132,-.72,.76),'sari',.004))
    D.append(kut((.05,1.5,.08),(q*1.10,.45,.62),'alum',.01));D.append(kut((.35,.05,.07),(q*.96,b1+.42,zy-.33),'ikaz',.008))
for y in np.arange(b0+.3,b1,.6): D.append(kut((2.26,.07,.10),(0,y,zy-.07),'sasi',.0))
# ön koruma çerçevesi, vinç
D+=[boru([(q*1.05,b0+.06,zy),(q*1.05,b0+.06,2.36),(q*.95,b0+.06,2.46),(0,b0+.06,2.46)],.04,'sari',10) for q in(-1,1)]
for z in(1.55,2.0): D.append(sil(.028,2.1,(0,b0+.06,z),'sari',8,'x'))
for x in np.linspace(-.8,.8,7): D.append(sil(.014,.9,(x,b0+.06,2.0),'sasi',6))
D.append(kut((.66,.34,.22),(0,b0+.42,zy+.13),'sasi',.03));D.append(torna([(.06,-.16),(.14,-.16),(.14,-.145),(.095,-.14),(.095,.14),(.14,.145),(.14,.16),(.06,.16)],'halat',16,(0,b0+.62,zy+.19),(0,90,0),fn=None));D.append(sil(.07,.16,(.32,b0+.42,zy+.18),'sari',12,'x'))
D.append(boru([(0,b0+.72,zy+.25),(0,b0+1.5,zy+.06),(0,b0+2.6,zy+.04)],.008,'halat',5));D.append(boru([(0,b0+2.6,zy+.05),(0,b0+2.72,zy+.05),(.05,b0+2.80,zy+.05),(.05,b0+2.86,zy+.05),(0,b0+2.90,zy+.05),(-.05,b0+2.86,zy+.05)],.014,'halat',7))
# teker takozu/tahta kızaklar, konik trafik lambası
for q in(-1,1): D.append(kut((.10,.30,.14),(q*.75,b0+1.0,zy+.09),'ikaz',.02))
# hidrolik + depo + egzoz + tepe
D.append(boru([(0,-.6,.70),(0,.7,.92)],.06,'sasi',10));D.append(boru([(0,.7,.92),(0,1.2,1.0)],.035,'krom',10));D.append(kut((1.7,.28,.05),(0,y0+.85,zt+.05),'siyah',.02))
for q in(-1,1): D.append(kut((.62,.24,.13),(q*.50,y0+.85,zt+.135),'tepe',.04,seg=2));D+=lamba_kutu((q*.92,b0+.02,2.52),.16,.13,-1,1);D.append(kut((.05,.05,.5),(q*.7,b1-.05,.80),'sasi',0))
D.append(kut((2.1,.10,.14),(0,b1+.04,.56),'ikaz',.02));D.append(plaka(b1+.10,.56));D+=[boru([(0,b1-.1,.62),(0,b1+.40,.60)],.05,'sasi',8),sil(.05,.12,(0,b1+.40,.64),'krom',10)]
tekerler('cekici',{'teker_on_sol':(.95,yA),'teker_on_sag':(-.95,yA)},R,.26,.27,'kamyon')+tekerler('cekici_a',{'teker_arka_sol':(.97,yB,1),'teker_arka_sag':(-.97,yB,1)},R,.23,.27,'kamyon_arka')
T.bitir(30000,yakin=[((60,6),(.8,-2.7,1.4),1.6),((200,25),(0,.5,1.3),2.6)])
