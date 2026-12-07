import requests

URL_FICHA = "https://normas.gba.gob.ar/ar-b/x/0/0/{id}"

def bajar_ficha(id_norma: int) -> str:
    """Baja el HTML de la ficha de una norma de SINDMA."""
    url = URL_FICHA.format(id=id_norma)
    respuesta = requests.get(url, timeout=30)
    respuesta.raise_for_status()
    return respuesta.text