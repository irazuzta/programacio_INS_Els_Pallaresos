# opcions_analisi.py · Opcions 8 i 9 del menú · Departament Anàlisi (SOLUCIÓ)
from avaluacio import avalua, taula_valors, desa_taula_csv
from grafic import dibuixa
from eines_app import registra, com_a_text, demana_polinomi


def opcio_valors(noms, polinomis):
    nom, p = demana_polinomi(noms, polinomis)
    if p == []:
        return
    x = float(input("Valor de x: "))
    print(nom + "(" + str(x) + ") = " + str(avalua(p, x)))
    registra(nom + "(" + str(x) + ") = " + str(avalua(p, x)))
    if input("Vols la taula de valors? (s/n): ") == "s":
        inici = int(input("Des de: "))
        final = int(input("Fins a: "))
        xs, ys = taula_valors(p, inici, final, 1)
        for i in range(len(xs)):
            print("  x = " + str(xs[i]) + "   " + nom + "(x) = " + str(ys[i]))
        if input("Vols desar-la en un fitxer CSV? (s/n): ") == "s":
            desa_taula_csv(p, inici, final, 1, "taula.csv")
            print("Taula desada a taula.csv")
            registra("taula de " + nom + " desada a taula.csv")


def opcio_grafic(noms, polinomis):
    nom, p = demana_polinomi(noms, polinomis)
    if p == []:
        return
    inici = int(input("Des de: "))
    final = int(input("Fins a: "))
    dibuixa(p, inici, final, nom + " = " + com_a_text(p))
    registra("gràfic de " + nom)
