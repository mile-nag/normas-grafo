import argparse
import logging
from pathlib import Path

from normas_grafo.crawler import crawl
from normas_grafo.fetch import fetch_rule

log = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(description="Recorre relaciones de SINDMA con BFS.")
    parser.add_argument("start_id", type=int)
    parser.add_argument("--depth", type=int, default=1)
    parser.add_argument("--delay", type=float, default=2.0)
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    n = crawl([args.start_id], args.depth, Path("data/raw"), fetch_rule, args.delay)
    log.info("Listo: %d normas nuevas", n)


if __name__ == "__main__":
    main()
