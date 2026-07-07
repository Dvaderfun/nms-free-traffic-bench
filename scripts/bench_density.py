"""Per-frame postprocess-vs-density measurement: all 8 models, CSV output."""
import csv, glob, os, sys, time
import cv2
from ultralytics import YOLO

W_DIR, IMG_DIR, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
paths = sorted(glob.glob(os.path.join(IMG_DIR, "*.jpg")))
step = max(1, len(paths) // 500)
paths = paths[::step][:500]
frames = [(os.path.basename(p), cv2.imread(p)) for p in paths]
frames = [(n, f) for n, f in frames if f is not None]
print(f"loaded {len(frames)}", flush=True)

rows = []
for wf in sorted(glob.glob(os.path.join(W_DIR, "*.pt"))):
    name = os.path.basename(wf).replace("-best.pt", "")
    m = YOLO(wf)
    for _, f in frames[:30]:
        m.predict(f, imgsz=640, half=True, device=0, verbose=False)
    for fn, f in frames:
        r = m.predict(f, imgsz=640, half=True, device=0, verbose=False)[0]
        rows.append([name, fn, len(r.boxes), round(r.speed["preprocess"], 4),
                     round(r.speed["inference"], 4), round(r.speed["postprocess"], 4)])
    print(name, "done", flush=True)
    del m

with open(OUT, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["model", "frame", "detections", "pre_ms", "inf_ms", "post_ms"])
    w.writerows(rows)
print("ALL DONE", flush=True)
