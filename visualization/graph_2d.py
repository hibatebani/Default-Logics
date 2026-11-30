def preview(items, k=3):
    items = list(items)
    txt = "\n".join(f"- `{x}`" for x in items[:k])
    return txt + (f"\n- … (+{len(items) - k})" if len(items) > k else "") if items else "_vide_"
