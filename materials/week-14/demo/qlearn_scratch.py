import numpy as np
from grid import ROWS, COLS, START, step, terminal

rng = np.random.default_rng(0)
gamma, eta, eps = 0.9, 0.1, 0.1
Q = np.zeros((ROWS, COLS, 4))        # tile and move: a value

for episode in range(5000):          # 5000 trips
    s = START
    for t in range(100):             # at most 100 moves
        if rng.random() < eps:
            a = rng.integers(4)      # explore
        else:
            a = Q[s].argmax()        # exploit
        s2, r = step(s, a, rng)      # try: the world answers
        if terminal(s2):
            target = r
        else:
            target = r + gamma * Q[s2].max()
        Q[s][a] = Q[s][a] + eta * (target - Q[s][a])
        s = s2
        if terminal(s):
            break

for row in range(ROWS):              # best move on each tile
    line = ""
    for col in range(COLS):
        if terminal((row, col)):
            line = line + " ·"
        else:
            line = line + " " + "↑→↓←"[Q[row, col].argmax()]
    print(line)
print("value of the start:", Q[START].max().round(2))
