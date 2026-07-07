"""Pareto plot: test mAP50-95 vs mean batch-1 latency across 3 platforms."""
import json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MAP = {"v8n": .548, "v10n": .494, "v11n": .551, "v26n": .505,
       "v8s": .572, "v10s2": .508, "v11s": .514, "v26s": .565}
LABEL = {"v8n": "v8n", "v10n": "v10n", "v11n": "11n", "v26n": "26n",
         "v8s": "v8s", "v10s2": "v10s", "v11s": "11s", "v26s": "26s"}
NMS_FREE = {"v10n", "v10s2", "v26n", "v26s"}
PLATFORMS = [("bench-rtx2080.json", "RTX 2080", "o"),
             ("bench-rtx3070.json", "RTX 3070", "s"),
             ("bench-a2000m.json", "A2000 Mobile", "^")]

fig, ax = plt.subplots(figsize=(7, 4.5), dpi=300)
for fn, name, marker in PLATFORMS:
    d = json.load(open(f"../results/bench/{fn}"))
    for k, m in MAP.items():
        lat = d[k]["total_mean_ms"]
        c = "#d62728" if k in NMS_FREE else "#1f77b4"
        ax.scatter(lat, m, marker=marker, c=c, s=46, alpha=.85,
                   edgecolors="black", linewidths=.4)
        ax.annotate(LABEL[k], (lat, m), fontsize=6.5,
                    xytext=(3, 3), textcoords="offset points")
handles = [plt.Line2D([], [], marker=mk, color="gray", ls="", label=nm)
           for _, nm, mk in PLATFORMS]
handles += [plt.Line2D([], [], marker="o", color=c, ls="", label=l)
            for c, l in [("#1f77b4", "NMS-based (v8, 11)"), ("#d62728", "NMS-free (v10, 26)")]]
ax.legend(handles=handles, fontsize=7, loc="lower right")
ax.set_xlabel("Mean end-to-end latency, ms (batch=1, FP16, 640 px)")
ax.set_ylabel("mAP50-95 (UA-DETRAC test)")
ax.grid(alpha=.3)
fig.tight_layout()
fig.savefig("pareto.png")
print("saved")
