# avaluacio.py · Parella 7 · Departament Anàlisi
# Codis d'alumne: ...... i ......
#
# Programeu les funcions d'aquest fitxer. NO canvieu els noms de les funcions
# ni els paràmetres: són el contracte amb la resta del projecte.
# Proveu-les amb el fitxer test_avaluacio.py (F5).
# Hi ha parts ja fetes: llegiu-les bé abans de començar.

from base import normalitza


def avalua(p, x):
    """Valor de p en x (x pot tenir decimals).  Exemple: ([1, 0, -2, 1], 2) -> 5"""
    p = normalitza(p)
    valor = 0
    pass


def taula_valors(p, inici, final, pas):
    """Retorna dues llistes: les x (de inici a final, amb aquest pas) i els P(x).
    Exemple: ([1, 0, -4], -2, 2, 1) -> ([-2, -1, 0, 1, 2], [0, -3, -4, -3, 0])
    """
    xs = []
    ys = []
    i = 0
    x = inici
    while x <= final + 0.000001:       # el 0.000001 evita perdre l'últim punt pels decimals
        x = round(x, 10)                # 0.30000000000000004 -> 0.3
        # Afegiu x a xs i el seu valor, avalua(p, x), a ys.
        i = i + 1
        x = inici + i * pas             # millor que x = x + pas: no acumula errors
    return xs, ys


def canvis_de_signe(p, inici, final):
    """Llista dels intervals (a, a + 1) on P canvia de signe.
    Exemple: ([1, 0, -2], -3, 3) -> [(-2, -1), (1, 2)]
    Pista: P(a) i P(a + 1) tenen signes diferents si el seu producte és negatiu.
    """
    intervals = []
    pass


def desa_taula_csv(p, inici, final, pas, nom_fitxer):
    """Escriu la taula de valors en un fitxer CSV:
    primera línia  x;P(x)   i després una línia  x;valor  per punt.
    No retorna res.
    """
    xs, ys = taula_valors(p, inici, final, pas)
    with open(nom_fitxer, "w") as fitxer:
        fitxer.write("x;P(x)\n")
        # Una línia per punt:  x;valor   (str(...), el ; i "\n" al final)
        pass


# ---------- AMPLIACIÓ (opcional) ----------
# avalua_horner(p, x)
