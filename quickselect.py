import random


def quickselect_las_vegas(arr, k):
    """
    Găsește al k-lea cel mai mic element (indexat de la 0) folosind
    algoritmul QuickSelect randomizat (tehnica Las Vegas) cu partiționare 3-way.
    """
    if not arr:
        raise ValueError("Șirul nu poate fi gol.")
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("Indexul k trebuie să fie un număr întreg.")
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
