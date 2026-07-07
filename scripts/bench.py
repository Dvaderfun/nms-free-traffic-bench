"""Latency benchmark: batch=1, FP16, 640px, N preloaded test images per model.

Usage: python bench.py <weights_dir> <test_images_dir> <out_json>
Measures per-frame wall time (pre+inference+post, no disk I/O) and
ultralytics' stage breakdown. Writes JSON summary per model.
"""
import glob, json, os, statistics as st, sys, time

import cv2
from ultralytics import YOLO

W_DIR, IMG_DIR, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
N_IMAGES = 500
N_WARMUP = 50

paths = sorted(glob.glob(os.path.join(IMG_DIR, "*.jpg")))
step = max(1, len(paths) // N_IMAGES)
paths = paths[::step][:N_IMAGES]
frames = [cv2.imread(p) for p in paths]
frames = [f for f in frames if f is not None]
print(f"loaded {len(frames)} frames", flush=True)

results = {}
for wf in sorted(glob.glob(os.path.join(W_DIR, "*.pt"))):
    name = os.path.basename(wf).replace("-best.pt", "")
    model = YOLO(wf)
    for f in frames[:N_WARMUP]:
        model.predict(f, imgsz=640, half=True, device=0, verbose=False)
    totals, stages = [], {"preprocess": [], "inference": [], "postprocess": []}
    for f in frames:
        t0 = time.perf_counter()
        r = model.predict(f, imgsz=640, half=True, device=0, verbose=False)
        totals.append((time.perf_counter() - t0) * 1000)
        for k in stages:
            stages[k].append(r[0].speed[k])
    totals_sorted = sorted(totals)
    results[name] = {
        "n": len(totals),
        "total_mean_ms": round(st.mean(totals), 3),
        "total_median_ms": round(st.median(totals), 3),
        "total_p95_ms": round(totals_sorted[int(len(totals) * 0.95)], 3),
        "total_std_ms": round(st.pstdev(totals), 3),
        "fps_mean": round(1000 / st.mean(totals), 1),
        **{f"{k}_mean_ms": round(st.mean(v), 3) for k, v in stages.items()},
        **{f"{k}_p95_ms": round(sorted(v)[int(len(v) * 0.95)], 3) for k, v in stages.items()},
    }
    print(f"{name} done: mean {results[name]['total_mean_ms']} ms, "
          f"fps {results[name]['fps_mean']}", flush=True)
    del model

with open(OUT, "w") as fh:
    json.dump(results, fh, indent=1)
print("ALL DONE", flush=True)
