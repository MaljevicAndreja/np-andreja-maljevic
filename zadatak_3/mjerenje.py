
import time
from functools import wraps


def mjeri_vrijeme(funkcija):
    @wraps(funkcija)
    def nova_funkcija(*args, **kwargs):
        pocetak = time.perf_counter()

        rezultat = funkcija(*args, **kwargs)

        kraj = time.perf_counter()
        trajanje = kraj - pocetak

        print(f"Vrijeme izvrsavanja: {trajanje:.4f} sekundi")
        return rezultat

    return nova_funkcija
