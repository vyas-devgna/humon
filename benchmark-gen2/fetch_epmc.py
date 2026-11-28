"""Fetch CC-BY open-access abstracts + full-text sections (2015-2018) from Europe PMC."""
import sys, json, time, urllib.request, urllib.parse, re, xml.etree.ElementTree as ET
OUT=sys.argv[1]
Q={'psychology':'psychology','education':'"higher education"','public_health':'"public health" AND survey','clinical':'"randomized controlled trial"','sociology':'sociology OR "social inequality"','ecology':'ecology AND "field study"','nursing':'nursing AND qualitative','economics':'"health economics"'}
H={'User-Agent':'research-benchmark-client/0.1'}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers=H),timeout=30).read()
res=[]
for field,q in Q.items():
    query=f'({q}) AND OPEN_ACCESS:y AND LICENSE:"cc by" AND PUB_YEAR:[2015 TO 2018] AND SRC:MED'
    url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urllib.parse.urlencode({'query':query,'format':'json','resultType':'core','pageSize':6})
    try: d=json.loads(get(url))
    except Exception as e: print(field,'ERR',e); continue
    n=0
    for r in d.get('resultList',{}).get('result',[]):
        lic=r.get('license','')
        if lic.lower()!='cc by': continue
        ab=re.sub('<[^>]+>',' ',r.get('abstractText','')); ab=' '.join(ab.split())
        item={'pmcid':r.get('pmcid'),'pmid':r.get('pmid'),'field':field,'year':r.get('pubYear'),'journal':r.get('journalInfo',{}).get('journal',{}).get('title'),'license':lic,'title':r.get('title'),'abstract':ab,'sections':{}}
        if r.get('pmcid') and n<3:
            try:
                x=get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{r['pmcid']}/fullTextXML")
                root=ET.fromstring(x)
                for sec in root.iter('sec'):
                    t=(sec.findtext('title') or '').lower()
                    for key in ('introduction','background','method','result','discussion','conclusion'):
                        if t.startswith(key) and key not in item['sections']:
                            paras=[' '.join(''.join(p.itertext()).split()) for p in sec.findall('p')]
                            item['sections'][key]=paras
                time.sleep(1)
            except Exception as e: print('ft err',r.get('pmcid'),e)
        res.append(item); n+=1
    print(field,n,flush=True); json.dump(res,open(OUT,"w"),indent=1); time.sleep(1)
json.dump(res,open(OUT,'w'),indent=1)
