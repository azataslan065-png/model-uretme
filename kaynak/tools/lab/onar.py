# uygulamadaki maskeOnar'ın (src/yerel3b.js) aynısı: içte kalan yarı saydam bölgeyi doldurur, soluk kopuk artığı siler
import numpy as np
from PIL import Image
from scipy import ndimage as N
S4=np.array([[0,1,0],[1,1,1],[0,1,0]])
def onar(im):
    n=256;k=n/max(im.size);W=max(8,round(im.width*k));H=max(8,round(im.height*k))
    A=np.asarray(im.resize((W,H),Image.BILINEAR))[...,3].astype(int);Y=np.full((H,W),-1);al=W*H*.0015
    if not((A>12)&(A<200)).any():return im
    L,c=N.label((A<205)&(A>14),S4)
    for i in range(1,c+1):
        m=L==i
        if m.sum()<=al:continue
        d=b=0
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            P=np.zeros((H+2,W+2),bool);P[1+dy:H+1+dy,1+dx:W+1+dx]=m;Q=np.zeros((H+2,W+2),int);Q[1:-1,1:-1]=A;M=np.zeros((H+2,W+2),bool);M[1:-1,1:-1]=m;P&=~M
            d+=(P&(Q>=205)).sum();b+=(P&(Q<205)).sum()
        if d>(d+b)*.62:Y[m]=255
    Z=N.binary_dilation(A>190,np.ones((5,5)));Y[(A>12)&~Z&(Y<0)]=0
    L,c=N.label(A>40,S4);B=sorted([((A[L==i]>100).sum(),A[L==i].mean(),i) for i in range(1,c+1)],reverse=True)
    for t,o,i in B[1:]:
        if t<B[0][0]*.03 or o<165 and t<B[0][0]*.3:Y[L==i]=0
    if(Y<0).all():return im
    a=np.asarray(im).copy();v=np.minimum(H-1,(np.arange(im.height)*k).astype(int));u=np.minimum(W-1,(np.arange(im.width)*k).astype(int));E=Y[v][:,u]
    q=a[...,3];q[(E==255)&(q>8)]=255;q[E==0]=0;return Image.fromarray(a)
