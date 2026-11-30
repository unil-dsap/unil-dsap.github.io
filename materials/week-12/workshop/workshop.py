# ═══════════════════════════════════════════════════════════════════
#  Session 12 workshop: is a neural network worth it?
#  Part 1: the two moons from the lecture, where a straight line fails.
#  Part 2: our 2,264 sentences from financial news (Financial PhraseBank,
#  Malo et al. 2014, CC BY-NC-SA 3.0) and their EmbeddingGemma embeddings.
#
#  How it works:
#    1. Find the first ___ (three underscores) and replace it.
#    2. Press ▷ to run the whole file.
#    3. Read the terminal:  ✓ = right (and what it means),  ✗ = not yet.
#    4. Pictures are saved as step-N.png next to this file: open them
#       in the Explorer on the left.
#  The steps build on each other: do them in order.
# ═══════════════════════════════════════════════════════════════════

# ── Setup: do not change anything until "Step 1" ───────────────────
from pathlib import Path
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                 # draw into files, not windows
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split
warnings.filterwarnings("ignore")     # scikit-learn's "did not converge" notes: not today's topic

HERE = Path(__file__).parent          # phrasebank.csv and embeddings.npy are next to this file
___ = None                            # the blanks you have not filled yet


def check(n, got, want, hint, means=""):
    """Prints ✓ and what the result means, or ✗ and a hint, for step n."""
    try:
        ok = got == want if isinstance(want, (str, tuple, bool)) else abs(float(got) - want) < 0.0015
    except (TypeError, ValueError):
        ok = False
    if ok:
        print(f"✓ Step {n}: right, {got}")
        if means:
            print(f"  → {means}")
    else:
        print(f"✗ Step {n}: not yet. {hint}")


def stuck(n, error):
    """Explains why step n stopped: a blank left, an earlier step, or Python's own message."""
    import re
    block = re.split(r"── (?:★ )?Step \d+:", Path(__file__).read_text(encoding="utf-8"))[n]
    if "___" in block:
        print(f"✗ Step {n}: fill the ___ in this step.")
    elif isinstance(error, NameError):
        print(f"✗ Step {n}: finish the steps before this one first ({error}).")
    else:
        print(f"✗ Step {n}: Python says {type(error).__name__}: {error}")


def boundary(ax, model, X, y, title):
    """Colours the plane by the model's prediction and draws the points on top."""
    xx, yy = np.meshgrid(np.linspace(-1.6, 2.6, 200), np.linspace(-1.2, 1.7, 200))
    zz = model.predict(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)
    ax.contourf(xx, yy, zz, alpha=0.25, cmap="coolwarm")
    ax.scatter(X[:, 0], X[:, 1], c=y, s=8, cmap="coolwarm")
    ax.set_title(title, fontsize=10); ax.set_xticks([]); ax.set_yticks([])
# ───────────────────────────────────────────────────────────────────


# ═══ Part 1: the two moons ═══════════════════════════════════════════

# ── Step 1: a straight line on the moons ──────────────────────────────
# 200 points to learn from, 1,000 fresh points to test on (as in the lecture).
# Open step-1.png: the colour shows what the model predicts everywhere.
try:
    X, y = make_moons(200, noise=0.2, random_state=0)
    X_test, y_test = make_moons(1000, noise=0.2, random_state=1)
    line = LogisticRegression().___(X, y)
    acc_line = line.score(X_test, y_test)
    fig, ax = plt.subplots(figsize=(4.5, 3.5))
    boundary(ax, line, X, y, f"logistic regression: {acc_line:.2f}")
    plt.tight_layout(); plt.savefig(HERE / "step-1.png"); plt.close()
    check(1, round(acc_line, 3), 0.864, "The scikit-learn verb that learns: fit",
          "86 % with a straight border: it cuts both moons. The moons are curved; a line cannot follow them.")
except Exception as e:
    stuck(1, e)


# ── Step 2: PICTURE — more hidden neurons, a more flexible border ──────
# One hidden layer with 1, 2, 4, 16, 64 neurons. Open step-2.png.
try:
    sizes = [1, 2, 4, 16, 64]
    accs = []
    fig, axes = plt.subplots(1, 5, figsize=(16, 3.3))
    for ax, h in zip(axes, sizes):
        net = MLPClassifier(hidden_layer_sizes=(___,), max_iter=5000, random_state=0).fit(X, y)
        accs.append(net.score(X_test, y_test))
        boundary(ax, net, X, y, f"{h} hidden: {accs[-1]:.2f}")
    plt.tight_layout(); plt.savefig(HERE / "step-2.png"); plt.close()
    print(dict(zip(sizes, np.round(accs, 3))))
    check(2, round(accs[-1], 3), 0.953, "The number of neurons in the layer is the loop variable: (h,)",
          "1 neuron: a coin. 2 to 16: the border bends a little. 64: it follows the moons, 95 %. "
          "Each hidden neuron adds one fold to the border.")
except Exception as e:
    stuck(2, e)


# ── Step 3: PICTURE — how the network learns ──────────────────────────
# loss_curve_ is the error after each pass over the data: gradient descent,
# as in session 9, but on thousands of weights. Open step-3.png.
try:
    net = MLPClassifier(hidden_layer_sizes=(64,), max_iter=5000, random_state=0).fit(X, y)
    curve = net.___
    plt.figure(figsize=(5.5, 3.5)); plt.plot(curve)
    plt.xlabel("pass over the data"); plt.ylabel("loss"); plt.title("64 hidden neurons learning")
    plt.tight_layout(); plt.savefig(HERE / "step-3.png"); plt.close()
    n_weights = sum(w.size for w in net.coefs_) + sum(b.size for b in net.intercepts_)
    print("passes:", len(curve), "  first loss:", round(curve[0], 3), "  last loss:", round(curve[-1], 3))
    print("numbers the network learned:", n_weights)
    check(3, n_weights, 257, "The list of losses is an attribute ending in _: loss_curve_",
          "257 numbers learned for 2 inputs: 2×64 weights + 64 biases into the layer, 64 + 1 out. "
          "Logistic regression had 3. The loss falls fast, then slowly: the same bowl as in session 9, in 257 dimensions.")
except Exception as e:
    stuck(3, e)


# ═══ Part 2: our sentences. Is a network worth it? ═══════════════════

# ── Step 4: logistic regression against a network, on the embeddings ──
# The same split as in session 10: 30 % of the sentences held back.
try:
    news = pd.read_csv(HERE / "phrasebank.csv")
    E = np.load(HERE / "embeddings.npy")
    y_news = news["label"]
    tr, te = train_test_split(news.index, test_size=0.3, random_state=0, stratify=y_news)
    logit = LogisticRegression(max_iter=3000).fit(E[tr], y_news[tr])
    mlp = MLPClassifier(hidden_layer_sizes=(64,), max_iter=500, random_state=0).fit(E[tr], y_news[tr])
    acc_logit = logit.score(E[te], y_news[te])
    acc_mlp = mlp.score(___)
    print("logistic regression:", round(acc_logit, 3), "  network, 64 hidden:", round(acc_mlp, 3))
    check(4, round(acc_mlp, 3), 0.96, "Score on the TEST rows: E[te], y_news[te]",
          "The network wins, by 2.5 points. The embedding already did the hard work: "
          "a straight line on 768 good numbers is almost as good.")
except Exception as e:
    stuck(4, e)


# ── Step 5: right on everything it has seen ───────────────────────────
try:
    train_mlp = mlp.score(E[tr], y_news[___])
    train_logit = logit.score(E[tr], y_news[tr])
    print("on the TRAINING sentences   logistic:", round(train_logit, 3), "  network:", round(train_mlp, 3))
    print("on the TEST sentences       logistic:", round(acc_logit, 3), "  network:", round(acc_mlp, 3))
    check(5, round(train_mlp, 3), 1.0, "The training rows: tr",
          "The network gets 100 % of the sentences it learned from: with 49,000 weights it can memorise them. "
          "Only the test score says how it does on new news (sessions 9 and 10).")
except Exception as e:
    stuck(5, e)


# ── Step 6: is bigger better? ─────────────────────────────────────────
try:
    shapes = [(16,), (64,), (256,), (256, 64)]
    table = {}
    for shape in shapes:
        m = MLPClassifier(hidden_layer_sizes=___, max_iter=500, random_state=0).fit(E[tr], y_news[tr])
        n_w = sum(w.size for w in m.coefs_) + sum(b.size for b in m.intercepts_)
        table[str(shape)] = {"weights": n_w, "test accuracy": round(m.score(E[te], y_news[te]), 3)}
    table = pd.DataFrame(table).T
    table["weights"] = table["weights"].astype(int)
    print(table)
    check(6, int(table.loc["(16,)", "weights"]), 12355, "Use the loop variable for the shape: shape",
          "16 neurons (12 thousand weights) do as well as two layers with 200 thousand. "
          "On these numbers, a bigger network buys nothing: the lecture's 'when is a network worth it?'")
except Exception as e:
    stuck(6, e)


# ═══ ★ Faster? Two more steps ══════════════════════════════════════

# ── ★ Step 7: the same network on word counts ─────────────────────────
try:
    from sklearn.feature_extraction.text import CountVectorizer
    vec = CountVectorizer().fit(news["sentence"][tr])
    A, B = vec.transform(news["sentence"][tr]), vec.transform(news["sentence"][te])
    mlp_bag = MLPClassifier(hidden_layer_sizes=(64,), max_iter=500, random_state=0).___
    acc_bag = mlp_bag.score(B, y_news[te])
    print("network on word counts:", round(acc_bag, 3), "  on embeddings:", round(acc_mlp, 3))
    check(7, round(acc_bag, 3), 0.878, "Fit on the training rows: fit(A, y_news[tr])",
          "The network on words does not reach the embeddings. What goes in matters more than the model.")
except Exception as e:
    stuck(7, e)


# ── ★ Step 8: PICTURE — which digits does a network get wrong? ─────────
# The 8 × 8 handwritten digits from the lecture. Open step-8.png.
try:
    from sklearn.datasets import load_digits
    digits = load_digits()
    Xd_tr, Xd_te, yd_tr, yd_te = train_test_split(digits.data / 16, digits.target, test_size=0.3, random_state=0)
    dnet = MLPClassifier(hidden_layer_sizes=(64,), max_iter=1000, random_state=0).fit(Xd_tr, yd_tr)
    pred = dnet.___(Xd_te)
    wrong = np.where(pred != yd_te)[0]
    fig, axes = plt.subplots(1, 8, figsize=(12, 2))
    for ax, k in zip(axes, wrong[:8]):
        ax.imshow(Xd_te[k].reshape(8, 8), cmap="gray_r"); ax.set_title(f"true {yd_te[k]}, said {pred[k]}", fontsize=9)
        ax.axis("off")
    plt.tight_layout(); plt.savefig(HERE / "step-8.png"); plt.close()
    print("test accuracy:", round(dnet.score(Xd_te, yd_te), 3), "  mistakes:", len(wrong), "of", len(yd_te))
    check(8, len(wrong), 11, "The verb that gives the model's answers for new data: predict",
          "A few mistakes out of 540, and most of them you would hesitate on too: 8 × 8 pixels is very little.")
except Exception as e:
    stuck(8, e)
