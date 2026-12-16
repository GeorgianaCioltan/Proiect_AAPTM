import random


def mediana_sortare(arr):
    """
    Algoritm convențional: sortează șirul în O(n log n) și extrage mediana.
    - Pentru n impar: elementul de pe poziția n // 2.
    - Pentru n par: media elementelor de pe pozițiile n // 2 - 1 și n // 2.
    """
    n = len(arr)
    if n == 0:
        raise ValueError("Nu se poate calcula mediana pentru un șir gol.")

    sortat = sorted(arr)
    if n % 2 == 1:
        return float(sortat[n // 2])
    else:
        return (sortat[n // 2 - 1] + sortat[n // 2]) / 2.0


def genereaza_seturi_date(n):
    """
    Generează 3 seturi de date diferite de dimensiune n:
    1. Aleator uniform: valori între -1.000.000 și 1.000.000
    2. Deja sortat: 0, 1, ..., n - 1
    3. Multe duplicate: valori doar între 1 și 20
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Dimensiunea n trebuie să fie un număr întreg.")
    if n <= 0:
        raise ValueError("Dimensiunea n trebuie să fie un număr pozitiv.")

    return {
        "Aleator uniform": [random.randint(-1_000_000, 1_000_000) for _ in range(n)],
        "Deja sortat": list(range(n)),
        "Multe duplicate": [random.randint(1, 20) for _ in range(n)],
    }


if __name__ == "__main__":
    # Verificare rapidă pentru Task 2
    random.seed(42)
    n_test = 11
    seturi = genereaza_seturi_date(n_test)

    print(f"Testare generator și algoritm convențional (n = {n_test}):\n")
    for nume_set, date in seturi.items():
        med = mediana_sortare(date)
        print(f"- {nume_set:<16} | Primele 6 elem: {date[:6]} ... | Mediana: {med}")
