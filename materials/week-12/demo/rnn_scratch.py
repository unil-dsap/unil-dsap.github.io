import numpy as np

rng = np.random.default_rng(0)
hours = np.arange(72)                     # three days
temps = 12 + 5 * np.sin(2 * np.pi * (hours - 9) / 24)
temps = temps + rng.normal(0, 1, 72)      # sensor noise
xs = (temps - temps.mean()) / temps.std() # standardise

def rnn(xs, Wx, Wh, b):
    h = np.zeros(len(b))                  # empty state
    states = []
    for x in xs:                          # one step per hour
        h = np.tanh(x * Wx + h @ Wh + b)  # the new state
        states.append(h)
    return np.array(states)

Wx = rng.normal(0, 1, 3)                  # input -> 3 units
Wh = rng.normal(0, 0.5, (3, 3))           # state -> state
b = np.zeros(3)
states = rnn(xs, Wx, Wh, b)
print("states after hours 1, 2, 3:")
print(states[:3].round(2))

changed = xs.copy()
changed[0] = changed[0] + 1               # change hour 1 only
diff = np.abs(rnn(changed, Wx, Wh, b) - states).sum(axis=1)
for t in [1, 2, 5, 10, 20]:
    print("hour", t, "state moves by", round(diff[t - 1], 5))
