import os
import random
from clue_tree import ClueTree, print_clue_tree, clue_list
from util import pop_random_item, random_hash
from real_clue import make_all_real_clue_node_files
from fake_clue import make_fake_clue_node_file, FAKE_CLUE_MODES

def get_child_dirs(room):
    child_dirs = []
    for (root,dirs,files) in os.walk(room,topdown=True):
        for dir in dirs:
            child_dirs.append(os.path.join(root, dir))
    return child_dirs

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

def generate_clues(room, filename, stack_parts, real_node_count, fake_node_count = FAKE_CLUE_MODES):
    # list all descendant directories in args.room
    child_dirs = get_child_dirs(room)

    root, real_nodes, fake_nodes = make_clue_tree(child_dirs, real_node_count, fake_node_count, filename)

    root.path = os.path.join(room, 'good_luck.txt')

    make_all_real_clue_node_files(real_nodes, stack_parts, filename)

    for idx, node in enumerate(fake_nodes):
        make_fake_clue_node_file(node, filename, idx, fake_node_count)

    make_internal_clue_node_file_rec(root)

    print_clue_tree(root)

    cleanup_text = ' '.join(clue_list(root))
    file_name = os.path.join(room, 'demo_cleanup_{}_{}.txt'.format(filename, random_hash()))
    cleanup_text += ' ' + file_name
    with open(file_name, 'w') as file:
        file.write(cleanup_text)

    print(file_name)
