# falsos.py · VERSIONS FALSES de les funcions dels mòduls proveïdors (ja ve fet)
#
# Funcionen per a qualsevol polinomi, així cap grup no depèn de la feina d'un altre.
# ATENCIÓ: estan escrites amb eines que NO podeu fer servir al projecte
# (comprensió de llistes, zip, accumulate, lambda...). Si aquest codi apareix
# en un mòdul vostre, compta com a còpia. No cal entendre'l: només fer-lo servir.

from itertools import accumulate
from base import normalitza


def suma(p, q):
    n = max(len(p), len(q))
    return normalitza([a + b for a, b in zip([0] * (n - len(p)) + p, [0] * (n - len(q)) + q)])


def resta(p, q):
    return suma(p, [-c for c in q])


def per_monomi(p, c, n):
    return normalitza([c * a for a in p] + [0] * n)


def multiplica(p, q):
    return normalitza([sum(p[i] * q[k - i] for i in range(len(p)) if 0 <= k - i < len(q))
                       for k in range(len(p) + len(q) - 1)])


def ruffini(p, a):
    fila = list(accumulate(normalitza(p), lambda acc, c: acc * a + c))
    return (normalitza(fila[:-1]) if len(fila) > 1 else [0], fila[-1])


def es_arrel(p, a):
    return ruffini(p, a)[1] == 0


def taula_valors(p, inici, final, pas):
    xs = [round(inici + i * pas, 10) for i in range(int(round((final - inici) / pas)) + 1)]
    g = len(p) - 1
    return (xs, [sum(c * x ** (g - i) for i, c in enumerate(p)) for x in xs])


def a_text(p):
    # versió aproximada: només per poder provar l'ampliació de arrels.py
    termes = [f"{c}x^{len(p) - 1 - i}" for i, c in enumerate(p) if c != 0]
    return " + ".join(termes).replace("x^0", "").replace("x^1 ", "x ").replace("+ -", "- ") or "0"
