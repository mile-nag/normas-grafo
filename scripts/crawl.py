import argparse
import logging
from pathlib import Path

from normas_grafo.crawler import crawl
from normas_grafo.fetch import fetch_rule

log = logging.getLogger(__name__)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Lee los argumentos: uno o más IDs de inicio, --depth y --delay."""
    parser = argparse.ArgumentParser(description="Recorre relaciones de SINDMA con BFS.")
    parser.add_argument("start_ids", type=int, nargs="+", metavar="start_id")
    parser.add_argument("--depth", type=int, default=1)
    parser.add_argument("--delay", type=float, default=2.0)
    return parser.parse_args(argv)


def main() -> None:
    args = parse_args()

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    n = crawl(args.start_ids, args.depth, Path("data/raw"), fetch_rule, args.delay)
    log.info("Listo: %d normas nuevas", n)


if __name__ == "__main__":
    main()
