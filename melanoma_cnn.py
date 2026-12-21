import numpy as np
import os
from PIL import Image
folder = "/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/benign"
files = os.listdir(folder)
images = []
for name in files:
    path =os.path.join(folder, name)
    images.append(np.array(Image.open(path).resize((64,64))))
X = np.array(images)
X =X.astype(np.float32)/255
print(X.shape)
print(X.dtype)
print(X.min())
print(X.max())