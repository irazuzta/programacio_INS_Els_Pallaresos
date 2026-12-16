# provador.py · eina per als tests del projecte polinomis (NO cal modificar-lo)
# Ús:  comprova(funcio, [arguments], resultat_esperat, "descripció")
#      resum()   al final del fitxer de tests

_superats = [0]
_total = [0]

def seccio(titol):
    """Escriu un títol per separar grups de tests (Mínim, Ampliació...)."""
    print()
    print("== " + titol + " ==")

def comprova(funcio, arguments, esperat, descripcio):
    """Crida funcio(*arguments) i compara el resultat amb l'esperat.
    Si la funció dona error, el test falla però els altres continuen."""
    _total[0] = _total[0] + 1
    try:
        obtingut = funcio(*arguments)
    except Exception as error:
        print("  ✘ " + descripcio)
        print("      la funció ha donat un error: " + type(error).__name__ + ": " + str(error))
        return
    if obtingut == esperat:
        _superats[0] = _superats[0] + 1
        print("  ✔ " + descripcio)
    else:
        print("  ✘ " + descripcio)
        print("      esperat:  " + repr(esperat))
        print("      obtingut: " + repr(obtingut))

def resum():
    """Escriu quants tests s'han superat."""
    print()
    print(f"{_superats[0]} de {_total[0]} tests superats")
