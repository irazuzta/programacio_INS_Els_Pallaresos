# test_lectura.py · Parella 2 · Departament Interfície
# Tests ja fets. NO es modifiquen.
# Executeu aquest fitxer (F5) per veure quants tests passa el vostre mòdul.
from provador import seccio, comprova, resum
from lectura import llegir_coeficients, cerca_polinomi, desa_biblioteca, carrega_biblioteca


def desa_i_llegeix(noms, polinomis):
    """Desa la biblioteca en un fitxer de prova i retorna les línies del fitxer."""
    desa_biblioteca("prova_biblioteca.txt", noms, polinomis)
    linies = []
    with open("prova_biblioteca.txt", "r") as fitxer:
        for linia in fitxer:
            linies.append(linia.strip())
    return linies


def desa_i_carrega(noms, polinomis):
    desa_biblioteca("prova_biblioteca.txt", noms, polinomis)
    return carrega_biblioteca("prova_biblioteca.txt")


seccio("Mínim · llegir_coeficients")
comprova(llegir_coeficients, ["1 0 -2 1"], [1, 0, -2, 1], "1 0 -2 1")
comprova(llegir_coeficients, ["7"], [7], "constant")
comprova(llegir_coeficients, ["  3   -5  "], [3, -5], "espais de més")

seccio("Mínim · cerca_polinomi")
comprova(cerca_polinomi, [["P", "Q"], [[1, 0, -4], [2, 3]], "Q"], [2, 3], "el troba")
comprova(cerca_polinomi, [["P", "Q"], [[1, 0, -4], [2, 3]], "R"], [], "no hi és: []")

seccio("Mínim · desa_biblioteca i carrega_biblioteca")
comprova(desa_i_llegeix, [["P", "Q"], [[1, 0, -4], [2, 3]]], ["P: 1 0 -4", "Q: 2 3"], "format del fitxer")
comprova(desa_i_carrega, [["P", "Q"], [[1, 0, -4], [2, 3]]], (["P", "Q"], [[1, 0, -4], [2, 3]]), "desar i tornar a carregar")
comprova(carrega_biblioteca, ["no_existeix.txt"], ([], []), "fitxer que no existeix")

try:
    from lectura import terme_a_parell, separa_termes, llegir_polinomi
    seccio("Ampliació")
    comprova(terme_a_parell, ["3x^3"], (3, 3), "3x^3")
    comprova(terme_a_parell, ["-2x"], (-2, 1), "-2x")
    comprova(terme_a_parell, ["+1"], (1, 0), "+1")
    comprova(terme_a_parell, ["-x"], (-1, 1), "-x")
    comprova(separa_termes, ["3x^3-2x+1"], ["3x^3", "-2x", "+1"], "separa termes")
    comprova(llegir_polinomi, ["3x^3-2x+1"], [3, 0, -2, 1], "3x^3-2x+1")
    comprova(llegir_polinomi, ["x^2 - 4"], [1, 0, -4], "amb espais")
    comprova(llegir_polinomi, ["2x+3x"], [5, 0], "termes repetits")
except ImportError:
    print()
    print("(Ampliació no començada)")

resum()
