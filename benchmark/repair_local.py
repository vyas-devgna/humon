#!/usr/bin/env python3
"""Post-hoc second-pass experiment on the frozen local-repair outputs."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen

from run_local import MODEL, REVISION

ROOT=Path(__file__).resolve().parent
SYSTEM="""You are the evidence editor of a scholarly passage. Return only the corrected passage.
The supplied draft is a candidate and the brief is the authority. Restore missing source facts
and precise terms flagged in the checklist. Delete unsupported content. An unreported test means
the report provides no test, which requires no added inference. In a presentation-only edit, do
not add conclusions, recommendations, claims about what the evidence implies, or contextual
facts. For a study draft, preserve the site count, design, denominators and attribution. Keep
an interquartile range as spread. Identify fictional source cards as fictional and draw on them
only at their stated scope. Suggestions explicitly requested by the brief must remain prospective.
Keep valid original sentences, apart from punctuation or wording repairs. If deletion leaves
a short but complete passage, stop. Do not report your review."""

def main():
    p=argparse.ArgumentParser()
    p.add_argument("records",type=Path)
    a=p.parse_args()
    for c in json.loads((ROOT/"local-check.json").read_text()):
        draft_path=a.records/f"{c['id']}.local-repair.qwen.1.json"
        target=a.records/f"{c['id']}.local-second-pass.qwen.1.json"
        if target.exists():
            continue
        draft=json.loads(draft_path.read_text())["text"]
        user=json.dumps({"task":c["brief"],"section":c["section"],"checks":c["checks"],"candidate":draft},ensure_ascii=False)
        payload={"model":MODEL,"messages":[{"role":"system","content":SYSTEM},
            {"role":"user","content":user}],"max_tokens":650,"temperature":0.0,"seed":43265}
        request=Request("http://127.0.0.1:43861/v1/chat/completions",
            data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"},method="POST")
        with urlopen(request,timeout=135) as stream:
            record=json.load(stream)["choices"][0]
        result=record["message"]["content"].strip()
        if not result or record["finish_reason"]!="stop":
            raise RuntimeError(f"Second pass did not finish: {c['id']}")
        data={"id":c["id"],"split":c["split"],"variant":"local-second-pass","model_alias":"qwen","repeat":"1",
              "actual_models":[MODEL],"model_revision":REVISION,"seed":43265,"temperature":0.0,
              "instruction_sha256":hashlib.sha256(SYSTEM.encode()).hexdigest(),
              "prompt_sha256":hashlib.sha256(user.encode()).hexdigest(),"text":result}
        target.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
        print(target.name,"ok",flush=True)

if __name__=="__main__":
    main()
