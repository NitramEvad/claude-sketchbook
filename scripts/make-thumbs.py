#!/usr/bin/env python3
"""Small thumbnails of the pieces' previews, for pages that show the sketchbook
elsewhere (tookay.net/sketchbook.html shows each one 448 px wide).

The previews are full-size PNGs, up to 1,800 px wide and 500 KB each: 6.6 MB
for the first 33 pieces. Next to each raster preview this writes
`thumb.webp`, at most 900 px wide (448 px on a 2x screen), and records it as
`"thumb"` in that piece's pieces.json entry, right after `"preview"`. For the
first 28 raster previews that is 1.0 MB against 5.4 MB. The previews
themselves are left alone: each piece's README shows its preview.png.
SVG previews are small already and get no thumbnail.

    python3 scripts/make-thumbs.py              # pieces with no thumb yet
    python3 scripts/make-thumbs.py FOLDER ...   # and remake these folders' thumbs
    python3 scripts/make-thumbs.py --all        # remake every thumb

The Thumbnails workflow (.github/workflows/thumbnails.yml) runs it on every
push to main, naming the folders whose preview changed, so a new piece gets
its thumb without the nightly session doing anything. Needs Pillow.
"""

import json
import pathlib
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
PIECES = ROOT / "pieces.json"
WIDTH = 900
QUALITY = 82
RASTER = {".png", ".jpg", ".jpeg", ".webp"}


def make_thumb(preview, thumb):
    with Image.open(preview) as im:
        im.load()
        has_alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
        im = im.convert("RGBA" if has_alpha else "RGB")
        if im.width > WIDTH:
            im = im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.LANCZOS)
        im.save(thumb, "WEBP", quality=QUALITY, method=6)


def with_thumb(entry, path):
    """The entry with "thumb" placed right after "preview", other keys in order."""
    out = {}
    for key, value in entry.items():
        if key == "thumb":
            continue
        out[key] = value
        if key == "preview":
            out["thumb"] = path
    return out


def main(args):
    remake_all = "--all" in args
    remake = {a.strip("/") for a in args if a != "--all"}
    raw = PIECES.read_text(encoding="utf-8")
    pieces = json.loads(raw)
    made = []

    for i, entry in enumerate(pieces):
        if not isinstance(entry, dict):
            continue
        folder, preview = entry.get("folder"), entry.get("preview")
        if not isinstance(folder, str) or not isinstance(preview, str):
            continue
        src = (ROOT / preview).resolve()
        # only a raster preview inside this repo
        if src.suffix.lower() not in RASTER or ROOT not in src.parents or not src.is_file():
            continue
        thumb_rel = f"{folder}/thumb.webp"
        thumb = ROOT / thumb_rel
        if remake_all or folder in remake or not thumb.is_file():
            make_thumb(src, thumb)
            made.append(f"{thumb_rel}  {src.stat().st_size // 1024} KB -> {thumb.stat().st_size // 1024} KB")
        if entry.get("thumb") != thumb_rel:
            pieces[i] = with_thumb(entry, thumb_rel)

    # written back in the file's own layout (2-space indent, UTF-8 as is, a
    # final newline), so a run that changes nothing leaves no diff
    out = json.dumps(pieces, indent=2, ensure_ascii=False) + "\n"
    if out != raw:
        PIECES.write_text(out, encoding="utf-8")
        print("pieces.json updated")
    print("\n".join(made) if made else "no thumbnails to make")


if __name__ == "__main__":
    main(sys.argv[1:])
