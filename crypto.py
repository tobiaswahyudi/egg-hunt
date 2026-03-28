import base64
import random
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.fernet import Fernet
import os

def derive_key(password):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=b'salt',
        iterations=100000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def encrypt_file(file_name, password):
    key = derive_key(password)
    f = Fernet(key)

    with open(file_name, "rb") as file:
        data = file.read()
        encrypted_data = f.encrypt(data)
        with open(file_name + '.hostage', "wb") as file:
            file.write(encrypted_data)
        print(key)