import random
import time
import matplotlib.pyplot as plt

from quickselect import mediana_quickselect
from baseline_si_date import mediana_sortare, genereaza_seturi_date


def masoara_timp(functie, arr, repetari=3):
    """
    Măsoară timpul mediu de execuție (în milisecunde) folosind time.perf_counter().
    Returnează tuplul (timp_mediu_ms, rezultat).
    """
    timpi = []
    rezultat = None
    for _ in range(repetari):
        start = time.perf_counter()
        rezultat = functie(arr)
        end = time.perf_counter()
        timpi.append((end - start) * 1000.0)  # conversie în milisecunde
    return sum(timpi) / len(timpi), rezultat


def ruleaza_benchmark_si_grafice():
    print("=" * 78)
    print("BENCHMARK COMPARATIV: QuickSelect (Las Vegas) vs. Sortare Clasică (Timsort)")
    print("=" * 78)

    dimensiuni = [10**3, 10**4, 10**5, 10**6]
    tipuri_seturi = ["Aleator uniform", "Deja sortat", "Multe duplicate"]

    rezultate = {
        tip: {"qs": [], "sort": []} for tip in tipuri_seturi
    }

    for n in dimensiuni:
        print(f"\n--- Dimensiune șir: n = {n:,} ---")
        seturi = genereaza_seturi_date(n)

        for tip, date in seturi.items():
            t_qs, med_qs = masoara_timp(mediana_quickselect, date, repetari=3)
            t_sort, med_sort = masoara_timp(mediana_sortare, date, repetari=3)

            # Validare că ambii algoritmi au produs exact aceeași mediană
            assert med_qs == med_sort, (
                f"EROARE: Rezultate diferite pentru '{tip}' (n={n}): "
                f"QS={med_qs}, Sort={med_sort}"
            )

            rezultate[tip]["qs"].append(t_qs)
            rezultate[tip]["sort"].append(t_sort)

            raport = t_sort / t_qs if t_qs > 0 else 0
            print(
                f"  {tip:<16} | QuickSelect: {t_qs:8.2f} ms | "
                f"Sortare: {t_sort:8.2f} ms | Mediana: {med_qs:<10} | "
                f"Raport (Sort/QS): {raport:.2f}x"
            )

    # Generare grafic comparativ (3 subplot-uri: câte unul pentru fiecare set de date)
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    fig.suptitle(
        "Comparație Timp de Execuție: QuickSelect (Las Vegas) vs. Sortare Clasică",
        fontsize=14,
        fontweight="bold",
    )

    etichete_x = [r"$10^3$", r"$10^4$", r"$10^5$", r"$10^6$"]
    pozitii_x = range(len(dimensiuni))

    for idx, tip in enumerate(tipuri_seturi):
        ax = axes[idx]
        ax.plot(
            pozitii_x,
            rezultate[tip]["qs"],
            marker="o",
            linewidth=2,
            label="QuickSelect (Las Vegas) - O(n)",
        )
        ax.plot(
            pozitii_x,
            rezultate[tip]["sort"],
            marker="s",
            linewidth=2,
            label="Sortare (Timsort) - O(n log n)",
        )
        ax.set_title(f"Set de date: {tip}", fontsize=11, fontweight="bold")
        ax.set_xticks(pozitii_x)
        ax.set_xticklabels(etichete_x)
        ax.set_xlabel("Dimensiune șir (n)")
        ax.set_ylabel("Timp mediu de execuție (ms)")
        ax.grid(True, linestyle="--", alpha=0.6)
        ax.legend()

    plt.tight_layout()
    nume_fisier = "grafic_comparatie_mediana.png"
    plt.savefig(nume_fisier, dpi=300)
    print(f"\n[INFO] Graficul comparativ a fost salvat cu succes ca '{nume_fisier}'.")
    plt.show()


if __name__ == "__main__":
    random.seed(42)  # Pentru reproductibilitate la generarea rezultatelor
    ruleaza_benchmark_si_grafice()
