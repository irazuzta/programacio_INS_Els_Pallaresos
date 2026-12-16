# avaluacio.py · Parella 7 · Departament Anàlisi (SOLUCIÓ DE REFERÈNCIA)
from base import normalitza


def avalua(p, x):
    """P(x)"""
    p = normalitza(p)
    g = len(p) - 1
    valor = 0
    for i in range(len(p)):
        valor = valor + p[i] * x ** (g - i)
    return valor


def taula_valors(p, inici, final, pas):
    """Retorna (llista de x, llista de P(x)) de inici a final amb aquest pas."""
    xs = []
    ys = []
    i = 0
    x = inici
    while x <= final + 0.000001:
        x = round(x, 10)
        xs.append(x)
        ys.append(avalua(p, x))
        i = i + 1
        x = inici + i * pas
    return xs, ys


def canvis_de_signe(p, inici, final):
    """Intervals (a, a + 1) on P canvia de signe."""
    intervals = []
    for a in range(inici, final):
        if avalua(p, a) * avalua(p, a + 1) < 0:
            intervals.append((a, a + 1))
    return intervals


def desa_taula_csv(p, inici, final, pas, nom_fitxer):
    """Escriu la taula de valors en un fitxer CSV separat per ;"""
    xs, ys = taula_valors(p, inici, final, pas)
    with open(nom_fitxer, "w") as fitxer:
        fitxer.write("x;P(x)\n")
        for i in range(len(xs)):
            fila = str(xs[i]).replace(".", ",") + ";" + str(ys[i]).replace(".", ",")
            fitxer.write(fila + "\n")


# ---------- AMPLIACIÓ ----------

def avalua_horner(p, x):
    """P(x) amb la regla de Horner."""
    valor = 0
    for c in normalitza(p):
        valor = valor * x + c
    return valor
