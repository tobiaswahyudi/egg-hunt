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
