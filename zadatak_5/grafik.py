from pathlib import Path

import matplotlib.pyplot as plt


def main():
    folder = Path(__file__).parent

    # Rezultati za milion tacaka
    metode = ["Python", "NumPy", "Numba"]
    ubrzanja = [1.0, 83.93, 264.79]

    fig, ax = plt.subplots(figsize=(8, 5))

    bars = ax.bar(
        metode,
        ubrzanja,
        color=["#94a3b8", "#3b82f6", "#16a34a"],
    )

    ax.bar_label(bars, fmt="%.2fx", padding=5)
    ax.axhline(
        5,
        color="red",
        linestyle="--",
        label="Minimalno trazeno ubrzanje",
    )

    ax.set_title("Ubrzanje Monte Carlo simulacije")
    ax.set_ylabel("Ubrzanje u odnosu na Python")
    ax.set_ylim(0, 300)
    ax.legend()

    fig.tight_layout()
    fig.savefig(folder / "ubrzanje.png", dpi=150)
    plt.close(fig)

    # Dask skaliranje za 10 miliona tacaka
    radnici = [1, 2, 4]
    vremena = [0.086492, 0.016574, 0.016399]

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.plot(radnici, vremena, marker="o", color="#3b82f6")

    ax.set_title("Dask skaliranje - 10 miliona tacaka")
    ax.set_xlabel("Broj radnika")
    ax.set_ylabel("Vrijeme izvrsavanja (s)")
    ax.set_xticks(radnici)
    ax.grid(alpha=0.3)

    fig.tight_layout()
    fig.savefig(folder / "dask_skaliranje.png", dpi=150)
    plt.close(fig)

    print("Grafikoni su uspjesno kreirani!")


if __name__ == "__main__":
    main()
