import numpy as np
from PIL import Image
img = Image.open("/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/benign/melanoma_0.jpg")
arr = np.array(img)
print(arr.shape)
print(arr.min())
print(arr.max())

# testing auto-upload
