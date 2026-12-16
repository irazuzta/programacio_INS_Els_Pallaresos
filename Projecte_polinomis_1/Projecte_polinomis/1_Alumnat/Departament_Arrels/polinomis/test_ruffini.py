# test_ruffini.py · Parella 5 · Departament Arrels
# Tests ja fets. NO es modifiquen.
# Executeu aquest fitxer (F5) per veure quants tests passa el vostre mòdul.
from provador import seccio, comprova, resum
from ruffini import ruffini, valor_per_ruffini, es_arrel

seccio("Mínim · ruffini")
comprova(ruffini, [[1, 0, -4], 2], ([1, 2], 0), "(x² - 4) : (x - 2)")
comprova(ruffini, [[2, -3, 0, 5], -1], ([2, -5, 5], 0), "a negatiu")
comprova(ruffini, [[1, -6, 11, -6], 1], ([1, -5, 6], 0), "grau 3")
comprova(ruffini, [[1, 0, 1], 1], ([1, 1], 2), "amb residu")
comprova(ruffini, [[1, -3], 3], ([1], 0), "grau 1")

seccio("Mínim · valor_per_ruffini")
comprova(valor_per_ruffini, [[1, 0, 1], 1], 2, "P(1) de x² + 1")
comprova(valor_per_ruffini, [[1, 0, -2, 1], 2], 5, "P(2) de x³ - 2x + 1")

seccio("Mínim · es_arrel")
comprova(es_arrel, [[1, 0, -4], -2], True, "-2 és arrel de x² - 4")
comprova(es_arrel, [[1, 0, 1], 1], False, "1 no és arrel de x² + 1")

try:
    from ruffini import taula_ruffini
    seccio("Ampliació · taula_ruffini")
    comprova(taula_ruffini, [[1, -6, 11, -6], 1], [[1, -6, 11, -6], [1, -5, 6], [1, -5, 6, 0]], "les tres files")
except ImportError:
    print()
    print("(Ampliació no començada)")

resum()
