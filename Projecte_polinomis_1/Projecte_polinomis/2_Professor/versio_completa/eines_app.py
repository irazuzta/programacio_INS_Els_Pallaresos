# eines_app.py · eines comunes de l'aplicació (ja ve fet, NO es modifica)
# Les fan servir les opcions de tots els departaments.

from text import a_text
from lectura import cerca_polinomi

BIBLIOTECA = "biblioteca.txt"
HISTORIAL = "historial.txt"


def registra(text):
    """Afegeix una línia a l'historial (historial.txt)."""
    with open(HISTORIAL, "a", encoding="utf-8") as fitxer:
        fitxer.write(text + "\n")


def com_a_text(p):
    """Text d'un polinomi per mostrar-lo a la pantalla: [1, 0, -4] -> 'x² - 4'."""
    return a_text(p)


def demana_polinomi(noms, polinomis):
    """Demana el nom d'un polinomi de la biblioteca.
    Retorna dues coses: el nom i el polinomi ([] si no hi és, i avisa).
    """
    nom = input("Nom del polinomi: ")
    p = cerca_polinomi(noms, polinomis, nom)
    if p == []:
        print("No hi ha cap polinomi amb aquest nom.")
    return nom, p
