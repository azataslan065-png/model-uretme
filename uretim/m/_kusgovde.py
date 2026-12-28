from kus import *
from arac import _sil,_bom
def kur(ad,o,govde,fnler,klipler,sinir=10000,nlo=2600,h=(.0040,.0026),kare=((62,14),),yakin=()):
    """ortak kuruluş: SDF gövde + tüyler + pişirme + hareketler"""
    K=Kus(o);I=K.I;Y=Yogur();govde(Y,o);lo_,hi_=A(*o['kutu'][0]),A(*o['kutu'][1])
    tf=lambda P:(gur(P,o['ptf'],3,4)-.5)*o['ptu']*np.where(P[:,2]<o['bz'],.05,1)*np.where(P[:,1]<o['gy'],.05,1)
    hh=h[0] if ur.T_ else h[1];v,f=Y.ag(lo_,hi_,hh,tf);hi=mesh(v,f,'hi');v0,f0=Y.ag(lo_,hi_,h[0]*1.02);dn=mesh(v0,f0,'on');lo=azalt(dn,nlo);_sil(dn);lo.name='govde'
    L=K.tuyler();VV=[];FF=[];B=[];U=[];n=0;TB=[]
    for i,(V,F,b,tr,u,m) in enumerate(L):
        if m<0: F=[q[::-1] for q in F]
        VV.append(V);FF+=[tuple(x+n for x in q) for q in F];B+=[b]*len(V);n+=len(V);TB.append((len(F),i))
    VV=np.concatenate(VV);ty=mesh(VV,np.array(FF),'tuyler');M('t_','kumas',(.5,.5,.5));
    # tüy atlası: her tür tüy bir şerit; doku ayrı çizilir (sap + dikenler)
    S=1024 if ur.T_ else 2048;tip=['pri','sec','ter','ort','alt','kuy'];cols=8;im=np.zeros((S,S,3),np.float32);H_=np.zeros((S,S),np.float32);AL=[];w=S//cols;hgt=S//4
    keys=[];uvm={}
    for (V,F,b,tr,u,m) in L:
        k=(tr,int(round((u if tr!='kuy' else abs(u))*(9 if tr=='pri' else 3))))
        if k not in uvm: uvm[k]=len(uvm)
    assert len(uvm)<=cols*4,len(uvm)
    yy,xx=np.mgrid[0:hgt,0:w].astype(np.float32);a=(yy+.5)/hgt;c=(xx+.5)/w;rg=np.random.default_rng(5)
    for (tr,ui),ix_ in uvm.items():
        u=ui/(9 if tr=='pri' else 3);sp=.30 if tr=='pri' else .36 if tr=='sec' else .5
        # c: 0 dış kenar..1 iç kenar, sap c=sp ; barb yönü eğik
        d=c-sp;br=(a*hgt*.9-np.abs(d)*w*1.1);nz=np.sin(br*.95+rg.random()*6)*.5+.5;gr=gur(np.stack([np.float32(br)*.05,np.sign(d)*1.7+0*a,0*a+ix_],-1).reshape(-1,3),1.,3,4).reshape(hgt,w);col=o['renk'](tr,u,a,c,d,gr);sf=np.exp(-(d/(.020*(1.15-a)))**2);col=col*(.84+.20*nz*.6+.22*(gr-.5))[...,None];col=col*(1-sf[...,None]*.75)+np.array(o.get('sap',(.35,.33,.30)))*sf[...,None]*.75
        r,cc=divmod(ix_,cols);im[r*hgt:(r+1)*hgt,cc*w:(cc+1)*w]=col;H_[r*hgt:(r+1)*hgt,cc*w:(cc+1)*w]=nz*.25+sf*1.6+gr*.6
    gx=cv2.Sobel(H_,cv2.CV_32F,1,0)*.35;gy=cv2.Sobel(H_,cv2.CV_32F,0,1)*.35;N=np.stack([-gx,gy,np.ones_like(gx)*1.6],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    y=ur.CIK+ad+'_tuy';w8=lambda q:(np.clip(q,0,1)*255+.5).astype(np.uint8)[...,::-1];cv2.imwrite(y+'_renk.jpg',w8(ur.srgb(np.clip(im,0,1))),[1,93]);cv2.imwrite(y+'_normal.jpg',w8(N*.5+.5),[1,93]);cv2.imwrite(y+'_orm.jpg',w8(np.stack([np.ones((S,S)),np.full((S,S),.68),np.zeros((S,S))],-1)),[1,92]);mt=sonmat('tuy',y+'_renk.jpg',y+'_orm.jpg',y+'_normal.jpg',cift=True)
    uv=np.zeros((len(VV),2));n=0
    for (V,F,b,tr,u,m) in L:
        r,cc=divmod(uvm[(tr,int(round((u if tr!='kuy' else abs(u))*(9 if tr=='pri' else 3))))],cols);k=len(V)//3
        for i in range(k):
            for j in range(3): uv[n+i*3+j]=((cc+(.03+.94*(j/2 if tr not in('pri','sec') else [0,.32,1][j])))/cols,1-(r+.02+.96*i/(k-1))/4)
        n+=len(V)
    ty.data.uv_layers.new(name='UVMap');vi=np.zeros(len(ty.data.loops),int);ty.data.loops.foreach_get('vertex_index',vi);ty.data.uv_layers[0].data.foreach_set('uv',uv[vi].astype(np.float32).ravel());ty.data.materials.append(mt)
    ek=o['ek']() ;_bom(lo,o['mat']);pisir(ad,'govde',[lo],2048,0,hi=[hi],cage=.006,pay=.003);pisir(ad,'ek',ek,1024,0,pay=.008);_sil(hi)
    KA=I.ad;ekm=o['ekkemik']
    def Wf(ob_,V):
        W=np.zeros((len(V),len(KA)))
        if ob_.name=='tuyler':
            from scipy.spatial import cKDTree
            ix=cKDTree(VV).query(V)[1];W[np.arange(len(V)),[I.ix[B[i]] for i in ix]]=1;return W
        if ob_.name in ekm:
            q=ekm[ob_.name]
            if callable(q): return q(V,W,I)
            W[:,I.ix[q]]=1;return W
        return Y.agirlik(V,KA,o['tau'])
    ob=[lo,ty]+ek;kl=klipler(K);v_=np.concatenate([yuzeyden_v(q) for q in ob]);w_=np.concatenate([(lambda w:w/w.sum(1,keepdims=True))(Wf(q,yuzeyden_v(q))) for q in ob])
    for a,(D,H) in kl.items(): z=[bicim(I,v_,w_,D,H,f)[:,2].min()*100 for f in range(0,len(D),2)];print(f'   {a}: {len(D)/30:.2f} sn en alt {min(z):.1f}..{max(z):.1f} cm')
    yaz(f'/root/fab/cikti/yalikent/{ad}.glb',ob,I,Wf,kl);print(f'{ad}:',sum(ucgen([q]) for q in ob),f'üçgen / {sinir}')
    kareler(ad,ob,I,Wf,kl,f'/root/fab/tmp/h_{ad}.jpg',kare,6,300);bitir(ad,'_t',sinir,disa=False,yakin=yakin)
