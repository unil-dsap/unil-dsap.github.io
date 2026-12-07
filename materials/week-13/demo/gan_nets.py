import numpy as np

def new_net(rng, n_in, n_out, n_hid=32):    # one hidden layer
    W1 = rng.normal(0, 1, (n_in, n_hid)) / np.sqrt(n_in)
    W2 = rng.normal(0, 1, (n_hid, n_out)) / np.sqrt(n_hid)
    return {"W1": W1, "b1": np.zeros(n_hid),
            "W2": W2, "b2": np.zeros(n_out)}

def forge(G, z):                            # noise -> fakes
    h = np.maximum(z @ G["W1"] + G["b1"], 0)     # ReLU
    return h @ G["W2"] + G["b2"], h

def judge(D, x):                            # data -> P(real)
    h = np.tanh(x @ D["W1"] + D["b1"])
    p = 1 / (1 + np.exp(-(h @ D["W2"] + D["b2"])))
    return p, h

def detective_step(D, x, y, eta):           # lower D's loss
    p, h = judge(D, x)
    da = (p - y) / len(x)                   # session 10
    dh = da @ D["W2"].T * (1 - h ** 2)      # through tanh
    grad = {"W1": x.T @ dh, "b1": dh.sum(axis=0),
            "W2": h.T @ da, "b2": da.sum(axis=0)}
    for k in D:
        D[k] -= eta * grad[k]

def forger_step(G, D, z, eta):              # fool D
    fake, hg = forge(G, z)
    p, h = judge(D, fake)
    da = (p - 1) / len(z)                   # as if y = 1
    dh = da @ D["W2"].T * (1 - h ** 2)      # D: read only
    dx = dh @ D["W1"].T                     # into the fakes
    dg = dx @ G["W2"].T * (hg > 0)          # through ReLU
    grad = {"W1": z.T @ dg, "b1": dg.sum(axis=0),
            "W2": hg.T @ dx, "b2": dx.sum(axis=0)}
    for k in G:
        G[k] -= eta * grad[k]
