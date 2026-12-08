import json
from pathlib import Path

from normas_grafo.crawler import crawl

FIXTURES = Path(__file__).parent / "fixtures"
HTML_22 = (FIXTURES / "decreto_22_2020.html").read_text(encoding="utf-8")
HTML_1434 = (FIXTURES / "decreto_1434_2024.html").read_text(encoding="utf-8")
ID_22 = 210132
ID_1434 = 450460


def make_fake_fetch(calls: list):
    def fake_fetch(rule_id: int) -> str:
        calls.append(rule_id)
        if rule_id == ID_22:
            return HTML_22
        if rule_id == ID_1434:
            return HTML_1434
        return f'<h1 id="rule-name">Norma {rule_id}</h1>'

    return fake_fetch


def test_depth_0_only_downloads_start(tmp_path):
    calls = []
    assert crawl([ID_22], 0, tmp_path, make_fake_fetch(calls), delay=0) == 1
    assert calls == [ID_22]


def test_depth_1_downloads_neighbours_once(tmp_path):
    calls = []
    assert crawl([ID_22], 1, tmp_path, make_fake_fetch(calls), delay=0) == 8
    assert calls[0] == ID_22
    assert len(calls) == len(set(calls))


def test_resumes_without_downloading_again(tmp_path):
    crawl([ID_22], 1, tmp_path, make_fake_fetch([]), delay=0)
    calls = []
    assert crawl([ID_22], 1, tmp_path, make_fake_fetch(calls), delay=0) == 0
    assert calls == []


def test_two_seeds_download_each_rule_once(tmp_path):
    calls = []
    assert crawl([ID_22, ID_1434], 1, tmp_path, make_fake_fetch(calls), delay=0) == 9
    assert calls[:2] == [ID_22, ID_1434]
    assert len(calls) == len(set(calls))
    assert set(calls) == {
        210132,
        450460,
        172212,
        48284,
        264322,
        397997,
        416909,
        496079,
        40975,
    }


def test_all_seeds_start_at_depth_0(tmp_path):
    calls = []
    assert crawl([ID_22, ID_1434], 0, tmp_path, make_fake_fetch(calls), delay=0) == 2
    assert calls == [ID_22, ID_1434]


def test_duplicate_seed_is_fetched_once(tmp_path):
    calls = []
    assert crawl([ID_22, ID_22], 0, tmp_path, make_fake_fetch(calls), delay=0) == 1
    assert calls == [ID_22]


def test_does_not_follow_related(tmp_path):
    seed = {
        "id": 9558,
        "title": "Ley 5694",
        "fields": {},
        "relations": [
            {
                "direction": "related",
                "type": "Relacionada con",
                "other": "Ley 5324",
                "other_id": 9863,
            },
            {"direction": "outgoing", "type": "Modifica a", "other": "Norma X", "other_id": 1},
        ],
    }
    (tmp_path / "9558.json").write_text(json.dumps(seed), encoding="utf-8")
    calls = []
    assert crawl([9558], 1, tmp_path, make_fake_fetch(calls), delay=0) == 1
    assert calls == [1]
