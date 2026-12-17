from os import urandom
from pathlib import Path
from helper import tests
import base64
import sys

parent_path = str(Path(__file__).resolve().parent.parent.parent)
sys.path.append(parent_path)

from modules.backend.encryption_helper import *

def text_encryption_test(text: str):
    password = base64.b16encode(urandom(4)).decode()

    try:
        encrypted_text = encrypt_text_with_salt(text, password)
        decrypted_text = decrypt_text_with_salt(encrypted_text, password)

        print(f"Plain text : {text}")
        print(f"Password   : {password}")
        print(f"Encrypted  : {encrypted_text}")
        print(f"Decrypted  : {decrypted_text}")
    except:
        assert False
    else:
        assert text == decrypted_text
        print("SUCCESS, data and result match")
    finally:
        print()

def binary_encryption_test(data: bytes):
    password = base64.b16encode(urandom(4)).decode()

    try:
        encrypted_text = encrypt_binary_with_salt(data, password)
        decrypted_text = decrypt_binary_with_salt(encrypted_text, password)

        print(f"Plain text : {data}")
        print(f"Password   : {password}")
        print(f"Encrypted  : {encrypted_text}")
        print(f"Decrypted  : {decrypted_text}")
    except:
        assert False
    else:
        assert data == decrypted_text
        print("SUCCESS, data and result match")
    finally:
        print()

def invalid_encryption_test(text: str):
    iv = urandom(32)

    password = base64.b16encode(urandom(32)).decode()
    password2 = base64.b16encode(urandom(32)).decode()

    try:
        encrypted_text = encrypt_text_with_salt(text, password)
        decrypted_text = decrypt_text_with_salt(encrypted_text, password2)

        print(f"Plain text : {text}")
        print(f"Key        : {password}")
        print(f"Encrypted  : {encrypted_text}")
        print(f"Decrypted  : {decrypted_text}")
    except:
        assert False
    else:
        assert text != decrypted_text
        print("SUCCESS, invalid key resolves to error")
    finally:
        print()

def invalid_binary_encryption_test(data: bytes):
    iv = urandom(32)

    password = base64.b16encode(urandom(32)).decode()
    password2 = base64.b16encode(urandom(32)).decode()

    try:
        encrypted_text = encrypt_binary_with_salt(data, password)
        decrypted_text = decrypt_binary_with_salt(encrypted_text, password2)

        print(f"Plain text : {data}")
        print(f"Key        : {password}")
        print(f"Encrypted  : {encrypted_text}")
        print(f"Decrypted  : {decrypted_text}")
    except:
        assert False
    else:
        assert data != decrypted_text
        print("SUCCESS, invalid key resolves to error")
    finally:
        print()

if __name__ == "__main__":
    tests(
        lambda: text_encryption_test("Hello World!"),
        lambda: text_encryption_test("!@#$%^&*()"),
        lambda: text_encryption_test("abcdefghijklmnopqrstuvwxyz"),
    
        lambda: binary_encryption_test(b"Hello World!"),
        lambda: binary_encryption_test(b"!@#$%^&*()"),
        lambda: binary_encryption_test(b"abcdefghijklmnopqrstuvwxyz"),
        
        lambda: invalid_encryption_test("Hello World!"),
        lambda: invalid_encryption_test("!@#$%^&*()"),
        lambda: invalid_encryption_test("abcdefghijklmnopqrstuvwxyz"),
        
        lambda: invalid_binary_encryption_test(b"Hello World!"),
        lambda: invalid_binary_encryption_test(b"!@#$%^&*()"),
        lambda: invalid_binary_encryption_test(b"abcdefghijklmnopqrstuvwxyz"),
    )