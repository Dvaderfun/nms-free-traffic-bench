# Training matrix — final metrics (UA-DETRAC, 30 epochs, batch=16, imgsz=640, seed=0)

Last-epoch validation metrics from results.csv (raw CSVs in results/raw/).
"best" = best mAP50-95 checkpoint epoch (ultralytics keeps best.pt).

| Model    | mAP50  | mAP50-95 | P      | R      | best 50-95 (@ep) |
|----------|--------|----------|--------|--------|------------------|
| YOLOv8n  | 0.7311 | 0.5862   | 0.8208 | 0.6775 | 0.6042 @15 |
| YOLOv10n | 0.6619 | 0.5256   | 0.7760 | 0.5974 | 0.5688 @15 |
| YOLO11n  | 0.6984 | 0.5600   | 0.8427 | 0.6321 | 0.5862 @18 |
| YOLO26n  | 0.7018 | 0.5503   | 0.7848 | 0.6726 | 0.5950 @15 |
| YOLOv8s  | 0.7716 | 0.6114   | 0.8704 | 0.7109 | 0.6319 @23 |
| YOLOv10s | 0.7141 | 0.5772   | 0.8415 | 0.6548 | 0.6153 @15 |
| YOLO11s  | 0.7343 | 0.5955   | 0.8717 | 0.6909 | 0.6107 @9  |
| YOLO26s  | 0.7225 | 0.5855   | 0.8545 | 0.6525 | 0.6088 @22 |

Runs: PC1 (RTX 2080) v8n/v10n/v11n/v26n/v10s2; PC2 (RTX 3070) v8s/v11s/v26s.
Next: (1) evaluate best.pt of each on held-out test split; (2) 3-platform latency benchmark.
