#!/bin/bash
cd /root/tri; node derle.mjs; timeout 560 node eyle.mjs "$@" 2>&1 | grep -v "404\|useProgram" | head -20; python3 -c "
import cv2,numpy as np
c,n,k=open('w/e_n').read().split();n=int(n);k=int(k);L=[cv2.imread(f'w/e_{i}.jpg') for i in range(n)];cv2.imwrite(c,np.vstack([np.hstack(L[i:i+k]) for i in range(0,n,k)]),[1,86])"; date +%s%3N
