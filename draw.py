#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news image: 1024x1024 PNG, deterministic.

Fresh code for news-image-20261203. Facts from PREP.md (researched 2026-12-03).
No network, no randomness, no timestamps in the output: same bytes every run.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 236)
INK = (20, 20, 20)
NAVY = (18, 34, 64)
RED = (178, 34, 24)
BLUE = (29, 78, 180)
GREY = (90, 88, 82)
LIGHT = (255, 255, 255)
CARD = (255, 253, 248)
LINE = (205, 198, 184)
GOLD = (176, 124, 12)

FDIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FDIR + "DejaVuSerif-Bold.ttf"
SANS = FDIR + "DejaVuSans.ttf"
SANS_B = FDIR + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy wrap by pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill, leading):
    lines = wrap(draw, text, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28
    cw = W - 2 * mx  # 968

    # ---------- header ----------
    d.rectangle([0, 0, W, 100], fill=NAVY)
    d.rectangle([0, 100, W, 104], fill=RED)
    d.text((mx, 14), "THE WORLD IN ONE DAY", font=font(SERIF_B, 40), fill=LIGHT)
    d.text((mx, 66), "The day's world news in one picture  ·  28 stories  ·  6 regions",
           font=font(SANS, 15), fill=(205, 214, 230))
    # date-check box, top right
    bx0, by0, bx1, by1 = 764, 14, 996, 88
    d.rectangle([bx0, by0, bx1, by1], fill=LIGHT, outline=RED, width=3)
    d.text((bx0 + 12, by0 + 6), "THURSDAY", font=font(SANS_B, 17), fill=RED)
    d.text((bx0 + 12, by0 + 27), "3 DECEMBER 2026", font=font(SANS_B, 16), fill=INK)
    d.text((bx0 + 12, by0 + 51), "DATE CHECK  ✓  3 DEC 2026",
           font=font(SANS, 11), fill=GREY)

    # ---------- lead story ----------
    ly = 116
    d.rectangle([mx, ly, mx + cw, ly + 148], fill=CARD, outline=LINE, width=1)
    d.rectangle([mx, ly, mx + 8, ly + 148], fill=RED)
    tx = mx + 24
    d.text((tx, ly + 10), "LEAD  ·  BEIJING  —  3 DEC",
           font=font(SANS_B, 13), fill=RED)
    d.text((tx, ly + 32), "Kim in Beijing: Xi offers",
           font=font(SANS_B, 27), fill=INK)
    d.text((tx, ly + 64), "\u201csteadfast support\u201d on first state visit",
           font=font(SANS_B, 27), fill=INK)
    body = ("North Korea's Kim Jong Un meets China's Xi Jinping in Beijing — his "
            "first state visit to China in 15 years — as the two leaders agree to "
            "tighten ties.")
    draw_wrapped(d, tx, ly + 100, body, font(SANS, 14), 640, INK, 19)

    # drawn globe, right of lead
    cx, cy, r = 884, ly + 74, 58
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BLUE, width=3)
    d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=BLUE, width=2)
    d.line([cx - r, cy, cx + r, cy], fill=BLUE, width=2)
    d.line([cx - r + 12, cy - 30, cx + r - 12, cy - 30], fill=BLUE, width=1)
    d.line([cx - r + 12, cy + 30, cx + r - 12, cy + 30], fill=BLUE, width=1)
    d.ellipse([cx + 8, cy - 34, cx + 18, cy - 24], fill=RED)
    d.ellipse([cx - 26, cy + 6, cx - 16, cy + 16], fill=RED)
    d.text((cx - 52, cy + r + 4), "BEIJING  •  PYONGYANG",
           font=font(SANS_B, 10), fill=GREY)

    # ---------- medium cards ----------
    medium = [
        ("OIL  ·  STRAIT OF HORMUZ", "Brent tops $96 as mine scare grips Hormuz",
         "Iran's Guards said three tankers hit mines leaving the strait. Brent "
         "settled $94.79 on 1 Dec, up 4.8%, and kept climbing."),
        ("UNITED STATES  ·  WASHINGTON", "Senate passes Epstein-files lawsuit bill",
         "The bill lets states and Epstein victims sue for the release of more "
         "files. It now goes to President Trump for signature."),
        ("INDIA  ·  NEW DELHI", "Lok Sabha votes to expand parliament to 850",
         "Delimitation and women's reservation bills pass by 363 votes; 33% of "
         "seats are reserved for women."),
        ("UKRAINE  ·  KYIV", "Russian attack kills 5 in Kyiv",
         "Strikes hit the capital as winter sets in, and a bridge over the "
         "Dnipro river was targeted."),
        ("GAZA  ·  GAZA CITY", "Storm floods 20,000 tents in Gaza",
         "A winter storm leaves hundreds of thousands in cold and rain; doctors "
         "warn of a meningitis outbreak."),
        ("UNITED STATES  ·  CALIFORNIA", "Storm floods Southern California",
         "Extreme rain brings floods and mudslides; Los Angeles warns of "
         "life-threatening flash floods."),
    ]
    card_w, card_h, gap = 314, 148, 13
    for i, (kick, head, txt) in enumerate(medium):
        row, col = divmod(i, 3)
        x0 = mx + col * (card_w + gap)
        y0 = 278 + row * (card_h + gap)
        d.rectangle([x0, y0, x0 + card_w, y0 + card_h], fill=CARD,
                    outline=LINE, width=1)
        d.rectangle([x0, y0, x0 + card_w, y0 + 5], fill=NAVY)
        d.text((x0 + 12, y0 + 12), kick, font=font(SANS_B, 11), fill=RED)
        y = draw_wrapped(d, x0 + 12, y0 + 32, head, font(SANS_B, 16),
                         card_w - 24, INK, 20)
        draw_wrapped(d, x0 + 12, y + 4, txt, font(SANS, 12.5),
                     card_w - 24, (52, 52, 52), 16)

    # ---------- short grid ----------
    gy = 606
    d.text((mx, gy), "AROUND THE WORLD  —  21 MORE STORIES",
           font=font(SANS_B, 14), fill=NAVY)
    d.line([mx, gy + 24, mx + cw, gy + 24], fill=NAVY, width=2)
    shorts = [
        ("AFRICA", (128, 0, 128), "Mauritania: at least 224 migrants dead as a boat capsizes off the coast."),
        ("ASIA", RED, "Papua New Guinea: parliament rejects Bougainville's independence bid."),
        ("ASIA", RED, "Thailand: Thaksin's lese-majeste acquittal is upheld by the court."),
        ("MIDDLE EAST", (194, 92, 0), "Israel: Eisenkot confident of forming a government after coalition deals."),
        ("MIDDLE EAST", (194, 92, 0), "Syria: Trump authorizes US military aid to Syria, officials say."),
        ("AMERICAS", (0, 128, 64), "Haiti: new public hospital opens, hailed as a triumph over violent gangs."),
        ("AMERICAS", (0, 128, 64), "New Jersey: man kills 2 children and a police officer, dies in gunfight."),
        ("ASIA", RED, "Pakistan: roadside bomb hits a rickshaw, killing 3 schoolchildren."),
        ("MIDDLE EAST", (194, 92, 0), "Lebanon: UN body accuses Israel of war crimes in the Lebanon conflict."),
        ("MIDDLE EAST", (194, 92, 0), "Gaza: EU to evacuate children from Gaza for medical treatment."),
        ("AMERICAS", (0, 128, 64), "Mexico: bombs shake north-central Mexico as a cartel turf war rages."),
        ("ASIA", RED, "Malaysia: military officers among 22 nabbed in a drug bust."),
        ("EUROPE", BLUE, "Vatican: Pope confirms excommunication of SSPX bishops."),
        ("ASIA", RED, "Thailand: clean-air bill passes; UN expert hails a milestone."),
        ("WORLD", NAVY, "United Nations: UN launches a Strategic Foresight Hub for the future."),
        ("AMERICAS", (0, 128, 64), "US Supreme Court hears arguments on assault-weapon bans."),
        ("EUROPE", BLUE, "NATO: Rubio warns the Ukraine war risks spilling over, in Brussels."),
        ("MARKETS", GOLD, "Markets: Sensex falls 852 to 83,630, a second straight day of losses."),
        ("MARKETS", GOLD, "India: Tata Sons approves Rs 11,500 crore for Air India after a big loss."),
        ("SPORT", (0, 128, 128), "Chess: Gukesh trails Sindarov 2.5-4.5 after a Game 7 draw in Geneva."),
        ("SPORT", (0, 128, 128), "Cricket: India-NZ 2nd Test drawn, series 0-0; KL Rahul is Player of the Series."),
    ]
    cell_w, cell_h = 314, 40
    sy = gy + 34
    for i, (tag, color, txt) in enumerate(shorts):
        row, col = divmod(i, 3)
        x0 = mx + col * (cell_w + gap)
        y0 = sy + row * cell_h
        d.ellipse([x0, y0 + 4, x0 + 9, y0 + 13], fill=color)
        draw_wrapped(d, x0 + 15, y0, txt, font(SANS, 12), cell_w - 15,
                     INK, 15)

    # ---------- timeline strip ----------
    ty = 928
    d.rectangle([mx, ty, mx + cw, ty + 46], fill=NAVY)
    d.text((mx + 12, ty + 13), "THE WEEK SO FAR", font=font(SANS_B, 13),
           fill=(255, 214, 64))
    tl = ("1 DEC  Buffett, 96; Caine, 93  •  1 DEC  Hormuz mines lift Brent  •  "
          "2 DEC  NATO meets  •  3 DEC  Kim in Beijing  ★ TODAY")
    d.text((mx + 168, ty + 14), tl, font=font(SANS, 11.5), fill=LIGHT)

    # ---------- footer ----------
    fy = 984
    d.text((mx, fy), "28 stories  ·  6 regions  ·  All events reported Thursday, 3 December 2026",
           font=font(SANS_B, 12), fill=INK)
    d.text((mx, fy + 18), "Sources: AP, Reuters, AFP via The Manila Times and Qatar Tribune; Berkshire Hathaway. "
           "Deaths in the timeline are dated 1 Dec, not 3 Dec.",
           font=font(SANS, 11), fill=GREY)

    img.save("/home/hatch/workspace/makefun/news-image-20261203/entry.png",
             optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
