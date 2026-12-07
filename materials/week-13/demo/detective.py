import numpy as np
import pandas as pd
from gan_nets import new_net, judge, detective_step

wait = pd.read_csv("faithful.csv")["waiting"].to_numpy()
m, s = wait.mean(), wait.std()
x_real = ((wait - m) / s)[:, None]
rng = np.random.default_rng(0)
D = new_net(rng, 1, 1)
n, eta = 128, 0.5
y = np.vstack([np.ones((n, 1)), np.zeros((n, 1))])
for step in range(20000):
    real = x_real[rng.integers(0, len(x_real), n)]
    fake = rng.normal(0, 1, (n, 1))       # a lazy forger
    detective_step(D, np.vstack([real, fake]), y, eta)

for minutes in [40, 55, 66, 80, 100]:
    p = judge(D, np.array([[(minutes - m) / s]]))[0][0, 0]
    print(f"a wait of {minutes:3} min: P(real) = {p:.2f}")
