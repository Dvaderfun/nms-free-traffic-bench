# Training protocol
Identical for all eight models (ultralytics 8.4.90, PyTorch 2.11+cu128):

    yolo detect train data=configs/detrac.yaml model=<weights>.pt \
        epochs=30 batch=16 imgsz=640 device=0 workers=4 seed=0

COCO-pretrained starting weights: yolov8n/s.pt, yolov10n/s.pt, yolo11n/s.pt, yolo26n/s.pt.
Default Ultralytics augmentation; best.pt (highest val mAP50-95) used for all evaluation.

# Test evaluation
    yolo detect val data=configs/detrac.yaml model=runs/<run>/weights/best.pt split=test imgsz=640 batch=16

# Per-sequence evaluation (for bootstrap CIs)
Generate one data yaml per test sequence (val: pointing to a txt list of that
sequence's frames) and run `yolo detect val` per model x sequence; see scripts/bootstrap_ci.py.
