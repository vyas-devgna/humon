#!/usr/bin/env python3
"""Test whether supplying a task-specific outline of source invariants recovers missed scope."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen

from run_local import MODEL, REVISION

ROOT=Path(__file__).resolve().parent
SYSTEM="""Draft a concise source-bounded academic passage. Return only the passage.
Keep every item in the required content list, including site scope and what was unmeasured.
Write the passage around those items. Aim for clarity and academic tone through exact nouns,
attribution, and ordering. Use the source's names for quantities. Counts are counts. For a
descriptive comparison, describe what was observed and named limits without a causal explanation
or a new judgement of improvement. State any alternative evidence as prospective. Maintain
fictional-source labels and explain only the published or fictional facts supplied. Use less
space if there is nothing further to add. Before releasing, check the required content list."""

def main():
    p=argparse.ArgumentParser()
    p.add_argument("records",type=Path)
    p.add_argument("--cases", type=Path, default=ROOT/"local-check.json")
    a=p.parse_args()
    for c in json.loads(a.cases.read_text()):
        target=a.records/f"{c['id']}.local-anchors.qwen.1.json"
        if target.exists():
            continue
        user=json.dumps({"task":c["brief"],"section":c["section"],"required_content":c["checks"]},ensure_ascii=False)
        payload={"model":MODEL,"messages":[{"role":"system","content":SYSTEM},
            {"role":"user","content":user}],"max_tokens":600,"temperature":0.0,"seed":43265}
        request=Request("http://127.0.0.1:43861/v1/chat/completions",
            data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"},method="POST")
        with urlopen(request,timeout=135) as stream:
            record=json.load(stream)["choices"][0]
        result=record["message"]["content"].strip()
        if not result or record["finish_reason"]!="stop":
            raise RuntimeError(f"Anchored generation did not finish: {c['id']}")
        data={"id":c["id"],"split":c["split"],"variant":"local-anchors","model_alias":"qwen","repeat":"1",
              "actual_models":[MODEL],"model_revision":REVISION,"seed":43265,"temperature":0.0,
              "instruction_sha256":hashlib.sha256(SYSTEM.encode()).hexdigest(),
              "prompt_sha256":hashlib.sha256(user.encode()).hexdigest(),"text":result}
        target.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
        print(target.name,"ok",flush=True)

if __name__=="__main__":
    main()
