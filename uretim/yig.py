import cv2,numpy as np,sys
R=[]
for a in sys.argv[2:]:
    i=cv2.imread('/root/fab/cikti/onizleme/'+a+'.jpg');i=cv2.resize(i,(i.shape[1]*448//i.shape[0],448),interpolation=3)[:,:1344];R.append(cv2.copyMakeBorder(i,0,6,0,1344-i.shape[1],cv2.BORDER_CONSTANT))
cv2.imwrite(sys.argv[1],np.vstack(R))
