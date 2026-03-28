import argparse
import os
from fake_clue import harambe
from crypto import encrypt_file, decrypt_file
from clue import generate_clues
from burger import random_burger, sammy_name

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

        # harambe('test.png', 2, 4)
        stack = random_burger()
        print(stack)
        print(sammy_name(stack))
        parts = [stack[i:i+len(stack)//3] for i in range(0, len(stack), len(stack)//3)]
        print(parts)
        return

    if args.file is None:
        print("Error: File is required")
        return

    if args.encrypt:
        stack = random_burger()
        print(stack)
        print(sammy_name(stack))
        # split stack into 3 parts
        parts = [stack[i:i+len(stack)//3] for i in range(0, len(stack), len(stack)//3)]
        print(parts)
        whole_stack = ''.join(parts)
        key = sammy_name(whole_stack)
        encrypt_file(args.file, key)
        generate_clues(args.room, os.path.basename(args.file), parts, 3, 3)
    elif args.decrypt:
        decrypt_file(args.file, args.decrypt)

if __name__ == "__main__":
    main()