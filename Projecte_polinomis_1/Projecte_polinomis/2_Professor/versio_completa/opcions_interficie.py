# opcions_interficie.py · Opcions 1, 2 i 3 del menú · Departament Interfície (SOLUCIÓ)
from lectura import llegir_coeficients, desa_biblioteca
from eines_app import BIBLIOTECA, registra, com_a_text


def opcio_introduir(noms, polinomis):
    nom = input("Nom del polinomi nou (per exemple, R): ")
    p = llegir_coeficients(input("Coeficients separats per espais: "))
    if nom in noms:
        polinomis[noms.index(nom)] = p
    else:
        noms.append(nom)
        polinomis.append(p)
    print(nom + " = " + com_a_text(p))
    registra("nou polinomi " + nom + " = " + com_a_text(p))


def opcio_biblioteca(noms, polinomis):
    if noms == []:
        print("La biblioteca és buida.")
    for i in range(len(noms)):
        print("  " + noms[i] + " = " + com_a_text(polinomis[i]))


def opcio_desar(noms, polinomis):
    desa_biblioteca(BIBLIOTECA, noms, polinomis)
    print("Biblioteca desada a " + BIBLIOTECA)
    registra("biblioteca desada")
