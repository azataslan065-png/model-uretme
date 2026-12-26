#!/bin/sh
# Bir Gemini turu: soruyu ve görselleri gönderir, cevabı bekler, turun tamamını AZAT'a gösterilecek dosyaya yazar.
# Kullanım (depo kökünde): sh kaynak/tools/denetim/gemini_tur.sh soru.md gorsel.jpg...
set -e
S=$(realpath "$1"); shift
d=$(mktemp -d); git fetch -q origin soru; git worktree add -q --detach "$d/s" FETCH_HEAD
rm -f "$d"/s/*.jpg; cat "$S" "$(git rev-parse --show-toplevel)/kaynak/tools/denetim/OLCUT.md" > "$d/s/SORU.md"; for g in "$@"; do cp "$g" "$d/s/"; done
git -C "$d/s" add -A; git -C "$d/s" commit -qm soru; git -C "$d/s" push -q origin HEAD:soru
git worktree remove --force "$d/s"
gh workflow run soru.yml --ref main; sleep 20
id=$(gh run list --workflow soru.yml -L1 --json databaseId -q '.[0].databaseId')
until [ "$(gh run view "$id" --json status -q .status)" = completed ]; do sleep 20; done
[ "$(gh run view "$id" --json conclusion -q .conclusion)" = success ] || { echo "Gemini cevap vermedi (run $id)"; exit 1; }
git fetch -q origin soru; f=$(git show FETCH_HEAD:DOSYA 2>/dev/null || echo KONUSMA.md)
git fetch -q origin denetim
git show FETCH_HEAD:"$f" | awk '/^## 🟠 Claude/{n=NR}{a[NR]=$0}END{for(i=n;i<=NR;i++)print a[i]}' | tee /tmp/gemini_son.md
