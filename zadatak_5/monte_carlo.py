import numpy as np
from numba import njit


def monte_carlo_python(x, y):
    inside = 0

    for i in range(len(x)):
        if x[i] ** 2 + y[i] ** 2 <= 1:
            inside += 1

    return 4 * inside / len(x)


def monte_carlo_numpy(x, y):
    inside = np.count_nonzero(x**2 + y**2 <= 1)
    return 4 * inside / len(x)


@njit
def monte_carlo_numba(x, y):
    inside = 0

    for i in range(len(x)):
        if x[i] ** 2 + y[i] ** 2 <= 1:
            inside += 1

    return 4 * inside / len(x)
