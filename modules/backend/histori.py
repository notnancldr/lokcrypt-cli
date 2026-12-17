from pathlib import Path
import datetime

FILE_HISTORI = "histori.csv"

def inisialisasi_histori():
    f = open(FILE_HISTORI, "w")
    f.write("tanggal,tipe,proses,file\n")

def simpan_histori(tipe: str, proses: str, nama_file: str | None):
    tanggal = datetime.datetime.now().isoformat()
    path = Path(FILE_HISTORI)
    if not path.is_file():
        inisialisasi_histori()

    with open(path, "a") as f:
        nama_file_sanitized = nama_file if nama_file is not None else ""
        f.write(f"{tanggal},{tipe},{proses},{nama_file_sanitized}\n")
    
    