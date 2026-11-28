#!/bin/bash
# judge2.sh RUNDIR ARM... : pairs judged in a separate session per arm; one fidelity session for all.
cd "$(dirname "$0")"; RD=$1; shift; python3 -I make_judge.py $RD "$@" >/dev/null
J=$RD/judge; mkdir -p $J/f; cp $J/fidelity.json $J/f/
python3 -I - "$J" "$@" <<'PY'
import json,sys,os
J=sys.argv[1]; key=json.load(open(f'{J}/key.json')); pairs=json.load(open(f'{J}/pairs.json'))
for arm in sys.argv[2:]:
    os.makedirs(f'{J}/p-{arm}',exist_ok=True)
    json.dump([p for p in pairs if key[p['pair']]['arm']==arm],open(f'{J}/p-{arm}/pairs.json','w'),indent=1)
PY
run(){ codex exec --ephemeral --skip-git-repo-check --ignore-user-config --ignore-rules -m gpt-6.1-terra -s workspace-write -c model_reasoning_effort=medium -C $1 -o $1/last.txt - < $2 > $1/log.txt 2>&1; echo "$1 $(grep -A1 'tokens used' $1/log.txt|tail -1)"; }
for a in "$@"; do run $J/p-$a $J/prompt_pairs.md & done
[ -z "$NOFID" ] && run $J/f $J/prompt_fid.md &
wait
mkdir -p $J/p; python3 -I - "$J" "$@" <<'PY'
import json,sys
J=sys.argv[1]; out=[]
for a in sys.argv[2:]: out+=json.load(open(f'{J}/p-{a}/pair_verdicts.json'))
json.dump(out,open(f'{J}/p/pair_verdicts.json','w'),indent=1)
PY
