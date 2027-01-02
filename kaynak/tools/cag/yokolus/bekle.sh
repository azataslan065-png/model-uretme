#!/bin/bash
# kuyruk bitene ya da N saniye dolana kadar bekler
for i in $(seq 1 $((${1:-540}/5))); do grep -q ^BITTI /root/tri/yo/bak/kuyruk.log && break; sleep 5; done; cat /root/tri/yo/bak/kuyruk.log
