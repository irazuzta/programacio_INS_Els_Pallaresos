# text.py · Parella 1 · Departament Interfície
# Codis d'alumne: ...... i ......
#
# Programeu les funcions d'aquest fitxer. NO canvieu els noms de les funcions
# ni els paràmetres: són el contracte amb la resta del projecte.
# Proveu-les amb el fitxer test_text.py (F5).

from base import normalitza

# Els superíndexs, en ordre: SUPERINDEXS[2] és "²"
SUPERINDEXS = "⁰¹²³⁴⁵⁶⁷⁸⁹"


def terme_a_text(c, n):
    """Text del terme c·x^n, amb superíndexs.
    Rep: c (enter diferent de 0) i n (exponent, enter >= 0).
    Retorna: un text. Exemples: (3, 2) -> '3x²'   (-1, 1) -> '-x'   (5, 0) -> '5'
    """
    pass


def a_text(p):
    """Text del polinomi p, amb superíndexs.
    Exemples: [1, 0, -2, 1] -> 'x³ - 2x + 1'   [0] -> '0'
    """
    p = normalitza(p)
    pass


def a_text_simple(p):
    """El mateix que a_text, però amb ^ en lloc de superíndexs.
    Exemple: [3, 0, -2, 1] -> '3x^3 - 2x + 1'
    """
    pass
