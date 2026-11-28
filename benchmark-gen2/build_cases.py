import json,random,re
random.seed(20261128)
ax=json.load(open('raw-arxiv/pool.json')); ep=json.load(open('raw-epmc/pool.json'))
ok=[r for r in ax if 140<=len(r['abstract'].split())<=260 and r['abstract'].count('$')<=4]
want={'cs':2,'stat':1,'physics':1,'astro-ph':1,'cond-mat':1}
cases=[]
for k,n in want.items():
    pool=[r for r in ok if r['categories'].split()[0].split('.')[0]==k]
    for r in random.sample(pool,n):
        cases.append({'source':'arXiv:'+r['arxiv_id'],'license':r['license'],'field':r['categories'].split()[0],'section':'abstract','human':r['abstract'],'title':r['title']})
E={x['pmcid']:x for x in ep}
for pid in ['PMC6120158','PMC6135378','PMC6052340','PMC6276187','PMC5882163','PMC6300498']:
    x=E[pid]; cases.append({'source':pid,'license':'CC BY','field':x['field'],'section':'abstract','human':x['abstract'],'title':x['title']})
for pid,sec in [('PMC6287368','discussion'),('PMC6120158','introduction'),('PMC6028105','discussion'),('PMC6093679','introduction')]:
    x=E[pid]; cases.append({'source':pid,'license':'CC BY','field':x['field'],'section':sec,'human':'\n\n'.join(x['sections'][sec]),'title':x['title']})
random.shuffle(cases)
dev=set()
# dev: first 2 arxiv abstracts, first epmc abstract, first long
for kind in [('arXiv',2,'abstract'),('PMC',1,'abstract'),('PMC',1,None)]:
    c=[i for i,x in enumerate(cases) if x['source'].startswith(kind[0]) and (x['section']=='abstract')==(kind[2]=='abstract') and i not in dev][:kind[1]]
    dev.update(c)
for i,x in enumerate(cases):
    x['id']=f"C{i+1:02d}"; x['split']='dev' if i in dev else 'holdout'; x['words']=len(x['human'].split())
json.dump(cases,open('cases-human.json','w'),indent=1)
for x in cases: print(x['id'],x['split'],x['field'],x['section'],x['words'],x['source'])
