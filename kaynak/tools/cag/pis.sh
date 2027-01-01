#!/bin/bash
cd /root/tri; for a in "$@"; do python3 dinolar.py $a > w/d_$a.log 2>&1 && node paket.mjs $a >> w/d_$a.log 2>&1; done
