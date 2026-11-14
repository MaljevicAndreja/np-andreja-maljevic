
import pytest

from eksperiment import IrisEksperiment
from metrike import izracunaj_metriku
from modeli import napravi_model
from pracenje import PracenjeTreninga


def test_knn_model():
    model = napravi_model("knn")
    assert model.n_neighbors == 3


def test_stablo_model():
    model = napravi_model("stablo")
    assert model.random_state == 42


def test_logisticka_regresija():
    model = napravi_model("logisticka")
    assert model.max_iter == 200


def test_nepoznat_model():
    with pytest.raises(ValueError):
        napravi_model("nepostojeci")


def test_accuracy():
    rezultat = izracunaj_metriku(
        "accuracy", [0, 1, 2], [0, 1, 1]
    )
    assert rezultat == pytest.approx(2 / 3)


def test_observer():
    poruke = []
    pracenje = PracenjeTreninga()
    pracenje.dodaj_posmatraca(poruke.append)

    pracenje.obavijesti("Test poruka")

    assert poruke == ["Test poruka"]


def test_iris_eksperiment():
    eksperiment = IrisEksperiment("knn", "accuracy")
    rezultat = eksperiment.pokreni()

    assert 0 <= rezultat <= 1
