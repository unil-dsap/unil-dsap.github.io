# Session 12 demo — neural networks

| File | Role |
|---|---|
| network.py | pinned on the left: logistic regression and scikit-learn's `MLPClassifier` (16 hidden units) on the two moons (`make_moons`: 200 training points, 1000 fresh test points, noise 0.2), judged by test accuracy |
| mlp_scratch.py | a 2-4-1 network from scratch (NumPy) on the same moons: forward pass, backward pass, training loop with mini-batches of 20; the deck also runs it with lines changed (no ReLU; equal starting weights) |
| shift.py | an MLP on scikit-learn's 8 × 8 digits, tested on digits moved 0, 1, 2 pixels to the right |
| conv_scratch.py | a convolution (3 × 3 filter) and 2 × 2 max pooling by hand, on one handwritten 7 |
| rnn_scratch.py | a recurrent network's forward pass by hand, on 72 hours of simulated temperature readings; how fast the effect of hour 1 fades |
| worth_it.py | "when is a network worth it?": logistic regression against an MLP (64 hidden units) on the digits and on scikit-learn's breast tumours, same 70/30 split |
| lie.py | "spot the lie": six sigmoid layers to spot handwritten nines; accuracy = the share of non-nines |
| fig/*.svg | the figures, drawn by ../verify/figures.py |

All data are generated (`make_moons`, a seeded temperature simulation) or ship with scikit-learn (`load_digits`, `load_breast_cancer`): nothing to download. The PyTorch, Keras and JAX snippets on the slides are shown, not run.

Numbers: `../verify/values.py` prints every number quoted on the slides (it reruns the demo scripts); `../verify/figures.py` draws the figures and writes `../verify/examples.json`, which values.py reads. `../verify/common.py` holds the moons and the network code both share.

Rebuild from the repo root:

    uv run --python 3.12 --with numpy --with pandas --with matplotlib --with scikit-learn --with scipy python content/weeks/week-12/verify/figures.py
    uv run --python 3.12 --with pyyaml --with pygments --with numpy --with pandas --with scikit-learn --with matplotlib python tools/codewalk/build.py content/weeks/week-12/slides.src.md
