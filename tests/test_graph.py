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
