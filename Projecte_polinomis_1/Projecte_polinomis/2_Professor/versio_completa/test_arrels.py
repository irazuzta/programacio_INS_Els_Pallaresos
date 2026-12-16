# test_arrels.py · Parella 6 · Departament Arrels
# Tests ja fets. NO es modifiquen.
# Executeu aquest fitxer (F5) per veure quants tests passa el vostre mòdul.
from provador import seccio, comprova, resum
from arrels import divisors, arrels_enteres, treu_arrel, factoritza

seccio("Mínim · divisors")
comprova(divisors, [6], [-6, -3, -2, -1, 1, 2, 3, 6], "divisors de 6")
comprova(divisors, [-4], [-4, -2, -1, 1, 2, 4], "divisors de -4")
comprova(divisors, [1], [-1, 1], "divisors de 1")

seccio("Mínim · arrels_enteres")
comprova(arrels_enteres, [[1, -6, 11, -6]], [1, 2, 3], "x³ - 6x² + 11x - 6")
comprova(arrels_enteres, [[1, -2, 1]], [1], "arrel doble: surt una vegada")
comprova(arrels_enteres, [[1, 0, 1]], [], "sense arrels enteres")
comprova(arrels_enteres, [[1, 0, -4]], [-2, 2], "arrels negatives")

seccio("Mínim · treu_arrel")
comprova(treu_arrel, [[1, -2, 1], 1], ([1], 2), "arrel doble")
comprova(treu_arrel, [[1, -6, 11, -6], 1], ([1, -5, 6], 1), "arrel simple")
comprova(treu_arrel, [[1, -6, 11, -6], 5], ([1, -6, 11, -6], 0), "no és arrel")

seccio("Mínim · factoritza")
comprova(factoritza, [[1, -6, 11, -6]], ([1, 2, 3], [1]), "tres arrels")
comprova(factoritza, [[1, -2, 1]], ([1, 1], [1]), "arrel doble")
comprova(factoritza, [[1, -1, 1, -1]], ([1], [1, 0, 1]), "queda x² + 1")
comprova(factoritza, [[2, -2]], ([1], [2]), "queda el 2")

try:
    from arrels import factoritzacio_a_text
    seccio("Ampliació · factoritzacio_a_text")
    comprova(factoritzacio_a_text, [[1, -6, 11, -6]], "(x - 1)(x - 2)(x - 3)", "tres factors")
    comprova(factoritzacio_a_text, [[1, -2, 1]], "(x - 1)²", "factor doble")
    comprova(factoritzacio_a_text, [[2, -2]], "2(x - 1)", "amb coeficient")
    comprova(factoritzacio_a_text, [[1, -1, 0]], "x(x - 1)", "terme independent 0")
except ImportError:
    print()
    print("(Ampliació no començada)")

resum()
