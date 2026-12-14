import numpy as np

offer = np.arange(600, 1001, 5)      # possible offers, kCHF
prob = np.exp(-((offer - 800) / 60) ** 2 / 2)
prob = prob / prob.sum()             # chance of each offer
cost = 4                             # each week unsold costs 4

V = np.zeros(len(offer))             # V[k]: offer k in hand
for sweep in range(200):
    wait = -cost + prob @ V          # say no, see next week
    V = np.maximum(offer, wait)      # sell now, or wait

print("value of waiting:", wait.round(1))
print("sell at the first offer of", offer[offer >= wait].min(),
      "or more")
print("weeks on the market, on average:",
      (1 / prob[offer >= wait].sum()).round(1))
