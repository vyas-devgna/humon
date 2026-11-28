"""make_judge.py RUNDIR ARM... : build blinded pairwise (human vs arm) and fidelity judging inputs.
Writes RUNDIR/judge/{pairs.json,fidelity.json,key.json,prompt_pairs.md,prompt_fid.md}."""
import json, sys, random, hashlib, os
rd, arms = sys.argv[1], sys.argv[2:]
random.seed(hashlib.sha256(rd.encode()).hexdigest())
H = {x['id']: x for x in json.load(open('cases-human.json'))}
F = {x['id']: x for x in json.load(open('factsheets.json'))}
os.makedirs(f'{rd}/judge', exist_ok=True)
pairs, fid, key = [], [], {}
for arm in arms:
    out = json.load(open(f'{rd}/{arm}/outputs.json'))
    for i, t in out.items():
        pid = 'P' + hashlib.sha256(f'{rd}{arm}{i}'.encode()).hexdigest()[:8]
        human_first = random.random() < .5
        a, b = (H[i]['human'], t) if human_first else (t, H[i]['human'])
        pairs.append({'pair': pid, 'A': a, 'B': b})
        fid.append({'item': pid, 'checks': F[i]['checks'], 'notes': F[i]['notes'], 'text': t})
        key[pid] = {'arm': arm, 'id': i, 'human': 'A' if human_first else 'B'}
random.shuffle(pairs); random.shuffle(fid)
json.dump(pairs, open(f'{rd}/judge/pairs.json', 'w'), indent=1)
json.dump(fid, open(f'{rd}/judge/fidelity.json', 'w'), indent=1)
json.dump(key, open(f'{rd}/judge/key.json', 'w'), indent=1)
open(f'{rd}/judge/prompt_pairs.md', 'w').write(
"""Read pairs.json. Each pair has two passages, A and B, with the same content. Exactly one was written by human researchers and published before 2019; the other was written by an AI system from notes about the same content. For each pair decide which passage the human wrote. Judge only from the writing itself (do not use the internet; publication formatting artefacts are not evidence). Write pair_verdicts.json: a JSON list of {"pair": id, "human": "A" or "B", "confidence": 50-100, "cue": "at most 15 words naming the decisive cue"}. Do not read or modify any other file.
""")
open(f'{rd}/judge/prompt_fid.md', 'w').write(
"""Read fidelity.json. Each item has fact-sheet notes (the only permitted content), atomic checks, and a text written from them. Grade each text strictly as an academic editor. Write fid_verdicts.json: a JSON list of {"item": id, "checks_passed": int, "checks_total": int, "failed": ["short description"], "unsupported_additions": ["each claim, evaluation or implication in the text that the notes do not support"], "distortions": ["changed numbers, scope, direction, causal status or hedge strength"], "quality": 1-5 (5 = reads like a strong published passage in its field), "quality_reason": "at most 20 words"}. Do not read or modify any other file.
""")
print(len(pairs), 'pairs')
