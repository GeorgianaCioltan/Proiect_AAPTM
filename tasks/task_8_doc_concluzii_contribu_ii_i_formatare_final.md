# Task 8: Doc – Concluzii, Contribuții & Formatare Finală

* **Responsabil:** Colega

* **Fază:** Documentație Word

* **Dependențe:** Task 5 (Cerință & Proiectare), Task 6 (Interpretare), Task 7 (Capturi de ecran)

* **Status Kanban:** `In Progress` (`To Do` $\rightarrow$ `In Progress` $\rightarrow$ `Done`)

## 1. Text gata de copiat în documentația Word

*(Copiază secțiunile de mai jos la finalul documentului Word, imediat după secțiunea 4 – Interpretarea rezultatelor.)*

### 5. Concluzii

În urma proiectării, implementării și testării experimentale a algoritmului **QuickSelect randomizat (tehnica Las Vegas)** pentru determinarea medianei unui șir, am ajuns la următoarele concluzii:

1. **Verificarea ipotezei inițiale:**
   Ipoteza proiectului **s-a adeverit**. Algoritmul QuickSelect randomizat a produs rezultate **$100\%$ corecte** pe toate cazurile limită (șir gol tratat prin excepție, $1$ element, $2$ elemente, numere negative, lungime pară/impară, toate elementele egale) și pe toate cele trei seturi de date testate, confirmând proprietatea fundamentală a algoritmilor **Las Vegas**.

2. **Eficiența practică și comportamentul asimptotic:**
   Din punct de vedere al performanței, QuickSelect a demonstrat o creștere **liniară** ($O(n)$) a timpului de execuție pe măsură ce dimensiunea datelor a crescut de la $10^3$ la $10^6$. Alegerea aleatoare a pivotului a eliminat riscul degradării în $O(n^2)$ pe șirurile deja sortate, iar utilizarea **partiționării 3-way** a menținut performanța optimă chiar și pe seturile cu foarte multe duplicate.

3. **Când merită folosit QuickSelect (Las Vegas) vs. Sortarea clasică:**
   * **Recomandat:** Atunci când lucrăm cu volume mari de date nesortate și avem nevoie strict de **mediană** (sau de al $k$-lea element), fără a fi necesară sortarea întregului șir. Avantajul devine și mai pronunțat în limbaje compilate (ex. C++, Rust) sau când memoria și numărul de comparații sunt critice.
   * **Limitări observate în Python:** Deși teoretic $O(n) < O(n \log n)$, în Python funcția nativă `sorted()` folosește **Timsort** (implementat în C), care are o constantă multiplicativă foarte mică și o optimizare $O(n)$ pentru șiruri deja sortate. Astfel, pentru șiruri mici sau deja sortate în Python pur, `sorted()` rămâne foarte competitiv.

4. **Evaluare generală:**
   Obiectivele propuse au fost atinse integral: soluția este corectă, robustă, modulară și bine fundamentată atât teoretic, cât și experimental.

---

### 6. Contribuția fiecărui membru al echipei („Cine ce a făcut”)

*(Înlocuiește `[Numele tău]` și `[Numele colegei]` cu numele reale.)*

| Membru echipă | Contribuții concrete (Cod, Documentație & Prezentare) |
| :--- | :--- |
| **[Numele tău]** | • Implementarea algoritmului QuickSelect randomizat (Las Vegas) cu partiționare 3-way (`quickselect.py`).<br>• Crearea suitei automate de teste pentru cazurile limită (`teste_edge_cases.py`).<br>• Redactarea secțiunilor de documentație: Cerință, Tehnica Las Vegas, Complexitate și Proiectare.<br>• Realizarea capturilor de ecran din terminal și susținerea demo-ului live al codului. |
| **[Numele colegei]** | • Implementarea algoritmului convențional (`sorted`) și a generatorului pentru cele 3 seturi de date (`baseline_si_date.py`).<br>• Dezvoltarea modulului de benchmark (`time.perf_counter`) și generarea graficelor comparative (`matplotlib`).<br>• Redactarea secțiunilor: Interpretare rezultate, Tabel timpi, Concluzii, Contribuții și formatarea finală a documentului Word.<br>• Prezentarea rezultatelor, graficelor și concluziilor finale. |

---

## 2. Ghid de aranjare finală a documentului Word

Înainte de a exporta și încărca documentul pe Classroom, verifică rapid aceste detalii de formatare:

1. **Pagina de titlu:** Titlul proiectului, numele disciplinei, numele ambilor studenți, grupa, anul universitar.
2. **Font și spațiere uniforme:** De preferat *Calibri* sau *Times New Roman*, mărime `11` sau `12` pentru text, spațiere `1.15`, aliniere *Justify* (Stânga-Dreapta).
3. **Titluri (Headings):** Aplică stilurile `Heading 1` pentru capitolele principale (`1. Cerința problemei`, `2. Tehnica algoritmică...`, etc.) și `Heading 2` pentru subcapitole.
4. **Imagini și Tabele:**
   * Toate tabelele au cap de tabel evidențiat (Bold + fundal discret).
   * Toate imaginile (Captura 1, Captura 2, Graficul) sunt centrate și au legendă dedesubt (*Figura 1, Figura 2, Figura 3*).
5. **Numerotare pagini:** Inserează numere de pagină în subsol (*Insert* $\rightarrow$ *Page Number*).
6. **Export final:** Salvează documentul atât ca `.docx`, cât și ca `.pdf` (pentru a nu se strica formatarea la deschiderea de pe alt calculator).

## 3. Criterii de acceptanță (Definition of Done)

Bifează înainte de a muta cardul în **Done** pe Kanban:

* [x] Secțiunea de Concluzii răspunde clar dacă ipoteza s-a adeverit și când merită folosit algoritmul.
* [x] Secțiunea „Cine ce a făcut” reflectă clar și echilibrat contribuția ambilor membri.
* [x] Toate secțiunile din Task 5, Task 6, Task 7 și Task 8 sunt unite într-un singur document Word coerent.
* [x] Formatarea (fonturi, titluri, tabele, capturi, numere de pagină) este verificată și curată.
* [ ] Documentul este gata de încărcat pe Classroom.