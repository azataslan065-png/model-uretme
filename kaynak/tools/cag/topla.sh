#!/bin/bash
# biten türleri paketler: uygulama GLB'si, küçük resim, hareketli GLB, hazır listesi
cd /root/tri; T=""; for f in w/d_*.log; do k=$(basename $f .log | cut -c3-); [ -f can/$k.glb ] && grep -q bitti $f && T="$T $k"; done
Y=""; for k in $T; do [ can/$k.glb -nt cikti/$k.glb ] && Y="$Y $k"; done; [ -n "$1" ] && Y=$T; echo "yeni:$Y"
[ -n "$Y" ] && node paket.mjs $Y 2>&1 | grep -c KB; for k in $T; do python3 - $k <<'P'
import cv2,sys
k=sys.argv[1];a=cv2.imread(f'/root/tri/w/can_{k}.jpg')
if a is not None: cv2.imwrite(f'/root/tri/yayin/veri/c/{k}.webp',cv2.resize(a[40:396,0:760],(320,150),interpolation=3),[cv2.IMWRITE_WEBP_QUALITY,82])
P
done
node derle.mjs; for k in $Y; do echo $k; done | xargs -r -n 14 timeout 560 node klip.mjs 2>&1 | grep MB | cut -c1-60
python3 - $T <<'P'
import sys,json;o='/root/tri/yayin/veri/c/hazir.json';json.dump(sorted(set(sys.argv[1:])|set(json.load(open(o)))),open(o,'w'));print(len(sys.argv)-1,'hazır')
P
