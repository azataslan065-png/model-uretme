#!/bin/bash
# cek.sh iş.json levha.jpg sütun : derle, çek, birleştir
cd /root/tri; node derle.mjs 2>&1 | grep -v "ana.js" | head -20; node cek.mjs $1 2>&1 | grep -v "useProgram\|too many\|404" | cut -c1-260 | head -${4:-60}
python3 - "$1" "$2" "${3:-1}" <<'P'
import json,sys,cv2,numpy as np
j=json.load(open(sys.argv[1]));L=[cv2.imread(k['ad']) for k in j['kareler']];c=int(sys.argv[3])
while len(L)%c: L.append(np.zeros_like(L[0]))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)]),[1,86])
P
