import csv,sys
mine={ (r['detector'],r['id'],r['variant'],r['model_alias'],r['repeat']):float(r['score']) for r in csv.DictReader(open(sys.argv[1]))}
orig={ (r['detector'],r['id'],r['variant'],r['model_alias'],r['repeat']):float(r['score']) for r in csv.DictReader(open(sys.argv[2]))}
from collections import defaultdict
d=defaultdict(list)
for k,v in mine.items():
    if k in orig: d[k[0]].append(abs(v-orig[k]))
for det,x in d.items(): print(det,'n=',len(x),'max|diff|=%.2e'%max(x))
print('detectors scored:',sorted({k[0] for k in mine}))
