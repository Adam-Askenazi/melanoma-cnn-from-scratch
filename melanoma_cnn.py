import numpy as np
import os
from PIL import Image
folder = "/Users/adamaskenazi/Desktop/melanoma/melanoma_cancer_dataset/train/benign"
files = os.listdir(folder)
images = []
for name in files[:5]:
    path =os.path.join(folder, name)
    images.append(np.array(Image.open(path).resize((64,64))))

print(len(images))
print(images[0].shape)