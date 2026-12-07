from pathlib import Path

import pytest

from normas_grafo.parser import parsear_ficha

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def ficha_1434():
    html = (FIXTURES / "decreto_1434_2024.html").read_text(encoding="utf-8")
    return parsear_ficha(html)


def test_titulo(ficha_1434):
    assert ficha_1434["titulo"] == "Decreto 1434/2024"


def test_campos(ficha_1434):
    assert ficha_1434["campos"] == {
        "Fecha de promulgación": "06/08/2024",
        "Fecha de publicación": None,
        "Número de Boletín Oficial": None,
        "Tipo de publicación": "Integra",
    }


def test_cantidad_de_relaciones(ficha_1434):
    assert len(ficha_1434["relaciones"]) == 5


def test_primera_relacion(ficha_1434):
    assert ficha_1434["relaciones"][0] == {
        "tipo": "Complementa a",
        "destino": "Decreto 22/2020",
        "destino_id": 210132,
    }


def test_ids_de_destino(ficha_1434):
    ids = [r["destino_id"] for r in ficha_1434["relaciones"]]
    assert ids == [210132, 264322, 416909, 48284, 40975]