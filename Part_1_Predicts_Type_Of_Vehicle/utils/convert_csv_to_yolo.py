import os
import cv2
import pandas as pd
from collections import defaultdict

# ----------------------------
# PATHS (ADJUST IF NEEDED)
# ----------------------------
CSV_PATH = "../dataset/labels.csv"
IMAGE_DIR = "../dataset/Images"
OUTPUT_LABEL_DIR = "../yolo_dataset/labels_all"

os.makedirs(OUTPUT_LABEL_DIR, exist_ok=True)

# ----------------------------
# LOAD CSV (NO HEADER!)
# ----------------------------
df = pd.read_csv(
    CSV_PATH,
    header=None,
    names=["image_id", "label", "xmin", "ymin", "xmax", "ymax"],
    dtype={"image_id": str, "label": str},
    low_memory=False
)

# Force numeric conversion
for col in ["xmin", "ymin", "xmax", "ymax"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Drop rows with NaN values
df = df.dropna(subset=["xmin", "ymin", "xmax", "ymax"])

# Drop invalid bounding boxes (vectorized, correct)
df = df[(df["xmax"] > df["xmin"]) & (df["ymax"] > df["ymin"])]

# ----------------------------
# CREATE CLASS MAP
# ----------------------------
classes = sorted(df["label"].unique())
class_to_id = {cls: idx for idx, cls in enumerate(classes)}

print("Class mapping:")
for k, v in class_to_id.items():
    print(f"{v}: {k}")

# ----------------------------
# GROUP BY IMAGE
# ----------------------------
grouped = df.groupby("image_id")

# ----------------------------
# CONVERT EACH IMAGE
# ----------------------------
for image_id, rows in grouped:
    image_path = os.path.join(IMAGE_DIR, f"{image_id}.jpg")

    if not os.path.exists(image_path):
        continue

    img = cv2.imread(image_path)
    if img is None:
        continue

    img_h, img_w = img.shape[:2]
    label_lines = []

    for _, row in rows.iterrows():
        xmin, ymin, xmax, ymax = row["xmin"], row["ymin"], row["xmax"], row["ymax"]

        # Bounding box math
        x_center = (xmin + xmax) / 2.0 / img_w
        y_center = (ymin + ymax) / 2.0 / img_h
        width = (xmax - xmin) / img_w
        height = (ymax - ymin) / img_h

        class_id = class_to_id[row["label"]]

        label_lines.append(
            f"{class_id} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}"
        )

    # Write YOLO label file
    label_file = os.path.join(OUTPUT_LABEL_DIR, f"{image_id}.txt")
    with open(label_file, "w") as f:
        f.write("\n".join(label_lines))

print("\n✅ CSV successfully converted to YOLO format.")
