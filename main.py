import argparse
import os
from fake_clue import harambe
from crypto import encrypt_file, decrypt_file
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
        decrypt_file(args.file, args.decrypt)

if __name__ == "__main__":
    main()