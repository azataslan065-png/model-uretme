import cv2,numpy as np,sys
R=[]
import os
sys.argv=[a for a in sys.argv if a.endswith('.jpg') or os.path.exists('/root/fab/cikti/onizleme/'+a+'.jpg') or a.endswith('.py')]
for a in sys.argv[2:]:
    i=cv2.imread('/root/fab/cikti/onizleme/'+a+'.jpg');h=i.shape[0];p=[i[:,j*h:(j+1)*h] for j in range(i.shape[1]//h)];p[0]=p[0][:,h//6:-h//6];p[1]=p[1][:,h//6:-h//6];i=np.hstack(p[:5]);i=cv2.resize(i,None,fx=430/h,fy=430/h,interpolation=3);R.append(i)
w=max(i.shape[1] for i in R);cv2.imwrite(sys.argv[1],np.vstack([cv2.copyMakeBorder(i,0,4,0,w-i.shape[1],cv2.BORDER_CONSTANT) for i in R]),[1,90])
