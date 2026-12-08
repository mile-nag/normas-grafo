from bs4 import BeautifulSoup


def parse_rule(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")
    return {
        "title": soup.select_one("#rule-name").get_text(strip=True),
        "fields": _parse_fields(soup),
        "relations": _parse_relations(soup),
    }


def _parse_fields(soup) -> dict:
    names = soup.select("span.field-name")
    values = soup.select("span.field-info")
    return {
        n.get_text(strip=True).rstrip(":"): (v.get_text(strip=True) or None)
        for n, v in zip(names, values)
    }


def _parse_section(
    soup, title_text: str, direction: str, rel_type: str | None = None, prefix: bool = False
) -> list[dict]:
    """Lee las filas de la tabla que sigue al encabezado de una sección de relaciones.

    Si rel_type viene, se usa como tipo de todas las filas (la tabla no tiene columna
    de tipo). Con prefix=True, el encabezado tiene que empezar con title_text.
    """

    def matches(text):
        if not text:
            return False
        return text.startswith(title_text) if prefix else title_text in text

    section_title = soup.find("h5", string=matches)
    if section_title is None:
        return []

    table = section_title.find_next_sibling()
    if table is None or table.name != "table":
        return []  # "No tiene": la sección no tiene tabla

    relations = []
    for row in table.select("tr")[1:]:
        link = row.find("a", class_="related-rule-link")
        if link is None:
            continue
        relations.append(
            {
                "direction": direction,
                "type": rel_type or row.find("span").get_text(strip=True),
                "other": link.get_text(strip=True),
                "other_id": int(link["href"].rsplit("/", 1)[1]),
            }
        )
    return relations


def _parse_relations(soup) -> list[dict]:
    return (
        _parse_section(soup, "Normas modificadas", "outgoing")
        + _parse_section(soup, "Normas que modifican", "incoming")
        + _parse_section(
            soup, "Normas relacionadas con", "related", rel_type="Relacionada con", prefix=True
        )
    )
