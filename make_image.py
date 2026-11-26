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

# illustration on the left half of the lead panel (scene box x 0..512, y 130..460)
# crop window 250..1665 of the 2736x912 illustration keeps the naval mine
# (x ~330..580) and the flames (x ~1070..1650) both fully in frame with a
# small margin on each side (at 300 the mine's spikes touched the left edge).
lead = Image.open("assets/lead-hormuz.png").convert("RGB")
crop = lead.crop((250, 0, 250 + 1415, 912)).resize((512, 330), Image.LANCZOS)
img.paste(crop, (0, 130))
rect(0, 130, W, 460, outline=NAVY, width=2)  # redraw panel border over paste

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
# icon: refinery — two storage tanks plus a taller column with a flame,
# inside box (396,474)-(490,600), clear of headline and body text
d.polygon([(414, 500), (404, 478), (424, 478)], fill=FLAME)  # flame on column
d.rectangle([404, 500, 424, 596], fill=DARKGREY)  # tall column
d.rounded_rectangle([430, 540, 460, 596], radius=6, fill=DARKGREY)  # tank 1
d.rounded_rectangle([464, 548, 486, 596], radius=6, fill=GREY)  # tank 2

# panel B: ECONOMY / MARKETS PLUNGE (top-right), y0=460
panel(520, 460, 1016, 695)
draw_text("ECONOMY", F(16, True), 534, 464, RED)
draw_text("MARKETS PLUNGE", F(34, True), 534, 482, NAVY)
body_b = ("Asia stocks tumble: Seoul -6.2%, Tokyo -2.8% as AI shares slide. "
          "On Wall Street the Dow closes above 50,000 for the first time.")
for i, line in enumerate(wrap(body_b, F(27), 400)):
    draw_text(line, F(27), 534, 516 + i * 29, NAVY)
# icon: falling chart — axes plus a bold red plunging polyline with arrowhead,
# inside box (908,474)-(1002,560), clear of headline and body text
d.line([(916, 548), (994, 548)], fill=GREY, width=3)  # x axis
d.line([(916, 486), (916, 548)], fill=GREY, width=3)  # y axis
d.line([(924, 490), (946, 512), (962, 500), (988, 538)], fill=RED, width=5)
d.polygon([(988, 538), (976, 534), (986, 548)], fill=RED)  # arrowhead

# panel C: TECHNOLOGY / HUAWEI CONVICTED (bottom-left), y0=695
panel(8, 695, 504, 930)
draw_text("TECHNOLOGY", F(16, True), 22, 699, RED)
draw_text("HUAWEI CONVICTED", F(34, True), 22, 715, NAVY)
body_c = ("A US jury convicts China's Huawei of stealing trade secrets and bank fraud, "
          "but acquits it of racketeering.")
for i, line in enumerate(wrap(body_c, F(27), 380)):
    draw_text(line, F(27), 22, 749 + i * 29, NAVY)
# icon: smartphone — navy outline with screen and a centered chip with pins,
# inside box (420,709)-(490,790), clear of headline and body text
d.rounded_rectangle([432, 716, 478, 784], radius=6, outline=NAVY, width=3, fill=DARKGREY)
d.rectangle([438, 724, 472, 776], fill=(60, 70, 90))  # screen
d.rectangle([448, 740, 464, 756], fill=(200, 200, 210))  # chip
d.line([(448, 748), (464, 748)], fill=(160, 160, 170), width=2)  # chip pin row
d.line([(456, 740), (456, 756)], fill=(160, 160, 170), width=2)  # chip pin column

# panel D: SPACE / SHENZHOU-24 DOCKS (bottom-right), y0=695
panel(520, 695, 1016, 930)
draw_text("SPACE", F(16, True), 534, 699, RED)
draw_text("SHENZHOU-24 DOCKS", F(34, True), 534, 715, NAVY)
body_d = ("China's Shenzhou-24 docks with the Tiangong station, carrying Pakistan's first "
          "astronaut into orbit.")
for i, line in enumerate(wrap(body_d, F(27), 400)):
    draw_text(line, F(27), 534, 749 + i * 29, NAVY)
# icon: rocket beside a tiny space station, inside box (920,760)-(1002,860).
# (The v1 rocket was drawn at x 452..500 — inside the Huawei panel, not this one.)
# rocket: nose, body, window, fins, flame
d.polygon([(938, 786), (946, 764), (954, 786)], fill=RED)  # nose
d.rectangle([938, 786, 954, 832], fill=DARKGREY)  # body
d.ellipse([942, 800, 950, 808], fill=CREAM)  # window
d.polygon([(938, 832), (930, 848), (938, 844)], fill=RED)  # left fin
d.polygon([(954, 832), (962, 848), (954, 844)], fill=RED)  # right fin
d.polygon([(942, 832), (946, 850), (950, 832)], fill=FLAME)  # flame below
# station: horizontal bar with a solar panel at each end
d.rectangle([968, 802, 994, 810], fill=GREY)  # bar
d.rectangle([958, 794, 968, 818], fill=NAVY)  # left solar panel
d.rectangle([994, 794, 1000, 818], fill=NAVY)  # right solar panel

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
