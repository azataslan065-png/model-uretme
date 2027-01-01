#!/bin/bash
# her bölümden üç çekim, ilk ve son kare levhası
cd /root/tri; mkdir -p w/cek; for b in ${B:-0 1 2 3}; do timeout 900 node film.mjs $b w/cek.json w/cek/$b.mp4 ${W:-1280} ${H:-720} ${K:-yuksek} 2>&1 | grep -v "404\|INVALID_OP\|too many" | head -12; for i in 0 1 2; do ffmpeg -y -loglevel error -ss $(python3 -c "print($i*1.5+1.3)") -i w/cek/$b.mp4 -frames:v 1 -q:v 2 w/cek/${b}_$i.jpg; done; done; echo TAMAM
