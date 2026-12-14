# ttt.py — tic-tac-toe. A board: a string of 9 squares,
# "X", "O" or " ", 0 to 8, row by row. Prints nothing.

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
         (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

def wins(board, p):              # three in a row for p?
    for a, b, c in LINES:
        if board[a] == p and board[b] == p and board[c] == p:
            return True
    return False

def moves(board):                # the empty squares
    return [i for i in range(9) if board[i] == " "]

def play(board, i, p):           # p takes square i
    return board[:i] + p + board[i + 1:]

def other(p):                    # the opponent of p
    return "O" if p == "X" else "X"

def best(V, board, p):           # p's best move, by V
    options = moves(board)
    vals = [V.get(play(board, i, p), 0.0) for i in options]
    k = vals.index(max(vals))    # the first of the largest
    return options[k], vals[k]

def match(V, me, rng):           # V plays me, against random:
    board, p = " " * 9, "X"
    for turn in range(9):
        if p == me:
            i = best(V, board, p)[0]
        else:
            i = rng.choice(moves(board))
        board = play(board, i, p)
        if wins(board, p):
            return 1 if p == me else -1    # won, lost
        p = other(p)
    return 0                     # a draw
