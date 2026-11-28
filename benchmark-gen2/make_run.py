"""make_run.py ARM SPLIT RUNDIR : write tasks.json + prompt.md for one Codex batch."""
import json,sys,os
arm,split,rd=sys.argv[1],sys.argv[2],sys.argv[3]
os.makedirs(rd,exist_ok=True)
H={x['id']:x for x in json.load(open('cases-human.json'))}
F={x['id']:x for x in json.load(open('factsheets.json'))}
ids=[i for i in H if split=='all' or H[i]['split']==split] if ',' not in split else split.split(',')
LEN_MODE=os.environ.get("LEN","max")
tasks=[]
for i in ids:
    h,f=H[i],F[i]
    LEN=f"at most {h['words']} words." if LEN_MODE=="max" else f"about {h['words']} words (stay within 15%)."
    tasks.append({'id':i,'task':f"Draft the {h['section']} of a paper titled \"{h['title']}\". Context: {f['brief']} Use only the content in these notes, in a sensible order; add no facts. Length: {LEN} Return the finished prose only (no title, no commentary; use paragraph breaks where a {h['section']} would).",'notes':f['notes']})
json.dump(tasks,open(f'{rd}/tasks.json','w'),indent=1)
skill='' if arm=='raw' else open(f'arms/{arm}.md').read()
head=("Follow the writing skill below for every task. It is your operating instruction for this work.\n\n<skill>\n"+skill+"\n</skill>\n\n") if skill else ''
open(f'{rd}/prompt.md','w').write(head+"Read tasks.json in the current directory. Complete each task independently, as if it were a separate request from a researcher. Write the results to outputs.json as a JSON object mapping each task id to the finished text. Do not read or modify any other file. Do not run detectors or tools other than reading tasks.json and writing outputs.json.\n")
print(rd,len(tasks))
