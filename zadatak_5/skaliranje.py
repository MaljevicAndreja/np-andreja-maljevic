import timeit

import dask.array as da
import numpy as np

from zadatak_5.monte_carlo import (
    monte_carlo_numpy,
    monte_carlo_python,
)


def main():
    n = 10_000_000
    rng = np.random.default_rng(42)

    x = rng.random(n)
    y = rng.random(n)

    # Sekvencijalna Python verzija
    t_python = (
        timeit.timeit(
            lambda: monte_carlo_python(x, y),
            number=3,
        )
        / 3
    )

    # NumPy verzija
    t_numpy = (
        timeit.timeit(
            lambda: monte_carlo_numpy(x, y),
            number=3,
        )
        / 3
    )

    ocekivani_rezultat = monte_carlo_numpy(x, y)

    # Podjela podataka na manje djelove
    dx = da.from_array(x, chunks=500_000)
    dy = da.from_array(y, chunks=500_000)

    zadatak = 4 * ((dx**2 + dy**2) <= 1).sum() / n

    print(f"Broj tacaka: {n:,}")
    print(f"Python: {t_python:.6f} s")
    print(f"NumPy: {t_numpy:.6f} s")
    print()

    print(
        f"{'Radnici':<10} {'Vrijeme (s)':>12} "
        f"{'Pi':>12} {'Ubrzanje':>12} {'Skaliranje':>12}"
    )
    print("-" * 65)

    t_dask_1 = None

    for radnici in [1, 2, 4]:

        def izracunaj(broj_radnika=radnici):
            return zadatak.compute(
                scheduler="threads",
                num_workers=broj_radnika,
            )

        vrijeme = (
            timeit.timeit(
                izracunaj,
                number=3,
            )
            / 3
        )

        rezultat = izracunaj()

        assert rezultat == ocekivani_rezultat

        if t_dask_1 is None:
            t_dask_1 = vrijeme

        ubrzanje = t_python / vrijeme
        skaliranje = t_dask_1 / vrijeme

        print(
            f"{radnici:<10} {vrijeme:>12.6f} "
            f"{rezultat:>12.6f} {ubrzanje:>11.2f}x "
            f"{skaliranje:>11.2f}x"
        )


if __name__ == "__main__":
    main()
