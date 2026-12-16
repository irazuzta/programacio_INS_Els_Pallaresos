# arrels.py · Parella 6 · Departament Arrels (SOLUCIÓ DE REFERÈNCIA)
from base import normalitza, grau
from entorn import ruffini, es_arrel, a_text


def divisors(n):
    """Divisors positius i negatius de n, ordenats."""
    n = abs(n)
    positius = []
    for d in range(1, n + 1):
        if n % d == 0:
            positius.append(d)
    negatius = []
    for d in positius:
        negatius.insert(0, -d)
    return negatius + positius


def arrels_enteres(p):
    """Arrels enteres de p, sense repetir (terme independent ≠ 0)."""
    p = normalitza(p)
    arrels = []
    for a in divisors(p[-1]):
        if es_arrel(p, a):
            arrels.append(a)
    return arrels


def treu_arrel(p, a):
    """Divideix per (x - a) tantes vegades com es pugui. Retorna (quocient, vegades)."""
    vegades = 0
    while grau(p) >= 1 and es_arrel(p, a):
        p, residu = ruffini(p, a)
        vegades = vegades + 1
    return p, vegades


def factoritza(p):
    """Retorna (arrels repetides segons la multiplicitat, polinomi que queda)."""
    arrels = []
    queda = normalitza(p)
    for a in arrels_enteres(p):
        queda, m = treu_arrel(queda, a)
        arrels = arrels + [a] * m
    return arrels, queda


# ---------- AMPLIACIÓ ----------

def factoritzacio_a_text(p):
    """'(x - 1)(x - 2)(x - 3)'. Accepta terme independent 0."""
    p = normalitza(p)
    zeros = 0
    while len(p) > 1 and p[-1] == 0:
        p = p[:-1]
        zeros = zeros + 1
    arrels, queda = factoritza(p) if grau(p) >= 1 else ([], p)
    text = ""
    if queda == [-1]:
        text = "-"
    elif len(queda) == 1 and queda != [1]:
        text = str(queda[0])
    elif len(queda) > 1:
        text = "(" + a_text(queda) + ")"
    if zeros == 1:
        text = text + "x"
    elif zeros > 1:
        text = text + "x" + "⁰¹²³⁴⁵⁶⁷⁸⁹"[zeros]
    vistes = []
    for a in arrels:
        if a not in vistes:
            vistes.append(a)
            if a > 0:
                factor = "(x - " + str(a) + ")"
            else:
                factor = "(x + " + str(-a) + ")"
            m = arrels.count(a)
            if m > 1:
                factor = factor + "⁰¹²³⁴⁵⁶⁷⁸⁹"[m]
            text = text + factor
    return text
