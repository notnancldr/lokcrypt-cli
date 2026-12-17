from modules.frontend.tampilan import menu_header, GARIS
from modules.frontend.menu_password import menu_password
from modules.backend.encryption_helper import encrypt_binary_with_salt, decrypt_binary_with_salt

def request_path() -> str:
    while True:
        teks = input('Masukkan teks: ')
        if teks.strip() == '':
            print('Teks tidak boleh kosong!')
        else:
            return teks


def menu_proses_file() -> None:
    while True:
        menu_header()
        print('Pilih metode yang akan dipakai:')
        print('1. Enkripsi')
        print('2. Dekripsi')
        print('0. Kembali')
        print(GARIS)
        pilihan = input('Pilih menu (0-2): ').strip()

        if pilihan not in ['0', '1', '2']:
            print('Pilihan tidak valid, coba lagi.\n')
            continue

        if pilihan == '0':
            break

        path = request_path()

        password = menu_password()

        if pilihan == '1':
            # TODO: ganti dengan encrypt(...) dari teman
            hasil = encrypt_binary_with_salt(path, password)
        else:
            # TODO: ganti dengan decrypt(...) dari teman
            hasil = decrypt_binary_with_salt(path, password)

        # TODO: ganti dengan menu_hasil_teks(hasil) dari teman
        print(GARIS)
        print('Hasil:', hasil)
        print(GARIS)

        if pilihan == '2':
            menu_hasil_file(path_hasil, "enkripsi" if pilihan == "1" else "dekripsi")

        input('Tekan Enter untuk kembali...')