#!/bin/bash
# iki işçi aynı kuyruktan alır: ./kuyruk.sh liste
cd /root/fab
while :; do
  a=$( (flock 9; head -1 "$1"; sed -i 1d "$1") 9>tmp/kilit ); [ -z "$a" ] && break
  t=$(date +%s); HIZ=1 python3 m/$a.py > tmp/son_$a.log 2>&1; r=$?
  echo "$a çıkış $r $(( $(date +%s)-t )) sn | $(grep 'üçgen /' tmp/son_$a.log | tail -1 | cut -c1-90)" >> tmp/bitti.log
done
