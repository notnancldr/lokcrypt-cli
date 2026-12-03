import os
import unicodedata
from argon2.low_level import hash_secret_raw, Type

def derive_key(passphrase: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    """
    Mengambil kunci dari password.

    Args:
        passphrase (`str`): Password / kata sandi.
        salt (`str`): *Garam* (Istilah kriptografi).

    Returns:
        `tuple[bytes,bytes]`: Kunci dari kata sandi input beserta *garam*nya.
    """
    if salt is None:
        salt = os.urandom(16)

    normalized = unicodedata.normalize("NFC", passphrase).encode("utf-8")

    key = hash_secret_raw(
        secret=normalized,
        salt=salt,          # Garam
        time_cost=3,        # Iterasi
        memory_cost=65536,  # 64 MiB (dalam satuan KiB)
        parallelism=1,      # Threads / Utas
        hash_len=32,        # 32 bytes (kunci 256-bit)
        type=Type.ID,       # Argon2id
    )
    return key, salt