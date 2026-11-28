#!/usr/bin/env python3
"""Apply a narrow exact-value fixture to all eligible passages."""
import argparse
import csv
import json
from pathlib import Path
import re

FIXTURES = {
    "H4":[re.escape(r"$$\bar{x}=\frac{1}{n}\sum_{i=1}^n x_i.$$"), re.escape("$n=0$")],
    "U3":[r"\$\$q_t=\(R_t-R_0\)/R_0\.\$\$",r"\$R_0=0\$",r"\b30\s*min\b"],
    "W2":[r"\b57 of 60\b",r"\b54 of 60\b"],
    "W4":[r"\b14\s+weekdays\b",r"\b11[–-]16\b",r"\b7[–-]11\b",r"Noor.{0,12}2016",r"Chen.{0,12}2019"],
    "L1":[r"\b8\s*min(?:utes)?\b",r"\b7\s*min(?:utes)?\b",r"\b6[–-]10\s*min(?:utes)?\b",r"\b5[–-]9\s*min(?:utes)?\b"],
    "L4":[r"\b5\.2\b",r"\b4\.8\b",r"\b4\.1[–-]6\.3\b",r"\b3\.8[–-]5\.9\b",r"Mora.{0,12}2013",r"Elmi.{0,12}2018"],
}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("generations", type=Path)
    p.add_argument("output", type=Path)
    a=p.parse_args()
    with a.output.open("w") as f:
        writer=csv.DictWriter(f,["id","variant","model_alias","repeat","match","missing_patterns"])
        writer.writeheader()
        for file in sorted(a.generations.glob("*.json")):
            doc=json.loads(file.read_text())
            if doc["id"] not in FIXTURES:
                continue
            missing=[rule for rule in FIXTURES[doc["id"]] if not re.search(rule,doc["text"])]
            writer.writerow({k:doc[k] for k in ("id","variant","model_alias","repeat")} |
                            {"match":int(not missing),"missing_patterns":json.dumps(missing,ensure_ascii=False)})
if __name__=="__main__":
    main()
