# opcions_algebra.py · Opcions 4 i 5 del menú · Departament Àlgebra (SOLUCIÓ)
from operacions import suma, resta, multiplica
from divisio import divideix
from eines_app import registra, com_a_text, demana_polinomi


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
