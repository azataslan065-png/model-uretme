#!/bin/bash
# taslak üret + özet + tablo (tmp/a1.jpg)
cd /root/fab; rm -f tmp/a1.jpg; for a in "$@"; do rm -f "cikti/onizleme/$a.jpg"; done
TASLAK=${TASLAK-1} ./cal.sh "$@" 2>&1 | grep -v "Draco\|Mesh\|WARN" | cut -c1-160 | tail -${N-40}
python3 yig2.py tmp/a1.jpg "$@" 2>&1 | tail -1
