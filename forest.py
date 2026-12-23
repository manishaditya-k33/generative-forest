import math
import random

from PIL import Image, ImageDraw

from tree import SEASONS

WIDTH, HEIGHT = 1200, 700


def mix(a, b, amount):
    """Blend colour a towards colour b. amount goes from 0 to 1."""
    return tuple(round(x + (y - x) * amount) for x, y in zip(a, b))


def to_rgb(code):
    return tuple(int(code[i:i + 2], 16) for i in (1, 3, 5))


def draw_night_sky(draw):
    """Dark blue sky with stars and a crescent moon."""
    top, bottom = (8, 12, 38), (45, 62, 110)
    for y in range(HEIGHT):
        draw.line([(0, y), (WIDTH, y)], fill=mix(top, bottom, y / HEIGHT))

    for _ in range(250):
        x, y = random.randrange(WIDTH), random.randrange(480)
        r = random.choice([0, 0, 0, 1, 1, 2])
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 230))

    # crescent: draw a full circle on a stencil, then cut a second one out
    stencil = Image.new("1", (140, 140), 0)
    cut = ImageDraw.Draw(stencil)
    cut.ellipse([30, 15, 140 - 1, 125], fill=1)
    cut.ellipse([0, 0, 110, 110], fill=0)
    draw.bitmap((870, 55), stencil, fill=(245, 240, 205))


def draw_sky(draw):
    """Paint a sunset one horizontal line at a time."""
    top, middle, bottom = (45, 42, 96), (214, 93, 122), (255, 205, 130)
    for y in range(HEIGHT):
        p = y / HEIGHT
        colour = mix(top, middle, p * 2) if p < 0.5 else mix(middle, bottom, p * 2 - 1)
        draw.line([(0, y), (WIDTH, y)], fill=colour)
    draw.ellipse([820, 380, 960, 520], fill=(255, 236, 170))


def branch(draw, x, y, angle, length, depth, leaves, haze, night):
    haze_colour = (45, 62, 110) if night else (190, 110, 130)

    if depth == 0:
        if leaves:
            colour = to_rgb(random.choice(leaves))
            if night:
                colour = mix(colour, (20, 30, 70), 0.55)   # moonlit
            colour = mix(colour, haze_colour, haze)
            r = max(1, length * 0.25)
            draw.ellipse([x - r, y - r, x + r, y + r], fill=colour)
        return

    end_x = x + length * math.cos(math.radians(angle))
    end_y = y - length * math.sin(math.radians(angle))   # y grows downwards
    bark = mix((22, 18, 30) if night else (70, 40, 30), haze_colour, haze)
    width = max(1, round(depth * length / 60))
    draw.line([(x, y), (end_x, end_y)], fill=bark, width=width)

    for turn in (random.randint(15, 35), -random.randint(15, 35)):
        branch(draw, end_x, end_y, angle + turn,
               length * random.uniform(0.65, 0.85), depth - 1, leaves, haze, night)


def make_forest(season, night=False):
    image = Image.new("RGB", (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(image)
    if night:
        draw_night_sky(draw)
    else:
        draw_sky(draw)
    leaves = SEASONS[season][1]

    # (number of trees, ground height, trunk length, haze): far rows first
    rows = [(16, 560, 45, 0.6), (9, 615, 75, 0.3), (5, 690, 120, 0.0)]
    for count, ground, size, haze in rows:
        if night:
            ground_colour = mix((12, 14, 28), (45, 62, 110), haze)
        else:
            ground_colour = mix((48, 38, 52), (190, 110, 130), haze)
        draw.rectangle([0, ground - 5, WIDTH, HEIGHT], fill=ground_colour)
        gap = WIDTH / count
        for i in range(count):
            x = gap * i + gap / 2 + random.uniform(-gap / 3, gap / 3)
            branch(draw, x, ground, 90, size * random.uniform(0.8, 1.2), 8, leaves, haze, night)

    return image


def main():
    season = input("Season (spring, summer, autumn, winter): ").strip().lower()
    if season not in SEASONS:
        print("Unknown season, so showing autumn.")
        season = "autumn"

    night = input("Night scene? (y/n): ").strip().lower() == "y"

    image = make_forest(season, night)
    name = f"forest_{season}{'_night' if night else ''}.png"
    image.save(name)
    print("Saved", name)
    image.show()


if __name__ == "__main__":
    main()
