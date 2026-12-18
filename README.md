# Melanoma: Neural Net from Scratch

A learning project: building a neural network **from scratch in NumPy** that classifies skin lesion images as **benign** or **malignant** melanoma, with the goal of understanding every line of it.

> **Disclaimer:** this is a learning project, not a medical or diagnostic tool. Don't use it to make decisions about anyone's health.

## How AI is used in this project

I use [Claude](https://claude.ai) (by Anthropic) **only as a teacher**:

- **I write all of the project code** (`melanoma_cnn.py` and any other code files).
- Claude explains concepts and maths, breaks the work into small steps, asks me questions to check my understanding, and helps me read error messages and debug.
- Claude does **not** write the neural network code.

The one exception is repository setup. Claude wrote this README, the `.gitignore` and the editor setting that auto-saves my work to GitHub. None of those are part of the neural network.

The commit history shows how the code actually developed: every time I save `melanoma_cnn.py`, that version is committed automatically, mistakes included.

## Rules for the project

- **From scratch:** no deep-learning libraries (no PyTorch, TensorFlow or Keras) and no autograd. Every forward and backward pass is written by hand in NumPy.
- **Starting point:** I've already built an MNIST digit recognizer from scratch ([NumberRecognitionNeuralNet](https://github.com/Adam-Askenazi/NumberRecognitionNeuralNet)). This project takes the next step up to colour images and a CNN.

## Dataset

The [Melanoma Skin Cancer Dataset of 10000 Images](https://www.kaggle.com/datasets/hasnainjaved/melanoma-skin-cancer-dataset-of-10000-images) from Kaggle: 300×300 RGB JPEGs.

| Split | Benign | Malignant | Total |
|-------|-------:|----------:|------:|
| train | 5000 | 4605 | 9605 |
| test  | 500  | 500  | 1000 |

The images are **not included in this repo**. To run the code, download the dataset from Kaggle and put it in a folder called `melanoma_cancer_dataset/` next to the code.

## Roadmap

- [ ] 1. **Data:** load, explore, resize to 64×64, split off validation, normalize, save
- [ ] 2. **Baseline:** an MNIST-style fully-connected network, to see how it struggles
- [ ] 3. **Convolution layer:** forward and backward, checked with gradient checking
- [ ] 4. **Full small CNN:** pooling, ReLU, softmax, cross-entropy
- [ ] 5. **Training loop:** mini-batches, SGD with momentum, then Adam
- [ ] 6. **Evaluation:** confusion matrix, ROC curve, choosing the decision threshold
- [ ] 7. **Improvements:** augmentation, regularization, im2col speed-up, class imbalance

`PROJECT.pdf` is my full project plan.
