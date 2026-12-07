import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

X, y = load_digits(return_X_y=True)
X = X / 16                                # grey levels 0 to 1
split = train_test_split(X, y, random_state=0)
X_tr, X_te, y_tr, y_te = split
net = MLPClassifier((64,), max_iter=500, random_state=0)
net.fit(X_tr, y_tr)                       # session 12's MLP
W1, W2 = net.coefs_
b1, b2 = net.intercepts_

def grad_pixels(x, label):                # d loss / d x
    a = x @ W1 + b1
    s = np.maximum(a, 0) @ W2 + b2
    p = np.exp(s - s.max()) / np.exp(s - s.max()).sum()
    ds = p - np.eye(10)[label]            # softmax: p - y
    return (ds @ W2.T * (a > 0)) @ W1.T   # back to the pixels

x, label = X_te[9], y_te[9]
eps = 2 / 16                              # 2 levels of 16
rng = np.random.default_rng(0)
noisy = np.clip(x + eps * rng.choice([-1, 1], 64), 0, 1)
step = eps * np.sign(grad_pixels(x, label))   # FGSM
attack = np.clip(x + step, 0, 1)
for name, img in [("original", x), ("noise", noisy),
                  ("attack", attack)]:
    p = net.predict_proba(img.reshape(1, -1))[0]
    print(f"{name:9} reads {p.argmax()} ({p.max():.0%})")
