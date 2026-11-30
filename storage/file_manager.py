"""Bibliothèque unique : examples/example.json (liste de théories).
Brouillon automatique : storage/autosave.json."""
import json
import os
from pathlib import Path

BASE = Path(__file__).parent
LIBRARY = BASE.parent / "examples" / "example.json"
LEGACY_DIR = BASE / "theories"      # ancien stockage (un fichier par théorie)
AUTOSAVE = BASE / "autosave.json"

# Enregistrer des données dans un fichier de manière sécurisée en utilisant un fichier temporaire.
def _write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, path)

# Lire et récupérer toutes les théories enregistrées dans la bibliothèque principale example.json.
def _read_library():
    """Liste des théories ; lève OSError/ValueError si le fichier existe mais est illisible."""
    if not LIBRARY.exists():
        return []
    data = json.loads(LIBRARY.read_text(encoding="utf-8"))
    if isinstance(data, dict):          # fichier ne contenant qu'une seule théorie
        data = [data]
    if not isinstance(data, list):
        raise ValueError("le fichier doit contenir une liste de théories")
    return data

# Vérifier si le fichier principal est lisible et signaler les erreurs éventuelles.
def library_error():
    """Message d'erreur si example.json est illisible, sinon None."""
    try:
        _read_library()
        return None
    except (OSError, ValueError) as e:
        return f"Impossible de lire {LIBRARY.name} : {e}"

# Récupérer toutes les théories et les classer par identifiant 
def list_theories():
    try:
        return sorted(_read_library(), key=lambda t: t.get("id", 0))
    except (OSError, ValueError):
        return []

# Enregistrer une nouvelle théorie ou modifier une théorie existante.
def save_theory(data):
    """Ajoute ou remplace (même id) la théorie dans example.json. Retourne l'id ; lève OSError."""
    try:
        lib = _read_library()
    except ValueError as e:
        raise OSError(f"{LIBRARY.name} illisible ({e}) : sauvegarde annulée pour ne rien écraser")
    if not data.get("id"):
        data["id"] = max([t.get("id", 0) for t in lib] + [0]) + 1
    for i, t in enumerate(lib):
        if t.get("id") == data["id"]:
            lib[i] = data
            break
    else:
        lib.append(data)
    _write(LIBRARY, lib)
    return data["id"]

# Supprimer une théorie de la bibliothèque à partir de son identifiant.
def delete_theory(tid):
    try:
        lib = _read_library()
    except ValueError:
        return
    _write(LIBRARY, [t for t in lib if t.get("id") != tid])


def migrate_legacy():
    """Importe une seule fois les anciens fichiers storage/theories/theory_*.json dans example.json."""
    files = sorted(LEGACY_DIR.glob("theory_*.json"))
    if not files:
        return 0
    try:
        lib = _read_library()
    except (OSError, ValueError):
        return 0
    done = []
    for p in files:
        try:
            t = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        t["id"] = max([x.get("id", 0) for x in lib] + [0]) + 1
        lib.append(t)
        done.append(p)
    if done:
        _write(LIBRARY, lib)
        for p in done:
            p.rename(p.with_name(p.name + ".migrated"))
    return len(done)

# Sauvegarder automatiquement le travail en cours dans autosave.json.
def save_draft(data):
    _write(AUTOSAVE, data)

# Récupérer le dernier brouillon sauvegardé pour reprendre le travail.
def load_draft():
    try:
        return json.loads(AUTOSAVE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None

# Supprimer le brouillon sauvegardé lorsqu'il n'est plus nécessaire.
def clear_draft():
    AUTOSAVE.unlink(missing_ok=True)
