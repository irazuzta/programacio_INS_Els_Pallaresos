# test_operacions.py · Parella 3 · Departament Àlgebra
# Tests ja fets. NO es modifiquen.
# Executeu aquest fitxer (F5) per veure quants tests passa el vostre mòdul.
from provador import seccio, comprova, resum
from operacions import suma, per_escalar, resta, per_monomi, multiplica

seccio("Mínim · suma")
comprova(suma, [[1, 0, -4], [2, 3]], [1, 2, -1], "graus diferents")
comprova(suma, [[1, 2], [-1, 3]], [5], "es cancel·la el terme de grau 1")
comprova(suma, [[1, 0], [-1, 0]], [0], "resultat zero")

seccio("Mínim · per_escalar")
comprova(per_escalar, [[1, 0, -4], 3], [3, 0, -12], "per 3")
comprova(per_escalar, [[1, 0, -4], 0], [0], "per 0")

seccio("Mínim · resta")
comprova(resta, [[1, 0, -4], [2, 3]], [1, -2, -7], "x² - 4 - (2x + 3)")
comprova(resta, [[2, 1], [2, 1]], [0], "p - p = 0")

seccio("Mínim · per_monomi")
comprova(per_monomi, [[1, 2], 3, 2], [3, 6, 0, 0], "(x + 2) · 3x²")
comprova(per_monomi, [[1, 0, -4], -1, 1], [-1, 0, 4, 0], "per -x")
comprova(per_monomi, [[1, 2], 0, 3], [0], "per 0")

seccio("Mínim · multiplica")
comprova(multiplica, [[1, -1], [1, 1]], [1, 0, -1], "(x - 1)(x + 1)")
comprova(multiplica, [[1, 2], [1, 0, -3]], [1, 2, -3, -6], "(x + 2)(x² - 3)")
comprova(multiplica, [[1, 2], [0]], [0], "per zero")

try:
    from operacions import derivada
    seccio("Ampliació · derivada")
    comprova(derivada, [[1, 0, -2, 1]], [3, 0, -2], "x³ - 2x + 1")
    comprova(derivada, [[5]], [0], "constant")
except ImportError:
    print()
    print("(Ampliació no començada)")

resum()
