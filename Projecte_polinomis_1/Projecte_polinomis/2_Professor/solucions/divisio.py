# divisio.py · Parella 4 · Departament Àlgebra (SOLUCIÓ DE REFERÈNCIA)
from base import normalitza, grau, es_zero, monomi
from entorn import suma, resta, per_monomi, multiplica


def divideix(p, d):
    """Retorna (quocient, residu) de p : d (d amb coeficient principal 1)."""
    quocient = [0]
    residu = normalitza(p)
    while not es_zero(residu) and grau(residu) >= grau(d):
        c = residu[0]
        n = grau(residu) - grau(d)
        quocient = suma(quocient, monomi(c, n))
        residu = resta(residu, per_monomi(d, c, n))
    return quocient, residu


def es_divisible(p, d):
    """True si el residu és zero."""
    quocient, residu = divideix(p, d)
    return es_zero(residu)


def comprova_divisio(p, d, q, r):
    """True si q·d + r = p."""
    return suma(multiplica(q, d), r) == normalitza(p)
