# Giysi dolabı: Insan üstüne hazır parçalar
from insan import *
from ur import _ob,_mat
BOL=int(os.environ.get('BOL','1'))
from insan import _nor as _nor_
import ur as _ur
_ur.AYIR_ON=False
class Kisi(Insan):
    def __init__(s,ad,uzun,cins='male',**k):
        yeni();from yuzler import YUZ;k['ek']={**k.get('ek',{}),**YUZ.get(ad,{})};super().__init__(ad,uzun,cins,**k);s.V0=s.V();s.carp=purussuz(s);E=s.E;s.hip=E['Hips'][1];s.diz=E['LeftLeg'][1];s.boyun=E['Neck'];s.omuz=E['LeftArm'];s.bilek=E['LeftFoot'][1];s.gv=agk(s,KOL)[:13380]<.35
        s.kw={y:kolt(s,y)[1][:13380]>.35 for y in('Left','Right')};s.kd_={}
        for y in('Left','Right'): a,b,c=E[y+'Arm'],E[y+'ForeArm'],E[y+'Hand'];s.kd_[y]=(a,(b-a)/np.linalg.norm(b-a),np.linalg.norm(b-a),b,(c-b)/np.linalg.norm(c-b),np.linalg.norm(c-b))
        s.kollen=s.kd_['Left'][2]+s.kd_['Left'][5];s.alt_=[];s.ag_={};s.hi=[];s.lo=[];s.sert_=[];s.gizle=np.zeros(13380,bool);s.GA=govdeagac(s)
    def kt(s,V,y):
        a,d,L,b,e,L2=s.kd_[y];t=(V-a)@d;u=L+(V-b)@e;return np.where(t<L,t,np.maximum(u,L*.98))
    def kf(s,V,L):
        r=np.full(len(V),9.)
        for y,w in s.kw.items(): r[w]=np.minimum(r[w],L-s.kt(V[w],y))
        return r
    def kolT(s,P):
        """boyama için: (kol boyunca t, kolda mı)"""
        V=np.stack([P[:,0],P[:,2],-P[:,1]],1);y=np.where(P[:,0]>0,0,1);t=np.where(P[:,0]>0,s.kt(V,'Left'),s.kt(V,'Right'));r=np.full(len(P),9.)
        for y_,m in(('Left',P[:,0]>0),('Right',P[:,0]<=0)):
            a,d,L,b,e,L2=s.kd_[y_];v=V[m];t1=np.clip((v-a)@d,-.1,L);t2=np.clip((v-b)@e,0,L2+.1);r[m]=np.minimum(np.linalg.norm(v-a-d*t1[:,None],axis=1),np.linalg.norm(v-b-e*t2[:,None],axis=1))
        return t,(t>.03)&(np.abs(P[:,0])>s.omuz[0]*.93)&(r<.125)
    def kolA(s,P):
        """kol ekseni çevresinde yay uzunluğu (m): desen kol boyunca düzgün aksın"""
        V=np.stack([P[:,0],P[:,2],-P[:,1]],1);o=np.zeros(len(P))
        for y,m in(('Left',P[:,0]>0),('Right',P[:,0]<=0)):
            a,d,L,b,e,L2=s.kd_[y];v=V[m];f1=np.array([0,0,1.]);f2=np.cross(d,f1);f2/=np.linalg.norm(f2);w=v-a-d*((v-a)@d)[:,None];w2=v-b-e*((v-b)@e)[:,None];k=yum(L-.05,L+.05,(v-a)@d)[:,None];w=w*(1-k)+w2*k;o[m]=np.arctan2(w@f2,w@f1)*.052
        return o
    def disbukey(s,o,ust_=.17):
        """kalça altında kumaş iki kaba et arasına girmesin: yatay kesiti dışbükeyleştir"""
        from scipy.spatial import ConvexHull
        V=ks(o);h=s.hip;cz=s.E['Hips'][2];m=np.nonzero((V[:,1]<h+ust_)&(np.abs(V[:,0])<.255))[0]
        if len(m)<12: return
        on_=V[m];Q=on_[:,[0,2]]-[0,cz];ys=on_[:,1];T_=np.arctan2(Q[:,1],Q[:,0]);R=np.hypot(Q[:,0],Q[:,1]);yeni_=R.copy()
        for i in range(len(m)):
            k=np.abs(ys-ys[i])<.022;q=Q[k]
            if len(q)<6: continue
            try: hl=q[ConvexHull(q).vertices]
            except Exception: continue
            d=np.array([math.cos(T_[i]),math.sin(T_[i])]);a=hl;b=np.roll(hl,-1,0);e=b-a;den=d[0]*e[:,1]-d[1]*e[:,0];ok=np.abs(den)>1e-9;t=np.where(ok,(a[:,0]*e[:,1]-a[:,1]*e[:,0])/np.where(ok,den,1),-1);u=np.where(ok,(a[:,0]*d[1]-a[:,1]*d[0])/np.where(ok,den,1),-1);g=ok&(t>0)&(u>=-1e-6)&(u<=1+1e-6)
            if g.any(): yeni_[i]=max(R[i],t[g].max())
        w=np.clip((h+ust_-ys)/(ust_*.85),0,1);w=w*w*(3-2*w);r=R*(1-w)+yeni_*w;V[m,0]=np.cos(T_)*r;V[m,2]=cz+np.sin(T_)*r;ks_yaz(o,V)
    def gorunmez(s,C,N,ED,ort,pay=.022,yakin=.012,halka=2):
        """C: noktalar, N: normaller (blender ekseni). ort: üstteki nesneler. Dışarıdan hiç görünmeyen noktalar True"""
        if not ort: return np.zeros(len(C),bool)
        from scipy.spatial import cKDTree
        T=agac(ort);kum=[s.ag_[o.name.rstrip('_') if o.name.rstrip('_') in s.ag_ else o.name] for o in ort if (o.name in s.ag_ or o.name.rstrip('_') in s.ag_ or o.name[:-1] in s.ag_) and (o.name in s.ag_ or o.name[:-1] in s.ag_)] if 0 else []
        for o in ort:
            k=o.name if o.name in s.ag_ else (o.name[:-1] if o.name[:-1] in s.ag_ else None)
            if k: kum.append((agac(o),s.ag_[k]['hep']))
        i=np.arange(26)+.5;ph=i*2.399963;ct=1-i/26*.90;st=np.sqrt(1-ct*ct);Y_=np.stack([np.cos(ph)*st,np.sin(ph)*st,ct],1);vis=np.zeros(len(C),bool);yak=np.zeros(len(C),bool)
        D_=[]
        for t,sn in kum: D_.append(sn.query(C)[0])
        for j in range(len(C)):
            c=Vc(C[j])
            for (t,sn),d in zip(kum,D_):
                if d[j]<pay: continue
                h=t.find_nearest(c,.035)
                if h[0] is not None and (h[3]<yakin or (c-h[0]).dot(h[1])>0) and sn.query(np.array(h[0]))[0]>pay: yak[j]=1;break
            if yak[j]: continue
            n=Vc(N[j])
            if n.length<1e-6: continue
            q=n.to_track_quat('Z','Y');b=c+n*.0008
            for y in Y_:
                if T.ray_cast(b,q@Vc(y),1.2)[0] is None: vis[j]=1;break
        kal=vis.copy()
        for _ in range(halka):
            k2=kal.copy();np.logical_or.at(k2,ED[:,0],kal[ED[:,1]]);np.logical_or.at(k2,ED[:,1],kal[ED[:,0]]);kal=k2
        return ~kal|yak
    def altsil(s,pay=.022):
        """üstteki giysinin altında, dışarıdan hiç görünmeyen yüzleri at"""
        G=[(o.name,o) for o in s.alt_ if o.name in s.ag_];n=0;lo={o.name:o for o in s.lo}
        for i,(a,_) in enumerate(G):
            l=lo.get(a+'_')
            ust=[lo[b+'_'] for b,_ in G[i+1:] if b+'_' in lo]
            if l is None or not ust: continue
            me=l.data;C=np.array([v.co for v in me.vertices]);N=np.array([v.normal for v in me.vertices]);ED=np.array([e.vertices[:] for e in me.edges]);g=s.gorunmez(C,N,ED,ust,pay,halka=1)
            bm=bmesh.new();bm.from_mesh(me);bm.verts.ensure_lookup_table();F_=[f for f in bm.faces if all(g[v.index] for v in f.verts)];n+=len(F_);bmesh.ops.delete(bm,geom=F_,context='FACES');bm.to_mesh(me);bm.free()
        # ten
        V=s.V0[:13380];C=bl(V);F=mh.govde()[0];F=F[F.max(1)<13380];N=bl(_nor_(V,F));ED=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]);ort=[o for o in s.lo if o.name in lo and len(o.data.polygons)>60];g=s.gorunmez(C,N,ED,ort,pay,halka=2)
        ay_=V[:,1]<s.bilek-.005 if hasattr(s,'ay') else np.zeros(13380,bool);esk=s.gizle.copy();bas_=V[:,1]>s.boyun[1]+.035;s.gizle=(g|esk)&~(bas_&~esk)
        print(f'  gizlenen: giysi {n} yüz, ten {esk.sum()} -> {s.gizle.sum()} tepe');return n
    def ag(s,ad,yer,P):
        """giysi ağzına uzaklık (yaka/kol/etek)"""
        t=s.ag_[ad][yer];return t.query(P)[0].astype(np.float32) if t is not None else np.full(len(P),9.,np.float32)
    def yk(s,V,ac=.012,eg=.55): return (s.boyun[1]+ac-eg*(V[:,2]-s.boyun[2]))-V[:,1]
    def etekagirlik(s,l,ust=.02,gec=.15,guc=1.):
        """uzun etek/önlük: kumaş altındaki bacağı izlesin (otururken, koşarken bacak dışarı çıkmasın)"""
        V=ks(l);G={g.index:g.name for g in l.vertex_groups}
        for a in('LeftUpLeg','RightUpLeg','LeftLeg','RightLeg'):
            if a not in l.vertex_groups: l.vertex_groups.new(name=a)
        for v in l.data.vertices:
            y=V[v.index,1];t=float(np.clip((s.hip+ust-y)/gec,0,1));t=t*t*(3-2*t)*guc
            if t<=0: continue
            x=V[v.index,0];sl=float(np.clip(x/.13+.5,0,1));sl=sl*sl*(3-2*sl);k=float(np.clip((s.diz+.05-y)/.12,0,1));W={G[g.group]:g.weight*(1-t) for g in v.groups if g.group in G}
            for n_,w_ in(('LeftUpLeg',sl*(1-k)),('LeftLeg',sl*k),('RightUpLeg',(1-sl)*(1-k)),('RightLeg',(1-sl)*k)): W[n_]=W.get(n_,0)+w_*t
            for n_,w_ in W.items(): l.vertex_groups[n_].add([v.index],w_,'REPLACE')
        return l
    def _son(s,o,hedef,kal,ic,pay=None):
        # açık ağızları yumuşat
        bm=bmesh.new();bm.from_mesh(o.data)
        for tu in range(60):
            n={}
            for v in bm.verts:
                if v.is_boundary and (tu<10 or (v.co.z<s.hip+.12 and abs(v.co.x)<.27 and v.co.z>s.diz)):
                    k=[e.other_vert(v) for e in v.link_edges if e.is_boundary]
                    if len(k)==2: n[v]=v.co*.5+(k[0].co+k[1].co)*.25
            for v,c in n.items(): v.co=c
        # ağız çevresini ve genel yüzeyi hafifçe düzelt (kırık çizgi kalmasın)
        from scipy.spatial import cKDTree
        bv=[v for v in bm.verts if v.is_boundary];kt=cKDTree(np.array([v.co for v in bv]));C=np.array([v.co for v in bm.verts]);dd,_=kt.query(C);bm.verts.index_update();ed=np.array([[e.verts[0].index,e.verts[1].index] for e in bm.edges]);nb=np.zeros(len(C),bool);nb[[v.index for v in bv]]=1;w=np.clip(.55-dd/.07*.5,.06,.55);w[nb]=0;w=w[:,None]
        for _ in range(8):
            S=np.zeros_like(C);n_=np.zeros(len(C));np.add.at(S,ed[:,0],C[ed[:,1]]);np.add.at(S,ed[:,1],C[ed[:,0]]);np.add.at(n_,ed[:,0],1);np.add.at(n_,ed[:,1],1);C=C*(1-w)+S/n_[:,None]*w
        for v,c in zip(bm.verts,C): v.co=c
        bm.to_mesh(o.data);disa_it(o,[s.carp]+s.alt_[-2:],.006,2);C=np.empty(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',C);C=C.reshape(-1,3)
        for _ in range(3): S=np.zeros_like(C);n_=np.zeros(len(C));np.add.at(S,ed[:,0],C[ed[:,1]]);np.add.at(S,ed[:,1],C[ed[:,0]]);np.add.at(n_,ed[:,0],1);np.add.at(n_,ed[:,1],1);C=np.where(nb[:,None],C,C*.7+S/n_[:,None]*.3)
        o.data.vertices.foreach_set('co',C.ravel());o.data.update();bm.free();bm=bmesh.new();bm.from_mesh(o.data);bv=[v for v in bm.verts if v.is_boundary]
        B=np.array([v.co for v in bv]+[tuple(e.verts[0].co*(1-u)+e.verts[1].co*u) for e in bm.edges if e.is_boundary for u in np.linspace(0,1,2+int(e.calc_length()/.0025))[1:-1]]);ye=(B[:,2]>s.boyun[1]-.32)&(np.abs(B[:,0])<.15);t_,k_=s.kolT(B);s.ag_[o.name]=dict(hep=cKDTree(B),yaka=cKDTree(B[ye]) if ye.any() else None,kol=cKDTree(B[~ye&(np.abs(B[:,0])>.17)&(B[:,2]>s.hip+.12)|(k_&~ye)]) if (~ye&(np.abs(B[:,0])>.17)&(B[:,2]>s.hip+.12)|(k_&~ye)).any() else None,etek=cKDTree(B[~ye&(B[:,2]<s.hip+.12)&~k_]) if (~ye&(B[:,2]<s.hip+.12)&~k_).any() else None)
        bm.to_mesh(o.data);bm.free();l=o.copy();l.data=o.data.copy();bpy.context.collection.objects.link(l);azalt(l,hedef);disa_it(l,[s.carp]+s.alt_[-2:-1],.004,1)
        if ic and not getattr(s,'icsiz',0): kenar(l,kal,ic)
        l.name=o.name+'_';s.alt_.append(o);s.hi.append(o);s.lo.append(l);return l
    def ust(s,ad,mat,kol=.23,yaka=.012,etek_=.075,egim=.55,bol=(.014,.022),alt=-.02,hedef=4700,acil=.01,on=0,onalt=None,sert=12,bukul=.05,kare=32,kal=.003,katman=0,kolbol=None,vyaka=None,sinir=None):
        """üst giysi. kol: omuzdan uzunluk (<=0 kolsuz), etek_: kalça altına uzama, on>0: önü açık (yarı aralık), vyaka: (derinlik) V yaka"""
        hip=s.hip;f_=lambda V:np.minimum(np.minimum(np.where(s.gv,V[:,1]-(hip+alt),9.),s.yk(V,yaka,egim)),s.kf(V,kol))
        def f(V):
            r=f_(V)
            if vyaka: d,w=vyaka;tp=s.boyun[1]+yaka;v=np.abs(V[:,0])-w*np.clip((V[:,1]-(tp-d))/d,0,1.2);r=np.where((V[:,2]>s.boyun[2]+.0)&s.gv,np.minimum(r,np.where(V[:,1]>tp-d-.01,v,9)),r)
            if on: r=np.where((V[:,2]>.02)&s.gv,np.minimum(r,np.abs(V[:,0])-on),r)
            return r
        a,b=bol
        def pf(V):
            p=a+b*np.clip((s.omuz[1]-.03-V[:,1])/.3,0,1)+katman;t,k=s.kolT(bl(V));kb=(a+b*.75) if kolbol is None else kolbol;u=np.clip(t/max(kol,.05),0,1);return np.where(k,(kb*(1-u**2)+(.009 if kol>.4 else kb)*u**2)+katman,p)
        o=kabuk(s,ad,mat,f,pf,12)
        if alt<.04: s.disbukey(o)
        if etek_: etek(o,None,etek_,max(2,int(etek_/.026)),acil,(0,0),lambda p:p[1]<hip+alt+.055 and abs(p[0])<.33,yatay=bool(on))
        v=ks(o);t=yum(.022,.0,s.yk(v,yaka,egim))*(np.abs(v[:,0])<.16)
        if on or vyaka: t=np.maximum(t*(v[:,2]<.05),yum(.03,.0,s.yk(v,yaka,egim))*(v[:,2]<.06))
        benzet(o,[s.carp]+s.alt_,tut=t,kare=kare,bol=BOL,sert=sert,bukul=bukul);s.gizle|=(np.minimum(f(s.V0[:13380]),s.yk(s.V0[:13380],yaka,egim)-.022)>.013)|((s.V0[:13380,1]>s.omuz[1]-.10)&(np.abs(s.V0[:13380,0])>.105)&(s.kf(s.V0[:13380],kol)>.013)&(s.V0[:13380,1]<s.boyun[1]-.005));l=s._son(o,hedef,kal,.013);l['etek']=float(ks(o)[:,1].min())
        if etek_>.14: s.etekagirlik(l)
        return l
    def alt(s,ad,mat,paca=None,bel=.085,bol=(.008,.04),us=.8,hedef=2600,kare=30,sert=10,bukul=.05,kal=.003,kat=0,ic=.013):
        """pantolon/şort. paca: metre cinsinden alt yükseklik"""
        hip=s.hip;p=s.diz+.075 if paca is None else paca;f=lambda V:np.where(s.gv,np.minimum(hip+bel-V[:,1],V[:,1]-p),-9.);a,b=bol
        o=kabuk(s,ad,mat,f,lambda V:a+kat+b*np.clip((hip+.06-V[:,1])/(hip-max(p,s.diz-.1)),0,1)**us,10);benzet(o,[s.carp]+s.alt_,tut=yum(hip+bel-.05,hip+bel-.01,ks(o)[:,1]),kare=kare,bol=BOL,sert=sert,bukul=bukul);s.gizle|=(f(s.V0[:13380])>.015);return s._son(o,hedef,kal,ic)
    def siki(s,ad,mat,alan,pay=.005,hedef=900,duz=1):
        """vücuda oturan parça (çorap, eldiven)"""
        o=kabuk(s,ad,mat,alan,lambda V:pay+0*V[:,0],duz);disa_it(o,[s.carp] if 0 else [],.0015);azalt(o,hedef);s.lo.append(o);s.hi.append(o);s.gizle|=alan(s.V0[:13380])>.02;return o
    def corap(s,mat,ust_=None,hedef=900): 
        u=s.diz-.05 if ust_ is None else ust_;return s.siki('corap',mat,lambda V:np.where(s.gv,np.minimum(u-V[:,1],V[:,1]-(s.bilek-.012)),-9.),.006,hedef)
    def ayakkabi(s,tur,mat,hedef=2000,alt='shoes04'):
        o=ayak(s,alt,mat,hedef);v=ks(o);s.TB=v[:,1].min()
        for sg in(1,-1):   # taban, saya izinden en çok 3-4 mm taşsın
            m=v[:,0]*sg>0;u=m&(v[:,1]>s.TB+.026)&(v[:,1]<s.TB+.075);t=m&(v[:,1]<=s.TB+.026);y0,y1=v[u,2].min(),v[u,2].max();yv=v[t,2];k=.0035;v[t,2]=np.where(yv>y1+k,y1+k+(yv-y1-k)*.15,np.where(yv<y0-k,y0-k+(yv-y0+k)*.15,yv))
        ks_yaz(o,v)
        s.lo.append(o);s.hi.append(o);s.gizle|=s.V0[:13380,1]<s.bilek-.005;s.ay=o;L=v[v[:,0]>0];s.ayy=(-L[:,2]).min(),(-L[:,2]).max();s.fx=(s.E['LeftFoot'][0]+s.E['LeftToeBase'][0])/2+.006
        s.cx=lambda y:float(np.median(L[(np.abs(-L[:,2]-y)<.02)&(L[:,1]<s.TB+.02)][:,0]));c_=o.copy();c_.data=o.data.copy();bpy.context.collection.objects.link(c_);c_.hide_render=True;s.alt_.append(c_);return o
    def disler(s,mat):
        DV=bl(ks(s.ay))
        for sx in(-1,1):
            for ty,w in((.12,.018),(.26,.028),(.40,.027),(.80,.021),(.92,.017)):
                y=s.ayy[0]+(s.ayy[1]-s.ayy[0])*ty
                for k in(-1,1): X_=sx*(s.cx(y)+k*w);yk_=np.hypot(DV[:,0]-X_,DV[:,1]-y);zz=DV[yk_<.016,2].min() if (yk_<.016).any() else s.TB;s.par(sil(.0075,max(.012,zz-s.TB+.014),(X_,y,(zz+.002+s.TB-.0095)/2),mat,6,r2=.0055,rot=(180,0,0)),('Left' if sx>0 else 'Right')+('ToeBase' if ty<.3 else 'Foot'))
    def par(s,o,kemik=None): s.ekle(o,kemik);s.lo.append(o);s.hi.append(o);return o
    def ayk_boya(s,tur,g=(.02,.02,.022),tb=(.33,.34,.35),bagr=(.62,.62,.62),pur=.35,tabh=.017,cizgi=None):
        def f(P,N,q):
            c,h,r=q['c'],q['h'],q['r'];z=P[:,2];y=P[:,1]
            if tur!='bot' and tur!='duz': dil,bg,dl=bagcik(P,N,q,s.fx,-.055,-.150,n=6);c=kar(c,np.array(g)*1.7+.01,dil*.6);c=kar(c,np.array(bagr),bg);h=h+bg*.0016-dl*.001;r=np.where(bg>.5,.85,r)
            t=yum(s.TB+tabh,s.TB+tabh-.002,z);c=kar(c,np.array(tb),t*(np.abs(N[:,2])<.85));h=h-np.exp(-((z-s.TB-tabh-.006)/.001)**2)*.0008;r=np.where(t>.5,.75,r)
            if tur=='bot': h=h+t*(np.sin(y*2*PI/.012)>0)*.002*(np.abs(N[:,2])<.8)
            bn=np.exp(-((y-(s.ayy[0]+.075)-.18*np.abs(np.abs(P[:,0])-s.fx)*2)/.0012)**2)*(z>s.TB+tabh)*(N[:,2]>.0);h=h-bn*.0009
            if cizgi is not None: k=yum(.004,.003,np.abs((z-s.TB-.045)-(y+.02)*.35))*(np.abs(N[:,0])>.45)*(y<.05)*(y>-.075);c=kar(c,np.array(cizgi),k)
            return dict(c=c,h=h,r=r)
        return f
    def yakacik(s,l,mat,dik=.022,kat=.040,ac=.010,uc=.018,on=0,n=30,ycl=0.,kal=.0025):
        """boyun ağzından düzgün aralıklı yaka: dik + dışa katlanan. on: önde açıklık yarı genişliği"""
        o=s.alt_[-1];bm=bmesh.new();bm.from_mesh(o.data);yb=s.boyun[1];E=[e for e in bm.edges if e.is_boundary and all(abs(v.co.x)<.13 and v.co.z>yb-.09 for v in e.verts)];ad={}
        for e in E:
            a_,b_=e.verts;ad.setdefault(a_,[]).append(b_);ad.setdefault(b_,[]).append(a_)
        if not E: bm.free();print('yaka ağzı yok');return
        P=np.array([v.co for v in ad]);bm.free();c=P.mean(0);an=np.arctan2(P[:,0]-c[0],-(P[:,1]-c[1]));i=np.argsort(an);an=an[i];P=P[i]
        ho=math.asin(min(.9,on/.06)) if on else 0;A_=np.linspace(ho,2*PI-ho,n+(1 if on else 0))[:None if on else None];A_=A_ if on else np.arange(n)/n*2*PI
        X=np.r_[an-2*PI,an,an+2*PI];r=np.hypot(P[:,0]-c[0],P[:,1]-c[1]);g=np.ones(5)/5;f=lambda v:np.interp(((A_+PI)%(2*PI))-PI,X,np.convolve(np.r_[v,v,v],g,'same'));R=f(r);Z=f(P[:,2]);d=np.stack([np.sin(A_),-np.cos(A_)],1);o_=np.clip(np.cos(A_),0,1)
        def h(dr,dz): return np.c_[c[0]+d[:,0]*(R+dr),c[1]+d[:,1]*(R+dr),Z+dz]
        dk=dik*(1-.4*o_);k=kat+uc*o_**3;L=[h(-.001,-.012),h(.0015,0),h(.0005,dk*.6),h(.001,dk)]
        if kat: L+=[h(.0045,dk+.0025),h(ac*.75+.003,dk-.004),h(ac+.006,dk-k*.5),h(ac+.010+.004*o_,dk-k)]
        q=yuzey(np.array(L),mat,kal,kapaliv=not on,aci=80,orta=True);q.data.polygons.foreach_set('use_smooth',[True]*len(q.data.polygons));s.par(q);return q
    def uzunetek(s,ad,mat,boy=.62,acil=.10,bel=.10,hedef=2600,bol=.012,kare=40,sert=10,bukul=.04,katman=0):
        """belden aşağı etek"""
        hip=s.hip;f=lambda V:np.where(s.gv,np.minimum(hip+bel-V[:,1],V[:,1]-(hip-.02)),-9.);o=kabuk(s,ad,mat,f,lambda V:bol+katman+0*V[:,0],10);s.disbukey(o);etek(o,None,boy,18,acil,(0,0),lambda p:p[1]<hip+.045)
        benzet(o,[s.carp]+s.alt_,tut=yum(hip+bel-.05,hip+bel-.01,ks(o)[:,1]),kare=kare,bol=BOL-1 if BOL>1 else 0,sert=sert,bukul=bukul);v=s.V0[:13380];s.gizle|=(f(v)>.015)|(s.gv&(v[:,1]<hip)&(v[:,1]>hip-boy+.10));return s.etekagirlik(s._son(o,hedef,.003,.013))
    def onluk(s,ad,mat,en=.135,ust_=None,boy=.40,hedef=1300,katman=.012,kare=36,gogus=.085):
        """önlük: göğüs parçası + bel altı panel (yalnız ön)"""
        hip=s.hip;tp=s.omuz[1]-.085 if ust_ is None else ust_;v0=s.V0[:13380]
        def f(V):
            w=np.interp(V[:,1],[hip+.02,hip+.12,tp-.02],[en+.05,en+.02,gogus]);return np.where(s.gv&(V[:,2]>.01),np.minimum(np.minimum(tp-V[:,1],V[:,1]-(hip-.02)),w-np.abs(V[:,0])),-9.)
        o=kabuk(s,ad,mat,f,lambda V:.016+katman+0*V[:,0],14);etek(o,None,boy,12,.03,(0,0),lambda p:p[1]<hip+.03,yatay=True);v=ks(o);t=np.maximum(yum(tp-.03,tp-.005,v[:,1])*yum(gogus-.03,gogus-.01,np.abs(v[:,0])),yum(.035,.012,np.abs(v[:,1]-hip-.075))*yum(en-.02,en+.005,np.abs(v[:,0])))
        benzet(o,[s.carp]+s.alt_,tut=t,kare=kare,bol=BOL,sert=14,bukul=.08);return s.etekagirlik(s._son(o,hedef,.003,.010))
    def kemer(s,mat,toka,z=.055,gen=.034,obj=None,pay=.004,tokaboy=(.046,.008,.038)):
        _o=list(obj or s.hi);T=agac(_o+[l for h_,l in zip(s.hi,s.lo) if h_ in _o]);c=(0,-s.E['Hips'][2],s.hip+z);P,N=halka(T,c,(0,0,1),pay,28,ic=False,R=.5);R_=[np.linalg.norm((halka(T,(0,c[1],c[2]+dz),(0,0,1),pay,28,ic=False,R=.5)[0]-c)[:,:2],axis=1) for dz in(-gen*.45,0,gen*.45)];R_=np.max(R_,0);R_=np.maximum(R_,(np.roll(R_,1)+np.roll(R_,-1))/2);P=np.array([[c[0]+n_[0]*r_,c[1]+n_[1]*r_,c[2]] for n_,r_ in zip(N,R_)]);k=boru(P,1,mat,profil=[(-gen/2,-.001),(gen/2,-.001),(gen/2,.0035),(-gen/2,.0035)],yukari=N,kapali=True,aci=50);s.par(k,'Hips');i=np.argmin(P[:,1]);b=birles([kut(tokaboy,(0,P[i,1]-.004,c[2]),toka,.002),kut((tokaboy[0]*.62,.003,tokaboy[2]*.55),(0,P[i,1]-.0085,c[2]),mat,0)]);s.par(b,'Hips');s.kemP=(P,N);return k
    def disari(s,P,pay=.004,T=None):
        """kayış noktalarını yüzeyin dışına al"""
        T=T or s.GA;o=[]
        for p in P:
            h=T.find_nearest(Vc(p));d=(Vc(p)-h[0]).dot(h[1]);o.append(np.array(p) if d>pay else np.array(h[0]+h[1]*pay))
        return np.array(o)
    def saat(s,mk='lastik',mm='metal',mc='cam_s'):
        el=s.E['LeftHand'];on_=s.E['LeftForeArm'];d=(el-on_)/np.linalg.norm(el-on_);c=bl(el-d*.030);dd=bl(d);P,N=halka(s.GA,c,dd,.001,16,yuk=(.6,0,.8));s.par(serit(P,N,.020,.003,mk),'LeftForeArm')
        sa=birles([sil(.0205,.009,(0,0,.0045),mm,16,pah=.0015),sil(.0175,.002,(0,0,.0095),mc,14),sil(.003,.005,(.0225,0,.0045),mm,6,'x')]);sa.data.transform(Mt(np.c_[np.r_[np.stack([np.cross(dd,N[0]),dd,N[0]],1),[[0,0,0]]],[*(P[0]+N[0]*.002),1]]));s.par(sa,'LeftForeArm')
    def kopuk(s,L):
        """gözden uzağa düşmüş kaş/kirpik parçalarını at"""
        g=s.goz()
        for o in L:
            if o.name.startswith('sac'): continue
            bm=bmesh.new();bm.from_mesh(o.data);v=[x for x in bm.verts if (Vc((abs(x.co.x),x.co.y,x.co.z))-Vc((g[0],g[1],g[2]))).length>.075]
            if v: print('  kopuk parça atıldı',o.name,len(v));bmesh.ops.delete(bm,geom=v,context='VERTS');bm.to_mesh(o.data)
            bm.free()
    def bas(s):
        """kafa ölçüleri: merkez, genişlik, derinlik, tepe, kaş yüksekliği (blender)"""
        V=s.V0;h=s.W[:13380,mh.SIRA.index('Head')]>.8;G=bl(V[:13380][h]);tp=G[:,2].max();ky=s.goz()[2]+.030;q=G[(np.abs(G[:,2]-ky-.02)<.012)&(np.abs(G[:,0])<.11)];return dict(tp=tp,kas=ky,cy=(q[:,1].min()+q[:,1].max())/2,ry=(q[:,1].max()-q[:,1].min())/2,rx=np.abs(q[:,0]).max())
    def goz(s):
        if not hasattr(s,'_gz'): m,A,V=mh.giydir(s.P0,'eyes_low-poly');V=s.m(s.poz(V,np.eye(len(mh.SIRA))[np.full(len(V),mh.SIRA.index('Head'))]));b=bl(V);s._gz=np.array([np.abs(b[:,0]).mean(),b[:,1].min(),b[:,2].mean()])
        return s._gz
    def bitir_kisi(s,ten,sinir,klasor='saha',tenhedef=9000,cage=.012,sac=None,sacrenk=(.045,.034,.026),kas='eyebrow010',kasrenk=(.03,.022,.016),goz='brown',sakal=None,ek=None,atlas=2048,ekyakin=(),gor=((25,4),(205,6)),tenrenk=None,yuzyakin=True,kasc=1.,kirp='eyelashes01',tn=1.,koru=.75,sachedef=2600,ayri=(),pur=.52):
        if s.cins=='male' and kas=='eyebrow010': kas={'saha_hakem':'eyebrow012','saha_yardimci':'eyebrow008','saha_direktor':'eyebrow009','saha_kameraman':'eyebrow012','saha_guvenlik':'eyebrow003','saha_fotografci':'eyebrow004','saha_toplayici':'eyebrow001','polis_erkek':'eyebrow008','saglikci':'eyebrow004','itfaiyeci':'eyebrow012','yasli_adam':'eyebrow009','is_adami':'eyebrow008','isci':'eyebrow012','esnaf':'eyebrow009','turist':'eyebrow001','kurye':'eyebrow004','plaj_erkek':'eyebrow008'}.get(s.ad,'eyebrow010')
        s.altsil();s.sil[:13380]|=s.gizle;ay=[o for o in s.lo if o.name.split('.')[0] in ayri];pis=[o for o in s.lo if o not in ay]
        pisir(s.ad,'kiyafet',pis,atlas,0,hi=s.hi,cage=cage,cift=True)
        YZ=yuz_atlas(s,sac,sacrenk,kasrenk=kasrenk,kas=kas,goz=goz,kasc=kasc,kir=kirp);[azalt(o,sachedef) for o in YZ if o.name.startswith('sac')];s.kopuk(YZ);te=s.ten();azalt(te,tenhedef,koru=np.where(ks(te)[:,1]>s.boyun[1]+.04,koru,0));te.data.materials[0]=tenmat(s,ten,tenrenk,sakal,ek,pur=pur,tn=tn)
        gy=birles(pis,'kiyafet');yz=birles(YZ,'sac_goz');s.parca=[te,yz,gy]+ay
        for o in s.alt_+[s.carp]:
            try: bpy.data.objects.remove(o)
            except Exception: pass
        return yaz(s,sinir,klasor,ekyakin=ekyakin,gor=gor,yuzyakin=yuzyakin)
def cizgi(h,x,g=.0013,d=.0012,m=1.): return h-np.exp(-(x/g)**2)*d*m
def kutucuk(u,v,a,b,r=.006): 
    """yuvarlak köşeli kutunun işaretli uzaklığı (<0 içeride)"""
    x=np.abs(u)-a+r;y=np.abs(v)-b+r;return np.hypot(np.maximum(x,0),np.maximum(y,0))+np.minimum(np.maximum(x,y),0)-r
def cep(q,u,v,a,b,on,kapak=0,dg=None):
    c,h=q['c'],q['h'];d=kutucuk(u,v,a,b);h=h+on*(yum(.001,-.001,d)*.0020-np.exp(-((d+.004)/.0011)**2)*.0010)
    if kapak: k=kutucuk(u,v-b+kapak/2-.004,a+.002,kapak/2);h=h+on*(yum(.001,-.001,k)*.0024-np.exp(-((k+.004)/.0011)**2)*.0010)
    if dg is not None: g=np.hypot(u,v-b+kapak*.62);w=on*yum(.0062,.0052,g);h=h+w*.0014;c=kar(c,np.array(dg),w)
    q['c'],q['h']=c,h;return q
def dug_sira(q,x,z,zs,on,renk,r=.0058):
    for zb in zs: g=np.hypot(x,z-zb);w=on*yum(r,r-.001,g);q['h']=q['h']+w*.0014-on*yum(.0016,.001,g)*.0012;q['c']=kar(q['c'],np.array(renk),w)
    return q
def fermuar(q,x,on,z,g=.0045,renk=(.3,.3,.31)):
    w=on*yum(g,g-.0008,np.abs(x));q['c']=kar(q['c'],np.array(renk)*(.6+.4*(np.sin(z*2*PI/.0032)>0))[:,None],w);q['h']=q['h']+w*(np.sin(z*2*PI/.0032)*.0004)-on*np.exp(-((np.abs(x)-g-.001)/.0010)**2)*.001;return q
def reflektor(q,m,renk=(.72,.74,.75)):
    """m: 0..1 maske"""
    q['c']=kar(q['c'],np.array(renk),m);q['r']=q['r']*(1-m)+.35*m;return q
