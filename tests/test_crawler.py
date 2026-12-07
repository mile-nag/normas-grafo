from pathlib import Path

from normas_grafo.crawler import crawl

FIXTURES = Path(__file__).parent / "fixtures"
HTML_22 = (FIXTURES / "decreto_22_2020.html").read_text(encoding="utf-8")


def make_fake_fetch(calls: list):
    def fake_fetch(rule_id: int) -> str:
        calls.append(rule_id)
        if rule_id == 210132:
            return HTML_22
        return f'<h1 id="rule-name">Norma {rule_id}</h1>'

    return fake_fetch


def test_depth_0_only_downloads_start(tmp_path):
    calls = []
    assert crawl(210132, 0, tmp_path, make_fake_fetch(calls), delay=0) == 1
    assert calls == [210132]


def test_depth_1_downloads_neighbours_once(tmp_path):
    calls = []
    assert crawl(210132, 1, tmp_path, make_fake_fetch(calls), delay=0) == 8
    assert calls[0] == 210132
    assert len(calls) == len(set(calls))


def test_resumes_without_downloading_again(tmp_path):
    crawl(210132, 1, tmp_path, make_fake_fetch([]), delay=0)
    calls = []
    assert crawl(210132, 1, tmp_path, make_fake_fetch(calls), delay=0) == 0
    assert calls == []
