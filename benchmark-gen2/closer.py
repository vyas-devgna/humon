"""closer.py RUNDIR... : share of last-sentence content words already used earlier (restating closer index)."""
import json,re,sys,glob,statistics as st
STOP=set("the a an of in on for to and or with by from as at is are was were be been this that these those it its their our we which than into via not can".split())
def idx(t):
    s=[x for x in re.split(r'(?<=[.!?])\s+',t.strip()) if x]
    if len(s)<2: return 0
    w=lambda x:{y for y in re.findall(r'[a-z]+',x.lower()) if y not in STOP and len(y)>3}
    last=w(s[-1]); prev=set().union(*[w(x) for x in s[:-1]])
    return len(last&prev)/max(1,len(last))
H=json.load(open('cases-human.json'))
print('human',round(st.mean(idx(x['human']) for x in H),2))
for rd in sys.argv[1:]:
    for d in sorted(glob.glob(rd+'/*/outputs.json')):
        o=json.load(open(d)); print(d.split('/')[-3],d.split('/')[-2],round(st.mean(idx(t) for t in o.values()),2),'words',round(st.mean(len(t.split()) for t in o.values())))
