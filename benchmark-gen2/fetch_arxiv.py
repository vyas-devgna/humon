"""Fetch pre-2020 arXiv abstracts with CC licenses via OAI-PMH (metadata only)."""
import sys, time, json, urllib.request, urllib.parse, xml.etree.ElementTree as ET, random
OUT = sys.argv[1]
NS = {'o':'http://www.openarchives.org/OAI/2.0/','a':'http://arxiv.org/OAI/arXiv/'}
SETS = {'cs':'cs','stat':'stat','q-bio':'q-bio','physics':'physics','econ':'econ','math':'math','q-fin':'q-fin','eess':'eess'}
res=[]
for name,s in SETS.items():
    url='https://oaipmh.arxiv.org/oai?'+urllib.parse.urlencode({'verb':'ListRecords','metadataPrefix':'arXiv','set':s,'from':'2017-03-01','until':'2017-03-12'})
    req=urllib.request.Request(url,headers={'User-Agent':'research-benchmark-client/0.1'})
    try:
        x=urllib.request.urlopen(req,timeout=120).read()
    except Exception as e:
        print(name,'ERR',e); continue
    root=ET.fromstring(x)
    n=0
    for rec in root.iter('{http://www.openarchives.org/OAI/2.0/}record'):
        m=rec.find('.//a:arXiv',NS)
        if m is None: continue
        g=lambda t:(m.findtext('a:'+t,default='',namespaces=NS) or '').strip()
        lic=g('license')
        if 'creativecommons.org/licenses/by' not in lic: continue
        res.append({'arxiv_id':g('id'),'set':name,'categories':g('categories'),'created':g('created'),'license':lic,'title':' '.join(g('title').split()),'abstract':' '.join(g('abstract').split())})
        n+=1
    print(name,n,flush=True); time.sleep(4)
json.dump(res,open(OUT,'w'),indent=1)
