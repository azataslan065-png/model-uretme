#!/bin/bash
# kuyruk.sh "komut"… : ağır işleri tek tek çalıştırır
cd /root/tri/yo; for k in "$@"; do echo "$k" >> bak/kuyruk; done
exec 9>bak/kilit; flock -n 9 || exit 0
while [ -s bak/kuyruk ]; do k=$(head -1 bak/kuyruk); sed -i 1d bak/kuyruk; echo "== $k $(date +%T)"; python3 $k 2>&1 || echo "HATA: $k"; done >> bak/kuyruk.log
echo "BITTI $(date +%T)" >> bak/kuyruk.log
