"""make_rank.py RUNDIR ARM... : per case, shuffle anonymised arm outputs for a human-likeness ranking."""
import json,sys,random,hashlib,os
rd,arms=sys.argv[1],sys.argv[2:]; random.seed(7); os.makedirs(f'{rd}/judge/rank',exist_ok=True)
O={a:json.load(open(f'{rd}/{a}/outputs.json')) for a in arms}; items=[]; key={}
for i in O[arms[0]]:
    xs=[(a,O[a][i]) for a in arms]; random.shuffle(xs)
    labels='UVWXYZ'[:len(xs)]
    items.append({'case':'K'+hashlib.sha256((rd+i).encode()).hexdigest()[:6],'texts':{l:t for l,(a,t) in zip(labels,xs)}})
    key[items[-1]['case']]={'id':i,'map':{l:a for l,(a,t) in zip(labels,xs)}}
random.shuffle(items)
json.dump(items,open(f'{rd}/judge/rank/rank.json','w'),indent=1); json.dump(key,open(f'{rd}/judge/rank_key.json','w'),indent=1)
open(f'{rd}/judge/rank/prompt.md','w').write('Read rank.json. For each case, several AI-assisted drafts express the same academic content. As an experienced journal editor in that field, rank them from most to least like a passage an expert human researcher would have written for publication (natural, field-appropriate, no machine scaffolding), regardless of length. Write rank_verdicts.json: a JSON list of {"case": id, "ranking": ["most human label", ..., "least"], "reason": "at most 20 words"}. Do not read or modify any other file.\n')
