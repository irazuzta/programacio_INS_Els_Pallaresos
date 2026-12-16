# app.py · Aplicació del projecte polinomis (versió completa, sense comentar)
# És l'únic fitxer del projecte que parla amb l'usuari (input i print).

from lectura import llegir_coeficients, cerca_polinomi, desa_biblioteca, carrega_biblioteca
from text import a_text
from operacions import suma, resta, multiplica
from divisio import divideix
from ruffini import ruffini
from arrels import arrels_enteres, factoritza
from avaluacio import avalua, taula_valors, desa_taula_csv
from grafic import dibuixa

BIBLIOTECA = "biblioteca.txt"
HISTORIAL = "historial.txt"


def registra(text):
    """Afegeix una línia a l'historial."""
    with open(HISTORIAL, "a", encoding="utf-8") as fitxer:
        fitxer.write(text + "\n")


def com_a_text(p):
    """Text d'un polinomi per mostrar-lo a la pantalla."""
    return a_text(p)


def demana_polinomi(noms, polinomis):
    """Demana el nom d'un polinomi de la biblioteca. Retorna (nom, polinomi); [] si no hi és."""
    nom = input("Nom del polinomi: ")
    p = cerca_polinomi(noms, polinomis, nom)
    if p == []:
        print("No hi ha cap polinomi amb aquest nom.")
    return nom, p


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
    print("10. Eliminar un polinomi de la biblioteca")
    print("0. Sortir")


# ---------- INTERFÍCIE ----------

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


# ---------- ÀLGEBRA ----------

def opcio_operar(noms, polinomis):
    nom_p, p = demana_polinomi(noms, polinomis)
    nom_q, q = demana_polinomi(noms, polinomis)
    if p == [] or q == []:
        return
    operacio = input("Operació (+, - o *): ")
    if operacio == "+":
        r = suma(p, q)
    elif operacio == "-":
        r = resta(p, q)
    elif operacio == "*":
        r = multiplica(p, q)
    else:
        print("Operació no vàlida.")
        return
    text = "(" + com_a_text(p) + ") " + operacio + " (" + com_a_text(q) + ") = " + com_a_text(r)
    print(text)
    registra(text)


def opcio_dividir(noms, polinomis):
    nom_p, p = demana_polinomi(noms, polinomis)
    nom_d, d = demana_polinomi(noms, polinomis)
    if p == [] or d == []:
        return
    if d[0] != 1:
        print("El divisor ha de tenir coeficient principal 1.")
        return
    q, r = divideix(p, d)
    print("Quocient: " + com_a_text(q))
    print("Residu: " + com_a_text(r))
    registra(nom_p + " : " + nom_d + " -> quocient " + com_a_text(q) + ", residu " + com_a_text(r))


# ---------- ARRELS ----------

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


# ---------- ANÀLISI ----------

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


# ---------- BIBLIOTECA: ELIMINAR ----------

def opcio_eliminar(noms, polinomis):
    nom, p = demana_polinomi(noms, polinomis)
    if p == []:
        return
    if input("Segur que vols eliminar " + nom + " = " + com_a_text(p) + "? (s/n): ") != "s":
        print("No s'ha eliminat res.")
        return
    i = noms.index(nom)
    noms.pop(i)
    polinomis.pop(i)
    print(nom + " s'ha eliminat de la biblioteca.")
    registra("eliminat " + nom)


# ---------- PROGRAMA PRINCIPAL ----------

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
    elif opcio == "10":
        opcio_eliminar(noms, polinomis)
    elif opcio != "0":
        print("Opció no vàlida.")
desa_biblioteca(BIBLIOTECA, noms, polinomis)
print("Biblioteca desada. Fins aviat!")
