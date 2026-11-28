"""unblind.py RUNDIR : decode judge verdicts per arm. 'fooled' = judge picked the AI text as human."""
import json, sys, statistics as st
from collections import defaultdict
rd = sys.argv[1]; J = f'{rd}/judge'
key = json.load(open(f'{J}/key.json'))
pv = {v['pair']: v for v in json.load(open(f'{J}/p/pair_verdicts.json'))}
fv = {v['item']: v for v in json.load(open(f'{J}/f/fid_verdicts.json'))}
A = defaultdict(lambda: defaultdict(list)); detail = []
for pid, k in key.items():
    a = A[k['arm']]
    p = pv.get(pid)
    if p:
        fooled = p['human'] != k['human']; a['fooled'].append(fooled)
        # signed confidence that the AI text is human: >50 means fooled
        a['ai_human_conf'].append(p['confidence'] if fooled else 100 - p['confidence'])
        if not fooled: a['cues'].append(p.get('cue', ''))
    f = fv.get(pid)
    if f:
        a['check_rate'].append(f['checks_passed'] / max(1, f['checks_total']))
        a['all_pass'].append(f['checks_passed'] == f['checks_total'] and not f['distortions'])
        a['adds'].append(len(f['unsupported_additions'])); a['dist'].append(len(f['distortions']))
        a['quality'].append(f['quality'])
        detail.append((k['arm'], k['id'], f['checks_passed'], f['checks_total'], f['distortions'], f['unsupported_additions']))
print(f"{'arm':10} {'n':>2} {'fooled':>7} {'AIconf':>6} {'checks':>6} {'clean':>5} {'adds':>4} {'dist':>4} {'qual':>4}")
for arm, a in sorted(A.items()):
    print(f"{arm:10} {len(a['fooled']):2} {sum(a['fooled']):3}/{len(a['fooled']):<3} {st.mean(a['ai_human_conf']):6.1f} {st.mean(a['check_rate']):6.2f} {sum(a['all_pass']):2}/{len(a['all_pass']):<2} {st.mean(a['adds']):4.1f} {st.mean(a['dist']):4.1f} {st.mean(a['quality']):4.2f}")
if '-v' in sys.argv:
    for arm, a in sorted(A.items()): print(arm, 'CUES:', ' | '.join(a['cues']))
    for d in sorted(detail): print(d)
