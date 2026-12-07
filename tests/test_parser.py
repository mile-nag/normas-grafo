from pathlib import Path

import pytest

from normas_grafo.parser import parse_rule

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def rule_1434():
    html = (FIXTURES / "decreto_1434_2024.html").read_text(encoding="utf-8")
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
        "target": "Decreto 22/2020",
        "target_id": 210132,
    }


def test_target_ids(rule_1434):
    ids = [r["target_id"] for r in rule_1434["relations"]]
    assert ids == [210132, 264322, 416909, 48284, 40975]