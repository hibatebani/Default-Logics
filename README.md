# Default-Logics


Application graphique en **Python 3 / Streamlit** pour construire, analyser et sauvegarder des **théories de logique des défauts** (Reiter, 1980) : saisie des faits `W` et des défauts `D`, calcul des extensions, raisonnement sceptique ou crédule, et visualisation des théories sauvegardées en 2D et en 3D.

Mini-projet universitaire — Département d'intelligence artificielle, USTHB (2026–2027).

## Fonctionnalités

- Saisie de **W** (formules) et de **D** (défauts `α : β₁, …, βₙ / γ`) avec détection des erreurs (symbole non valide, erreur de syntaxe, formule incomplète) et de l'incohérence de W
- Classification des défauts : normal, semi-normal, général
- **Calcul des extensions** d'une théorie (0, 1 ou plusieurs)
- Raisonnement **sceptique** (formule dans toutes les extensions) ou **crédule** (dans au moins une)
- Sauvegarde dans un fichier JSON, sauvegarde automatique d'un brouillon, Annuler / Rétablir
- Bibliothèque de théories avec **recherche** (numéro, variable, symbole, formule de W, de D ou d'une extension)
- Visualisation **2D** (cartes) et **3D** (graphe interactif Plotly + NetworkX)
- 23 théories d'exemple tirées du cours (Tweety, diamant de Nixon, etc.)

## Installation

```bash
git clone https://github.com/<votre-compte>/<nom-du-depot>.git
cd <nom-du-depot>
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## Lancement

```bash
streamlit run main.py
```

## Tests

```bash
pytest
```

## Syntaxe des formules

| Symbole | Signification | Priorité (forte → faible) |
|---|---|---|
| `p`, `q`, `A`, `bird`… | Variable propositionnelle (sensible à la casse) | — |
| `~` | Négation | 1 |
| `&` | Conjonction | 2 |
| `\|` | Disjonction | 3 |
| `->` | Implication | 4 |
| `<->` | Équivalence | 5 |
| `True`, `False` | Constantes | — |

Un défaut se saisit avec trois champs : **prérequis** (vide = `True`), **justifications** (séparées par des virgules) et **conséquent**.

## Exemple : le diamant de Nixon

- `W = { quaker, republican }`
- `D = { quaker : pacifist / pacifist , republican : ~pacifist / ~pacifist }`

Résultat : 2 extensions. `pacifist` est une conséquence **crédule** mais pas **sceptique**.

## Format de sauvegarde

Toutes les théories sont enregistrées dans `examples/example.json` (liste d'objets) :

```json
{
  "id": 7, "created": "2026-11-26T00:00:00", "modified": "2026-11-26T00:00:00",
  "W": ["quaker", "republican"],
  "D": [{"pre": "quaker", "just": ["pacifist"], "cons": "pacifist"},
        {"pre": "republican", "just": ["~pacifist"], "cons": "~pacifist"}],
  "extensions": [{"generating": [0], "formulas": ["quaker", "republican", "pacifist"], "consistent": true}]
}
```

## Architecture (MVC)

```
main.py
models/          formula, default, consistency, extensions, consequences, theory
views/           main_window, theory_editor, saved_theories, guide
controllers/     theory_controller, navigation_controller, file_controller
visualization/   graph_2d, graph_3d
storage/         file_manager
examples/        example.json
tests/           test_formula, test_extensions, test_consequences, test_examples
```

Le modèle contient toute la logique ; le contrôleur ne dépend pas de Streamlit et se teste seul.

## Algorithme des extensions

Pour chaque sous-ensemble `S` de défauts supposés appliqués, on pose `E = Th(W ∪ conséquents de S)`, puis on calcule `Γ(E)` (prérequis dérivés de l'ensemble en construction, justifications cohérentes avec `E`). `E` est une extension si `Γ(E) = E`. Les formules sont évaluées par tables de vérité sur des entiers (bitsets).

## Limites

- Logique **propositionnelle** uniquement (pas de prédicats ni de quantificateurs)
- Énumération exponentielle : 14 défauts et 18 variables au maximum
- Dans le graphe 3D, les liens entre nœuds sont aléatoires et purement décoratifs

## Référence

R. Reiter, « A Logic for Default Reasoning », *Artificial Intelligence* 13(1–2), 1980.
