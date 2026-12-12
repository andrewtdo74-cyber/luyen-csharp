#!/bin/bash
# build + check + snapshots of one lesson. usage: bash _engine/preview.sh <code> [t1,t2,...]
cd "$(dirname "$0")/.." || exit 1
K="$HOME/.claude/skills/motion-studio"; W="$(cygpath -m "$K" 2>/dev/null || echo "$K")"
export PATH="$K/.tools/node:$PATH" PYTHONIOENCODING=utf-8
export HYPERFRAMES_FFMPEG_PATH="${HYPERFRAMES_FFMPEG_PATH:-$W/node_modules/ffmpeg-static/ffmpeg.exe}"
export HYPERFRAMES_FFPROBE_PATH="${HYPERFRAMES_FFPROBE_PATH:-$W/node_modules/@ffprobe-installer/win32-x64/ffprobe.exe}"
export HYPERFRAMES_NO_UPDATE_CHECK=1 HYPERFRAMES_SKIP_SKILLS=1
O=$(python _engine/build.py "_engine/specs/$1.py") || { echo "$O"; exit 1; }
echo "$O"
N=$(echo "$O" | awk '/^built/{print $2}')
T="$2"
[ -z "$T" ] && T=$(echo "$O" | python -c "
import sys,re
s=sys.stdin.read(); st=eval(re.search(r'starts (\[.*\])',s).group(1)); T=float(re.search(r'total ([\d.]+)s',s).group(1))
e=st[1:]+[T]; out=[]
for i,(a,b) in enumerate(zip(st,e)):
    d=b-a
    fr=[.14,.3,.45,.6,.75,.9] if i==9 else ([.97] if i in (0,10) else [.9] if i==11 else [.55] if i==4 else [.5,.95])
    out+=['%.1f'%(a+d*f) for f in fr]
print(','.join(out))")
cd "$N" && rm -rf .snaps
npx --yes hyperframes@0.8.181 check 2>&1 | grep -aE "error|✗|passed|failed|overflow|overlap|clipped|◇|contrast" | head -${LINES_MAX:-25}
npx --yes hyperframes@0.8.181 snapshot -o .snaps --describe false --no-end --at "$T" 2>&1 | tail -2
ls "$PWD"/.snaps/contact-sheet*
