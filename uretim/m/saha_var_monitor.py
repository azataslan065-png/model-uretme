import sys;sys.path.insert(0,'/root/fab')
from ur import *
yeni()
M('kasa','plastik',onalti('1b1d20'),pur=.48);M('ayak','boya',onalti('3a3f45'),pur=.42);M('krom','metal',(.6,.6,.62),pur=.25);M('teker','kaucuk',(.03,.03,.03));M('siper','plastik',(.016,.017,.018),pur=.75);M('kablo','plastik',(.012,.012,.013),pur=.4);M('ekran','ekran',(.003,.003,.004),pur=.10);M('fis','plastik',(.05,.10,.35),pur=.4)
I=[];z=1.22
# ayak: H taban, dört teker
for s in(-1,1): I.append(kut((.06,.60,.045),(s*.30,0,.115),'ayak',.006));I+= [kut((.05,.05,.02),(s*.30,t*.265,.085),'krom',0) for t in(-1,1)]
I.append(kut((.60,.07,.045),(0,0.02,.115),'ayak',.006));I.append(kut((.10,.06,.80),(0,.02,.53),'ayak',.008,seg=2));I.append(kut((.075,.045,.35),(0,.02,1.02),'krom',.005))
for s in(-1,1):
    for t in(-1,1):
        x,y=s*.30,t*.265;I.append(sil(.032,.024,(x,y,.032),'teker',10,'x',pah=.004))
        for u in(-1,1): I.append(kut((.004,.035,.05),(x+u*.017,y,.055),'krom',0))
        I.append(sil(.010,.040,(x,y,.032),'krom',5,'x'))
# ekran kasası 0.96×0.56
I.append(kut((.96,.045,.565),(0,-.035,z+.04),'kasa',.010,seg=2));I.append(kut((.62,.05,.36),(0,.01,z+.03),'kasa',.014,seg=2))
for i in range(5): I.append(kut((.40,.004,.008),(0,.0365,z-.06+i*.028),'siper',0))
ek=kut((.905,.004,.510),(0,-.0585,z+.04),'ekran',0,ad='ekran')
# siperlik
pr=[(-.48,z-.10),(-.495,z+.05),(-.495,z+.335),(.495,z+.335),(.495,z+.05),(.48,z-.10)]
D=[-.24,-.14,-.14,-.14] ;st=[]
U=[(-.488,z-.18),(-.488,z+.10),(-.488,z+.33),(-.16,z+.33),(.16,z+.33),(.488,z+.33),(.488,z+.10),(.488,z-.18)];de=[-.10,-.24,-.315,-.33,-.33,-.315,-.24,-.10]
I.append(yuzey([[(x,-.02,h) for x,h in U],[(x*1.02,d,h+(.02 if h>z+.3 else 0)) for (x,h),d in zip(U,de)]],'siper',.008,aci=40))
# bağlantı, tutamak, kablolar, raf
I.append(kut((.16,.05,.16),(0,.045,z+.02),'ayak',.006));I.append(boru(egri([(-.12,.075,1.05),(-.12,.16,1.05),(.12,.16,1.05),(.12,.075,1.05)],4),.010,'krom',8));I.append(kut((.24,.03,.02),(0,.075,1.05),'ayak',0))
I.append(kut((.34,.17,.10),(0,.14,.62),'kasa',.008));
for i in range(4): I.append(sil(.009,.012,(-.12+i*.03,.228,.60),'krom',5,'y'))
for i,(x,r) in enumerate(((-.18,.006),(-.10,.0075),(.02,.005),(.16,.006))): I.append(boru(egri([(x,.035,z-.14),(x*1.05,.09,z-.22),(x*.7,.12+i*.012,.95-.03*i),(x*.5+.03,.13,.78),(x*.45+.01,.15,.665)],4),r,'kablo',5));I.append(kut((.022,.03,.014),(x,.045,z-.135),'fis' if i==1 else 'kablo',0))
I.append(boru(egri([(.05,.20,.57),(.12,.27,.42),(.02,.24,.27),(-.06,.20,.17),(.04,.24,.15),(.10,.20,.16),(0,.16,.15)],5),.008,'kablo',5))
g=birles(I,'govde');g.location.y=0
pisir('saha_var_monitor','govde',[g],2048,.003);pisir('saha_var_monitor','ekran',[ek],256,0)
bitir('saha_var_monitor','saha',3000,gor=((30,8),(205,12)),yakin=[((25,14),(0,-.1,1.2),.55)])
