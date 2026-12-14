import numpy as np

rng = np.random.default_rng(0)
rate = np.array([0.04, 0.05, 0.07])  # hidden from the agent
eps = 0.1                            # how often to explore
Q = np.zeros(3)                      # estimated click rates
N = np.zeros(3)                      # times each was shown
clicks = 0

for t in range(10000):               # 10 000 visitors
    if t < 30:
        a = t % 3                    # first: each 10 times
    elif rng.random() < eps:
        a = rng.integers(3)          # explore: any banner
    else:
        a = Q.argmax()               # exploit: best so far
    r = float(rng.random() < rate[a])    # 1 = a click
    N[a] = N[a] + 1
    Q[a] = Q[a] + (r - Q[a]) / N[a]      # running average
    clicks = clicks + r

print("shown A, B, C:", N.astype(int))
print("estimates:    ", Q.round(3))
print("clicks:       ", int(clicks))
lost = ((rate.max() - rate) * N).sum()   # vs always C
print("lost clicks:  ", lost.round(1))
