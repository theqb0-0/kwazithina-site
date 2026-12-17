#!/usr/bin/env python3
"""One-off (17 Dec 2026): copies the chosen Drive photos into site/assets/gallery at web size."""
from pathlib import Path
from PIL import Image, ImageOps
B = Path('/tmp/claude-tool-results/5d2db3e1-030d-5e2a-8e06-50f551f7f52b')
OUT = Path(__file__).resolve().parent.parent / 'site/assets/gallery'
OUT.mkdir(parents=True, exist_ok=True)
SRC = {
 'funda-women-banner': 'n0e5ya', 'funda-panel': 'uzyjmf', 'funda-performers': 'ri9skp', 'funda-signing': '9y3q7o',
 'funda-handing-book': '4xm219', 'funda-story-board': '3n398y', 'funda-guests': 'youkrw',
 'schools-hall': 'szzg99', 'schools-learners': 'v72nlo', 'schools-literacy4life': 'lbrbm2', 'schools-reader': 'wts4ff',
 'publishing-stand': 'y5lrxx', 'publishing-stand-2': 'sfroip', 'publishing-bank-your-story': 'xjpeh8', 'publishing-signing-hands': 'n1s6bb',
 'publishing-signing': 'ibd0er', 'publishing-stall': 'zawg4x', 'publishing-radio': 'h1jv7c', 'publishing-hike': 'spzpis',
 'gala-speech': 'tor3s5',
}
for name, tag in SRC.items():
    im = ImageOps.exif_transpose(Image.open(next(B.glob(f'*{tag}*')))).convert('RGB')
    im.thumbnail((1600, 1600), Image.LANCZOS)
    im.save(OUT / f'{name}.jpg', 'JPEG', quality=80, optimize=True, progressive=True)
    t = im.copy(); t.thumbnail((640, 640), Image.LANCZOS)
    t.save(OUT / f'{name}-sm.jpg', 'JPEG', quality=78, optimize=True, progressive=True)
    print(name, im.size)
