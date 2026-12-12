#!/bin/bash
# render one lesson after every render already running/queued has finished. usage: rq.sh <project dir name>
cd "$(dirname "$0")" || exit 1
L=.render.lock
until mkdir "$L" 2>/dev/null; do sleep 5; done
trap 'rmdir "$L"' EXIT
bash render.sh "$1"
