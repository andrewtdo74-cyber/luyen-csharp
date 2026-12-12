#!/bin/bash
# finish lessons one after another: wait for voice + layout approval, check cues, build, render, commit, push.
# usage: bash auto.sh <approved file> <code> <code> ...   (the approved file lists the codes whose layout was reviewed)
cd "$(dirname "$0")" || exit 1
export PYTHONIOENCODING=utf-8
OK="$1"; shift
while [ $# -gt 0 ]; do
  c="$1"; nx="$2"; shift
  eval "$(python - "$c" <<'PY'
import sys; sys.path.insert(0,'.')
import finish_info as f
S=f.spec(sys.argv[1]); print('D="%s"; V="../../kich-ban/%s/voice"' % (S["dir"], S["script_dir"]))
PY
)"
  until grep -qx "$c" "$OK" 2>/dev/null && [ "$(ls "$V" 2>/dev/null | grep -c 'words.json')" = 12 ] && [ "$(ls "$V" | grep -c 'mp3$')" = 12 ]; do sleep 10; done
  if ! grep -q "Delivered" "../$D/BRIEF.md" 2>/dev/null; then
    if [ ! -f "../$D/.queued" ]; then
      sleep 5
      python check_cues.py "specs/$c.py" > .auto.log 2>&1 || { echo "FAIL cue $c: $(grep LOI .auto.log | cut -c1-300)"; continue; }
      python build.py "specs/$c.py" > .auto.log 2>&1 || { echo "FAIL build $c: $(tail -2 .auto.log)"; continue; }
      bash rq.sh "$D" > .auto.log 2>&1 || { echo "FAIL render $c: $(tail -2 .auto.log)"; continue; }
    else until grep -q "Delivered" "../$D/BRIEF.md"; do sleep 10; done; rm -f "../$D/.queued"; sleep 3; fi
  fi
  M=$(grep -oE '[0-9]+:[0-9]{2}, 1920' "../$D/BRIEF.md" | tail -1 | cut -d, -f1)
  python finish.py "$c" "$M" $nx > .auto.log 2>&1 && echo "DONE $c $M $D" || echo "FAIL push $c: $(tail -2 .auto.log)"
done
echo "ALL DONE"
