"""gen_local.py ARM SPLIT TAG : one request per case to local llama-server (greedy, seed 43265)."""
import json,sys,os,subprocess,urllib.request
arm,split,tag=sys.argv[1:4]; rd=f'runs/{tag}/{arm}'
subprocess.run(['python3','-I','make_run.py',arm,split,rd],check=True,env=dict(os.environ),stdout=subprocess.DEVNULL)
tasks=json.load(open(f'{rd}/tasks.json'))
skill='' if arm=='raw' else open(f'arms/{arm}.md').read()
out={}
for t in tasks:
    msgs=([{'role':'system','content':'Follow this writing skill as your operating instruction.\n\n'+skill}] if skill else [])+[{'role':'user','content':t['task']+'\n\nNotes:\n'+'\n'.join('- '+n for n in t['notes'])}]
    body=json.dumps({'model':'qwen3-4b','messages':msgs,'temperature':0,'seed':43265,'max_tokens':1800}).encode()
    r=json.loads(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:43861/v1/chat/completions',body,{'Content-Type':'application/json'}),timeout=900).read())
    out[t['id']]=r['choices'][0]['message']['content'].strip()
    print(arm,t['id'],len(out[t['id']].split()),flush=True)
json.dump(out,open(f'{rd}/outputs.json','w'),indent=1)
