import timeit

import numpy as np

from zadatak_5.monte_carlo import (
    monte_carlo_numba,
    monte_carlo_numpy,
    monte_carlo_python,
)


def main():
    rng = np.random.default_rng(42)

    x = rng.random(1_000_000)
    y = rng.random(1_000_000)

    # Prvi poziv sluzi za kompajliranje Numba funkcije
    monte_carlo_numba(x, y)

    metode = {
        "Python": monte_carlo_python,
        "NumPy": monte_carlo_numpy,
        "Numba": monte_carlo_numba,
    }

    pocetno_vrijeme = None
    ocekivani_rezultat = monte_carlo_python(x, y)

    print(f"{'Metoda':<10} {'Vrijeme (s)':>15} {'Pi':>12} {'Ubrzanje':>12}")
    print("-" * 55)

    for naziv, funkcija in metode.items():
        vrijeme = (
            timeit.timeit(
                lambda funkcija=funkcija: funkcija(x, y),
                number=5,
            )
            / 5
        )

        rezultat = funkcija(x, y)

        if pocetno_vrijeme is None:
            pocetno_vrijeme = vrijeme

        ubrzanje = pocetno_vrijeme / vrijeme

        assert np.isclose(rezultat, ocekivani_rezultat)

        print(f"{naziv:<10} {vrijeme:>15.6f} {rezultat:>12.6f} {ubrzanje:>11.2f}x")


if __name__ == "__main__":
    main()
