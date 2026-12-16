# operacions.py · Parella 3 · Departament Àlgebra (SOLUCIÓ DE REFERÈNCIA)
from base import normalitza, grau, coeficient


def suma(p, q):
    """p + q"""
    g = max(grau(p), grau(q))
    resultat = []
    for k in range(g, -1, -1):
        resultat.append(coeficient(p, k) + coeficient(q, k))
    return normalitza(resultat)


def per_escalar(p, k):
    """k · p"""
    resultat = []
    for c in p:
        resultat.append(k * c)
    return normalitza(resultat)


def resta(p, q):
    """p - q"""
    return suma(p, per_escalar(q, -1))


def per_monomi(p, c, n):
    """p · c·x^n"""
    resultat = per_escalar(p, c)
    if resultat == [0]:
        return [0]
    for i in range(n):
        resultat.append(0)
    return resultat


def multiplica(p, q):
    """p · q"""
    q = normalitza(q)
    g = len(q) - 1
    resultat = [0]
    for i in range(len(q)):
        resultat = suma(resultat, per_monomi(p, q[i], g - i))
    return resultat


# ---------- AMPLIACIÓ ----------

def derivada(p):
    """p'"""
    p = normalitza(p)
    g = len(p) - 1
    if g == 0:
        return [0]
    resultat = []
    for i in range(g):
        resultat.append(p[i] * (g - i))
    return resultat
