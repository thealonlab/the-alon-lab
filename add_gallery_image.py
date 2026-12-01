"""Add a photo to the top of the gallery.

Usage:
    python3 add_gallery_image.py path/to/photo.jpg "Your Caption Here"

What it does:
  1. Copies the full-size original into gallery/originals/ (kept in the repo,
     but not published on the website).
  2. Saves a web-sized copy (max 2000 px, JPEG) into gallery/. This also
     removes photo metadata such as GPS location.
  3. Adds the photo as the first entry in _data/gallery.yml.

Requires Pillow:  python3 -m pip install Pillow
"""
import json
import os
import shutil
import sys

from PIL import Image, ImageOps

MAX_SIZE = 2000      # longest side, in pixels
JPEG_QUALITY = 85

ROOT = os.path.dirname(os.path.abspath(__file__))
GALLERY_DIR = os.path.join(ROOT, "gallery")
ORIGINALS_DIR = os.path.join(GALLERY_DIR, "originals")
DATA_FILE = os.path.join(ROOT, "_data", "gallery.yml")


def make_web_copy(src, dest):
    """Save a resized, metadata-free JPEG copy of src at dest."""
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im)          # apply phone rotation
        if im.mode != "RGB":
            background = Image.new("RGB", im.size, "white")
            im = im.convert("RGBA")
            background.paste(im, mask=im.getchannel("A"))
            im = background
        im.thumbnail((MAX_SIZE, MAX_SIZE), Image.LANCZOS)
        im.save(dest, "JPEG", quality=JPEG_QUALITY, optimize=True, progressive=True)


def add_to_data_file(image, caption):
    with open(DATA_FILE) as f:
        lines = f.readlines()
    # Insert after the leading comment block, before the first entry.
    first_entry = next((i for i, l in enumerate(lines) if l.startswith("- ")), len(lines))
    # json.dumps produces a valid YAML double-quoted string (handles quotes, colons, etc.)
    lines[first_entry:first_entry] = [
        f"- image: {json.dumps(image)}\n",
        f"  caption: {json.dumps(caption)}\n",
    ]
    with open(DATA_FILE, "w") as f:
        f.writelines(lines)


def main():
    if len(sys.argv) != 3:
        print('Usage: python3 add_gallery_image.py path/to/photo.jpg "Your Caption Here"')
        sys.exit(1)
    src, caption = sys.argv[1], sys.argv[2]
    if not os.path.isfile(src):
        sys.exit(f"Error: {src} not found.")

    os.makedirs(ORIGINALS_DIR, exist_ok=True)
    name = os.path.basename(src)
    stem = os.path.splitext(name)[0]

    original = os.path.join(ORIGINALS_DIR, name)
    if os.path.abspath(src) != os.path.abspath(original):
        shutil.copy2(src, original)

    web = os.path.join(GALLERY_DIR, stem + ".jpg")
    make_web_copy(original, web)
    # If the photo was dropped straight into gallery/ (e.g. a .png), remove that big copy.
    if os.path.abspath(src) != os.path.abspath(web) and os.path.dirname(os.path.abspath(src)) == GALLERY_DIR:
        os.remove(src)

    rel = os.path.relpath(web, ROOT).replace(os.sep, "/")
    add_to_data_file(rel, caption)
    kb = os.path.getsize(web) // 1024
    print(f"Done! Added '{caption}' ({rel}, {kb} KB) as the first photo in _data/gallery.yml")
    print(f"Original kept at {os.path.relpath(original, ROOT)}")


if __name__ == "__main__":
    main()
