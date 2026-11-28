import json,sys
from math import comb
rd=sys.argv[1]; key=json.load(open(f'{rd}/judge/rank_key.json')); v=json.load(open(f'{rd}/judge/rank/rank_verdicts.json'))
P={}
for x in v:
    m=key[x['case']]['map']; P[key[x['case']]['id']]={m[l]:i+1 for i,l in enumerate(x['ranking'])}
def sign(a,b):
    w=sum(P[c][a]<P[c][b] for c in P); l=sum(P[c][a]>P[c][b] for c in P); n=w+l
    p=sum(comb(n,k) for k in range(0,min(w,l)+1))*2/2**n
    return w,l,min(1,p)
for a,b in [('candD','humon3'),('candD','raw'),('candD','humanizer'),('humon3','raw'),('humanizer','raw'),('candD','academic'),('lite','candD'),('lite','raw'),('lite','humon3')]:
    w,l,p=sign(a,b); print(f'{a} better than {b}: {w}/{w+l} cases, two-sided sign p={p:.3f}')
