"""Fig 2: post-processing latency vs detections per frame, NMS vs NMS-free."""
import csv, statistics as st
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rows = list(csv.DictReader(open("../results/bench/density-rtx3070.csv")))
NMS_FREE = {"v10n", "v10s2", "v26n", "v26s"}
fam = lambda m: "NMS-free (v10, 26)" if m in NMS_FREE else "NMS-based (v8, 11)"
binned = defaultdict(lambda: defaultdict(list))
for r in rows:
    binned[fam(r["model"])][min(int(r["detections"]) // 3 * 3, 15)].append(float(r["post_ms"]))

fig, ax = plt.subplots(figsize=(6.5, 3.8), dpi=300)
for name, color in [("NMS-based (v8, 11)", "#1f77b4"), ("NMS-free (v10, 26)", "#d62728")]:
    xs = sorted(binned[name])
    mean = [st.mean(binned[name][x]) for x in xs]
    p95 = [sorted(binned[name][x])[int(len(binned[name][x]) * .95)] for x in xs]
    ax.plot(xs, mean, "-o", color=color, ms=4, label=f"{name} — mean")
    ax.plot(xs, p95, "--", color=color, alpha=.55, label=f"{name} — p95")
ax.set_xlabel("Detections per frame")
ax.set_ylabel("Post-processing time, ms")
ax.set_ylim(bottom=0)
ax.grid(alpha=.3)
ax.legend(fontsize=7.5)
fig.tight_layout()
fig.savefig("density.png")
print("saved")
