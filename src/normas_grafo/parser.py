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


def _parse_section(soup, title_text: str, direction: str) -> list[dict]:
    section_title = soup.find("h5", string=lambda s: s and title_text in s)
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
                "type": row.find("span").get_text(strip=True),
                "other": link.get_text(strip=True),
                "other_id": int(link["href"].rsplit("/", 1)[1]),
            }
        )
    return relations


def _parse_relations(soup) -> list[dict]:
    return _parse_section(soup, "Normas modificadas", "outgoing") + _parse_section(
        soup, "Normas que modifican", "incoming"
    )
