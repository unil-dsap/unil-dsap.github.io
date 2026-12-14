import numpy as np
from ttt import wins, moves, play, other, best, match

rng = np.random.default_rng(0)
eta, eps = 0.2, 0.5
V = {}            # board -> value, for the player who moved

for game in range(50000):            # self-play: one table
    board, p = " " * 9, "X"          # plays both sides
    for turn in range(9):
        if rng.random() < eps:
            i = rng.choice(moves(board))     # explore
        else:
            i = best(V, board, p)[0]         # exploit
        after = play(board, i, p)
        if wins(after, p):
            target = 1.0                     # p has won
        elif turn == 8:
            target = 0.0                     # full: a draw
        else:                        # their best is our worst
            target = -best(V, after, other(p))[1]
        old = V.get(after, 0.0)
        V[after] = old + eta * (target - old)
        if wins(after, p):
            break
        board, p = after, other(p)

print("boards in the table:", len(V))
for me in ["X", "O"]:
    res = [match(V, me, rng) for g in range(1000)]
    print(f"as {me}, against random: won {res.count(1)},",
          f"drew {res.count(0)}, lost {res.count(-1)}")
