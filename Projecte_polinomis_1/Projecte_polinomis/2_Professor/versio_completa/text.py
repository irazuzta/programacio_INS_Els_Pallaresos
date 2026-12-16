# text.py · Parella 1 · Departament Interfície (SOLUCIÓ DE REFERÈNCIA)
from base import normalitza

SUPERINDEXS = "⁰¹²³⁴⁵⁶⁷⁸⁹"


def _exponent(n, amb_superindex):
    """Text de l'exponent: ² o ^2."""
    if not amb_superindex:
        return "^" + str(n)
    resultat = ""
    for xifra in str(n):
        resultat = resultat + SUPERINDEXS[int(xifra)]
    return resultat


def _terme(c, n, amb_superindex):
    a = abs(c)
    if n == 0:
        text = str(a)
    else:
        text = ""
        if a != 1:
            text = str(a)
        text = text + "x"
        if n != 1:
            text = text + _exponent(n, amb_superindex)
    if c < 0:
        text = "-" + text
    return text


def terme_a_text(c, n):
    """Text del terme c·x^n amb superíndexs. Ex: (3, 2) -> '3x²'."""
    return _terme(c, n, True)


def _polinomi(p, amb_superindex):
    p = normalitza(p)
    if p == [0]:
        return "0"
    grau = len(p) - 1
    text = ""
    for i in range(len(p)):
        c = p[i]
        if c != 0:
            terme = _terme(abs(c), grau - i, amb_superindex)
            if text == "":
                if c < 0:
                    text = "-" + terme
                else:
                    text = terme
            elif c < 0:
                text = text + " - " + terme
            else:
                text = text + " + " + terme
    return text


def a_text(p):
    """Text del polinomi amb superíndexs. Ex: [1, 0, -2, 1] -> 'x³ - 2x + 1'."""
    return _polinomi(p, True)


def a_text_simple(p):
    """Text del polinomi amb ^. Ex: [3, 0, -2, 1] -> '3x^3 - 2x + 1'."""
    return _polinomi(p, False)
