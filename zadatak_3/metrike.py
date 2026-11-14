
from sklearn.metrics import accuracy_score, f1_score


def accuracy(y_tacno, y_pred):
    return accuracy_score(y_tacno, y_pred)


def f1(y_tacno, y_pred):
    return f1_score(y_tacno, y_pred, average="macro")


METRIKE = {
    "accuracy": accuracy,
    "f1": f1
}


def izracunaj_metriku(naziv, y_tacno, y_pred):
    if naziv not in METRIKE:
        raise ValueError("Nepoznata metrika")

    return METRIKE[naziv](y_tacno, y_pred)
