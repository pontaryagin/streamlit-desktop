from pathlib import Path
import argparse
from PIL import Image, ImageDraw, ImageFont

SIZES = [256, 128, 64, 48, 32, 16]

def make_from_image(src_path: Path, out_path: Path):
    img = Image.open(src_path).convert("RGBA")
    # Ensure largest size for ICO container
    base = img.resize((256, 256), Image.LANCZOS)
    base.save(out_path, format="ICO", sizes=[(s, s) for s in SIZES])
    print(f"Saved icon: {out_path}")

def make_from_text(text: str, out_path: Path, bg: str, fg: str):
    base = Image.new("RGBA", (256, 256), bg)
    draw = ImageDraw.Draw(base)
    # Try common Windows font, fallback to default
    try:
        font = ImageFont.truetype("C:\\Windows\\Fonts\\segoeui.ttf", 140)
    except Exception:
        font = ImageFont.load_default()
    # compute text size: prefer ImageDraw.textbbox, fallback to font.getsize or font.getmask
    try:
        bbox = draw.textbbox((0, 0), text, font=font)
        w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    except Exception:
        try:
            w, h = font.getsize(text)
        except Exception:
            mask = font.getmask(text)
            w, h = mask.size

    x = int((256 - w) / 2)
    y = int((256 - h) / 2 - 10)
    draw.text((x, y), text, font=font, fill=fg)
    base.save(out_path, format="ICO", sizes=[(s, s) for s in SIZES])
    print(f"Saved icon: {out_path}")

def main():
    p = argparse.ArgumentParser(description="Create app.ico (multi-size).")
    p.add_argument("--src", type=Path, help="Source image (png/jpg) to convert")
    p.add_argument("--text", type=str, help="Generate icon with text (e.g. 'SD')")
    p.add_argument("--bg", default="#0078D7", help="Background color (hex)")
    p.add_argument("--fg", default="#ffffff", help="Foreground/text color (hex)")
    p.add_argument("--out", type=Path, default=Path(__file__).resolve().parents[1] / "app.ico",
                   help="Output .ico path (default: project root app.ico)")
    args = p.parse_args()

    out_path = args.out.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if args.src:
        if not args.src.exists():
            raise SystemExit(f"Source not found: {args.src}")
        make_from_image(args.src, out_path)
    elif args.text:
        make_from_text(args.text, out_path, args.bg, args.fg)
    else:
        raise SystemExit("Specify --src or --text")

if __name__ == "__main__":
    main()