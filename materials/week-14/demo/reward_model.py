import numpy as np

rng = np.random.default_rng(0)
quality = rng.normal(0, 1, 6)        # hidden: six answers
first = rng.integers(6, size=600)    # 600 comparisons:
second = (first + rng.integers(1, 6, size=600)) % 6
gap = quality[first] - quality[second]
p_true = 1 / (1 + np.exp(-gap))      # better answers win more
y = (rng.random(600) < p_true).astype(float)  # 1: first won

score = np.zeros(6)                  # the reward model
eta = 0.01
for step in range(500):              # gradient descent
    z = score[first] - score[second]
    p = 1 / (1 + np.exp(-z))         # P(first preferred)
    e = p - y                        # prediction minus truth
    grad = np.zeros(6)
    for i in range(6):               # one score at a time
        grad[i] = e[first == i].sum() - e[second == i].sum()
    score = score - eta * grad

score = score - score.mean()         # only differences count
print("hidden quality:", (quality - quality.mean()).round(2))
print("learned score: ", score.round(2))
