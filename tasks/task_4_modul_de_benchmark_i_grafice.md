# Task 4: Modul de Benchmark & Grafice

* **Responsabil:** Colega
* **Fază:** Implementare Cod & Analiză Performanță (Python)
* **Fișier recomandat:** `benchmark_si_grafice.py`
* **Dependențe:** `quickselect.py` (Task 1), `baseline_si_date.py` (Task 2) și biblioteca `matplotlib`
* **Status Kanban:** `Done` (`To Do` $\rightarrow$ `In Progress` $\rightarrow$ `Done`)

## 1. Obiectivul Task-ului

Evaluarea practică a performanței algoritmului **QuickSelect randomizat (Las Vegas)** în comparație cu algoritmul convențional bazat pe sortare (`sorted()`), prin:

1. Măsurarea precisă a timpilor de execuție folosind `time.perf_counter()` (media peste mai multe rulări, pentru a elimina fluctuațiile).
2. Testarea pe dimensiuni crescătoare: $10^3$, $10^4$, $10^5$ și $10^6$ elemente.
3. Testarea pe toate cele **3 seturi de date distincte** (Aleator uniform, Deja sortat, Multe duplicate).
4. Generarea și salvarea automată a unui grafic comparativ (`grafic_comparatie_mediana.png`) cu `matplotlib`, gata de inserat în documentația Word.

## 2. Pregătire Mediu

Dacă `matplotlib` nu este instalat deja, rulează în terminal:

```bash
pip install matplotlib
```

## 3. Codul Python (`benchmark_si_grafice.py`)

Salvează acest fișier în același folder cu `quickselect.py` și `baseline_si_date.py`, apoi rulează-l cu `python benchmark_si_grafice.py`.

```python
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
```

## 4. Ce trebuie salvat pentru Documentația Word

1. **Tabelul din terminal:** Copiază timpii afișați pentru fiecare $n \in \{10^3, 10^4, 10^5, 10^6\}$ în tabelul din documentația Word (și fă o captură de ecran curată din terminal).
2. **Graficul salvat:** Inserează imaginea `grafic_comparatie_mediana.png` (salvată automat la 300 DPI) în secțiunea de *Interpretare a rezultatelor*.

## 5. Criterii de acceptanță (Definition of Done)

Bifează înainte de a muta cardul în **Done** pe Kanban:

* [x] Timpii sunt măsurați folosind `time.perf_counter()` și mediați peste minim 3 rulări.
* [x] Benchmark-ul rulează pe toate cele 4 dimensiuni: $10^3, 10^4, 10^5, 10^6$.
* [x] Sunt testate toate cele 3 seturi de date (Aleator uniform, Deja sortat, Multe duplicate).
* [x] Validarea `assert med_qs == med_sort` trece pentru toate rulările.
* [x] Graficul `grafic_comparatie_mediana.png` este generat clar, cu titluri, etichete pe axe și legendă.