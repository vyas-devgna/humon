import json,re
H={x['id']:x for x in json.load(open('cases-human.json'))}
F={x['id']:x for x in json.load(open('factsheets.json'))}
tok=lambda s:re.findall(r"[a-z0-9]+",s.lower())
num=lambda s:set(re.findall(r"\d+(?:[.,]\d+)?",s))
for i,h in H.items():
    f=F[i]; n=' '.join(f['notes']); a=tok(h['human']); b=tok(n)
    g5=lambda t:{tuple(t[k:k+5]) for k in range(len(t)-4)}
    ov=len(g5(a)&g5(b))/max(1,len(g5(b)))
    miss=num(h['human'])-num(n+' '.join(f['checks']))
    print(i,'notes',len(f['notes']),'checks',len(f['checks']),'5gram-copy %.2f'%ov,'missing-nums',sorted(miss)[:8])
