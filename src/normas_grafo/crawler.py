import json
import logging
import time
from collections import deque
from collections.abc import Callable
from pathlib import Path

from normas_grafo.parser import parse_rule

log = logging.getLogger(__name__)


def crawl(
    start_ids: list[int],
    max_depth: int,
    out_dir: Path,
    fetch: Callable[[int], str],
    delay: float = 2.0,
) -> int:
    """Recorre las relaciones con BFS desde varias semillas. Devuelve cuántas normas bajó.

    Todas las semillas arrancan con distancia 0. Cada norma se baja una sola vez,
    aunque se pueda alcanzar desde más de una semilla.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    seeds = list(dict.fromkeys(start_ids))
    queue = deque((seed, 0) for seed in seeds)
    seen = set(seeds)
    downloaded = 0

    while queue:
        rule_id, depth = queue.popleft()
        path = out_dir / f"{rule_id}.json"

        if path.exists():
            rule = json.loads(path.read_text(encoding="utf-8"))
        else:
            try:
                rule = {"id": rule_id, **parse_rule(fetch(rule_id))}
            except Exception:
                log.exception("Falló la norma %s; sigo con la próxima", rule_id)
                rule = None
            finally:
                time.sleep(delay)
            if rule is None:
                continue
            path.write_text(json.dumps(rule, ensure_ascii=False, indent=2), encoding="utf-8")
            downloaded += 1
            log.info("[salto %d] %s (%s)", depth, rule["title"], rule_id)

        if depth < max_depth:
            for rel in rule["relations"]:
                if rel["direction"] == "related":
                    continue  # las "relacionadas" agrandan mucho el grafo: no se siguen
                other_id = rel["other_id"]
                if other_id not in seen:
                    seen.add(other_id)
                    queue.append((other_id, depth + 1))

    return downloaded
