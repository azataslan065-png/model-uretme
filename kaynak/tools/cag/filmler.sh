cd /root/tri; for i in ${F:-0 1 2 3}; do node sesli.mjs w/film$i.json w/fl$i.mp4 1280 720 yuksek; done > w/filmler.log 2>&1; echo BITTI >> w/filmler.log
