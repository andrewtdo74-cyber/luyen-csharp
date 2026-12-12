#!/bin/bash
# Tao giong cho moi bai con thieu, theo thu tu. Bo qua canh da co.
cd "$(dirname "$0")/../.." || exit 1
export FFMPEG="$HOME/.claude/skills/motion-studio/node_modules/ffmpeg-static/ffmpeg.exe" PYTHONIOENCODING=utf-8
fail=0; i=0  # voice_all.sh <worker> <so worker>: chia bai xen ke
for d in kich-ban/Level*/; do
  d="${d%/}"
  case "$d" in *"Level 01 - Bai hoc 2"*) continue;; esac
  i=$((i+1)); [ $((i % ${2:-1})) = "${1:-0}" ] || continue
  miss=0
  for n in 1 2 3 4 5 6 7 8 9 10 11 12; do
    nn=$(printf %02d $n)
    [ -s "$d/voice/canh-$nn.mp3" ] && [ -s "$d/voice/canh-$nn.words.json" ] && continue
    ok=0
    for a in 1 2 3 4 5; do
      if err=$(timeout 1500 python kich-ban/tao-giong.py --canh $n "$d/kich-ban.md" "$d/voice" 2>&1); then ok=1; break; fi
      sleep 10
    done
    if [ $ok = 0 ]; then miss=1; fail=1; echo "FAIL $d canh $n: $(echo "$err" | tail -1)"; fi
  done
  [ $miss = 0 ] && echo "$(date +%H:%M) DU $d"
done
echo "XONG HET fail=$fail"
