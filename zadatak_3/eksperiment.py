
from abc import ABC, abstractmethod

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

from metrike import izracunaj_metriku
from mjerenje import mjeri_vrijeme
from modeli import napravi_model
from pracenje import PracenjeTreninga, prikazi_poruku


class OsnovniEksperiment(ABC):
    @mjeri_vrijeme
    def pokreni(self):
        x, y = self.ucitaj_podatke()

        x_trening, x_test, y_trening, y_test = train_test_split(
            x, y, test_size=0.2, random_state=42
        )

        model = self.treniraj(x_trening, y_trening)
        rezultat = self.provjeri_model(model, x_test, y_test)

        return rezultat

    def ucitaj_podatke(self):
        podaci = load_iris()
        return podaci.data, podaci.target

    @abstractmethod
    def treniraj(self, x, y):
        pass

    @abstractmethod
    def provjeri_model(self, model, x, y):
        pass


class IrisEksperiment(OsnovniEksperiment):
    def __init__(self, naziv_modela, metrika):
        self.naziv_modela = naziv_modela
        self.metrika = metrika

        self.pracenje = PracenjeTreninga()
        self.pracenje.dodaj_posmatraca(prikazi_poruku)

    def treniraj(self, x, y):
        self.pracenje.obavijesti("Pocetak treniranja")

        model = napravi_model(self.naziv_modela)
        model.fit(x, y)

        self.pracenje.obavijesti("Treniranje zavrseno")
        return model

    def provjeri_model(self, model, x, y):
        predvidjanja = model.predict(x)
        return izracunaj_metriku(self.metrika, y, predvidjanja)


if __name__ == "__main__":
    eksperiment = IrisEksperiment("knn", "accuracy")
    rezultat = eksperiment.pokreni()

    print("Tacnost modela:", round(rezultat, 2))
