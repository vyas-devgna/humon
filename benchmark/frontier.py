#!/usr/bin/env python3
"""Describe after-the-fact coverage by eligible observed variants at per-instrument thresholds."""
import csv
import json
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parent
THRESHOLDS=(.20,.10,.05,.01)

def main():
    probabilities=defaultdict(dict)
    for row in csv.DictReader((ROOT/"scores.csv").open()):
        if row["kind"]=="uncalibrated_z" or row["repeat"]!="1":
            continue
        key=(row["id"],row["variant"],row["model_alias"])
        probabilities[key][row["detector"]]=float(row["score"])
    for prefix in ("W","L"):
        docs=[json.loads(p.read_text()) for p in sorted((ROOT/"judgments").glob(prefix+"*.codex-masked.json"))]
        values={}
        for d in docs:
            name=d["id"]
            passing=[]
            for r in d["entries"].values():
                scores=probabilities[name,r["variant"],d["generator"]]
                if r["gate"] and len(scores)==3:
                    passing.append(scores)
            values[name]=passing
        coverage=[sum(any(all(x<t for x in option.values()) for option in options)
                      for options in values.values()) for t in THRESHOLDS]
        print(prefix,len(values),dict(zip(THRESHOLDS,coverage)),
              "at least one fidelity pass:",sum(bool(v) for v in values.values()))

if __name__=="__main__":
    main()
