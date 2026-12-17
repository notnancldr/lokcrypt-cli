import csv
from datetime import datetime
from pathlib import Path

from modules.backend.histori import FILE_HISTORI


def baca_histori() -> list[dict[str, str]]:
    path = Path(FILE_HISTORI)
    if not path.is_file():
        return []

    with path.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def _bubble_sort(data, key_func, reverse=False):
    hasil = list(data)
    n = len(hasil)

    for i in range(n - 1):
        ada_tukar = False
        for j in range(n - 1 - i):
            nilai_kiri = key_func(hasil[j])
            nilai_kanan = key_func(hasil[j + 1])
            harus_tukar = (
                nilai_kiri < nilai_kanan if reverse else nilai_kiri > nilai_kanan
            )
            if harus_tukar:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                ada_tukar = True
        if not ada_tukar:
            break

    return hasil


def _arah_terbalik(order: str) -> bool:
    arah = order.strip().lower()
    if arah not in ("asc", "desc"):
        raise ValueError("Urutan harus 'asc' atau 'desc'.")
    return arah == "desc"


def sort_by_date(data, order="asc", key="tanggal"):
    reverse = _arah_terbalik(order)

    def tanggal(record):
        try:
            return datetime.fromisoformat(record[key])
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError(
                f"Nilai tanggal pada field '{key}' tidak valid: {record.get(key)!r}."
            ) from error

    return _bubble_sort(data, key_func=tanggal, reverse=reverse)


def sort_by_file_type(data, order="asc", key="tipe"):
    reverse = _arah_terbalik(order)

    def tipe_file(record):
        tipe = record.get(key, "").strip()
        if tipe:
            return tipe.casefold()
        return Path(record.get("file", "")).suffix.lstrip(".").casefold()

    return _bubble_sort(data, key_func=tipe_file, reverse=reverse)


def sort_by_process(data, order="asc", key="proses"):
    reverse = _arah_terbalik(order)

    def proses(record):
        nilai = record.get(key, "").strip()
        if not nilai:
            raise ValueError(f"Nilai proses pada field '{key}' tidak boleh kosong.")
        return nilai.casefold()

    return _bubble_sort(data, key_func=proses, reverse=reverse)
