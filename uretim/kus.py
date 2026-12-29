# Kuş takımı: SDF gövde + tüy tüy kanat (rest: açık kanat), katlama ve uçuş hareketleri
from hayvan import *
def tuy_ag(kok,yon,ust,uz,gen,egim=.0,n=5,uc=.55,asim=.35,kal=.0,mat='tuy'):
    """tek tüy: kök noktası, yön, yüzey normali; ince, uca doğru yuvarlanan yaprak"""
    yon=yon/np.linalg.norm(yon);yan=np.cross(ust,yon);yan/=np.linalg.norm(yan);V=[];t=np.linspace(0,1,n+1)**.8
    for a in t:
        w=gen*(.42+.58*min(1,a*2.6))*math.sqrt(max(0,1-max(0,(a-uc)/(1-uc))**2.2*.93));c=kok+yon*uz*a+ust*(egim*uz*(a*(1-a))*4*.25-egim*uz*a*a*.25)
        V+=[c-yan*w*asim*2*.5,c+ust*gen*.055,c+yan*w*(1-asim)*2*.5]
    F=[]
    for i in range(n):
        for j in range(2): q=i*3+j;F.append((q,q+1,q+4,q+3))
    return np.array(V),F
class Kus:
    def __init__(s,o):
        """o: ölçüler sözlüğü"""
        s.o=o;p=lambda k:np.array(o[k],float);s.p=p
        K=[('Govde',None,p('govde'),p('sirt')),('Boyun','Govde',p('boyun'),p('bas')),('Boyun2','Boyun',(p('boyun')+p('bas'))/2,p('bas')),('Bas','Boyun2',p('bas'),p('gaga')),('Cene','Bas',p('cene'),p('gaga')),('Kuyruk','Govde',p('kuyruk'),p('kuyrukuc')),('KuyrukSol','Kuyruk',p('kuyruk'),p('kuyrukuc')),('KuyrukSag','Kuyruk',p('kuyruk'),p('kuyrukuc'))]
        s.F={}
        for t,m in(('Sol',A(1,1,1)),('Sag',A(-1,1,1))):
            K+=[(t+'Kol','Govde',p('omuz')*m,p('dirsek')*m),(t+'Onkol',t+'Kol',p('dirsek')*m,p('bilek')*m),(t+'El',t+'Onkol',p('bilek')*m,p('el')*m)]
            for i in range(5): K.append((f'{t}El_{i+1}',t+'El',(p('bilek')+(p('el')-p('bilek'))*[.1,.35,.6,.8,.98][i])*m,(p('el')+A(.1,0,0))*m))
            for i in range(4): K.append((f'{t}On_{i+1}',t+'Onkol',(p('dirsek')+(p('bilek')-p('dirsek'))*[.12,.38,.64,.9][i])*m,(p('bilek')+A(0,.1,0))*m))
            K.append((t+'Ust',t+'Kol',(p('omuz')*.35+p('dirsek')*.65)*m,(p('dirsek')+A(0,.1,0))*m))
            K+=[(t+'Bacak','Govde',p('kalca')*m,p('dizk')*m),(t+'Incik',t+'Bacak',p('dizk')*m,p('ayakb')*m),(t+'Ayak',t+'Incik',p('ayakb')*m,p('parmak')*m)]
        s.I=Iskelet(K)
    def tuyler(s):
        """kanat ve kuyruk tüyleri: [(V,F,kemik,tür,sıra,taraf)]"""
        o=s.o;p=s.p;L=[];up=A(0,0,1.)
        for t,m in(('Sol',1),('Sag',-1)):
            M=A(m,1,1);D,B,E,O=p('dirsek'),p('bilek'),p('el'),p('omuz')
            N=o['npri']
            for i in range(N):   # el telekleri: içten dışa
                u=i/(N-1);k=B+(E-B)*(.04+.96*u);a=math.radians(8+ (o['uca']-8)*u**1.15);y=A(math.sin(a),math.cos(a),-.02);uz=o['lp0']+(o['lp1']-o['lp0'])*u**.9;uz*=1-.10*max(0,(u-.86)/.14);b=f'{t}El_{min(5,int(u*4.999)+1)}';V,F=tuy_ag(k+up*(.0016*i*o['ol']),y,up,uz,o['gp']*(1-.25*u),-.10,6,.80 if u<.5 else .70,.30);L.append((V*M,F,b,'pri',u,m))
            N=o['nsec']
            for i in range(N):
                u=i/(N-1);k=D+(B-D)*(.03+.94*u);a=math.radians(-10+18*u);y=A(math.sin(a),math.cos(a),-.03);V,F=tuy_ag(k-up*(.0014*(N-i)*o['ol']),y,up,o['ls0']+(o['ls1']-o['ls0'])*u,o['gs'],-.16,4,.72,.36);L.append((V*M,F,f'{t}On_{min(4,int(u*3.999)+1)}','sec',u,m))
            for i in range(o['nter']):
                u=i/(o['nter']-1);k=O+(D-O)*(.25+.72*u);a=math.radians(-16+8*u);y=A(math.sin(a),math.cos(a),-.02);V,F=tuy_ag(k-up*(.0014*(o['nsec']+o['nter']-i)*o['ol']),y,up,o['lt'],o['gs']*1.12,-.16,4,.72,.4);L.append((V*M,F,t+'Ust','ter',u,m))
            # örtüler: iki sıra üstte, bir sıra altta
            for r,(uz,g,dz,al,n) in enumerate(((o['c1'],o['gs']*1.05,.0050,0,o['nc']),(o['c1']*.62,o['gs']*.95,.0085,0,o['nc']-2),(o['c1']*.95,o['gs']*1.2,-.0055,1,o['nc']-3))):
                for i in range(n):
                    u=i/(n-1);Lk=np.linalg.norm(D-O),np.linalg.norm(B-D),np.linalg.norm(E-B);d=u*sum(Lk)*.985+.0
                    if d<Lk[0]: k=O+(D-O)*d/Lk[0];b=t+'Ust' if d>Lk[0]*.35 else t+'Kol';a=-14
                    elif d<Lk[0]+Lk[1]: q=(d-Lk[0])/Lk[1];k=D+(B-D)*q;b=f'{t}On_{min(4,int(q*3.999)+1)}';a=-10+18*q
                    else: q=(d-Lk[0]-Lk[1])/Lk[2];k=B+(E-B)*q;b=f'{t}El_{min(5,int(q*4.999)+1)}';a=8+(o['uca']-14)*q
                    a=math.radians(a);y=A(math.sin(a),math.cos(a),-.10 if not al else .06);V,F=tuy_ag(k+up*dz*o['ol2']+up*.0009*i*(1 if not al else -1)*o['ol'],y,up if not al else -up,uz*(1-.25*u),g*(1-.2*u),-.10,4,.70,.5);L.append((V*M,F,b,'ort' if not al else 'alt',u,m))
        N=o['nkuy'];k0=p('kuyruk')
        for i in range(N):
            u=i/(N-1)*2-1;a=math.radians(o['kuya']*u);y=A(math.sin(a),math.cos(a),-.10);k=k0+A(u*o['kuyg'],0,-.0014*abs(u)*N*.5*o['ol']);V,F=tuy_ag(k,y,up,o['lk']*(1-.06*abs(u)),o['gk'],-.06,4,.80,.5);L.append((V,F,'Kuyruk' if abs(u)<.34 else ('KuyrukSol' if u>0 else 'KuyrukSag'),'kuy',u,1))
        return L
    def poz(s,kok=(0,0,0),govde=(0,0,0),boyun=(0,0,0),bas=(0,0,0),cene=0,kuyruk=0,yelpaze=0,katla=(0,0),kaldir=(0,0,0),burk=(0,0,0),ayak=None,topla=0,sup=0,uzat=0):
        """katla: sol,sağ 0 açık – 1 kapalı; kaldir: kol, önkol, el yukarı açı; burk: hücum açısı"""
        I=s.I;ix=I.ix;R=lambda e:Ro.from_euler('xyz',e,degrees=True).as_matrix();D=np.tile(np.eye(3),(len(I.ad),1,1));o=s.o;p=s.p;H=p('govde')+A(*kok);G=R(govde);D[ix['Govde']]=G
        bo=np.array(boyun,float);D[ix['Boyun']]=G@R(bo*.5+A(0,0,0));D[ix['Boyun2']]=D[ix['Boyun']]@R(bo*.5);D[ix['Bas']]=D[ix['Boyun2']]@R(bas);D[ix['Cene']]=D[ix['Bas']]@R((cene,0,0));D[ix['Kuyruk']]=G@R((kuyruk,0,0));D[ix['KuyrukSol']]=D[ix['Kuyruk']]@R((0,0,-yelpaze));D[ix['KuyrukSag']]=D[ix['Kuyruk']]@R((0,0,yelpaze))
        kr=lambda a,b,t:A(*a)*(1-t)+A(*b)*t
        for t,m,kt in(('Sol',1,katla[0]),('Sag',-1,katla[1])):
            Mz=lambda e:R((e[0],e[1]*m,e[2]*m))
            # açık: birim; kapalı: kol geriye, önkol öne, el geriye
            q=lambda a:Ro.from_euler('xyz',(a[0],a[1]*m,a[2]*m),degrees=True).as_rotvec()
            def ara(a,t_): return Ro.from_rotvec(q(a)*t_).as_matrix()
            W=o['kapali'];up=Mz((burk[0],-kaldir[0],sup));K=G@(up if kt<.999 else np.eye(3))@ara((W.get('one',0),W['roll'],0),kt)@ara(W['Kol'],kt);D[ix[t+'Kol']]=K
            On=K@Mz((burk[1],-kaldir[1],-uzat))@ara(W['Onkol'],kt);D[ix[t+'Onkol']]=On;El=On@Mz((burk[2],-kaldir[2],uzat*1.2))@ara(W['El'],kt);D[ix[t+'El']]=El
            for i in range(5): D[ix[f'{t}El_{i+1}']]=El@ara((0,0,W['elf'][i]),kt)@Mz((0,0,uzat*.12*i))
            for i in range(4): D[ix[f'{t}On_{i+1}']]=On@ara((W['ony'],0,W['onf'][i]),kt)
            D[ix[t+'Ust']]=K@ara((0,0,W['ust']),kt)
            # bacak
            M=A(m,1,1);hip=H+G@(p('kalca')*M-p('govde'))
            if topla>0 or ayak is None or ayak.get(t) is None:
                e=o['topla'];D[ix[t+'Bacak']]=G@R((e[0]*topla,0,0));D[ix[t+'Incik']]=D[ix[t+'Bacak']]@R((e[1]*topla,0,0));D[ix[t+'Ayak']]=D[ix[t+'Incik']]@R((e[2]*topla,0,0))
            else:
                h,eg=np.array(ayak[t][0],float),ayak[t][1];u=(p('dizk')-p('kalca'))*M;a=(p('ayakb')-p('dizk'))*M;L1,L2=np.linalg.norm(u),np.linalg.norm(a);d=h-hip;l=np.clip(np.linalg.norm(d),abs(L1-L2)*1.05,(L1+L2)*.999);d/=np.linalg.norm(d);kk=A(0,1,0)-d*d[1];kk/=np.linalg.norm(kk);c=(L1*L1+l*l-L2*L2)/(2*L1*l);an=math.acos(np.clip(c,-1,1));dz=hip+(d*math.cos(an)+kk*math.sin(an))*L1;D[ix[t+'Bacak']]=aci3(u,dz-hip).as_matrix();D[ix[t+'Incik']]=aci3(a,hip+d*l-dz).as_matrix();D[ix[t+'Ayak']]=R((eg,0,0))
        return D,H
    def klip(s,fn,T,dongu=True,fps=30):
        F=int(round(T*fps));O=[s.poz(**fn(f/F)) for f in range(F+1)];D=np.stack([o[0] for o in O]);H=np.stack([o[1] for o in O])
        if dongu: D[-1]=D[0];H[-1]=H[0]
        return D,H
    def yuru(s,T,adim,kald,poz0,bas_ileri=.02,sal=2.,bob=.003):
        p=s.p
        def fn(u):
            ay={}
            for t,m,f in(('Sol',1,0),('Sag',-1,.5)):
                k=(u+f)%1;b=p('ayakb')*A(m*.72,1,1)
                if k<.62: q=k/.62;y=-adim/2+adim*q;z=0;eg=0;
                else: q=(k-.62)/.38;e=q*q*(3-2*q);y=adim/2-adim*e;z=kald*math.sin(PI*q);eg=-45*math.sin(PI*q)
                r=yum(.80,1,k/.62) if k<.62 else 0;ay[t]=((b[0],b[1]+y,b[2]+z+r*s.o['topukk']),eg if k>=.62 else 28*r*0)
            w=2*PI*u;st=((2*u)%1);hb=bas_ileri*(yum(0,.35,st)-yum(.35,1,st));d=dict(poz0);d['ayak']=ay;d['kok']=(sal*.0012*math.sin(w),0,-.002+bob*math.cos(2*w));d['govde']=tuple(A(*poz0.get('govde',(0,0,0)))+A(1.2*math.sin(2*w),1.6*math.sin(w),2.5*math.sin(w)));b0=A(*poz0.get('boyun',(0,0,0)));hx=hb/s.o['boyunL']*57.3;d['boyun']=tuple(b0+A(hx-hb*0,0,-2.5*math.sin(w)));d['bas']=tuple(A(*poz0.get('bas',(0,0,0)))-A(hx,0,0));return d
        return s.klip(fn,T)
