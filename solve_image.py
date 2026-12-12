import argparse
import json
from pathlib import Path

from PIL import Image


def find_crop(background: Image.Image, crop: Image.Image) -> tuple[int, int] | None:
    """在两张 RGBA 图片间查找首个像素完全相同的位置。"""
    width, height = background.size
    crop_width, crop_height = crop.size
    if crop_width > width or crop_height > height:
        return None

    row_size = width * 4
    crop_row_size = crop_width * 4
    background_data = background.tobytes()
    crop_data = crop.tobytes()
    crop_rows = [
        crop_data[start : start + crop_row_size]
        for start in range(0, len(crop_data), crop_row_size)
    ]

    for y in range(height - crop_height + 1):
        row_start = y * row_size
        row_end = row_start + row_size
        start = row_start
        while (match := background_data.find(crop_rows[0], start, row_end)) != -1:
            if (match - row_start) % 4 == 0 and all(
                background_data.startswith(row, match + index * row_size)
                for index, row in enumerate(crop_rows[1:], start=1)
            ):
                return (match - row_start) // 4, y
            start = match + 1
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Find an exact crop in a local image.")
    parser.add_argument("background", type=Path)
    parser.add_argument("crop", type=Path)
    args = parser.parse_args()

    try:
        with Image.open(args.background) as image:
            background = image.convert("RGBA")
        with Image.open(args.crop) as image:
            crop = image.convert("RGBA")
    except (OSError, Image.DecompressionBombError) as exc:
        parser.error(str(exc))

    if crop.getchannel("A").getextrema() != (255, 255):
        parser.error("The crop must be opaque.")

    match = find_crop(background, crop)
    if match is None:
        print(json.dumps({"found": False}))
        return 1
    x, y = match
    print(json.dumps({"found": True, "x": x, "y": y}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
