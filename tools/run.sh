#!/bin/bash
# render + mix + check one video dir: run.sh work/NN_x
cd "$1" || exit 1
python3 ../../tools/edit.py cfg.py > tmp/render.log 2>&1
python3 ../../tools/mix.py cfg.py final.mp4 >> tmp/render.log 2>&1 && python3 ../../tools/check.py cfg.py final.mp4 3 >> tmp/render.log 2>&1
echo EXIT $? >> tmp/render.log
