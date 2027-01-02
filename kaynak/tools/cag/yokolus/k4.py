from cek import *
from scipy.ndimage import map_coordinates as mc,gaussian_filter as gf,distance_transform_edt as dte
# Eski dünya küreleri: PaleoDEM (Scotese ve Wright 2018, CC BY 4.0) yükseklik verisinden. 1 birim = 1000 km
def dunya(no,ad,W=4096):
    W=W//2 if HIZ else W;H=W//2;z0=np.load(f'/root/tri/yo/dem/{no}.npy');lo=(np.arange(W)+.5)/W*2*PI-PI;la=PI/2-(np.arange(H)+.5)/H*PI;LO,LA=np.meshgrid(lo,la);P=np.stack([np.cos(LA)*np.cos(LO),np.sin(LA),-np.cos(LA)*np.sin(LO)],-1).reshape(-1,3);g=lambda f,o=4,s=0,k=.5,rid=False:gur(P,f,o,s,k,rid).reshape(H,W).astype(np.float32)
    # kıyıyı doğal kıran bükme + ayrıntı
    dx=(g(9,5,1,.58)*.9+g(40,3,2)*.25)/np.maximum(np.cos(LA),.15);dy=g(9,5,3,.58)*.9+g(40,3,4)*.25;X=(LO/PI*180+180+dx)%360;Y=(90-LA/PI*180+dy).clip(0,180);zz=np.hstack([z0[:,:360],z0[:,:360],z0[:,:361]]);zz[0]=zz[0].mean();zz[-1]=zz[-1].mean();z=mc(zz,[Y,X+360],order=3,mode='nearest').astype(np.float32);zy=mc(gf(zz,[.9,.9]),[Y,X+360],order=3,mode='nearest').astype(np.float32);z=.55*z+.45*zy
    lat=LA/PI*180
    if no=='16':   # geç Maastrihtiyen: çekilmekte olan Batı İç Denizi'nin iki kolu (PaleoDEM'de neredeyse kapanmış)
        lo_=LO/PI*180
        def kol(Q,gen):
            Q=np.array(Q,float);d=np.full(z.shape,99.,np.float32)
            for (a,b),(c,e) in zip(Q[:-1],Q[1:]):
                k=math.cos(math.radians((b+e)/2));ux,uy=(c-a)*k,e-b;t=np.clip((((lo_-a)*k)*ux+(lat-b)*uy)/(ux*ux+uy*uy),0,1);d=np.minimum(d,np.hypot((lo_-a)*k-t*ux,lat-b-t*uy))
            return yum(gen,gen*.35,d+g(16,4,9)*1.6)
        m=np.maximum(kol([(-62.5,47),(-66,51),(-70,54),(-74,57)],2.7),kol([(-79,61.5),(-83,66),(-86,71),(-84,77)],2.5));z=np.where(m>0,z*(1-m)+(-55)*m,z) if not os.environ.get('KOLSUZ') else z
    kara=z>0;da=np.clip(z/2600,0,1);r1=g(26,6,5,.55,True);r2=g(70,4,6,.55,True);z=z+np.where(kara,(r1*900+r2*380)*da**.8+g(60,4,7)*60*(z>30)+r1*90*(z>60),g(14,5,8)*160*yum(-150,-1500,z))
    # iklim: dönenceler kurak, ekvator ve orta enlem yeşil; denizden uzaklık kurutur
    u=np.hstack([kara]*3);d=dte(u[::4,::4])[:,W//4:W//2]*4*(40000/W);d=cv2.resize(d.astype(np.float32),(W,H))*np.maximum(np.cos(LA),.2);a=np.abs(lat+g(3,4,10)*7);kur=np.exp(-((a-24)/11)**2);ic=yum(300,2300,d+g(8,4,11)*500)
    n1=g(11,5,12);n2=g(48,4,13);
    def renkler(k): return {k_:lin(v) for k_,v in k.items()}
    if no=='43': C=renkler(dict(col='#a5623a',col2='#c08a58',boz='#8f7a48',yes='#4d5f2c',koyu='#33451f',kaya='#7a5b46',kut='#66684a'));K=np.clip(kur*.95+ic*.85-.10+n1*.35,0,1)
    elif no=='32': C=renkler(dict(col='#b58a58',col2='#c9a878',boz='#94864f',yes='#4a6329',koyu='#2c451d',kaya='#7b6a58',kut='#5d6a43'));K=np.clip(kur*.80+ic*.38-.14+n1*.38,0,1)
    else: C=renkler(dict(col='#b3935f',col2='#c9b080',boz='#8d8a50',yes='#43622a',koyu='#26421c',kaya='#786a5b',kut='#4f6338'));K=np.clip(kur*.62+ic*.34-.16+n1*.36,0,1)
    e=lambda a:a[...,None];c=C['koyu']*e(1-yum(.05,.30,K))+C['yes']*e(yum(.05,.30,K));c=c*e(1-yum(.28,.50,K))+C['boz']*e(yum(.28,.50,K));co=C['col']*e(1-yum(-.2,.4,n1))+C['col2']*e(yum(-.2,.4,n1));c=c*e(1-yum(.48,.72,K))+co*e(yum(.48,.72,K));ku=yum(62,76,a);c=c*e(1-ku*.55)+C['kut']*e(ku*.55)
    dag=yum(900,2400,z);c=c*e(1-dag*.75)+C['kaya']*e(dag*.75);kar_=yum(3000,3900,z+np.maximum(a-35,0)*22);c=c*e(1-kar_*.8)+.72*e(kar_*.8);c=c*e(1+.30*n2+.22*n1)
    # deniz: derin lacivert, sığ turkuaz
    sg=yum(-900,-20,z+g(20,4,14)*110);dn=lin('#06182f')*e(1-yum(-4800,-2200,z))+lin('#0b2a4a')*e(yum(-4800,-2200,z));dn=dn*e(1-yum(-2400,-500,z))+lin('#12527a')*e(yum(-2400,-500,z));sic=yum(62,35,np.abs(lat));tk=lin('#2f6f80')*e(1-sic)+lin('#2f9aa0')*e(sic);dn=dn*e(1-sg*.92)+tk*e(sg*.92);ky=yum(-45,0,z)*sic;dn=dn*e(1-ky*.45)+lin('#8cc7b4')*e(ky*.45);k_=yum(-12,12,z);c=dn*e(1-k_)+c*e(k_)
    if no=='43':   # henüz açılmamış ince yarık vadileri: gelecekteki Orta Atlantik boyunca
        pass
    # kabartma → normal
    s=40./(40000/W*1000)*1.;zh=np.where(z>0,z,z*.10)/1000.;px=40030/W;gx=(np.roll(zh,-1,1)-np.roll(zh,1,1))/(2*px*np.maximum(np.cos(LA),.12));gy=(np.roll(zh,-1,0)-np.roll(zh,1,0))/(2*px);gy[0]=gy[-1]=0;k=7.5;nn=np.stack([-gx*k,gy*k,np.ones_like(gx)],-1);nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
    pu=np.where(z>0,.92,.30+.10*sg);orm=np.stack([np.ones_like(z),pu,0*z],-1)
    nu,nv=160,80;U,V=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));lo2=U*2*PI-PI;la2=PI/2-V*PI;S=np.stack([np.cos(la2)*np.cos(lo2),np.sin(la2),-np.cos(la2)*np.sin(lo2)],-1).reshape(-1,3);I=np.arange((nu+1)*(nv+1)).reshape(nv+1,nu+1);p,q,r,t=I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel();F=np.concatenate([np.stack([p,r,q],1),np.stack([q,r,t],1)]);F=F[np.linalg.norm(np.cross(S[F[:,1]]-S[F[:,0]],S[F[:,2]]-S[F[:,0]]),axis=1)>1e-9];uv=np.stack([U.ravel(),V.ravel()],1);h=lambda x:cv2.resize(x.astype(np.float32),(W//2,H//2),interpolation=cv2.INTER_AREA)
    D=dict(v=S*6.371,f=F,uv=uv,n=S,c=srgb(c).astype(np.float32),n_=(nn*.5+.5).astype(np.float32),orm=h(orm),ad='Dunya')
    # bulut kabuğu (ayrı nesne): kuşaklar, orta enlem siklonları
    Q=P.copy();R=np.random.default_rng(int(no))
    for i in range(34):
        la_=R.choice([-1,1])*R.uniform(32,63);lo_=R.uniform(-PI,PI);m=A(math.cos(math.radians(la_))*math.cos(lo_),math.sin(math.radians(la_)),-math.cos(math.radians(la_))*math.sin(lo_));d=np.arccos(np.clip(P@m,-1,1));ro=R.uniform(.10,.24);w=np.exp(-(d/ro)**2)*R.uniform(2.2,4.2)*(-1 if la_<0 else 1);cw,sw=np.cos(w)[:,None],np.sin(w)[:,None];Q=Q*cw+np.cross(m,Q)*sw+m*(Q@m)[:,None]*(1-cw)
    Q=Q+.06*np.stack([gur(P,5,4,70+i) for i in range(3)],1);b=gur(Q*[1,1.7,1],3.1,7,73+int(no),.58).reshape(H,W);b2=gur(Q*[1,1.5,1],13,5,174+int(no),.6).reshape(H,W);ba=.30*np.exp(-((lat-4*g(2,2,75))/8)**2)+.24*np.exp(-((np.abs(lat)-52)/15)**2)-.26*np.exp(-((np.abs(lat)-24)/9)**2);yo=b+.32*b2+ba;al=yum(.08,.62,yo)*(.62+.38*yum(.2,.9,yo))*.93;al=al*(1-.55*yum(.15,.5,kur*ic*kara))
    bu=np.ones((H//2,W//2,3),np.float32)*.97;ab=h(al);gy2,gx2=np.gradient(gf(ab,1.2));nb=np.stack([-gx2*3.5,gy2*3.5,np.ones_like(ab)],-1);nb/=np.linalg.norm(nb,axis=-1,keepdims=True)
    B=dict(v=S*6.371*1.006,f=F,uv=uv,n=S,c=bu,a=ab,karis=True,n_=(nb*.5+.5).astype(np.float32),orm=np.stack([np.ones_like(ab),.95*np.ones_like(ab),0*ab],-1).astype(np.float32),ad='Bulutlar')
    glb(CIK+ad+'.glb',[D,B],dict(olcek='1 birim = 1000 km',kaynak='PaleoDEM: Scotese, C.R., Wright, N. (2018), CC BY 4.0',bulut='ayrı nesne; gizlenebilir ve ayrı döndürülebilir'))
if __name__=='__main__':
    for h in sys.argv[1:]: dunya(*dict(k=('16','dunya_kretase'),j=('32','dunya_jura'),t=('43','dunya_triyas'))[h])
