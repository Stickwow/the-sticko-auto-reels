
import os
import math
import numpy as np
import imageio.v2 as imageio
from PIL import Image, ImageDraw, ImageFont

WIDTH = 720
HEIGHT = 1280
FPS = 20
DURATION = 8

os.makedirs("output", exist_ok=True)

def make_frame(t):
    img = Image.new("RGB", (WIDTH, HEIGHT), "#A8AB96")
    d = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 38)
        small = ImageFont.truetype("DejaVuSans-Bold.ttf", 25)
    except OSError:
        font = ImageFont.load_default()
        small = font

    # Background
    d.rectangle((0, 1030, WIDTH, HEIGHT), fill="#777B69")

    # Comedy title
    d.text((35, 45), "STICKO: WIFI HUNTER", font=font, fill="black")

    # WiFi signal
    signal_x, signal_y = 565, 250
    for radius in (65, 110, 155):
        d.arc(
            (signal_x-radius, signal_y-radius,
             signal_x+radius, signal_y+radius),
            220, 320, fill="white", width=13
        )
    d.ellipse((555, 240, 575, 260), fill="white")

    # Character movement
    bounce = int(math.sin(t * 9) * 8)
    cx = 330 + int(math.sin(t * 1.5) * 90)
    head_y = 400 + bounce

    # Legs and shoes
    d.line((cx-25, 800, cx-65, 1000), fill="black", width=17)
    d.line((cx+25, 800, cx+75, 1000), fill="black", width=17)
    d.ellipse((cx-105, 985, cx-30, 1025), fill="black")
    d.ellipse((cx+40, 985, cx+125, 1025), fill="black")

    # Arms
    phone_x = cx + 160
    phone_y = 390 - int(min(t, 4) * 35)

    d.line((cx-55, 560, cx-145, 690), fill="black", width=15)
    d.line((cx+55, 560, phone_x, phone_y), fill="black", width=15)

    # Hoodie
    d.rounded_rectangle(
        (cx-95, 485+bounce, cx+95, 820+bounce),
        radius=35, fill="#D9C29A", outline="black", width=8
    )

    # Backpack
    d.rounded_rectangle(
        (cx-120, 530+bounce, cx-80, 730+bounce),
        radius=15, fill="#343434", outline="black", width=5
    )

    # Head
    d.ellipse(
        (cx-90, head_y-90, cx+90, head_y+90),
        fill="black"
    )

    # Big expressive eyes
    eye_shift = 0 if t < 6 else 12
    d.ellipse(
        (cx-60, head_y-35, cx-10, head_y+25),
        fill="white"
    )
    d.ellipse(
        (cx+10, head_y-35, cx+60, head_y+25),
        fill="white"
    )
    d.ellipse(
        (cx-40+eye_shift, head_y-15,
         cx-20+eye_shift, head_y+10),
        fill="black"
    )
    d.ellipse(
        (cx+30+eye_shift, head_y-15,
         cx+50+eye_shift, head_y+10),
        fill="black"
    )

    # Phone in raised hand
    d.rounded_rectangle(
        (phone_x-35, phone_y-65, phone_x+35, phone_y+65),
        radius=12, fill="#222222", outline="white", width=5
    )

    # Battery display
    if t < 6:
        battery = "10%"
        battery_color = "#35DD65"
    elif t < 7:
        battery = "1%"
        battery_color = "#FF3333"
    else:
        battery = "0%"
        battery_color = "#FF3333"

    d.text(
        (phone_x-25, phone_y-10),
        battery, font=small, fill=battery_color
    )

    # Punchline
    if t < 2:
        caption = "WHERE IS THE WIFI?!"
    elif t < 5:
        caption = "FOUND THE SIGNAL!"
    elif t < 7:
        caption = "JUST ONE MORE SECOND!"
    else:
        caption = "BATTERY DEAD! 😂"

    box = d.textbbox((0, 0), caption, font=font)
    text_width = box[2] - box[0]
    d.rounded_rectangle(
        (20, 1080, 700, 1170),
        radius=20, fill="white"
    )
    d.text(
        ((WIDTH-text_width)//2, 1100),
        caption, font=font, fill="black"
    )

    return np.array(img)

def main():
    output_file = "output/sticko_wifi_hunter.mp4"

    writer = imageio.get_writer(
        output_file,
        fps=FPS,
        codec="libx264",
        pixelformat="yuv420p",
        macro_block_size=16
    )

    try:
        total_frames = FPS * DURATION
        for frame_number in range(total_frames):
            t = frame_number / FPS
            writer.append_data(make_frame(t))
    finally:
        writer.close()

    print("SUCCESS! Sticko video created:", output_file)

if __name__ == "__main__":
    main()
