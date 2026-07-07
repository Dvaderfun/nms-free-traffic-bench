# Final test-split metrics (best.pt, UA-DETRAC test: 10 719 images / 54 089 instances)

| Model    | P     | R     | mAP50 | mAP50-95 |
|----------|-------|-------|-------|----------|
| YOLOv8n  | 0.776 | 0.692 | 0.753 | 0.548 |
| YOLOv10n | 0.739 | 0.642 | 0.691 | 0.494 |
| YOLO11n  | 0.797 | 0.687 | 0.738 | 0.551 |
| YOLO26n  | 0.645 | 0.671 | 0.676 | 0.505 |
| YOLOv8s  | 0.775 | 0.730 | 0.775 | 0.572 |
| YOLOv10s | 0.672 | 0.697 | 0.710 | 0.508 |
| YOLO11s  | 0.677 | 0.673 | 0.695 | 0.514 |
| YOLO26s  | 0.826 | 0.728 | 0.786 | 0.565 |

Val-queue order: PC1 v10n,v8n,v11n,v10s,v26n (val1.log); PC2 v8s,v11s,v26s (val2.log).
Observation: models whose best.pt came from an early epoch (11s @9, 10s/26n @15) generalize
worse on test; late-best models (v8s @23, v26s @22) hold up. 26s is the top NMS-free result,
2nd overall — the accuracy gap vs v8s nearly closes at small scale on unseen sequences.
best.pt weights of all 8 runs backed up in results/weights/ (not committed - see .gitignore).
