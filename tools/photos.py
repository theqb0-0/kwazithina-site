#!/usr/bin/env python3
"""Makes web-sized copies of photos for the site.

Usage:  python3 tools/photos.py <folder of original photos>

Each photo is turned upright, shrunk to at most 2000 px on its longest side and saved
as a JPEG in site/assets/photos/, keeping its file name (in lower case, ending .jpg).
Name the originals after the photo slots listed in README.md (for example home-1.jpg).
"""
import sys
from pathlib import Path
from PIL import Image, ImageOps

OUT = Path(__file__).resolve().parent.parent / "site" / "assets" / "photos"
EXTS = {".jpg", ".jpeg", ".png", ".webp", ".heic"}

def main(src):
    OUT.mkdir(parents=True, exist_ok=True)
    for p in sorted(Path(src).iterdir()):
        if p.suffix.lower() not in EXTS:
            continue
        try:
            im = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
        except Exception as err:
            print("skipped", p.name, err)
            continue
        im.thumbnail((2000, 2000), Image.LANCZOS)
        name = p.stem.lower().replace(" ", "-") + ".jpg"
        im.save(OUT / name, "JPEG", quality=80, optimize=True, progressive=True)
        print("saved", name, im.size)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
