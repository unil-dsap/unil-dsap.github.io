import numpy as np

rng = np.random.default_rng(0)
rate = np.array([0.04, 0.05, 0.07])  # hidden from the agent
c = 0.2                              # weight of the bonus
Q = np.zeros(3)
N = np.zeros(3)
clicks = 0

for t in range(10000):
    if t < 30:
        a = t % 3                    # first: each 10 times
    else:
        bonus = c * np.sqrt(np.log(t) / N)  # big if rare
        a = (Q + bonus).argmax()     # the most promising
    r = float(rng.random() < rate[a])
    N[a] = N[a] + 1
    Q[a] = Q[a] + (r - Q[a]) / N[a]
    clicks = clicks + r

print("shown A, B, C:", N.astype(int))
print("estimates:    ", Q.round(3))
print("clicks:       ", int(clicks))
lost = ((rate.max() - rate) * N).sum()
print("lost clicks:  ", lost.round(1))
