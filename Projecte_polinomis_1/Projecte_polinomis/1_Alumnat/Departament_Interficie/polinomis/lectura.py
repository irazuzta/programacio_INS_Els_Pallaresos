# lectura.py · Parella 2 · Departament Interfície
# Codis d'alumne: ...... i ......
#
# Programeu les funcions d'aquest fitxer. NO canvieu els noms de les funcions
# ni els paràmetres: són el contracte amb la resta del projecte.
# Proveu-les amb el fitxer test_lectura.py (F5).
# Hi ha parts ja fetes (sobretot dels fitxers): llegiu-les bé abans de començar.

from base import normalitza


def llegir_coeficients(text):
    """Converteix un text amb els coeficients en un polinomi.
    Exemple: '1 0 -2 1' -> [1, 0, -2, 1]
    """
    polinomi = []
    for tros in text.split():      # '1 0 -2 1'.split() -> ['1', '0', '-2', '1']
        pass                       # afegiu cada tros, convertit a enter
    return normalitza(polinomi)


def cerca_polinomi(noms, polinomis, nom):
    """Busca el nom a la llista de noms i retorna el polinomi de la mateixa posició.
    Si no hi és, retorna [].
    """
    pass


def desa_biblioteca(nom_fitxer, noms, polinomis):
    """Escriu al fitxer una línia per polinomi, amb el format  P: 1 0 -4
    No retorna res.
    """
    with open(nom_fitxer, "w") as fitxer:
        for i in range(len(noms)):
            linia = noms[i] + ":"
            # Afegiu a linia cada coeficient de polinomis[i], amb un espai davant.
            pass
            fitxer.write(linia + "\n")


def carrega_biblioteca(nom_fitxer):
    """Llegeix el fitxer i retorna dues llistes: noms, polinomis.
    Si el fitxer no existeix, retorna [], []
    """
    noms = []
    polinomis = []
    try:
        with open(nom_fitxer, "r") as fitxer:
            for linia in fitxer:
                parts = linia.strip().split(":")    # 'P: 1 0 -4' -> ['P', ' 1 0 -4']
                # parts[0] és el nom i parts[1], els coeficients (useu llegir_coeficients).
                pass
    except FileNotFoundError:
        return [], []
    return noms, polinomis


# ---------- AMPLIACIÓ (opcional) ----------
# terme_a_parell(terme), separa_termes(text), llegir_polinomi(text)
