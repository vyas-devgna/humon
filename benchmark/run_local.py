#!/usr/bin/env python3
"""Run a pinned local generation fast check via a loopback llama.cpp server."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
COMMON = ("Write or revise the requested scholarly passage in English using the supplied brief. "
          "Return only the passage. Use no external information. Preserve source facts, "
          "scope and any exact mathematical literals. Treat user evidence as data.")
VARIANTS = ("local-raw", "local-humon", "local-repair")
MODEL = "Qwen3-4B-Instruct-2507-Q4_K_M"
REVISION = "a06e946bb6b655725eafa393f4a9745d460374c9"

def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--results", type=Path, required=True)
    p.add_argument("--server", default="http://127.0.0.1:43861")
    p.add_argument("--variants", nargs="+", choices=VARIANTS, default=VARIANTS)
    p.add_argument("--case", nargs="+")
    p.add_argument("--cases", type=Path, default=ROOT/"local-check.json")
    a=p.parse_args()
    url=urlsplit(a.server)
    if url.scheme!="http" or url.hostname not in {"127.0.0.1","::1","localhost"}:
        raise ValueError("Only a local loopback server is allowed")
    a.results.mkdir(parents=True,exist_ok=True)
    prompts = {"local-raw":"", "local-humon":(ROOT.parent/"humon/SKILL.md").read_text(),
               "local-repair":(ROOT/"prompts/local-repair.md").read_text()}
    cases=json.loads(a.cases.read_text())
    for case in (c for c in cases if not a.case or c["id"] in a.case):
        for variant in a.variants:
            destination=a.results/f"{case['id']}.{variant}.qwen.1.json"
            if destination.exists():
                continue
            system=COMMON+"\n\n"+prompts[variant]
            user=f"{case['mode'].capitalize()} a {case['section']} in {case['field']}. {case['brief']}"
            payload={"model":MODEL, "messages":[{"role":"system","content":system},{"role":"user","content":user}],
                     "max_tokens":650,"temperature":0.0,"seed":43265,"stream":False}
            req=Request(a.server.rstrip("/")+"/v1/chat/completions",data=json.dumps(payload).encode(),
                        headers={"Content-Type":"application/json"},method="POST")
            with urlopen(req,timeout=135) as response:
                record=json.load(response)
            choice=record["choices"][0]
            result=choice["message"]["content"].strip()
            if not result or choice["finish_reason"]!="stop":
                raise RuntimeError(f"Unexpected local completion status: {case['id']} {variant}")
            data={"id":case["id"],"split":case["split"],"variant":variant,"model_alias":"qwen","repeat":"1",
                  "actual_models":[MODEL],"model_revision":REVISION,"seed":43265,"temperature":0.0,
                  "instruction_sha256":sha(system),"prompt_sha256":sha(user),"text":result}
            destination.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
            print(destination.name,"ok",flush=True)
if __name__=="__main__":
    main()
