#import re
from dataclasses import dataclass, field

from .formula import Universe, parse


@dataclass
class Default:
    pre: str = "True"
    just: list = field(default_factory=list)
    cons: str = ""

    def __str__(self):
        return f"{self.pre} : {', '.join(self.just)} / {self.cons}"

    def to_dict(self):
        return {"pre": self.pre, "just": list(self.just), "cons": self.cons}

    @staticmethod
    def from_dict(d):
        return Default(d["pre"], list(d["just"]), d["cons"])


""" 
---------------------------------
verification symentique -- en utilisant  les interpretations 
---------------------------------
"""

def classify(d):
    
    pre, cons = parse(d.pre or "True"), parse(d.cons)
    js = [parse(j) for j in d.just]
    U = Universe([pre, cons] + js)
    tc, labels = U.t(cons), []
    conj = U.full
    tj = [U.t(j) for j in js]
    for x in tj:
        conj &= x
    if len(js) == 1 and tj[0] == tc:
        labels.append("normal")
    elif conj & (U.full ^ tc) == 0:
        labels.append("semi-normal")
    else:
        labels.append("général ")
    return ", ".join(labels)



"""

============================================
verification logique vu en cour mais -BAD results-
=================================================== 
def is_semi_normal(just, cons):

   # Vérifie si Just = Cons AND X
  

    # Chercher les composants séparés par AND
    parts = re.split(r's+(?:AND|and|∧)s+', just)

    # Vérifier si la conclusion est présente
    normalized_parts = [p.strip() for p in parts]

    return cons.strip() in normalized_parts and len(normalized_parts) >= 2


def classify(d):
    # pre = parse(d.pre or "True")
    cons = parse(d.cons)
    js = [parse(j) for j in d.just]

    # 1. Normal
    if len(js) == 1 and str(js[0]) == str(cons):
        return "normal"

    # 2. Semi-normal
    for j in js:
        if is_semi_normal(str(j), str(cons)):
            return "semi-normal"

    # 3. Général
    return "général (non semi-normal)"
    
    """