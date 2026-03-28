from PIL import Image, ImageDraw, ImageFont
import os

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

