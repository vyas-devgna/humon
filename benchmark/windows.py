#!/usr/bin/env python3
"""Export deterministic length-matched windows from the one multi-section case."""
import argparse
import json
from pathlib import Path
import re

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--generations", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    a=parser.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    for f in sorted(a.generations.glob("W4.*.haiku.1.json")):
        source=json.loads(f.read_text())
        words=list(re.finditer(r"\S+",source["text"]))
        for tag,start,stop in [("opening",0,160),("closing",len(words)-160,len(words))]:
            if start<0 or stop>len(words):
                continue
            w=source | {"id":source["id"]+"-"+tag, "split":"length-sensitivity",
                         "text":source["text"][words[start].start():words[stop-1].end()]}
            (a.output/(w["id"]+"."+source["variant"]+".json")).write_text(
                json.dumps(w,ensure_ascii=False,indent=2)+"\n")
if __name__=="__main__":
    main()
