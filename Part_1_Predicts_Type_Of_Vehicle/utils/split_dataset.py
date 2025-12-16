import os
import random
import shutil

IMAGE_SRC = "../dataset/Images"
LABEL_SRC = "../yolo_dataset/labels_all"

OUT_IMG_TRAIN = "../yolo_dataset/images/train"
OUT_IMG_VAL   = "../yolo_dataset/images/val"
OUT_LBL_TRAIN = "../yolo_dataset/labels/train"
OUT_LBL_VAL   = "../yolo_dataset/labels/val"

for p in [OUT_IMG_TRAIN, OUT_IMG_VAL, OUT_LBL_TRAIN, OUT_LBL_VAL]:
    os.makedirs(p, exist_ok=True)

images = [f for f in os.listdir(IMAGE_SRC) if f.endswith(".jpg")]
random.shuffle(images)

split_idx = int(0.8 * len(images))
train_imgs = images[:split_idx]
val_imgs = images[split_idx:]

def move(files, img_dst, lbl_dst):
    for img in files:
        img_src = os.path.join(IMAGE_SRC, img)
        lbl_src = os.path.join(LABEL_SRC, img.replace(".jpg", ".txt"))

        if not os.path.exists(lbl_src):
            continue

        shutil.copy(img_src, img_dst)
        shutil.copy(lbl_src, lbl_dst)

move(train_imgs, OUT_IMG_TRAIN, OUT_LBL_TRAIN)
move(val_imgs, OUT_IMG_VAL, OUT_LBL_VAL)

print("✅ Dataset split completed")
