# Task 5: Doc – Cerință, Tehnica Las Vegas & Proiectare

* **Responsabil:** Tu
* **Fază:** Documentație Word
* **Status Kanban:** `To Do` $\rightarrow$ `In Progress` $\rightarrow$ `Done`

---

## Text gata de copiat în documentația Word

*(Poți copia secțiunile de mai jos direct în Microsoft Word și să aplici stilurile Heading 1 / Heading 2.)*

---

### 1. Cerința problemei

Scopul acestui proiect este proiectarea, implementarea și analiza unui algoritm eficient pentru determinarea **medianei** unui șir nesortat de $n$ numere (întregi sau reale), utilizând algoritmul **QuickSelect randomizat** bazat pe tehnica **Las Vegas**.

Fie un șir $A = (a_0, a_1, \dots, a_{n-1})$ de lungime $n \ge 1$, iar $A' = (a'_0, a'_1, \dots, a'_{n-1})$ varianta sa sortată crescător ($a'_0 \le a'_1 \le \dots \le a'_{n-1}$). Mediana $M$ a șirului este definită matematic astfel:

$$
M = \begin{cases}
a'_{\lfloor n/2 \rfloor}, & \text{dacă } n \text{ este impar} \\
\dfrac{a'_{n/2 - 1} + a'_{n/2}}{2}, & \text{dacă } n \text{ este par}
\end{cases}
$$

Problema clasică (convențională) de determinare a medianei presupune sortarea completă a șirului în timp $O(n \log n)$ și extragerea elementului (sau elementelor) din mijloc. Totuși, sortarea întregului șir efectuează mai multă muncă decât este necesar, deoarece nu avem nevoie de ordinea tuturor elementelor, ci doar de elementul aflat pe poziția mediană. Proiectul își propune să demonstreze cum putem reduce complexitatea medie la $O(n)$ prin folosirea unui algoritm randomizat de tip **Las Vegas**.

---

### 2. Tehnica algoritmică: Algoritmi Las Vegas & QuickSelect Randomizat

#### 2.1. De ce este QuickSelect un algoritm Las Vegas?

Algoritmii randomizați (care folosesc alegeri aleatoare în timpul execuției) se împart în două mari clase:

1. **Algoritmi Monte Carlo:** au un timp de execuție fix (determinist), însă rezultatul returnat poate fi incorect cu o anumită probabilitate mică.
2. **Algoritmi Las Vegas:** garantează **întotdeauna rezultatul corect** (probabilitate de corectitudine $100\%$), însă timpul de execuție este o variabilă aleatoare.

**QuickSelect randomizat** este un exemplu clasic de algoritm **Las Vegas**, deoarece:
* **Corectitudine garantată ($100\%$):** indiferent ce pivoți sunt aleși aleator pe parcursul execuției, algoritmul nu se oprește până când nu identifică exact al $k$-lea cel mai mic element. Nu există nicio șansă de a returna o mediană greșită.
* **Timp de execuție aleator:** durata execuției depinde de calitatea pivoților aleși aleator la fiecare pas. O alegere bună reduce dimensiunea problemei la aproximativ jumătate, în timp ce o alegere nefavorabilă o reduce cu foarte puține elemente.

#### 2.2. Complexitatea teoretică ($O(n)$ mediu vs. $O(n^2)$ worst-case)

* **Complexitate timp – caz mediu (așteptat): $O(n)$**
  Deoarece pivotul este ales uniform aleator la fiecare iterație, în medie acesta împarte șirul în proporții echilibrate (aproximativ la jumătate). Spre deosebire de QuickSort, care continuă recursiv pe *ambele* jumătăți (obținând recurența $T(n) = 2T(n/2) + O(n) \Rightarrow O(n \log n)$), QuickSelect continuă **doar pe o singură jumătate** (cea care conține poziția țintă $k$). Recurența devine:

  $$
  T(n) = T\left(\frac{n}{2}\right) + O(n)
  $$

  Suma operațiilor formează o serie geometrică convergentă:

  $$
  n + \frac{n}{2} + \frac{n}{4} + \frac{n}{8} + \dots < 2n \in O(n)
  $$

* **Complexitate timp – cel mai defavorabil caz (worst-case): $O(n^2)$**
  Acest caz apare doar dacă, la fiecare iterație, pivotul ales ar fi cel mai mic sau cel mai mare element din sub-șirul curent, reducând dimensiunea cu doar $1$ element la fiecare pas:

  $$
  n + (n - 1) + (n - 2) + \dots + 1 = \frac{n(n+1)}{2} \in O(n^2)
  $$

  Prin introducerea **randomizării (Las Vegas)**, probabilitatea de a nimeri repetat pivoți extremi devine neglijabilă pentru $n$ mare, iar niciun set de date (nici măcar un șir deja sortat crescător sau descrescător) nu mai poate forța sistematic cazul $O(n^2)$.

* **Comparație cu algoritmul convențional (Sortare):**
  Algoritmul convențional bazat pe sortare (`sorted()`) are complexitatea $O(n \log n)$ în cazul mediu și în cel mai defavorabil caz. Astfel, teoretic, QuickSelect randomizat este asimptotic superior ($O(n) < O(n \log n)$).

---

### 3. Proiectarea soluției și logica codului

Pentru o structură clară și ușor de testat, aplicația a fost proiectată modular în Python:

1. **`quickselect.py` (Nucleul algoritmului Las Vegas):**
   * Conține funcția `quickselect_las_vegas(arr, k)` și funcția `mediana_quickselect(arr)`.
   * Pentru a evita riscul de depășire a stivei de recursie (*RecursionError*) pe șiruri foarte mari, algoritmul a fost implementat **iterativ** (folosind o buclă `while True`).
   * Pentru a proteja datele inițiale, algoritmul lucrează pe o copie a șirului (`curent = list(arr)`).

2. **Optimizarea aleasă – Partiționarea 3-way (Dutch National Flag):**
   * O problemă cunoscută a variantei standard de QuickSelect (partiționare în 2 zone: $\le p$ și $> p$) este că, pe șiruri cu foarte multe elemente duplicate (sau toate egale), poate degenera în $O(n^2)$.
   * În proiectarea noastră, la fiecare pas împărțim sub-șirul curent în **3 liste**:
     * `mai_mici`: elemente strict mai mici decât pivotul ($< p$);
     * `egale`: elemente egale cu pivotul ($= p$);
     * `mai_mari`: elemente strict mai mari decât pivotul ($> p$).
   * Decizia de continuare:
     * Dacă $k < |\text{mai\_mici}|$, căutarea continuă în `mai_mici`.
     * Dacă $k < |\text{mai\_mici}| + |\text{egale}|$, elementul căutat este chiar `pivot` și algoritmul se oprește imediat.
     * Altfel, scădem din $k$ numărul de elemente eliminate ($|\text{mai\_mici}| + |\text{egale}|$) și continuăm căutarea în `mai_mari`.

3. **Calculul medianei (`mediana_quickselect`):**
   * Dacă $n$ este impar, apelează o singură dată `quickselect_las_vegas(arr, n // 2)`.
   * Dacă $n$ este par, apelează funcția pentru cele două poziții centrale ($n/2 - 1$ și $n/2$) și returnează media lor aritmetică.
   * Dacă șirul este gol ($n = 0$), aruncă o excepție `ValueError` cu un mesaj descriptiv.

---

## Criterii de acceptanță (Definition of Done)

Bifează înainte de a muta cardul în **Done** pe Kanban:

* [x] Cerința problemei și formula matematică a medianei (par/impar) sunt prezentate clar.
* [x] Este explicată diferența dintre Las Vegas și Monte Carlo și de ce QuickSelect este Las Vegas.
* [x] Sunt incluse complexitățile teoretice ($O(n)$ mediu, $O(n^2)$ worst-case, $O(n \log n)$ sortare).
* [x] Este explicată logica codului, inclusiv implementarea iterativă și avantajul partiționării 3-way.
* [x] Textul este copiat și formatat curat în documentul Word al echipei.