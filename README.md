# The Karma House - Wi-Fi, Website & Advocacy Signage System

High-contrast, brand-integrated, print-ready signage and interactive display cards for **The Karma House Kava & Community Lounge**.

---

## 📶 Signage Targets & Credentials

| Sign View | Plaque Label | Target / Value |
| :--- | :--- | :--- |
| **📶 Wi-Fi** | `WIFI:` / `PASS:` | **`KarmaHGuest`** / **`KarmaTea2026!`** (WPA2/WPA3) |
| **🌐 Website** | `WEBSITE:` | **`https://thekarmahouse.org`** |
| **⭐ Google Reviews** | `REVIEWS:` | **Direct Google Reviews Popup (`The Karma House`)** |
| **🌿 Save Kratom** | `ADVOCACY:` | **`https://www.protectkratom.org/colorado`** |

---

## 🚀 Live Display & Options

`index.html` uses direct local PNG QR assets for instant rendering across iOS Safari, Android, and desktop browsers (built via `build_clean_index.py` + `generate_qr.py`):

1. **Option Switcher** (also supports direct URL query links like `?view=kratom`, `?view=review`, `?view=web`, `?view=wifi`):
   * **📶 Wi-Fi** (`?view=wifi`): Displays the guest Wi-Fi QR code with `KarmaHGuest` and `KarmaTea2026!` copy buttons.
   * **🌐 TheKarmaHouse.org** (`?view=web`): Displays the official website QR code for events, menu, and community info.
   * **⭐ Google Reviews** (`?view=review`): Displays the direct Google Reviews QR code and quick action button.
   * **🌿 Save Kratom** (`?view=kratom`): Displays the Colorado kratom advocacy QR code (`ProtectKratom.org/colorado`) and quick action button.

2. **Common Print & Frame Sizes**:
   * **4" × 6"**: Standard photo / table frame size with a dashed cut outline on standard 8.5" × 11" paper.
   * **5" × 7"**: Tabletop portrait frame size with a dashed cut outline.
   * **8.5" × 11"**: Full-sheet sign for counter easel or wall display.

---

## 🖨️ Printing Instructions

1. Open `index.html` (or the live Cloudflare Pages URL) in any browser.
2. Select your desired sign: **Wi-Fi**, **TheKarmaHouse.org**, **Google Reviews**, or **Save Kratom**.
3. Select your frame size: **4" × 6"**, **5" × 7"**, or **8.5" × 11"**.
4. Click **Print** (or press `Ctrl + P`).
5. In print settings, ensure paper is set to **Letter** and scale is **100% (Actual size)**.
6. Cut along the dashed border with scissors and slide directly into your frame.

---

## 🔄 Updating the Save Kratom URL

If The Karma House provides a specific local petition or campaign URL later:

1. Update `KRATOM_URL` in `generate_qr.py` and run `python generate_qr.py --only kratom`.
2. Update the plaque label/URL, footer link, and `scanHint` in `build_clean_index.py` and run `python build_clean_index.py`.

---

## ☁️ Cloudflare Pages Deployment

To host or manage this live on Cloudflare Pages connected to GitHub:

1. In the **Cloudflare Dashboard**, navigate to **Compute (Workers & Pages)** > **Pages**.
2. Click **Connect to Git** and select `RamonRiosJr/the_karma_house_wifi_qr`.
3. Set **Framework preset** to `None` (Static HTML).
4. Set **Build output directory** to `/` (leave blank or root).
5. Click **Save and Deploy**.
