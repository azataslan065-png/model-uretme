#!/bin/bash
# tam kalitede pişirir; can/ dosyası bitince değişir
cd /root/tri; for a in "$@"; do [ -f w/v_$a.ok ] && continue; UVAYIR=1 python3 dinolar.py $a > w/v_$a.log 2>&1; if grep -q bitti w/v_$a.log; then touch w/v_$a.ok; fi; done
