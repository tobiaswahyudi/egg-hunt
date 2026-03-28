import random

def pop_random_item(list):
    return list.pop(random.randint(0, len(list) - 1))

def random_hash():
    return '{:08x}'.format(random.getrandbits(32))
