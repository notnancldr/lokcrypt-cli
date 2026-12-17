from modules.frontend.tampilan import menu_header, GARIS
from modules.frontend.menu_password import menu_password
from modules.frontend.menu_kesalahan import menu_kesalahan
from modules.backend.encryption_helper import encrypt_text_with_salt, decrypt_text_with_salt

def minta_teks() -> str:
    while True:
        teks = input('Masukkan teks: ')
        if teks.strip() == '':
            print('Teks tidak boleh kosong!')
        else:
            return teks


def menu_proses_teks() -> None:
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

        teks = minta_teks()

        password = menu_password()

        if pilihan == '1':
            hasil = encrypt_text_with_salt(teks, password)
        else:
            hasil = decrypt_text_with_salt(teks, password)

        if hasil is not None:
            print(GARIS)
            print('Hasil:', hasil)
            print(GARIS)
            input('Tekan Enter untuk kembali...')
            continue

        menu_hasil_teks(hasil, "enkripsi" if pilihan == "1" else "dekripsi")
        input('Tekan Enter untuk kembali...')
