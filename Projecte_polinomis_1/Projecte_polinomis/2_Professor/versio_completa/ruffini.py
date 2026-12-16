# ruffini.py · Parella 5 · Departament Arrels (SOLUCIÓ DE REFERÈNCIA)
from base import normalitza


def ruffini(p, a):
    """Retorna (quocient, residu) de p : (x - a)."""
    p = normalitza(p)
    resultats = [p[0]]
    for i in range(1, len(p)):
        resultats.append(p[i] + resultats[-1] * a)
    residu = resultats[-1]
    quocient = resultats[:-1]
    if quocient == []:
        quocient = [0]
    return quocient, residu


def valor_per_ruffini(p, a):
    """P(a) pel teorema del residu."""
    quocient, residu = ruffini(p, a)
    return residu


def es_arrel(p, a):
    """True si P(a) = 0."""
    return valor_per_ruffini(p, a) == 0


# ---------- AMPLIACIÓ ----------

def taula_ruffini(p, a):
    """Les tres files de la taula de Ruffini."""
    p = normalitza(p)
    productes = []
    resultats = [p[0]]
    for i in range(1, len(p)):
        producte = resultats[-1] * a
        productes.append(producte)
        resultats.append(p[i] + producte)
    return [p, productes, resultats]
