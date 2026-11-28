"""Create small web-friendly copies of the card images.

Run from the repo root after adding or changing cards:

    python3 make_thumbs.py

For every image in a card folder (e.g. "Jeremy Lin/Slide1.jpeg") this writes
"thumbs/Jeremy Lin/Slide1.webp". The gallery shows the thumbnails and only
loads the full-size original when a card is opened in the viewer.

Requires Pillow:  pip install pillow
"""

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "thumbs"
WIDTH = 700  # px; rows show cards up to ~343px wide, so this is sharp on 2x screens
QUALITY = 80
EXTENSIONS = {".jpg", ".jpeg", ".png"}


def main():
    made = skipped = 0
    for folder in sorted(p for p in ROOT.iterdir() if p.is_dir()):
        if folder.name.startswith(".") or folder == OUT:
            continue
        for src in sorted(folder.iterdir()):
            if src.suffix.lower() not in EXTENSIONS:
                continue
            dest = OUT / folder.name / (src.stem + ".webp")
            if dest.exists() and dest.stat().st_mtime >= src.stat().st_mtime:
                skipped += 1
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            with Image.open(src) as im:
                im = im.convert("RGB")
                height = round(im.height * WIDTH / im.width)
                im.resize((WIDTH, height), Image.LANCZOS).save(
                    dest, "WEBP", quality=QUALITY, method=6
                )
            made += 1
            print(f"{src.relative_to(ROOT)} -> {dest.relative_to(ROOT)}")
    print(f"Done: {made} created, {skipped} already up to date.")


if __name__ == "__main__":
    main()
