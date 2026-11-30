from storage import file_manager

"""Recherche dans les théories sauvegardées."""


def search(theories, query):
    q = query.strip().lower().replace(" ", "")
    if not q:
        return theories
    out = []
    for t in theories:
        parts = [str(t["id"]), f"#{t['id']}"] + t["W"] + [f"{d['pre']}:{','.join(d['just'])}/{d['cons']}" for d in t["D"]]
        for e in t.get("extensions", []):
            parts += e["formulas"]
        hay = " ".join(p.lower().replace(" ", "") for p in parts)
        if q == str(t["id"]) or q in hay:
            out.append(t)
    return out


def all_theories():
    return file_manager.list_theories()

 
 