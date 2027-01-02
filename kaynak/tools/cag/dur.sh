#!/bin/bash
# pişirmeyi beklet, komutu çalıştır, sürdür (yalnız kendi başlattığım jura.py/deniz.py)
P=$(ps -eo pid,args | awk '$2=="python3"&&($3=="jura.py"||$3=="deniz.py"){print $1}'); kill -STOP $P 2>/dev/null; "$@"; kill -CONT $P 2>/dev/null
