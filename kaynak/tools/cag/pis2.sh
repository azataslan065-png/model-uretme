#!/bin/bash
# kuyruktakiler bitince oranı değişen türleri yeniden pişirir
cd /root/tri; while pgrep -f "pis.sh" >/dev/null; do sleep 20; done; exec ./pis.sh "$@"
