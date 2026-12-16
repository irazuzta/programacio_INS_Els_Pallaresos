# opcions_interficie.py · Opcions 1, 2 i 3 del menú · Departament Interfície
# Codis d'alumne: ......
#
# Es programa a la sessió d'integració. Aquí sí que hi ha input() i print().
# Cada opció rep les dues llistes de la biblioteca: noms i polinomis.
# L'opció 2 ja està feta: feu-la servir de model.

from lectura import llegir_coeficients, desa_biblioteca
from eines_app import BIBLIOTECA, registra, com_a_text


def opcio_introduir(noms, polinomis):
    """1. Demana un nom (per exemple R) i els coeficients separats per espais.
    Si el nom ja és a la biblioteca, en substitueix el polinomi; si no, l'afegeix.
    Mostra  R = x² - 4  i ho registra a l'historial.
    """
    pass


def opcio_biblioteca(noms, polinomis):
    """2. Mostra tots els polinomis de la biblioteca (JA FET, és el model)."""
    if noms == []:
        print("La biblioteca és buida.")
    for i in range(len(noms)):
        print("  " + noms[i] + " = " + com_a_text(polinomis[i]))


def opcio_desar(noms, polinomis):
    """3. Desa la biblioteca al fitxer BIBLIOTECA, ho diu a l'usuari i ho registra."""
    pass
