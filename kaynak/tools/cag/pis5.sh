#!/bin/bash
# Jura tam kalite: can/ dosyası bitince değişir; w/v_<ad>.ok işareti
cd /root/tri; for a in "$@"; do [ -f w/v_$a.ok ] && continue; if [ -f w/$a.deniz ]; then P=deniz.py; else P=jura.py; fi; UVAYIR=1 python3 $P $a > w/v_$a.log 2>&1; grep -q bitti w/v_$a.log && touch w/v_$a.ok; done
