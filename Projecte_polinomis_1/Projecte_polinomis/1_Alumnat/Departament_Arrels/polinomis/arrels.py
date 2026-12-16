# arrels.py · Parella 6 · Departament Arrels
# Codis d'alumne: ...... i ......
#
# Programeu les funcions d'aquest fitxer. NO canvieu els noms de les funcions
# ni els paràmetres: són el contracte amb la resta del projecte.
# Proveu-les amb el fitxer test_arrels.py (F5).

from base import normalitza, grau
# Funcions de l'altra parella del departament (ruffini.py).
# Mentre no estigui acabat, entorn.py us dona unes versions falses que ja funcionen.
from entorn import ruffini, es_arrel


def divisors(n):
    """Divisors positius i negatius de n, ordenats.
    Exemple: 6 -> [-6, -3, -2, -1, 1, 2, 3, 6]
    """
    n = abs(n)
    pass


def arrels_enteres(p):
    """Arrels enteres de p, ordenades i sense repetir.
    (El terme independent no és 0.)  Exemple: [1, -6, 11, -6] -> [1, 2, 3]
    """
    arrels = []
    pass


def treu_arrel(p, a):
    """Divideix p entre (x - a) tantes vegades com es pugui.
    Retorna dues coses: el quocient que queda, quantes vegades s'ha dividit
    Exemple: ([1, -2, 1], 1) -> ([1], 2)
    """
    vegades = 0
    pass


def factoritza(p):
    """Retorna dues coses: les arrels (repetides segons la multiplicitat) i el polinomi que queda.
    Exemple: [1, -1, 1, -1] -> ([1], [1, 0, 1])
    """
    arrels = []
    queda = normalitza(p)
    pass


# ---------- AMPLIACIÓ (opcional) ----------
# factoritzacio_a_text(p)   (podeu fer servir: from entorn import a_text)
