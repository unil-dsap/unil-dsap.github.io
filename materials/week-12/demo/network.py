from sklearn.datasets import make_moons
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler

X, y = make_moons(200, noise=0.2, random_state=0)
X_test, y_test = make_moons(1000, noise=0.2, random_state=1)
scaler = StandardScaler().fit(X)              # session 10
X, X_test = scaler.transform(X), scaler.transform(X_test)

logit = LogisticRegression().fit(X, y)
net = MLPClassifier(hidden_layer_sizes=(16,),
                    learning_rate_init=0.01,
                    max_iter=5000, random_state=0).fit(X, y)

print("training points:", len(y), "test points:", len(y_test))
for name, model in [("logistic", logit), ("network", net)]:
    acc = model.score(X_test, y_test)         # accuracy
    print(name, "test accuracy:", round(acc, 3))
