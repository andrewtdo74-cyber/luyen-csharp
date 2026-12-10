#!/bin/bash
# usage: render.sh <project dir name>
export PATH="/cygdrive/c/Users/MSI/.claude/skills/motion-studio/.tools/node:$PATH"
N="$1"; cd "/cygdrive/e/Hoc CSharp/videos/$N" || exit 1
rm -rf .snaps .hyperframes/artifacts/snapshots
npx --yes hyperframes@0.8.181 render -o "renders/$N.mp4" > .render.log 2>&1
P="C:/Users/MSI/.claude/skills/motion-studio/node_modules/@ffprobe-installer/win32-x64/ffprobe.exe"
D=$("$P" -v error -show_entries format=duration -of csv=p=0 "renders/$N.mp4" 2>/dev/null)
if [ -z "$D" ]; then echo "RENDER FAILED $N"; tail -5 .render.log; exit 1; fi
SZ=$(du -m "renders/$N.mp4" | cut -f1)
M=$(python -c "d=float('$D');print('%d:%02d'%(d//60,round(d%60)))")
cat >> BRIEF.md <<EOB

## Delivered (2026-12-10)

- Render: \`renders/$N.mp4\` — $M, 1920×1080, 30 fps, có giọng, ${SZ} MB.
- Chưa đăng YouTube.
EOB
echo "RENDERED $N $M ${SZ}MB"
