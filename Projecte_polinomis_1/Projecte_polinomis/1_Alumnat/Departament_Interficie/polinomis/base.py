# base.py · funcions bàsiques (ja ve fet)

def normalitza(p):
    """Retorna una còpia de p sense zeros al davant. El polinomi zero és [0]."""
    i = 0
    while i < len(p) - 1 and p[i] == 0:
        i = i + 1
    resultat = p[i:]
    if resultat == []:
        resultat = [0]
    return resultat


def grau(p):
    """Retorna el grau de p. El del polinomi zero és 0."""
    return len(normalitza(p)) - 1


def es_zero(p):
    """Retorna True si p és el polinomi zero."""
    return normalitza(p) == [0]


def coeficient(p, k):
    """Retorna el coeficient de x elevat a k (0 si k passa del grau)."""
    p = normalitza(p)
    n = len(p) - 1
    if k < 0 or k > n:
        return 0
    return p[n - k]


def monomi(c, n):
    """Retorna el polinomi c·x^n."""
    if c == 0:
        return [0]
    resultat = [c]
    for i in range(n):
        resultat.append(0)
    return resultat
