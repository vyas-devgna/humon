import csv,sys,statistics as st
from collections import defaultdict
rows=list(csv.DictReader(open(sys.argv[1])))
ids=set(sys.argv[2].split(',')) if len(sys.argv)>2 else None
g=defaultdict(list)
for r in rows:
    if ids and r['id'] not in ids: continue
    g[r['arm']].append(r)
cols=['desklib','fakespot','sl_mean','sl_cv','mattr50','hedge_pk','boost_pk','eval_pk','dash_pk','we_pk','this_study_pk','words']
print('arm      n '+' '.join(f'{c[:9]:>9}' for c in cols)+'  desk>=.5 fake>=.5')
for a,v in sorted(g.items()):
    m=[st.mean(float(r[c]) for r in v) for c in cols]
    print(f'{a:8} {len(v):2} '+' '.join(f'{x:9.3f}' if i<2 else f'{x:9.1f}' for i,x in enumerate(m))+f"  {sum(float(r['desklib'])>=.5 for r in v):>3}/{len(v)}   {sum(float(r['fakespot'])>=.5 for r in v):>3}/{len(v)}")
