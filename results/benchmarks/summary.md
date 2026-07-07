# Latency benchmark — desktop platforms (batch=1, FP16, 640px, 500 test frames, warmup 50)

Per-frame wall time = preprocess+inference+postprocess on preloaded frames (no disk I/O).
Raw JSON: results/bench/bench-rtx2080.json, bench-rtx3070.json. Script: bench.py (schtasks, GPU idle).

## RTX 2080
| Model | mean ms | median | p95 | std | FPS | inf ms | post ms |
|-------|--------|--------|-----|-----|-----|--------|---------|
| v8n  | 9.90  | 8.30  | 16.03 | 3.50 | 101.1 | 7.41  | 1.33 |
| v10n | 9.98  | 8.45  | 17.01 | 3.14 | 100.2 | 8.41  | 0.38 |
| v11n | 12.13 | 10.39 | 19.97 | 4.10 | 82.4  | 9.65  | 1.27 |
| v26n | 14.22 | 12.74 | 22.43 | 4.71 | 70.3  | 12.52 | 0.44 |
| v8s  | 9.78  | 8.69  | 15.79 | 3.26 | 102.3 | 7.35  | 1.27 |
| v10s | 10.72 | 9.14  | 17.75 | 3.47 | 93.3  | 9.13  | 0.40 |
| v11s | 11.94 | 10.44 | 19.85 | 3.88 | 83.8  | 9.59  | 1.21 |
| v26s | 12.88 | 10.91 | 21.14 | 4.08 | 77.7  | 11.28 | 0.39 |

## RTX 3070
| Model | mean ms | median | p95 | std | FPS | inf ms | post ms |
|-------|--------|--------|-----|-----|-----|--------|---------|
| v8n  | 6.78 | 6.71 | 7.27  | 0.34 | 147.6 | 5.00 | 0.86 |
| v10n | 7.63 | 7.56 | 8.15  | 0.30 | 131.1 | 6.41 | 0.26 |
| v11n | 8.48 | 8.36 | 9.28  | 0.45 | 117.9 | 6.66 | 0.86 |
| v26n | 9.20 | 9.12 | 9.66  | 0.33 | 108.7 | 7.99 | 0.26 |
| v8s  | 6.75 | 6.72 | 7.24  | 0.27 | 148.1 | 4.99 | 0.84 |
| v10s | 7.81 | 7.67 | 8.60  | 0.38 | 128.0 | 6.61 | 0.26 |
| v11s | 8.62 | 8.55 | 9.32  | 0.36 | 116.1 | 6.80 | 0.87 |
| v26s | 9.37 | 9.24 | 10.20 | 0.40 | 106.7 | 8.14 | 0.26 |

## Key observations (for Results/Discussion)
1. NMS-free postprocess is ~3x cheaper and near-constant: v10/26 post ≈ 0.26-0.44 ms vs
   0.84-1.33 ms for NMS-based v8/11 — confirms the deterministic-latency claim.
2. But total latency is dominated by inference: v26 heads are heavier, so v8 still wins
   end-to-end on desktop GPUs. All 8 models comfortably real-time (70-148 FPS).
3. n vs s latency is nearly identical at batch=1 on desktop GPUs — launch-overhead-bound,
   GPU underutilized. Expect A2000 Mobile (35-60W) to actually separate the size classes.
4. 2080 shows much higher jitter (std 3-5 ms, p95 ~2x median) than 3070 (std 0.3-0.5 ms) —
   older arch + possibly clocks; worth a footnote.
Pending: same run on SLS1 (RTX A2000 Mobile 4GB) when it is back online.

## RTX A2000 Mobile (SLS1, laptop)
| Model | mean ms | median | p95 | std | FPS | inf ms | post ms |
|-------|--------|--------|-----|-----|-----|--------|---------|
| v8n  | 14.69 | 14.64 | 18.61 | 2.33 | 68.1 | 9.95  | 1.74 |
| v10n | 17.01 | 16.86 | 21.44 | 2.64 | 58.8 | 12.98 | 0.61 |
| v11n | 16.37 | 15.45 | 24.10 | 3.70 | 61.1 | 11.98 | 1.61 |
| v26n | 18.76 | 16.79 | 26.89 | 8.49 | 53.3 | 15.28 | 0.59 |
| v8s  | 12.66 | 11.88 | 16.92 | 2.59 | 79.0 | 8.64  | 1.50 |
| v10s | 14.76 | 13.48 | 21.11 | 3.12 | 67.7 | 11.65 | 0.54 |
| v11s | 18.56 | 17.94 | 25.39 | 4.19 | 53.9 | 13.82 | 1.79 |
| v26s | 19.73 | 17.84 | 31.96 | 7.90 | 50.7 | 16.20 | 0.63 |

A2000M notes: all 8 models still real-time (>=50 FPS @ 25fps camera feeds -> 2x headroom).
NMS-free postprocess advantage holds (~0.6 vs ~1.5-1.8 ms). Oddity: v8s measured slightly
faster than v8n (likely clock/thermal state); n/s classes separate less than expected.
Figure: figures/pareto.png (test mAP50-95 vs mean latency, 3 platforms).
