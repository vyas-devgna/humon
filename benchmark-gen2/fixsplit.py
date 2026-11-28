import json
c=json.load(open('cases-human.json'))
for x in c:
    if x['id']=='C07': x['split']='dev'
    if x['id']=='C02': x['split']='holdout'
json.dump(c,open('cases-human.json','w'),indent=1)
print([x['id'] for x in c if x['split']=='dev'])
# extraction input without license noise
json.dump([{k:x[k] for k in ('id','field','section','title','human')} for x in c],open('extract-input.json','w'),indent=1)
