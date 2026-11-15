"""Pooled real-literature scores, false-positive spans and bootstrap intervals.

Reads the saved predictions in results/predictions/ and writes
results/tables/real99_pooled_before_after.csv and
results/tables/real99_bootstrap.csv. "Before" is the single pass of the
templated-only models over all 99 records; "after" pools the out-of-fold
predictions from the five paper-grouped mixing folds.

Usage: python scripts/pooled_scores.py [results_dir]
"""
import json, random, sys, os
import numpy as np, pandas as pd
from seqeval.metrics import classification_report

RES = sys.argv[1] if len(sys.argv) > 1 else "results"
PRED = os.path.join(RES, "predictions")
N_BOOT, SEED = 2000, 42

def load(fn):
    return [json.loads(l) for l in open(os.path.join(PRED, fn), encoding="utf-8")]

def gold_spans(rec):
    return {(s["start"], s["end"], s["label"]) for s in rec["spans"]}

def scores(recs):
    g = [[t[0] for t in r["tokens"]] for r in recs]
    p = [[t[1] for t in r["tokens"]] for r in recs]
    rep = classification_report(g, p, output_dict=True, zero_division=0)
    return rep

def micro_f1(recs):
    return scores(recs)["micro avg"]["f1-score"]

def boot(recs):
    rng = random.Random(SEED); vals = []
    for _ in range(N_BOOT):
        vals.append(micro_f1([recs[rng.randrange(len(recs))] for _ in recs]))
    return np.percentile(vals, 2.5), np.percentile(vals, 97.5)

real = {r["id"]: r for r in json.load(open("data/frozen/real99_v1.json", encoding="utf-8"))}
rows, brows = [], []
for model in ["SciBERT", "MatSciBERT"]:
    before = load(f"real99_single_{model}.jsonl")
    after = [r for k in range(1, 6) for r in load(f"mix_{model}_fold{k}.jsonl")]
    assert sorted(r["id"] for r in before) == sorted(r["id"] for r in after) == sorted(real)
    rb, ra = scores(before), scores(after)
    for ent in sorted(k for k in rb if k not in ("micro avg", "macro avg", "weighted avg")) + ["micro avg"]:
        b, a = rb[ent], ra[ent]
        rows.append({"model": model, "entity": "MICRO_AVG" if ent == "micro avg" else ent, "support": int(b["support"]),
                     "P_before": b["precision"], "R_before": b["recall"], "F1_before": b["f1-score"],
                     "P_after": a["precision"], "R_after": a["recall"], "F1_after": a["f1-score"],
                     "delta_F1": a["f1-score"] - b["f1-score"]})
    for stage, recs in [("before", before), ("after", after)]:
        fp = sum((s["start"], s["end"], s["label"]) not in gold_spans(real[r["id"]]) for r in recs for s in r["pred_spans"])
        lo, hi = boot(recs)
        brows.append({"model": model, "stage": stage, "micro_f1": micro_f1(recs), "ci_low": lo, "ci_high": hi,
                      "false_positive_spans": fp})

pd.DataFrame(rows).to_csv(os.path.join(RES, "tables", "real99_pooled_before_after.csv"), index=False)
pd.DataFrame(brows).to_csv(os.path.join(RES, "tables", "real99_bootstrap.csv"), index=False)
print(pd.DataFrame(brows).round(3).to_string(index=False))
