#!/bin/bash
# gen.sh ARM SPLIT TAG
cd "$(dirname "$0")"
RD=runs/$3/$1; python3 -I make_run.py $1 $2 $RD >/dev/null
codex exec --ephemeral --skip-git-repo-check --ignore-user-config --ignore-rules -m gpt-6.1-terra -s workspace-write -c model_reasoning_effort=medium -C $RD -o $RD/last.txt - < $RD/prompt.md > $RD/log.txt 2>&1
echo "$1 done $(grep -A1 'tokens used' $RD/log.txt | tail -1) $(test -f $RD/outputs.json && echo ok || echo MISSING)"
