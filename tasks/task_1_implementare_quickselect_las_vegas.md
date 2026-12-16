# Task 1: Implementare QuickSelect Randomizat (Tehnica Las Vegas)

- **Responsabil:** Tu
- **Fază:** Implementare Cod (Python)
- **Fișier recomandat:** `quickselect.py`
- **Status Kanban:** `Done` (`To Do` $\rightarrow$ `In Progress` $\rightarrow$ `Done`)

---

## 1. Obiectivul Task-ului

Implementarea algoritmului **QuickSelect randomizat** bazat pe tehnica **Las Vegas** pentru determinarea celui de-al $k$-lea cel mai mic element dintr-un șir nesortat și utilizarea acestuia pentru a calcula **mediana** șirului (atât pentru lungime impară, cât și pară).

### De ce este un algoritm Las Vegas?
- **Corectitudine $100\%$ garantată:** rezultatul returnat este mereu mediana exactă.
- **Timp de execuție aleator:** pivotul este ales aleator la fiecare pas (`random.randint`), ceea ce oferă o complexitate medie de $O(n)$, indiferent de ordinea inițială a elementelor.

---

## 2. Logica de implementare (Pas cu pas)

1. **Validare input:** verificăm dacă șirul este gol sau dacă indexul $k$ este invalid.
2. **Copie de siguranță:** lucrăm pe o copie a listei (`list(arr)`) pentru a nu modifica șirul original al apelantului.
3. **Alegerea pivotului (Las Vegas):** alegem un element aleator din sub-șirul curent.
4. **Partiționare 3-way (Dutch National Flag):** împărțim elementele în 3 liste:
   - `mai_mici`: elemente $< \text{pivot}$
   - `egale`: elemente $= \text{pivot}$
   - `mai_mari`: elemente $> \text{pivot}$
   *(Avantaj: chiar dacă șirul are foarte multe duplicate sau toate elementele egale, algoritmul rămâne $O(n)$ și nu cade în $O(n^2)$.)*
5. **Reducerea problemei (iterativ):**
   - Dacă $k < \text{len}(\text{mai\_mici})$ $\rightarrow$ continuăm pe `mai_mici`.
   - Dacă $k < \text{len}(\text{mai\_mici}) + \text{len}(\text{egale})$ $\rightarrow$ am găsit elementul, returnăm `pivot`.
   - Altfel $\rightarrow$ ajustăm $k \leftarrow k - (\text{len}(\text{mai\_mici}) + \text{len}(\text{egale}))$ și continuăm pe `mai_mari`.
6. **Calculul medianei:**
   - Dacă $n$ este **impar**: elementul de pe poziția $\lfloor n / 2 \rfloor$.
   - Dacă $n$ este **par**: media aritmetică a elementelor de pe pozițiile $n/2 - 1$ și $n/2$.

---

## 3. Codul Python (`quickselect.py`)

```python
import random


def quickselect_las_vegas(arr, k):
    """
    Găsește al k-lea cel mai mic element (indexat de la 0) folosind
    algoritmul QuickSelect randomizat (tehnica Las Vegas) cu partiționare 3-way.
    """
    if not arr:
        raise ValueError("Șirul nu poate fi gol.")
    if k < 0 or k >= len(arr):
        raise IndexError("Indexul k este în afara limitelor șirului.")

    curent = list(arr)  # Nu modificăm șirul original

    while True:
        # Alegere aleatoare a pivotului -> caracteristica Las Vegas
        pivot = curent[random.randint(0, len(curent) - 1)]

        mai_mici = [x for x in curent if x < pivot]
        egale = [x for x in curent if x == pivot]
        mai_mari = [x for x in curent if x > pivot]

        if k < len(mai_mici):
            curent = mai_mici
        elif k < len(mai_mici) + len(egale):
            return pivot
        else:
            k -= len(mai_mici) + len(egale)
            curent = mai_mari


def mediana_quickselect(arr):
    """
    Calculează mediana unui șir folosind QuickSelect (Las Vegas).
    - Pentru n impar: elementul de pe poziția n // 2.
    - Pentru n par: media elementelor de pe pozițiile n // 2 - 1 și n // 2.
    """
    n = len(arr)
    if n == 0:
        raise ValueError("Nu se poate calcula mediana pentru un șir gol.")

    if n % 2 == 1:
        return float(quickselect_las_vegas(arr, n // 2))
    else:
        stanga = quickselect_las_vegas(arr, n // 2 - 1)
        dreapta = quickselect_las_vegas(arr, n // 2)
        return (stanga + dreapta) / 2.0


if __name__ == "__main__":
    # Verificare rapidă pentru Task 1
    exemple = [
        [7, 1, 9, 3, 5],          # impar -> 5.0
        [12, 4, 8, 2],            # par -> 6.0
        [5, 5, 5, 5, 5],          # duplicate -> 5.0
        [-10, -2, 0, 4, 8, 12],   # negative + par -> 2.0
    ]

    for sir in exemple:
        print(f"Șir: {sir} -> Mediana: {mediana_quickselect(sir)}")
```

---

## 4. Criterii de acceptanță (Definition of Done)

Bifează înainte de a muta cardul în **Done** pe Kanban:

- [x] Funcția `quickselect_las_vegas(arr, k)` alege pivotul aleator la fiecare iterație.
- [x] Este implementată partiționarea 3-way (`mai_mici`, `egale`, `mai_mari`).
- [x] Funcția `mediana_quickselect(arr)` tratează corect atât șirurile de lungime pară, cât și pe cele de lungime impară.
- [x] Șirul original transmis ca parametru nu este modificat.
- [x] Codul rulează fără erori pe exemplele de verificare rapidă.