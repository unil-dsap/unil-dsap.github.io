import numpy as np
from ttt import wins, moves, play, best, match

rng = np.random.default_rng(0)
eta, eps = 0.2, 0.2
V = {}            # O trained against a random opponent

for game in range(20000):
    board = play(" " * 9, rng.choice(9), "X")   # X opens
    for turn in range(4):
        if rng.random() < eps:
            i = rng.choice(moves(board))
        else:
            i = best(V, board, "O")[0]
        after = play(board, i, "O")
        if wins(after, "O"):
            target, done = 1.0, True
        else:
            board = play(after, rng.choice(moves(after)), "X")
            done = wins(board, "X") or " " not in board
            if wins(board, "X"):
                target = -1.0
            elif done:
                target = 0.0
            else:
                target = best(V, board, "O")[1]
        old = V.get(after, 0.0)
        V[after] = old + eta * (target - old)
        if done:
            break

res = [match(V, "O", rng) for g in range(1000)]
print(f"as O, against random: won {res.count(1)},",
      f"drew {res.count(0)}, lost {res.count(-1)}")
