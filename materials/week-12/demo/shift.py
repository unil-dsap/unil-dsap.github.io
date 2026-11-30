import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

digits = load_digits()
images = digits.images / 16              # 1797 images, 8 x 8
X_tr, X_te, y_tr, y_te = train_test_split(
    images, digits.target, test_size=0.3, random_state=0)
net = MLPClassifier(hidden_layer_sizes=(64,), max_iter=2000,
                    random_state=0)
net.fit(X_tr.reshape(len(X_tr), 64), y_tr)   # 64 in a row

for shift in [0, 1, 2]:                  # pixels to the right
    moved = np.zeros_like(X_te)          # new columns: white
    moved[:, :, shift:] = X_te[:, :, :8 - shift]
    acc = net.score(moved.reshape(len(moved), 64), y_te)
    print("moved by", shift, "-> accuracy", round(acc, 3))
