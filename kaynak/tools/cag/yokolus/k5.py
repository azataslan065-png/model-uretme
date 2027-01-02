from cek import *
BZ=(A(.022,.020,.020),A(.060,.055,.052))   # taze bazalt
def bazalt(P,s=0,a=BZ): l=gur(P,1.3,4,s+5);l2=gur(P,7,4,s+6);return kar(a[0]*np.ones((len(P),1)),a[1],yum(-.4,.45,l+.4*l2))*(1+.3*l2)[:,None]
def yarik():
    """20 m'lik yarık parçası; x boyunca uç uca eklenir"""
    L=20.;pe=(L,0,0);orta=lambda x:1.5*np.sin(2*PI*x/L)+.9*np.sin(4*PI*x/L+1.1)+.55*(np.abs(((x/L*5)%1)-.5)*4-1)+.3*(np.abs(((x/L*11+.3)%1)-.5)*4-1)
    def alan(P):
        x,y,z=P.T;Q=np.c_[x,0*y,0*z];c=orta(x);g=.95+.40*gurp(Q,.25,pe,3,1)+.25*gurp(Q,1.,pe,2,2);u=z-c;s=np.sign(u);e=np.abs(u)-g*(1+.10*y)-.35*gurp(P,[.6,.5,.6],pe,4,3);return x,y,z,u,e
    def f(P):
        x,y,z,u,e=alan(P);Z=np.c_[x,0*y,z];uz=np.abs(u);set_=1.15*np.exp(-((uz-2.2)/1.25)**2)*(.75+.7*gurp(Z,.3,pe,3,4))+.35*np.exp(-np.maximum(uz-2,0)/2.4);w=worp(bukum(P,.5,.3,40,pe),[1.,1.15,1.],pe,7);blok=(.42-w[:,0]).clip(0)*.9;w2=worp(P,[2.2,2.6,2.2],pe,8);bl2=(.4-w2[:,0]).clip(0)*.35
        yz=set_+.16*gurp(Z,.5,pe,4,5)+(blok*1.5+bl2)*np.exp(-((uz-2.4)/2.2)**2)+bl2*.5;d1=(y-yz)*.72;yr=-e*.9-(blok*.5+bl2*.6)*yum(.2,-.5,y);d=smax(d1,yr,.16)
        lav=y-(-2.35+.10*gurp(Z,.4,pe,3,6)+.05*gurp(Z,1.6,pe,3,9));return np.minimum(d,np.maximum(lav,np.abs(u)-3.4))
    def renk(P,N,kim):
        x,y,z,u,e=alan(P);uz=np.abs(u);c=bazalt(P);c=kar(c,A(.085,.032,.020),yum(.05,.5,gur(P,.8,4,11))*yum(3.6,1.,uz)*.75)   # ısıyla kızarmış cüruf
        k=gurp(P,[.45,.45,.45],pe,5,12,.6);k2=gurp(P,[2.4,2.4,2.4],pe,4,13,.6);ku=yum(.10,.42,k+.45*k2+.10*N[:,1])*yum(4.2,1.3,uz)*yum(-1.0,.1,y)*yum(-.2,.3,N[:,1]+.35);c=kar(c,kar(A(.52,.40,.045),A(.66,.60,.28),yum(-.2,.5,k2)),ku*.92)
        kul=yum(3.,6.5,uz+1.2*k)*yum(.4,.9,N[:,1]);c=kar(c,A(.105,.098,.092),kul*.6)
        la=yum(-1.95,-2.2,y)*(e<.5);Q=bukum(np.c_[x,0*y,z*1.],.35,.9,14,pe);w=worp(Q,[.7,.7,.7],pe,15);ka=w[:,1]-w[:,0];l=gurp(Q,.5,pe,4,16);ada=yum(.05,.22,ka)*yum(-.15,.35,l);t=la*(.94-.50*ada+.10*l)
        yk=yum(.1,-2.1,y)*yum(1.6,-.2,e)*(1-la);ca=worp(bukum(P,.8,.35,17,pe),[.9,.9,.9],pe,18);cat=yum(.05,0,ca[:,1]-ca[:,0]);t=np.maximum(t,yk*(.20+.30*cat+.16*k2.clip(0)))
        return dict(c=c*(1-.8*la)[:,None],r=.93-.35*la*ada-.2*ku*0,e=kor(t)*.85,hf=lambda Q,k:gur(Q,4.5,5,20,.6)*.045-yum(.30,.12,(lambda w:w[:,0]+(w[:,2]<.4)*9)(wor(Q,11,21)))*.02,ao=aok(.35))
    d=sm('Yarik',f,(-L/2,-2.7,-7.2),(L/2,2.9,7.2),.052,22000,renk,2048,3.,kes=lambda v:(np.abs(v[:,0])<L/2-.03)&(np.abs(v[:,2])<7.12)&(v[:,1]>-2.62),tek=False);karo('yarik_parcasi',dict(ad='Volkanik yarık, 20 m parça',olcek='1 birim = 1 m',ekleme='x boyunca 20 m arayla uç uca eklenir'),d)
def koni():
    def f(P):
        x,y,z=P.T;a=np.arctan2(z,x);r=np.hypot(x*1.08,z);Q=np.stack([np.cos(a)*1.3,y*.35,np.sin(a)*1.3],1);H=6.3+.9*gur(np.stack([np.cos(a),np.sin(a),0*a],1),1.3,3,1);dis=4.3*(1-(y/8.6).clip(0,1))**1.25+.55+.55*gur(Q,1.,3,2)+.9*np.exp(-(y/.7).clip(0))
        q=P*[1,1.55,1];w=wor(bukum(q,.6,.35,30),.85,3);b=(.62-w[:,0]).clip(0)*.95;w2=wor(bukum(q,1.2,.2,33),1.9,4);b2=(.55-w2[:,0]).clip(0)*.34;d=(r-dis-b-b2)*.72
        ic=.85+.16*(y-3).clip(0)+.25*gur(Q,1.6,3,5);d=smax(d,(ic-r)*.8-b2*.5,.12);d=smax(d,y-H-b*.7-b2,.22);lav=np.maximum(y-5.05-.06*gur(P,1.3,3,6),r-2.);d=np.minimum(d,lav)
        ge=a-1.1-.5*np.sin(y*.5);ge=(ge+PI)%(2*PI)-PI;gd=np.maximum(np.abs(ge)*r-.42-.06*(6-y),4.6-y+.0*r);d=np.maximum(d,-np.maximum(gd,r-3.))   # taşma ağzı
        sel=np.hypot(np.abs(ge)*r,(r-dis*.985))-.36-.05*(5-y);d=smin(d,np.maximum(sel,y-4.75),.18);return np.maximum(d,-y-.02)
    def renk(P,N,kim):
        x,y,z=P.T;r=np.hypot(x,z);a=np.arctan2(z,x);l=gur(P,.7,4,9);l2=gur(P,3.5,4,10);c=bazalt(P,3);kz=yum(1.8,5.8,y+2.2*l)*.9;c=kar(c,kar(A(.11,.030,.016),A(.055,.020,.014),yum(-.3,.4,l2)),kz*.85);c=kar(c,A(.20,.075,.035),yum(.28,.6,l2+.3*l)*kz*.6)
        ge=a-1.1-.5*np.sin(y*.5);ge=(ge+PI)%(2*PI)-PI;s=np.abs(ge)*r;ic=yum(2.3,1.2,r)*yum(3.6,5.,y)*yum(7.3,5.2,y+1.2*l);lv=(y>4.9)*(y<5.2)*(r<1.7)*(N[:,1]>.5);w=wor(bukum(P,.8,.5,40)*[1,1.6,1],1.5,11);ka=w[:,1]-w[:,0];cat=yum(.07,0,ka)
        ak=yum(.62,.25,s+.10*l2)*yum(5.3,4.6,y)*yum(-.3,.6,y);t=np.maximum(ic*(.50+.35*l2+.25*cat)*(1-lv),lv*(.96-.3*yum(.08,.2,ka)*(l>0)));t=np.maximum(t,ak*(.30+.11*y)*(1-.5*yum(.05,.16,ka)*(w[:,2]>.35))+ak*cat*.25);t=np.maximum(t,cat*.55*yum(3.8,5.9,y)*yum(-.05,.3,l))
        return dict(c=c*(1-.6*yum(.3,.7,t))[:,None],r=.78+.12*l2-.25*(w[:,2]>.6)*yum(.0,.3,l),e=kor(t)*.85,hf=lambda Q,k:gur(Q,5,5,20,.6)*.05-yum(.3,.1,(lambda w:w[:,0]+(w[:,2]<.4)*9)(wor(Q,8,21)))*.025,ao=aok(.35))
    d=sm('Sicrama_konisi',f,(-7.2,-.1,-7.2),(7.2,7.9,7.2),.048,16000,renk,2048,2.2,kes=lambda v:v[:,1]>.03);karo('sicrama_konisi',dict(ad='Lav fışkırma ağzı, alçak sıçrama konisi',olcek='1 birim = 1 m',boy='yaklaşık 7 m'),d)
def halat(P,pe,s=0):
    """halat lavı: akış boyunca yay biçimli kıvrımlar"""
    x,y,z=P.T;k=worp(np.c_[x,0*y,z*.55],[.5,.5,.5],pe,50+s);u=(k[:,2]-.5)*.8;q=z+.9*np.cos(2*PI*(x/3.33+k[:,2]))*.42+.25*gurp(P,[.6,.6,.6],pe,3,51+s);a=q*(9.5+3*k[:,2]);return (.5+.5*np.sin(a))**1.6,k
def lavcephe():
    """10 m genişlikte ilerleyen cephe; x boyunca eklenir, +z ilerleme yönü"""
    L=10.;pe=(L,0,0);R=np.random.default_rng(5);B=[]
    for i in range(46): z=R.uniform(-2.6,2.6);r=R.uniform(.45,1.05);B.append((R.uniform(0,L)-L/2,R.uniform(.05,.55)*r+(.9 if z<0 else .15)*R.random(),z,r*R.uniform(.9,1.5),r*R.uniform(.55,.8),r*R.uniform(.9,1.3)))
    B=np.array(B)
    def f(P):
        x,y,z=P.T;Z=np.c_[x,0*y,z];on=1.25+.8*gurp(Z*[1,1,0],.2,pe,3,1)+.35*gurp(Z*[1,1,0],.8,pe,2,2);h=1.95*(1-yum(-2.6,on+.9,z)**1.6)+.28*gurp(Z,.3,pe,3,3);d=(y-h)*.70;d=smax(d,(z-on-.9)*.8,.5)
        for bx,by,bz,a,b,c in B: dx=(x-bx+L/2)%L-L/2;k=np.sqrt((dx/a)**2+((y-by)/b)**2+((z-bz)/c)**2);d=smin(d,(k-1)*min(a,b,c),.20)
        ha,_=halat(P,pe);duz=yum(-.15,.30,gurp(Z,.3,pe,3,4));w=worp(bukum(P,.7,.25,20,pe),[1.3,1.3,1.3],pe,5);blok=(.50-w[:,0]).clip(0)*.62;d-=(ha*.055*duz+blok*(1-duz));w2=worp(bukum(P,.5,.45,24,pe),[.6,.6,.6],pe,6);d+=.10*yum(.09,.0,w2[:,1]-w2[:,0]);return d*.85
    def renk(P,N,kim):
        x,y,z=P.T;Z=np.c_[x,0*y,z];l=gurp(P,[.6,.6,.6],pe,4,7);l2=gurp(P,[3,3,3],pe,4,8);duz=yum(-.15,.30,gurp(Z,.3,pe,3,4));ha,k=halat(P,pe);c=kar(A(.016,.015,.016),A(.050,.048,.050),yum(-.3,.45,l+.3*l2));c=kar(c,A(.095,.092,.095),duz*ha*.45)
        w2=worp(bukum(P,.5,.45,24,pe),[.6,.6,.6],pe,6);e2=w2[:,1]-w2[:,0];w=worp(bukum(P,.7,.25,20,pe),[1.3,1.3,1.3],pe,5);e1=w[:,1]-w[:,0];on=yum(-1.4,1.6,z)*yum(2.1,.3,y);tz=worp(Z,[.4,.4,.4],pe,9)[:,2]
        t=yum(.10,0,e2)*(.52+.42*on)*(.7+.5*l);t=np.maximum(t,yum(.08,0,e1)*(1-duz)*(.30+.45*on)*yum(-.25,.25,l));par=on*yum(.28,.55,gurp(P,[.3,.3,.3],pe,3,10)+.32*yum(.9,.15,y)+.15*yum(.4,-.3,N[:,1]));t=np.maximum(t,par*(.86+.12*l-.34*yum(.10,.35,e1)*(w[:,2]>.45)));t=np.maximum(t,duz*(1-ha)*.24*on*(l>-.1))
        c=c*(1-.7*yum(.3,.8,t))[:,None];return dict(c=c,r=kar(np.full((len(P),1),.90),np.full((len(P),1),.50),duz*.8)[:,0]+.06*l2,e=kor(t)*.85,hf=lambda Q,k:gur(Q,6,5,20,.6)*.022-yum(.3,.1,(lambda w:w[:,0]+(w[:,2]<.5)*9)(wor(Q,15,21)))*.010,ao=aok(.35))
    d=sm('Lav_cephesi',f,(-L/2,-.25,-4.2),(L/2,2.9,4.2),.030,18000,renk,2048,1.6,kes=lambda v:(np.abs(v[:,0])<L/2-.02)&(v[:,1]>-.20)&(v[:,2]>-4.16),tek=False);karo('lav_cephesi',dict(ad='Akan lavın ön cephesi, 10 m parça',olcek='1 birim = 1 m',ekleme='x boyunca 10 m arayla; +z ilerleme yönü; arkası düz kesik'),d)
# ---- soğumuş bazalt
def petek(P,f,jit,s,yon=(0,1,0)):
    Q=P.copy();Q[:,1]=0;return wor(Q,[f,.001,f],s,jit)
def sutunlar(ad,tohum,tip):
    R=np.random.default_rng(tohum)
    def f(P):
        Q=P.copy();eg=.10 if tip else .05;Q[:,0]+=P[:,1]*eg+.05*np.sin(P[:,1]*.8);x,y,z=Q.T;w=petek(Q,1.75,.42,tohum);k=(w[:,1]-w[:,0])*.5/1.75*.95;ix=np.stack([w[:,3],w[:,5]],1);bo=w[:,2];r=np.hypot(ix[:,0]*(.62 if not tip else .8),ix[:,1]*1.15)
        H=(4.6 if not tip else 3.2)*(1-yum(.2,3.4,r+.9*(ix[:,1]>0)*ix[:,1]))+1.25*(bo-.5)+.1;H=np.where(r>3.25,-1,H);st=.028*np.sin((y+bo*2)*2*PI/.34)**8;yan=-(k-.022-st-.018*gur(P,3,3,3));ust=(y-H-.05*gur(Q,2.5,3,bo.size%7)-.25*(Q[:,0]-ix[:,0])*(bo-.5)*2)*.8;d=smax(yan,ust,.035)
        kir=(np.mod(bo*7.3,1)<.35);yk=.5+3.2*np.mod(bo*13.7,1);d=np.where(kir,smax(d,-(np.abs(y-yk)-.015),.01),d);tb=y-.34*(1-r/4.4)-.18*gur(P,.9,4,8)-(.5-wor(P,1.9,9)[:,0]).clip(0)*.55;return np.minimum(d,np.maximum(tb,r-4.2))
    def renk(P,N,kim):
        Q=P.copy();Q[:,0]+=P[:,1]*(.10 if tip else .05)+.05*np.sin(P[:,1]*.8);w=petek(Q,1.75,.42,tohum);l=gur(P,.8,4,5);l2=gur(P,5,4,6);c=kar(A(.045,.045,.048),A(.105,.103,.102),yum(-.4,.4,l+.5*(w[:,2]-.5)+.3*l2));pas=yum(.05,.45,l+.25*l2)*.55;c=kar(c,A(.135,.082,.045),pas);ku=yum(.45,.9,N[:,1]+.2*l2);c=kar(c,A(.16,.15,.135),ku*.5);c=kar(c,A(.030,.029,.029),yum(.05,.012,w[:,1]-w[:,0])*.8)
        return dict(c=c*(1+.28*l2)[:,None],r=.88+.05*l2,hf=lambda Q,k:gur(Q,[9,9,9],5,20,.6)*.014-yum(.28,.1,(lambda w:w[:,0]+(w[:,2]<.72)*9)(wor(Q,24,21)))*.006,ao=aok(.35))
    return sm(ad,f,(-4.7,-.2,-4.7),(4.7,5.6,4.7),.034,15000,renk,2048,1.5,kes=lambda v:v[:,1]>-.14)
def katmanli():
    def f(P):
        x,y,z=P.T;kt=np.array([0,1.05,1.75,3.0,3.65,4.9]);i=np.clip(np.searchsorted(kt,y-.12*gur(P*[1,0,1],.5,3,2))-1,0,4);a=kt[i];b=kt[i+1];t=((y-a)/(b-a)).clip(0,1);ka=.55*np.array([0,.55,.25,.9,.5])[i];g=np.array([.25,.0,.35,.1,.3])[i]
        w=wor(np.c_[x,y*0+i*7.,z],[.95,1,.95],3,.8);dik=yum(.10,0,w[:,1]-w[:,0])*.14*yum(.05,.25,t)*yum(.98,.8,t);yuv=.30*(1-np.abs(t*2-1)**2.6);d=smax(np.abs(x+.5*gur(P*[0,0,1],.4,2,4))-3.6+ka*.7+.45*gur(np.c_[0*x,y*0+i*3.,z],.7,4,6),np.abs(z)-2.2+ka+.75*gur(np.c_[x,y*0+i*3.,0*z],.55,4,5),.25)-yuv*.55+dik+g*.2-.10*gur(P,1.5,4,7)-(.5-wor(P,2.2,8)[:,0]).clip(0)*.22
        d=smax(d*.72,y-4.9-.12*gur(P,1.2,3,9),.10);r=np.hypot(x*.62,z);tb=y-.55*(1-r/3.9).clip(-1)-.12*gur(P,.9,3,10)-(.52-wor(P,1.35,11)[:,0]).clip(0)*.95;return np.minimum(d,np.maximum(tb*.8,r-3.9))
    def renk(P,N,kim):
        x,y,z=P.T;y2=y-.12*gur(P*[1,0,1],.5,3,2);kt=np.array([0,1.05,1.75,3.0,3.65,4.9]);i=np.clip(np.searchsorted(kt,y2)-1,0,4);l=gur(P,.7,4,5);l2=gur(P,5,4,6);c=kar(A(.040,.039,.041),A(.092,.088,.086),yum(-.4,.4,l+.3*l2+.3*np.array([0,.6,-.2,.5,.1])[i]));u=np.abs(y2[:,None]-kt[None]).min(1);c=kar(c,A(.155,.055,.030),yum(.15,.02,u+.05*l2)*.8*(y>.6));c=kar(c,A(.13,.085,.05),yum(.1,.5,l)*.4);c=kar(c,A(.15,.14,.125),yum(.5,.9,N[:,1])*.5)
        ga=wor(P,13,7);ust=np.exp(-(u/.25)**2);return dict(c=c*(1+.28*l2)[:,None]*(1-.5*(ga[:,2]>.5)*yum(.4,.2,ga[:,0])*ust)[:,None],r=.9+.05*l2,hf=lambda Q,k:gur(Q,7,5,20,.6)*.022-yum(.34,.1,(lambda w:w[:,0]+(w[:,2]<.5)*9)(wor(Q,13,7)))*.014,ao=aok(.35))
    return sm('Katmanli_lav',f,(-6.2,-.2,-4.3),(6.2,5.3,4.3),.036,14000,renk,2048,1.6,kes=lambda v:v[:,1]>-.14)
def gazli(ad,i):
    from k1 import kirikkaya
    g=kirikkaya(np.random.default_rng(40+i),15+i*4,[(1.25,.85,1.),(1,1.1,.8)][i],(.62,.92),500+i*30,.05,.16);B=[1.5,.95][i]
    def f(P):
        Q=P/B;d=g(Q);w=wor(bukum(Q,1.6,.12,5+i),[3.4,4.2,3.4],6+i);w2=wor(Q,8.5,8+i);return (d+.10*(yum(.40,.12,w[:,0])*(w[:,2]>.35))+.035*yum(.42,.15,w2[:,0])*(w2[:,2]>.3))*B*.8
    def renk(P,N,kim):
        l=gur(P,.9,4,5);l2=gur(P,6,4,6);c=kar(A(.036,.035,.037),A(.095,.088,.085),yum(-.4,.45,l+.3*l2));c=kar(c,A(.15,.065,.035),yum(.05,.45,l)*.55);c=kar(c,A(.15,.14,.13),yum(.55,.95,N[:,1])*.4);return dict(c=c*(1+.25*l2)[:,None],r=.92+0*l,hf=lambda Q,k:gur(Q,9,4,20,.6)*.012-B*.016*yum(.40,.14,(lambda w:w[:,0]+(w[:,2]<.35)*9)(wor(Q/B,19,9))),ao=aok(.25))
    d=sm(ad,f,(-2.*B,)*3,(2.*B,)*3,.0125*B*1.,4200,renk,1024,B*.5,az=.5);d['v']=d['v']-[0,d['v'][:,1].min()+.12*B,0];return d
# ---- volkan bombaları
def bomba(i):
    """iğ, ekmek kabuğu ×2, burgulu, insan boyu iri"""
    B=[.42,.34,.55,.48,1.75][i];tip=['ig','ekmek','ekmek','burgu','ekmek'][i]
    def sek(Q):
        x,y,z=Q.T
        if tip in('ig','burgu'):
            bu=(2.2 if tip=='burgu' else .8)*x;c,s=np.cos(bu),np.sin(bu);y2,z2=y*c-z*s,y*s+z*c;u=np.abs(x);r=.40*np.sqrt(np.clip(1-(u/.78)**2,0,1))**.9+.055*(1-u).clip(0)**.5;el=np.hypot(y2/(.86 if tip=='ig' else .62),z2);d=np.maximum(el-r-.018*np.sin(np.arctan2(z2,y2)*7+x*3)*yum(0,.5,u),u-1.)*.62-.035*gur(Q,3.,3,i);return d
        e=[0,(1,.85,.92),(1.05,.80,.9),0,(1,.92,.96)][i];k=np.linalg.norm(Q/A(*e),axis=1);return (k-.86)*.85-.05*gur(Q,1.6,3,i)
    def cat(Q): w=wor(bukum(Q,1.5,.16,60+i),[0,2.1,2.5,0,2.7][i] or 2.,61+i,.85);x=w[:,1]-w[:,0];w2=wor(bukum(Q,3,.08,63+i),6.,64+i);return x,w2[:,1]-w2[:,0],w[:,2]
    def f(P):
        Q=P/B;d=sek(Q)
        if tip=='ekmek': x,x2,_=cat(Q);d+=.13*yum(.20,.0,x)**1.3+.022*yum(.12,0,x2);d+=.03*yum(.12,.5,x)*0
        else: d+=.020*yum(.10,0,cat(Q)[1])*yum(.9,.5,np.abs(Q[:,0]))
        return d*B
    def renk(P,N,kim):
        Q=P/B;l=gur(Q,1.8,4,5+i);l2=gur(Q,11,4,6+i);x,x2,kk=cat(Q);c=kar(A(.020,.018,.018),A(.062,.055,.052),yum(-.4,.45,l+.3*l2));c=kar(c,A(.085,.034,.020),yum(.1,.5,l)*.5)
        if tip=='ekmek': der=yum(.085,.0,x);t=der*(.62+.35*l)+yum(.22,.05,x)*.18*(l>-.2)+yum(.03,0,x2)*.34*yum(.0,.35,l);c=kar(c,A(.10,.045,.03),yum(.22,.08,x)*.6)
        else: t=yum(.05,0,x2)*.62*yum(-.1,.3,l)*yum(.85,.4,np.abs(Q[:,0]))
        return dict(c=c*(1+.3*l2)[:,None],r=.80-.18*yum(.1,.5,x)*(kk>.5)+.06*l2,e=kor(t)*.85,hf=lambda Z,k:B*(gur(Z/B,11,5,20,.6)*.010-yum(.34,.12,(lambda w:w[:,0]+(w[:,2]<.55)*9)(wor(Z/B,24,21)))*.007),ao=aok(.35))
    b=1.15*B;d=sm(f'Bomba_{i+1}',f,(-b,-b*.95,-b*.95),(b,b*.95,b*.95),B*.0085,[2600,2600,3000,2600,6000][i],renk,2048 if i==4 else 1024,B*.5,az=.5);d['v']=d['v']-[0,d['v'][:,1].min(),0];return d
if __name__=='__main__':
    for h in sys.argv[1:]:
        if h=='y': yarik()
        if h=='k': koni()
        if h=='l': lavcephe()
        if h=='s1': karo('bazalt_1',dict(ad='Üst üste lav tabakaları',olcek='1 birim = 1 m'),katmanli())
        if h=='s2': karo('bazalt_2',dict(ad='Bazalt sütunları, kırık yamaç',olcek='1 birim = 1 m'),sutunlar('Bazalt_sutunlari',3,0))
        if h=='s3': karo('bazalt_3',dict(ad='Bazalt sütunları, eğik öbek',olcek='1 birim = 1 m'),sutunlar('Bazalt_sutunlari_2',9,1))
        if h=='s4': [karo(f'bazalt_{4+i}',dict(ad='Gaz boşluklu iri kaya',olcek='1 birim = 1 m'),gazli(f'Gazli_kaya_{i+1}',i)) for i in(0,1)]
        if h=='b': [karo(f'volkan_bombasi_{i+1}',dict(ad=['İğ bombası','Ekmek kabuğu bomba','Ekmek kabuğu bomba, yassı','Burgulu bomba','İnsan boyunda ekmek kabuğu bomba'][i],olcek='1 birim = 1 m'),bomba(i)) for i in range(5)]
