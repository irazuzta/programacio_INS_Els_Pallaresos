# app.py · Aplicació del projecte polinomis
# MODEL DE COMENTARIS (professor): una resposta possible per a cada bloc
#
# L'aplicació ja està feta, però tot el codi està comentat (cada línia comença per #).
# Treballeu bloc a bloc, en ordre:
#   1. Llegiu el codi del bloc i descomenteu-lo: traieu el # del principi de cada línia
#      (amb Thonny: seleccioneu només les línies de codi i Format > Descomenta, Alt+4).
#      Compte: només s'esborra el # que hi ha just davant del codi; la sagnia es manté.
#   2. Als blocs que us toquen («Comenteu-lo: ...»), escriviu el vostre comentari a l'espai
#      preparat, a les línies que comencen per "# >". Seguiu la pauta de comentaris.
#   3. Quan tots els blocs estiguin descomentats, executeu l'app (F5) i feu la prova final.
# L'app només funciona amb els 8 mòduls i el kit a la mateixa carpeta.


# ======================================================================
# BLOC 1 · Importacions i noms dels fitxers
# Comenteu-lo: TOTS ELS DEPARTAMENTS
# ----------------------------------------------------------------------
# > Porta a l'app les funcions dels 8 mòduls del projecte: cada línia from ... import diu de quin
# > fitxer ve cada funció, i per això tots els mòduls han d'estar a la mateixa carpeta.
# > També guarda en dues constants els noms dels fitxers que fa servir l'app (la biblioteca i
# > l'historial). Si un nom de funció no coincideix amb el del mòdul, l'app falla aquí mateix.
# ----------------------------------------------------------------------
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
# ============================== fi del bloc 1


# ======================================================================
# BLOC 2 · registra: l'historial
# Comenteu-lo: TOTS ELS DEPARTAMENTS
# ----------------------------------------------------------------------
# > registra(text) afegeix una línia al final de l'historial cada vegada que l'app fa alguna cosa.
# > Obre el fitxer en mode "a" (afegir): si fes servir "w", cada línia esborraria les anteriors.
# > L'encoding="utf-8" és necessari perquè els polinomis porten superíndexs (², ³) que el
# > Windows no sap desar amb la codificació per defecte. No retorna res.
# ----------------------------------------------------------------------
def registra(text):
    with open(HISTORIAL, "a", encoding="utf-8") as fitxer:
        fitxer.write(text + "\n")
# ============================== fi del bloc 2


# ======================================================================
# BLOC 3 · com_a_text i demana_polinomi
# Comenteu-lo: TOTS ELS DEPARTAMENTS
# ----------------------------------------------------------------------
# > com_a_text(p) només crida a_text del mòdul text: així totes les opcions mostren els polinomis
# > igual i, si un dia canviem el format, es canvia en un sol lloc.
# > demana_polinomi demana un nom amb input, el busca a la biblioteca amb cerca_polinomi i
# > retorna el nom i el polinomi. Si no hi és, avisa i retorna [] perquè l'opció que la crida
# > sàpiga que no ha de continuar (per això les opcions comproven if p == []).
# ----------------------------------------------------------------------
def com_a_text(p):
    return a_text(p)


def demana_polinomi(noms, polinomis):
    nom = input("Nom del polinomi: ")
    p = cerca_polinomi(noms, polinomis, nom)
    if p == []:
        print("No hi ha cap polinomi amb aquest nom.")
    return nom, p
# ============================== fi del bloc 3


# ======================================================================
# BLOC 4 · Opció 1 · introduir un polinomi
# Comenteu-lo: Departament Interfície
# ----------------------------------------------------------------------
# > Demana el nom i els coeficients, i llegir_coeficients converteix el text en una llista.
# > Si el nom ja existeix, en substitueix el polinomi a la mateixa posició (noms.index);
# > si no, afegeix el nom i el polinomi al final de les dues llistes, que van sempre aparellades.
# > Modifica les llistes que rep, per això els canvis es veuen a tota l'app. Ho mostra i ho registra.
# ----------------------------------------------------------------------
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
# ============================== fi del bloc 4


# ======================================================================
# BLOC 5 · Opció 2 · veure la biblioteca
# Comenteu-lo: Departament Interfície
# ----------------------------------------------------------------------
# > Recorre les dues llistes amb un índex i, per a cada posició i, mostra el nom i el polinomi
# > escrit amb com_a_text. Si la llista de noms és buida, ho diu abans (i el bucle no fa cap volta).
# > No modifica res ni registra res: només mostra.
# ----------------------------------------------------------------------
def opcio_biblioteca(noms, polinomis):
    if noms == []:
        print("La biblioteca és buida.")
    for i in range(len(noms)):
        print("  " + noms[i] + " = " + com_a_text(polinomis[i]))
# ============================== fi del bloc 5


# ======================================================================
# BLOC 6 · Opció 3 · desar la biblioteca
# Comenteu-lo: Departament Interfície
# ----------------------------------------------------------------------
# > Escriu les dues llistes al fitxer de la biblioteca amb desa_biblioteca (una línia per polinomi),
# > ho confirma a l'usuari i ho apunta a l'historial. És el mateix que fa l'app en sortir, però
# > a mitja sessió, per no perdre els polinomis si el programa es tanca malament.
# ----------------------------------------------------------------------
def opcio_desar(noms, polinomis):
    desa_biblioteca(BIBLIOTECA, noms, polinomis)
    print("Biblioteca desada a " + BIBLIOTECA)
    registra("biblioteca desada")
# ============================== fi del bloc 6


# ======================================================================
# BLOC 7 · Opció 4 · sumar, restar o multiplicar
# Comenteu-lo: Departament Àlgebra
# ----------------------------------------------------------------------
# > Demana dos polinomis de la biblioteca; si algun no hi és, return acaba l'opció sense fer res.
# > Segons l'operació triada (+, - o *) crida suma, resta o multiplica del mòdul operacions;
# > si no és cap de les tres, avisa i acaba. Construeix un sol text amb l'operació i el resultat
# > entre parèntesis, el mostra i desa el mateix text a l'historial.
# ----------------------------------------------------------------------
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
# ============================== fi del bloc 7


# ======================================================================
# BLOC 8 · Opció 5 · dividir
# Comenteu-lo: Departament Àlgebra
# ----------------------------------------------------------------------
# > Demana el dividend i el divisor. Abans de dividir comprova que el divisor tingui coeficient
# > principal 1 (d[0]), perquè divideix només funciona amb divisors així. Si tot és correcte,
# > divideix retorna dues coses alhora (quocient i residu), que es guarden a q i r, es mostren
# > i es registren.
# ----------------------------------------------------------------------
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
# ============================== fi del bloc 8


# ======================================================================
# BLOC 9 · Opció 6 · Ruffini
# Comenteu-lo: Departament Arrels
# ----------------------------------------------------------------------
# > Demana un polinomi i el valor de a, convertit a enter amb int perquè Ruffini treballa amb
# > enters. ruffini(p, a) retorna el quocient (una llista) i el residu (un número); per això el
# > quocient es mostra amb com_a_text i el residu amb str. Ho registra.
# ----------------------------------------------------------------------
def opcio_ruffini(noms, polinomis):
    nom, p = demana_polinomi(noms, polinomis)
    if p == []:
        return
    a = int(input("Valor de a: "))
    q, r = ruffini(p, a)
    print("Quocient: " + com_a_text(q))
    print("Residu: " + str(r))
    registra("Ruffini de " + nom + " per (x - " + str(a) + "): quocient " + com_a_text(q) + ", residu " + str(r))
# ============================== fi del bloc 9


# ======================================================================
# BLOC 10 · Opció 7 · arrels i factorització
# Comenteu-lo: Departament Arrels
# ----------------------------------------------------------------------
# > Demana un polinomi. Si el terme independent (p[-1]) és 0, avisa i acaba, perquè buscar arrels
# > entre els divisors de 0 no funciona. Si no, mostra les arrels enteres (sense repetir), les
# > arrels amb multiplicitat i el polinomi que queda després de factoritzar, que pot no tenir
# > arrels enteres. Registra les arrels.
# ----------------------------------------------------------------------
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
# ============================== fi del bloc 10


# ======================================================================
# BLOC 11 · Opció 8 · valor en un punt i taula de valors
# Comenteu-lo: Departament Anàlisi
# ----------------------------------------------------------------------
# > Demana un polinomi i un x amb float (pot tenir decimals) i mostra P(x) amb avalua.
# > Si l'usuari vol la taula, demana l'interval i taula_valors retorna dues llistes (les x i els
# > valors) que es recorren alhora amb un índex. Al final ofereix desar-la a taula.csv amb
# > desa_taula_csv. Cada pas que fa l'usuari queda registrat.
# ----------------------------------------------------------------------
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
# ============================== fi del bloc 11


# ======================================================================
# BLOC 12 · Opció 9 · gràfic
# Comenteu-lo: Departament Anàlisi
# ----------------------------------------------------------------------
# > Demana un polinomi i l'interval, i crida dibuixa amb el títol format pel nom i el polinomi
# > en text. La finestra del gràfic atura el programa fins que es tanca; després torna el menú.
# > Registra que s'ha fet el gràfic.
# ----------------------------------------------------------------------
def opcio_grafic(noms, polinomis):
    nom, p = demana_polinomi(noms, polinomis)
    if p == []:
        return
    inici = int(input("Des de: "))
    final = int(input("Fins a: "))
    dibuixa(p, inici, final, nom + " = " + com_a_text(p))
    registra("gràfic de " + nom)
# ============================== fi del bloc 12


# ======================================================================
# BLOC 13 · Opció 10 · eliminar un polinomi de la biblioteca
# Comenteu-lo: Departament Àlgebra
# ----------------------------------------------------------------------
# > Demana un polinomi de la biblioteca i, abans d'esborrar res, demana confirmació: si l'usuari
# > no respon s, no fa res. Si confirma, busca la posició del nom (noms.index) i l'esborra amb pop
# > de les dues llistes alhora, perquè noms i polinomis han de continuar aparellats. Ho registra.
# > L'esborrat només és definitiu quan es desa la biblioteca (opció 3 o en sortir).
# ----------------------------------------------------------------------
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
# ============================== fi del bloc 13


# ======================================================================
# BLOC 14 · El menú i el programa principal
# Comenteu-lo: TOTS ELS DEPARTAMENTS
# ----------------------------------------------------------------------
# > mostra_menu només escriu les opcions. El programa principal comença carregant la biblioteca
# > del fitxer a les dues llistes. El while es repeteix fins que l'usuari tria 0: mostra el menú,
# > llegeix l'opció i l'if/elif crida la funció corresponent passant-li les llistes. Una opció
# > desconeguda només avisa. En sortir del bucle desa la biblioteca, i per això no es perd res.
# ----------------------------------------------------------------------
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
# ============================== fi del bloc 14
