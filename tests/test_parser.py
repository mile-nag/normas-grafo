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


@pytest.fixture
def rule_5694():
    html = (FIXTURES / "ley_5694_1952.html").read_text(encoding="utf-8")
    return parse_rule(html)


def related_ids(rule: dict) -> list[int]:
    return [r["other_id"] for r in rule["relations"] if r["direction"] == "related"]


def test_5694_has_three_related(rule_5694):
    # Ley 5873, Decreto 1976/1953 y Ley 5324
    assert related_ids(rule_5694) == [9385, 161878, 9863]


def test_5694_related_shape(rule_5694):
    assert {
        "direction": "related",
        "type": "Relacionada con",
        "other": "Ley 5324",
        "other_id": 9863,
    } in rule_5694["relations"]


@pytest.mark.parametrize(
    "fixture", ["decreto_22_2020.html", "decreto_1434_2024.html", "decreto_703_2020.html"]
)
def test_no_related_where_there_are_none(fixture):
    rule = parse_rule((FIXTURES / fixture).read_text(encoding="utf-8"))
    assert related_ids(rule) == []


# Sección vacía copiada de decreto_1434_2024.html (solo cambia el encabezado),
# seguida de una sección con filas copiada del mismo fixture.
HTML_EMPTY_RELATED = (
    '<h1 class="card-title" id="rule-name">Decreto 1434/2024</h1>'
    '<div class="rule-section"><h5 class="section-title">Normas relacionadas con Decreto 1434/2024'
    "</h5><em>Ninguna.</em></div>"
    '<div class="rule-section"><h5 class="section-title">Normas modificadas y/o complementadas por '
    " Decreto 1434/2024</h5><table><thead><tr><th>Norma</th><th>Fecha de publicación</th>"
    "<th>Resumen</th></tr></thead><tbody><tr><td><span>Complementa a </span>"
    '<a class="related-rule-link" href="/ar-b/decreto/2020/22/210132">Decreto 22/2020</a>'
    "<span> </span></td><td>20/01/2020</td><td>Aprueba, a partir del día 11 de diciembre de 2019,"
    " la Estructura Orgánico Funcional del Ministerio de Hacienda y Finanzas. Ratifica la"
    " Estructura Orgánico Funcional del Tribunal Fiscal de Apelación, Aprobada por Dec. 2916/04 y"
    " modificatorios. Deroga el Decreto 171/2018 (Suprime Unidades Organizativas-Limita y"
    " Ratifica Designaciones-Vigencia).</td></tr></tbody></table></div>"
)


def test_empty_related_section_adds_nothing():
    rule = parse_rule(HTML_EMPTY_RELATED)
    assert related_ids(rule) == []
    assert [(r["direction"], r["other_id"]) for r in rule["relations"]] == [("outgoing", 210132)]
