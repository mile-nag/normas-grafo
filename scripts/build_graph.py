import csv
import json
from pathlib import Path

import networkx as nx
from pyvis.network import Network

from normas_grafo.graph import build_tables

RAW_DIR = Path("data/raw")
OUT_DIR = Path("data/graph")
COLORS = {"deroga": "#d62728", "modifica": "#ff7f0e", "complementa": "#1f77b4", "otro": "#7f7f7f"}


def write_csv(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    rules = [json.loads(p.read_text(encoding="utf-8")) for p in RAW_DIR.glob("*.json")]
    nodes, edges = build_tables(rules)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    write_csv(OUT_DIR / "nodes.csv", nodes)
    write_csv(OUT_DIR / "edges.csv", edges)

    g = nx.DiGraph()
    for n in nodes:
        g.add_node(
            n["id"],
            label=n["title"],
            title=f"ID {n['id']}",
            color="#2ca02c" if n["downloaded"] else "#cccccc",
        )
    for e in edges:
        g.add_edge(e["source"], e["target"], title=e["raw_type"], color=COLORS[e["category"]])

    print(f"{g.number_of_nodes()} nodos, {g.number_of_edges()} aristas")

    net = Network(directed=True, height="800px", width="100%")
    net.from_nx(g)
    net.write_html(str(OUT_DIR / "grafo.html"))


if __name__ == "__main__":
    main()
