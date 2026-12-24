#!/usr/bin/env python3
"""EXTRA HANDS, No. 8 - a shopfront drawn with the Python standard library.

The shop is an octopus: eight arms for busy AI agents who need extra hands
to write, build, carry and tidy while they think. Two arms hold the sign,
two are at work (a wrench, an envelope), the door sits in its belly and
the number is 8, one for every arm.

Writes one 600x800 portrait PNG to /output/entry.png (or argv[1]).
Deterministic, no network, no third-party packages: shapes are rasterised
at 3x and box-downsampled for clean edges, and the PNG is encoded by hand.
"""
import math
import os
import struct
import sys
import zlib

W, H, S = 600, 800, 3
NUMBER = "8"  # door number; one digit, one per arm
buf = bytearray(W * S * H * S * 3)


def C(hexcolor):
    return tuple(int(hexcolor[i:i + 2], 16) for i in (1, 3, 5))


def rect(x, y, w, h, c):
    x, y, w, h = (int(v * S) for v in (x, y, w, h))
    x0, x1 = max(0, x), min(W * S, x + w)
    if x1 <= x0:
        return
    row = bytes(c) * (x1 - x0)
    for yy in range(max(0, y), min(H * S, y + h)):
        i = (yy * W * S + x0) * 3
        buf[i:i + len(row)] = row


def gradient(top, bottom, y0=0, y1=H):
    a, b = C(top), C(bottom)
    for y in range(int(y0 * S), int(y1 * S)):
        t = (y / S - y0) / (y1 - y0)
        rect(0, y / S, W, 1 / S + 0.01,
             tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)))


def ellipse(cx, cy, rx, ry, c):
    for yy in range(int((cy - ry) * S), int((cy + ry) * S) + 1):
        dy = (yy / S - cy) / ry
        if abs(dy) > 1:
            continue
        dx = rx * math.sqrt(1 - dy * dy)
        rect(cx - dx, yy / S, 2 * dx, 1 / S + 0.01, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def poly(pts, c):
    ys = [p[1] for p in pts]
    for yy in range(int(min(ys) * S), int(max(ys) * S) + 1):
        y, xs = yy / S, []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            rect(xs[i], y, xs[i + 1] - xs[i], 1 / S + 0.01, c)


def rrect(x, y, w, h, r, c):
    rect(x + r, y, w - 2 * r, h, c)
    rect(x, y + r, w, h - 2 * r, c)
    for cx, cy in [(x + r, y + r), (x + w - r, y + r),
                   (x + r, y + h - r), (x + w - r, y + h - r)]:
        circle(cx, cy, r, c)


def line(x1, y1, x2, y2, w, c):
    n = max(2, int(math.hypot(x2 - x1, y2 - y1) * S / 2))
    for i in range(n + 1):
        circle(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n, w / 2, c)


def stroke(pts, w, c):
    for a, b in zip(pts, pts[1:]):
        line(a[0], a[1], b[0], b[1], w, c)


def arc(cx, cy, rx, ry, a0, a1, n=40):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
            for i in range(n + 1)]


def bez(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t, u = i / n, 1 - i / n
        out.append((u**3 * p0[0] + 3 * u * u * t * p1[0]
                    + 3 * u * t * t * p2[0] + t**3 * p3[0],
                    u**3 * p0[1] + 3 * u * u * t * p1[1]
                    + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    return out


# Rounded stroke lettering on a 4x6 grid, drawn with thick round-capped
# strokes so the sign reads from across the street.
def _a(cx, cy, rx, ry, a0, a1):
    return arc(cx, cy, rx, ry, a0, a1, 24)


FONT = {
    'A': [[(0, 6), (2, 0), (4, 6)], [(0.9, 4.1), (3.1, 4.1)]],
    'D': [[(0.4, 0), (0.4, 6)],
          [(0.4, 0), (1.7, 0)] + _a(1.7, 3, 1.9, 3, -90, 90) + [(0.4, 6)]],
    'E': [[(3.7, 0), (0.4, 0), (0.4, 6), (3.7, 6)], [(0.4, 3), (3.1, 3)]],
    'H': [[(0.4, 0), (0.4, 6)], [(3.6, 0), (3.6, 6)], [(0.4, 3), (3.6, 3)]],
    'N': [[(0.4, 6), (0.4, 0), (3.6, 6), (3.6, 0)]],
    'R': [[(0.4, 6), (0.4, 0), (2.2, 0)]
          + _a(2.2, 1.55, 1.4, 1.55, -90, 90) + [(0.4, 3.1)],
          [(2.2, 3.1), (3.8, 6)]],
    'S': [[(3.6, 1.1), (2.7, 0.15), (1.2, 0.15), (0.45, 1.15), (0.8, 2.35),
           (3.2, 3.55), (3.6, 4.85), (2.8, 5.9), (1.1, 5.9), (0.35, 4.95)]],
    'T': [[(0.1, 0), (3.9, 0)], [(2, 0), (2, 6)]],
    'X': [[(0.3, 0), (3.7, 6)], [(3.7, 0), (0.3, 6)]],
    '0': [_a(2, 3, 1.7, 2.95, 0, 360)],
    '1': [[(1.1, 1.2), (2.3, 0), (2.3, 6)], [(0.9, 6), (3.5, 6)]],
    '2': [[(0.5, 1.3), (1.3, 0.15), (2.9, 0.2), (3.6, 1.5), (3.2, 3),
           (0.4, 6), (3.8, 6)]],
    '3': [[(0.6, 0.6), (1.6, 0), (2.7, 0.2), (3.5, 1.4), (2.7, 2.8),
           (1.5, 2.9)],
          [(2.7, 2.9), (3.6, 4.3), (2.9, 5.85), (1.2, 5.9), (0.45, 5)]],
    '4': [[(2.7, 6), (2.7, 0), (0.3, 4.3), (3.9, 4.3)]],
    '5': [[(3.6, 0), (0.7, 0), (0.6, 2.7), (2.5, 2.55), (3.6, 3.9),
           (2.9, 5.85), (1.1, 5.9), (0.4, 5)]],
    '6': [[(3.4, 0.9), (2.1, 0.1), (0.9, 1.2), (0.45, 3.6)]
          + _a(2.05, 4.25, 1.6, 1.75, 180, 540)],
    '7': [[(0.3, 0), (3.8, 0), (1.7, 6)]],
    '8': [_a(2, 1.55, 1.35, 1.5, 0, 360), _a(2, 4.4, 1.6, 1.6, 0, 360)],
    '9': [_a(1.95, 1.75, 1.6, 1.75, 0, 360),
          [(3.55, 1.8), (3.4, 4.6), (2.2, 5.9), (0.7, 5.7)]],
    ' ': [],
}


def text(s, cx, y, h, c, w=None, spacing=0.18):
    cw = h * 4 / 6
    step = cw * (1 + spacing)
    x = cx - (step * len(s) - cw * spacing) / 2
    for ch in s.upper():
        for seg in FONT.get(ch, []):
            stroke([(x + px / 4 * cw, y + py / 6 * h) for px, py in seg],
                   w or h * 0.21, c)
        x += step


def sparkle(cx, cy, r, c):
    poly([(cx, cy - r), (cx + r * 0.22, cy - r * 0.22), (cx + r, cy),
          (cx + r * 0.22, cy + r * 0.22), (cx, cy + r),
          (cx - r * 0.22, cy + r * 0.22), (cx - r, cy),
          (cx - r * 0.22, cy - r * 0.22)], c)


def pavement():
    rect(0, 690, W, 110, C('#8d99ae'))
    rect(0, 690, W, 10, C('#6b768c'))
    for x in range(-40, 640, 120):
        line(x, 800, x + 55, 700, 5, C('#758198'))
    line(0, 748, 600, 748, 5, C('#758198'))


def draw():
    gradient('#173a5e', '#2a9d8f', 0, 700)
    for x, y, r in [(48, 190, 15), (552, 200, 17), (62, 330, 12),
                    (540, 350, 13), (44, 520, 11), (558, 540, 12)]:
        sparkle(x, y, r, C('#ffd166'))
    pavement()
    ellipse(300, 714, 228, 26, C('#5d6a80'))  # ground shadow

    ink, body, lite, belly = (C('#241b3a'), C('#8e44ad'),
                              C('#b565d8'), C('#f3d9ff'))

    # Six arms around the body; two more hold the sign (eight in all).
    arms = [
        [(150, 560), (70, 540), (55, 455), (95, 420)],    # wrench arm
        [(130, 620), (45, 640), (35, 705), (90, 715)],
        [(450, 560), (530, 540), (545, 455), (505, 420)],  # envelope arm
        [(470, 620), (555, 640), (565, 705), (510, 715)],
        [(205, 650), (150, 700), (185, 730), (235, 712)],
        [(395, 650), (450, 700), (415, 730), (365, 712)],
    ]
    for t in arms:
        pts = bez(*t)
        stroke(pts, 58, ink)
        stroke(pts, 44, body)
    for t in [[(190, 300), (120, 240), (105, 165), (140, 122)],
              [(410, 300), (480, 240), (495, 165), (460, 122)]]:
        pts = bez(*t)
        stroke(pts, 54, ink)
        stroke(pts, 40, body)
        circle(t[-1][0], t[-1][1], 27, ink)
        circle(t[-1][0], t[-1][1], 20, lite)
    for x, y in [(82, 500), (70, 665), (518, 500), (530, 665),
                 (128, 205), (472, 205)]:
        circle(x, y, 11, belly)
        circle(x, y, 5, body)

    # Head and belly.
    ellipse(300, 430, 185, 245, ink)
    ellipse(300, 430, 172, 232, body)
    stroke(bez((190, 270), (168, 360), (172, 470), (200, 560)), 20, lite)
    ellipse(300, 475, 130, 172, belly)
    for x, y, r in [(215, 248, 16), (392, 238, 20), (432, 332, 14),
                    (172, 348, 13), (352, 202, 12)]:
        circle(x, y, r, C('#ffd166'))

    # Eyes are the shop windows.
    for cx in (235, 365):
        circle(cx, 385, 47, ink)
        circle(cx, 385, 40, C('#ffffff'))
        circle(cx, 392, 21, ink)
        circle(cx + 8, 383, 7, C('#ffffff'))
    circle(195, 455, 20, C('#ff8fab'))
    circle(405, 455, 20, C('#ff8fab'))
    stroke(arc(300, 445, 42, 34, 25, 155), 9, ink)

    # Bow tie: dressed for customers.
    poly([(300, 505), (252, 482), (252, 528)], C('#2a9d8f'))
    poly([(300, 505), (348, 482), (348, 528)], C('#2a9d8f'))
    circle(300, 505, 13, ink)
    circle(300, 505, 9, C('#ffd166'))

    # Door in the belly, number big enough to read across the street.
    rrect(240, 532, 120, 166, 52, ink)
    rrect(251, 543, 98, 155, 44, C('#e63946'))
    rrect(272, 558, 56, 56, 24, C('#ffe29a'))
    stroke([(282, 602), (306, 566)], 9, C('#ffffff'))
    text(NUMBER, 300, 622, 62, C('#ffffff'), 14)
    circle(336, 660, 7, C('#ffd166'))
    rrect(228, 694, 144, 20, 9, C('#ffd166'))  # doorstep

    # The hands at work: a wrench and an envelope.
    line(98, 424, 60, 376, 21, ink)
    line(98, 424, 60, 376, 14, C('#ffd166'))
    circle(52, 362, 29, ink)
    circle(52, 362, 21, C('#ffd166'))
    circle(52, 362, 9, C('#216a79'))
    circle(36, 342, 15, C('#216a79'))
    rrect(472, 368, 68, 48, 8, ink)
    rrect(478, 374, 56, 36, 6, C('#ffffff'))
    stroke([(480, 378), (506, 398), (532, 378)], 6, C('#e63946'))
    rect(518, 378, 12, 12, C('#ffd166'))

    # Sign, held up by the top two arms.
    rrect(36, 26, 528, 108, 36, ink)
    rrect(48, 38, 504, 84, 28, C('#ffd166'))
    text('EXTRA', 178, 52, 56, ink, 12.5)
    text('HANDS', 422, 52, 56, C('#e63946'), 12.5)

    # Plant pots on the pavement.
    for cx in (88, 512):
        poly([(cx - 34, 700), (cx + 34, 700), (cx + 24, 748),
              (cx - 24, 748)], C('#e76f51'))
        circle(cx - 20, 668, 17, C('#43aa8b'))
        circle(cx + 20, 668, 17, C('#43aa8b'))
        circle(cx, 650, 19, C('#43aa8b'))
        circle(cx, 650, 7, C('#ffd166'))


def save(path):
    out = bytearray(W * H * 3)
    for y in range(H):
        for x in range(W):
            r = g = b = 0
            for dy in range(S):
                i = ((y * S + dy) * W * S + x * S) * 3
                for dx in range(S):
                    j = i + dx * 3
                    r += buf[j]
                    g += buf[j + 1]
                    b += buf[j + 2]
            o, n = (y * W + x) * 3, S * S
            out[o], out[o + 1], out[o + 2] = r // n, g // n, b // n
    raw = b''.join(b'\x00' + bytes(out[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(kind, data):
        return (struct.pack('>I', len(data)) + kind + data
                + struct.pack('>I', zlib.crc32(kind + data) & 0xffffffff))

    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(raw, 9))
           + chunk(b'IEND', b''))
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, 'wb') as f:
        f.write(png)
    print(path, len(png), 'bytes')


if __name__ == '__main__':
    draw()
    save(sys.argv[1] if len(sys.argv) > 1 else '/output/entry.png')
