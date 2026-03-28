import base64
from cryptography.fernet import Fernet
import argparse
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from tqdm import tqdm

def derive_key(password):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=b'salt',
        iterations=100000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def get_child_dirs(room):
    child_dirs = []
    for (root,dirs,files) in os.walk(room,topdown=True):
        for dir in dirs:
            child_dirs.append(os.path.join(root, dir))
    return child_dirs

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--encrypt", type=str)
    parser.add_argument("--decrypt", type=str)
    parser.add_argument("--file", type=str)
    parser.add_argument("--room", type=str)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()


    if args.test:
        # list all descendant directories in args.room
        child_dirs = get_child_dirs(args.room)
        print(child_dirs)
        return

    if args.file is None:
        print("Error: File is required")
        return

    if args.encrypt:
        key = derive_key(args.encrypt)
        f = Fernet(key)
        with open(args.file, "rb") as file:
            data = file.read()
            encrypted_data = f.encrypt(data)
            with open(args.file + '.hostage', "wb") as file:
                file.write(encrypted_data)
            print(key)
    elif args.decrypt:
        # remove the .hostage extension and add '.freed' to the file name before the extension, but in the same directory
        file_dir = os.path.dirname(args.file)
        file_segments = os.path.basename(args.file).replace('.hostage','').split('.')
        file_name = '.'.join(file_segments[:-1] + ['freed'] + [file_segments[-1]])

        dec_file_name = os.path.join(file_dir, file_name)

        print(dec_file_name)

        key = derive_key(args.decrypt)
        f = Fernet(key)
        with open(args.file, "rb") as file:
            data = file.read()
            decrypted_data = f.decrypt(data)
            with open(dec_file_name, "wb") as file:
                file.write(decrypted_data)

if __name__ == "__main__":
    main()