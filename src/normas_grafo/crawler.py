import json
import logging
import time
from collections import deque
from collections.abc import Callable
from pathlib import Path

from normas_grafo.parser import parse_rule

log = logging.getLogger(__name__)


def crawl(
    start_id: int,
    max_depth: int,
    out_dir: Path,
    fetch: Callable[[int], str],
    delay: float = 2.0,
) -> int:
    """Recorre las relaciones con BFS desde start_id. Devuelve cuántas normas bajó."""
    out_dir.mkdir(parents=True, exist_ok=True)
    queue = deque([(start_id, 0)])
    seen = {start_id}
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
                other_id = rel["other_id"]
                if other_id not in seen:
                    seen.add(other_id)
                    queue.append((other_id, depth + 1))

    return downloaded
