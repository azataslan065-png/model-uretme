#!/bin/bash
# son kalite üretim: her model ayrı süreç; bitenler son.log
cd /root/fab
for a in "$@"; do t=$(date +%s); python3 m/$a.py > tmp/son_$a.log 2>&1; s=$?; echo "$a $s $(( $(date +%s)-t )) sn $(grep "^$a: .*üçgen /" tmp/son_$a.log | tail -1 | cut -c1-110) $(grep -c UYARI tmp/son_$a.log)" >> tmp/son.log; done; echo BITTI >> tmp/son.log
