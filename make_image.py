"""Draw the make.fun news-image-20261125 competition entry.

Outputs entry.png: a 1024x1024 flat newspaper-infographic style image
covering the world news of Wednesday 25 November 2026.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 234)      # warm off-white
NAVY = (20, 33, 61)        # dark navy
RED = (192, 57, 43)        # red accent
CREAM = (247, 243, 234)    # off-white text on navy
GREY = (154, 160, 166)     # tanker silhouette
DARKGREY = (122, 128, 136)
SEA = (36, 52, 77)         # dark sea band
FLAME = (224, 82, 45)      # orange-red flame
FLAME2 = (243, 156, 60)    # lighter flame
SMOKE = (143, 160, 168)    # grey smoke
MINE = (80, 84, 92)        # naval mine
GREYFUR = (88, 94, 101)     # funnel

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
F_REG = FONT_DIR + "DejaVuSans.ttf"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def F(size, bold=True):
    return ImageFont.truetype(F_BOLD if bold else F_REG, size)


def draw_text(text, f, x, top, fill, center=False):
    x0, y0, x1, y1 = f.getbbox(text)
    w, h = x1 - x0, y1 - y0
    if center:
        x = x - w / 2.0
        top = top - h / 2.0
    d.text((x, top), text, font=f, fill=fill, anchor="lt")


def wrap(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if not cur or f.getlength(trial) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def rect(x0, y0, x1, y1, fill=None, outline=None, width=2):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- header
rect(0, 0, W, 130, fill=NAVY)
draw_text("25 NOVEMBER 2026", F(88, True), W // 2, 46, CREAM, center=True)
draw_text("WEDNESDAY - THE WORLD IN ONE DAY", F(30, True), W // 2, 96, CREAM, center=True)

# ---------------------------------------------------------------- lead panel
rect(0, 130, W, 460, outline=NAVY, width=2)

# drawn scene on the left half of the lead panel
rect(0, 300, 512, 380, fill=SEA)  # dark sea band
d.polygon([(30, 378), (30, 350), (140, 328), (390, 328), (432, 350), (432, 378)],
          fill=GREY)  # tanker hull
rect(150, 294, 210, 328, fill=DARKGREY)  # stern superstructure
rect(205, 258, 231, 292, fill=GREYFUR)  # funnel
d.polygon([(440, 352), (414, 306), (446, 306), (440, 212)], fill=FLAME)  # flame
d.polygon([(440, 352), (430, 322), (440, 322), (435, 288), (440, 288), (438, 266)],
          fill=FLAME2)  # inner flame
d.ellipse([300, 180, 348, 216], fill=SMOKE)
d.ellipse([238, 146, 284, 182], fill=SMOKE)
d.ellipse([380, 150, 424, 188], fill=SMOKE)
d.ellipse([85, 354, 105, 374], fill=MINE)
d.ellipse([90, 359, 100, 369], fill=(50, 54, 60))

# headline text on the right half of the lead panel
draw_text("MIDDLE EAST - ENERGY", F(22, True), 530, 172, RED)
draw_text("STRAIT OF HORMUZ", F(42, True), 530, 212, NAVY)
body = "Two oil tankers strike naval mines, explode and burn, Iran's Revolutionary Guard says."
for i, line in enumerate(wrap(body, F(27), 420)):
    draw_text(line, F(27), 530, 284 + i * 29, NAVY)

# ---------------------------------------------------------------- grid of four panels
def panel(x0, y0, x1, y1):
    rect(x0, y0, x1, y1, outline=NAVY, width=2)


# panel A: EUROPE - WAR / UKRAINE (top-left), panels 235px tall, y0=460
panel(8, 460, 504, 695)
draw_text("EUROPE - WAR", F(16, True), 22, 464, RED)
draw_text("UKRAINE", F(34, True), 22, 480, NAVY)
body_a = ("Drones set two Russian oil refineries ablaze overnight; Russian strikes on "
          "Kyiv and Odesa kill and wound civilians.")
for i, line in enumerate(wrap(body_a, F(27), 370)):
    draw_text(line, F(27), 22, 514 + i * 29, NAVY)
# icon: refinery tanks with flame (top right)
d.rectangle([398, 478, 442, 522], fill=DARKGREY)
d.rectangle([446, 484, 496, 522], fill=GREY)
d.polygon([(422, 482), (396, 438), (446, 438)], fill=FLAME)

# panel B: ECONOMY / MARKETS PLUNGE (top-right), y0=460
panel(520, 460, 1016, 695)
draw_text("ECONOMY", F(16, True), 534, 464, RED)
draw_text("MARKETS PLUNGE", F(34, True), 534, 482, NAVY)
body_b = ("Asia stocks tumble: Seoul -6.2%, Tokyo -2.8% as AI shares slide. "
          "On Wall Street the Dow closes above 50,000 for the first time.")
for i, line in enumerate(wrap(body_b, F(27), 400)):
    draw_text(line, F(27), 534, 516 + i * 29, NAVY)
# icon: falling red chart line
d.line([956, 510, 1010, 510], fill=GREY, width=3)
d.line([956, 502, 956, 510], fill=GREY, width=3)
d.line([956, 502, 974, 462, 990, 480, 1006, 424], fill=RED, width=5)

# panel C: TECHNOLOGY / HUAWEI CONVICTED (bottom-left), y0=695
panel(8, 695, 504, 930)
draw_text("TECHNOLOGY", F(16, True), 22, 699, RED)
draw_text("HUAWEI CONVICTED", F(34, True), 22, 715, NAVY)
body_c = ("A US jury convicts China's Huawei of stealing trade secrets and bank fraud, "
          "but acquits it of racketeering.")
for i, line in enumerate(wrap(body_c, F(27), 380)):
    draw_text(line, F(27), 22, 749 + i * 29, NAVY)
# icon: smartphone rectangle with chip (top right)
d.rectangle([446, 701, 496, 759], fill=DARKGREY)
d.rectangle([450, 705, 492, 755], fill=(60, 70, 90))
d.rectangle([462, 717, 478, 729], fill=(200, 200, 210))
d.line([462, 729, 478, 729], fill=(160, 160, 170), width=2)
d.line([470, 717, 470, 729], fill=(160, 160, 170), width=2)

# panel D: SPACE / SHENZHOU-24 DOCKS (bottom-right), y0=695
panel(520, 695, 1016, 930)
draw_text("SPACE", F(16, True), 534, 699, RED)
draw_text("SHENZHOU-24 DOCKS", F(34, True), 534, 715, NAVY)
body_d = ("China's Shenzhou-24 docks with the Tiangong station, carrying Pakistan's first "
          "astronaut into orbit.")
for i, line in enumerate(wrap(body_d, F(27), 400)):
    draw_text(line, F(27), 534, 749 + i * 29, NAVY)
# icon: rocket and station (top right)
d.polygon([(469, 704), (481, 704), (481, 746), (469, 746)], fill=DARKGREY)
d.polygon([(469, 746), (481, 746), (475, 704)], fill=RED)
d.rectangle([452, 746, 500, 756], fill=GREY)

# ---------------------------------------------------------------- ticker band
rect(0, 930, W, 1024, fill=(232, 226, 214))
tf = F(13, True)
ticker_lines = [
    "RIYADH: Houthi attack on a tower injures 11 | GAZA: Israeli strike kills Hamas security chief | SUDAN: RSF drone strikes kill 19 civilians",
    "PACIFIC: Australia and Solomon Islands sign security treaty | COLOMBIA: supermarket hostages freed in Cartagena",
]
ty = 948
for tl in ticker_lines:
    draw_text(tl, tf, 20, ty, NAVY)
    ty += 26

img.save("entry.png")
print("saved entry.png")
