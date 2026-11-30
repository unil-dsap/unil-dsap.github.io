import numpy as np
from sklearn.datasets import make_moons

X, y = make_moons(200, noise=0.2, random_state=0)
X_test, y_test = make_moons(1000, noise=0.2, random_state=1)
mu, sd = X.mean(axis=0), X.std(axis=0)
X, X_test = (X - mu) / sd, (X_test - mu) / sd   # standardise

def forward(X, W1, b1, W2, b2):
    Z1 = X @ W1 + b1                      # weighted sums
    H = np.maximum(Z1, 0)                 # ReLU
    p = 1 / (1 + np.exp(-(H @ W2 + b2)))  # sigmoid
    return Z1, H, p

def backward(X, y, Z1, H, p, W2):
    d2 = (p - y) / len(y)                 # output error
    gW2, gb2 = H.T @ d2, d2.sum()         # output layer
    d1 = d2[:, None] * W2 * (Z1 > 0)      # back through ReLU
    gW1, gb1 = X.T @ d1, d1.sum(axis=0)   # hidden layer
    return gW1, gb1, gW2, gb2

rng = np.random.default_rng(1)
W1, b1 = rng.normal(0, 1, (2, 4)), np.zeros(4)
W2, b2 = rng.normal(0, 1, 4), 0.0
eta = 0.5                                 # learning rate
for epoch in range(1, 301):
    order = rng.permutation(len(y))       # shuffle the points
    for start in range(0, len(y), 20):    # mini-batches of 20
        rows = order[start:start + 20]
        Z1, H, p = forward(X[rows], W1, b1, W2, b2)
        g = backward(X[rows], y[rows], Z1, H, p, W2)
        W1, b1 = W1 - eta * g[0], b1 - eta * g[1]
        W2, b2 = W2 - eta * g[2], b2 - eta * g[3]
    if epoch in [1, 10, 100, 300]:
        p = forward(X, W1, b1, W2, b2)[2]
        L = -(y * np.log(p) + (1 - y) * np.log(1 - p)).mean()
        print("epoch", epoch, "log loss:", round(L, 3))
p_test = forward(X_test, W1, b1, W2, b2)[2]
print("test accuracy:", ((p_test > 0.5) == y_test).mean())
