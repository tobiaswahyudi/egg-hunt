import base64
from cryptography.fernet import Fernet
import argparse
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from tqdm import tqdm
import random

class ClueTree:
    def __init__(self, path, type='internal'):
        self.path = path
        self.type = type
        self.children = []

    def add_child(self, child):
        self.children.append(child)

    def __repr__(self):
        return self.path + ' (' + self.type + ')'

def print_clue_tree(node, level=0):
    print(' |' * level + '>' + str(node))
    for c in node.children:
        print_clue_tree(c, level + 1)

def clue_list(node):
    l = [node.path]
    for c in node.children:
        l.extend(clue_list(c))
    return l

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

def random_hash():
    return '{:08x}'.format(random.getrandbits(32))

def pop_random_item(list):
    return list.pop(random.randint(0, len(list) - 1))

def make_clue_tree(dirs, num_real_leafs, num_fake_leafs, file_name):
    nodes = []
    real_nodes = []
    fake_nodes = []

    while num_real_leafs > 0 or num_fake_leafs > 0 or len(nodes) > 1:
        how_many_children = random.randint(1, 4)

        file_path = os.path.join(pop_random_item(dirs), file_name + '_clue_' + random_hash() + '.txt')

        node = ClueTree(file_path, type='internal')
        random.shuffle(nodes)

        # try taking nodes
        if len(nodes) > 0:
            node_count = random.randint(1, min(how_many_children, len(nodes)))
            for i in range(node_count):
                node.add_child(nodes.pop(0))

            how_many_children -= node_count

        node_count = random.randint(0, min(how_many_children, num_real_leafs))
        for i in range(node_count):
            leaf = ClueTree(pop_random_item(dirs), type='real')
            node.add_child(leaf)
            real_nodes.append(leaf)

        num_real_leafs -= node_count
        how_many_children -= node_count

        node_count = min(how_many_children, num_fake_leafs)
        for i in range(node_count):
            leaf = ClueTree(pop_random_item(dirs), type='fake')
            node.add_child(leaf)
            fake_nodes.append(leaf)

        num_fake_leafs -= node_count
        nodes.append(node)

    return nodes[0], real_nodes, fake_nodes

def obfuscate_string(string):
    l = list(string)
    # each character has a 30% chance to be replaced with a random printable character
    for i in range(len(l)):
        if random.random() < 0.3:
            l[i] = chr(random.randint(32, 126))
    return ''.join(l)

def obfuscate_file_name(file_name):
    # drop the file's extension
    file_name = '.'.join(file_name.split('.')[:-1])
    file_segments = file_name.split('/')
    segments = [obfuscate_string(segment) for segment in file_segments]
    return '/'.join(segments)

def make_internal_clue_node_file_rec(node):
    if node.type != 'internal':
        return

    content = '\n'.join([obfuscate_file_name(c.path) for c in node.children])
    with open(node.path, 'w') as file:
        file.write(content)

    for child in node.children:
        make_internal_clue_node_file_rec(child)

def make_real_clue_node_file(node, file_name, index, total):
    key_name = file_name + '_key_{}_of_{}.txt'.format(index + 1, total)
    file_path = os.path.join(node.path, key_name)
    node.path = file_path
    with open(file_path, 'w') as file:
        file.write('This is a real clue node. Do not delete this file.')

def make_fake_clue_node_file(node, file_name, total_keys):
    fake_file_name = file_name + '_key_{}_of_{}.txt'.format(random.randint(1, total_keys), total_keys)
    file_path = os.path.join(node.path, fake_file_name)
    node.path = file_path
    with open(file_path, 'w') as file:
        file.write('This is a fake clue node. Do not delete this file.')

def generate_clues(room, filename, real_node_count, fake_node_count):
    # list all descendant directories in args.room
    child_dirs = get_child_dirs(room)

    root, real_nodes, fake_nodes = make_clue_tree(child_dirs, real_node_count, fake_node_count, 'test')

    root.path = os.path.join(room, 'good_luck.txt')

    for idx, node in enumerate(real_nodes):
        make_real_clue_node_file(node, 'test', idx, real_node_count)

    for idx, node in enumerate(fake_nodes):
        make_fake_clue_node_file(node, 'test', fake_node_count)

    make_internal_clue_node_file_rec(root)

    # print_clue_tree(root)

    cleanup_text = '\n'.join(clue_list(root))
    with open(os.path.join(room, 'demo_cleanup_{}_{}.txt'.format(filename, random_hash())), 'w') as file:
        file.write(cleanup_text)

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
        generate_clues(args.room, 'test.png', 4, 2)

        return

    if args.file is None:
        print("Error: File is required")
        return

    if args.encrypt:
        key = derive_key(args.encrypt)
        f = Fernet(key)

        file_name = os.path.basename(args.file)

        with open(args.file, "rb") as file:
            data = file.read()
            encrypted_data = f.encrypt(data)
            with open(args.file + '.hostage', "wb") as file:
                file.write(encrypted_data)
            print(key)

        generate_clues(os.path.dirname(args.room), os.path.basename(args.file), 4, 2)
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