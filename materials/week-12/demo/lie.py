from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

digits = load_digits()
X = digits.data / 16                      # 64 pixels in a row
y = (digits.target == 9).astype(int)      # 1 = a nine
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.3, random_state=0)

layers = (16, 16, 16, 16, 16, 16)         # six hidden layers
deep = MLPClassifier(hidden_layer_sizes=layers,
                     activation="logistic", random_state=0)
deep.fit(X_tr, y_tr)

acc = deep.score(X_te, y_te)
print("accuracy, test digits:", round(acc, 3))
print("training stopped after", deep.n_iter_, "epochs")
