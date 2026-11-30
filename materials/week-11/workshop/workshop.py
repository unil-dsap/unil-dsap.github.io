# ═══════════════════════════════════════════════════════════════════
#  Session 11 workshop: what is in the news, if nobody tells us?
#  The same 2,264 sentences from financial news as last week (Financial
#  PhraseBank, Malo et al. 2014, CC BY-NC-SA 3.0) and the same 768-number
#  embeddings (EmbeddingGemma). Today we HIDE the labels and let the
#  data group itself into TOPICS: topic modelling, the simple way.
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
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                 # draw into files, not windows
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import adjusted_rand_score
from sklearn.feature_extraction.text import CountVectorizer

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
# ───────────────────────────────────────────────────────────────────


# ── Step 1: load the sentences and their embeddings ───────────────────
# We keep the labels aside: the methods never see them. We look at them
# only in step 8, to check what was found.
try:
    news = pd.read_csv(HERE / "phrasebank.csv")
    E = np.___(HERE / "embeddings.npy")
    E = E / np.linalg.norm(E, axis=1, keepdims=True)     # every sentence on the unit sphere: distance = meaning
    print(len(news), "sentences;", E.shape[1], "numbers per sentence")
    check(1, E.shape, (2264, 768), "Which numpy function reads a .npy file?",
          "2,264 points in a space with 768 axes. Nobody can look at that directly.")
except Exception as e:
    stuck(1, e)


# ── Step 2: PCA, how much does each direction explain? ────────────────
try:
    pca = PCA().___(E)
    share = pca.explained_variance_ratio_
    print("first 5 components explain:", (100 * share[:5]).round(1), "%")
    n50 = int(np.searchsorted(share.cumsum(), 0.5)) + 1
    print("components needed for 50 % of the spread:", n50)
    check(2, n50, 44, "The scikit-learn verb that learns from the data.",
          "PC1 explains only about 7 %, and half of the spread needs dozens of components. Unlike the stocks "
          "(PC1 = the market), meaning is spread over many directions: we will group in all 768, and use PCA only to draw.")
except Exception as e:
    stuck(2, e)


# ── Step 3: agglomerative clustering, 10 topics ───────────────────────
# Start with every sentence alone; repeatedly merge the two closest groups
# (Ward: the merge that adds the least spread), until 10 groups are left.
try:
    agg = AgglomerativeClustering(n_clusters=10, linkage="ward")
    topic = agg.___(E)
    sizes = pd.Series(topic).value_counts()
    print("sentences per topic:", sizes.to_dict())
    check(3, int(sizes.max()), 849, "fit and predict in one call: fit_predict",
          "Ten topics, from one big group of general company news down to a few dozen sentences each.")
except Exception as e:
    stuck(3, e)


# ── Step 4: the linkage decides ───────────────────────────────────────
# Same data, but merge by AVERAGE distance instead of Ward.
try:
    avg = AgglomerativeClustering(n_clusters=10, linkage=___, metric="cosine").fit_predict(E)
    print("sentences per group with average linkage:", sorted(np.bincount(avg), reverse=True))
    check(4, int(np.bincount(avg).max()), 2193, "The comment says which linkage: \"average\".",
          "One giant group and nine crumbs: average linkage keeps adding sentences to the big group (chaining). "
          "Ward avoids it by penalising big spread. Same algorithm family, very different answer.")
except Exception as e:
    stuck(4, e)


# ── Step 5: name each topic by its words ──────────────────────────────
# For each topic, the words that are frequent IN it but rare in the others
# (TF-IDF with one 'document' per topic), and one example sentence.
try:
    vec = CountVectorizer(stop_words="english", token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z]+\b", min_df=3)
    X = vec.fit_transform(news["sentence"])
    words = vec.get_feature_names_out()
    T = np.vstack([np.asarray(X[topic == t].sum(axis=0)).ravel() for t in range(10)])
    tfidf = T / T.sum(axis=1, keepdims=True) * np.log(1 + T.sum() / (T.sum(axis=0) + 1))
    top6 = {}
    for t in sizes.index:                                    # biggest topic first
        top6[t] = words[np.argsort(tfidf[t])[___][::-1]]
        print(f"  topic {t} ({sizes[t]:4}): {', '.join(top6[t])}")
        print(f"        e.g. {news['sentence'][np.where(topic == t)[0][0]][:100]}")
    # a short name: the first 3 words that are not in the top words of 3 or more topics (eur, profit...)
    common = pd.Series([w for t in top6 for w in top6[t]]).value_counts()
    names = {t: ", ".join([w for w in top6[t] if common[w] < 3][:3]) for t in top6}
    print("short names:", names)
    check(5, "loss" in names[6], True, "The 6 LARGEST scores are at the end of argsort: [-6:]",
          "Real topics: company news, profits up, shares, contracts, market sales, losses, 'details not disclosed', "
          "schedules... This is topic modelling: groups of meaning, named by their words.")
except Exception as e:
    stuck(5, e)


# ── Step 6: PICTURE, the topic map ────────────────────────────────────
# PCA squeezes the 768 numbers into 2, only to draw; colour = topic. Open step-6.png.
try:
    P2 = PCA(n_components=___).fit_transform(E)
    plt.figure(figsize=(7.5, 5.5))
    for t in sizes.index:
        m = topic == t
        plt.scatter(P2[m, 0], P2[m, 1], s=6, label=f"{t}: {names[t]}")
    plt.legend(fontsize=7, markerscale=2); plt.xlabel("PC1"); plt.ylabel("PC2")
    plt.title("Ten topics, drawn with the first two components")
    plt.tight_layout(); plt.savefig(HERE / "step-6.png"); plt.close()
    check(6, P2.shape, (2264, 2), "Keep how many components for a flat picture?",
          "Some topics sit apart, others overlap: the picture keeps only 2 of 768 directions, the topics use all of them.")
except Exception as e:
    stuck(6, e)


# ── Step 7: PICTURE, the tree of topics ───────────────────────────────
# One point per topic (the average of its sentences), and a dendrogram of
# those 10 points: which topics are neighbours? Open step-7.png.
try:
    from scipy.cluster.hierarchy import linkage, dendrogram
    centres = np.vstack([E[topic == t].mean(axis=0) for t in range(10)])
    Z = linkage(centres, method=___)
    plt.figure(figsize=(8, 4.5))
    dendrogram(Z, labels=[f"{t}: {names[t]}" for t in range(10)], orientation="right")
    plt.tight_layout(); plt.savefig(HERE / "step-7.png"); plt.close()
    check(7, len(Z), 9, "Same linkage as in step 3: \"ward\".",
          "10 topics, 9 merges. The topics about results in numbers join each other first, far from company news.")
except Exception as e:
    stuck(7, e)


# ── Step 8: PICTURE, only now: which topics are bad news? ─────────────
# The hidden labels, finally: the share of each label inside each topic. Open step-8.png.
try:
    mix = pd.crosstab(topic, news["label"], normalize=___)
    mix.index = [f"{t}: {names[t]}" for t in mix.index]
    mix = mix.sort_values("negative")
    print((100 * mix).round(0))
    mix[["negative", "neutral", "positive"]].plot.barh(stacked=True, figsize=(8, 4.5),
                                                       color=["tab:red", "lightgrey", "tab:green"])
    plt.legend(loc="upper left", bbox_to_anchor=(1, 1)); plt.xlabel("share of the topic")
    plt.tight_layout(); plt.savefig(HERE / "step-8.png"); plt.close()
    check(8, round(float(mix["negative"].max()), 2), 0.76, "Shares per ROW (per topic): normalize=\"index\"",
          "Without ever seeing a label, the topics split good from bad news: the 'profit up' topic is mostly positive, "
          "the 'loss' topic mostly negative, and many topics are simply neutral facts.")
except Exception as e:
    stuck(8, e)


# ═══ ★ Faster? Three more steps ═══════════════════════════════════

# ── ★ Step 9: k-means, 10 groups: the same topics? ─────────────────────
# The adjusted Rand index compares two groupings: 1 = identical, 0 = no better than chance.
try:
    km = KMeans(n_clusters=10, n_init=10, random_state=0).fit_predict(E)
    ari = adjusted_rand_score(topic, ___)
    print("agreement between Ward and k-means:", round(ari, 3))
    check(9, round(ari, 3), 0.296, "Compare the two groupings: topic and km.",
          "Partly the same topics, not exactly: two reasonable methods, two groupings. There is no single 'true' answer without labels.")
except Exception as e:
    stuck(9, e)


# ── ★ Step 10: the same with word counts ──────────────────────────────
# k-means with 3 groups on the bag of words: name the smallest group.
try:
    counts = CountVectorizer(stop_words="english").fit(news["sentence"])
    Xc = counts.transform(news["sentence"])
    g = KMeans(n_clusters=3, n_init=10, random_state=0).fit_predict(Xc)
    small = np.bincount(g).argmin()
    mean_count = np.asarray(Xc[g == small].mean(axis=0)).ravel()
    top = counts.get_feature_names_out()[np.argsort(mean_count)[___][::-1]]
    print("group sizes:", np.bincount(g).tolist(), "  smallest group:", ", ".join(top))
    check(10, "mln" in top, True, "The 6 largest averages: argsort(...)[-6:]",
          "The smallest group is 'mln', 'euro': results written with another spelling than 'EUR mn'. "
          "Word counts group by how things are WRITTEN; embeddings by what they MEAN.")
except Exception as e:
    stuck(10, e)


# ── ★ Step 11: PCA by hand ────────────────────────────────────────────
# The first component is the eigenvector of the covariance matrix with the largest eigenvalue.
try:
    C = np.cov(E, rowvar=False)                 # 768 × 768
    values, vectors = np.linalg.eigh(C)         # eigenvalues in increasing order
    pc1 = vectors[:, ___]
    agree = abs(float(pc1 @ pca.components_[0]))
    print("|my PC1 · scikit-learn PC1| =", round(agree, 4))
    check(11, round(agree, 3), 1.0, "eigh sorts from small to large: the largest is the LAST one, [-1].",
          "The same direction (the sign can flip: −PC1 is as good as PC1). PCA is one eigenvector problem.")
except Exception as e:
    stuck(11, e)
