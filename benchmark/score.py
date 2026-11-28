#!/usr/bin/env python3
"""Score local text using pinned public checkpoints. No text is uploaded."""
import argparse
import csv
import json
from pathlib import Path
import re

import torch
from transformers import (AutoConfig, AutoModel, AutoModelForCausalLM,
                          AutoModelForSequenceClassification, AutoTokenizer, PreTrainedModel)

SPECS = {
    "gpt2-roberta": ("openai-community/roberta-base-openai-detector", "6cba99c003b711c7fe94f8a3aa2be35a792cb6fa", 512, 0, "softmax"),
    "hc3-roberta": ("Hello-SimpleAI/chatgpt-detector-roberta", "d2b342c61775d5dd0221808a79983ed3b86ffd86", 512, 1, "softmax"),
    "desklib": ("desklib/ai-text-detector-v1.01", "5fdea974cd4287c61674951ec78803aa274e2fb7", 768, 0, "sigmoid"),
    "distil-curvature": ("distilbert/distilgpt2", "2290a62682d06624634c1f46a6ad5be0f47f38aa", 768, 0, "uncalibrated_z"),
}

class Desklib(PreTrainedModel):
    config_class = AutoConfig

    def __init__(self, config):
        super().__init__(config)
        self.model = AutoModel.from_config(config)
        self.classifier = torch.nn.Linear(config.hidden_size, 1)
        self.post_init()

    def forward(self, input_ids, attention_mask):
        hidden = self.model(input_ids=input_ids, attention_mask=attention_mask).last_hidden_state
        mask = attention_mask.unsqueeze(-1)
        return self.classifier((hidden * mask).sum(1) / mask.sum(1).clamp_min(1))

def curvature(model, encoded):
    # Analytic conditional probability curvature with the same scoring and sampling LM.
    logits = model(**encoded).logits[0, :-1, :]
    labels = encoded.input_ids[0, 1:]
    logp = logits.log_softmax(-1)
    p = logp.exp()
    observed = logp.gather(-1, labels[:, None]).squeeze(-1)
    mu = (p * logp).sum(-1)
    variance = (p * logp.square()).sum(-1) - mu.square()
    return ((observed - mu).sum() / variance.sum().clamp_min(1e-12).sqrt()).item()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--generations", type=Path, required=True)
    parser.add_argument("--controls", type=Path)
    parser.add_argument("--models", nargs="+", choices=SPECS, default=list(SPECS))
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    torch.set_num_threads(4)
    if args.output.exists():
        with args.output.open() as handle:
            results = list(csv.DictReader(handle))
    else:
        results = []
    rows = [json.loads(p.read_text()) for p in sorted(args.generations.glob("*.json"))]
    if args.controls and args.controls.exists():
        rows += json.loads(args.controls.read_text())
    existing = {(r["detector"], r["id"], r["variant"], r["model_alias"], r["repeat"]) for r in results}
    if not rows:
        raise SystemExit("No scoring inputs")
    for name in args.models:
        repo, revision, limit, index, kind = SPECS[name]
        targets = [r for r in rows if (name,r["id"],r["variant"],r["model_alias"],r["repeat"]) not in existing]
        if not targets:
            continue
        options = dict(revision=revision, local_files_only=args.offline, token=False)
        tokenizer = AutoTokenizer.from_pretrained(repo, **options)
        cls = {"softmax": AutoModelForSequenceClassification, "sigmoid": Desklib,
               "uncalibrated_z": AutoModelForCausalLM}[kind]
        model = cls.from_pretrained(repo, **options).eval()
        if kind == "softmax":
            expected = {"gpt2-roberta": "Fake", "hc3-roberta": "ChatGPT"}
            assert model.config.id2label[index] == expected[name]
        for row in targets:
            item = {k: row[k] for k in ("id", "split", "variant", "model_alias", "repeat")}
            tokens = len(tokenizer.encode(row["text"], verbose=False))
            encoded = tokenizer(row["text"], truncation=True, max_length=limit, return_tensors="pt")
            with torch.inference_mode():
                if kind == "uncalibrated_z":
                    value = curvature(model, encoded)
                elif kind == "sigmoid":
                    value = model(encoded.input_ids, encoded.attention_mask).sigmoid().item()
                else:
                    value = model(**encoded).logits.softmax(-1)[0, index].item()
            results.append(item | {"words": len(re.findall(r"\b[\w]+(?:[-’'][\w]+)*\b", row["text"])),
                                   "detector": name, "checkpoint": revision, "kind": kind,
                                   "tokens": tokens, "truncated": int(tokens > limit), "score": value,
                                   "positive_at_0_5": "" if kind == "uncalibrated_z" else int(value >= 0.5)})
        tmp = args.output.with_suffix(".tmp")
        with tmp.open("w") as handle:
            writer = csv.DictWriter(handle, results[0].keys())
            writer.writeheader()
            writer.writerows(results)
        tmp.replace(args.output)
        del model
        print(name, len(targets), "scored", flush=True)

if __name__ == "__main__":
    main()
