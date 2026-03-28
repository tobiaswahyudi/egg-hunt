import argparse
import os
from fake_clue import harambe
from crypto import encrypt_file
from clue import generate_clues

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
        # generate_clues(args.room, 'test.png', 4, 2)

        harambe('test.png', 2, 4)


        return

    if args.file is None:
        print("Error: File is required")
        return

    if args.encrypt:
        encrypt_file(args.file, args.encrypt)
        generate_clues(args.room, os.path.basename(args.file), 4, 3)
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