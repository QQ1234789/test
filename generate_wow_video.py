from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080
OUT_DIR = Path("generated_video")
FRAMES_DIR = OUT_DIR / "frames"
FONT_PATH = "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc"


def lerp(a: int, b: int, t: float) -> int:
    return int(a + (b - a) * t)


def gradient_background(top, bottom):
    img = Image.new("RGB", (W, H), top)
    draw = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        color = (
            lerp(top[0], bottom[0], t),
            lerp(top[1], bottom[1], t),
            lerp(top[2], bottom[2], t),
        )
        draw.line((0, y, W, y), fill=color)
    return img


def get_fonts():
    try:
        title = ImageFont.truetype(FONT_PATH, 62)
        subtitle = ImageFont.truetype(FONT_PATH, 38)
        small = ImageFont.truetype(FONT_PATH, 28)
        return title, subtitle, small
    except OSError:
        fallback = ImageFont.load_default()
        return fallback, fallback, fallback


def draw_caption(draw, title, subtitle, fonts):
    title_font, subtitle_font, small_font = fonts

    overlay_top = H - 220
    draw.rounded_rectangle(
        (80, overlay_top, W - 80, H - 40),
        radius=24,
        fill=(0, 0, 0, 150),
        outline=(180, 200, 255),
        width=2,
    )

    draw.text((120, overlay_top + 22), title, font=title_font, fill=(240, 246, 255))
    draw.text((124, overlay_top + 112), subtitle, font=subtitle_font, fill=(188, 205, 255))
    draw.text(
        (W - 355, H - 76),
        "Fan-made WoW short cinematic",
        font=small_font,
        fill=(180, 186, 210),
    )


def scene_1():
    img = gradient_background((12, 8, 26), (38, 24, 60))
    draw = ImageDraw.Draw(img, "RGBA")

    draw.ellipse((1450, 110, 1630, 290), fill=(196, 220, 255, 220))
    draw.ellipse((1438, 98, 1642, 302), outline=(215, 232, 255, 120), width=2)

    draw.polygon(
        [(0, 780), (260, 660), (430, 730), (700, 620), (1040, 760), (1500, 650), (1920, 780), (1920, 1080), (0, 1080)],
        fill=(18, 12, 30, 255),
    )

    draw.rectangle((750, 290, 1210, 620), fill=(26, 16, 42, 255))
    for x in [760, 830, 900, 970, 1040, 1110, 1180]:
        draw.polygon([(x, 290), (x + 26, 210), (x + 52, 290)], fill=(30, 19, 48, 255))
    draw.rectangle((935, 490, 1030, 620), fill=(8, 8, 12, 255))

    draw.ellipse((210, 610, 450, 1050), fill=(4, 4, 7, 255))
    draw.rectangle((285, 540, 370, 900), fill=(8, 8, 12, 255))
    draw.polygon([(360, 670), (430, 560), (440, 575), (375, 700)], fill=(90, 220, 255, 255))

    return img


def scene_2():
    img = gradient_background((20, 30, 52), (88, 106, 140))
    draw = ImageDraw.Draw(img, "RGBA")

    draw.polygon(
        [(0, 760), (250, 560), (500, 760), (820, 510), (1110, 780), (1450, 600), (1920, 780), (1920, 1080), (0, 1080)],
        fill=(162, 178, 198, 255),
    )
    draw.polygon([(0, 860), (460, 780), (900, 860), (1320, 760), (1920, 900), (1920, 1080), (0, 1080)], fill=(232, 236, 244, 255))

    # Horse and rider silhouette
    draw.ellipse((760, 780, 1030, 930), fill=(20, 24, 30, 255))
    draw.rectangle((920, 730, 1020, 840), fill=(20, 24, 30, 255))
    draw.polygon([(980, 730), (1036, 690), (1016, 748)], fill=(20, 24, 30, 255))
    draw.rectangle((780, 900, 810, 1030), fill=(18, 20, 24, 255))
    draw.rectangle((860, 900, 890, 1030), fill=(18, 20, 24, 255))
    draw.rectangle((940, 900, 970, 1030), fill=(18, 20, 24, 255))
    draw.rectangle((1010, 900, 1040, 1030), fill=(18, 20, 24, 255))

    draw.ellipse((860, 650, 930, 730), fill=(8, 8, 12, 255))
    draw.rectangle((875, 700, 920, 835), fill=(10, 10, 16, 255))
    draw.polygon([(920, 750), (1080, 640), (1090, 658), (930, 770)], fill=(80, 210, 255, 255))

    return img


def scene_3():
    img = gradient_background((82, 142, 214), (215, 232, 255))
    draw = ImageDraw.Draw(img, "RGBA")

    draw.rectangle((0, 760, W, H), fill=(86, 95, 110, 255))
    draw.rectangle((260, 370, 1660, 860), fill=(120, 128, 142, 255))
    for x in range(280, 1640, 70):
        draw.rectangle((x, 330, x + 32, 370), fill=(112, 122, 138, 255))

    draw.rectangle((820, 510, 1100, 860), fill=(44, 54, 72, 255))
    draw.polygon([(760, 510), (960, 300), (1160, 510)], fill=(20, 76, 156, 255))
    draw.polygon([(520, 460), (670, 300), (820, 460)], fill=(26, 88, 176, 255))
    draw.polygon([(1100, 460), (1250, 300), (1400, 460)], fill=(26, 88, 176, 255))

    # Banners
    draw.rectangle((690, 530, 710, 760), fill=(214, 190, 80, 255))
    draw.rectangle((1210, 530, 1230, 760), fill=(214, 190, 80, 255))
    draw.polygon([(710, 530), (780, 560), (710, 760)], fill=(43, 88, 200, 255))
    draw.polygon([(1210, 530), (1140, 560), (1210, 760)], fill=(43, 88, 200, 255))

    draw.ellipse((420, 820, 530, 980), fill=(15, 15, 20, 255))
    draw.rectangle((455, 760, 505, 940), fill=(15, 15, 20, 255))
    draw.polygon([(495, 810), (615, 730), (620, 745), (500, 825)], fill=(90, 230, 255, 255))

    return img


def scene_4():
    img = gradient_background((128, 178, 232), (228, 242, 255))
    draw = ImageDraw.Draw(img, "RGBA")

    draw.polygon([(0, 900), (460, 770), (860, 900), (1320, 780), (1920, 930), (1920, 1080), (0, 1080)], fill=(110, 126, 148, 255))
    draw.polygon([(740, 640), (940, 640), (1090, 1080), (590, 1080)], fill=(82, 96, 120, 255))
    draw.polygon([(830, 640), (850, 640), (820, 1080), (800, 1080)], fill=(42, 170, 224, 190))
    draw.polygon([(880, 640), (900, 640), (900, 1080), (870, 1080)], fill=(42, 170, 224, 190))

    draw.rectangle((250, 470, 430, 930), fill=(140, 150, 168, 255))
    draw.polygon([(220, 470), (340, 280), (460, 470)], fill=(126, 138, 160, 255))
    draw.rectangle((1490, 470, 1670, 930), fill=(140, 150, 168, 255))
    draw.polygon([(1460, 470), (1580, 280), (1700, 470)], fill=(126, 138, 160, 255))

    draw.ellipse((940, 750, 1020, 860), fill=(14, 14, 20, 255))
    draw.rectangle((965, 830, 995, 960), fill=(14, 14, 20, 255))
    draw.polygon([(990, 840), (1090, 760), (1100, 777), (996, 853)], fill=(94, 230, 255, 255))

    return img


def scene_5():
    img = gradient_background((32, 26, 44), (82, 70, 96))
    draw = ImageDraw.Draw(img, "RGBA")

    # Hall columns and carpet
    for x in [320, 520, 720, 1200, 1400, 1600]:
        draw.rectangle((x, 240, x + 90, 980), fill=(112, 106, 124, 255))
        draw.rectangle((x - 10, 220, x + 100, 250), fill=(98, 92, 110, 255))

    draw.polygon([(860, 320), (1060, 320), (1280, 1080), (640, 1080)], fill=(135, 32, 38, 255))

    draw.rectangle((840, 270, 1080, 520), fill=(146, 132, 92, 255))
    draw.polygon([(830, 270), (960, 170), (1090, 270)], fill=(168, 152, 108, 255))
    draw.rectangle((915, 350, 1005, 520), fill=(84, 72, 46, 255))

    # King's silhouette
    draw.ellipse((910, 300, 1010, 390), fill=(20, 20, 20, 255))
    draw.rectangle((928, 360, 992, 500), fill=(20, 20, 20, 255))

    return img.filter(ImageFilter.GaussianBlur(radius=0.3))


def scene_6():
    img = gradient_background((40, 32, 54), (100, 92, 118))
    draw = ImageDraw.Draw(img, "RGBA")

    draw.polygon([(880, 0), (1040, 0), (1220, 1080), (700, 1080)], fill=(240, 232, 180, 70))
    draw.rectangle((0, 910, W, H), fill=(42, 36, 50, 255))
    draw.rectangle((820, 280, 1100, 530), fill=(146, 132, 92, 255))
    draw.polygon([(810, 280), (960, 170), (1110, 280)], fill=(168, 152, 108, 255))

    # Varian
    draw.ellipse((915, 315, 1008, 400), fill=(16, 16, 18, 255))
    draw.rectangle((935, 380, 988, 510), fill=(16, 16, 18, 255))

    # Kneeling death knight
    draw.ellipse((620, 790, 700, 870), fill=(10, 10, 12, 255))
    draw.polygon([(660, 835), (760, 930), (700, 930)], fill=(10, 10, 12, 255))
    draw.polygon([(695, 830), (870, 760), (878, 777), (706, 844)], fill=(90, 230, 255, 255))

    return img


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    FRAMES_DIR.mkdir(parents=True, exist_ok=True)
    fonts = get_fonts()

    scenes = [
        (scene_1(), "艾泽拉斯北境 · 死亡骑士苏醒", "新生的人类死亡骑士自阿彻鲁斯启程。"),
        (scene_2(), "寒风中的南行", "他跨过冰雪山道，向联盟王都前进。"),
        (scene_3(), "暴风城大门", "蓝白城墙映入眼帘，守军肃立注目。"),
        (scene_4(), "英雄谷与运河", "死亡骑士穿过城中大道，直赴要塞。"),
        (scene_5(), "暴风要塞王厅", "王座之上，瓦里安·乌瑞恩静候来者。"),
        (scene_6(), "晋见瓦里安", "符文剑光微亮——他单膝跪地，等待王命。"),
    ]

    for idx, (img, title, subtitle) in enumerate(scenes, start=1):
        draw = ImageDraw.Draw(img, "RGBA")
        draw_caption(draw, title, subtitle, fonts)
        out = FRAMES_DIR / f"scene_{idx:02d}.png"
        img.save(out)
        print(f"saved {out}")


if __name__ == "__main__":
    main()
