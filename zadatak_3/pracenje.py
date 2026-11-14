
class PracenjeTreninga:
    def __init__(self):
        self.posmatraci = []

    def dodaj_posmatraca(self, funkcija):
        self.posmatraci.append(funkcija)

    def obavijesti(self, poruka):
        for posmatrac in self.posmatraci:
            posmatrac(poruka)


def prikazi_poruku(poruka):
    print("ML eksperiment:", poruka)


def sacuvaj_poruku(poruka):
    with open("trening_log.txt", "a", encoding="utf-8") as fajl:
        fajl.write(poruka + "\n")
