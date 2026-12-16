# Task 3: Tratare Cazuri Limită (Edge Cases)

* **Responsabil:** Tu

* **Fază:** Implementare Cod & Testare (Python)

* **Fișier recomandat:** `teste_edge_cases.py`

* **Dependențe:** `quickselect.py` (Task 1) și `baseline_si_date.py` (Task 2)

* **Status Kanban:** `To Do` $\rightarrow$ `In Progress` $\rightarrow$ `Done`

## 1. Obiectivul Task-ului

Verificarea automată a corectitudinii și robusteții algoritmului **QuickSelect randomizat (Las Vegas)** pe toate cazurile limită importante, comparând rezultatul obținut atât cu algoritmul convențional (`mediana_sortare`), cât și cu funcția standard din Python (`statistics.median`).

### Cazuri limită acoperite:

1. **Șir gol (`[]`)** — trebuie să arunce `ValueError` (fără crash neașteptat).

2. **Un singur element (`[42]`)** — mediana este chiar acel element.

3. **Două elemente (`[10, 20]`)** — media aritmetică a celor două elemente.

4. **Lungime impară vs. lungime pară** — verificare pe ambele ramuri ale formulei medianei.

5. **Numere negative și zero** — verificare că semnul și valoarea `0` nu afectează partiționarea.

6. **Toate elementele egale** — verifică faptul că partiționarea 3-way nu blochează algoritmul și nu cade în $O(n^2)$.

7. **Multe duplicate, șiruri deja sortate și numere reale (`float`)** — teste suplimentare de robustețe.

8. **Integritatea datelor de intrare** — verifică faptul că lista originală nu este modificată.

## 2. Codul Python (`teste_edge_cases.py`)

Salvează acest cod în același folder cu `quickselect.py` și `baseline_si_date.py`, apoi rulează-l cu `python teste_edge_cases.py`.

```
import statistics
from quickselect import mediana_quickselect
from baseline_si_date import mediana_sortare


def ruleaza_teste_edge_cases():
    print("=" * 72)
    print("TESTARE AUTOMATĂ CAZURI LIMITĂ (EDGE CASES)")
    print("=" * 72)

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
        copie_initiala = list(date)

        rez_qs = mediana_quickselect(date)
        rez_sort = mediana_sortare(date)
        rez_ref = float(statistics.median(date))

        # Verificăm atât egalitatea rezultatelor, cât și faptul că inputul a rămas nemodificat
        ok = (rez_qs == rez_sort == rez_ref) and (date == copie_initiala)
        status = "PASS" if ok else "FAIL"
        if not ok:
            toate_ok = False

        print(
            f"[{status}] {nume:<28} | QuickSelect: {rez_qs:<8} | "
            f"Sortare: {rez_sort:<8} | Ref: {rez_ref:<8}"
        )

    # Testare șir gol (trebuie să arunce ValueError la ambii algoritmi)
    for nume_alg, functie in [
        ("Șir gol (QuickSelect)", mediana_quickselect),
        ("Șir gol (Sortare)", mediana_sortare),
    ]:
        try:
            functie([])
            print(f"[FAIL] {nume_alg:<28} | Nu a aruncat ValueError!")
            toate_ok = False
        except ValueError as e:
            print(f"[PASS] {nume_alg:<28} | Excepție prinsă corect: {e}")

    print("-" * 72)
    if toate_ok:
        print("REZULTAT FINAL: TOATE TESTELE AU TRECUT CU SUCCES! (100% PASS)")
    else:
        print("REZULTAT FINAL: EXISTĂ TESTE PICATE! VERIFICAȚI IMPLEMENTAREA.")
    print("=" * 72)


if __name__ == "__main__":
    ruleaza_teste_edge_cases()

```

## 3. Ce trebuie să verifici la rulare (pentru Captura de ecran)

Când rulezi `python teste_edge_cases.py`, terminalul ar trebui să afișeze `[PASS]` în dreptul fiecărui caz și mesajul final:

`REZULTAT FINAL: TOATE TESTELE AU TRECUT CU SUCCES! (100% PASS)`

> **Sfat pentru documentație:** Păstrează o captură de ecran curată din terminal cu acest output — o vei folosi direct în secțiunea de testare a documentației Word!

## 4. Criterii de acceptanță (Definition of Done)

Bifează înainte de a muta cardul în **Done** pe Kanban:

* [x] Sunt testate toate cazurile obligatorii: șir gol, 1 element, 2 elemente, numere negative, toate elementele egale, lungime pară și lungime impară.

* [x] Pentru șirul gol, excepția `ValueError` este prinsă și verificată corect.

* [x] Rezultatele `mediana_quickselect` coincid $100\%$ cu `mediana_sortare` și `statistics.median`.

* [x] Lista originală nu este modificată după apelarea funcțiilor.

* [x] Scriptul rulează fără erori și toate testele afișează `[PASS]`.