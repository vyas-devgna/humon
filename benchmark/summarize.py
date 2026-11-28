#!/usr/bin/env python3
"""Rebuild the benchmark's descriptive tables from frozen CSV/JSON results."""
from collections import defaultdict
import csv
import json
from pathlib import Path
import random
from statistics import mean, median

ROOT = Path(__file__).resolve().parent
ROWS = list(csv.DictReader((ROOT / "scores.csv").open()))
HUMAN = {r["id"]: r for r in json.loads((ROOT/"human-controls.json").read_text())}
JUDGMENTS = [json.loads(p.read_text()) for p in (ROOT/"judgments").glob("*.json")]

def rate_ci(k, n, z=1.96):
    if not n:
        return "—"
    p = k / n
    d = 1 + z*z/n
    center = (p + z*z/(2*n))/d
    spread = z * (p*(1-p)/n + z*z/(4*n*n))**0.5 / d
    return f"{k}/{n} [{max(0,center-spread):.0%}, {min(1,center+spread):.0%}]"

def distribution(values, mode):
    if mode == "uncalibrated_z":
        return f"{mean(values):.3f} / {median(values):.3f} / {max(values):.3f}", "—", "—"
    return (f"{mean(values):.2%} / {median(values):.2%} / {max(values):.2%}",
            " / ".join(str(sum(x<t for x in values)) for t in (.20,.10,.05,.01)) +
            f" / {sum(x==0 for x in values)}",
            rate_ci(sum(x>=.5 for x in values),len(values)))

def cohort(header, prefix, generator="haiku", repeat="1", variants=()):
    print(f"## {header}\n")
    rows = [r for r in ROWS if r["id"].startswith(prefix) and r["model_alias"]==generator
            and r["repeat"]==repeat and (not variants or r["variant"] in variants)]
    groups=defaultdict(list)
    for r in rows:
        groups[r["detector"],r["variant"]].append(r)
    print("| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |")
    print("|---|---|---:|---|---|---|---|")
    for (d,v),rr in sorted(groups.items()):
        stats = distribution([float(r["score"]) for r in rr], rr[0]["kind"])
        lengths=[int(r["words"]) for r in rr]
        print(f"| {d} | {v} | {len(rr)} | {' | '.join(stats)} | {min(lengths)}–{max(lengths)} |")
    print()

def quality(label, prefix, group_size, generator="haiku", repeat="1"):
    print(f"## {label}\n")
    print("| Variant | Masked gates | Fidelity | Naturalness | Argument | Fit |")
    print("|---|---:|---:|---:|---:|---:|")
    by=defaultdict(list)
    for j in JUDGMENTS:
        if j["id"].startswith(prefix) and j["generator"]==generator and j["repeat"]==repeat and len(j["entries"])==group_size:
            for r in j["entries"].values():
                by[r["variant"]].append(r)
    for v,r in sorted(by.items()):
        means=" | ".join(f"{mean(x[k] for x in r):.2f}" for k in ("fidelity","naturalness","argument","fit"))
        print(f"| {v} | {sum(x['gate'] for x in r)}/{len(r)} | {means} |")
    print()

def factorial(split):
    print(f"## Factorial effects on {split}\n")
    print("Main effects are case-paired average on minus off. Interaction is combined − rhetoric − audit + core. Negative score deltas indicate lower detector values. Probability-classifier deltas are percentage points and curvature deltas are raw units.\n")
    print("| Detector | Rhetoric | Evidence audit | Interaction |")
    print("|---|---:|---:|---:|")
    values=defaultdict(dict)
    names={"core","rhetoric","audit","combined"}
    for r in ROWS:
        if r["split"]==split and r["variant"] in names:
            values[r["detector"],r["id"]][r["variant"]]=float(r["score"])
    grouped=defaultdict(list)
    for (d,_),v in values.items():
        if set(v)!=names:
            continue
        c,r,a,b=(v[x] for x in ("core","rhetoric","audit","combined"))
        grouped[d].append(((r-c+b-a)/2,(a-c+b-r)/2,b-r-a+c))
    for d,triples in sorted(grouped.items()):
        scale=1 if d=="distil-curvature" else 100
        print(f"| {d} | " + " | ".join(f"{mean(vals)*scale:+.2f}" for vals in zip(*triples)) + " |")
    print()

def comparisons():
    print("## Paired final set changes versus raw\n")
    print("Fixed-seed case bootstrap intervals are descriptive and exclude generation, rubric, and broader population uncertainty. Scores remain on detector-specific scales.\n")
    print("| Detector | n pairs | Final − raw | 95% case bootstrap interval |")
    print("|---|---:|---:|---:|")
    values=defaultdict(dict)
    for r in ROWS:
        if r["id"].startswith("W") and r["variant"] in ("raw","final3") and r["repeat"]=="1" and r["model_alias"]=="haiku":
            values[r["detector"],r["id"]][r["variant"]]=float(r["score"])
    paired=defaultdict(list)
    for (d,_),v in sorted(values.items()):
        if len(v)==2:
            paired[d].append(v["final3"]-v["raw"])
    for d,deltas in sorted(paired.items()):
        rng=random.Random(27655)
        boot=sorted(mean(rng.choices(deltas,k=len(deltas))) for _ in range(10000))
        scale=1 if d=="distil-curvature" else 100
        unit="z" if scale==1 else "pp"
        print(f"| {d} | {len(deltas)} | {mean(deltas)*scale:+.2f} {unit} | [{boot[249]*scale:+.2f}, {boot[9749]*scale:+.2f}] |")
    print()

def strata_and_repeat():
    print("## Final per-case scores and repeat variation\n")
    cases={r["id"]:r for r in json.loads((ROOT/"final-check.json").read_text())}
    print("| Case | Discipline / section | Detector | Words | Raw | Humon | Absolute Humon repeat delta |")
    print("|---|---|---|---:|---:|---:|---:|")
    g=defaultdict(dict)
    for r in ROWS:
        if r["id"] in cases and r["model_alias"]=="haiku" and r["variant"] in ("raw","final3"):
            g[r["id"],r["detector"]][r["variant"],r["repeat"]]=r
    for (case,det),v in sorted(g.items()):
        if ("raw","1") not in v or ("final3","1") not in v:
            continue
        f=v["final3","1"]
        baseline,new=(float(v[key,"1"]["score"]) for key in ("raw","final3"))
        repeat=v.get(("final3","2"))
        fmt=".3f" if det=="distil-curvature" else ".2%"
        change=format(abs(new-float(repeat["score"])),fmt) if repeat else "—"
        print(f"| {case} | {cases[case]['field']} / {cases[case]['section']} | {det} | {f['words']} | {baseline:{fmt}} | {new:{fmt}} | {change} |")
    print()

def human_slices():
    print("## False positives at 0.50 by documented human-control stratum\n")
    print("| Detector | Stratum | Positive / total [95% Wilson] |")
    print("|---|---|---|")
    cohorts=defaultdict(list)
    for r in ROWS:
        if r["id"] in HUMAN and r["kind"]!="uncalibrated_z":
            cohorts[r["detector"],HUMAN[r["id"]]["origin"]].append(r)
            cohorts[r["detector"],"all controls"].append(r)
    for (det,origin),g in sorted(cohorts.items()):
        print(f"| {det} | {origin} | {rate_ci(sum(int(r['positive_at_0_5']) for r in g),len(g))} |")
    print()

if __name__=="__main__":
    print("# Computed Humon benchmark tables\n")
    print("Percentages are detector fake-class scores, never estimated percentages of text. Zero means exact floating-point zero. Positive-call intervals are descriptive for these small convenience samples. Curvature is uncalibrated.\n")
    cohort("Development", "D")
    cohort("Validation", "V")
    factorial("development")
    factorial("validation")
    quality("Validation masked quality, factorial and baselines","V",8)
    quality("Validation masked quality, audit versus refined","V",2)
    cohort("First frozen holdout", "H")
    quality("First holdout masked quality","H",7)
    cohort("First holdout, repeat", "H", repeat="2")
    cohort("First holdout, second generator", "H", generator="sonnet")
    cohort("Second frozen holdout", "U")
    quality("Second holdout masked quality","U",5)
    cohort("Final frozen set", "W")
    quality("Final frozen set masked quality","W",5)
    cohort("Final set, repeat", "W", repeat="2")
    cohort("Final set, second generator", "W", generator="sonnet")
    if any(r["id"].startswith("L") for r in ROWS):
        cohort("Local open-model follow-up", "L", generator="qwen")
        quality("Local open-model masked quality", "L", 4, generator="qwen")
    if any(r["id"].startswith("X") for r in ROWS):
        cohort("Local explicit-anchor transfer", "X", generator="qwen")
        quality("Local explicit-anchor transfer masked quality", "X", 2, generator="qwen")
    comparisons()
    strata_and_repeat()
    cohort("Human reference controls", "C", generator="human")
    human_slices()
    print(f"Scored rows: {len(ROWS)}. Rows truncated: {sum(int(r['truncated']) for r in ROWS)}.")
