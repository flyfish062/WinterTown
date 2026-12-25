"""Read-only checks for the WinterTown chapter art and synthetic PNG proofs."""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

DOC = Path(__file__).resolve().parent
PACK = DOC.parents[2] / "client/resourcepacks/WinterTown-Quests-Art"
ASSETS = PACK / "assets"
THEME = ASSETS / "ftbquests/ftb_quests_theme.txt"
TAG = "wintertown_quest_art"
CODES = "g00 b00 a01 a02 a03 a04 l01 l02 l03 l04 l05 c01 c02".split()
BASE = np.array([26, 36, 49])


def luminance_offset(rgb):
    c = np.asarray(rgb) / 255
    linear = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    return linear @ [.2126, .7152, .0722] + .05


def routes(code, width):
    """Sample geometry only. Draw both line colors across the entire mask."""
    image = Image.new("L", (1024, 576))
    draw = ImageDraw.Draw(image)
    step = 1024 / width * 7 / 6

    def connect(*points):
        pixels = [(round(512 + x * step), round(288 + y * step)) for x, y in points]
        for start, end in zip(pixels, pixels[1:]):
            draw.line([start, end], 255, 6)

    if code == "b00":
        for x in (-6, -3, 0, 3):
            connect((x, -2), (x, 0))
        for x in (-6, -3):
            connect((x, 0), (x, 2))
        for x in (2, 3, 4):
            connect((3, 0), (x, 2), (3, 4))
    elif code.startswith("c"):
        for y in (-2, 0, 2):
            connect(*[(x, y) for x in range(-6, 7, 2)])
    else:
        for y in (-1.7, 1.7):
            connect((-6, 0), (-3, 0), (-1.5, y), (1.5, y), (3, 0), (6, 0))
    return np.asarray(image) > 0


def check(code, entry, credits):
    assert entry["tags"] == [TAG]
    layer, = entry["images"]
    name = layer["image"].removeprefix("wintertown:textures/quests/bg/")
    assert name.startswith(f"bg_{code}_") and Path(name).name == name
    assert name in credits and layer["image"] == "wintertown:textures/quests/bg/" + name
    path = ASSETS / "wintertown/textures/quests/bg" / name
    assert path.stat().st_size <= 500000
    width = 24 if code == "b00" else 22
    assert layer == dict(x=0, y=0, width=width, height=width*9/16, rotation=0,
                         image=layer["image"], alpha=125, order=-10)
    with Image.open(path) as im:
        assert im.format == "PNG" and im.mode == "RGBA" and im.size == (1024, 576)
        pixels = np.asarray(im)
    alpha = pixels[:, :, 3]
    assert not alpha[[0, -1]].any() and not alpha[:, [0, -1]].any()
    assert alpha.max() == 255 and np.any((alpha > 0) & (alpha < 255))
    opacity = alpha[:, :, None].astype(float) * layer["alpha"] / 255**2

    def blend(color):
        return np.rint(color * (1 - opacity) + pixels[:, :, :3] * opacity)

    background = blend(BASE)
    light = luminance_offset(background)
    mask = routes(code, width)
    done = blend([149, 247, 188])
    todo = blend([232, 204, 178])
    control = blend(np.rint((np.array([204, 163, 163]) * 180 + BASE * 75) / 255))
    with Image.open(DOC / "previews" / f"{code}.png") as preview:
        assert preview.size == (1024, 576) and preview.mode == "RGB"
        proof = np.asarray(preview)
        for rgb in (done, todo):
            assert np.count_nonzero(mask & np.all(proof == rgb, axis=2)) > 100
        assert np.mean(np.all(proof == background, axis=2)) > .85
        for color in ([255]*3, [146, 255, 168]):
            assert np.all(proof == color, axis=2).any()
    text = [luminance_offset(c)/light.max() for c in ([255]*3, [146, 255, 168])]
    lines = [(luminance_offset(c)/light)[mask].min() for c in (done, todo, control)]
    assert min(text + lines[:2]) >= 4.5
    print(code, path.stat().st_size, *(f"{n:.2f}" for n in text + lines))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable validation")
    assert json.loads((PACK / "pack.mcmeta").read_text("utf-8"))["pack"]["pack_format"] == 15
    assert THEME.read_text("utf-8").splitlines() == [
        f"[#{TAG}]",
        "dependency_line_completed_color: #95F7BC",
        "dependency_line_uncompleted_color: #E8CCB2",
    ]
    assert len(list(ASSETS.rglob("*.png"))) == len(CODES)
    entries = json.loads((DOC / "images.json").read_text("utf-8"))
    assert set(entries) == set(CODES)
    credits = (PACK / "CREDITS.md").read_text("utf-8")
    print("code bytes white check completed uncompleted default_uncompleted")
    for code in CODES:
        check(code, entries[code], credits)


if __name__ == "__main__":
    main()
