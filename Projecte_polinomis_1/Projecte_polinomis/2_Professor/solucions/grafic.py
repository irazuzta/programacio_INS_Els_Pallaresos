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

def grafic_ascii(p, inici, final):
    """Gràfic amb caràcters: una columna per a cada x enter, files de valors."""
    xs, ys = taula_valors(p, inici, final, 1)
    maxim = max(ys)
    minim = min(ys)
    files = []
    y = maxim
    while y >= minim:
        fila = ""
        for i in range(len(xs)):
            if round(ys[i]) == y:
                fila = fila + "*"
            elif xs[i] == 0:
                fila = fila + "|"
            elif y == 0:
                fila = fila + "-"
            else:
                fila = fila + " "
        files.append(fila)
        y = y - 1
    return "\n".join(files)
