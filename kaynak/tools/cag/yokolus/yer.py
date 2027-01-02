import numpy as np,math
from numba import njit
@njit(cache=True)
def asin(h,sert,n,seed,cap=3.):
    """damla aşınması"""
    np.random.seed(seed);S=h.shape[0]
    for d in range(n):
        x=np.random.random()*(S-3)+1;y=np.random.random()*(S-3)+1;dx=dy=0.;v=1.;w=1.;s=0.
        for k in range(70):
            i=int(y);j=int(x);u=x-j;t=y-i;a=h[i,j];b=h[i,j+1];c=h[i+1,j];e=h[i+1,j+1];gx=(b-a)*(1-t)+(e-c)*t;gy=(c-a)*(1-u)+(e-b)*u;H=a*(1-u)*(1-t)+b*u*(1-t)+c*(1-u)*t+e*u*t
            dx=dx*.25-gx*.75;dy=dy*.25-gy*.75;l=math.sqrt(dx*dx+dy*dy)
            if l<1e-5: break
            dx/=l;dy/=l;X=x+dx;Y=y+dy
            if X<1 or Y<1 or X>=S-2 or Y>=S-2: break
            i2=int(Y);j2=int(X);u2=X-j2;t2=Y-i2;H2=h[i2,j2]*(1-u2)*(1-t2)+h[i2,j2+1]*u2*(1-t2)+h[i2+1,j2]*(1-u2)*t2+h[i2+1,j2+1]*u2*t2;dh=H2-H;kap=max(-dh,.006)*v*w*cap
            if s>kap or dh>0:
                q=min(dh,s) if dh>0 else (s-kap)*.28
                s-=q;h[i,j]+=q*(1-u)*(1-t);h[i,j+1]+=q*u*(1-t);h[i+1,j]+=q*(1-u)*t;h[i+1,j+1]+=q*u*t
            else:
                q=min((kap-s)*.28*sert[i,j],-dh);s+=q
                for a_ in range(-1,3):
                    for b_ in range(-1,3):
                        r=math.sqrt((a_-t)**2+(b_-u)**2);z=max(0.,2.-r)
                        h[i+a_,j+b_]-=q*z/7.2
            v=math.sqrt(max(0.,v*v-dh*4.));w*=.985;x=X;y=Y
@njit(cache=True)
def kay(h,esik,n):
    """yamaç döküntüsü: esikten dik yerler yumuşar"""
    S=h.shape[0]
    for _ in range(n):
        for i in range(1,S-1):
            for j in range(1,S-1):
                for a,b in((0,1),(1,0),(0,-1),(-1,0)):
                    d=h[i,j]-h[i+a,j+b]-esik[i,j]
                    if d>0: h[i,j]-=d*.22;h[i+a,j+b]+=d*.22
