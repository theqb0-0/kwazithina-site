#!/usr/bin/env python3
"""One-off: crops the chosen Drive photos into the named photo slots (13 Dec 2026)."""
import sys
from pathlib import Path
from PIL import Image, ImageOps
B = Path('/tmp/claude-tool-results/5d2db3e1-030d-5e2a-8e06-50f551f7f52b')
def f(tag): return next(B.glob(f'*{tag}*'))
OUT = Path(__file__).resolve().parent.parent / 'site/assets/photos'
COV = Path(__file__).resolve().parent.parent / 'site/assets/covers'
OUT.mkdir(parents=True, exist_ok=True); COV.mkdir(parents=True, exist_ok=True)

def crop(src, ratio, fx=0.5, fy=0.5, box=None):
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    if box:  # fractions l,t,r,b
        w, h = im.size; im = im.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h)))
    if ratio:
        w, h = im.size
        if w / h > ratio:
            nw = int(h * ratio); x = int((w - nw) * fx); im = im.crop((x, 0, x + nw, h))
        else:
            nh = int(w / ratio); y = int((h - nh) * fy); im = im.crop((0, y, w, y + nh))
    return im

def save(im, name, maxw=1800, folder=OUT, q=80):
    im.thumbnail((maxw, maxw), Image.LANCZOS)
    im.save(folder / f'{name}.jpg', 'JPEG', quality=q, optimize=True, progressive=True)
    print(name, im.size)

P = {
 'signing_smile': 'gl2mld' if False else '9y3q7o',  # WA0042 Nomawele signing, man in wheelchair
 'hall': 'szzg99',            # full auditorium standing
 'tea_portrait': '7uji8q',    # WA0023 portrait in tea field
 'tea_crouch': 'zio283',      # WA0017 crouched in tea field (wide)
 'portrait_navy': 'dxy54m',   # Nomawele portrait, yellow backdrop
 'three_dress': 'gl2mld',     # WA0113 three in traditional dress
 'women_banner': 'n0e5ya',    # Funda Mpondo women at banner
 'panel': 'uzyjmf',           # WA0052 festival panel
 'hands_sign': 'n1s6bb',      # WA0105 hands signing
 'sign_man': 'ibd0er',        # signing with man in navy blazer
 'stand': 'y5lrxx',           # WA0104 book stand
 'bys_table': 'xjpeh8',       # Bank Your Story on table
 'gala_speaker': 'tor3s5',    # speaker in yellow, dinner
 'two_women_yellow': 'ik8ms3',# two women, yellow backdrop
 'learners': 'v72nlo',        # learners in auditorium
 'kids_books': 'lbrbm2',      # Nomawele with kids holding books
 'kid_book': 'wts4ff',        # one kid with book
 'performers': 'ri9skp',      # performers
 'writing_board': '3n398y',   # man writing on board
 'group_sky': 'et3lpf',       # group under blue sky
 'women_backdrop': 'youkrw',  # women at International festival backdrop
 'radio': 'h1jv7c',           # radio interview
 'stall': 'zawg4x',           # KTP stall
 'resource_centre': '55icbo', # venue entrance
 'banner_setup': 'x7p9qw',    # setting up banner
 'camera': '0m3wpx',          # camera viewfinder
 'yellow_dress': '99za95',    # yellow dress, Play Your Part
 'hiking': 'spzpis',          # hiking with Bank Your Story
 'awards_stage': 'v4jjw3',    # awards stage
 'handing_book': '4xm219',    # WA0043 handing Bank Your Story
 'forest': 'rv4t7v',          # seated in forest
 'with_man_books': 'sfroip',  # WA0107 Nomawele with man at stand
 'zag_imivila': 'cgseid',     # two book covers on table
 'ovulating': 'mrmpbm',       # I'm Not in Love cover
}
S = {k: f(v) for k, v in P.items()}

# Home mosaic
save(crop(S['signing_smile'], 1, fx=0.25), 'home-1', 1000)
save(crop(S['hall'], 1, fy=0.7), 'home-2', 1000)
save(crop(S['tea_portrait'], 0.78, fx=0.52), 'home-3', 1200)
# Founder
save(crop(S['tea_crouch'], 16/9, fy=0.3), 'founder-wide', 2000)
save(crop(S['portrait_navy'], 4/5, fy=0.15), 'author-nomawele', 1400)
# Sections
save(crop(S['three_dress'], 4/5, fy=0.35), 'about', 1400)
save(crop(S['women_banner'], 4/3, fy=0.55), 'funda-mpondo', 1600)
save(crop(S['hands_sign'], 4/5, fx=0.45), 'publish', 1400)
save(crop(S['stand'], 4/3, fy=0.55), 'books', 1400)
save(crop(S['gala_speaker'], 4/3, fx=0.55), 'lit-gala', 1600)
save(crop(S['two_women_yellow'], 4/3, fy=0.2), 'lit-gala-2', 1400)
save(crop(S['learners'], 4/3), 'esigela', 1600)
save(crop(S['kids_books'], 4/3, fx=0.5), 'atabi', 1600)
# Page banners (wide, sit behind a colour wash)
save(crop(S['sign_man'], 2.4, fy=0.3), 'publish-hero', 2000)
save(crop(S['bys_table'], 2.4, fy=0.35), 'books-hero', 2000)
save(crop(S['writing_board'], 2.4, fy=0.35), 'authors-hero', 2000)
save(crop(S['performers'], 2.4, fy=0.45), 'initiatives-hero', 2000)
save(crop(S['kid_book'], 2.4, fy=0.5), 'atabi-hero', 2000)
save(crop(S['panel'], 2.4, box=(0, 0.42, 1, 1), fy=0.55), 'funda-hero', 2000)
save(crop(S['hall'], 2.4, fy=0.75), 'esigela-hero', 2000)
save(crop(S['gala_speaker'], 2.4, fy=0.4), 'gala-hero', 2000)
save(crop(S['group_sky'], 2.4, fy=0.3), 'about-hero', 2000)
save(crop(S['women_backdrop'], 2.4, fy=0.55), 'gallery-hero', 2000)
save(crop(S['radio'], 2.4, fy=0.35), 'news-hero', 2000)
save(crop(S['stall'], 2.4, fy=0.15), 'contact-hero', 2000)
save(crop(S['resource_centre'], 2.4, fy=0.4), 'privacy-hero', 2000)
# Moving photo strip
reel = ['banner_setup', 'stall', 'three_dress', 'camera', 'hiking', 'awards_stage', 'handing_book', 'forest']
for i, k in enumerate(reel, 1):
    box = (0, 0.08, 1, 1) if k == 'yellow_dress' else None
    save(crop(S[k], 4/3, fy=0.35, box=box), f'reel-{i}', 900)
# Covers cut from photos of new titles
save(crop(S['zag_imivila'], None, box=(0.09, 0.06, 0.57, 0.96)), 'zagqotsa-iincwadi', 900, COV, 85)
save(crop(S['zag_imivila'], None, box=(0.595, 0.13, 0.965, 0.77)), 'imivila-yemphilo', 900, COV, 85)
save(crop(S['ovulating'], None, box=(0.13, 0.1, 0.81, 0.88)), 'im-not-in-love-but-ovulating', 900, COV, 85)
save(crop(S['bys_table'], None, box=(0.505, 0.055, 0.78, 0.65)), 'bank-your-story', 900, COV, 85)
