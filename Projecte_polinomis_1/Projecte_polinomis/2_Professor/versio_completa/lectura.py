# lectura.py · Parella 2 · Departament Interfície (SOLUCIÓ DE REFERÈNCIA)
from base import normalitza


def llegir_coeficients(text):
    """'1 0 -2 1' -> [1, 0, -2, 1]"""
    polinomi = []
    for tros in text.split():
        polinomi.append(int(tros))
    return normalitza(polinomi)


def cerca_polinomi(noms, polinomis, nom):
    """Polinomi que té aquest nom; [] si no hi és."""
    for i in range(len(noms)):
        if noms[i] == nom:
            return polinomis[i]
    return []


def desa_biblioteca(nom_fitxer, noms, polinomis):
    """Escriu una línia per polinomi: 'P: 1 0 -4'."""
    with open(nom_fitxer, "w") as fitxer:
        for i in range(len(noms)):
            linia = noms[i] + ":"
            for c in polinomis[i]:
                linia = linia + " " + str(c)
            fitxer.write(linia + "\n")


def carrega_biblioteca(nom_fitxer):
    """Retorna (noms, polinomis). Si el fitxer no existeix, ([], [])."""
    noms = []
    polinomis = []
    try:
        with open(nom_fitxer, "r") as fitxer:
            for linia in fitxer:
                parts = linia.strip().split(":")
                noms.append(parts[0])
                polinomis.append(llegir_coeficients(parts[1]))
    except FileNotFoundError:
        return [], []
    return noms, polinomis


# ---------- AMPLIACIÓ ----------

def terme_a_parell(terme):
    """'-2x' -> (-2, 1)"""
    signe = 1
    if terme[0] == "-":
        signe = -1
    if terme[0] == "+" or terme[0] == "-":
        terme = terme[1:]
    if "x" not in terme:
        return signe * int(terme), 0
    parts = terme.split("x")
    coeficient = 1
    if parts[0] != "":
        coeficient = int(parts[0])
    exponent = 1
    if parts[1] != "":
        exponent = int(parts[1][1:])
    return signe * coeficient, exponent


def separa_termes(text):
    """'3x^3-2x+1' -> ['3x^3', '-2x', '+1']"""
    text = text.replace(" ", "")
    termes = []
    actual = ""
    for caracter in text:
        if (caracter == "+" or caracter == "-") and actual != "":
            termes.append(actual)
            actual = caracter
        else:
            actual = actual + caracter
    termes.append(actual)
    return termes


def llegir_polinomi(text):
    """'3x^3-2x+1' -> [3, 0, -2, 1]"""
    coeficients = []
    exponents = []
    for terme in separa_termes(text):
        c, n = terme_a_parell(terme)
        coeficients.append(c)
        exponents.append(n)
    grau = max(exponents)
    polinomi = [0] * (grau + 1)
    for i in range(len(coeficients)):
        posicio = grau - exponents[i]
        polinomi[posicio] = polinomi[posicio] + coeficients[i]
    return normalitza(polinomi)
