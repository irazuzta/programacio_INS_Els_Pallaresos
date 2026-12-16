# test_divisio.py · Parella 4 · Departament Àlgebra
# Tests ja fets. NO es modifiquen.
# Executeu aquest fitxer (F5) per veure quants tests passa el vostre mòdul.
from provador import seccio, comprova, resum
from divisio import divideix, es_divisible, comprova_divisio

seccio("Mínim · divideix")
comprova(divideix, [[1, 2, -3, -6], [1, 2]], ([1, 0, -3], [0]), "exacta: (x³ + 2x² - 3x - 6) : (x + 2)")
comprova(divideix, [[1, 0, 0, -1], [1, 0, 1]], ([1, 0], [-1, -1]), "amb residu: (x³ - 1) : (x² + 1)")
comprova(divideix, [[1, 0], [1, 0, 1]], ([0], [1, 0]), "dividend de grau menor")
comprova(divideix, [[2, -3, 0, 5], [1, 1]], ([2, -5, 5], [0]), "coeficient principal 2 al dividend")

seccio("Mínim · es_divisible")
comprova(es_divisible, [[1, 0, -1], [1, -1]], True, "x² - 1 entre x - 1")
comprova(es_divisible, [[1, 0, 1], [1, -1]], False, "x² + 1 entre x - 1")

seccio("Mínim · comprova_divisio")
comprova(comprova_divisio, [[1, 0, 0, -1], [1, 0, 1], [1, 0], [-1, -1]], True, "q·d + r = p")
comprova(comprova_divisio, [[1, 0, 0, -1], [1, 0, 1], [1, 0], [1, 1]], False, "residu equivocat")

resum()
