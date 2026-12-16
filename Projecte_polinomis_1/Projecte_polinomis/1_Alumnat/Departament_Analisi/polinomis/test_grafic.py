# test_grafic.py · Parella 8 · Departament Anàlisi
# El gràfic es comprova mirant-lo. Aquests tests només miren que es dibuixa
# el que toca (sense obrir cap finestra).
import warnings
warnings.filterwarnings("ignore")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
# Tests ja fets. NO es modifiquen.
# Executeu aquest fitxer (F5) per veure quants tests passa el vostre mòdul.
from provador import seccio, comprova, resum
from grafic import dibuixa, dibuixa_diversos


def titol_del_grafic(p, inici, final, titol):
    dibuixa(p, inici, final, titol)
    return plt.gca().get_title()


def te_corba(p, inici, final):
    dibuixa(p, inici, final, "prova")
    return len(plt.gca().lines) >= 1


def nombre_de_corbes(polinomis, inici, final):
    dibuixa_diversos(polinomis, inici, final)
    eixos = plt.gca()
    corbes = 0
    for linia in eixos.lines:
        if not linia.get_label().startswith("_"):
            corbes = corbes + 1
    return corbes


def te_llegenda(polinomis, inici, final):
    dibuixa_diversos(polinomis, inici, final)
    return plt.gca().get_legend() is not None


seccio("Mínim · dibuixa")
comprova(te_corba, [[1, 0, -4], -3, 3], True, "dibuixa una corba")
comprova(titol_del_grafic, [[1, 0, -4], -3, 3, "x² - 4"], "x² - 4", "posa el títol")

seccio("Mínim · dibuixa_diversos")
comprova(nombre_de_corbes, [[[1, 0, -4], [2, 3]], -3, 3], 2, "dues corbes amb nom")
comprova(te_llegenda, [[[1, 0, -4], [2, 3]], -3, 3], True, "té llegenda")

try:
    from grafic import dibuixa_amb_punts

    def punts_marcats(p, inici, final, punts):
        dibuixa_amb_punts(p, inici, final, "prova", punts)
        marcats = 0
        for linia in plt.gca().lines:
            if linia.get_marker() == "o":
                marcats = marcats + 1
        return marcats

    seccio("Ampliació · dibuixa_amb_punts")
    comprova(punts_marcats, [[1, 0, -4], -3, 3, [-2, 2]], 2, "dos punts marcats amb o")
except ImportError:
    print()
    print("(Ampliació no començada)")

resum()
