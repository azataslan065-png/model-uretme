from hrk import *
I=isk();L=[]
P=dict(sifir={},flex60=dict(bl=(60,0,0)),flexN60=dict(bl=(-60,0,0)),yan40=dict(bl=(0,40,0)),yanN40=dict(bl=(0,-40,0)),bur80=dict(bl=(0,0,80)),burN80=dict(bl=(0,0,-80)),yum=dict(yl=1.))
for az in(35,-20):
    r=[]
    for a,c in P.items():
        K={'el':[(0,(.2,.05,.9))],'er':[(0,(.4,.85,.2))],**{k:[(0,v)] for k,v in c.items()}};an=An(a,1,K);G,h=an.poz(0);im=kare(G,h,az,10,230,260,np.array([.15,1.42,.3]),.9);cv2.putText(im,a,(5,16),0,.45,(0,0,0),1);r.append(im)
    L.append(np.hstack(r))
cv2.imwrite('/root/fab/t1.jpg',np.vstack(L))
