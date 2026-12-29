# Dört ayaklı: iskelet ölçülerinden hareket üretici
from hayvan import *
KAPAK=122.
def kapaklar(BM,R,mat):
    """göz kapakları: açık duruşta yukarı dönük kap"""
    L=[]
    for sg in(1,-1):
        o=torna([(R*math.sin(a),-R*math.cos(a)) for a in np.linspace(.001,math.radians(74),6)],mat,14,alt=False,ust=False,aci=80);koy(o,(0,0,0),(-90+0,0,0));c=yuzeyden_v(o);c=c*(1 if c[:,1].mean()<0 else -1);o.data.vertices.foreach_set('co',(c@Ro.from_euler('x',-KAPAK,degrees=True).as_matrix().T+BM*A(sg,1,1)).astype(np.float32).ravel());o.data.update();L.append(o)
    return birles(L,'kapaklar')
def kapakW(V,W,I): W[V[:,0]>0,I.ix['SolKapak']]=1;W[V[:,0]<=0,I.ix['SagKapak']]=1;return W
def kuyruk_yere(K,d,r=.028,adim=1.):
    """kuyruk kökünü, hiçbir eklem yere girmeyecek en alçak açıya getir"""
    best=None
    for a in np.arange(-60,110,adim):
        q=[list(x) for x in d['kuyruk']];q[0][0]=a;e=dict(d,kuyruk=[tuple(x) for x in q]);D,H=K.poz(**e);P=konum(K.I,D[None],H[None])[0];i=K.I.ix['Kuyruk5'];u=P[i]+D[i]@(K.I.U[i]-K.I.J[i]);z=min(min(P[K.I.ix[f'Kuyruk{k}']][2] for k in(2,3,4,5)),u[2])
        if abs(z-r)<(best[0] if best else 9): best=(abs(z-r),e)
    return best[1]
class Dort:
    """N: nokta sözlüğü (Sol taraf +x). kemikler ve hareketler ortak"""
    def __init__(s,N):
        s.N={k:np.array(v,float) for k,v in N.items()};n=s.N;K=[('Kalca',None,n['kalca'],n['bel1']),('Bel1','Kalca',n['bel1'],n['bel2']),('Bel2','Bel1',n['bel2'],n['gogus']),('Gogus','Bel2',n['gogus'],n['boyun']),('Boyun','Gogus',n['boyun'],n['bas']),('Bas','Boyun',n['bas'],n['burun']),('Cene','Bas',n['cene'],n['ceneuc'])]
        for i in range(5): K.append((f'Kuyruk{i+1}','Kalca' if i==0 else f'Kuyruk{i}',n[f'k{i}'],n[f'k{i+1}']))
        for t,m in(('Sol',A(1,1,1)),('Sag',A(-1,1,1))):
            K+=[(f'{t}Kulak','Bas',n['kulak']*m,n['kulakuc']*m),(f'{t}Kurek','Gogus',n['kurek']*m,n['omuz']*m),(f'{t}Pazu',f'{t}Kurek',n['omuz']*m,n['dirsek']*m),(f'{t}Onkol',f'{t}Pazu',n['dirsek']*m,n['bilek']*m),(f'{t}OnPati',f'{t}Onkol',n['bilek']*m,n['onparmak']*m),(f'{t}Uyluk','Kalca',n['uyluk']*m,n['diz']*m),(f'{t}Baldir',f'{t}Uyluk',n['diz']*m,n['topuk']*m),(f'{t}Tarak',f'{t}Baldir',n['topuk']*m,n['ayak']*m),(f'{t}ArkaPati',f'{t}Tarak',n['ayak']*m,n['arkaparmak']*m)]
        if 'goz' in n: K+=[('SolKapak','Bas',n['goz'],n['goz']+A(0,-.01,0)),('SagKapak','Bas',n['goz']*A(-1,1,1),n['goz']*A(-1,1,1)+A(0,-.01,0))]
        s.I=Iskelet(K);s.boy=n['kurek'][2]
    def poz(s,kok=(0,0,0),kalca=(0,0,0),bel=((0,0,0),(0,0,0)),gogus=(0,0,0),boyun=(0,0,0),bas=(0,0,0),cene=0,kuyruk=None,kulak=(0,0),pati={},goz=0.):
        """açılar derece (x: öne eğ +, y: yatır, z: dön); pati: {'SolOn':(konum, taban eğimi, bilek açı)...} dünya konumu"""
        I=s.I;n=s.N;D=np.tile(np.eye(3),(len(I.ad),1,1));R=lambda e:Ro.from_euler('xyz',e,degrees=True).as_matrix();ix=I.ix
        H=n['kalca']+A(*kok);D[ix['Kalca']]=R(kalca);D[ix['Bel1']]=D[ix['Kalca']]@R(bel[0]);D[ix['Bel2']]=D[ix['Bel1']]@R(bel[1]);D[ix['Gogus']]=D[ix['Bel2']]@R(gogus);D[ix['Boyun']]=D[ix['Gogus']]@R(boyun);D[ix['Bas']]=D[ix['Boyun']]@R(bas);D[ix['Cene']]=D[ix['Bas']]@R((cene,0,0))
        if 'SolKapak' in ix: D[ix['SolKapak']]=D[ix['SagKapak']]=D[ix['Bas']]@R((KAPAK*goz,0,0))
        q=D[ix['Kalca']]
        for i in range(5): q=q@R(kuyruk[i] if kuyruk is not None else (0,0,0));D[ix[f'Kuyruk{i+1}']]=q
        for t,sg in(('Sol',1),('Sag',-1)): D[ix[t+'Kulak']]=D[ix['Bas']]@R((kulak[0],sg*kulak[1],0))
        P=konum(I,D[None],H[None])[0];v=lambda a,b,m:(n[b]-n[a])*m
        for t,m in(('Sol',A(1,1,1)),('Sag',A(-1,1,1))):
            for u,(k0,k1,k2,k3),(a,b,c,d,e) in(('On',('Pazu','Onkol','OnPati',None),('omuz','dirsek','bilek','onparmak',None)),('Arka',('Uyluk','Baldir','Tarak','ArkaPati'),('uyluk','diz','topuk','ayak','arkaparmak'))):
                g=pati.get(t+u)
                if g is None: continue
                hd,taban,egim=np.array(g[0],float),g[1],g[2];yn=g[3] if len(g)>3 else 0.;Z=Ro.from_euler('z',yn,degrees=True).as_matrix()
                if u=='On':   # hd: bilek değil pati ucu tabanı → bilek konumu
                    top=ix[t+'Kurek'];# kürek kemiği hedefe doğru hafif döner
                    P0=P[ix[t+'Kurek']];ra=v('kurek','omuz',m);om=P0+D[ix['Gogus']]@ra;rel=np.array([hd[0]-n['bilek'][0]*m[0],hd[1]-(P0[1]),0]);ks=np.clip(-(hd-om)[1]*g[4] if len(g)>4 else -((hd-om)@A(0,1,0))*(26/s.boy),-26,26);D[ix[t+'Kurek']]=R((-ks,0,0))@D[ix['Gogus']];om=P0+D[ix[t+'Kurek']]@ra
                    Dp=Z@R((egim,0,0));D[ix[t+'OnPati']]=Dp;hed=hd;ust,alt=v('omuz','dirsek',m),v('dirsek','bilek',m);k=A(0,1,.55 if om[2]<.42*n['omuz'][2] else 0);kok_=om;b0,b1,b2=ix[t+'Pazu'],ix[t+'Onkol'],None
                else:
                    Dt=Z@R((egim,0,0));D[ix[t+'Tarak']]=Dt;D[ix[t+'ArkaPati']]=Z@R((taban,0,0));hed=hd-Dt@v('topuk','ayak',m);ust,alt=v('uyluk','diz',m),v('diz','topuk',m);k=A(0,-1,0)+A(m[0]*.5,0,2.6)*(g[5] if len(g)>5 else 0.);kok_=H+D[ix['Kalca']]@(n['uyluk']*m-n['kalca']);b0,b1=ix[t+'Uyluk'],ix[t+'Baldir']
                L1,L2=np.linalg.norm(ust),np.linalg.norm(alt);d=hed-kok_;l=np.linalg.norm(d);l=np.clip(l,abs(L1-L2)*1.02,(L1+L2)*.9995);d=d/np.linalg.norm(d);kk=Z@k if u=='Arka' or 1 else k;kk=D[ix['Gogus' if u=='On' else 'Kalca']]@kk*.6+kk*.4;kk=kk-d*(kk@d);kk/=np.linalg.norm(kk);c=(L1*L1+l*l-L2*L2)/(2*L1*l);a1=math.acos(np.clip(c,-1,1));dz=kok_+(d*math.cos(a1)+kk*math.sin(a1))*L1;uc=kok_+d*l
                def don(rv,hv,yan0=A(1,0,0)):   # rest vektörü + yan ekseni hedefe oturt
                    def F(x,y): x=x/np.linalg.norm(x);z=np.cross(y,x);z/=np.linalg.norm(z);return np.stack([np.cross(x,z),x,z],1)
                    return F(hv,np.cross(kk,d)*sgn)@F(rv,A(1,0,0)).T
                sgn=np.sign((np.cross(kk,d))@A(1,0,0)) or 1
                D[b0]=don(ust,dz-kok_);D[b1]=don(alt,uc-dz)
        return D,H
    # -- yürüyüş üretici
    def yuru(s,T,adim,faz,duty,kaldir,sal=.0,bob=(.004,0.),egil=2.,bel_=3.,bas_=2.,kuyruk=None,one=0.,ko=0.,cok=0.,spine=0.,flex=0.,uc=False,gen=1.,kf=None,kulak=(0,0)):
        F=max(8,int(round(T*30)));O=[];n=s.N
        for f in range(F+1):
            u=f/F;w=2*PI*u;pt={}
            for (ad,p0,on) in(('SolOn','bilek',1),('SagOn','bilek',1),('SolArka','ayak',0),('SagArka','ayak',0)):
                sg=1 if ad.startswith('Sol') else -1;t=(u+faz[ad])%1;b=n[p0]*A(sg*gen,1,1);dt=duty[0 if on else 1]
                if t<dt: k=t/dt;y=-adim/2+adim*k;z=0.;ek=0;
                else:
                    k=(t-dt)/(1-dt);kk=k*k*(3-2*k);y=adim/2-adim*kk;z=kaldir[0 if on else 1]*math.sin(PI*k)**1.15*(1.15-.3*k)
                # pati eğimi: basışta düz, sonda topuk kalkar, havada bükülür
                if on: eg=(62*yum(.78,1,t/dt) if t<dt else 62*(1-yum(.0,.75,k))+0)*(1.)*( .55 if uc else .8);yk=(max(0,eg)/90)*np.linalg.norm(n['onparmak']-n['bilek'])*.62
                else: eg=(-34*yum(.55,1,t/dt)*1 if t<dt else -34*(1-yum(0,.7,k))+16*math.sin(PI*k))*(1.25 if uc else 1);yk=0
                if on: pt[ad]=((b[0],b[1]+y+one,b[2]+z+yk),0,eg)
                else:
                    tb=(-eg*-1*.0 if t<dt else 0);kal=max(0,-eg)/90*np.linalg.norm(n['arkaparmak']-n['ayak'])*.25 if t<dt else 0;pt[ad]=((b[0],b[1]+y+one,b[2]+z+kal),(0 if t<dt else 26*math.sin(PI*min(1,k*1.3))*(k<.77)),eg)
            q=lambda a:math.sin(w+a);kq=[(kuyruk[0][i]+kuyruk[1]*math.sin(2*w-.7*i)*.4,0,kuyruk[2]*math.sin(w-.6*i)) for i in range(5)] if kuyruk else None
            fl=flex*math.sin(w+spine);O.append(s.poz(kok=(sal*q(.3),0,-cok+bob[0]*math.sin(2*w+bob[1])+(ko*math.sin(w+spine+PI/2))),kalca=(egil*math.sin(2*w)+fl,1.5*q(1.2),bel_*q(0)),bel=((-fl*.7,0,-bel_*.8*q(0)),(-fl*.7,0,-bel_*.8*q(0))),gogus=(-fl*.35,-1.5*q(1.2),-bel_*.4*q(0)),boyun=((kf or (0,0))[0]+bas_*math.sin(2*w+1.),0,bel_*.5*q(0)),bas=((kf or (0,0))[1]-bas_*.9*math.sin(2*w+1.)+fl*.6,0,bel_*.5*q(0)),kuyruk=kq,kulak=kulak,pati=pt))
        D=np.stack([o[0] for o in O]);H=np.stack([o[1] for o in O]);D[-1]=D[0];H[-1]=H[0];return D,H
    def anahtar(s,K,T,fps=30,dongu=False):
        """K: [(t, poz sözlüğü)] — parametre uzayında yumuşak ara değer"""
        def duz(d):
            o=[];o+=list(d.get('kok',(0,0,0)));o+=list(d.get('kalca',(0,0,0)));b=d.get('bel',((0,0,0),(0,0,0)));o+=list(b[0])+list(b[1]);o+=list(d.get('gogus',(0,0,0)))+list(d.get('boyun',(0,0,0)))+list(d.get('bas',(0,0,0)))+[d.get('cene',0)];ku=d.get('kuyruk') or [(0,0,0)]*5;o+=[x for k in ku for x in k];o+=list(d.get('kulak',(0,0)))+[d.get('goz',0.)]
            for p in('SolOn','SagOn','SolArka','SagArka'):
                sg=1 if p[:3]=='Sol' else -1;g=d.get('pati',{}).get(p) or (s.N['bilek' if p.endswith('On') else 'ayak']*A(sg,1,1),0,0);o+=list(g[0])+[g[1],g[2],g[3] if len(g)>3 else 0,g[5] if len(g)>5 else 0]
            return np.array(o,float)
        t=[k[0] for k in K];V=np.stack([duz(k[1]) for k in K]);F=int(round(T*fps));x=np.arange(F+1)/fps;Y=Pc(t,V)(np.clip(x,t[0],t[-1]));O=[]
        for y in Y:
            i=0
            def al_(n):
                nonlocal i;r=tuple(y[i:i+n]);i+=n;return r
            d=dict(kok=al_(3),kalca=al_(3),bel=(al_(3),al_(3)),gogus=al_(3),boyun=al_(3),bas=al_(3),cene=al_(1)[0],kuyruk=[al_(3) for _ in range(5)],kulak=al_(2),goz=al_(1)[0]);p={}
            for a in('SolOn','SagOn','SolArka','SagArka'): g=al_(7);p[a]=(g[:3],g[3],g[4],g[5],26/s.boy,g[6]) if a.endswith('Arka') else (g[:3],g[3],g[4],g[5])
            d['pati']=p;O.append(s.poz(**d))
        D=np.stack([o[0] for o in O]);H=np.stack([o[1] for o in O])
        if dongu: D[-1]=D[0];H[-1]=H[0]
        return D,H
def otur_zemine(isk,V,W,kl,yaz_=True):
    """hiçbir köşe yerin altına inmesin: gövdeyi gerekirse kaldır; en alt noktayı raporla"""
    O={}
    for a,(D,H) in kl.items():
        H=H.copy();z=np.array([bicim(isk,V,W,D,H,f)[:,2].min() for f in range(len(D))]);O[a]=(D,H);print(f'   {a}: {len(D)/30:.2f} sn  en alt {z.min()*100:.1f}..{z.max()*100:.1f} cm')
    return O
