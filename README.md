# normas-grafo

Mapa de cómo se relacionan las normas de la Provincia de Buenos Aires: qué decreto modifica, complementa o deroga a cuál.

> Proyecto personal en desarrollo. No es una herramienta oficial. La fuente de verdad sigue siendo [SINDMA](https://normas.gba.gob.ar).

## ¿Por qué?
Para saber si una norma sigue vigente, o cómo llegó a ser lo que es, hay que seguir a mano una cadena de modificaciones, complementos y derogaciones. SINDMA tiene esas relaciones cargadas en cada ficha, pero dispersas. Este proyecto las junta en un grafo que se puede recorrer y dibujar.

## Qué hace hoy
- **Parser:** lee la ficha de una norma en SINDMA y extrae título, fechas y relaciones en los dos sentidos (las que salen y las que entran), además de las normas relacionadas, que no tienen sentido.
- **Crawler:** recorre las relaciones en anchura (BFS) desde una o más normas de inicio, con pausa entre pedidos y retomable si se corta. No sigue las normas relacionadas, porque agrandan mucho el grafo.
- **Grafo:** arma nodos y aristas sin duplicados, normaliza los tipos (modifica, complementa, deroga, relacionada) y genera una vista HTML rápida.

![Grafo del decreto 22/2020](docs/img/grafo.png)

## Hacia dónde va
- **Este repo como fuente de datos:** un `graph.json` versionado y validado con JSON Schema, publicado automáticamente por CI.
- **Un visor aparte**, en otro repositorio, con Cytoscape.js, que consume ese JSON.
- Cruce con SAIJ para contrastar la vigencia.

## Cómo está construido: un arnés para agentes
Parte del proyecto es un experimento: que agentes de IA (Claude Code y, más adelante, modelos abiertos) tomen issues y las resuelvan bajo las mismas reglas que una persona.
- `AGENTS.md`: las reglas del repo (TDD, código en inglés, sin internet en los tests).
- `make check`: Ruff + pytest. Es la única definición de "está bien".
- pre-commit corre `make check` antes de cada commit, y GitHub Actions en cada PR.
- `main` está protegida: todo entra por PR, con CI en verde y revisión humana.

## Uso
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e . ruff pytest pre-commit
pre-commit install

python scripts/crawl.py 210132 --depth 2   # baja fichas a data/raw/
python scripts/build_graph.py              # genera data/graph/grafo.html
make check                                 # ruff + tests
```

## Datos
Solo se usan metadatos públicos (identificadores, títulos, fechas y relaciones) con link a la ficha original. No se republica el texto ni los resúmenes de las normas.

## Licencia
MIT