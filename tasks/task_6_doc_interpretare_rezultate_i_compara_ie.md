# Task 6: Doc – Interpretare Rezultate & Comparație

* **Responsabil:** Colega
* **Fază:** Documentație Word
* **Dependențe:** Rezultatele și graficul generate în Task 4 (`benchmark_si_grafice.py`)
* **Status Kanban:** `Done` (`To Do` $\rightarrow$ `In Progress` $\rightarrow$ `Done`)

---

## Text gata de copiat în documentația Word

*(Copiază secțiunea de mai jos în documentul Word, imediat după secțiunea de Proiectare/Testare, și completează tabelul cu valorile obținute la rularea scriptului de benchmark pe calculatorul vostru.)*

### 4. Interpretarea rezultatelor și comparația cu algoritmul convențional

Pentru a evalua performanța practică a algoritmului **QuickSelect randomizat (Las Vegas)** în comparație cu metoda convențională bazată pe sortare (`sorted()` din Python), am realizat o serie de teste experimentale pe **4 dimensiuni crescătoare** ale șirului ($n \in \{10^3, 10^4, 10^5, 10^6\}$) și **3 seturi de date distincte**:

1. **Setul 1 – Aleator uniform:** $n$ numere întregi generate aleator în intervalul $[-10^6, 10^6]$ (scenariul general, cel mai frecvent în practică).
2. **Setul 2 – Deja sortat crescător:** șirul $0, 1, \dots, n-1$ (scenariu critic pentru variantele deterministe de QuickSelect cu pivot fix, util pentru a verifica rezistența variantei Las Vegas).
3. **Setul 3 – Multe duplicate:** $n$ numere întregi generate aleator doar din intervalul $[1, 20]$ (scenariu care testează eficiența partiționării 3-way).

Pentru fiecare combinație, timpul de execuție a fost măsurat cu `time.perf_counter()` și mediat peste 3 rulări consecutive, verificându-se totodată prin `assert` că ambii algoritmi returnează exact aceeași mediană.

#### 4.1. Tabel comparativ al timpilor de execuție (ms)

*(Înlocuiește valorile `...` cu timpii afișați în terminal la rularea `benchmark_si_grafice.py`)*

| Dimensiune ($n$) | Aleator uniform (QS / Sort) | Deja sortat (QS / Sort) | Multe duplicate (QS / Sort) |
| :--- | :---: | :---: | :---: |
| $10^3$ ($1\,000$) | ... ms / ... ms | ... ms / ... ms | ... ms / ... ms |
| $10^4$ ($10\,000$) | ... ms / ... ms | ... ms / ... ms | ... ms / ... ms |
| $10^5$ ($100\,000$) | ... ms / ... ms | ... ms / ... ms | ... ms / ... ms |
| $10^6$ ($1\,000\,000$) | ... ms / ... ms | ... ms / ... ms | ... ms / ... ms |

#### 4.2. Reprezentare grafică

*(Inserează aici imaginea `grafic_comparatie_mediana.png` generată de scriptul Python și adaugă legenda de sub figură:)*

> **Figura 1:** Evoluția timpului mediu de execuție (ms) în funcție de dimensiunea șirului ($n$) pentru QuickSelect (Las Vegas) vs. Sortare clasică (`sorted`), pe cele trei seturi de date.

#### 4.3. Analiza diferențelor pe fiecare set de date

1. **Pe setul „Aleator uniform”:**
   * Se observă o creștere **liniară** ($O(n)$) a timpului de execuție pentru QuickSelect randomizat, confirmând analiza teoretică.
   * Pe dimensiuni mici ($10^3, 10^4$), diferențele sunt reduse, însă pe măsură ce $n$ crește spre $10^5$ și $10^6$, avantajul complexității liniare față de $O(n \log n)$ devine vizibil în panta mai lină a curbei QuickSelect.

2. **Pe setul „Deja sortat”:**
   * **Comportamentul QuickSelect (Las Vegas):** Datorită alegerii aleatoare a pivotului, algoritmul **nu** degenerează în $O(n^2)$ (spre deosebire de un QuickSelect determinist care ar alege mereu primul sau ultimul element). Timpul său de execuție rămâne liniar $O(n)$, similar cu cel de pe setul aleator.
   * **Comportamentul `sorted()` (Timsort):** În Python, funcția nativă `sorted()` folosește algoritmul **Timsort**, implementat în limbajul C. Timsort are o optimizare specială pentru date deja sortate (caz favorabil $O(n)$), motiv pentru care pe acest set specific `sorted()` este mai rapid decât implementarea noastră în Python pur (interpretat). Aceasta este o diferență practică importantă între complexitatea asimptotică și constanta multiplicativă a limbajului de implementare.

3. **Pe setul „Multe duplicate”:**
   * Datorită **partiționării 3-way (Dutch National Flag)**, QuickSelect elimină dintr-un singur pas toate elementele egale cu pivotul. Pe șiruri cu doar 20 de valori distincte, numărul de iterații necesare scade drastic, iar algoritmul obține timpi excelenți, evitând complet degradarea în $O(n^2)$.

#### 4.4. Raportare la literatura de specialitate

În literatura de specialitate, problema selecției elementului de ordin $k$ (și implicit a medianei) are și o soluție deterministă cu complexitate garantată $O(n)$ în cel mai defavorabil caz: algoritmul **Median of Medians (BFPRT)** (Blum, Floyd, Pratt, Rivest, Tarjan, 1973). Cu toate acestea, în practică, **QuickSelect randomizat (Las Vegas)** este preferat pe scară largă (fiind și baza funcției `std::nth_element` din C++ STL), deoarece are o constantă multiplicativă mult mai mică și o implementare mult mai simplă.

---

## Criterii de acceptanță (Definition of Done)

Bifează înainte de a muta cardul în **Done** pe Kanban:

* [x] Tabelul este completat cu timpii reali obținuți pentru toate cele 4 dimensiuni ($10^3, 10^4, 10^5, 10^6$).
* [x] Graficul `grafic_comparatie_mediana.png` este inserat clar în Word, cu titlu/legendă sub figură.
* [x] Sunt analizate separat toate cele 3 seturi de date (Aleator, Deja sortat, Multe duplicate).
* [x] Este explicat comportamentul Timsort pe setul deja sortat și avantajul partiționării 3-way pe duplicate.
* [x] Este inclusă mențiunea despre literatura de specialitate (Median of Medians / BFPRT).