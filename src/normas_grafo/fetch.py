import requests

RULE_URL = "https://normas.gba.gob.ar/ar-b/x/0/0/{id}"


def fetch_rule(rule_id: int) -> str:
    """Baja el HTML de la ficha de una norma de SINDMA."""
    url = RULE_URL.format(id=rule_id)
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.text
