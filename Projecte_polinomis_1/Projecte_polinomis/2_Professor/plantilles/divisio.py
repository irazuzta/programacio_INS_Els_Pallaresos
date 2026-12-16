# divisio.py · Parella 4 · Departament Àlgebra
# Codis d'alumne: ...... i ......
#
# Programeu les funcions d'aquest fitxer. NO canvieu els noms de les funcions
# ni els paràmetres: són el contracte amb la resta del projecte.
# Proveu-les amb el fitxer test_divisio.py (F5).

from base import normalitza, grau, es_zero, monomi
# Funcions de l'altra parella del departament (operacions.py).
# Mentre no estigui acabat, entorn.py us dona unes versions falses que ja funcionen.
from entorn import suma, resta, per_monomi, multiplica


def divideix(p, d):
    """Divideix p entre d (d té coeficient principal 1).
    Retorna dues coses: quocient, residu
    Exemple: ([1, 2, -3, -6], [1, 2]) -> ([1, 0, -3], [0])
    """
    quocient = [0]
    residu = normalitza(p)
    # És la divisió que feu a mà. Repetiu mentre el residu no sigui zero
    # i grau(residu) >= grau(d):
    #     c = el primer coeficient del residu
    #     n = grau(residu) - grau(d)
    #     quocient = quocient + c·xⁿ        (suma i monomi)
    #     residu   = residu - d · c·xⁿ      (resta i per_monomi)
    # Al final, retorneu quocient, residu
    pass


def es_divisible(p, d):
    """True si el residu de p : d és zero."""
    pass


def comprova_divisio(p, d, q, r):
    """True si q·d + r és igual a p."""
    pass
