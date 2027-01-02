#!/bin/bash
# goster.sh cikti seçenek dosya…  (takılırsa bir kez yeniden dener)
timeout 110 node /root/tri/yo/bak.mjs "$@" 2>&1 | grep -v 404 || timeout 110 node /root/tri/yo/bak.mjs "$@" | grep -v 404
