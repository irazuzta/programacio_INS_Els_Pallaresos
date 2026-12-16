# app.py · Aplicació del projecte polinomis (ja ve fet, NO es modifica)
# És el programa que fa servir tots els mòduls. Les opcions del menú són als fitxers
# opcions_<departament>.py: cada departament programa les seves a la sessió d'integració.

from lectura import carrega_biblioteca, desa_biblioteca
from eines_app import BIBLIOTECA
from opcions_interficie import opcio_introduir, opcio_biblioteca, opcio_desar
from opcions_algebra import opcio_operar, opcio_dividir
from opcions_arrels import opcio_ruffini, opcio_arrels
from opcions_analisi import opcio_valors, opcio_grafic


def mostra_menu():
    print()
    print("========= POLINOMIS =========")
    print("1. Introduir un polinomi")
    print("2. Veure la biblioteca")
    print("3. Desar la biblioteca")
    print("4. Sumar, restar o multiplicar")
    print("5. Dividir")
    print("6. Ruffini per (x - a)")
    print("7. Arrels i factorització")
    print("8. Valor en un punt i taula de valors")
    print("9. Gràfic")
    print("0. Sortir")


# ---------- PROGRAMA PRINCIPAL ----------
# Les dues llistes noms i polinomis són la biblioteca: es carreguen del fitxer en començar,
# totes les opcions les reben, i es desen al fitxer en sortir.

noms, polinomis = carrega_biblioteca(BIBLIOTECA)
print("Biblioteca carregada: " + str(len(noms)) + " polinomis.")
opcio = ""
while opcio != "0":
    mostra_menu()
    opcio = input("Tria una opció: ")
    if opcio == "1":
        opcio_introduir(noms, polinomis)
    elif opcio == "2":
        opcio_biblioteca(noms, polinomis)
    elif opcio == "3":
        opcio_desar(noms, polinomis)
    elif opcio == "4":
        opcio_operar(noms, polinomis)
    elif opcio == "5":
        opcio_dividir(noms, polinomis)
    elif opcio == "6":
        opcio_ruffini(noms, polinomis)
    elif opcio == "7":
        opcio_arrels(noms, polinomis)
    elif opcio == "8":
        opcio_valors(noms, polinomis)
    elif opcio == "9":
        opcio_grafic(noms, polinomis)
    elif opcio != "0":
        print("Opció no vàlida.")
desa_biblioteca(BIBLIOTECA, noms, polinomis)
print("Biblioteca desada. Fins aviat!")
