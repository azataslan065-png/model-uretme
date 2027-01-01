#!/bin/bash
# oy.sh bölüm iş.json çıktı.jpg sütun : derle, oyna, levha yap
cd /root/tri; node derle.mjs; timeout ${5:-560} node oyna.mjs $1 $2 > w/oyna.log 2>&1; grep -v 404 w/oyna.log | cut -c1-330 | head -25; python3 - "$2" "$3" "${4:-2}" <<'P'
import json,sys,cv2,numpy as np,os
j=json.load(open(sys.argv[1]));L=[cv2.imread(k['foto']) for k in j['adim'] if k.get('foto') and os.path.exists(k['foto'])];c=int(sys.argv[3])
while len(L)%c: L.append(np.zeros_like(L[0]))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)]),[1,86])
P
date +%s%3N
