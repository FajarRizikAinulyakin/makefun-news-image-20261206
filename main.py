#!/usr/bin/env python3
"""Front Page: Sunday 6 December 2026.

A program that draws one newspaper front page summing up the world news
of Sunday 6 December 2026 and writes it to entry.png.

Standard library only. No network, no clock, no randomness, no arguments.
Deterministic: the same bytes on every run.
"""

import binascii
import hashlib
import os
import struct
import sys
import zlib

WIDTH = 1024
HEIGHT = 1024

PAPER = (247, 243, 234)
INK = (22, 22, 26)
RED = (176, 32, 32)
NAVY = (28, 58, 108)
GREY = (105, 102, 94)
WHITE = (255, 255, 255)
ORANGE = (224, 122, 26)
GOLD = (232, 178, 44)
PANEL_LINE = (198, 192, 178)

# Expected SHA-256 of the entry.png this program writes. Filled in after
# the first verified run; the program self-checks against it.
EXPECTED_SHA256 = "ce15fea49c225a7149d7c2059fa81fbf17290b3d680343910f23e9c7d1e4b438"

# ---------------------------------------------------------------------------
# 5x7 bitmap font (uppercase only; text is upper-cased at draw time).
# Each glyph is 7 rows of 5 bits, most significant bit on the left.
# ---------------------------------------------------------------------------

FONT = {
    "A": (0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "B": (0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
    "C": (0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
    "D": (0x1E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x1E),
    "E": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
    "F": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
    "G": (0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F),
    "H": (0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "I": (0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "J": (0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
    "K": (0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
    "L": (0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
    "M": (0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
    "N": (0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11),
    "O": (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "P": (0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
    "Q": (0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
    "R": (0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
    "S": (0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E),
    "T": (0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
    "U": (0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "V": (0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
    "W": (0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11),
    "X": (0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11),
    "Y": (0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04),
    "Z": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
    "0": (0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
    "1": (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "2": (0x0E, 0x11, 0x01, 0x02, 0x04, 0x08, 0x1F),
    "3": (0x0E, 0x11, 0x01, 0x0E, 0x01, 0x11, 0x0E),
    "4": (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    "5": (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    "6": (0x0E, 0x10, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    "7": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    "8": (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    "9": (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x01, 0x0E),
    " ": (0, 0, 0, 0, 0, 0, 0),
    ".": (0, 0, 0, 0, 0, 0x0C, 0x0C),
    ",": (0, 0, 0, 0, 0x0C, 0x04, 0x08),
    ":": (0, 0x0C, 0x0C, 0, 0x0C, 0x0C, 0),
    ";": (0, 0x0C, 0x0C, 0, 0x0C, 0x04, 0x08),
    "'": (0x04, 0x04, 0x08, 0, 0, 0, 0),
    "-": (0, 0, 0, 0x1F, 0, 0, 0),
    "!": (0x04, 0x04, 0x04, 0x04, 0x04, 0, 0x04),
    "?": (0x0E, 0x11, 0x01, 0x02, 0x04, 0, 0x04),
    "(": (0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02),
    ")": (0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08),
    "/": (0x01, 0x01, 0x02, 0x04, 0x08, 0x10, 0x10),
    "&": (0x0C, 0x12, 0x14, 0x08, 0x15, 0x12, 0x0D),
    "%": (0x19, 0x19, 0x02, 0x04, 0x08, 0x13, 0x13),
    "$": (0x04, 0x0F, 0x14, 0x0E, 0x05, 0x1E, 0x04),
    "+": (0, 0x04, 0x04, 0x1F, 0x04, 0x04, 0),
    "=": (0, 0, 0x1F, 0, 0x1F, 0, 0),
    '"': (0x0A, 0x0A, 0x0A, 0, 0, 0, 0),
    "*": (0, 0x04, 0x15, 0x0E, 0x15, 0x04, 0),
    "|": (0x04, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
}

# Characters that have no glyph of their own map onto a look-alike.
ALIASES = {
    "\u2014": "-",  # em dash
    "\u2013": "-",  # en dash
    "\u2019": "'",  # right single quote
    "\u2018": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u00b7": "|",  # middle dot
}


def normalise(text):
    out = []
    for ch in text.upper():
        if ch in ALIASES:
            ch = ALIASES[ch]
        if ch not in FONT:
            raise ValueError("no glyph for character %r" % ch)
        out.append(ch)
    return "".join(out)


# ---------------------------------------------------------------------------
# Canvas
# ---------------------------------------------------------------------------

class Canvas:
    def __init__(self, width, height, colour):
        self.width = width
        self.height = height
        self.pixels = bytearray(colour * (width * height))

    def set(self, x, y, colour):
        if 0 <= x < self.width and 0 <= y < self.height:
            i = (y * self.width + x) * 3
            self.pixels[i] = colour[0]
            self.pixels[i + 1] = colour[1]
            self.pixels[i + 2] = colour[2]

    def fill_rect(self, x, y, w, h, colour):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.width, x + w)
        y1 = min(self.height, y + h)
        for yy in range(y0, y1):
            base = (yy * self.width + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.pixels[i] = colour[0]
                self.pixels[i + 1] = colour[1]
                self.pixels[i + 2] = colour[2]

    def rect(self, x, y, w, h, colour, thickness=1):
        self.fill_rect(x, y, w, thickness, colour)
        self.fill_rect(x, y + h - thickness, w, thickness, colour)
        self.fill_rect(x, y, thickness, h, colour)
        self.fill_rect(x + w - thickness, y, thickness, h, colour)

    def hline(self, x, y, w, colour, thickness=1):
        self.fill_rect(x, y, w, thickness, colour)

    def vline(self, x, y, h, colour, thickness=1):
        self.fill_rect(x, y, thickness, h, colour)

    def line(self, x0, y0, x1, y1, colour, thickness=1):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        x, y = x0, y0
        while True:
            self.fill_rect(x, y, thickness, thickness, colour)
            if x == x1 and y == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x += sx
            if e2 <= dx:
                err += dx
                y += sy

    def filled_circle(self, cx, cy, r, colour):
        for dy in range(-r, r + 1):
            half = int((r * r - dy * dy) ** 0.5)
            self.fill_rect(cx - half, cy + dy, 2 * half + 1, 1, colour)

    def filled_triangle(self, p0, p1, p2, colour):
        xs = [p0[0], p1[0], p2[0]]
        ys = [p0[1], p1[1], p2[1]]
        y_lo = max(0, min(ys))
        y_hi = min(self.height - 1, max(ys))
        for y in range(y_lo, y_hi + 1):
            intersections = []
            for a in range(3):
                b = (a + 1) % 3
                x_a, y_a = xs[a], ys[a]
                x_b, y_b = xs[b], ys[b]
                if (y_a <= y < y_b) or (y_b <= y < y_a):
                    t = (y - y_a) / (y_b - y_a)
                    intersections.append(x_a + t * (x_b - x_a))
            if len(intersections) >= 2:
                x0 = int(min(intersections))
                x1 = int(max(intersections))
                self.fill_rect(x0, y, x1 - x0 + 1, 1, colour)


# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------

def text_width(text, scale):
    return len(normalise(text)) * 6 * scale


def draw_text(canvas, x, y, text, scale, colour, align="left"):
    text = normalise(text)
    if align == "center":
        x -= len(text) * 6 * scale // 2
    elif align == "right":
        x -= len(text) * 6 * scale
    for ch in text:
        glyph = FONT[ch]
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits & (1 << (4 - col)):
                    canvas.fill_rect(
                        x + col * scale, y + row * scale, scale, scale, colour
                    )
        x += 6 * scale


def wrap_text(text, scale, max_width):
    """Greedy word wrap; returns a list of lines, each within max_width."""
    text = normalise(text)
    words = text.split(" ")
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if len(trial) * 6 * scale <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    for line in lines:
        if len(line) * 6 * scale > max_width:
            raise ValueError("line too wide: %r" % line)
    return lines


def draw_paragraph(canvas, x, y, text, scale, colour, max_width, line_height):
    lines = wrap_text(text, scale, max_width)
    for i, line in enumerate(lines):
        draw_text(canvas, x, y + i * line_height, line, scale, colour)
    return y + len(lines) * line_height


# ---------------------------------------------------------------------------
# Pictograms (small drawn icons; all geometry, no images)
# ---------------------------------------------------------------------------

def draw_target(canvas, cx, cy, r):
    canvas.filled_circle(cx, cy, r, RED)
    canvas.filled_circle(cx, cy, int(r * 0.78), WHITE)
    canvas.filled_circle(cx, cy, int(r * 0.55), NAVY)
    canvas.filled_circle(cx, cy, int(r * 0.32), RED)
    canvas.filled_circle(cx, cy, int(r * 0.13), WHITE)
    canvas.hline(cx - r - 8, cy, 2 * r + 16, INK, 2)
    canvas.vline(cx, cy - r - 8, 2 * r + 16, INK, 2)


def draw_rocket(canvas, x, y, s):
    # s is the box size; rocket points up.
    canvas.filled_triangle(
        (x + s // 2, y), (x + s - 4, y + s // 3), (x + 4, y + s // 3), NAVY
    )
    canvas.fill_rect(x + s // 3, y + s // 3, s // 3, s // 3 + 2, NAVY)
    canvas.filled_triangle(
        (x + s // 3, y + s // 3 + 2),
        (x + s // 3, y + 2 * s // 3),
        (x + 2, y + 2 * s // 3),
        NAVY,
    )
    canvas.filled_triangle(
        (x + 2 * s // 3, y + s // 3 + 2),
        (x + 2 * s // 3, y + 2 * s // 3),
        (x + s - 2, y + 2 * s // 3),
        NAVY,
    )
    canvas.filled_triangle(
        (x + s // 2, y + s),
        (x + s // 2 - 5, y + 2 * s // 3),
        (x + s // 2 + 5, y + 2 * s // 3),
        RED,
    )
    canvas.fill_rect(x + s // 3 + 2, y + s // 3 + 4, s // 3 - 4, 3, WHITE)


def draw_mine(canvas, x, y, s):
    # A mountain with a tunnel mouth.
    canvas.filled_triangle(
        (x, y + s), (x + s // 2, y + 2), (x + s, y + s), NAVY
    )
    canvas.filled_circle(x + s // 2, y + s - 2, s // 4, INK)
    canvas.fill_rect(x + s // 2 - s // 4, y + s - s // 4 - 2, s // 2, s // 4 + 2, INK)
    canvas.filled_circle(x + s // 2 - s // 5, y + s // 3, 2, GOLD)
    canvas.filled_circle(x + s // 2 + s // 6, y + s // 2, 2, GOLD)


def draw_flame(canvas, x, y, s):
    cx = x + s // 2
    canvas.filled_circle(cx, y + s - s // 4, s // 3, RED)
    canvas.filled_circle(cx, y + s - s // 2, s // 4, ORANGE)
    canvas.filled_circle(cx, y + s - 2 * s // 3, s // 6, GOLD)
    canvas.filled_triangle(
        (cx - s // 6, y + s - s // 4), (cx + s // 6, y + s - s // 4), (cx, y + 2), RED
    )


def draw_ship(canvas, x, y, s):
    # A small ship on waves, for the Strait of Hormuz.
    canvas.filled_triangle(
        (x + 3, y + s // 2), (x + s - 3, y + s // 2), (x + s // 2 + 4, y + 2 * s // 3), NAVY
    )
    canvas.vline(x + s // 2, y + s // 6, s // 3, INK, 2)
    canvas.filled_triangle(
        (x + s // 2, y + s // 6),
        (x + s // 2 + s // 4, y + s // 6 + 4),
        (x + s // 2, y + s // 6 + 8),
        RED,
    )
    canvas.hline(x + 2, y + 5 * s // 6, s - 4, NAVY, 2)
    canvas.hline(x + 6, y + s - 3, s - 12, NAVY, 2)


# ---------------------------------------------------------------------------
# PNG encoder (hand-rolled: zlib + struct, no Pillow)
# ---------------------------------------------------------------------------

def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", binascii.crc32(kind + data) & 0xFFFFFFFF)
    return out


def encode_png(canvas):
    raw = bytearray()
    for y in range(canvas.height):
        raw.append(0)  # filter: none
        start = y * canvas.width * 3
        raw += canvas.pixels[start:start + canvas.width * 3]
    ihdr = struct.pack(">IIBBBBB", canvas.width, canvas.height, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += _chunk(b"IHDR", ihdr)
    png += _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += _chunk(b"IEND", b"")
    return png


# ---------------------------------------------------------------------------
# Layout
# ---------------------------------------------------------------------------

MARGIN = 28
CONTENT_W = WIDTH - 2 * MARGIN  # 968


def draw_panel(canvas, x, y, w, h):
    canvas.fill_rect(x, y, w, h, WHITE)
    canvas.rect(x, y, w, h, INK, 2)


def draw_story_panel(canvas, x, y, w, h, kicker, headline_lines, body, icon, caption):
    draw_panel(canvas, x, y, w, h)
    px = x + 14
    py = y + 14
    draw_text(canvas, px, py, kicker, 2, RED)
    hy = py + 26
    for i, line in enumerate(headline_lines):
        draw_text(canvas, px, hy + i * 24, line, 3, INK)
    by = hy + 2 * 24 + 10
    draw_paragraph(canvas, px, by, body, 2, INK, w - 28, 17)
    # Caption strip with a small pictogram at the bottom.
    strip_y = y + h - 36
    canvas.hline(x + 14, strip_y, w - 28, PANEL_LINE, 1)
    icon(canvas, x + 16, strip_y + 4, 28)
    draw_text(canvas, x + 52, strip_y + 12, caption, 2, GREY)


def draw_front_page():
    canvas = Canvas(WIDTH, HEIGHT, PAPER)

    # --- Masthead -------------------------------------------------------
    draw_text(canvas, MARGIN, 30, "The world in one page", 2, GREY)
    draw_text(canvas, WIDTH - MARGIN, 30, "Sunday edition", 2, GREY, align="right")
    draw_text(canvas, WIDTH // 2, 50, "FRONT PAGE", 8, INK, align="center")
    canvas.fill_rect(MARGIN, 116, CONTENT_W, 5, RED)
    draw_text(
        canvas, WIDTH // 2, 130, "SUNDAY 6 DECEMBER 2026", 3, INK, align="center"
    )
    canvas.hline(MARGIN, 158, CONTENT_W, INK, 2)

    # --- Lead story -----------------------------------------------------
    lx, ly, lw, lh = MARGIN, 168, CONTENT_W, 234
    draw_panel(canvas, lx, ly, lw, lh)
    draw_text(canvas, lx + 18, ly + 16, "LEAD STORY - UNITED STATES", 2, RED)
    draw_text(canvas, lx + 18, ly + 42, "FIRST FIRING-SQUAD", 5, INK)
    draw_text(canvas, lx + 18, ly + 82, "EXECUTION SINCE 1961", 5, INK)
    draw_paragraph(
        canvas,
        lx + 18,
        ly + 132,
        "U.S. Army Maj. Nidal Hasan, who killed 13 people at Fort Hood "
        "in 2009, was executed by firing squad on Saturday at the Texas "
        "base - the first U.S. military execution since 1961.",
        2,
        INK,
        640,
        18,
    )
    # Pictogram on the right of the lead panel.
    draw_target(canvas, lx + 800, ly + 92, 58)
    draw_text(canvas, lx + 800, ly + 172, "FIRST U.S. MILITARY", 2, GREY, align="center")
    draw_text(canvas, lx + 800, ly + 190, "EXECUTION SINCE 1961", 2, GREY, align="center")

    # --- Second row -----------------------------------------------------
    row2_y = 418
    panel_w = (CONTENT_W - 16) // 2  # 476
    draw_story_panel(
        canvas,
        MARGIN,
        row2_y,
        panel_w,
        198,
        "MIDDLE EAST",
        ["RIYADH UNDER FIRE", "AS COALITION HITS BACK"],
        "The Saudi-led coalition launched a 'decisive military response' "
        "after Houthi missiles and drones hit Riyadh and a Red Sea port.",
        draw_rocket,
        "HOUTHI MISSILES AIMED AT RIYADH",
    )
    draw_story_panel(
        canvas,
        MARGIN + panel_w + 16,
        row2_y,
        panel_w,
        198,
        "PAKISTAN",
        ["EIGHT KILLED IN", "PAKISTAN MINE ATTACK"],
        "Militants attacked Barrick's Reko Diq mine in Balochistan, "
        "killing three foreign workers and five Pakistanis. All seven "
        "gunmen were killed.",
        draw_mine,
        "REKO DIQ MINE, BALOCHISTAN",
    )

    # --- Third row ------------------------------------------------------
    row3_y = 632
    draw_story_panel(
        canvas,
        MARGIN,
        row3_y,
        panel_w,
        198,
        "CHINA",
        ["TUNNEL FIRE KILLS 26", "IN EASTERN CHINA"],
        "A lorry caught fire inside a highway tunnel in Fujian province "
        "late on Friday, state media said. Twenty-six people trapped "
        "inside were killed.",
        draw_flame,
        "JIKENG TUNNEL, FUJIAN",
    )
    draw_story_panel(
        canvas,
        MARGIN + panel_w + 16,
        row3_y,
        panel_w,
        198,
        "THE GULF",
        ["UN CHIEF OFFERS", "HORMUZ PEACE DEAL"],
        "Antonio Guterres said the U.S.-Iran war could end if Iran "
        "reopens Hormuz and the U.S. accepts its right to enrich uranium "
        "for civilian use.",
        draw_ship,
        "DOHA FORUM, QATAR",
    )

    # --- In brief -------------------------------------------------------
    brief_y = 846
    draw_text(canvas, MARGIN, brief_y, "IN BRIEF", 3, RED)
    canvas.hline(MARGIN, brief_y + 26, CONTENT_W, INK, 2)
    brief_items = [
        ("GREECE: TAX WEBSITE KNOCKED OFFLINE IN A CYBER-ATTACK.",
         "MANGIONE: LAWYERS ASK FOR A 25-YEAR MAXIMUM SENTENCE."),
        ("UKRAINE: MI6 CHIEF SAYS OVER 600,000 RUSSIAN TROOPS KILLED.",
         "CALIFORNIA: TRUMP RENAMES A NATIONAL FOREST AFTER JOHN WAYNE."),
    ]
    col_x = [MARGIN, MARGIN + panel_w + 16]
    for row_i, (left, right) in enumerate(brief_items):
        iy = brief_y + 38 + row_i * 40
        for col_i, item in enumerate((left, right)):
            draw_paragraph(
                canvas, col_x[col_i], iy, item, 2, INK, panel_w - 12, 17
            )

    # --- Footer ---------------------------------------------------------
    canvas.hline(MARGIN, 970, CONTENT_W, INK, 2)
    draw_text(
        canvas,
        WIDTH // 2,
        980,
        "SOURCES: REUTERS | BBC | AP | THE GUARDIAN | SCMP",
        2,
        GREY,
        align="center",
    )
    draw_text(
        canvas,
        WIDTH // 2,
        998,
        "DRAWN BY A PROGRAM - NO PHOTOGRAPHS",
        2,
        GREY,
        align="center",
    )

    return canvas


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    canvas = draw_front_page()
    png = encode_png(canvas)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(png)
    digest = hashlib.sha256(png).hexdigest()
    print("wrote %s (%d bytes)" % (out_path, len(png)))
    print("sha256 %s" % digest)
    if digest == EXPECTED_SHA256:
        print("OK entry.png matches EXPECTED_SHA256")
    else:
        print("MISMATCH entry.png does not match EXPECTED_SHA256")
        print("expected %s" % EXPECTED_SHA256)
    return 0


if __name__ == "__main__":
    sys.exit(main())
