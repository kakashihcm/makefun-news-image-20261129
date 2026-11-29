#!/usr/bin/env python3
"""Paint the front page for Sunday, 29 November 2026.

One 1024x1024 newspaper sheet: a masthead, the date, six short
stories arranged in two columns and three rows, and a footer line.
Pillow does all the drawing; the script touches no network, so
running it twice gives the very same PNG bytes.
"""

import os

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

W, H = 1024, 1024
PAPER = (250, 247, 240)
INK = (20, 20, 20)
GREY = (84, 84, 84)
NAVY = (24, 52, 96)
SEPARATOR = (203, 198, 188)

FONTS = "/usr/share/fonts/truetype/dejavu/"
MASTHEAD = ImageFont.truetype(FONTS + "DejaVuSerif-Bold.ttf", 80)
DATELINE = ImageFont.truetype(FONTS + "DejaVuSans-Bold.ttf", 27)
KICKER = ImageFont.truetype(FONTS + "DejaVuSans-Bold.ttf", 18)
HEADLINE = ImageFont.truetype(FONTS + "DejaVuSans-Bold.ttf", 25)
BODY = ImageFont.truetype(FONTS + "DejaVuSans.ttf", 19)
FOOTER = ImageFont.truetype(FONTS + "DejaVuSans.ttf", 17)

DAY_LINE = "SUNDAY, 29 NOVEMBER 2026"

ITEMS = [
    {
        "kicker": "1 · SPAIN",
        "headline": "Spain votes in snap election as the right leads the polls",
        "body": "Prime Minister Sánchez called an early vote hoping for a "
        "majority; polls point to a right-wing coalition, likely needing "
        "Vox support.",
    },
    {
        "kicker": "2 · UKRAINE",
        "headline": "Ukrainian sea drones sink a Russian warship in Libya",
        "body": "Drones strike the port of Benghazi, sinking the warship "
        "Merkury and a helicopter aboard, and hitting a Russian cargo "
        "ship said to carry weapons.",
    },
    {
        "kicker": "3 · PHILIPPINES",
        "headline": "Manila challenges Chinese ship over 'illegal' survey",
        "body": "The coast guard says the research vessel Tan Suo Er Hao "
        "worked in the country's exclusive economic zone off Ilocos "
        "Norte without permission.",
    },
    {
        "kicker": "4 · NEW ZEALAND",
        "headline": "Luxon in coalition talks after falling short of a majority",
        "body": "The prime minister meets the Opportunity Party's Qiulae "
        "Wong to keep his centre-right coalition in power after the "
        "7 November vote.",
    },
    {
        "kicker": "5 · UNITED KINGDOM",
        "headline": "Cyber attack hits the UK's £340bn benefits system",
        "body": "The Department for Work and Pensions confirms its system "
        "was targeted; the attack was first detected on Thursday.",
    },
    {
        "kicker": "6 · ISRAEL",
        "headline": "Eisenkot gives Likud 24 hours on a unity government",
        "body": "The prime minister-designate sets a deadline before "
        "coalition talks with Netanyahu in Herzliya on Sunday.",
    },
]


def wrap(text, font, max_px):
    """Chop a paragraph into lines no wider than max_px pixels."""
    lines = []
    for chunk in text.split("\n"):
        current = ""
        for word in chunk.split():
            trial = (current + " " + word).strip()
            if font.getlength(trial) <= max_px:
                current = trial
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
    return lines


def draw_centred(canvas, text, font, y, colour):
    """Put one line in the middle of the page at height y."""
    width = canvas.textlength(text, font=font)
    canvas.text(((W - width) / 2, y), text, font=font, fill=colour)


def paint_item(canvas, item, x, y, width):
    """Draw one story block; return how many pixels it took."""
    canvas.text((x, y), item["kicker"], font=KICKER, fill=NAVY)
    pen = y + 28
    for line in wrap(item["headline"], HEADLINE, width):
        canvas.text((x, pen), line, font=HEADLINE, fill=INK)
        pen += 32
    pen += 4
    for line in wrap(item["body"], BODY, width):
        canvas.text((x, pen), line, font=BODY, fill=GREY)
        pen += 25
    return pen - y


def build_sheet():
    sheet = Image.new("RGB", (W, H), PAPER)
    canvas = ImageDraw.Draw(sheet)

    draw_centred(canvas, "WORLD NEWS", MASTHEAD, 36, INK)
    canvas.line([(48, 146), (976, 146)], fill=INK, width=3)
    draw_centred(canvas, DAY_LINE, DATELINE, 162, INK)
    canvas.line([(48, 210), (976, 210)], fill=INK, width=5)
    # A navy rule under the dateline ties the masthead together.
    canvas.line([(48, 218), (976, 218)], fill=NAVY, width=4)

    margin = 48
    gutter = 40
    col_w = (W - 2 * margin - gutter) // 2
    row_h = 232
    top = 250
    for idx, item in enumerate(ITEMS):
        x = margin + (idx % 2) * (col_w + gutter)
        y = top + (idx // 2) * row_h
        paint_item(canvas, item, x, y, col_w)
        if idx % 2 == 0:
            split = x + col_w + gutter // 2
            canvas.line([(split, y + 4), (split, y + row_h - 38)],
                        fill=SEPARATOR, width=2)

    canvas.line([(48, 950), (976, 950)], fill=INK, width=2)
    draw_centred(canvas, "Six stories from around the world  •  29 November 2026",
                 FOOTER, 966, GREY)
    return sheet


def main():
    dest = os.path.join(BASE, "entry.png")
    build_sheet().save(dest, "PNG", optimize=True)


if __name__ == "__main__":
    main()
