"""score2.py OUT.csv RUNDIR... : local detectors + stylometrics on arm outputs and human originals.
No text leaves the machine. Detectors: desklib v1.01 (pinned), fakespot roberta (pinned)."""
import csv, json, re, sys, glob, os
from pathlib import Path
import torch
from transformers import (AutoConfig, AutoModel, AutoModelForSequenceClassification,
                          AutoTokenizer, PreTrainedModel)

torch.set_num_threads(4)
BENCH = Path(__file__).parent
SPECS = {
    "desklib": ("desklib/ai-text-detector-v1.01", "5fdea974cd4287c61674951ec78803aa274e2fb7", 768),
    "fakespot": ("fakespot-ai/roberta-base-ai-text-detection-v1", "f9cdb14d1f8b105f597d80fa7b56f20c6ea0e9db", 512),
}

class Desklib(PreTrainedModel):
    config_class = AutoConfig
    def __init__(self, config):
        super().__init__(config)
        self.model = AutoModel.from_config(config)
        self.classifier = torch.nn.Linear(config.hidden_size, 1)
        self.post_init()
    def forward(self, input_ids, attention_mask):
        h = self.model(input_ids=input_ids, attention_mask=attention_mask).last_hidden_state
        m = attention_mask.unsqueeze(-1)
        return self.classifier((h * m).sum(1) / m.sum(1).clamp_min(1))

HEDGES = r"\b(may|might|could|possibly|perhaps|likely|unlikely|suggests?|suggested|appears?|seems?|indicates?|tentative(ly)?|potentially|probably|relatively|somewhat|approximately|about|around)\b"
BOOST = r"\b(clearly|demonstrates?|demonstrated|shows?|showed|definitely|certainly|undoubtedly|significantly|strongly|crucial(ly)?|critical(ly)?|essential|vital|key|robust(ly)?|substantial(ly)?|notably|importantly)\b"
EVAL = r"\b(crucial|pivotal|comprehensive|novel|valuable|insights?|highlight(s|ed|ing)?|underscor(e|es|ed|ing)|pave[sd]? the way|landscape|delv(e|es|ed|ing)|intricate|nuanced|multifaceted|robust|holistic|leverag(e|es|ed|ing)|foster(s|ed|ing)?|shed(s)? light|valuable|notably|furthermore|moreover|additionally|overall)\b"

def feats(t):
    words = re.findall(r"\b[\w]+(?:[-'][\w]+)*\b", t)
    lw = [w.lower() for w in words]
    sents = [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(\[])", t.strip()) if s.strip()]
    sl = [len(re.findall(r"\b\w+\b", s)) for s in sents]
    n = max(1, len(words)); k = 1000 / n
    win = 50
    mattr = (sum(len(set(lw[i:i + win])) / win for i in range(len(lw) - win + 1)) / max(1, len(lw) - win + 1)) if len(lw) > win else len(set(lw)) / n
    mean = sum(sl) / max(1, len(sl)); sd = (sum((x - mean) ** 2 for x in sl) / max(1, len(sl))) ** .5
    return dict(words=len(words), sents=len(sl), sl_mean=round(mean, 1), sl_cv=round(sd / mean, 2) if mean else 0,
                mattr50=round(mattr, 3), hedge_pk=round(len(re.findall(HEDGES, t, re.I)) * k, 1),
                boost_pk=round(len(re.findall(BOOST, t, re.I)) * k, 1), eval_pk=round(len(re.findall(EVAL, t, re.I)) * k, 1),
                dash_pk=round((t.count("—") + t.count(" – ")) * k, 1),
                we_pk=round(sum(w in ("we", "our", "us") for w in lw) * k, 1),
                this_study_pk=round(len(re.findall(r"\b(this|the present|our) (study|paper|work|research|article|analysis)\b", t, re.I)) * k, 1))

def main():
    out = Path(sys.argv[1]); rundirs = sys.argv[2:]
    rows = []
    for x in json.load(open(BENCH / "cases-human.json")):
        rows.append(dict(id=x["id"], split=x["split"], section=x["section"], arm="human", run="ref", text=x["human"]))
    for rd in rundirs:
        for arm_dir in sorted(glob.glob(f"{rd}/*/")):
            f = Path(arm_dir) / "outputs.json"
            if not f.exists(): continue
            arm = Path(arm_dir).name; run = Path(rd).name
            for i, t in json.load(open(f)).items():
                rows.append(dict(id=i, split="", section="", arm=arm, run=run, text=t if isinstance(t, str) else json.dumps(t)))
    for name, (repo, rev, lim) in SPECS.items():
        tok = AutoTokenizer.from_pretrained(repo, revision=rev, local_files_only=True)
        model = (Desklib if name == "desklib" else AutoModelForSequenceClassification).from_pretrained(repo, revision=rev, local_files_only=True).eval()
        for r in rows:
            enc = tok(r["text"], truncation=True, max_length=lim, return_tensors="pt")
            with torch.inference_mode():
                if name == "desklib":
                    v = model(enc.input_ids, enc.attention_mask).sigmoid().item()
                else:
                    v = model(**enc).logits.softmax(-1)[0, 1].item()
            r[name] = round(v, 4)
            r[name + "_trunc"] = int(len(tok.encode(r["text"])) > lim)
        del model
    for r in rows: r.update(feats(r["text"]))
    keys = [k for k in rows[0] if k != "text"]
    with out.open("w") as h:
        w = csv.DictWriter(h, keys, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    print("scored", len(rows))

if __name__ == "__main__":
    main()
