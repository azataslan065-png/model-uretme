#!/bin/bash
cd /root/tri; node derle.mjs 2>&1 | grep -v ana.js | head; node yur.mjs "$@" 2>&1 | grep -v "404\|useProgram" | head -20; python3 -c "
import cv2,numpy as np
c,n=open('w/y_n').read().split();n=int(n);L=[cv2.imread(f'w/y_{i}.jpg') for i in range(n)];cv2.imwrite(c,np.vstack([np.hstack(L[i:i+4]) for i in range(0,n,4)]))"
