#!/bin/bash
# yeniden pişir (ayrı adaya alınmış UV); biterse paketle
cd /root/tri; for a in "$@"; do UVAYIR=1 python3 dinolar.py $a > w/u_$a.log 2>&1 && node uv.mjs $a >> w/u_$a.log 2>&1; echo BITTI >> w/u_$a.log; done
