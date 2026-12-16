# test_text.py · Parella 1 · Departament Interfície
# Tests ja fets. NO es modifiquen.
# Executeu aquest fitxer (F5) per veure quants tests passa el vostre mòdul.
from provador import seccio, comprova, resum
from text import terme_a_text, a_text, a_text_simple

seccio("Mínim · terme_a_text")
comprova(terme_a_text, [3, 2], "3x²", "3x²")
comprova(terme_a_text, [-1, 1], "-x", "coeficient -1 i exponent 1: -x")
comprova(terme_a_text, [1, 1], "x", "coeficient 1 i exponent 1: x")
comprova(terme_a_text, [5, 0], "5", "terme independent")
comprova(terme_a_text, [-2, 10], "-2x¹⁰", "exponent de dues xifres")

seccio("Mínim · a_text")
comprova(a_text, [[1, 0, -2, 1]], "x³ - 2x + 1", "x³ - 2x + 1 (sense el terme nul)")
comprova(a_text, [[3, 0, -2, 1]], "3x³ - 2x + 1", "3x³ - 2x + 1")
comprova(a_text, [[-1, 0]], "-x", "-x")
comprova(a_text, [[2, -1]], "2x - 1", "2x - 1")
comprova(a_text, [[1, 0, 0]], "x²", "x²")
comprova(a_text, [[-5]], "-5", "constant negativa")
comprova(a_text, [[0]], "0", "polinomi zero")
comprova(a_text, [[-1, 3, -1]], "-x² + 3x - 1", "primer terme negatiu")

seccio("Mínim · a_text_simple")
comprova(a_text_simple, [[3, 0, -2, 1]], "3x^3 - 2x + 1", "3x^3 - 2x + 1")
comprova(a_text_simple, [[-1, 0, 4]], "-x^2 + 4", "-x^2 + 4")
comprova(a_text_simple, [[1, 0]], "x", "x")

resum()
