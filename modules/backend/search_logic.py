def linear_search(
    data: list[dict[str, str]], keyword: str, field: str
) -> list[dict[str, str]]:
    """Return records whose selected field contains the keyword."""
    keyword = keyword.strip().casefold()
    if not keyword:
        return []

    hasil = []
    for record in data:
        if keyword in (record.get(field) or "").casefold():
            hasil.append(record)
    return hasil


def search_by_name(
    data: list[dict[str, str]], nama: str
) -> list[dict[str, str]]:
    return linear_search(data, nama, "file")