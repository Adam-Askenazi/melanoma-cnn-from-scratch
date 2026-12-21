import numpy as np
import os
from PIL import Image
folder = "/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/benign"

def load_folder(folder):
    images = []
    files = os.listdir(folder)
    for name in files:
        path = os.path.join(folder, name)
        images.append(np.array(Image.open(path).resize((64, 64))))
    X = np.array(images)
    X = X.astype(np.float32) / 255
    return X

X_benign = load_folder("/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/benign")
X_malignant = load_folder("/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/malignant")

y_benign = np.zeros(len(X_benign))
y_malignant = np.ones(len(X_malignant))

print("Benign images shape:", X_benign.shape)
print("Malignant images shape:", X_malignant.shape)