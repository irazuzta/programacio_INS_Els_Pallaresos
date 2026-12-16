# entorn.py · d'on surten les funcions dels ALTRES mòduls (ja ve fet)
#
# Mentre un mòdul proveïdor no està acabat, es fan servir les versions falses.
# Quan el mòdul real passa tots els seus tests, s'afegeix el seu nom a ACABATS
# i, a partir d'aquell moment, tothom fa servir el mòdul real.
# La llista ACABATS només la canviem nosaltres.

ACABATS = ["operacions", "ruffini", "avaluacio", "text"]   # versió completa: tots els mòduls reals

if "operacions" in ACABATS:
    from operacions import suma, resta, per_monomi, multiplica
else:
    from falsos import suma, resta, per_monomi, multiplica

if "ruffini" in ACABATS:
    from ruffini import ruffini, es_arrel
else:
    from falsos import ruffini, es_arrel

if "avaluacio" in ACABATS:
    from avaluacio import taula_valors
else:
    from falsos import taula_valors

if "text" in ACABATS:
    from text import a_text
else:
    from falsos import a_text
