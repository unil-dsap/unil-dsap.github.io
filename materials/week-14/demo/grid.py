# grid.py — the robot's floor: 5 rows, 6 columns, 4 holes

ROWS, COLS = 5, 6
START, GOAL = (4, 0), (4, 5)
HOLES = [(4, 1), (4, 2), (4, 3), (4, 4)]
# the four moves, 0 to 3: up, right, down, left
MOVES = [(-1, 0), (0, 1), (1, 0), (0, -1)]
SLIP = 0.1                       # chance to slip, each side

def terminal(s):                 # the trip ends here
    return s == GOAL or s in HOLES

def move(s, d):                  # one tile in direction d
    r, c = s[0] + MOVES[d][0], s[1] + MOVES[d][1]
    if r < 0 or r >= ROWS or c < 0 or c >= COLS:
        return s                 # the edge: stay put
    return (r, c)

def reward(s2):                  # for arriving in s2
    if s2 == GOAL:
        return 10.0
    if s2 in HOLES:
        return -10.0
    return -1.0                  # every move costs time

def outcomes(s, a):
    """The rules: (probability, next state, reward)."""
    result = []
    for d, p in [(a, 1 - 2 * SLIP), ((a + 1) % 4, SLIP),
                 ((a + 3) % 4, SLIP)]:
        s2 = move(s, d)
        result.append((p, s2, reward(s2)))
    return result

def step(s, a, rng):
    """One try: the world draws what happens."""
    options = outcomes(s, a)
    i = rng.choice(3, p=[o[0] for o in options])
    return options[i][1], options[i][2]
