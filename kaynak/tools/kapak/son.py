import numpy as np,cv2,sys
W,H,g,c=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
a=np.fromfile(g,np.float32).reshape(H,W,3)
k=W/1440
b=np.minimum(a,6);bl=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA);y=sum(w*cv2.GaussianBlur(bl,(0,0),s*k/4) for s,w in[(8,.5),(30,.3),(110,.2)])
a=a*.93+cv2.resize(y,(W,H),interpolation=cv2.INTER_LINEAR)*.09
x=a*1.55;x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x=np.clip(x,0,1)
v=np.linspace(0,1,H)[:,None,None];x=x*(1-.0*v)
s=np.where(x<=.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-6),1/2.4)-.055)
r=np.random.default_rng(3);n=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),.7*max(k,.5));s=s+(n*.010)[...,None]
cv2.imwrite(c,(np.clip(s,0,1)*255+.5).astype(np.uint8)[...,::-1])
