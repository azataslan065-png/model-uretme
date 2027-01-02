#!/bin/bash
# teste yükler (yalnız test/ ve kaynak/); kök dosyalarına dokunmaz. yukle_test.sh "mesaj"
set -e; cd /root/tri; node derle.mjs; R=/home/claude/model-uretme; cp $(ls *.mjs *.sh *.py el.json | grep -v "^_\|^s.mjs") $R/kaynak/tools/cag/; cp /root/fab/ur.py $R/kaynak/tools/cag/ur_fab.py
cp -r $R/kaynak/src/. /root/app/src/; (cd /root/app && node build.mjs | tail -1)
cd $R; git add -A kaynak; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "$1

Co-Authored-By: Claude <noreply@anthropic.com>" || true; timeout 200 git push -q origin wip/gec-triyas
[ -z "$(find /root/tri/yayin/veri/c2 -type l)" ] || { echo 'EKSİK JURA MODELİ VAR'; exit 1; }
cd /root/cj; cp /root/tri/yayin/veri/c2/*.glb c2/; git add -A; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "$1

Co-Authored-By: Claude <noreply@anthropic.com>" || true; timeout 500 git push -q origin cag-jura; echo Jura modelleri tamam
cd /root/yay; git fetch -q origin main; B=$(git rev-parse --short=8 FETCH_HEAD); [ "$B" = "$(cat /root/tri/son_main)" ] || { echo "MAIN BENDEN SONRA DEĞİŞTİ: $B, önce birleştir"; exit 1; }; git checkout -q -B yayin FETCH_HEAD; cp /root/app/dist/index.html /root/app/dist/uygulama.js test/; rm -rf test/cag; mkdir -p test/cag; cp -rL /root/tri/yayin/index.html /root/tri/yayin/cag.js /root/tri/yayin/veri test/cag/; rm -rf test/cag/veri/c2   # Jura modelleri cag-jura dalında
rm -rf kaynak/src kaynak/tools/cag; cp -r $R/kaynak/src kaynak/src; cp -r $R/kaynak/tools/cag kaynak/tools/cag; git add -A
K=$(git diff --cached --name-only | grep -v "^test/\|^kaynak/" | wc -l); [ $K = 0 ] || { echo "KÖK DEĞİŞİYOR, durdu"; exit 1; }
git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "Test: $1

Co-Authored-By: Claude <noreply@anthropic.com>"; timeout 400 git push -q origin yayin:main; git log -1 --format=%h; git rev-parse --short=8 HEAD > /root/tri/son_main
cd /root/dal; cp /root/tri/cikti/*.glb dinozor/; git add -A; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "$1

Co-Authored-By: Claude <noreply@anthropic.com>"; timeout 500 git push -q origin dinozor-modelleri; echo GLB tamam
