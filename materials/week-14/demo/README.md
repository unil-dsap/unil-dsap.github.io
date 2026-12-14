# Session 14 demo — reinforcement learning

| File | Role |
|---|---|
| bandit.py | pinned on the left: three banners, ε-greedy, 10 000 visitors |
| ucb_scratch.py | the same banners with an upper confidence bound (UCB) |
| policy_scratch.py | the same banners with a softmax policy and policy gradient (REINFORCE) |
| grid.py | the robot's floor: map, slips, rewards; `outcomes` (the rules) and `step` (one try). Prints nothing |
| vi_scratch.py | value iteration on the floor, with `outcomes` |
| qlearn_scratch.py | Q-learning on the floor, with `step` only |
| house.py | optimal stopping: when to sell a house, offers arriving each week, a weekly cost of waiting; value iteration on the offers |
| ttt.py | tic-tac-toe: boards as 9-character strings, `wins`, `moves`, `play`, `best` (by a value table), `match` (against a random player). Prints nothing |
| ttt_learn.py | Q-learning by self-play: one dict of board values plays both sides, 50 000 games (about 2 s), then tests against a random player |
| reward_model.py | a reward model from 600 simulated preference comparisons (logistic regression on score differences) |
| lie.py | "spot the lie": O trained for 20 000 games against a random player; almost unbeatable against random, crushed by a perfect player |
| fig/*.svg | the figures, drawn by ../verify/figures.py |

`../verify/rl.py` holds the shared computations: it runs the demo scripts
as they are (so every number matches the code panels) and repeats the
many-run experiments (1000 bandit runs, 10 Q-learning runs). For
tic-tac-toe it also replays `ttt_learn.py`'s training with a test every
2500 games (against a random and a perfect player), and solves the game
exactly by backward induction (5478 legal boards), to check the learned
table. `../verify/values.py` prints every number quoted on the slides as
JSON, and asserts that the replicas match the demo scripts.

Rebuild from the repo root:

    uv run --python 3.12 --with numpy --with pandas --with matplotlib --with scikit-learn --with scipy python content/weeks/week-14/verify/figures.py
    uv run --python 3.12 --with pyyaml --with pygments --with numpy --with pandas --with scikit-learn --with matplotlib python tools/codewalk/build.py content/weeks/week-14/slides.src.md

The framework snippet (Gymnasium, Stable-Baselines3) on the slides is not run:
those libraries are not installed.
