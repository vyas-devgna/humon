"""Strip a trailing shortfall note (skill-mandated meta line) before scoring; keep the original."""
import json,re,sys
for f in sys.argv[1:]:
    o=json.load(open(f)); n=0
    for k,t in o.items():
        paras=t.strip().split('\n')
        last=paras[-1].strip()
        if re.search(r'\b(word|words|shortfall|short of|material)\b',last,re.I) and re.search(r'\b(short|fewer|below|shortfall|would need|additional)\b',last,re.I) and len(paras)>1:
            o[k]='\n'.join(paras[:-1]).strip(); n+=1; print(k,'|',last[:160])
    if n:
        json.dump(json.load(open(f)),open(f.replace('outputs.json','outputs.orig.json'),'w'),indent=1); json.dump(o,open(f,'w'),indent=1)
    print(f,n,'stripped')
