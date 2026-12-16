# grafic.py · Parella 8 · Departament Anàlisi (SOLUCIÓ DE REFERÈNCIA)
import matplotlib.pyplot as plt
from entorn import taula_valors


def dibuixa(p, inici, final, titol):
    """Gràfic de p entre inici i final, amb eixos, quadrícula i títol."""
    xs, ys = taula_valors(p, inici, final, 0.1)
    plt.figure()
    plt.plot(xs, ys)
    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.grid(True)
    plt.title(titol)
    plt.show()


def dibuixa_diversos(polinomis, inici, final):
    """Tots els polinomis al mateix gràfic, amb llegenda."""
    plt.figure()
    for i in range(len(polinomis)):
        xs, ys = taula_valors(polinomis[i], inici, final, 0.1)
        plt.plot(xs, ys, label="polinomi " + str(i + 1))
    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.grid(True)
    plt.legend()
    plt.show()


# ---------- AMPLIACIÓ ----------

def dibuixa_amb_punts(p, inici, final, titol, punts):
    """Com dibuixa, i a més marca amb un punt cada x de la llista punts."""
    xs, ys = taula_valors(p, inici, final, 0.1)
    plt.figure()
    plt.plot(xs, ys)
    for x in punts:
        valors_x, valors_y = taula_valors(p, x, x, 1)
        plt.plot(valors_x, valors_y, "o")
    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.grid(True)
    plt.title(titol)
    plt.show()
