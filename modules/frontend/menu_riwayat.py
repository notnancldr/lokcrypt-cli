from datetime import datetime

from modules.backend.sorting import (
    baca_histori,
    sort_by_date,
    sort_by_file_type,
    sort_by_process,
)
from modules.backend.search_logic import search_by_name

KOLOM = [
    ("No", 4),
    ("Tanggal", 20),
    ("Tipe", 10),
    ("Proses", 12),
    ("File", 30),
]


def _format_tanggal(nilai: str) -> str:
    try:
        return datetime.fromisoformat(nilai).strftime("%d-%m-%Y %H:%M:%S")
    except ValueError:
        return nilai


def _potong(teks: str, lebar: int) -> str:
    return teks if len(teks) <= lebar else teks[: lebar - 1] + "…"


def tampilkan_tabel(data: list[dict]) -> None:
    garis = "+" + "+".join("-" * (lebar + 2) for _, lebar in KOLOM) + "+"
    header = "|" + "|".join(f" {nama.ljust(lebar)} " for nama, lebar in KOLOM) + "|"

    print(garis)
    print(header)
    print(garis)

    if not data:
        total = sum(lebar + 3 for _, lebar in KOLOM) - 1
        print("|" + "Belum ada histori.".center(total) + "|")
    else:
        for no, r in enumerate(data, start=1):
            baris = [
                str(no),
                _format_tanggal(r.get("tanggal", "")),
                r.get("tipe", ""),
                r.get("proses", ""),
                r.get("file", "") or "-",
            ]
            sel = [
                f" {_potong(isi, lebar).ljust(lebar)} "
                for isi, (_, lebar) in zip(baris, KOLOM)
            ]
            print("|" + "|".join(sel) + "|")

    print(garis)
    print(f"Total: {len(data)} catatan")


def menu_riwayat() -> None:
    urutan = "Terbaru"
    filter_nama: str | None = None
    while True:
        data = baca_histori()

        if urutan == "Terbaru":
            data = sort_by_date(data, "desc")
        elif urutan == "Terlama":
            data = sort_by_date(data, "asc")
        elif urutan == "Tipe A-Z":
            data = sort_by_file_type(data, "asc")
        elif urutan == "Tipe Z-A":
            data = sort_by_file_type(data, "desc")
        elif urutan == "Proses A-Z":
            data = sort_by_process(data, "asc")
        elif urutan == "Proses Z-A":
            data = sort_by_process(data, "desc")

        if filter_nama is not None:
            data = search_by_name(data, filter_nama)
            print(f"\n=== HISTORI (urutan: {urutan}, nama: {filter_nama}) ===")
        else:
            print(f"\n=== HISTORI (urutan: {urutan}) ===")
        tampilkan_tabel(data)

        print("\nUrutkan berdasarkan:")
        print("1. Tanggal terbaru")
        print("2. Tanggal terlama")
        print("3. Tipe A-Z")
        print("4. Tipe Z-A")
        print("5. Proses A-Z")
        print("6. Proses Z-A")
        print("7. Cari berdasarkan nama file")
        print("0. Kembali")

        pilihan = input("Pilih: ").strip()
        if pilihan == "1":
            urutan = "Terbaru"
        elif pilihan == "2":
            urutan = "Terlama"
        elif pilihan == "3":
            urutan = "Tipe A-Z"
        elif pilihan == "4":
            urutan = "Tipe Z-A"
        elif pilihan == "5":
            urutan = "Proses A-Z"
        elif pilihan == "6":
            urutan = "Proses Z-A"
        elif pilihan == "7":
            nama = input(
                "Nama file yang dicari (kosong untuk hapus pencarian): "
            ).strip()
            filter_nama = nama or None
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak valid.")