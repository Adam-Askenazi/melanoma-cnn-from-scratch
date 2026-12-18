import numpy as np
import os
from PIL import Image
folder = "/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/benign"
files = os.listdir(folder)
img = Image.open("/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/benign/melanoma_0.jpg")
small = img.resize((64,64))
arr = np.array(small)
print(arr.shape)
print(arr.min())
print(arr.max())
print(len(files))
print(files[:5])
for name in files[:5]:
    print(name)
    path =os.path.join(folder, name)
    print(path)