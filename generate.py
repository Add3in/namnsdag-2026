from PIL import Image, ImageDraw, ImageFont
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import json
import os

# ===== Data =====

with open("full.json", "r", encoding="utf-8") as f:
    DB = json.load(f)

MONTHS = [
    "",
    "januari",
    "februari",
    "mars",
    "april",
    "maj",
    "juni",
    "juli",
    "augusti",
    "september",
    "oktober",
    "november",
    "december",
]

WEEKDAYS = [
    "Måndag",
    "Tisdag",
    "Onsdag",
    "Torsdag",
    "Fredag",
    "Lördag",
    "Söndag",
]


def load_font(size):
    return ImageFont.truetype("DejaVuSans.ttf", size)


def create_image(target_date):
    mm = f"{target_date.month:02d}"
    dd = f"{target_date.day:02d}"

    key = f"{mm}-{dd}"

    item = DB.get(
        key,
        {
            "namnsdag": [],
            "temadag": []
        }
    )

    namn = " & ".join(item.get("namnsdag", []))

    date_text = (
        f"{WEEKDAYS[target_date.weekday()]} "
        f"{target_date.day} "
        f"{MONTHS[target_date.month]}"
    )

    namn_text = f"Namnsdag: {namn}"

    img = Image.new("RGB", (1920, 1080), "#4169E1")
    draw = ImageDraw.Draw(img)

    draw.ellipse(
        (360, 120, 1560, 960),
        fill="#5FA8FF",
        outline="white",
        width=10
    )

    font_date = load_font(100)
    font_name = load_font(70)

    date_bbox = draw.textbbox((0, 0), date_text, font=font_date)
    name_bbox = draw.textbbox((0, 0), namn_text, font=font_name)

    date_width = date_bbox[2] - date_bbox[0]
    name_width = name_bbox[2] - name_bbox[0]

    center_x = 960
    center_y = 540

    draw.text(
        (center_x - date_width // 2, center_y - 80),
        date_text,
        fill="white",
        font=font_date
    )

    draw.text(
        (center_x - name_width // 2, center_y + 20),
        namn_text,
        fill="white",
        font=font_name
    )

    version = target_date.strftime("%Y%m%d")
    filename = f"namnsdag-2026_v{version}.png"

    print(f"Creating: {filename}")

    img.save(filename)


# ===== Startdatum =====

run_date = os.environ.get("RUN_DATE")

if run_date:
    base_date = datetime.strptime(run_date, "%Y-%m-%d")
else:
    base_date = datetime.now(ZoneInfo("Europe/Stockholm"))

print(f"Base date: {base_date.strftime('%Y-%m-%d')}")

# ===== Skapa idag + imorgon =====

create_image(base_date)

tomorrow = base_date + timedelta(days=1)
create_image(tomorrow)

print("Done.")
