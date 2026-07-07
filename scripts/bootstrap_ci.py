"""Paired sequence-level bootstrap CIs for pairwise mAP50-95 differences.

Input: results/per-sequence/seq_map5095.json  ({"<model>|<sequence>": mAP50-95}).
"""
import json, random, sys

data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "results/per-sequence/seq_map5095.json"))
d = {tuple(k.split("|")): v for k, v in data.items()}
models = sorted({m for m, _ in d})
seqs = sorted({s for _, s in d})
random.seed(0)

def bootstrap(a, b, n=20000):
    pairs = [(d[(a, s)], d[(b, s)]) for s in seqs]
    diffs = sorted(
        sum(x - y for x, y in (random.choice(pairs) for _ in pairs)) / len(pairs)
        for _ in range(n)
    )
    return diffs[int(n * .025)], diffs[n // 2], diffs[int(n * .975)]

for i, a in enumerate(models):
    for b in models[i + 1:]:
        lo, med, hi = bootstrap(a, b)
        sig = "*" if lo > 0 or hi < 0 else " "
        print(f"{a:>6} - {b:<6} median {med:+.4f}  95% CI [{lo:+.4f}, {hi:+.4f}] {sig}")
