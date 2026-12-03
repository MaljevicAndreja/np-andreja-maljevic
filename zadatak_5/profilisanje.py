import cProfile
import pstats
import timeit

import numpy as np

from zadatak_5.monte_carlo import monte_carlo_python


def main():
    rng = np.random.default_rng(42)

    x = rng.random(1_000_000)
    y = rng.random(1_000_000)

    vrijeme = (
        timeit.timeit(
            lambda: monte_carlo_python(x, y),
            number=3,
        )
        / 3
    )

    print(f"Prosjecno vrijeme: {vrijeme:.4f} s")
    print(f"Procjena broja pi: {monte_carlo_python(x, y):.6f}")

    with cProfile.Profile() as profiler:
        monte_carlo_python(x, y)

    pstats.Stats(profiler).sort_stats("cumulative").print_stats(10)


if __name__ == "__main__":
    main()
