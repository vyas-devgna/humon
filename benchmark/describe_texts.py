#!/usr/bin/env python3
"""Descriptive surface features. No labels or writing targets are inferred."""
import argparse
import csv
import json
import re
from collections import defaultdict
from pathlib import Path
from statistics import mean, median, pstdev

WORD = re.compile(r"\b[^\W_]+(?:[-’'][^\W_]+)*\b")
END = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9])")
STOP = frozenset("a an the this these those that of for and or but to was were is are in on from at per with as it by".split())

def tokens(text):
    return [w.lower() for w in WORD.findall(text)]

def measures(doc):
    text = doc["text"]
    paragraphs = [p for p in re.split(r"\n\s*\n", text) if len(tokens(p)) > 4]
    sentences = [tokens(s) for p in paragraphs for s in END.split(p) if tokens(s)]
    words = tokens(text)
    pos = range(len(words)-39)
    windows = [len(set(words[i:i+40])) / 40 for i in pos]
    overlaps = []
    for a,b in zip(sentences,sentences[1:]):
        x,y = set(a)-STOP,set(b)-STOP
        if x or y:
            overlaps.append(len(x & y)/len(x | y))
    lengths = [len(s) for s in sentences]
    return {k:doc[k] for k in ("id","variant","split","model_alias","repeat")} | {
        "words":len(words),"paragraphs_of_5plus_words":len(paragraphs),
        "mean_word_chars":round(mean(map(len,words)),5),
        "mattr40":round(mean(windows),5) if windows else "",
        "median_sentence_words":median(lengths) if lengths else "",
        "sentence_length_sd":round(pstdev(lengths),5) if lengths else "",
        "adjacent_sentence_content_jaccard":round(mean(overlaps),5) if overlaps else "",
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--generations", type=Path, required=True)
    p.add_argument("--controls",type=Path,required=True)
    p.add_argument("--csv",type=Path,required=True)
    a=p.parse_args()
    docs=[json.loads(p.read_text()) for p in sorted(a.generations.glob("*.json"))]
    docs+=json.loads(a.controls.read_text())
    rows=[measures(d) for d in docs]
    with a.csv.open("w") as f:
        writer=csv.DictWriter(f,rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    strata=defaultdict(list)
    for row in rows:
        if row["variant"]=="human":
            strata["human convenience controls"].append(row)
        if row["id"].startswith("W") and row["model_alias"]=="haiku" and row["repeat"]=="1":
            if row["variant"] in {"raw","final3"}:
                strata[row["variant"]].append(row)
    cols=["words","mean_word_chars","mattr40","median_sentence_words","sentence_length_sd","adjacent_sentence_content_jaccard"]
    print("Group", "n", *cols, sep=" | ")
    for key,g in sorted(strata.items()):
        print(key,len(g),*(round(median(x[c] for x in g if x[c]!=""),3) for c in cols),sep=" | ")
if __name__=="__main__":
    main()
