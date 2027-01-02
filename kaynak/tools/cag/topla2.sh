#!/bin/bash
# biten Jura türlerini paketler: uygulama GLB'si (c2), küçük resim, hareketli GLB, hazır listesi
cd /root/tri; J=$(python3 -c "import json;print(*json.load(open('jura_ad.json')))"); T=""; for k in $J; do [ -f w/v_$k.ok ] && T="$T $k"; done
Y=""; for k in $T; do [ -n "$1" -o -L yayin/veri/c2/$k.glb -o can/$k.glb -nt yayin/veri/c2/$k.glb ] && Y="$Y $k"; done; echo "yeni:$Y"; [ -n "$Y" ] && { for k in $Y; do [ -L yayin/veri/c2/$k.glb ] && unlink yayin/veri/c2/$k.glb; done; node paket.mjs $Y; } 2>&1 | grep -v "KB\|say\|prune" | head -5
python3 - $T <<'P'
import cv2,sys,json,os
D=set(json.load(open('/root/tri/el_jura.json')));h=json.load(open('/root/tri/yayin/veri/c/hazir.json'));H=set(h)
for k in sys.argv[1:]:
    if k not in D: continue
    a=cv2.imread(f'/root/tri/w/can_{k}.jpg')
    if a is not None: cv2.imwrite(f'/root/tri/yayin/veri/c/{k}.webp',cv2.resize(a[40:396,0:760],(320,150),interpolation=3),[cv2.IMWRITE_WEBP_QUALITY,82]);H.add(k)
json.dump(sorted(H),open('/root/tri/yayin/veri/c/hazir.json','w'));print(len(H),'hazır')
P
node derle.mjs; [ "$2" = klip ] && for k in $Y; do [ -f w/$k.deniz ] || echo $k; done | xargs -r -n 12 timeout 560 node klip.mjs 2>&1 | grep -c MB; true
