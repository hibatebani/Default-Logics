import copy
from models.formula import FormulaError
from models.default import Default
from models.theory import Theory
from models.consistency import check_formula, check_default, is_consistent
from models.extensions import compute_extensions
from models import consequences
from storage import file_manager


class TheoryController:
    def __init__(self):
        self.new()

    def new(self):
        self.W, self.D, self.extensions = [], [], None
        self.undo_stack, self.redo_stack = [], []
        self.dirty, self.current_id, self.created = False, None, ""
        self.autosave_error = None

    # --- historique / autosave -------------------------------------------------
    def _snapshot(self):
        return copy.deepcopy((self.W, self.D))

    def _changed(self):
        self.extensions, self.dirty = None, True
        self.autosave()

    def _push(self):
        self.undo_stack.append(self._snapshot())
        self.redo_stack.clear()

    def undo(self):
        if not self.undo_stack:
            return False
        self.redo_stack.append(self._snapshot())
        self.W, self.D = self.undo_stack.pop()
        self._changed()
        return True

    def redo(self):
        if not self.redo_stack:
            return False
        self.undo_stack.append(self._snapshot())
        self.W, self.D = self.redo_stack.pop()
        self._changed()
        return True

    def autosave(self):
        try:
            file_manager.save_draft({"W": self.W, "D": [d.to_dict() for d in self.D]})
            self.autosave_error = None
        except OSError as e:
            self.autosave_error = str(e)

    def restore_draft(self):
        d = file_manager.load_draft()
        if not d:
            return False
        self.W, self.D = d["W"], [Default.from_dict(x) for x in d["D"]]
        self.extensions, self.dirty = None, True
        return True

    # --- saisie ----------------------------------------------------------------
    def add_formulas(self, text):
        items = [s.strip() for line in text.splitlines() for s in line.split(";") if s.strip()]
        if not items:
            return False, "Aucune formule saisie."
        errors = []
        for f in items:
            try:
                check_formula(f)
            except FormulaError as e:
                errors.append(f"« {f} » : {e}")
        if errors:
            return False, "\n".join(errors)
        self._push()
        self.W += [f for f in items if f not in self.W]
        self._changed()
        if not is_consistent(self.W):
            return True, "Formules ajoutées, mais l'ensemble W est incohérent."
        return True, f"{len(items)} formule(s) ajoutée(s)."

    def add_default(self, pre, just_text, cons):
        pre, cons = pre.strip() or "True", cons.strip()
        just = [j.strip() for j in just_text.split(",") if j.strip()]
        errors = check_default(pre, just, cons)
        if errors:
            return False, "\n".join(errors)
        self._push()
        self.D.append(Default(pre, just, cons))
        self._changed()
        return True, "Défaut ajouté."

    def remove_formula(self, i):
        self._push(); self.W.pop(i); self._changed()

    def remove_default(self, i):
        self._push(); self.D.pop(i); self._changed()

    # --- raisonnement ----------------------------------------------------------
    def compute(self):
        try:
            self.extensions = compute_extensions(self.W, self.D)
            return True, f"{len(self.extensions)} extension(s) trouvée(s)."
        except (FormulaError, ValueError) as e:
            self.extensions = None
            return False, str(e)

    def query(self, mode, formula):
        if self.extensions is None:
            ok, msg = self.compute()
            if not ok:
                return False, msg
        try:
            check_formula(formula)
            fn = consequences.skeptical if mode == "Skeptical" else consequences.credulous
            res = fn(self.extensions, formula)
        except FormulaError as e:
            return False, str(e)
        note = " (vrai à vide : aucune extension)" if mode == "Skeptical" and not self.extensions else ""
        label = "sceptique" if mode == "Skeptical" else "crédule"
        verb = "est" if res else "n'est pas"
        return True, f"« {formula} » {verb} une conséquence {label}{note}."

    # --- fichiers --------------------------------------------------------------
    def save(self):
        if not self.W and not self.D:
            return False, "Rien à sauvegarder."
        if not is_consistent(self.W):
            return False, "W est incohérent : corrigez-le avant de sauvegarder."
        t = Theory(list(self.W), copy.deepcopy(self.D), self.extensions or [], self.current_id, self.created)
        try:
            data = t.to_dict()
            self.current_id = file_manager.save_theory(data)
            self.created = data["created"]
        except OSError as e:
            return False, f"Échec de la sauvegarde : {e}"
        self.dirty = False
        file_manager.clear_draft()
        return True, f"Théorie sauvegardée (n° {self.current_id})."

    def load(self, data):
        t = Theory.from_dict(data)
        self.new()
        self.W, self.D = t.W, t.D
        self.extensions = t.extensions or None
        self.current_id, self.created = t.id, t.created
