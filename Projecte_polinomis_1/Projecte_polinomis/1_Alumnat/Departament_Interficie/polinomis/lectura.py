# lectura.py · Parella 2 · Departament Interfície
# Codis d'alumne: ...... i ......
#
# Programeu les funcions d'aquest fitxer. NO canvieu els noms de les funcions
# ni els paràmetres: són el contracte amb la resta del projecte.
# Proveu-les amb el fitxer test_lectura.py (F5).

from base import normalitza


def llegir_coeficients(text):
    """Converteix un text amb els coeficients en un polinomi.
    Exemple: '1 0 -2 1' -> [1, 0, -2, 1]
    """
    polinomi = []
    pass


def cerca_polinomi(noms, polinomis, nom):
    """Busca el nom a la llista de noms i retorna el polinomi de la mateixa posició.
    Si no hi és, retorna [].
    """
    pass


def desa_biblioteca(nom_fitxer, noms, polinomis):
    """Escriu al fitxer una línia per polinomi, amb el format  P: 1 0 -4
    No retorna res.
    """
    pass


def carrega_biblioteca(nom_fitxer):
    """Llegeix el fitxer i retorna dues llistes: noms, polinomis.
    Si el fitxer no existeix, retorna [], []
    """
    noms = []
    polinomis = []
    pass


# ---------- AMPLIACIÓ (opcional) ----------
# terme_a_parell(terme), separa_termes(text), llegir_polinomi(text)
