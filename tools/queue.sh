#!/bin/bash
# run several videos one after another: queue.sh work/A work/B ...
cd /home/user/BSN
for d in "$@"; do tools/run.sh "$d"; done
