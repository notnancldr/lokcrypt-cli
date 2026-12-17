from modules.frontend.menu_utama import menu_utama
from modules.frontend.menu_kesalahan import menu_kesalahan

if __name__ == "__main__":
    try:
        menu_utama()
    except Exception as e:
        menu_kesalahan(str(e))
