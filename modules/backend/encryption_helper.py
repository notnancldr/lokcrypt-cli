from modules.backend.encryption_logic import encrypt_text, decrypt_text, encrypt, decrypt
from modules.backend.key import derive_key
import base64

def append_salt(data: bytes, salt: bytes) -> bytes:
    """
    Nambahin *garam* ke awal data.

    Args:
        data (`bytes`): Data mentah.
        salt (`bytes`): *Garam* untuk ditempel dengan `data`nya.

    Returns:
        `bytes`: `data` dengan *garam* menempel di bagian depan.
    """

    if len(salt) != 16:
        raise Exception("Salt must be 16 bytes in length")
    return base64.b16encode(salt) + data

def split_salt(data: bytes) -> tuple[bytes, bytes | None]:
    """
    Misahin *garam* dari `data`nya.

    Args:
        data (`bytes`): Data dengan *garam* masih menempel.

    Returns:
        `tuple[bytes,bytes]`: `data` dan `salt`.
    """
    salt = ""
    try:
        salt = base64.b16decode(data[:32])
    except:
        salt = None

    return data[32:], salt


# =============================================
# Kriptografi untuk Teks
# =============================================

def encrypt_text_with_salt(text: str, password: str) -> str:
    key, salt = derive_key(password)
    encrypted_text = encrypt_text(key, text)
    return append_salt(encrypted_text.encode(), salt).decode("utf-8")

def decrypt_text_with_salt(encrypted_text: str, password: str) -> str | None:
    data, salt = split_salt(encrypted_text.encode())
    key, _ = derive_key(password, salt)
    return decrypt_text(key, data.decode()) if salt is not None else None

# =============================================
# Kriptografi untuk Binary
# =============================================

def encrypt_binary_with_salt(data: bytes, password: str) -> bytes:
    key, salt = derive_key(password)
    encrypted_data = encrypt(key, data)
    return append_salt(encrypted_data, salt)

def decrypt_binary_with_salt(encrypted_data: bytes, password: str) -> bytes | None:
    data, salt = split_salt(encrypted_data)
    key, _ = derive_key(password, salt)
    return decrypt(key, data)
