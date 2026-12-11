# Ghid Complet Proiect: Mediana unui șir (QuickSelect Randomizat – Tehnica Las Vegas)

Acest document conține tot ce aveți nevoie de la început până la sfârșit: codul Python complet (cu teste și generare de grafice), structura și textul pentru documentația în Word, ghidul pentru capturile de ecran, scenariul de prezentare (5–10 minute) și pregătirea pentru întrebările profesorului.

---

## 1. Împărțirea Task-urilor (Kanban 50/50)

Puteți crea un board cu coloanele: **To Do**, **In Progress**, **Review**, **Done**.

| Fază | Task | Responsabil |
| :--- | :--- | :--- |
| **Cod** | Implementare QuickSelect Randomizat (Las Vegas) cu partiționare 3-way | **Tu** |
| **Cod** | Implementare algoritm convențional (`sorted`) + generator seturi de date | **Colega** |
| **Cod** | Testare automată cazuri limită (edge cases) | **Tu** |
| **Cod** | Modul benchmark (timpi de execuție) + generare grafice (`matplotlib`) | **Colega** |
| **Word** | Secțiunile: Cerință, Teoria Las Vegas, Proiectare & Complexitate | **Tu** |
| **Word** | Secțiunile: Interpretare rezultate, Tabel timpi, Grafice | **Colega** |
| **Word** | Capturi de ecran (rulare terminal, edge cases, seturi de date) | **Tu** |
| **Word** | Concluzii, Contribuția fiecăruia & Formatare finală Word | **Colega** |
| **Live** | Prezentare algoritm + Demo live cod (4 min) | **Tu** |
| **Live** | Prezentare grafice, comparație & concluzii (4 min) | **Colega** |

---

## 2. Configurare Mediu Python

Înainte de a rula codul, asigurați-vă că aveți instalată biblioteca `matplotlib` pentru generarea graficelor:

```bash
pip install matplotlib
```

Salvați codul de mai jos într-un fișier numit `proiect_mediana.py` și rulați-l cu `python proiect_mediana.py`. Va rula automat:
1. Testele pentru toate cazurile limită.
2. Demonstrația pe 3 seturi de date diferite.
3. Benchmark-ul comparativ și salvarea graficelor ca imagini `.png` (gata de inserat în Word).

---

## 3. Codul Python Complet (`proiect_mediana.py`)

> **Notă de nota 10:** Am folosit **partiționarea 3-way (Dutch National Flag)** în QuickSelect (`mai_mici`, `egale`, `mai_mari`). Avantajul major este că algoritmul rămâne $O(n)$ chiar și atunci când șirul are foarte multe duplicate sau toate elementele egale (unde varianta simplă ar putea degenera în $O(n^2)$).

```python
import random
import time
import statistics
import matplotlib.pyplot as plt


# ==============================================================================
# PARTEA 1: QUICKSELECT RANDOMIZAT (TEHNICA LAS VEGAS) - [Responsabil: Tu]
# ==============================================================================

def quickselect_las_vegas(arr, k):
    """
    Găsește al k-lea cel mai mic element (indexat de la 0) folosind
    algoritmul QuickSelect randomizat (tehnica Las Vegas).
    - Rezultatul este ÎNTOTDEAUNA corect (garantat 100%).
    - Timpul de execuție este variabilă aleatoare, cu medie O(n).
    Folosește partiționare 3-way pentru a gestiona eficient duplicatele.
    """
    if not arr:
        raise ValueError("Șirul nu poate fi gol.")
    if k < 0 or k >= len(arr):
        raise IndexError("Indexul k este în afara limitelor șirului.")

    curent = list(arr)  # Lucrăm pe o copie pentru a nu modifica șirul original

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
    - Pentru n par: media aritmetică a elementelor de pe pozițiile n // 2 - 1 și n // 2.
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


# ==============================================================================
# PARTEA 2: ALGORITM CONVENȚIONAL (SORTARE) - [Responsabil: Colega]
# ==============================================================================

def mediana_sortare(arr):
    """
    Algoritm convențional: sortează șirul în O(n log n) și extrage mediana.
    """
    n = len(arr)
    if n == 0:
        raise ValueError("Nu se poate calcula mediana pentru un șir gol.")

    sortat = sorted(arr)
    if n % 2 == 1:
        return float(sortat[n // 2])
    else:
        return (sortat[n // 2 - 1] + sortat[n // 2]) / 2.0


# ==============================================================================
# PARTEA 3: TESTARE CAZURI LIMITĂ (EDGE CASES) - [Responsabil: Tu]
# ==============================================================================

def ruleaza_teste_edge_cases():
    print("=" * 65)
    print("1. TESTARE CAZURI LIMITĂ (EDGE CASES)")
    print("=" * 65)

    cazuri = [
        ("Un singur element", [42]),
        ("Două elemente", [10, 20]),
        ("Lungime impară", [7, 1, 9, 3, 5]),
        ("Lungime pară", [12, 4, 8, 2]),
        ("Numere negative și zero", [-15, -3, 0, -100, 5, -1]),
        ("Toate elementele egale", [7, 7, 7, 7, 7, 7]),
        ("Multe duplicate", [1, 2, 2, 2, 2, 3, 1, 2, 5]),
        ("Șir deja sortat crescător", list(range(1, 102))),
        ("Șir sortat descrescător", list(range(100, 0, -1))),
        ("Numere reale (float)", [1.5, 2.75, 0.25, 3.5, 2.0]),
    ]

    toate_ok = True
    for nume, date in cazuri:
        rez_qs = mediana_quickselect(date)
        rez_sort = mediana_sortare(date)
        rez_ref = float(statistics.median(date))
        ok = (rez_qs == rez_sort == rez_ref)
        status = "PASS" if ok else "FAIL"
        if not ok:
            toate_ok = False
        print(f"[{status}] {nume:<28} | QuickSelect: {rez_qs:<8} | Sortare: {rez_sort:<8}")

    # Testare șir gol (trebuie să arunce ValueError)
    try:
        mediana_quickselect([])
        print("[FAIL] Șir gol nu a aruncat excepție!")
        toate_ok = False
    except ValueError as e:
        print(f"[PASS] {'Șir gol (excepție prinsă)':<28} | Mesaj: {e}")

    print("-" * 65)
    print(f"Rezultat general teste: {'TOATE TESTELE AU TRECUT!' if toate_ok else 'EXISTĂ ERORI!'}\n")


# ==============================================================================
# PARTEA 4: GENERARE SETURI DE DATE & BENCHMARK + GRAFICE - [Responsabil: Colega]
# ==============================================================================

def genereaza_seturi_date(n):
    """
    Generează 3 seturi de date diferite de dimensiune n:
    1. Aleator uniform
    2. Deja sortat crescător (caz problematic pentru QuickSelect fără randomizare)
    3. Multe duplicate (valori doar între 1 și 20)
    """
    return {
        "Aleator uniform": [random.randint(-1_000_000, 1_000_000) for _ in range(n)],
        "Deja sortat": list(range(n)),
        "Multe duplicate": [random.randint(1, 20) for _ in range(n)],
    }


def masoara_timp(functie, arr, repetari=3):
    """Măsoară timpul mediu de execuție (în milisecunde) peste mai multe rulări."""
    timpi = []
    for _ in range(repetari):
        start = time.perf_counter()
        rezultat = functie(arr)
        end = time.perf_counter()
        timpi.append((end - start) * 1000)  # ms
    return sum(timpi) / len(timpi), rezultat


def ruleaza_benchmark_si_grafice():
    print("=" * 65)
    print("2. BENCHMARK COMPARATIV (QuickSelect Las Vegas vs. Sortare)")
    print("=" * 65)

    dimensiuni = [10_000, 50_000, 100_000, 250_000, 500_000]
    tipuri_seturi = ["Aleator uniform", "Deja sortat", "Multe duplicate"]

    rezultate = {
        tip: {"qs": [], "sort": []} for tip in tipuri_seturi
    }

    for n in dimensiuni:
        print(f"\n--- Dimensiune șir: n = {n:,} ---")
        seturi = genereaza_seturi_date(n)

        for tip, date in seturi.items():
            t_qs, med_qs = masoara_timp(mediana_quickselect, date)
            t_sort, med_sort = masoara_timp(mediana_sortare, date)

            assert med_qs == med_sort, f"Diferență de rezultat la {tip}!"

            rezultate[tip]["qs"].append(t_qs)
            rezultate[tip]["sort"].append(t_sort)

            speedup = t_sort / t_qs if t_qs > 0 else 0
            print(
                f"  {tip:<16} | QuickSelect: {t_qs:7.2f} ms | "
                f"Sortare: {t_sort:7.2f} ms | Mediana: {med_qs:<10} | "
                f"Raport: {speedup:.2f}x"
            )

    # Generare grafic comparativ (3 subplot-uri, câte unul pentru fiecare set de date)
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    fig.suptitle(
        "Comparație Timp de Execuție: QuickSelect (Las Vegas) vs. Sortare Clasică",
        fontsize=14,
        fontweight="bold",
    )

    for idx, tip in enumerate(tipuri_seturi):
        ax = axes[idx]
        ax.plot(dimensiuni, rezultate[tip]["qs"], marker="o", linewidth=2, label="QuickSelect (Las Vegas) - O(n)")
        ax.plot(dimensiuni, rezultate[tip]["sort"], marker="s", linewidth=2, label="Sortare (Timsort) - O(n log n)")
        ax.set_title(f"Set de date: {tip}", fontsize=11, fontweight="bold")
        ax.set_xlabel("Dimensiune șir (n)")
        ax.set_ylabel("Timp mediu de execuție (ms)")
        ax.grid(True, linestyle="--", alpha=0.6)
        ax.legend()

    plt.tight_layout()
    plt.savefig("grafic_comparatie_mediana.png", dpi=300)
    print("\n[INFO] Graficul a fost salvat ca 'grafic_comparatie_mediana.png'.")
    plt.show()


if __name__ == "__main__":
    random.seed(42)  # Pentru reproductibilitate la teste; puteți comenta la demo live
    ruleaza_teste_edge_cases()
    ruleaza_benchmark_si_grafice()
```

---

## 4. Documentația Word (Text complet, gata de copiat și formatat)

Copiați structura de mai jos în Microsoft Word, adăugați o pagină de titlu frumoasă și inserați tabelul cu valorile obținute pe calculatorul vostru + graficul `grafic_comparatie_mediana.png` + capturile de ecran.

### Pagina de Titlu
* **Titlu proiect:** Determinarea medianei unui șir folosind algoritmul QuickSelect Randomizat (Tehnica Las Vegas)
* **Disciplina:** *[Numele materiei]*
* **Studenți:** *[Numele tău]* și *[Numele colegei]*
* **Grupa / Anul:** *[Grupa]*

---

### 1. Cerința problemei
Scopul acestui proiect este determinarea **medianei** unui șir nesortat de $n$ numere reale sau întregi, folosind algoritmul **QuickSelect randomizat** bazat pe tehnica **Las Vegas**, și compararea performanței acestuia cu metoda convențională bazată pe sortare.

Matematic, pentru un șir sortat $a_0 \le a_1 \le \dots \le a_{n-1}$, mediana $M$ este definită astfel:
$$M = \begin{cases} a_{\lfloor n/2 \rfloor}, & \text{dacă } n \text{ este impar} \\ \frac{a_{n/2 - 1} + a_{n/2}}{2}, & \text{dacă } n \text{ este par} \end{cases}$$

---

### 2. Tehnica algoritmică: Algoritmi Las Vegas & QuickSelect Randomizat

#### 2.1. Ce este un algoritm Las Vegas?
Algoritmii randomizați se împart în două mari categorii:
* **Monte Carlo:** au timp de execuție fix (determinist), dar rezultatul poate fi greșit cu o anumită probabilitate mică.
* **Las Vegas:** returnează **întotdeauna rezultatul corect** (probabilitate de corectitudine $100\%$), însă timpul de execuție este o variabilă aleatoare.

**QuickSelect randomizat** este un exemplu clasic de algoritm **Las Vegas**: alegerea aleatoare a pivotului influențează doar cât de repede converge algoritmul, nu și corectitudinea medianei găsite.

#### 2.2. Principiul de funcționare și proiectarea soluției
Algoritmul derivă din tehnica *Divide et Impera* utilizată în QuickSort, dar cu o diferență esențială: după partiționarea șirului în jurul unui pivot ales aleator, **nu** se continuă pe ambele jumătăți, ci **doar pe sub-șirul care conține poziția țintă $k$**.

Pentru a trata optim și șirurile cu multe duplicate, am proiectat soluția folosind **partiționare 3-way (Dutch National Flag)**:
1. Se alege un pivot $p$ uniform aleator din șirul curent.
2. Șirul se împarte în 3 liste: elemente $< p$, elemente $= p$ și elemente $> p$.
3. Dacă $k$ cade în zona elementelor $= p$, algoritmul se oprește și returnează $p$. Altfel, continuă iterativ doar pe lista corespunzătoare, ajustând $k$ dacă se trece în lista elementelor $> p$.

#### 2.3. Analiza complexității
* **Complexitate timp (caz mediu / așteptat):** $O(n)$, deoarece la fiecare pas dimensiunea problemei scade geometric ($n + \frac{n}{2} + \frac{n}{4} + \dots \approx 2n$).
* **Complexitate timp (cel mai defavorabil caz):** $O(n^2)$, dacă pivotul ales ar fi mereu minimul sau maximul; prin alegerea aleatoare, probabilitatea acestui caz devine neglijabilă indiferent de ordinea inițială a datelor.
* **Algoritmul convențional (sortare):** $O(n \log n)$ în medie și cel mai rău caz.

---

### 3. Tratarea cazurilor limită (Edge Cases)
Pentru a asigura robustețea aplicației, au fost implementate și testate automat următoarele cazuri:
* Șir gol (aruncă excepție `ValueError` tratată corespunzător).
* Șir cu 1 element și șir cu 2 elemente.
* Șiruri de lungime pară vs. impară.
* Numere negative, zero și numere reale (`float`).
* Toate elementele egale și șiruri cu foarte multe duplicate (rezolvate în $O(n)$ datorită partiționării 3-way).
* Șiruri deja sortate crescător și descrescător.

*(Inserați aici **Captura de ecran 1**: output-ul din terminal cu toate testele `[PASS]`)*

---

### 4. Interpretarea rezultatelor și comparația cu algoritmul convențional

Am testat ambii algoritmi pe **3 seturi de date distincte**:
1. **Aleator uniform:** numere generate aleator în $[-10^6, 10^6]$.
2. **Deja sortat:** șir crescător $0, 1, \dots, n-1$.
3. **Multe duplicate:** valori aleatoare doar din intervalul $[1, 20]$.

*(Completați tabelul de mai jos cu timpii obținuți la rularea pe laptopul vostru)*

| Dimensiune ($n$) | Set: Aleator (QS vs Sort) | Set: Deja sortat (QS vs Sort) | Set: Duplicate (QS vs Sort) |
| :--- | :--- | :--- | :--- |
| $10\,000$ | ... ms / ... ms | ... ms / ... ms | ... ms / ... ms |
| $50\,000$ | ... ms / ... ms | ... ms / ... ms | ... ms / ... ms |
| $100\,000$ | ... ms / ... ms | ... ms / ... ms | ... ms / ... ms |
| $250\,000$ | ... ms / ... ms | ... ms / ... ms | ... ms / ... ms |
| $500\,000$ | ... ms / ... ms | ... ms / ... ms | ... ms / ... ms |

*(Inserați aici **Graficul**: `grafic_comparatie_mediana.png`)*
*(Inserați aici **Captura de ecran 2**: output-ul din terminal cu benchmark-ul)*

#### Observații cheie pentru interpretare (foarte apreciate de profesori!):
1. **Pe setul aleator uniform:** QuickSelect crește liniar ($O(n)$) și depășește clar sortarea pe dimensiuni mari (sau are o pantă de creștere mult mai mică).
2. **Pe setul „Deja sortat”:** Aici apare un detaliu interesant specific Python! Funcția `sorted()` din Python folosește **Timsort**, care detectează șirurile deja sortate și rulează în $O(n)$ în C (fiind foarte rapidă). În schimb, pentru QuickSelect randomizat, faptul că șirul e deja sortat **nu îl face să cadă în $O(n^2)$** (cum ar face un QuickSelect determinist cu pivot pe prima/ultima poziție).
3. **Pe setul „Multe duplicate”:** Datorită partiționării 3-way, QuickSelect elimină dintr-un singur pas toate duplicatele egale cu pivotul, obținând performanțe excelente.

---

### 5. Concluzii
* **S-a adeverit ipoteza?** Da. Algoritmul QuickSelect randomizat (Las Vegas) a returnat **100% rezultate corecte** pe toate testele și seturile de date, demonstrând o creștere liniară a timpului de execuție $O(n)$ în practică.
* **Când este recomandat?** Atunci când avem volume mari de date nesortate și avem nevoie doar de mediană (sau al $k$-lea element), fără a fi necesară sortarea întregului șir.
* **Limitări în Python:** Deși asimptotic $O(n) < O(n \log n)$, funcția `sorted()` din Python este implementată în C (Timsort), având o constantă multiplicativă foarte mică. Într-un limbaj compilat (ex. C++) sau pe seturi foarte mari de date nesortate, avantajul QuickSelect devine și mai pronunțat.

---

### 6. Contribuția fiecărui membru al echipei
* **[Numele tău]:** Implementarea algoritmului QuickSelect randomizat (Las Vegas) cu partiționare 3-way, suita de teste pentru cazurile limită, documentarea teoriei și a proiectării, realizarea capturilor de ecran.
* **[Numele colegei]:** Implementarea algoritmului convențional, generarea celor 3 seturi de date, modulul de benchmark și generare a graficelor (`matplotlib`), analiza rezultatelor, concluziile și formatarea finală a documentației.

---

## 5. Ghid Capturi de Ecran (Ce screenshot-uri să puneți în Word)

1. **Screenshot 1:** Terminalul după rularea secțiunii `1. TESTARE CAZURI LIMITĂ` (să se vadă toate liniile cu `[PASS]` și `TOATE TESTELE AU TRECUT!`).
2. **Screenshot 2:** Terminalul cu tabelul de timpi din secțiunea `2. BENCHMARK COMPARATIV` (să se vadă toate cele 3 seturi de date).
3. **Imaginea 3:** Graficul generat automat `grafic_comparatie_mediana.png`.

---

## 6. Scenariu Prezentare Live (8 minute – exact în intervalul 5–10 min)

* **Minutul 0–2 (Tu):** Prezinți pe scurt cerința (mediana unui șir par/impar) și explici **de ce QuickSelect randomizat este un algoritm Las Vegas** (rezultat mereu corect, timp aleator $O(n)$ mediu). Menționezi și de ce ați ales partiționarea 3-way (pentru duplicate).
* **Minutul 2–4 (Tu – Demo Live):** Deschizi codul în Python, arăți funcția `quickselect_las_vegas` (linia cu `random.randint`) și **rulezi codul live** în terminal. Arăți că toate testele pentru edge cases trec (`PASS`).
* **Minutul 4–6 (Colega):** Explică cele 3 seturi de date folosite pentru testare (aleator, deja sortat, multe duplicate) și prezintă **graficul comparativ** cu sortarea clasică (`sorted`).
* **Minutul 6–8 (Colega):** Prezintă **interpretarea rezultatelor** (inclusiv observația despre Timsort pe șirul deja sortat – asta va impresiona profesorul) și **concluziile finale**.

---

## 7. Întrebări probabile de la profesor + Răspunsuri de nota 10

1. **Întrebare:** *De ce este acesta un algoritm Las Vegas și nu Monte Carlo?*
   * **Răspuns:** Pentru că garantează 100% corectitudinea rezultatului (mediana returnată este mereu exactă), iar aleatorismul (alegerea pivotului) afectează doar timpul de execuție. Un algoritm Monte Carlo ar avea timp fix, dar ar putea greși rezultatul cu o anumită probabilitate.

2. **Întrebare:** *Care este cel mai prost caz (worst-case) și cum îl evităm?*
   * **Răspuns:** Cel mai prost caz este $O(n^2)$, dacă am alege mereu cel mai mic sau cel mai mare element ca pivot. Prin alegerea aleatoare a pivotului, niciun input (nici măcar un șir deja sortat) nu poate forța worst-case-ul în mod determinist, iar timpul mediu rămâne $O(n)$.

3. **Întrebare:** *De ce a fost mai rapid `sorted()` pe șirul deja sortat?*
   * **Răspuns:** Python folosește algoritmul **Timsort** (implementat în C), care are un caz favorabil $O(n)$ pentru date deja sortate. În schimb, QuickSelect-ul nostru rulează în Python pur (interpretat), unde constanta multiplicativă este mai mare, dar își păstrează complexitatea liniară $O(n)$ pe orice tip de date.

4. **Întrebare:** *Ce se întâmplă dacă toate elementele din șir sunt egale?*
   * **Răspuns:** Pentru că am folosit partiționare 3-way (`mai_mici`, `egale`, `mai_mari`), toate elementele intră în lista `egale`, iar algoritmul se oprește din prima iterație în $O(n)$, fără să cadă în $O(n^2)$.

5. **Întrebare:** *Există vreun algoritm determinist cu $O(n)$ garantat în worst-case?*
   * **Răspuns:** Da, algoritmul **Median of Medians** (BFPRT), dar în practică are o constantă multiplicativă mult mai mare și este mai lent decât QuickSelect randomizat.