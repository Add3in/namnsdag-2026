from PIL import Image, ImageDraw, ImageFont
from datetime import datetime
from zoneinfo import ZoneInfo
import json
import os

# ===== Datum =====

run_date = os.environ.get("RUN_DATE")

if run_date:
    now = datetime.strptime(run_date, "%Y-%m-%d")
else:
    # Fallback om RUN_DATE saknas
    now = datetime.now(ZoneInfo("Europe/Stockholm"))

print(f"Using date: {now.strftime('%Y-%m-%d')}")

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

# ===== Typsnitt =====

def load_font(size):
    return ImageFont.truetype("DejaVuSans.ttf", size)

# ===== Bild =====

def generate_image():
    month = f"{now.month:02d}"
    day = f"{now.day:02d}"

    key = f"{month}-{day}"

    date_text = (
        f"{WEEKDAYS[now.weekday()]} "
        f"{int(day)} "
        f"{MONTHS[now.month]}"
    )

    item = DB.get(
        key,
        {
            "namnsdag": [],
            "temadag": []
        }
    )

    names = " & ".join(item.get("namnsdag", []))

    name_text = f"Namnsdag: {names}"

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

    bbox_date = draw.textbbox(
        (0, 0),
        date_text,
        font=font_date
    )

    bbox_name = draw.textbbox(
        (0, 0),
        name_text,
        font=font_name
    )

    date_width = bbox_date[2] - bbox_date[0]
    name_width = bbox_name[2] - bbox_name[0]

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
        name_text,
        fill="white",
        font=font_name
    )

    version = now.strftime("%Y%m%d")
    filename = f"namnsdag-2026_v{version}.png"

    print(f"Creating: {filename}")

    img.save(filename)

    print("Image generated successfully")

if __name__ == "__main__":
    generate_image()
