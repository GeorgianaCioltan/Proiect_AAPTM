# Task 2: Algoritm Convențional (Sortare) + Generator Seturi de Date

* **Responsabil:** Colega
* **Fază:** Implementare Cod (Python)
* **Fișier recomandat:** `baseline_si_date.py`
* **Status Kanban:** `Done` (`To Do` $\rightarrow$ `In Progress` $\rightarrow$ `Done`)

## 1. Obiectivul Task-ului

Acest task are două componente esențiale pentru validarea și compararea algoritmului QuickSelect randomizat:

1. **Algoritmul convențional (Baseline):** Implementarea calculului medianei prin sortarea clasică a șirului (`sorted()`), cu complexitate $O(n \log n)$, pentru a avea un punct de referință corect și ușor de comparat.
2. **Generatorul de seturi de date:** Crearea unei funcții care generează minim **3 seturi de date diferite** (cerința cere minim 2), astfel încât să putem observa comportamentul algoritmilor în scenarii variate.

## 2. Logica de implementare (Pas cu pas)

### A. Calculul medianei prin sortare (`mediana_sortare`)
1. **Validare input:** verificăm dacă șirul este gol; în caz afirmativ, aruncăm `ValueError`.
2. **Sortare fără modificarea originalului:** folosim `sorted(arr)`, care returnează o listă nouă sortată crescător (folosește algoritmul Timsort, $O(n \log n)$ în cazul mediu și cel mai defavorabil).
3. **Extragerea medianei:**
   * Dacă $n$ este **impar**: returnăm elementul din mijloc, `sortat[n // 2]`.
   * Dacă $n$ este **par**: returnăm media aritmetică a celor două elemente din mijloc, `(sortat[n // 2 - 1] + sortat[n // 2]) / 2.0`.

### B. Generarea celor 3 seturi de date (`genereaza_seturi_date`)
Pentru o dimensiune $n$ dată, generăm un dicționar cu 3 tipuri de intrări:
1. **Aleator uniform:** $n$ numere întregi generate aleator în intervalul $[-10^6, 10^6]$ (cazul general).
2. **Deja sortat crescător:** șirul $0, 1, 2, \dots, n-1$ (caz critic pentru variantele deterministe de QuickSelect, dar sigur pentru varianta Las Vegas).
3. **Multe duplicate:** $n$ numere întregi alese aleator doar din intervalul $[1, 20]$ (testează eficiența partiționării 3-way).

## 3. Codul Python (`baseline_si_date.py`)

```python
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
```

## 4. Criterii de acceptanță (Definition of Done)

Bifează înainte de a muta cardul în **Done** pe Kanban:

* [x] Funcția `mediana_sortare(arr)` returnează rezultatul corect atât pentru $n$ par, cât și pentru $n$ impar.
* [x] Funcția `mediana_sortare(arr)` aruncă `ValueError` pentru un șir gol și nu modifică lista originală.
* [x] Funcția `genereaza_seturi_date(n)` produce corect toate cele 3 seturi de date distincte.
* [x] Codul rulează fără erori pe exemplul de verificare rapidă și este pregătit să fie importat în modulul de benchmark (Task 4).