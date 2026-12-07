import argparse
import json
from pathlib import Path

from normas_grafo.descarga import bajar_ficha
from normas_grafo.parser import parsear_ficha

CARPETA_SALIDA = Path("data/raw")


def main() -> None:
    parser = argparse.ArgumentParser(description="Baja una norma de SINDMA y la guarda como JSON.")
    parser.add_argument("id_norma", type=int, help="ID interno de la norma")
    args = parser.parse_args()

    html = bajar_ficha(args.id_norma)
    ficha = {"id": args.id_norma, **parsear_ficha(html)}

    CARPETA_SALIDA.mkdir(parents=True, exist_ok=True)
    destino = CARPETA_SALIDA / f"{args.id_norma}.json"
    destino.write_text(json.dumps(ficha, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"{ficha['titulo']}: {len(ficha['relaciones'])} relaciones --> {destino}")


if __name__ == "__main__":
    main()