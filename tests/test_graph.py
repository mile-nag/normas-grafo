from normas_grafo.graph import build_tables

RULE_A = {
    "id": 1,
    "title": "A",
    "relations": [{"direction": "outgoing", "type": "Complementa a", "other": "B", "other_id": 2}],
}
RULE_B = {
    "id": 2,
    "title": "B",
    "relations": [
        {"direction": "incoming", "type": "Complementada por", "other": "A", "other_id": 1}
    ],
}


def test_same_relation_from_both_sides_is_one_edge():
    _, edges = build_tables([RULE_A, RULE_B])
    assert len(edges) == 1
    assert (edges[0]["source"], edges[0]["target"], edges[0]["category"]) == (1, 2, "complementa")


def test_mentioned_but_not_downloaded_node():
    nodes, _ = build_tables([RULE_A])
    assert {"id": 2, "title": "B", "downloaded": False} in nodes


RULE_5694 = {
    "id": 9558,
    "title": "Ley 5694",
    "relations": [
        {"direction": "related", "type": "Relacionada con", "other": "Ley 5324", "other_id": 9863}
    ],
}
RULE_5324 = {
    "id": 9863,
    "title": "Ley 5324",
    "relations": [
        {"direction": "related", "type": "Relacionada con", "other": "Ley 5694", "other_id": 9558}
    ],
}


def test_related_from_both_sides_is_one_edge():
    _, edges = build_tables([RULE_5694, RULE_5324])
    assert len(edges) == 1
    assert (edges[0]["source"], edges[0]["target"], edges[0]["category"]) == (
        9558,
        9863,
        "relacionada",
    )


def test_related_edge_does_not_depend_on_load_order():
    assert build_tables([RULE_5694, RULE_5324])[1] == build_tables([RULE_5324, RULE_5694])[1]
