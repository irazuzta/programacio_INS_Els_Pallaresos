# arrels.py · Parella 6 · Departament Arrels
# Codis d'alumne: ...... i ......
#
# Programeu les funcions d'aquest fitxer. NO canvieu els noms de les funcions
# ni els paràmetres: són el contracte amb la resta del projecte.
# Proveu-les amb el fitxer test_arrels.py (F5).
# Hi ha parts ja fetes: llegiu-les bé abans de començar.

from base import normalitza, grau
# Funcions de l'altra parella del departament (ruffini.py).
# Mentre no estigui acabat, entorn.py us dona unes versions falses que ja funcionen.
from entorn import ruffini, es_arrel


def divisors(n):
    """Divisors positius i negatius de n, ordenats.
    Exemple: 6 -> [-6, -3, -2, -1, 1, 2, 3, 6]
    """
    n = abs(n)
    positius = []
    for d in range(1, n + 1):
        pass                   # si d divideix n, afegiu-lo a positius
    negatius = []
    for d in positius:
        negatius.insert(0, -d)  # insert(0, ...) posa -d al davant: queden ordenats
    return negatius + positius


def arrels_enteres(p):
    """Arrels enteres de p, ordenades i sense repetir.
    (El terme independent no és 0.)  Exemple: [1, -6, 11, -6] -> [1, 2, 3]
    Pista: les arrels enteres són divisors del terme independent, p[-1].
    """
    arrels = []
    pass


def treu_arrel(p, a):
    """Divideix p entre (x - a) tantes vegades com es pugui.
    Retorna dues coses: el quocient que queda, quantes vegades s'ha dividit
    Exemple: ([1, -2, 1], 1) -> ([1], 2)
    """
    vegades = 0
    # Repetiu mentre grau(p) >= 1 i a sigui arrel de p:
    #     p, residu = ruffini(p, a)      (p passa a ser el quocient)
    #     una vegada més
    # Al final, retorneu p, vegades
    pass


def factoritza(p):
    """Retorna dues coses: les arrels (repetides segons la multiplicitat) i el polinomi que queda.
    Exemple: [1, -1, 1, -1] -> ([1], [1, 0, 1])
    """
    arrels = []
    queda = normalitza(p)
    for a in arrels_enteres(p):
        # treu_arrel(queda, a) retorna el nou quocient i quantes vegades:
        # guardeu el quocient a queda i afegiu a a arrels tantes vegades com calgui.
        pass
    return arrels, queda


# ---------- AMPLIACIÓ (opcional) ----------
# factoritzacio_a_text(p)   (podeu fer servir: from entorn import a_text)
