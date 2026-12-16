# test_avaluacio.py · Parella 7 · Departament Anàlisi
# Tests ja fets. NO es modifiquen.
# Executeu aquest fitxer (F5) per veure quants tests passa el vostre mòdul.
from provador import seccio, comprova, resum
from avaluacio import avalua, taula_valors, canvis_de_signe, desa_taula_csv


def desa_i_llegeix(p, inici, final, pas):
    """Desa la taula en un fitxer de prova i retorna les línies."""
    desa_taula_csv(p, inici, final, pas, "prova_taula.csv")
    linies = []
    with open("prova_taula.csv", "r") as fitxer:
        for linia in fitxer:
            linies.append(linia.strip())
    return linies


seccio("Mínim · avalua")
comprova(avalua, [[1, 0, -2, 1], 2], 5, "P(2) de x³ - 2x + 1")
comprova(avalua, [[1, 0, -4], -2], 0, "x negatiu")
comprova(avalua, [[2, -3, 0, 5], 0.5], 4.5, "x decimal")
comprova(avalua, [[7], 100], 7, "polinomi constant")

seccio("Mínim · taula_valors")
comprova(taula_valors, [[1, 0, -4], -2, 2, 1], ([-2, -1, 0, 1, 2], [0, -3, -4, -3, 0]), "pas 1")
comprova(taula_valors, [[2, 0], 0, 1, 0.5], ([0, 0.5, 1.0], [0, 1.0, 2.0]), "pas 0.5")

seccio("Mínim · canvis_de_signe")
comprova(canvis_de_signe, [[1, 0, -2], -3, 3], [(-2, -1), (1, 2)], "x² - 2")
comprova(canvis_de_signe, [[1, 0, 1], -3, 3], [], "x² + 1: cap canvi")

seccio("Mínim · desa_taula_csv")
comprova(desa_i_llegeix, [[1, 0, -4], -2, 2, 1], ["x;P(x)", "-2;0", "-1;-3", "0;-4", "1;-3", "2;0"], "fitxer CSV")

try:
    from avaluacio import avalua_horner
    seccio("Ampliació · avalua_horner")
    comprova(avalua_horner, [[1, 0, -2, 1], 2], 5, "Horner")
except ImportError:
    print()
    print("(Ampliació no començada)")

resum()
