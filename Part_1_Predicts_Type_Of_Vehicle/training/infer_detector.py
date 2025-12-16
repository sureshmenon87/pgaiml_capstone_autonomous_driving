import tensorflow as tf
import cv2
import pandas as pd
import os
from utils import draw_bbox

MODEL_PATH = "vehicle_classifier.h5"
IMAGE_DIR = "../datasets/Images"
LABELS_PATH = "../datasets/labels.csv"

labels = pd.read_csv(
    LABELS_PATH,
    header=None,
    names=["image_id", "label", "xmin", "ymin", "xmax", "ymax"]
)

model = tf.keras.models.load_model(MODEL_PATH)

sample = labels.sample(1).iloc[0]
img_path = os.path.join(IMAGE_DIR, f"{sample['image_id']}.jpg")

image = cv2.imread(img_path)
output = draw_bbox(image, sample)

cv2.imshow("Vehicle Detection", output)
cv2.waitKey(0)
cv2.destroyAllWindows()
