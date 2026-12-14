"""
The Karma House - QR Code Generator
Generates high-resolution standard and branded QR codes for guest signage.

Targets:
- Wi-Fi (karma_wifi_qr): SSID KarmaHGuest / WPA
- Website (karma_website_qr): https://thekarmahouse.org
- Google Reviews (karma_review_qr): Direct Google Reviews popup
- Save Kratom Colorado (karma_kratom_qr): https://www.protectkratom.org/colorado
"""

import argparse
import os
import sys

WIFI_SSID = "KarmaHGuest"
WIFI_PASSWORD = "KarmaTea2026!"
WIFI_AUTH = "WPA"
WEBSITE_URL = "https://thekarmahouse.org"
REVIEW_URL = (
    "https://www.google.com/search?q=the+karma+house"
    "&rlz=1C1GCEA_enUS1138US1138&oq=the+karma+house"
    "&gs_lcrp=EgZjaHJvbWUqCggAEAAY4wIYgAQyCggAEAAY4wIYgAQyEAgBEC4YrwEYxwEYgAQYjgUyBwgCEAAYgAQyBwgDEAAYgAQyBwgEEAAYgAQyBwgFEAAYgAQyBwgGEAAYgAQyCAgHEAAYFhgeMggICBAAGBYYHjIICAkQABgWGB7SAQg0NjI5ajBqNKgCAbACAfEF6pj0nNfCmanxBeqY9JzXwpmp"
    "&sourceid=chrome&source=chrome.ob&ie=UTF-8"
    "#lrd=0x876b8753cd9737f3:0x74b26ca762433549,3,,,,"
)
KRATOM_URL = "https://www.protectkratom.org/colorado"
SOURCE_AVIF = "karma_house_logo_source.avif"
DEFAULT_LOGO = "karma_logo.png"


def ensure_logo_png(Image):
    """Return path to karma_logo.png, converting SOURCE_AVIF if needed."""
    if not os.path.exists(DEFAULT_LOGO) and os.path.exists(SOURCE_AVIF):
        try:
            im = Image.open(SOURCE_AVIF)
            im.save(DEFAULT_LOGO, "PNG")
        except Exception as e:
            print(f"[!] Warning converting AVIF: {e}")
    return DEFAULT_LOGO if os.path.exists(DEFAULT_LOGO) else None


def generate_qr_bundle(prefix, payload, logo_file, qrcode_mod, SvgPathImage, Image, ImageDraw):
    """Generate standard PNG, vector SVG, and center-logo branded PNG for a payload."""
    print(f"[+] Generating {prefix} for payload: {payload}")

    qr = qrcode_mod.QRCode(
        version=None,
        error_correction=qrcode_mod.constants.ERROR_CORRECT_H,
        box_size=20,
        border=4,
    )
    qr.add_data(payload)
    qr.make(fit=True)

    # 1. Standard High-Res PNG
    img = qr.make_image(fill_color="#111827", back_color="#ffffff")
    png_path = f"{prefix}.png"
    img.save(png_path)
    print(f"[+] Saved Standard PNG: {os.path.abspath(png_path)}")

    # 2. Vector SVG
    svg_qr = qrcode_mod.QRCode(
        version=None,
        error_correction=qrcode_mod.constants.ERROR_CORRECT_H,
        box_size=20,
        border=4,
        image_factory=SvgPathImage,
    )
    svg_qr.add_data(payload)
    svg_qr.make(fit=True)
    svg_img = svg_qr.make_image()
    svg_path = f"{prefix}.svg"
    svg_img.save(svg_path)
    print(f"[+] Saved Vector SVG: {os.path.abspath(svg_path)}")

    # 3. Branded QR with Center Logo (if logo exists)
    if logo_file and os.path.exists(logo_file):
        qr_branded = qr.make_image(fill_color="#111827", back_color="#ffffff").convert("RGBA")
        logo = Image.open(logo_file).convert("RGBA")

        qr_w, _ = qr_branded.size
        logo_size = int(qr_w * 0.24)
        logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)

        mask = Image.new("L", (logo_size, logo_size), 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, logo_size, logo_size), fill=255)

        # White protective halo ring behind center logo to guarantee scan reliability
        pad = 8
        bg_size = logo_size + pad * 2
        bg_circle = Image.new("RGBA", (bg_size, bg_size), (255, 255, 255, 0))
        bg_draw = ImageDraw.Draw(bg_circle)
        bg_draw.ellipse((0, 0, bg_size, bg_size), fill=(255, 255, 255, 255))

        pos_x = (qr_w - bg_size) // 2
        pos_y = (qr_w - bg_size) // 2
        qr_branded.paste(bg_circle, (pos_x, pos_y), bg_circle)

        logo_pos_x = (qr_w - logo_size) // 2
        logo_pos_y = (qr_w - logo_size) // 2
        qr_branded.paste(logo, (logo_pos_x, logo_pos_y), mask)

        branded_path = f"{prefix}_branded.png"
        qr_branded.save(branded_path)
        print(f"[+] Saved Branded QR with Center Logo: {os.path.abspath(branded_path)}")


def main():
    parser = argparse.ArgumentParser(description="The Karma House QR Code Generator")
    parser.add_argument(
        "--only",
        choices=["wifi", "website", "review", "kratom", "all"],
        default="all",
        help="Generate a specific QR set or all sets (default: all)",
    )
    args = parser.parse_args()

    try:
        import qrcode
        from qrcode.image.svg import SvgPathImage
        from PIL import Image, ImageDraw
    except ImportError:
        print("[-] Missing required libraries. Run: pip install \"qrcode[pil]\" pillow")
        sys.exit(1)

    targets = {
        "wifi": ("karma_wifi_qr", f"WIFI:T:{WIFI_AUTH};S:{WIFI_SSID};P:{WIFI_PASSWORD};;"),
        "website": ("karma_website_qr", WEBSITE_URL),
        "review": ("karma_review_qr", REVIEW_URL),
        "kratom": ("karma_kratom_qr", KRATOM_URL),
    }

    logo_file = ensure_logo_png(Image)
    selected = list(targets.keys()) if args.only == "all" else [args.only]
    for key in selected:
        prefix, payload = targets[key]
        generate_qr_bundle(prefix, payload, logo_file, qrcode, SvgPathImage, Image, ImageDraw)


if __name__ == "__main__":
    main()
