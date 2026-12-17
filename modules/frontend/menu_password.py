import time
import msvcrt

biru = "\033[94m"
reset = "\033[0m"


def input_bintang(tulisan):
    print(tulisan, end="", flush=True)
    password = ""
    while True:
        huruf = msvcrt.getwch()        
        if huruf == "\r":              
            print()
            return password
        elif huruf == "\b":            
            if password != "":
                password = password[:-1]
                print("\b \b", end="", flush=True)
        else:
            password += huruf
            print("*", end="", flush=True)


def password_kuat(password):
    ada_besar = any(c.isupper() for c in password)
    ada_angka = any(c.isdigit() for c in password)
    return len(password) >= 8 and ada_besar and ada_angka


def buat_password_baru():
    while True:
        password = input_bintang("Buat Password     : ")
        if not password_kuat(password):
            print("Minimal 8 karakter, ada huruf besar dan angka.")
            continue                   

        ulang = input_bintang("Ulangi Password   : ")
        if ulang != password:
            print("Password tidak sama, coba lagi.")
            continue

        return password


def menu_password(buat_baru=False) -> str:
    print("=============================")
    print("\tMENU PASSWORD")
    print("=============================")

    if buat_baru:
        password = buat_password_baru()
    else:
        password = input_bintang("Masukkan Password : ")

    print("=============================")
    for i in range(5):
        print(f"{biru}\r Progress:  {(i+1)*20}% {reset}", end="", flush=True)
        time.sleep(0.3)
    print("\n=============================")

    return password