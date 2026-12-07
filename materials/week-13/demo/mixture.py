import numpy as np
import pandas as pd
from sklearn.mixture import GaussianMixture

wait = pd.read_csv("faithful.csv")[["waiting"]].to_numpy()
gm = GaussianMixture(2, random_state=0)   # session 11
gm.fit(wait)                              # two bell curves
w = gm.weights_
mu = gm.means_[:, 0]
sd = np.sqrt(gm.covariances_[:, 0, 0])
print("weights", w.round(2))
print("means  ", mu.round(1), "  sds", sd.round(1))

rng = np.random.default_rng(1)
group = rng.choice(2, size=5000, p=w)     # 1. draw a group
fake = rng.normal(mu[group], sd[group])   # 2. draw a wait

def shares(x):                            # x in minutes
    short = (x < 67).mean() * 100
    valley = ((x >= 62) & (x < 72)).mean() * 100
    return f"short {short:3.0f} %   valley {valley:3.0f} %"

print("real waits:   ", shares(wait))
print("mixture waits:", shares(fake))
