import json,sys,statistics as st
from collections import defaultdict
rd=sys.argv[1]; key=json.load(open(f'{rd}/judge/rank_key.json')); v=json.load(open(f'{rd}/judge/rank/rank_verdicts.json'))
R=defaultdict(list); top=defaultdict(int)
for x in v:
    m=key[x['case']]['map']
    for pos,l in enumerate(x['ranking']): R[m[l]].append(pos+1)
    top[m[x['ranking'][0]]]+=1
for a in sorted(R,key=lambda a:st.mean(R[a])): print(f'{a:12} mean rank {st.mean(R[a]):.2f}  first {top[a]}/{len(R[a])}')
