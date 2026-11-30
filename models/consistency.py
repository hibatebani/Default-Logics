from .formula import FormulaError, Universe, parse


def check_formula(text):
    """Retourne l'arbre syntaxique ; lève FormulaError si la formule est invalide."""
    return parse(text)


def check_default(pre, just, cons):
    errors = []
    for label, f in [("Prérequis", pre or "True")] + [("Justification", j) for j in just] + [("Conséquent", cons)]:
        try:
            parse(f)
        except FormulaError as e:
            errors.append(f"{label} « {f} » : {e}")
    if not cons.strip():
        errors.append("Le conséquent est obligatoire.")
    return errors

# teste de coherence : il n'y a aucune contradiction qui l'empêche d'être vraie
def is_consistent(formulas):
    if not formulas:
        return True
    asts = [parse(f) for f in formulas]
    U = Universe(asts)
    m = U.full
    for a in asts:
        m &= U.t(a)
    return m != 0
