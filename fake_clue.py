from PIL import Image, ImageDraw, ImageFont
import os
import random

FAKE_CLUE_MODES = 3

def if_i_had_one(file_name, key_number, key_count):
    image = Image.open(os.path.join(os.path.dirname(__file__), 'resources', 'if-i-had-one.png'))
    draw = ImageDraw.Draw(image)
    font_large = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", 100)
    font_small = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", 60)
    draw.text(
        (30, 10),
        "THIS IS WHERE I'D PUT\nKEY {} OF {}".format(key_number, key_count),
        font=font_small,
        fill=(255, 255, 255),
        stroke_width=2,
        stroke_fill=(0, 0, 0),
        align='center'
    )

    draw.text(
        (308, 912),
        "IF I HAD ONE",
        font=font_large,
        fill=(255, 255, 255),
        stroke_width=2,
        stroke_fill=(0, 0, 0),
        align='center',
        anchor='mb'
    )

    image.save(file_name)

def harambe(file_name, key_number, key_count):
    image = Image.open(os.path.join(os.path.dirname(__file__), 'resources', 'harambe.png'))
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", 100)
    draw.text(
        (330, 10),
        "RIP",
        font=font,
        fill=(255, 255, 255),
        stroke_width=2,
        stroke_fill=(0, 0, 0),
        align='center',
        anchor='mt'
    )

    draw.text(
        (330, 430),
        "KEY {} OF {}".format(key_number, key_count),
        font=font,
        fill=(255, 255, 255),
        stroke_width=2,
        stroke_fill=(0, 0, 0),
        align='center',
        anchor='mb'
    )

    image.save(file_name)

def make_fake_clue_node_file(node, file_name, fake_clue_count, total_keys):
    key_number = random.randint(1, total_keys)
    #mode = random.randint(0, FAKE_CLUE_MODES - 1)
    # FOR DEMO: EACH CLUE IS DIFFERENT
    mode = fake_clue_count % FAKE_CLUE_MODES
    if mode == 0:
        fake_file_name = file_name + '_key_{}_of_{}.png'.format(key_number, total_keys)
        file_path = os.path.join(node.path, fake_file_name)
        node.path = file_path
        if_i_had_one(file_path, key_number, total_keys)
        return
    elif mode == 1:
        fake_file_name = file_name + '_key_{}_of_{}.png'.format(key_number, total_keys)
        file_path = os.path.join(node.path, fake_file_name)
        node.path = file_path
        harambe(file_path, key_number, total_keys)
        return
    elif mode == 2:
        fake_file_name = file_name + '_key_{}_of_{}.txt'.format(key_number, total_keys)
        file_path = os.path.join(node.path, fake_file_name)
        node.path = file_path
        with open(file_path, 'w') as file:
            file.write("Can't find key {} of {}? Classic. You know, you only lose things because it's so messy in here. You would know where key {} is if you cleaned your room more.".format(key_number, total_keys, key_number))
        return
        
    # fake_file_name = file_name + '_key_{}_of_{}.txt'.format(key_number, total_keys)
    # file_path = os.path.join(node.path, fake_file_name)
    # node.path = file_path
    # with open(file_path, 'w') as file:
    #     file.write('This is a fake clue node. Do not delete this file.')
