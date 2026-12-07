from pathlib import Path

import pytest

from normas_grafo.parser import parse_rule

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def rule_1434():
    html = (FIXTURES / "decreto_1434_2024.html").read_text(encoding="utf-8")
    return parse_rule(html)


@pytest.fixture
def rule_22():
    html = (FIXTURES / "decreto_22_2020.html").read_text(encoding="utf-8")
    return parse_rule(html)


def test_title(rule_1434):
    assert rule_1434["title"] == "Decreto 1434/2024"


def test_fields(rule_1434):
    assert rule_1434["fields"] == {
        "Fecha de promulgación": "06/08/2024",
        "Fecha de publicación": None,
        "Número de Boletín Oficial": None,
        "Tipo de publicación": "Integra",
    }


def test_relation_count(rule_1434):
    assert len(rule_1434["relations"]) == 5


def test_first_relation(rule_1434):
    assert rule_1434["relations"][0] == {
        "type": "Complementa a",
        "other": "Decreto 22/2020",
        "other_id": 210132,
        "direction": "outgoing",
    }


def test_target_ids(rule_1434):
    ids = [r["other_id"] for r in rule_1434["relations"]]
    assert ids == [210132, 264322, 416909, 48284, 40975]


def test_outgoing_22(rule_22):
    out = [(r["type"], r["other_id"]) for r in rule_22["relations"] if r["direction"] == "outgoing"]
    assert out == [("Complementa a", 172212), ("Complementa a", 48284)]


def test_incoming_22(rule_22):
    inc = [(r["type"], r["other_id"]) for r in rule_22["relations"] if r["direction"] == "incoming"]
    assert inc == [
        ("Modificada por", 264322),
        ("Complementada por", 397997),
        ("Modificada por", 416909),
        ("Complementada por", 450460),
        ("Complementada por", 496079),
    ]


def test_1434_has_no_incoming(rule_1434):
    assert not any(r["direction"] == "incoming" for r in rule_1434["relations"])


@pytest.fixture
def rule_703():
    html = (FIXTURES / "decreto_703_2020.html").read_text(encoding="utf-8")
    return parse_rule(html)


def test_703_derogates_2704(rule_703):
    assert {
        "direction": "outgoing",
        "type": "Deroga a",
        "other": "Decreto 2704/2005",
        "other_id": 44408,
    } in rule_703["relations"]
