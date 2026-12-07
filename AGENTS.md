# AGENTS.md

## Proyecto
Grafo de relaciones entre normas de la Provincia de Buenos Aires, a partir de las fichas de SINDMA (normas.gba.gob.ar).

## Estructura
- `src/normas_grafo/`: parser.py (HTML -> dict), fetch.py (descarga), crawler.py (BFS), graph.py (nodos y aristas)
- `scripts/`: puntos de entrada por línea de comandos
- `tests/`: pytest; `tests/fixtures/` tiene HTML reales de SINDMA
- `data/`: salida local, no se commitea

## Comandos
- Instalar: `pip install -e .`
- Tests: `pytest`
- Verificar todo: `make check` (tiene que dar verde antes de cada commit; pre-commit lo corre solo)
- Formatear: `make format`
- No saltees el hook con `git commit --no-verify`.

## Reglas
- Código (funciones, variables, claves JSON) en inglés. README, docstrings y commits en castellano.
- Los valores que vienen de SINDMA ("Complementa a", nombres de campos) se guardan tal cual, sin traducir.
- TDD: primero el test en rojo y después el código. Todo cambio de comportamiento lleva su test.
- Los tests no usan internet: usan fixtures o un `fetch` falso inyectado.
- Cualquier acceso a SINDMA respeta una pausa entre pedidos (por defecto, 2 segundos).
- Un commit por idea, con Conventional Commits (`feat:`, `fix:`, `test:`, `refactor:`, `docs:`).
- No sumes dependencias sin justificarlo en el PR.
- No commitees nada de `data/` ni resúmenes de normas, porque pueden contener nombres de personas.
- Si un requisito no está claro, preguntá en lugar de suponer.