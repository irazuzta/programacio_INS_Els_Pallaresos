# avaluacio.py · Parella 7 · Departament Anàlisi
# Codis d'alumne: ...... i ......
#
# Programeu les funcions d'aquest fitxer. NO canvieu els noms de les funcions
# ni els paràmetres: són el contracte amb la resta del projecte.
# Proveu-les amb el fitxer test_avaluacio.py (F5).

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
    pass


def canvis_de_signe(p, inici, final):
    """Llista dels intervals (a, a + 1) on P canvia de signe.
    Exemple: ([1, 0, -2], -3, 3) -> [(-2, -1), (1, 2)]
    """
    intervals = []
    pass


def desa_taula_csv(p, inici, final, pas, nom_fitxer):
    """Escriu la taula de valors en un fitxer CSV:
    primera línia  x;P(x)   i després una línia  x;valor  per punt.
    No retorna res.
    """
    pass


# ---------- AMPLIACIÓ (opcional) ----------
# avalua_horner(p, x)
