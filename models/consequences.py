from .formula import Universe, parse

# Elle vérifie si un query est logiquement impliquée par un ensemble de formules

def entails(formulas, query):
    asts = [parse(f) for f in formulas]
    q = parse(query)
    U = Universe(asts + [q])
    m = U.full
    for a in asts:
        m &= U.t(a)
    return m & (U.full ^ U.t(q)) == 0


def skeptical(extensions, query):
    """Vrai si la formule appartient à toutes les extensions (vrai à vide s'il n'y en a pas)."""
    return all(entails(e["formulas"], query) for e in extensions)


def credulous(extensions, query):
    """Vrai si la formule appartient à au moins une extension."""
    return any(entails(e["formulas"], query) for e in extensions)
