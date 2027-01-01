#!/bin/bash
# sal.sh sütun ad hareketler çıktı W H yaw zoom ölçek
cd /root/tri; c=$1; shift; node derle.mjs; timeout 560 node sal.mjs "$@" 2>&1 | grep -v "404\|useProgram" | head; python3 -c "
import cv2,numpy as np
o,n=open('w/s_n').read().split();n=int(n);k=$c;L=[cv2.imread(f'w/s_{i}.jpg') for i in range(n)]
while len(L)%k: L.append(np.zeros_like(L[0]))
cv2.imwrite(o,np.vstack([np.hstack(L[i:i+k]) for i in range(0,len(L),k)]),[1,86])"; date +%s%3N
