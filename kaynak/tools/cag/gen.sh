#!/bin/bash
# gen.sh çıkış.jpg bölümler… : w/gen.json'daki çekimlerin son kareleri
cd /root/tri; c=$1; shift; node derle.mjs; n=$(python3 -c "import json;print(len(json.load(open('w/gen.json'))))"); L=""; for b in "$@"; do timeout 250 node film.mjs $b w/gen.json w/g/$b.mp4 ${W:-960} ${H:-540} ${K:-orta} 2>&1 | grep -v 404 | head -5; for i in $(seq 0 $((n-1))); do ffmpeg -y -loglevel error -ss $(python3 -c "print($i*.25+.17)") -i w/g/$b.mp4 -frames:v 1 -q:v 2 w/g/${b}_$i.jpg && L="$L w/g/${b}_$i.jpg"; done; done; montage $L -tile ${SUT:-2}x -geometry +4+4 -quality 88 $c; date +%s%3N
