# NMS-Free Traffic Bench

**Same-protocol benchmark of NMS-based (YOLOv8, YOLO11) and NMS-free (YOLOv10, YOLO26) detectors for traffic surveillance** — accuracy on UA-DETRAC plus stage-level latency on three consumer GPUs.

Companion repository for the paper *"Comparative Evaluation of NMS-Free and NMS-Based YOLO Detectors for Vehicle Detection in Traffic-Flow Estimation Pipelines"* (Dermenzhy, 2026, submitted).

<p align="center"><img src="figures/pareto.png" width="640" alt="Accuracy-latency Pareto front"></p>

## TL;DR

Eight detectors (YOLOv8/v10/11/26 × nano/small), one fine-tuning protocol (30 epochs, batch 16, 640 px, seed 0), sequence-level UA-DETRAC splits, evaluated on 10,719 unseen frames and timed on RTX 3070, RTX 2080, and RTX A2000 Mobile (batch=1, FP16, per-stage breakdown).

| Finding | Evidence |
|---|---|
| YOLOv8s and YOLO26s are **statistically tied** on accuracy (0.572 vs 0.565 mAP50-95) | paired sequence-level bootstrap, 95% CI of Δ [−0.054, +0.038] |
| YOLO26s **significantly outperforms** YOLOv10s and YOLO11s | Δ CIs [+0.002, +0.053] / [+0.002, +0.066] |
| NMS-free post-processing is **~3× cheaper and density-independent** | 1.8 vs 16.4 µs per detection (4,000 frame-model measurements) |
| **All eight models are real-time** down to a 40 W mobile GPU | ≥50 FPS on RTX A2000 Mobile |
| COCO leaderboard rankings **do not transfer** to fine-tuned traffic data | Tables in `results/` |

<p align="center"><img src="figures/density.png" width="560" alt="Post-processing cost vs scene density"></p>

## Repository layout

```
splits/        sequence-level train/val/test assignment (44/8/8 of the 60 annotated
               UA-DETRAC train sequences; deterministic, i mod 7 over sorted order)
configs/       dataset yaml template + exact training/eval commands
scripts/       latency benchmark, density-stratified timing, bootstrap CIs, figures
results/
  training/    raw ultralytics results.csv for all 8 runs + summary
  test-metrics.md          final test-split accuracy (best.pt)
  benchmarks/  per-model latency JSON for 3 GPUs + per-frame density CSV + summary
  per-sequence/ per-model per-sequence mAP50-95 (input for bootstrap CIs)
figures/       Pareto and density figures (300 dpi)
```

## Reproducing

1. **Data.** Download UA-DETRAC (CC-BY-4.0), e.g. the [HuggingFace mirror](https://huggingface.co/datasets/abhineet123/ua_detrac). Convert XML annotations to YOLO format; organize per `configs/detrac.yaml`; subsample train to every 5th frame. Use the sequence assignment from `splits/`.
2. **Train.** Commands in `configs/train.md` (ultralytics 8.4.90, PyTorch 2.11+cu128). One consumer GPU (8 GB) trains the full 8-model matrix overnight.
3. **Evaluate.** `yolo detect val ... split=test` with each run's `best.pt`; per-sequence CIs via `scripts/bootstrap_ci.py`.
4. **Latency.** `python scripts/bench.py <weights_dir> <test_images_dir> out.json` — 500 preloaded frames, 50 warm-up inferences, batch=1, FP16, per-stage timing. Density profile: `scripts/bench_density.py`.

## Hardware used

| Platform | GPU | Role |
|---|---|---|
| Desktop 1 | RTX 2080 8 GB | training + latency |
| Desktop 2 | RTX 3070 8 GB | training + latency + density profiling |
| Laptop | RTX A2000 Mobile 4 GB (35–60 W) | edge-tier latency |

## Citation

```bibtex
@article{dermenzhy2026nmsfree,
  author  = {Dermenzhy, Danylo},
  title   = {Comparative Evaluation of NMS-Free and NMS-Based YOLO Detectors
             for Vehicle Detection in Traffic-Flow Estimation Pipelines},
  year    = {2026},
  note    = {Submitted. Code and data: https://github.com/Dvaderfun/nms-free-traffic-bench}
}
```

## License

MIT for the code and measurement data in this repository. UA-DETRAC itself is distributed by its authors under CC-BY-4.0 — this repository contains **no dataset images or annotations**, only sequence lists and derived metrics.
