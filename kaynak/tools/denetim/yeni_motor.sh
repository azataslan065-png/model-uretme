# APK'daki "Yüksek" motorun önceden hesaplanmış çıktılarını uygulamadan geçirip levhaya koyar: yeni_motor_<ad>.jpg (solda fotoğraf)
# yeni_motor.sh depo_kökü çıktı_klasörü
rm -rf /tmp/tur_yedek; cp -r out/tur /tmp/tur_yedek 2>/dev/null
D=/tmp/ym; mkdir -p $D; git -C "$1" fetch -q --depth 1 origin veri-splat && git -C "$1" archive FETCH_HEAD | tar x -C $D
for f in $D/*_m4-4-10-8arm.json; do a=$(basename $f _m4-4-10-8arm.json); case $a in taze_*) continue;; esac  # taze fotoğraflar her seferinde değişir, önceden hesaplanamaz
  g=$f; for u in 4-4-20-8arm 4-4-10-8b; do [ -f $D/${a}_m$u.json ] && g=$D/${a}_m$u.json; done; case $a in aslan6) g=$f;; esac; [ -f /tmp/lab/$a.webp ] || continue
  python3 -c "import json,sys;k=json.load(open('$g')).get('kam');k and json.dump(k,open('/tmp/lab/${a}_m4_kam.json','w'));sys.exit(0 if k else 1)" || continue
  cp ${g%.json}.splat /tmp/lab/${a}_m4.splat; rm -f out/lab/$a.jpg
  SEKIZ=1 KN=1 SPLAT=_m4 AGIR=1 timeout 240 node tools/tur.mjs $a >> "$2/1b_yeni_motor.txt" 2>&1 || echo "$a: ÇALIŞMADI" >> "$2/1b_yeni_motor.txt"
  [ -f out/lab/$a.jpg ] && python3 -c "
from PIL import Image
f=Image.open('/tmp/lab/$a.webp').convert('RGBA');z=Image.new('RGBA',f.size,(90,90,90,255));z.alpha_composite(f);f=z.convert('RGB');m=Image.open('out/lab/$a.jpg');f.thumbnail((420,m.height));S=Image.new('RGB',(f.width+m.width,m.height));S.paste(f,(0,(m.height-f.height)//2));S.paste(m,(f.width,0));S.save('$2/levha/yeni_motor_$a.jpg',quality=84)"
done
rm -rf out/tur; mv /tmp/tur_yedek out/tur 2>/dev/null; true
