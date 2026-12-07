import argparse
import json
from pathlib import Path

from normas_grafo.fetch import fetch_rule
from normas_grafo.parser import parse_rule

OUTPUT_DIR = Path("data/raw")


def main() -> None:
    parser = argparse.ArgumentParser(description="Baja una norma de SINDMA y la guarda como JSON.")
    parser.add_argument("rule_id", type=int, help="ID interno de la norma")
    args = parser.parse_args()

    html = fetch_rule(args.rule_id)
    rule = {"id": args.rule_id, **parse_rule(html)}

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    destino = OUTPUT_DIR / f"{args.rule_id}.json"
    destino.write_text(json.dumps(rule, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"{rule['title']}: {len(rule['relations'])} relaciones --> {destino}")


if __name__ == "__main__":
    main()
