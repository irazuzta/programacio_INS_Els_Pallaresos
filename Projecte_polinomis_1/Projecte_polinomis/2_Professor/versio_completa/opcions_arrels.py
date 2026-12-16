# opcions_arrels.py · Opcions 6 i 7 del menú · Departament Arrels (SOLUCIÓ)
from ruffini import ruffini
from arrels import arrels_enteres, factoritza
from eines_app import registra, com_a_text, demana_polinomi


def opcio_ruffini(noms, polinomis):
    nom, p = demana_polinomi(noms, polinomis)
    if p == []:
        return
    a = int(input("Valor de a: "))
    q, r = ruffini(p, a)
    print("Quocient: " + com_a_text(q))
    print("Residu: " + str(r))
    registra("Ruffini de " + nom + " per (x - " + str(a) + "): quocient " + com_a_text(q) + ", residu " + str(r))


def opcio_arrels(noms, polinomis):
    nom, p = demana_polinomi(noms, polinomis)
    if p == []:
        return
    if p[-1] == 0:
        print("El terme independent és 0: aquesta opció no ho contempla.")
        return
    arrels = arrels_enteres(p)
    totes, queda = factoritza(p)
    print("Arrels enteres: " + str(arrels))
    print("Arrels amb multiplicitat: " + str(totes))
    print("Polinomi que queda: " + com_a_text(queda))
    registra("arrels de " + nom + ": " + str(totes))
