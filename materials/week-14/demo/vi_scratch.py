import numpy as np
from grid import ROWS, COLS, outcomes, terminal

gamma = 0.9                          # discount factor
V = np.zeros((ROWS, COLS))           # values: all 0 at first

def q_value(s, a, V):                # a move, one step ahead
    total = 0.0
    for p, s2, r in outcomes(s, a):
        total = total + p * (r + gamma * V[s2])
    return total

for sweep in range(1, 101):
    new = np.zeros((ROWS, COLS))
    for row in range(ROWS):
        for col in range(COLS):
            s = (row, col)
            if not terminal(s):      # Bellman: best action
                q = [q_value(s, a, V) for a in range(4)]
                new[s] = max(q)
    change = np.abs(new - V).max()
    V = new
    if change < 0.001:               # nothing moves any more
        break

print("sweeps:", sweep)
print(V.round(1))
