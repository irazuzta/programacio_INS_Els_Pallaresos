# operacions.py · Parella 3 · Departament Àlgebra
# Codis d'alumne: ...... i ......
#
# Programeu les funcions d'aquest fitxer. NO canvieu els noms de les funcions
# ni els paràmetres: són el contracte amb la resta del projecte.
# Proveu-les amb el fitxer test_operacions.py (F5).

from base import normalitza, grau, coeficient


def suma(p, q):
    """Retorna p + q.  Exemple: [1, 0, -4] + [2, 3] -> [1, 2, -1]
    Pista: coeficient(p, k) dona el coeficient de x^k (0 si no n'hi ha).
    """
    resultat = []
    pass


def per_escalar(p, k):
    """Retorna k · p.  Exemple: ([1, 0, -4], 3) -> [3, 0, -12]"""
    pass


def resta(p, q):
    """Retorna p - q.  Exemple: [1, 0, -4] - [2, 3] -> [1, -2, -7]"""
    pass


def per_monomi(p, c, n):
    """Retorna p · c·x^n.  Exemple: ([1, 2], 3, 2) -> [3, 6, 0, 0]"""
    pass


def multiplica(p, q):
    """Retorna p · q.  Exemple: [1, -1] · [1, 1] -> [1, 0, -1]
    Pista: un sol bucle que va sumant per_monomi(...).
    """
    resultat = [0]
    pass


# ---------- AMPLIACIÓ (opcional) ----------
# derivada(p)
