import tensorflow as tf
from tensorflow.keras import layers, models
import pandas as pd
import cv2
import os
import numpy as np

IMG_SIZE = 224
DATASET_PATH = "../datasets/Images"
LABELS_PATH = "../datasets/labels.csv"

labels = pd.read_csv(
    LABELS_PATH,
    header=None,
    names=["image_id", "label", "xmin", "ymin", "xmax", "ymax"]
)

classes = labels['label'].unique().tolist()
class_map = {c: i for i, c in enumerate(classes)}

X, y = [], []

for _, row in labels.iterrows():
    img_path = os.path.join(DATASET_PATH, f"{row['image_id']}.jpg")
    if not os.path.exists(img_path):
        continue

    img = cv2.imread(img_path)
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = img / 255.0

    X.append(img)
    y.append(class_map[row['label']])

X = np.array(X)
y = np.array(y)

model = models.Sequential([
    layers.Conv2D(32, 3, activation='relu', input_shape=(IMG_SIZE, IMG_SIZE, 3)),
    layers.MaxPooling2D(),
    layers.Conv2D(64, 3, activation='relu'),
    layers.MaxPooling2D(),
    layers.Flatten(),
    layers.Dense(128, activation='relu'),
    layers.Dense(len(classes), activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

model.fit(X, y, epochs=5, batch_size=16)
model.save("vehicle_classifier.h5")

print("✅ Model training completed.")
