import numpy as np
import os
from PIL import Image
folder = "/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/benign"

# load images from folder and resize them to 64x64
def load_folder(folder):
    images = []
    files = os.listdir(folder)
    for name in files:
        path = os.path.join(folder, name)
        images.append(np.array(Image.open(path).resize((64, 64))))
    X = np.array(images)
    X = X.astype(np.float32) / 255
    return X

# create labels for benign and malignant images
X_benign = load_folder("/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/benign")
X_malignant = load_folder("/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/malignant")
y_benign = np.zeros(len(X_benign))
y_malignant = np.ones(len(X_malignant))

# combine benign and malignant images and labels
X_train = np.concatenate([X_benign, X_malignant])
y_train = np.concatenate([y_benign, y_malignant])

# shuffle the data
order = np.random.permutation(len(X_train))
X_train = X_train[order]
y_train = y_train[order]

# split the data into training and validation sets
X_val = X_train[:1000]
y_val = y_train[:1000]
X_train = X_train[1000:]
y_train= y_train[1000:]

# create labels for bening and malignant test images
X_test_benign = load_folder("/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/test/benign")
X_test_malignant = load_folder("/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/test/malignant")
y_test_benign = np.zeros(len(X_test_benign))
y_test_malignant = np.ones(len(X_test_malignant))

# combine benign and malignant test images and labels
X_test = np.concatenate([X_test_benign, X_test_malignant])
y_test = np.concatenate([y_test_benign, y_test_malignant])

print(X_test.shape)
print(y_test.shape)
