from sklearn.datasets import load_digits, load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier

data = {"digits": load_digits(return_X_y=True),
        "tumours": load_breast_cancer(return_X_y=True)}
for name, (X, y) in data.items():
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.3, random_state=0)
    sc = StandardScaler().fit(X_tr)           # session 10
    X_tr, X_te = sc.transform(X_tr), sc.transform(X_te)
    logit = LogisticRegression(max_iter=5000).fit(X_tr, y_tr)
    net = MLPClassifier(hidden_layer_sizes=(64,),
                        max_iter=2000, random_state=0)
    net.fit(X_tr, y_tr)
    print(name, X.shape, "logistic:",
          round(logit.score(X_te, y_te), 3),
          "network:", round(net.score(X_te, y_te), 3))
