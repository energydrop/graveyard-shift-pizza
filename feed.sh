#!/bin/bash
# as soon as a night's starting point exists, GitHub gets it to record
cd /home/claude/work/gh; for D in $(seq 39 50); do F=../play4/saves/d$D.json; until [ -s $F ]; do sleep 3; done; sleep 1; cp $F rec/saves/; echo "[$D]" > rec/nights.json; git checkout -q -B rec-run-$D; git add -A; git commit -qm "Temporary: record night $D"; git push -qf origin rec-run-$D 2>/dev/null; echo "sent $D $(date +%T)"; done
