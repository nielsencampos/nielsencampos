"""Brand images made from the public fields of the data: the LinkedIn background (1584x396) and a
social preview card (1280x640, the size GitHub and most networks use), in build/brand/
(gitignored). Upload them by hand: LinkedIn under the profile's background photo, GitHub under
Settings > General > Social preview.

    uv run python scripts/brand.py [--data data.yml] [--out build/brand]

A copy of the photo on a blue background (photo-blue.jpg) goes there too.

Only public fields are read: name, headline, tagline, photo, and the addresses of the site and of
the repository (from the
repository's origin remote, as the README does). The background takes its darkest tone from the
photo's own background, so the photo sits in it naturally.
"""

from __future__ import annotations

import argparse
import random
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

from cv import repository
from cv.load import load_data
from cv.pdf import link_text

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"

INK = (242, 245, 249)
MUTED = (159, 176, 195)
ACCENT = (79, 157, 240)  # the site's blue, lighter for a dark background
DEEP = (11, 52, 96)  # where the gradient goes


def font(weight: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / f"Inter-{weight}.otf"), size)


def corner_tone(photo: Image.Image) -> tuple[int, int, int]:
    """The mean color of the photo's top corners: its background."""
    rgb = photo.convert("RGB")
    w, h = rgb.size
    boxes = [(0, 0, w // 8, h // 8), (w - w // 8, 0, w, h // 8)]
    pixels = [p for box in boxes for p in rgb.crop(box).get_flattened_data()]
    return tuple(sum(p[i] for p in pixels) // len(pixels) for i in range(3))  # type: ignore[return-value]


def blue_backdrop(photo: Image.Image) -> Image.Image:
    """The photo with its plain background replaced by a blue one, lighter behind the head.

    The background is found by flood fill from the top edge and the upper sides, by color
    distance: it works for a plain background (a studio wall, a solid color), not for a scene.
    The mask is grown a little into the subject's dark fringe and blurred, so no halo stays."""
    rgb = photo.convert("RGB")
    w, h = rgb.size
    probe = rgb.copy()
    mark = (255, 0, 255)
    seeds = [(x, 0) for x in range(0, w, 8)]
    seeds += [(x, y) for y in range(0, int(h * 0.62), 8) for x in (0, w - 1)]
    for seed in seeds:
        if probe.getpixel(seed) != mark:
            ImageDraw.floodfill(probe, seed, mark, thresh=34)
    diff = ImageChops.difference(probe, Image.new("RGB", (w, h), mark)).convert("L")
    mask = diff.point([255] + [0] * 255)  # pyright: ignore[reportUnknownMemberType]  # 0 = background
    mask = mask.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1.8))
    light, deep = (26, 84, 150), (8, 36, 72)
    small = Image.new("RGB", (64, 64))
    for x in range(64):
        for y in range(64):
            d = min(1.0, (((x - 32) / 64) ** 2 + ((y - 22) / 64) ** 2) ** 0.5 * 1.6)
            small.putpixel(
                (x, y), tuple(round(a + (b - a) * d) for a, b in zip(light, deep, strict=True))
            )
    backdrop = small.resize((w, h), Image.Resampling.BICUBIC)  # pyright: ignore[reportUnknownMemberType]
    return Image.composite(backdrop, rgb, mask)


def gradient(size: tuple[int, int], start: tuple[int, int, int]) -> Image.Image:
    """From the photo's tone at the top left to a deep blue at the bottom right."""
    w, h = size
    small = Image.new("RGB", (64, 16))
    for x in range(64):
        for y in range(16):
            t = min(1.0, (x / 63) * 0.75 + (y / 15) * 0.25)
            t = t * t * (3 - 2 * t)  # smoothstep
            small.putpixel(
                (x, y), tuple(round(a + (b - a) * t) for a, b in zip(start, DEEP, strict=True))
            )
    return small.resize((w, h), Image.Resampling.BICUBIC)  # pyright: ignore[reportUnknownMemberType]


def pipelines(image: Image.Image, area: tuple[int, int, int, int], seed: int) -> None:
    """A faint data flow: lanes of nodes, left to right, some lanes joining the next one."""
    layer = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    rng = random.Random(seed)
    x0, y0, x1, y1 = area
    lanes = 5
    columns = 9
    points = [
        [
            (
                x0 + (x1 - x0) * c / (columns - 1),
                y0 + (y1 - y0) * (lane + 0.5) / lanes + rng.uniform(-6, 6),
            )
            for c in range(columns)
        ]
        for lane in range(lanes)
    ]
    for lane, row in enumerate(points):
        fade = 40 + 18 * lane
        for c in range(columns - 1):
            draw.line([row[c], row[c + 1]], fill=(*ACCENT, fade), width=2)
            if lane + 1 < lanes and rng.random() < 0.25:
                draw.line([row[c], points[lane + 1][c + 1]], fill=(*ACCENT, fade // 2), width=2)
        for x, y in row:
            r = 4 if rng.random() < 0.8 else 7
            draw.ellipse([x - r, y - r, x + r, y + r], fill=(*ACCENT, fade + 30))
    image.paste(layer, (0, 0), layer)


def wrap(text: str, face: ImageFont.FreeTypeFont, width: int) -> list[str]:
    lines: list[str] = []
    for word in text.split():
        if lines and face.getlength(f"{lines[-1]} {word}") <= width:
            lines[-1] = f"{lines[-1]} {word}"
        else:
            lines.append(word)
    return lines


def circle(photo: Image.Image, size: int, ring: int) -> Image.Image:
    """The photo cropped to a circle, head and shoulders, with a blue ring."""
    square = ImageOps.fit(photo.convert("RGB"), (size, size), centering=(0.5, 0.3))
    mask = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size * 4 - 1, size * 4 - 1], fill=255)
    mask = mask.resize((size, size), Image.Resampling.LANCZOS)  # pyright: ignore[reportUnknownMemberType]
    out = Image.new("RGBA", (size + 2 * ring, size + 2 * ring), (0, 0, 0, 0))
    big = (size + 2 * ring) * 4
    ring_mask = Image.new("L", (big, big), 0)
    ImageDraw.Draw(ring_mask).ellipse([0, 0, big - 1, big - 1], fill=255)
    ring_mask = ring_mask.resize(out.size, Image.Resampling.LANCZOS)  # pyright: ignore[reportUnknownMemberType]
    out.paste(Image.new("RGBA", out.size, (*ACCENT, 255)), (0, 0), ring_mask)
    out.paste(square, (ring, ring), mask)
    return out


def linkedin_background(
    tone: tuple[int, int, int], headline: str, tagline: str, links: list[str]
) -> Image.Image:
    """1584x396. LinkedIn puts the profile photo over the bottom left, so the text sits right."""
    w, h = 1584, 396
    image = gradient((w, h), tone)
    pipelines(image, (330, 80, 760, 320), seed=7)
    draw = ImageDraw.Draw(image)
    right = w - 90
    title = font("SemiBold", 40)
    body = font("Regular", 26)
    small = font("Medium", 22)
    role, _, rest = headline.partition(" · ")
    lines = [(role, title, INK), *((line, body, MUTED) for line in wrap(rest, body, 700))]
    lines += [(line, body, INK) for line in wrap(tagline, body, 700)]
    heights = [face.size + 14 for _, face, _ in lines]
    y = (h - sum(heights) - 22 - 32 * len(links)) // 2
    for (text, face, color), step in zip(lines, heights, strict=True):
        draw.text((right, y), text, font=face, fill=color, anchor="ra")
        y += step
    y += 22
    for url in links:
        draw.text((right, y), link_text(url), font=small, fill=ACCENT, anchor="ra")
        y += 32
    return image


def social_card(
    tone: tuple[int, int, int],
    photo: Image.Image,
    name: str,
    headline: str,
    tagline: str,
    links: list[str],
) -> Image.Image:
    """1280x640: photo in a circle on the left, who and what on the right."""
    w, h = 1280, 640
    image = gradient((w, h), tone)
    portrait = circle(photo, 360, 8)
    image.paste(portrait, (90, (h - portrait.height) // 2), portrait)
    draw = ImageDraw.Draw(image)
    x, width = 540, 680
    draw.text((x, 100), "RESUME", font=font("SemiBold", 24), fill=ACCENT)
    y = 138
    big = font("Bold", 58)
    for line in wrap(name, big, width):
        draw.text((x, y), line, font=big, fill=INK)
        y += 70
    role, _, rest = headline.partition(" · ")
    draw.text((x, y + 4), role, font=font("SemiBold", 30), fill=INK)
    y += 52
    body = font("Regular", 24)
    for line in wrap(rest, body, width):
        draw.text((x, y), line, font=body, fill=MUTED)
        y += 34
    y += 14
    for line in wrap(tagline, body, width):
        draw.text((x, y), line, font=body, fill=INK)
        y += 34
    y += 20
    for url in links:
        draw.text((x, y), link_text(url), font=font("Medium", 24), fill=ACCENT)
        y += 34
    pipelines(image, (x, y + 30, w - 70, h - 30), seed=3)
    return image


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("--data", type=Path, default=Path("data.yml"))
    parser.add_argument("--out", type=Path, default=Path("build/brand"))
    args = parser.parse_args()
    who = load_data(args.data).identity
    photo_path = Path(who.photo)
    if not photo_path.is_absolute():
        # Relative to the folder of data.yml, as the build reads it (cv.private).
        photo_path = args.data.resolve().parent / photo_path
    original = Image.open(photo_path)
    tone = corner_tone(original)
    photo = blue_backdrop(original)
    where = repository.slug(ROOT)
    links = [repository.pages(where), repository.home(where)]
    args.out.mkdir(parents=True, exist_ok=True)
    written = {
        "linkedin-background.png": linkedin_background(tone, who.headline, who.tagline, links),
        "social-preview.png": social_card(tone, photo, who.name, who.headline, who.tagline, links),
    }
    for name, image in written.items():
        image.save(args.out / name, optimize=True)
        print(args.out / name, image.size)
    # The profile photo itself on the blue background, for LinkedIn and anywhere else.
    photo.save(args.out / "photo-blue.jpg", quality=92)
    print(args.out / "photo-blue.jpg", photo.size)


if __name__ == "__main__":
    main()
