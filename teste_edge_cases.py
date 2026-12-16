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
