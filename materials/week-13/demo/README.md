# Session 13 demo — adversarial models

| File | Role |
|---|---|
| faithful.csv | the data of Parts 1–4: 272 eruptions of the Old Faithful geyser (Yellowstone), the classic data set shipped with R as `faithful`: eruption length and wait between eruptions, in minutes |
| gan1d.py | pinned on the left: a GAN (generative adversarial network) that learns the geyser's waits (two bumps), from scratch |
| gan_nets.py | the two networks (forger G, detective D) and one training step for each; imported by gan1d.py and detective.py |
| detective.py | trains only the detective, against a "lazy forger" (one bell curve): compare with the best detective D* |
| mixture.py | session 11's Gaussian mixture used as a generator: draw fake waits by hand |
| fgsm.py | the fast gradient sign method by hand, against scikit-learn's MLP on the digits |
| fig/*.svg | the figures, drawn by ../verify/figures.py |

`../verify/figures.py` also trains everything that is too slow for a slide
(the digit GANs, the conditional GAN, the ring of eight clusters, the
memorising GAN, adversarial training, the fresh detectives, the seed checks)
and writes the resulting numbers to `../verify/trained.json`.
`../verify/values.py` reads that file; the deck builder fills every
`{{name}}` from it. `science_types.svg` (return series, seismogram, rock
microstructure) is a schematic drawn from simple formulas, not GAN output.

Rebuild from the repo root (figures take a few minutes):

    uv run --python 3.12 --with numpy --with pandas --with matplotlib --with scikit-learn --with scipy python content/weeks/week-13/verify/figures.py
    uv run --python 3.12 --with pyyaml --with pygments --with numpy --with pandas --with scikit-learn --with matplotlib python tools/codewalk/build.py content/weeks/week-13/slides.src.md

PyTorch, TensorFlow and JAX are shown on the slides as unrun snippets; nothing
here needs them.
