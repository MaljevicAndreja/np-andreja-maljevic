
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier


def napravi_model(naziv):
    if naziv == "logisticka":
        return LogisticRegression(max_iter=200)
    elif naziv == "stablo":
        return DecisionTreeClassifier(random_state=42)
    elif naziv == "knn":
        return KNeighborsClassifier(n_neighbors=3)
    else:
        raise ValueError("Nepoznat model")
