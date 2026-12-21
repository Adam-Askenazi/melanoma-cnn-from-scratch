import numpy as np
import os
from PIL import Image
Bfolder = "/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/benign"

def load_folder(Bfolder):
    images = []
    files = os.listdir(Bfolder)
    for name in files:
        path = os.path.join(Bfolder, name)
        images.append(np.array(Image.open(path).resize((64, 64))))
    X = np.array(images)
    X = X.astype(np.float32) / 255
    return X

X_benign = load_folder(Bfolder)
X_malignant = load_folder("/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/malignant")
