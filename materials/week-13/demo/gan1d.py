import numpy as np
import pandas as pd
from gan_nets import new_net, forge, judge
from gan_nets import detective_step, forger_step

wait = pd.read_csv("faithful.csv")["waiting"].to_numpy()
m, s = wait.mean(), wait.std()
x_real = ((wait - m) / s)[:, None]   # standardised, a column
rng = np.random.default_rng(0)
G = new_net(rng, 4, 1)      # forger: 4 noise -> a wait
D = new_net(rng, 1, 1)      # detective: a wait -> P(real)
n = 128                     # examples in a batch
eta_d, eta_g = 0.5, 0.05    # learning rates
y = np.vstack([np.ones((n, 1)), np.zeros((n, 1))])
z_check = rng.normal(size=(5000, 4))      # for the reports

def shares(w):                            # w in minutes
    short = (w < 67).mean() * 100
    valley = ((w >= 62) & (w < 72)).mean() * 100
    return f"{short:5.0f} % {valley:6.0f} %"

print("step  D(real)  D(fake)  short   valley")
for step in range(10001):
    real = x_real[rng.integers(0, len(x_real), n)]
    fake = forge(G, rng.normal(size=(n, 4)))[0]
    detective_step(D, np.vstack([real, fake]), y, eta_d)
    forger_step(G, D, rng.normal(size=(n, 4)), eta_g)
    if step % 2000 == 0:
        p_real = judge(D, real)[0].mean()
        p_fake = judge(D, fake)[0].mean()
        f = forge(G, z_check)[0] * s + m  # in minutes
        print(f"{step:>5} {p_real:7.2f} {p_fake:8.2f}",
              shares(f))
print("real", " " * 16, shares(wait))
