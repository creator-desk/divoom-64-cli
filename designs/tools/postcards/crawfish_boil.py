"""crawfish-boil: Crawfish Boil, a design of the Louisiana series (first shown 2027-02-11).

The picture. A backyard in warm late-afternoon light. A long table covered in newspaper runs away from us, seen from a
little above its near end, and a big heap of bright red boiled crawfish has just been poured out along its middle,
with short cobs of corn, small potatoes and lemon halves mixed through it. Steam rises off the heap. Behind the table,
on the right, the tall aluminium boil pot stands on its propane burner with a soft blue flame under it and steam
billowing up from its open top, a small gas bottle beside it. A live oak's trunk stands behind the pot, its limbs
spreading over the top of the panel with Spanish moss hanging from them. A weathered wooden fence closes the yard,
a purple camp chair waits at the table's far end, a cooler stands at the front right, and the sky fades from gold
at the fence to a lilac dusk overhead. The newspaper is only grey columns of soft texture: no letters, words,
names or pictures. No people, brands or lettering.

Something alive. A small brown and white mutt sits by the table's front left corner, in profile, watching the heap:
its tail sweeps, it tilts its head, shuffles a step closer, lifts a front paw hopefully, puts it down, and shuffles
back to sit as before. Steam billows from the pot and drifts off the heap all the while, the burner's flame breathes
slowly, two crawfish slide a little way down the heap's edge and settle, and the light deepens a little toward dusk
and warms back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): every mover changes on two
frames of three and holds on the third. Frame 0: the heap just poured and steaming, the dog sitting and watching.

How it is drawn. The table top is laid out in its own plane (across, along) and projected toward a vanishing point
above the far end; the newspaper's columns are sampled at 4x4 a pixel in that plane and averaged, so they come out
as soft grey bands that narrow with distance. The heap is a low dome on the table: a red-orange under-colour fills
its outline, then small boiled crawfish (red-orange shells with a glossy highlight and banded tails, each with a dark
outline so it reads as shell) are laid from the back to the front where they stand clear of each other, short cobs of
corn, round potatoes and lemon halves with white rinds are placed among them by hand, and five whole crawfish lie
across the heap's front and on the paper before it, seen from above: a fan tail, four banded segments, the body,
two pincers held forward opening in little Vs and two thin antennae. A few brown specks of seasoning lie on the
paper. The heap is lit from the sky like everything else, lighter on top and darker at its foot, with a soft shadow
on the paper. The dog, the crawfish and
the flame are hand-drawn sprites at whole pixels, never rotated, moved on the beat.

The face. The clock and the date sit on the still sky between the oak's limbs. The heap, the table and the dog lie
below row 28; the pot's steam rises above row 28 only in the right-hand side columns, in front of the oak's dark
trunk; nothing changes at x 10-54 above row 28. The art version lets the oak's limbs and moss hang lower and swags
a string of unlit party lights across the sky.

The shared la_ ramps are the Louisiana series' (from french_quarter_rain.py); the la_boil_ ramps are this picture's
own (crawfish, corn, potato, lemon, newspaper, aluminium, fence, lawn, bark, moss, dog, flame, chair, cooler).
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'crawfish-boil'
FRAMES, SPEED = 48, 200
META = {"title": "Crawfish Boil", "category": "everyday",
        "description": "A heap of boiled crawfish with corn and potatoes poured out on a newspaper-covered table in a "
                       "Louisiana backyard, the pot steaming behind and a dog waiting hopefully. "
                       "#louisiana #crawfish #pixelart"}
TEXT = pk.TEXT

pk.register_ramps({
    # the Louisiana series' light (shared with french_quarter_rain.py)
    'la_sky': pk.make_ramp(['#6E6890', '#948CB0', '#BCAEC4', '#E4C8BC', '#F8DCA8', '#FFF0CC']),
    'la_gold': pk.make_ramp(['#5A2E3A', '#9C5440', '#DC8E48', '#F8C060', '#FFE49A', '#FFF8DC']),
    'la_dusk': pk.make_ramp(['#160F36', '#2E1C5A', '#58307A', '#8E4A88', '#C86C88', '#F09A80', '#FFC88C']),
    'la_cypress': pk.make_ramp(['#0C1A1A', '#183226', '#2C4C30', '#4E6C38', '#869A4C', '#C4C47C']),
    'la_carnival_purple': pk.make_ramp(['#1E0C34', '#3C1460', '#62228E', '#8A44B4', '#B880D8', '#E4C4F0']),
    'la_iron': pk.make_ramp(['#08080E', '#10141C', '#1A2028', '#283038', '#3E4648', '#5C6260']),
    # this picture's own
    'la_boil_craw': pk.make_ramp(['#3A0E0C', '#7A1E14', '#D0462A', '#F08A5A', '#FFC8A0']),
    'la_boil_corn': pk.make_ramp(['#4E4020', '#8C7428', '#D0B040', '#EED468', '#FAEAA0', '#FFF8DA']),
    'la_boil_potato': pk.make_ramp(['#3A2622', '#6E4E3A', '#A2805C', '#C8AA82', '#E4CCA4', '#F8EAD0']),
    'la_boil_lemon': pk.make_ramp(['#4E4A1C', '#8E8A34', '#CCC45A', '#E8E284', '#F8F4BC', '#FFFFEE']),
    'la_boil_paper': pk.make_ramp(['#4A4458', '#7A7484', '#A8A2A8', '#CCC4BE', '#E6DECE', '#F8F2E2']),
    'la_boil_pot': pk.make_ramp(['#22222E', '#46485A', '#727688', '#A2A6B4', '#D2D4DA', '#FAFAF8']),
    'la_boil_fence': pk.make_ramp(['#1E1418', '#3A2826', '#5A4034', '#7E5C44', '#A8805A', '#D4AC7C']),
    'la_boil_lawn': pk.make_ramp(['#10201A', '#1E3622', '#34522A', '#56722E', '#88963E', '#C4BC62']),
    'la_boil_bark': pk.make_ramp(['#120E14', '#221A20', '#382A2C', '#54403A', '#7A604E', '#A68A6A']),
    'la_boil_moss': pk.make_ramp(['#2A3030', '#465048', '#6A7462', '#909880', '#B8BCA0', '#DCDCC4']),
    'la_boil_dog': pk.make_ramp(['#24120E', '#4A2616', '#784022', '#A4602E', '#CC8A48', '#F0BC7C']),
    'la_boil_white': pk.make_ramp(['#4E4458', '#7E7484', '#AEA4A8', '#D6CCC4', '#F2E8DA', '#FFFAF0']),
    'la_boil_flame': pk.make_ramp(['#140E3A', '#1E2484', '#2C52CC', '#4C8CF0', '#8CC8FF', '#D8F2FF']),
    'la_boil_chair': pk.make_ramp(['#1A0C2C', '#341650', '#542478', '#7A3CA0', '#A468C4', '#D0A4E4']),
    'la_boil_cooler': pk.make_ramp(['#0C2232', '#164058', '#22647E', '#3C8EA4', '#78BCC8', '#C4E6E8']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def col(h):
    return np.array(rgb(h), float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


STEPS = beat(FRAMES - 1) + 1    # 32 beat steps a loop

# ---- layout

SKY = [(0, '#B2A2CC'), (8, '#C8AECA'), (16, '#E2C0BC'), (23, '#F4D2AC'), (30, '#FCE0A6')]
FENCE_TOP, FENCE_FOOT = 28, 41      # the fence's top row (between dog-ears) and its last row
NEAR_Y, FAR_Y = 64.0, 36.0          # the table top's near (just under the panel) and far edges (rows)
NEAR_HALF, FAR_HALF = 23.0, 11.0    # its half-widths there
VPX = 32.0                          # the vanishing point the table's sides run to
VPY = (FAR_HALF * NEAR_Y - NEAR_HALF * FAR_Y) / (FAR_HALF - NEAR_HALF)
K = (NEAR_Y - VPY) / (FAR_Y - VPY) - 1.0
POT = (47, 57, 28, 41)              # the pot's columns and rows, inclusive
TRUNK = 55                          # the oak trunk's first column


def table_row(d):
    """The row of the table top at depth d (0 at the near row, 1 at the far edge), and its scale."""
    s = 1.0 / (1.0 + K * d)
    return VPY + (NEAR_Y - VPY) * s, s


def table_uv(x, y):
    """The table point (across -1..1, depth) seen at a panel point, or None off its plane."""
    if y <= VPY:
        return None
    s = (y - VPY) / (NEAR_Y - VPY)
    d = (1.0 / s - 1.0) / K
    u = (x - VPX) / (NEAR_HALF * s)
    return u, d


def on_table(x, y):
    uv = table_uv(x + 0.5, y + 0.5)
    return uv is not None and abs(uv[0]) <= 1.0 and 0.0 <= uv[1] <= 1.0 + 1e-6


# ---- the yard behind

def sky(im, art):
    for y in range(N):
        c = col(pk.stops_colour(SKY, min(y, 30)))
        for x in range(N):
            g = math.hypot(x + 6, (y - 30) * 1.6)          # the low sun's warmth, off the left edge
            w = 0.55 * max(0.0, 1 - g / 34.0) ** 1.4
            im[y, x] = c + (col('#FFE6A8') - c) * w


def far_trees(im):
    """The neighbours' trees over the fence: soft hazy masses, low beside the clock's space."""
    for x in range(N):
        top = 25.6 - 3.4 * pk.vnoise(x, 0, 3.0, 31) ** 1.5
        if 10 <= x <= 54:
            top = max(top, 25.0)
        for y in range(int(top), FENCE_TOP + 2):
            t = min(1.0, (y - top) / 2.5)
            c = ramp('la_cypress', 3.6 - 0.8 * t + 0.6 * pk.vnoise(x, y, 3.0, 32))
            c = c + (col('#E8C0A0') - c) * 0.42                        # hazed toward the evening
            a = 1.0 if y >= top + 1 else (top + 1 - y < 1) * (1 - (top - int(top)))
            im[y, x] = im[y, x] + (c - im[y, x]) * min(1.0, max(a, 0.0) if y < top + 1 else 1.0)


def fence(im):
    """A weathered board fence across the yard: boards with dog-eared tops, lit gold from the left, its foot in shade."""
    for x in range(N):
        b = x // 4
        i = x % 4
        top = FENCE_TOP + (1 if i in (0, 3) else 0)
        tone = 3.0 + 0.5 * pk.noise(b, 3, 41) - 0.25 * (i == 3)
        for y in range(top, FENCE_FOOT + 1):
            s = tone + 0.5 * (pk.vnoise(x * 0.5, y * 2.2, 3.0, 42) - 0.5)
            s += 0.9 * smoothstep((34 - y) / 5.0) * max(0.0, 1 - x / 70)    # the low sun on the upper boards
            s -= 1.2 * smoothstep((y - 36) / 5.0)                          # the shade of the yard toward its foot
            if i == 3:
                s -= 0.8                                                   # the gap between boards
            if y == top:
                s += 1.2
            im[y, x] = ramp('la_boil_fence', s)
        if i == 0:
            im[top, x] = ramp('la_boil_fence', 4.6)
    for x in range(N):                                                     # the rail's shadow line
        im[33, x] = im[33, x] * 0.82 + ramp('la_boil_fence', 1.6) * 0.18


def lawn(im):
    for y in range(FENCE_FOOT + 1, N):
        for x in range(N):
            t = (y - FENCE_FOOT) / (N - FENCE_FOOT)
            s = 3.4 + 0.9 * t + 0.6 * (pk.vnoise(x * 0.7, y * 1.6, 3.0, 51) - 0.5)
            s += 0.5 * max(0.0, 1 - x / 40) * smoothstep(t * 2)             # the sun from the left
            im[y, x] = ramp('la_boil_lawn', s)


def oak(im, art):
    """The live oak: its trunk at the right edge behind the pot, its limbs over the top, leaf masses and moss."""
    # trunk
    for y in range(0, 46):
        x0 = TRUNK - (2 if y > 40 else 0) + (1 if y < 14 else 0)
        for x in range(x0, N):
            u = (x - x0) / (N - x0)
            s = 2.4 + 1.6 * smoothstep((0.35 - u) / 0.35) + 0.7 * (pk.vnoise(x * 1.5, y * 0.35, 2.0, 61) - 0.5)
            if x == x0:
                s += 0.8
            im[y, x] = ramp('la_boil_bark', s)
    # limbs: thick dark curves out of the trunk over the top
    limbs = [((58, 12), (40, -2), (18, 2), 3.0), ((56, 6), (50, -4), (64, -3), 2.6)]
    if art:
        limbs += [((57, 16), (36, 6), (10, 8), 2.2), ((20, 4), (8, 4), (-2, 12), 1.8)]
    else:
        limbs += [((14, 1), (6, 2), (-2, 9), 1.8)]
    for (a, b, c, w) in limbs:
        for j in range(161):
            t = j / 160
            x = (1 - t) ** 2 * a[0] + 2 * t * (1 - t) * b[0] + t * t * c[0]
            y = (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * b[1] + t * t * c[1]
            r = w * (1 - 0.5 * t)
            for yy in range(int(y - r - 1), int(y + r + 2)):
                for xx in range(int(x - r - 1), int(x + r + 2)):
                    if not art and 11 <= xx <= 53 and yy >= 3:
                        continue
                    if 0 <= xx < N and 0 <= yy < N and math.hypot(xx + 0.5 - x, yy + 0.5 - y) < r:
                        im[yy, xx] = ramp('la_boil_bark', 1.8 + 1.2 * ((yy + 0.5) < y - r * 0.3))
    # leaf masses: lumpy clouds of small leaves, dark beneath, lit above
    masses = [(60, 3, 9, 6), (48, 0, 9, 4), (30, -2, 12, 4.5), (12, -1, 10, 4.5), (2, 4, 7, 7), (62, 18, 4, 5)]
    if art:
        masses += [(38, 6, 8, 4), (22, 7, 7, 3.5), (6, 12, 5, 5)]
    for (cx, cy, rx, ry) in masses:
        for y in range(max(0, int(cy - ry - 2)), min(N, int(cy + ry + 2))):
            for x in range(max(0, int(cx - rx - 2)), min(N, int(cx + rx + 2))):
                d = math.hypot((x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry)
                d += 0.45 * (pk.vnoise(x, y, 2.2, 71) - 0.5)
                if d < 1.0:
                    if not art and 11 <= x <= 53 and y >= 4:
                        continue
                    up = (cy - (y + 0.5)) / ry
                    s = 2.0 + 1.4 * up + 1.3 * (pk.vnoise(x * 1.3, y * 1.3, 1.6, 72) - 0.4) - 0.8 * d
                    s += 0.5 * max(0.0, 1 - x / 50)
                    im[y, x] = ramp('la_cypress', s)
    # Spanish moss: shaggy grey-green clumps hanging from the limbs, wide at the top and thinning to a wisp
    strands = [(2, 6, 18), (6, 7, 14), (9, 5, 12), (57, 8, 22), (61, 10, 26)]
    if art:
        strands += [(17, 6, 16), (36, 9, 17), (46, 5, 12)]
    for (x0, y0, y1) in strands:
        for y in range(y0, y1 + 1):
            t = (y - y0) / max(1, y1 - y0)
            xc = x0 + 0.5 + 0.6 * math.sin(t * 2.6 + x0)
            w = 1.3 * (1 - t) + 0.45
            for x in range(int(xc - w - 1), int(xc + w + 2)):
                cov = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - xc)))
                if cov <= 0 or not (0 <= x < N) or (not art and 10 <= x <= 54 and y >= 4):
                    continue
                st = 4.6 - 1.6 * t + 0.8 * (pk.noise(x, y, 81) - 0.5)
                a = cov * (0.9 - 0.45 * t) * (0.65 + 0.35 * pk.noise(x, y, 82))
                im[y, x] = im[y, x] + (ramp('la_boil_moss', st) - im[y, x]) * a


def lights(im):
    """Art only: a string of party lights, not yet lit, swagged from the oak across the sky."""
    pts = []
    for (a, b, sag) in (((56, 12), (28, 10), 6.0), ((28, 10), (2, 13), 5.0)):
        for j in range(121):
            t = j / 120
            x = a[0] + (b[0] - a[0]) * t
            y = a[1] + (b[1] - a[1]) * t + 4 * sag * t * (1 - t)
            pts.append((x, y))
    seen = set()
    for (x, y) in pts:
        q = (int(round(x)), int(round(y)))
        if q in seen or not (0 <= q[0] < N and 0 <= q[1] < N):
            continue
        seen.add(q)
        im[q[1], q[0]] = im[q[1], q[0]] * 0.35 + col('#3A2E3A') * 0.65
    xs = sorted({q[0] for q in seen})
    for x in xs[2::5]:
        y = max(q[1] for q in seen if q[0] == x)
        for j, c in enumerate(('#C8B49A', '#E8D6B8')):
            if y + 1 + j < N:
                im[y + 1 + j, x] = col(c)


# ---- the pot, burner and gas bottle

def pot(im):
    x0, x1, y0, y1 = POT
    w = x1 - x0
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            u = (x - x0 + 0.5) / (w + 1)
            # a cylinder lit from the left: a bright band left of centre, a dark edge right
            s = 4.6 + 3.6 * math.exp(-((u - 0.3) / 0.13) ** 2) - 3.0 * smoothstep((u - 0.6) / 0.4)
            s -= 1.0 * smoothstep((0.12 - u) / 0.12)
            s += 0.25 * (pk.vnoise(x, y * 0.3, 2.0, 91) - 0.5)
            if y == y1:
                s -= 1.2
            im[y, x] = ramp('la_boil_pot', s)
    # the rim, an open mouth seen from a little above: a bright lip round a dark inside
    for x in range(x0, x1 + 1):
        im[y0, x] = ramp('la_boil_pot', 8.6 if x < x0 + 6 else 6.4)
    for x in range(x0 + 1, x1):
        im[y0 - 1, x] = ramp('la_boil_pot', 7.4 if x < x0 + 6 else 5.6)
        im[y0 + 1, x] = ramp('la_boil_pot', 6.2 if x < x0 + 5 else 4.4)
    for x in range(x0 + 2, x1 - 1):
        im[y0 - 1, x] = ramp('la_boil_pot', 1.2)
    for x in (x0 + 1, x1 - 1):
        im[y0 - 1, x] = ramp('la_boil_pot', 6.8 if x == x0 + 1 else 4.6)
    im[y0 - 2, x0 + 3:x1 - 2] = ramp('la_boil_pot', 7.8)
    # two riveted side handles
    for (hx, s) in ((x0 - 1, 6.0), (x1 + 1, 3.0)):
        im[y0 + 2, hx] = ramp('la_boil_pot', s)
        im[y0 + 3, hx] = ramp('la_boil_pot', s - 1.4)


def burner(im):
    """The propane burner under the pot: a squat black ring on three splayed legs, and the gas bottle beside it."""
    x0, x1, _, y1 = POT
    for x in range(x0 - 1, x1 + 2):
        im[y1 + 1, x] = ramp('la_iron', 4.0 if x < x0 + 4 else 2.6)
        im[y1 + 3, x] = ramp('la_iron', 3.2 if x < x0 + 4 else 1.8)
    for x in range(x0, x1 + 1):
        im[y1 + 2, x] = ramp('la_iron', 0.8)
    for (lx, dx) in ((x0, -1), (x0 + 5, 0), (x1, 1)):
        for j in range(4):
            q = (lx + (dx if j >= 2 else 0), y1 + 4 + j)
            im[q[1], q[0]] = ramp('la_iron', 2.8 if dx <= 0 else 1.6)
    # shadow on the grass
    for y in range(y1 + 6, y1 + 9):
        for x in range(x0 - 3, x1 + 5):
            if 0 <= x < N:
                im[y, x] = im[y, x] * (0.72 + 0.08 * abs(y - y1 - 7))
    # the gas bottle, white-grey, at the trunk's foot
    rows = ['.cc..',
            'aAhaa',
            'aAhab',
            'aAhab',
            'aAhab',
            'aAhab',
            'aAhab',
            'aAaab',
            '.bbb.']
    leg = {'a': ramp('la_boil_white', 3.6), 'A': ramp('la_boil_white', 4.6), 'h': ramp('la_boil_white', 5.4),
           'b': ramp('la_boil_white', 2.2), 'c': ramp('la_iron', 3.0)}
    paint_rows(im, 58, 39, rows, leg)


def flame(im, s):
    """The blue flame in the dark gap between the pot's foot and the burner ring: five soft tongues, each breathing
    at its own slow phase between a low and a tall state, a step at a time on the beat, and lapping the pot's foot
    blue when tall."""
    x0, x1, _, y1 = POT
    y = y1 + 1
    for x in range(x0, x1 + 1):
        im[y, x] = ramp('la_boil_flame', 0.6)
    for i, x in enumerate(range(x0 + 1, x1, 2)):
        b = 0.5 + 0.5 * math.cos(2 * math.pi * (s / 16.0 - 0.29 * i))
        im[y, x] = ramp('la_boil_flame', 3.0 + 1.2 * (b > 0.5))
        if b > 0.5:
            im[y1, x] = im[y1, x] * 0.5 + ramp('la_boil_flame', 3.6) * 0.5
        im[y, x + 1] = ramp('la_boil_flame', 1.6 + 0.6 * b)


def paint_rows(im, x0, y0, rows, legend):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend and 0 <= x0 + i < N and 0 <= y0 + j < N:
                im[y0 + j, x0 + i] = legend[ch]


# ---- chair and cooler

def chair(im):
    """A purple camp chair at the table's far end, seen from in front: its back between two dark arm posts, the
    armrests, and the seat's front just above the table."""
    rows = ['.aAAAAAa.',
            '.AhAAAAa.',
            '.AhAAAAa.',
            '.AAAAAaa.',
            'iiaaaaaii',
            'i.sssss.i',
            'i.......i']
    leg = {'a': ramp('la_boil_chair', 2.6), 'A': ramp('la_boil_chair', 3.8), 'h': ramp('la_boil_chair', 5.2),
           's': ramp('la_boil_chair', 4.6), 'i': ramp('la_iron', 2.6)}
    paint_rows(im, 28, 28, rows, leg)


def cooler(im):
    """A teal cooler with a white lid at the front right, its handle a dark slot."""
    rows = ['.wwwwwwwww',
            'WWWWWWWWWW',
            'WwwwwwwwwW',
            'CCCCCCCCCC',
            'CcCddddcCC',
            'CcCCCCCCCC',
            'CcccccccCC',
            'CcccccccCC',
            'CcccccccCC',
            'ccccccccCC',
            'kkkkkkkkkk']
    leg = {'w': ramp('la_boil_white', 7.6), 'W': ramp('la_boil_white', 5.2), 'C': ramp('la_boil_cooler', 5.6),
           'c': ramp('la_boil_cooler', 4.2), 'd': ramp('la_boil_cooler', 1.6), 'k': ramp('la_boil_lawn', 1.2)}
    paint_rows(im, 55, 50, rows, leg)


# ---- the table and its newspaper

def table(im):
    """The table top under newspaper: sheets laid across it, each with columns of soft grey texture, sampled at 4x4 a
    pixel in the table's plane; the paper drapes a row over the sides, and two legs show at the far corners."""
    sheets = [  # centre across, centre depth, half across, half depth, turn: three spreads along the table
        (0.0, 0.2, 1.08, 0.24, 0.02), (0.04, 0.56, 1.1, 0.16, -0.03), (-0.02, 0.86, 1.08, 0.16, 0.025)]
    ss = 4
    for y in range(int(FAR_Y) - 1, int(NEAR_Y) + 1):
        for x in range(N):
            acc, cnt = np.zeros(3), 0
            for j in range(ss):
                for i in range(ss):
                    uv = table_uv(x + (i + 0.5) / ss, y + (j + 0.5) / ss)
                    if uv is None:
                        continue
                    u, d = uv
                    if abs(u) > 1.0 or d < 0.0 or d > 1.0:
                        continue
                    acc += paper_at(u, d, sheets)
                    cnt += 1
            if cnt:
                a = cnt / (ss * ss)
                im[y, x] = im[y, x] * (1 - a) + (acc / cnt) * a
    # the table's far end: a lit lip of paper and its drape in shade
    for x in range(int(VPX - FAR_HALF), int(VPX + FAR_HALF)):
        im[int(FAR_Y) - 1, x] = ramp('la_boil_paper', 7.2 - 0.04 * (x - VPX))
    # the sides: the paper hangs a pixel over each, lit on the left, shaded on the right
    for y in range(int(FAR_Y), int(NEAR_Y)):
        half = NEAR_HALF * (y + 0.5 - VPY) / (NEAR_Y - VPY)
        xl, xr = int(math.floor(VPX - half)) - 1, int(math.ceil(VPX + half))
        for x, st in ((xl, 5.0), (xr, 2.4)):
            if 0 <= x < N:
                im[y, x] = ramp('la_boil_paper', st - 0.6 * ((y * 7 + x) % 5 == 0))
    # the near end: the paper's drape over the edge, the dark under the table, two legs to the grass
    xl, xr = int(VPX - NEAR_HALF) - 1, int(VPX + NEAR_HALF)
    for x in range(xl, xr + 1 if NEAR_Y < N - 2 else xl):
        drop = 2 + (pk.noise(x, 5, 141) > 0.6)
        for j in range(drop):
            st = 4.6 - 1.0 * j - 0.03 * (x - VPX) + 0.4 * (pk.noise(x // 3, 6, 142) - 0.5)
            im[int(NEAR_Y) + j, x] = ramp('la_boil_paper', st)
        for y in range(int(NEAR_Y) + drop, N):
            im[y, x] = im[y, x] * 0.45 + ramp('la_boil_lawn', 0.4) * 0.55
    for lx in (xl + 2, xr - 2) if NEAR_Y < N - 2 else ():
        for y in range(int(NEAR_Y) + 2, N):
            im[y, lx] = ramp('la_boil_fence', 1.8 if lx < VPX else 1.2)
            im[y, lx + 1] = ramp('la_boil_fence', 1.0)


def paper_at(u, d, sheets):
    """The newspaper's colour at a point of the table: the top sheet there, its columns of soft grey texture running
    along the table with pale gutters between them and a few paler breaks in each, lit warmer toward the low sun on
    the left. No letters, words or pictures: only the grey of type seen from a distance."""
    for i, (cu, cd, hu, hd, turn) in reversed(list(enumerate(sheets))):
        a, b = u - cu, (d - cd) * 2.2
        ca, sa = math.cos(turn), math.sin(turn)
        lu, ld = (a * ca - b * sa), (a * sa + b * ca) / 2.2
        if abs(lu) <= hu and abs(ld) <= hd:
            break
    else:
        return ramp('la_boil_paper', 7.0)
    s = 8.2 + 0.5 * (-u)                          # warm light from the left
    mu, md = hu - abs(lu), hd - abs(ld)
    if mu > 0.07 and md > 0.025:
        col_w = (hu - 0.07) * 2 / 5.0
        p = ((lu + hu - 0.07) % col_w) / col_w
        if 0.16 < p < 0.9:                        # a column of type: a soft grey band
            brk = pk.vnoise(math.floor((lu + hu) / col_w) * 7.0 + i * 31, ld * 40.0, 1.0, 151)
            s -= 1.3 if brk > 0.18 else 0.5
    if mu < 0.012 or md < 0.006:
        s -= 1.5                                  # the sheet's edge over the one below
    return ramp('la_boil_paper', s)


# ---- the heap

HEAP = (32.0, 47.0, 14.6, 7.6)     # the heap on the panel: centre x, y, half-width, half-height
LIGHT = np.array([-0.62, -0.55, 0.56])   # the low sun from the left, a little above and behind us
LIGHT = LIGHT / np.linalg.norm(LIGHT)


def heap_edge(x, y):
    """How far inside the heap's outline a point is: above 0 inside. The outline is a low dome, lumpy all round,
    spilling a little toward the front left."""
    cx, cy, rx, ry = HEAP
    ang = math.atan2(y - cy, x - cx)
    wob = 0.09 * math.sin(ang * 5 + 1.0) + 0.06 * math.sin(ang * 9 + 2.3) + 0.05 * math.sin(ang * 14)
    spill = 0.12 * max(0.0, math.cos(ang - 2.4)) ** 3
    r = math.hypot((x - cx) / rx, (y - cy) / ry * (0.8 if y < cy else 1.0))
    e = 1.0 + wob + spill - r
    if y > cy - 3:                               # it lies on the table: never over its sides
        half = NEAR_HALF * (y - VPY) / (NEAR_Y - VPY)
        e = min(e, (half - 0.6 - abs(x - VPX)) / rx)
    return e


def heap_normal(x, y):
    cx, cy, rx, ry = HEAP
    nx = (x - cx) / rx
    ny = (y - cy) / ry * (0.8 if y < cy else 0.7)
    nz = math.sqrt(max(0.05, 1 - min(0.95, nx * nx + ny * ny)))
    n = np.array([nx, ny, nz])
    return n / np.linalg.norm(n)


def heap_light(x, y):
    """How lit the heap is at a panel point, -1..1."""
    return float(heap_normal(x, y) @ LIGHT) * 1.6 - 0.6


# The crawfish, boiled red-orange, each with a dark outline laid round it so it reads as shell: 'R' shell, 'h' and
# 'H' gloss, 'd' the dark line between two tail segments, 't' the tail fan, 'c' a claw, 'A' a thin pale antenna.
# The small ones fill the heap, facing right and mirrored for the other way.
CRAW = [
    ['RhRRc', 'dRdRR'],
    ['hRRR', 'RdRc'],
    ['.hRc', 'RdRR', 'tR..'],
    ['RhRR', 'tdRc'],
    ['tRhRRc', 'tdRdRR'],
]
# The whole crawfish at the heap's front and on the paper, seen from above, facing right: a fan tail, a banded tail
# of four segments, the body, two pincers held forward each opening in a little V, and two thin antennae between.
HERO = ['.........R.R',
        '.......RRRR.',
        't.....R.....',
        'tRdRdhHRRAAA',
        'tRdRdRRRRR..',
        'tRdRdRRRRAAA',
        't.....R.....',
        '.......RRRR.',
        '.........R.R']
HEROES = [(12, 54, False), (26, 55, True), (40, 54, True), (15, 45, False), (37, 46, True)]
CRAW_INK = {'R': 5.0, 'h': 7.4, 'H': 9.0, 'd': 3.0, 't': 6.2, 'c': 4.4, 'A': 8.2}
OUTLINE = 2.2
# short cobs of corn (kernel rows 'Y'/'y', a pale cut end 'e', a darker stub 'k'), round potatoes, and lemon halves
# with a white rind ring round pale flesh
CORN = [['eYyYyYk', 'eyYyYyk'], ['eYyYyk', 'eyYyYk'], ['ee', 'YY', 'yy', 'YY', 'kk']]
POTATO = [['.pP.', 'pPPp', 'qppq', '.qq.'], ['.pP.', 'pPpq', '.qq.']]
LEMON = [['.ww.', 'wLlw', '.yy.'], ['ww.', 'wLw', '.y.']]
KINDS = {
    'craw': {ch: ('la_boil_craw', st) for ch, st in CRAW_INK.items()},
    'corn': {'Y': ('la_boil_corn', 7.4), 'y': ('la_boil_corn', 5.6), 'e': ('la_boil_corn', 9.2),
             'k': ('la_boil_corn', 3.0)},
    'potato': {'P': ('la_boil_potato', 8.0), 'p': ('la_boil_potato', 6.6), 'q': ('la_boil_potato', 4.6)},
    'lemon': {'w': ('la_boil_white', 8.6), 'L': ('la_boil_lemon', 7.8), 'l': ('la_boil_lemon', 6.6),
              'y': ('la_boil_lemon', 5.0)},
}


# the food mixed through the heap, placed by hand on the panel: kind, sprite, mirrored, centre x, y
FOOD = [('corn', 0, False, 24, 42), ('corn', 1, True, 41, 45), ('corn', 2, False, 31, 47), ('corn', 0, True, 46, 50),
        ('corn', 1, False, 21, 50),
        ('potato', 0, False, 30, 41), ('potato', 1, False, 43, 41), ('potato', 0, False, 16, 50),
        ('potato', 1, False, 27, 45), ('potato', 0, False, 36, 50), ('potato', 1, False, 35, 39),
        ('lemon', 0, False, 38, 36), ('lemon', 1, False, 27, 50), ('lemon', 0, False, 19, 44)]
# on the paper beside the heap, where it spilled: a cob, a potato and two crawfish by them
SPILL = [('potato', 0, False, 13, 61), ('corn', 1, False, 50, 62)]


def heap_items(seed=7):
    """The heap's crawfish, top to bottom: (y, x, y, kind, rows, light). Candidates are spread over the heap and kept
    only where they stand clear of those already chosen, so each shows."""
    rnd = random.Random(seed)
    cx, cy, rx, ry = HEAP
    cands = []
    for _ in range(6000):
        x, y = rnd.uniform(cx - rx - 2, cx + rx + 2), rnd.uniform(cy - ry - 3, cy + ry + 2)
        if heap_edge(x, y) > 0.04:
            cands.append((x, y))
    rnd.shuffle(cands)
    chosen, items = [(fx, fy) for (_, _, _, fx, fy) in FOOD], []
    for (x, y) in cands:
        if any(abs(x - qx) < 4.3 and abs(y - qy) < 2.3 for qx, qy in chosen):
            continue
        chosen.append((x, y))
        rows = rnd.choice(CRAW)
        if rnd.random() < 0.5:
            rows = [row[::-1] for row in rows]
        items.append((y, int(round(x - len(rows[0]) / 2)), int(round(y - len(rows) / 2)), 'craw', rows,
                      heap_light(x, y)))
    items.sort(key=lambda it: it[0])
    return items


def food_items(spec):
    out = []
    for (kind, i, flip, x, y) in spec:
        rows = {'corn': CORN, 'potato': POTATO, 'lemon': LEMON, 'craw': CRAW}[kind][i]
        if flip:
            rows = [row[::-1] for row in rows]
        lit = heap_light(x, y) if heap_edge(x, y) > 0 else 0.2
        out.append((y, int(round(x - len(rows[0]) / 2)), int(round(y - len(rows) / 2)), kind, rows, lit))
    out.sort(key=lambda it: it[0])
    return out


def lay_item(im, x0, y0, kind, rows, lit, shadow=True, outline=OUTLINE):
    """One item of the heap at whole pixels, in its own colours, a little lighter on the heap's top and darker at its
    foot. A crawfish gets a dark outline all round (never round its antennae); the food a dark row beneath it."""
    legend = KINDS[kind]
    h, w = im.shape[:2]
    hh, ww = len(rows), max(len(r) for r in rows)

    def get(i, j):
        return rows[j][i] if 0 <= j < hh and 0 <= i < len(rows[j]) else '.'
    if kind == 'craw':
        for j in range(-1, hh + 1):
            for i in range(-1, ww + 1):
                if get(i, j) == '.' and any(get(i + a, j + b) not in '.A' for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    if 0 <= x0 + i < w and 0 <= y0 + j < h:
                        im[y0 + j, x0 + i] = ramp('la_boil_craw', outline)
    elif shadow:
        for i in range(len(rows[-1])):
            q = (x0 + i, y0 + hh)
            if 0 <= q[0] < w and 0 <= q[1] < h and rows[-1][i] != '.':
                im[q[1], q[0]] = im[q[1], q[0]] * 0.5 + ramp('la_boil_craw', 1.4) * 0.5
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend and 0 <= x0 + i < w and 0 <= y0 + j < h:
                rmp, st = legend[ch]
                im[y0 + j, x0 + i] = ramp(rmp, st + 0.5 * lit)


def seasoning(im, mask):
    """A few brown specks of boil seasoning on the paper round the heap, scattered unevenly."""
    rnd = random.Random(23)
    n = 0
    while n < 26:
        x, y = rnd.randint(12, 52), rnd.randint(40, 63)
        if not on_table(x, y) or mask[y, x] or heap_edge(x + 0.5, y + 0.5) > -0.25:
            continue
        im[y, x] = im[y, x] * 0.45 + col('#8A4A2C') * 0.55
        n += 1


def heap(im):
    """The heap: the damp paper round it and its shadow toward the right, the heap shaded as one red dome, then its
    crawfish top to bottom and the corn, potatoes and lemons among them. Returns the items and the heap's mask."""
    mask = np.zeros((N, N), bool)
    for y in range(N):
        for x in range(N):
            if not on_table(x, y):
                continue
            e = heap_edge(x + 0.5, y + 0.5)
            sh = heap_edge(x + 0.5 - 3.0, y + 0.5 - 1.0)
            if e > -0.12 or sh > 0:
                im[y, x] = im[y, x] * 0.84 + col('#9A6A48') * 0.16
            if sh > 0 and e <= 0:
                im[y, x] = im[y, x] * 0.8 + col('#5A3A40') * 0.2
    for y in range(N):
        for x in range(N):
            if heap_edge(x + 0.5, y + 0.5) > 0:
                mask[y, x] = True
                st = 3.6 + 0.6 * heap_light(x + 0.5, y + 0.5) + 0.5 * (pk.vnoise(x, y, 1.5, 113) - 0.5)
                im[y, x] = ramp('la_boil_craw', st)
    items = heap_items()
    food = food_items(FOOD)
    for it in items:
        lay_item(im, *it[1:])
    for it in food:
        lay_item(im, *it[1:])
    for (_, x0, y0, kind, rows, lit) in food_items(SPILL):
        lay_item(im, x0, y0, kind, rows, 0.2)
    seasoning(im, mask)
    for (x0, y0, flip) in sorted(HEROES, key=lambda h: h[1]):
        lay_item(im, x0, y0, 'craw', [r[::-1] for r in HERO] if flip else HERO, 0.4, outline=0.6)
    return items, mask


# ---- the dog: a brown and white mutt, sitting, in profile facing right

DOG_INK = {'B': ('la_boil_dog', 4.4), 'b': ('la_boil_dog', 2.8), 'D': ('la_boil_dog', 1.8),
           'W': ('la_boil_white', 7.8), 'w': ('la_boil_white', 5.4), 'n': ('la_iron', 1.0), 'e': ('la_boil_dog', 1.0)}
DOG = {
    'sit': ['.......bbb..',
            '......bBBBB.',
            '.....DDBeBWW',
            '.....DDBBWWn',
            '......DbWw..',
            '......bBWW..',
            '.....bBBWW..',
            '....bBBBWW..',
            '...bBBBBWW..',
            '..bBBBBbWW..',
            '..bBBBbbWW..',
            '.bbwwbb.wW..'],
    'tilt': ['......bbb...',
             '.....DBBBB..',
             '.....DDBeBW.',
             '......DBBWWW',
             '......bbWWWn',
             '......bBWW..',
             '.....bBBWW..',
             '....bBBBWW..',
             '...bBBBBWW..',
             '..bBBBBbWW..',
             '..bBBBbbWW..',
             '.bbwwbb.wW..'],
    'up': ['.......bbb..',            # stretching up hopefully: the same head on a longer neck
           '......bBBBB.',
           '.....DDBeBWW',
           '.....DDBBWWn',
           '......DbWw..',
           '......bBWW..',
           '......bBWW..',
           '.....bBBWW..',
           '....bBBBWW..',
           '...bBBBBWW..',
           '..bBBBBbWW..',
           '..bBBBbbWW..',
           '.bbwwbb.wW..'],
    'paw': ['.......bbb..',           # a front paw lifted toward the table, brown leg, white foot
            '......bBBBB.',
            '.....DDBeBWW',
            '.....DDBBWWn',
            '......DbWw..',
            '......bBWW..',
            '.....bBBWWbb',
            '....bBBBWW.W',
            '...bBBBBWw..',
            '..bBBBBbWw..',
            '..bBBBbbW...',
            '.bbwwbb.w...'],
}
# the tail, lying out behind: swept up, across, down
TAIL = {0: [(1, 9), (0, 8)], 1: [(1, 10), (0, 10)], 2: [(1, 11), (0, 11)]}
DOG_X, DOG_Y = 0, 47


def dog_state(s):
    """The dog's pose, its x offset and its tail at beat step s: it watches with its tail sweeping, tilts its head,
    shuffles a step closer, lifts a paw, puts it down, shuffles back, looks up hopefully, and watches again."""
    pose, dx = 'sit', 0
    if 6 <= s < 9:
        pose = 'tilt'
    if 11 <= s < 23:
        dx = 1
    if 14 <= s < 20:
        pose = 'paw'
    if 24 <= s < 28:
        pose = 'up'
    tail = (0, 1, 2, 1)[(s // 2) % 4] if s < 11 or s >= 23 else 1
    return pose, dx, tail


def lay_dog(im, s):
    pose, dx, tail = dog_state(s)
    x0, y0 = DOG_X + dx, DOG_Y
    for x in range(x0 + 1, x0 + 11):                  # its shadow on the grass
        if 0 <= x < N and y0 + 12 < N:
            im[y0 + 12, x] = im[y0 + 12, x] * 0.7
    for (tx, ty), c in zip(TAIL[tail], (ramp('la_boil_dog', 4.6), ramp('la_boil_white', 7.0))):
        q = (x0 + tx, y0 + ty)
        if 0 <= q[0] < N:
            im[q[1], q[0]] = c                          # a brown tail with a white tip
    rows = DOG[pose]
    y0 -= len(rows) - 12                                # a taller pose stands on the same paws
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in DOG_INK and 0 <= x0 + i < N:
                im[y0 + j, x0 + i] = ramp(*DOG_INK[ch])


# ---- the steam

def steam(im, s, art, mask):
    """Steam off the pot, a widening column dense at the mouth and leaning right, and off the heap, thin wisps in
    front of the fence. Each pixel thickens and thins twice a loop as the steam rises. On the face the pot's steam
    stays in the right-hand columns above row 28 and the heap's stays below it."""
    x0, x1, y0, _ = POT
    cx0 = (x0 + x1) / 2 + 1
    for y in range(0, y0 - 1):
        j = y0 - 1 - y
        xc = cx0 + 0.28 * j + 1.2 * math.sin(j / 4.0)
        w = 2.6 + 0.22 * j
        for x in range(int(xc - w - 2), int(xc + w + 3)):
            if not (0 <= x < N):
                continue
            if not art and x <= 55 and y <= 28:
                continue
            dd = abs(x + 0.5 - xc) / w
            if dd >= 1.2:
                continue
            a = 1.0 * max(0.0, 1 - j / 32.0) * max(0.0, 1 - dd / 1.2) ** 1.1
            a *= 0.55 + 0.45 * pk.vnoise(x * 1.2, y * 0.8, 2.4, 121)
            ph = j / 13.0 + 0.2 * pk.vnoise(x, y, 3.0, 122)
            a *= 0.55 + 0.45 * math.cos(2 * math.pi * (2 * s / STEPS - ph))
            if not art and x <= 58 and y <= 28:
                a *= (x - 55) / 4.0
            if a > 0.02:
                im[y, x] = im[y, x] + (col('#FFF8EE') - im[y, x]) * min(0.9, a)
    # off the heap: three wisps of unlike height, rising from its top in front of the fence
    for (wx, foot, top, amp, ph0) in ((29.0, 44, 29, 0.6, 0.0), (37.0, 45, 32, 0.5, 0.4), (23.0, 46, 35, 0.4, 0.7)):
        for y in range(top, foot):
            j = foot - y
            xc = wx + 0.12 * j + 0.9 * math.sin(j / 3.0 + ph0 * 5)
            w = 1.1 + 0.1 * j
            for x in range(int(xc - w - 2), int(xc + w + 3)):
                if not (0 <= x < N) or (not art and y <= 28):
                    continue
                dd = abs(x + 0.5 - xc) / w
                if dd >= 1.2:
                    continue
                a = amp * min(1.0, j / 3.0) * max(0.0, 1 - j / (foot - top + 1)) * max(0.0, 1 - dd / 1.2) ** 1.5
                a *= 0.6 + 0.4 * pk.vnoise(x * 1.3, y * 0.7, 2.0, 131)
                ph = ph0 + j / 12.0 + 0.15 * pk.vnoise(x, y, 3.0, 132)
                a *= 0.5 + 0.5 * math.cos(2 * math.pi * (2 * s / STEPS - ph))
                if a > 0.02:
                    im[y, x] = im[y, x] + (col('#FFF8EE') - im[y, x]) * min(0.7, a)


# ---- the light toward dusk

def dusk_level(s):
    return pk.hold(s, STEPS, (10, 18), (22, 30))


def dusk(im, s, art):
    a = 0.3 * dusk_level(s)
    if a <= 0:
        return
    tint = np.array([0.86, 0.76, 0.92])
    add = np.array([12.0, 0.0, 22.0])
    w = np.ones((N, N))
    if not art:
        yy = np.arange(N)[:, None] * np.ones((1, N))
        w = np.clip((yy - 27.0) / 5.0, 0, 1)
    im[:] = im + ((im * tint + add) - im) * (a * w)[..., None]


# ---- the sliding crawfish

SLIDERS = [  # sprite, mirrored, x, y at frame 0, and where it has slid to (dx, dy) from each beat step on
    (3, False, 41, 40, {0: (0, 0), 9: (0, 1), 10: (1, 2), 12: (1, 3), 13: (2, 4),
                        27: (1, 3), 28: (1, 2), 29: (0, 1), 30: (0, 0)}),
    (0, True, 18, 40, {0: (0, 0), 16: (0, 1), 17: (-1, 2), 19: (-1, 3), 26: (-1, 2), 28: (0, 1), 29: (0, 0)}),
]


def slider_at(path, s):
    """Where a sliding crawfish is at beat step s: it slips down the heap's edge in small steps, rests, and works
    back into its place while the light comes back, a step at a time, so frame 0 finds it where it began."""
    return path[max(k for k in path if k <= s)]


# ---- frames

_STATIC = {}


def static(art):
    if art in _STATIC:
        return _STATIC[art]
    im = np.zeros((N, N, 3))
    sky(im, art)
    far_trees(im)
    if art:
        lights(im)
    fence(im)
    lawn(im)
    oak(im, art)
    chair(im)
    burner(im)
    pot(im)
    cooler(im)
    table(im)
    items, mask = heap(im)
    _STATIC[art] = (im, items, mask)
    return _STATIC[art]


def frame(k, art):
    im0, items, mask = static(art)
    im = im0.copy()
    s = beat(k)
    flame(im, s)
    for (i, flip, x, y, path) in SLIDERS:
        dx, dy = slider_at(path, s)
        rows = [r[::-1] for r in CRAW[i]] if flip else CRAW[i]
        lay_item(im, x + dx, y + dy, 'craw', rows, 0.4)
    dusk(im, s, art)
    lay_dog(im, s)
    steam(im, s, art, mask)
    return np.clip(im, 0, 255)


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([frame(k, art) for k in range(FRAMES)])
    return _FILM[art]


def paint(v):
    frames = film(v.art).round()
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in frames], 'boil')


def look(keys=(0, 9, 15, 20, 26, 33, 40, 45)):
    """A quick review without building: the listed frames of both versions at 8x, and at 1x and 2x."""
    from PIL import Image
    d = os.path.join(pk.DESIGNS, SLUG)
    os.makedirs(d, exist_ok=True)
    for art in (False, True):
        fr = film(art)
        name = 'art' if art else 'face'
        im = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        for i, k in enumerate(keys):
            im.paste(Image.fromarray(fr[k].round().astype('uint8')).resize((512, 512), 0), (i % 4 * 516, i // 4 * 516))
        im.save(os.path.join(d, f'look-{name}.png'))
        im = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(keys):
            f = Image.fromarray(fr[k].round().astype('uint8'))
            im.paste(f, (8 + i * 136, 8))
            im.paste(f.resize((128, 128), 0), (8 + i * 136, 80))
        im.save(os.path.join(d, f'look-panel-{name}.png'))


if __name__ == '__main__':
    if '--look' in sys.argv:
        look()
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'sky': [(y, pk.stops_colour(SKY, y)) for y in range(0, 28, 3)]})
    pk.finish(problems, code)
