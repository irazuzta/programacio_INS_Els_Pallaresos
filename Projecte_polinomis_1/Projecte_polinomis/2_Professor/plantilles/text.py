# text.py · Parella 1 · Departament Interfície
# Codis d'alumne: ...... i ......
#
# Programeu les funcions d'aquest fitxer. NO canvieu els noms de les funcions
# ni els paràmetres: són el contracte amb la resta del projecte.
# Proveu-les amb el fitxer test_text.py (F5).
# Hi ha parts ja fetes: llegiu-les bé abans de començar.

from base import normalitza

# Els superíndexs, en ordre: SUPERINDEXS[2] és "²"
SUPERINDEXS = "⁰¹²³⁴⁵⁶⁷⁸⁹"


def _superindex(n):
    """Exponent n escrit amb superíndexs (JA FET).
    Exemples: 2 -> '²'   10 -> '¹⁰'
    """
    resultat = ""
    for xifra in str(n):
        resultat = resultat + SUPERINDEXS[int(xifra)]
    return resultat


def terme_a_text(c, n):
    """Text del terme c·x^n, amb superíndexs.
    Rep: c (enter diferent de 0) i n (exponent, enter >= 0).
    Retorna: un text. Exemples: (3, 2) -> '3x²'   (-1, 1) -> '-x'   (5, 0) -> '5'
    """
    a = abs(c)
    if n == 0:
        text = str(a)
    else:
        # Si a és 1 no s'escriu ("x", no "1x"). Després ve la x i,
        # si n és més gran que 1, l'exponent: _superindex(n).
        text = ""
        pass
    if c < 0:
        text = "-" + text
    return text


def a_text(p):
    """Text del polinomi p, amb superíndexs.
    Exemples: [1, 0, -2, 1] -> 'x³ - 2x + 1'   [0] -> '0'
    """
    p = normalitza(p)
    if p == [0]:
        return "0"
    grau = len(p) - 1
    text = ""
    for i in range(len(p)):
        c = p[i]
        if c != 0:
            terme = terme_a_text(abs(c), grau - i)   # el terme, sense signe
            # El primer terme (text encara buit): "-" davant si c és negatiu.
            # Els altres: " + terme" o " - terme", segons el signe de c.
            pass
    return text


def a_text_simple(p):
    """El mateix que a_text, però amb ^ en lloc de superíndexs.
    Exemple: [3, 0, -2, 1] -> '3x^3 - 2x + 1'
    Pista: copieu les idees de terme_a_text i a_text, canviant _superindex(n) per "^" + str(n).
    """
    pass
