TYPE_CATEGORIES = {
    "Complementa a": "complementa",
    "Complementada por": "complementa",
    "Modifica a": "modifica",
    "Modificada por": "modifica",
    "Deroga a": "deroga",
    "Derogada por": "deroga",  # "Derogada por": supuesto, sin verificar
    "Relacionada con": "relacionada",
}


def build_tables(rules: list[dict]) -> tuple[list[dict], list[dict]]:
    """Convierte las fichas parseadas en (nodos, aristas) sin duplicados."""
    nodes = {}
    edges = {}

    for rule in rules:
        nodes[rule["id"]] = {"id": rule["id"], "title": rule["title"], "downloaded": True}

        for rel in rule["relations"]:
            other_id = rel["other_id"]
            nodes.setdefault(other_id, {"id": other_id, "title": rel["other"], "downloaded": False})

            if rel["direction"] == "related":
                # sin sentido: orden fijo para que las dos fichas den la misma arista
                source, target = sorted((rule["id"], other_id))
            elif rel["direction"] == "outgoing":
                source, target = rule["id"], other_id
            else:
                source, target = other_id, rule["id"]

            category = TYPE_CATEGORIES.get(rel["type"], "otro")
            key = (source, target, category)
            edges.setdefault(
                key,
                {"source": source, "target": target, "category": category, "raw_type": rel["type"]},
            )

    return list(nodes.values()), list(edges.values())
