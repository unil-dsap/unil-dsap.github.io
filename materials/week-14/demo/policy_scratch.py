import numpy as np

rng = np.random.default_rng(0)
rate = np.array([0.04, 0.05, 0.07])  # the same three banners
theta = np.zeros(3)                  # a preference per banner
eta = 0.2                            # learning rate
avg = 0.0                            # average reward so far

for t in range(1, 10001):
    pi = np.exp(theta) / np.exp(theta).sum()    # softmax
    a = rng.choice(3, p=pi)          # draw a banner from pi
    r = float(rng.random() < rate[a])
    avg = avg + (r - avg) / t
    grad = -pi                       # gradient of log pi[a]
    grad[a] = grad[a] + 1
    theta = theta + eta * (r - avg) * grad
    if t in [100, 1000, 3000, 10000]:
        print("visitor", t, " P(A, B, C):", pi.round(2))
