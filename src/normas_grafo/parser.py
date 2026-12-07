from bs4 import BeautifulSoup


def parsear_ficha(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")
    return {
        "titulo": soup.select_one("#rule-name").get_text(strip=True),
        "campos": _parsear_campos(soup),
        "relaciones": _parsear_relaciones(soup),
    }


def _parsear_campos(soup) -> dict:
    nombres = soup.select("span.field-name")
    valores = soup.select("span.field-info")

    campos = {}
    for n, v in zip(nombres, valores):
        clave = n.get_text(strip=True).rstrip(":")
        valor = v.get_text(strip=True) or None
        campos[clave] = valor
    return campos


def _parsear_relaciones(soup) -> list[dict]:
    titulo_seccion = soup.find(
        "h5", string=lambda s: s and "Normas modificadas" in s
    )
    if titulo_seccion is None:
        return []

    tabla = titulo_seccion.find_next("table")
    if tabla is None:
        return []

    relaciones = []
    for fila in tabla.select("tr")[1:]:  # [1:] saltea el header
        link = fila.find("a", class_="related-rule-link")
        if link is None:
            continue
        tipo = fila.find("span").get_text(strip=True)
        href = link["href"]
        relaciones.append({
            "tipo": tipo,
            "destino": link.get_text(strip=True),
            "destino_id": int(href.rsplit("/", 1)[1]),
        })
    return relaciones