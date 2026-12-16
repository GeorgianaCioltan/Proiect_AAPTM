# Task 7: Capturi de Ecran (Rulare & Output)

* **Responsabil:** Tu (asistat de Antigravity)

* **Fază:** Documentație Word

* **Dependențe:** `teste_edge_cases.py` (Task 3) și `benchmark_si_grafice.py` (Task 4)

* **Status Kanban:** `To Do` $\rightarrow$ `In Progress` $\rightarrow$ `Done`

## 1. Împărțirea muncii: Ce face Antigravity vs. Ce faci Tu

### Ce are de făcut **Antigravity** (Agentul din IDE)

1. **Verificare și rulare curată:** Rulează scripturile `teste_edge_cases.py` și `benchmark_si_grafice.py` într-un terminal curat (după un `cls` / `clear`) și verifică să nu existe erori sau warning-uri.

2. **Formatare output (dacă e nevoie):** Dacă liniile din terminal se rup urât (text wrapping), Antigravity poate ajusta lățimea coloanelor din `print()` astfel încât tabelul să încapă perfect pe ecran.

3. **Generare grafic:** Se asigură că fișierul `grafic_comparatie_mediana.png` este salvat corect în folderul proiectului la rezoluție mare (300 DPI).

4. **Prompt util de dat în Antigravity:**
   > *"Curăță terminalul, rulează `teste_edge_cases.py`, apoi rulează `benchmark_si_grafice.py` și asigură-te că output-ul e aliniat frumos și că `grafic_comparatie_mediana.png` e generat fără erori."*

### Ce ai de făcut **Tu** (Manual)

1. **Pregătirea vizuală a terminalului:** Mărește puțin fereastra terminalului (ca să nu se rupă rândurile) și asigură-te că fontul este lizibil (de preferat temă curată, contrast bun).

2. **Realizarea capturilor de ecran (`Win + Shift + S` pe Windows sau `Cmd + Shift + 4` pe Mac):** Decupează *strict* zona de terminal relevantă (fără taskbar, fără alte ferestre sau notificări).

3. **Inserarea în Word:** Adaugă capturile în secțiunile potrivite ale documentului, centrează-le și pune-le un chenar discret (opțional) + **legendă (Caption)** sub fiecare imagine.

## 2. Lista exactă de capturi necesare pentru nota 10

### Captura 1: Rularea cazurilor limită (Edge Cases)

* **Comanda rulată:** `python teste_edge_cases.py`

* **Ce trebuie să se vadă în poză:** Toate liniile cu `[PASS]` (șir gol, 1 element, 2 elemente, par/impar, numere negative, toate egale, duplicate) și linia finală `TOATE TESTELE AU TRECUT CU SUCCES! (100% PASS)`.

* **Unde se pune în Word:** În secțiunea **3. Tratarea cazurilor limită (Edge Cases)**.

* **Legendă sugerată:** *Figura 1: Output-ul din terminal pentru suita de teste automate (cazuri limită).*

### Captura 2: Rularea Benchmark-ului pe cele 3 seturi de date

* **Comanda rulată:** `python benchmark_si_grafice.py`

* **Ce trebuie să se vadă în poză:** Timpii de execuție pentru $n \in \{10^3, 10^4, 10^5, 10^6\}$ pe toate cele 3 seturi (*Aleator uniform*, *Deja sortat*, *Multe duplicate*), împreună cu mediana și raportul de viteză.

* **Unde se pune în Word:** În secțiunea **4. Interpretarea rezultatelor**, lângă tabelul comparativ.

* **Legendă sugerată:** *Figura 2: Rezultatele benchmark-ului comparativ (QuickSelect Las Vegas vs. Sortare clasică) pe cele 3 seturi de date.*

### Imaginea 3: Graficul comparativ (Generat automat)

* **Fișier:** `grafic_comparatie_mediana.png` (nu necesită screenshot, se inserează direct din *Insert $\rightarrow$ Pictures* în Word).

* **Unde se pune în Word:** În secțiunea **4.2. Reprezentare grafică**.

* **Legendă sugerată:** *Figura 3: Evoluția timpului mediu de execuție (ms) în funcție de dimensiunea șirului (n).*

## 3. Criterii de acceptanță (Definition of Done)

Bifează înainte de a muta cardul în **Done** pe Kanban:

* [x] Captura 1 (Edge Cases) este clară, decupată curat și arată `[PASS]` pe toate cazurile.

* [x] Captura 2 (Benchmark) arată clar toate cele 3 seturi de date și dimensiunile $10^3 \dots 10^6$.

* [x] Imaginea 3 (`grafic_comparatie_mediana.png`) este inserată la calitate bună, fără a fi distorsionată.

* [x] Fiecare imagine din Word are un titlu/legendă (*Figura 1, Figura 2, Figura 3*) și este centrată în pagină.