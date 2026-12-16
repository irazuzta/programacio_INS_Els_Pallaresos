# ruffini.py · Parella 5 · Departament Arrels
# Codis d'alumne: ...... i ......
#
# Programeu les funcions d'aquest fitxer. NO canvieu els noms de les funcions
# ni els paràmetres: són el contracte amb la resta del projecte.
# Proveu-les amb el fitxer test_ruffini.py (F5).

from base import normalitza


def ruffini(p, a):
    """Divideix p entre (x - a) per Ruffini.
    Retorna dues coses: quocient, residu
    Exemple: ([1, 0, -4], 2) -> ([1, 2], 0)
    """
    p = normalitza(p)
    resultats = [p[0]]    # el primer coeficient baixa tal qual
    pass


def valor_per_ruffini(p, a):
    """P(a), pel teorema del residu.  Exemple: ([1, 0, 1], 1) -> 2"""
    pass


def es_arrel(p, a):
    """True si a és arrel de p."""
    pass


# ---------- AMPLIACIÓ (opcional) ----------
# taula_ruffini(p, a)
