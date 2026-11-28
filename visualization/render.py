"""Render the two row-pair tests for the diagonal count witness with Pillow."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def frame(branch):
    image = Image.new("RGB", (700, 350), "#f5f0e7")
    draw = ImageDraw.Draw(image)
    title = ImageFont.load_default(size=26)
    label = ImageFont.load_default(size=19)
    ink, green = "#17363a", "#12655d"
    draw.text((24, 19), "A shared middle cell allows either initial Bob bit", fill=ink, font=title)
    draw.text((24, 61), f"Alice chooses rows {branch} and {branch+1}. Bob uses bit {branch}.", fill=ink, font=label)
    for i in range(3):
        draw.text((150+123*i, 110), f"Column {i}", fill=ink, font=label)
        draw.text((28, 160+51*i), f"Row {i}", fill=ink, font=label)
        for j in range(3):
            x, y = 141+123*j, 145+51*i
            active = i in (branch, branch+1) and j in (branch, branch+1)
            draw.rounded_rectangle((x, y, x+113, y+45), radius=7,
                                   fill="#d5e8e3" if active else "#fff")
            if i == j:
                draw.ellipse((x+48, y+13, x+66, y+31), fill=green)
    draw.text((26, 309), "Green dots mark the only three Bob-win cells.", fill=ink, font=label)
    return image


frames = [frame(k) for k in (0, 1)]
frames[0].save(
    Path(__file__).with_name("construction.gif"), save_all=True,
    append_images=frames[1:], duration=1800, loop=0,
)
