import os

def make_all_real_clue_node_files(nodes, stack, original_file_name):
    for idx, node in enumerate(nodes):
        make_real_clue_node_file(node, original_file_name, idx, len(nodes), stack[idx])

def make_real_clue_node_file(node, file_name, index, total, stack_part):
    key_name = file_name + '_key_{}_of_{}.txt'.format(index + 1, total)
    file_path = os.path.join(node.path, key_name)
    node.path = file_path
    with open(file_path, 'w') as file:
        file.write(stack_part)