# grafic.py · Parella 8 · Departament Anàlisi
# Codis d'alumne: ...... i ......
#
# Programeu les funcions d'aquest fitxer. NO canvieu els noms de les funcions
# ni els paràmetres: són el contracte amb la resta del projecte.
# Proveu-les amb el fitxer test_grafic.py (F5).

import matplotlib.pyplot as plt
# Funció de l'altra parella del departament (avaluacio.py).
# Mentre no estigui acabat, entorn.py us dona una versió falsa que ja funciona.
from entorn import taula_valors


def dibuixa(p, inici, final, titol):
    """Obre una finestra amb el gràfic de p entre inici i final,
    amb els eixos, la quadrícula i el títol.
    """
    xs, ys = taula_valors(p, inici, final, 0.1)
    plt.figure()
    pass
    plt.show()


def dibuixa_diversos(polinomis, inici, final):
    """Dibuixa tots els polinomis de la llista al mateix gràfic, amb llegenda."""
    plt.figure()
    pass
    plt.show()


# ---------- AMPLIACIÓ (opcional) ----------
# dibuixa_amb_punts(p, inici, final, titol, punts)
