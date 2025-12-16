# 🚗 Vehicle Detection from Traffic Camera Images (YOLOv8)

## Overview

This project implements a **production-style object detection pipeline** to detect and localize multiple vehicle types and road users from traffic surveillance images using **YOLOv8**.

The solution performs **multi-object detection**, predicting **bounding boxes, class labels, and confidence scores** for each object in an image.
The workflow mirrors industry practices used in **autonomous driving, traffic analytics, and intelligent transportation systems**.

---

## Problem Statement

Traffic camera images contain:

- Multiple vehicles per frame
- Mixed road users (cars, buses, trucks, pedestrians, cyclists)
- Varying object scales and perspectives

A standard image classification approach is insufficient.
This project addresses the problem using **single-stage real-time object detection**, enabling accurate localization and classification of all visible objects in a scene.

---

## Dataset

- **Images:** Traffic surveillance camera images
- **Annotations:** CSV file containing object labels and bounding boxes
  (`xmin, ymin, xmax, ymax`)
- **Properties:**

  - Multiple objects per image
  - Real-world traffic scenes
  - Class imbalance across vehicle categories

---

## Detected Classes

The model detects the following categories:

- articulated_truck
- bicycle
- bus
- car
- motorcycle
- motorized_vehicle
- non-motorized_vehicle
- pedestrian
- pickup_truck
- single_unit_truck
- work_van

---

## Technology Stack

- **Language:** Python
- **Framework:** PyTorch (Ultralytics YOLOv8)
- **Libraries:** `ultralytics`, `opencv-python`, `pandas`, `matplotlib`
- **Platform:** Windows 11 (CPU-based training)

---

## Project Structure

```
Part_1_Predicts_Type_Of_Vehicle/
├── dataset/                   # Raw images + CSV annotations
├── yolo_dataset/              # YOLO formatted dataset
│   ├── images/
│   │   ├── train/
│   │   └── val/
│   └── labels/
│       ├── train/
│       └── val/
├── utils/                     # Dataset preparation scripts
├── runs/
│   └── detect/
│       ├── train/
│       ├── train2/
│       └── train3/            # Final successful run
├── data.yaml
├── yolov8n.pt
└── README.md
```

---

## Data Preparation Pipeline

1. **Annotation Conversion**

   - Converted bounding boxes from absolute pixel format to YOLO format
   - Normalized coordinates relative to image size
   - Generated one label file per image

2. **Dataset Splitting**

   - 80% training / 20% validation split
   - Strict image–label consistency
   - YOLO-compliant directory structure

---

## Model & Training

- **Model:** YOLOv8 Nano (`yolov8n`)
- **Input Resolution:** 640 × 640
- **Training Setup:**

  - Epochs: 5 (CPU-constrained environment)
  - Optimizer: AdamW (auto-selected)
  - Loss components:

    - Bounding box loss
    - Classification loss
    - Distribution Focal Loss (DFL)

> The training objective was to validate the **end-to-end object detection pipeline**, not to maximize final accuracy.

---

## Evaluation Results

The trained model was evaluated on the validation set using standard object detection metrics.

### Overall Performance

- **mAP@0.5:** **0.43**
- **mAP@0.5:0.95:** **0.31**

### Strong Performing Classes

- **Bus:** mAP@0.5 ≈ 0.86
- **Car:** mAP@0.5 ≈ 0.83
- **Pickup Truck:** mAP@0.5 ≈ 0.72

Lower performance on some classes is expected due to **dataset imbalance and limited samples**.

---

## Inference

Inference was successfully performed on validation images using the trained model.

```bash
yolo task=detect mode=predict \
model=runs/detect/train3/weights/best.pt \
source=yolo_dataset/images/val \
conf=0.25
```

### Inference Output

- Bounding boxes drawn on images
- Class labels and confidence scores
- Results saved under:

  ```
  runs/detect/predict/
  ```

Sample inference images confirm that the model correctly identifies and localizes common vehicle types in real traffic scenes.

---

## Generated Artifacts

- `best.pt` – Best trained model
- `results.png` – Training and validation metrics
- `confusion_matrix.png` – Class-wise confusion matrix
- `labels.jpg` – Dataset label distribution
- `val_batch*_pred.jpg` – Validation predictions
- Inference images under `runs/detect/predict/`

---

## Key Engineering Highlights

- Implemented a **complete object detection pipeline**
- Converted raw CSV annotations into YOLO format
- Designed reproducible dataset preparation scripts
- Trained and evaluated a real YOLOv8 model on CPU
- Generated and validated inference outputs

---

## Limitations

- CPU-only training limits training duration
- Dataset imbalance impacts minority classes
- Fixed camera perspective limits generalization

---

## Future Improvements

- GPU-based training for longer convergence
- Model scaling (`yolov8s`, `yolov8m`)
- Advanced data augmentation
- Video-based detection and tracking

---

## Conclusion

This project demonstrates a **real-world object detection workflow** using YOLOv8, covering data preparation, training, evaluation, and inference.
The implementation reflects **industry-aligned practices** applicable to autonomous driving and intelligent transportation systems.

---
