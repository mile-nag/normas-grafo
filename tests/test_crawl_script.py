import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "scripts" / "crawl.py"


@pytest.fixture
def crawl_script():
    spec = importlib.util.spec_from_file_location("crawl_script", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_parse_args_accepts_several_ids(crawl_script):
    args = crawl_script.parse_args(["210132", "216040", "--depth", "1"])
    assert args.start_ids == [210132, 216040]
    assert args.depth == 1


def test_parse_args_accepts_a_single_id(crawl_script):
    assert crawl_script.parse_args(["210132"]).start_ids == [210132]


def test_parse_args_requires_at_least_one_id(crawl_script):
    with pytest.raises(SystemExit):
        crawl_script.parse_args([])
