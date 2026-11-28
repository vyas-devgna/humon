#!/usr/bin/env python3
"""Write masked review material and keep the decode key in a separate file."""
import argparse
import json
from pathlib import Path
import random

def main():
    args=argparse.ArgumentParser()
    args.add_argument("folder", type=Path)
    args.add_argument("--reveal", action="store_true")
    args.add_argument("--case")
    args.add_argument("--local", action="store_true")
    args.add_argument("--transfer", action="store_true")
    a=args.parse_args()
    base=Path(__file__).resolve().parent
    case_file="local-transfer.json" if a.transfer else ("local-check.json" if a.local else "final-check.json")
    cases=json.loads((base/case_file).read_text())
    model="qwen" if a.local or a.transfer else "haiku"
    if a.reveal:
        print((a.folder/"key.json").read_text())
        return
    a.folder.mkdir(parents=True,exist_ok=True)
    key={}
    for case in cases:
        caseid=case["id"]
        if a.case and caseid!=a.case:
            continue
        group=[json.loads(p.read_text()) for p in sorted((base/"generations").glob(f"{caseid}.*.{model}.1.json"))]
        random.Random("humon-review-v3"+caseid).shuffle(group)
        key[caseid]={f"T{i+1}":r["variant"] for i,r in enumerate(group)}
        content={"checks":case["checks"],"brief":case["brief"],
                 "passages":{f"T{i+1}":r["text"] for i,r in enumerate(group)}}
        (a.folder/f"{caseid}.json").write_text(json.dumps(content,ensure_ascii=False,indent=2)+"\n")
    if not a.case:
        (a.folder/"key.json").write_text(json.dumps(key,indent=2)+"\n")
if __name__=="__main__":
    main()
