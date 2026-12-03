import numpy as np

from zadatak_5.monte_carlo import (
    monte_carlo_numba,
    monte_carlo_numpy,
    monte_carlo_python,
)


def test_python():
    x = np.array([0.0, 0.5, 0.9, 0.9])
    y = np.array([0.0, 0.5, 0.9, 0.9])

    assert monte_carlo_python(x, y) == 2.0


def test_numpy():
    x = np.array([0.0, 0.5, 0.9, 0.9])
    y = np.array([0.0, 0.5, 0.9, 0.9])

    assert monte_carlo_numpy(x, y) == 2.0


def test_numba():
    x = np.array([0.0, 0.5, 0.9, 0.9])
    y = np.array([0.0, 0.5, 0.9, 0.9])

    assert monte_carlo_numba(x, y) == 2.0


def test_isti_rezultati():
    rng = np.random.default_rng(42)

    x = rng.random(100_000)
    y = rng.random(100_000)

    rezultat = monte_carlo_python(x, y)

    assert rezultat == monte_carlo_numpy(x, y)
    assert rezultat == monte_carlo_numba(x, y)


def test_preciznost():
    rng = np.random.default_rng(42)

    x = rng.random(100_000)
    y = rng.random(100_000)

    rezultat = monte_carlo_numpy(x, y)

    assert abs(rezultat - np.pi) < 0.02
