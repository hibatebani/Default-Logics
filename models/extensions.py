import re
from .formula import Universe, parse

MAX_DEFAULTS = 14

TRUE_TOKENS = {"", "T", "⊤", "true", "True", "1"}

def _norm(s):
    s = (s or "").strip()
    return "True" if s in TRUE_TOKENS else s 

def _variables(formulas):
    """Noms de variables propositionnelles, dans l'ordre d'apparition."""
    seen = []
    for f in formulas:
        for v in re.findall(r"[A-Za-z_]\w*", f):
            if v not in ("True", "False") and v not in seen:
                seen.append(v)
    return seen


def _literals(U, E, variables):
    """Littéraux (p ou ¬p) impliqués par l'ensemble de modèles E."""
    lits = []
    for v in variables:
        tv = U.t(parse(v))
        if E & (U.full ^ tv) == 0:      # E ⊆ modèles de v  -> v
            lits.append(v)
        elif E & tv == 0:               # E ⊆ modèles de ¬v -> ¬v
            lits.append("~" + v)
    return lits


def compute_extensions(W, D):
    n = len(D)
    if n > MAX_DEFAULTS:
        raise ValueError(f"Trop de défauts ({n} > {MAX_DEFAULTS}) pour l'énumération.")
    wa = [parse(w) for w in W]
    da = [(parse(_norm(d.pre)),
       [parse(_norm(j)) for j in d.just],
       parse(_norm(d.cons)))
       for d in D]
    U = Universe(wa + [x for p, js, c in da for x in [p, c, *js]])
    W0 = U.full
    for w in wa:
        W0 &= U.t(w)
    pre = [U.t(p) for p, _, _ in da]
    just = [[U.t(j) for j in js] for _, js, _ in da]
    cons = [U.t(c) for _, _, c in da]

    variables = _variables(
      list(W) + [s for d in D for s in [_norm(d.pre), _norm(d.cons), *map(_norm, d.just)]]
    )

    found = {}
    for mask in range(1 << n):
        E = W0
        for i in range(n):
            if mask >> i & 1:
                E &= cons[i]
        A, applied, changed = W0, [], True
        while changed:
            changed = False
            for i in range(n):
                if i in applied or A & (U.full ^ pre[i]):
                    continue
                if any(E & j == 0 for j in just[i]):
                    continue
                A &= cons[i]
                applied.append(i)
                changed = True
        if A == E and E not in found:
            found[E] = (sorted(applied), E != 0)

    result = []
    for E, (g, ok) in found.items():
        result.append({
            "generating": g,
            "formulas": _literals(U, E, variables) if ok else ["⊥"],
            "consistent": ok,
        })
    return result