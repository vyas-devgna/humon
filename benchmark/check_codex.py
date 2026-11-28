#!/usr/bin/env python3
"""Ask the local Codex app server to discover a temporary skill package."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

def check(cwd):
    requests = [
        {"id":0,"method":"initialize","params":{"clientInfo":{"name":"humon-verifier","title":None,"version":"1"},"capabilities":None}},
        {"method":"initialized"},
        {"id":1,"method":"skills/list","params":{"cwds":[str(cwd)],"forceReload":True}},
    ]
    with subprocess.Popen(["codex","app-server","--listen","stdio://"],stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True) as process:
        try:
            for request in requests:
                process.stdin.write(json.dumps(request)+"\n")
            process.stdin.flush()
            for line in process.stdout:
                reply=json.loads(line)
                if reply.get("id")!=1:
                    continue
                entries=reply["result"]["data"]
                expected=cwd/".agents/skills/humon/SKILL.md"
                rows=[x for item in entries for x in item["skills"]
                      if x["name"]=="humon" and Path(x["path"])==expected]
                if len(rows)!=1 or not rows[0]["enabled"]:
                    raise RuntimeError("Expected temporary Humon skill was not enabled")
                print("Humon discovered and enabled", rows[0].get("scope"))
                return
            raise RuntimeError("No skills/list response")
        finally:
            process.terminate()

def main():
    with tempfile.TemporaryDirectory(prefix="humon-discovery-") as scratch:
        cwd=Path(scratch).resolve()
        dest=cwd/".agents/skills/humon"
        dest.mkdir(parents=True)
        shutil.copyfile(Path(__file__).resolve().parents[1]/"humon/SKILL.md",dest/"SKILL.md")
        check(cwd)

if __name__=="__main__":
    main()
