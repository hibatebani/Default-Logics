"""Parseur de formules propositionnelles et évaluation par tables de vérité (bitsets)."""
import re


class FormulaError(ValueError):
    pass

RESERVED = {"forall", "in", "not", "subseteq"}
_TOKEN = re.compile(r"\s*(<->|->|[A-Za-z_][A-Za-z0-9_]*|[~&|()])")

# decoupage en tokens 
def tokenize(text):
    text = text.strip()
    if not text:
        raise FormulaError("Formule vide.")
    tokens, pos = [], 0
    while pos < len(text):
        m = _TOKEN.match(text, pos)
        if not m:
            raise FormulaError(f"Symbole non valide : '{text[pos:].strip()[0]}'")
        tokens.append(m.group(1))
        pos = m.end()
    return tokens

# construire l'arbre syntaxique 
class _Parser:
    def __init__(self, tokens):
        self.t, self.i = tokens, 0
# regarder le prochain token sans avancer.
    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None
#  récupérer le token actuel et passer au suivant.
    def take(self, expected=None):
        tok = self.peek()
        if tok is None:
            raise FormulaError("Erreur de syntaxe : formule incomplète.")
        if expected and tok != expected:
            raise FormulaError(f"Erreur de syntaxe : '{expected}' attendu avant '{tok}'.")
        self.i += 1
        return tok

    def parse(self):
        a = self.iff()
        if self.peek() is not None:
            raise FormulaError(f"Erreur de syntaxe près de '{self.peek()}'.")
        return a

    def iff(self):
        a = self.imp()
        while self.peek() == "<->":
            self.take()
            a = ("iff", a, self.imp())
        return a

    def imp(self):
        a = self.or_()
        if self.peek() == "->":
            self.take()
            return ("imp", a, self.imp())
        return a

    def or_(self):
        a = self.and_()
        while self.peek() == "|":
            self.take()
            a = ("or", a, self.and_())
        return a

    def and_(self):
        a = self.not_()
        while self.peek() == "&":
            self.take()
            a = ("and", a, self.not_())
        return a

    def not_(self):
        if self.peek() == "~":
            self.take()
            return ("not", self.not_())
        return self.atom()

    def atom(self):#recuperer les var 
        tok = self.peek()
        if tok == "(":
            self.take()
            a = self.iff()
            self.take(")")
            return a
        if tok is None or not re.match(r"[A-Za-z_]", tok):
            raise FormulaError(f"Erreur de syntaxe près de '{tok}'." if tok else "Erreur de syntaxe : formule incomplète.")
        self.take()
        if tok in RESERVED:
            raise FormulaError(f"Mot-clé '{tok}' non pris en charge par le système.")
        if tok == "True":
            return ("const", True)
        if tok == "False":
            return ("const", False)
        return ("var", tok)


def parse(text):
    """Retourne l'arbre syntaxique ou lève FormulaError."""
    return _Parser(tokenize(text)).parse()


def to_str(a):
    t = a[0]
    if t == "var":
        return a[1]
    if t == "const":
        return "True" if a[1] else "False"
    if t == "not":
        return "~" + to_str(a[1])
    sym = {"and": "&", "or": "|", "imp": "->", "iff": "<->"}[t]
    return f"({to_str(a[1])} {sym} {to_str(a[2])})"


def atoms(a):
    if a[0] == "var":
        return {a[1]}
    if a[0] == "const":
        return set()
    return set().union(*(atoms(x) for x in a[1:]))


def _var_mask(i, n):
    size, period, half = 1 << n, 1 << (i + 1), 1 << i
    block = ((1 << half) - 1) << half
    m = 0
    for k in range(0, size, period):
        m |= block << k
    return m


class Universe:
    """ construire toutes les interpretations possibles des { 0 , 1 } """
    MAX_ATOMS = 18

    def __init__(self, asts):
        self.atoms = sorted(set().union(*(atoms(a) for a in asts))) if asts else []
        if len(self.atoms) > self.MAX_ATOMS:
            raise FormulaError(f"Trop de variables ({len(self.atoms)} > {self.MAX_ATOMS}).")
        self.n = len(self.atoms)
        self.full = (1 << (1 << self.n)) - 1

    def t(self, a):
        k = a[0]
        if k == "var":
            return _var_mask(self.atoms.index(a[1]), self.n)
        if k == "const":
            return self.full if a[1] else 0
        if k == "not":
            return self.full ^ self.t(a[1])
        x, y = self.t(a[1]), self.t(a[2])
        if k == "and":
            return x & y
        if k == "or":
            return x | y
        if k == "imp":
            return (self.full ^ x) | y
        return self.full ^ (x ^ y)  # iff
