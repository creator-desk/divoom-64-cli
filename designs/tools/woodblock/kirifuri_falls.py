"""kirifuri-falls: Kirifuri Falls, the eighth print of Artists I: The Floating World.

After Katsushika Hokusai, Kirifuri Waterfall at Kurokami Mountain (c. 1832), drawn by us
from the print's composition: never copied, traced or downsampled from a scan or a
photograph.

The picture. A tall waterfall pours over the top of a steep cliff. Near the top it is one
broad pale sheet, faint blue lines running down it; part way down it breaks into eight
strands from one pixel wide to four, some joining and parting again, with thin blue-grey
veils of spray between them. The water stays one body, and no rock shows inside it (dark
islands read as eyes, dark gaps running down to the foot as a hand). Its outline, keylined in
Prussian blue, is broken by steps of the cliff that bite in from the left and the right at
unlike heights, the water leaping white off each. It ends in a lumpy heap of foam in a
Prussian-blue pool. The cliff is built of rounded rocks in pine green, Prussian blue and
indigo, the lower ones in front of the upper like scales, each with a dark keyline and a lit band along
its rounded top: greener high up where flat-tufted pines stand on the crowns, bluer low
down by the water. Above the crowns, in the upper corners, the sky is a Prussian bokashi
thinning to Hokusai's grey-yellow. Bottom left, three small pilgrims in wide straw hats and
pale robes stand on an ochre ledge before the falls: one holds a hand out before the chest,
one leans on a staff, one carries an indigo bundle. Flat areas only: no grain, no dithering.

The loop, 32 frames at 160 ms (5.12 s), calm and seamless. The water is a pale blue-white
body with Hokusai's blue-grey lines in it: a few staggered lines down the broad sheet and
the veils between the strands. Near-white streaks pour down every lane of the sheet and on
down the strands under it: each a soft lead, a bright core and a fading tail, 6-7 px long,
48 luma over the body at its core and 28 at its edge; every third one is a weaker streak in
the edge tone only. They are 16 px apart and fall 1.5 px a frame at the lip, speeding to
about 2 px a frame and drawing out longer at the foot, each strand at its own phase, so
the fall never pulses as one. A line or a veil lifts one step under a streak, so no
streak crosses it. A pixel brightens once and fades once as a streak passes and is lit
again only 1.7 s later. At the foot the spray swells once a loop, a puff swells twice a
loop at five places along the foot, each at its own phase, and a slow churn moves
through it; two slow ripple rings, one pixel thick, spread across the pool from the foot.
The foot's colours are held at least three frames each, so nothing there flicks up and
back. Nothing else moves.

The face. The clock sits on the Prussian band over x 12-52, y 4-24. The cliff rises to the
top only in the side columns, pines on its crowns; under the clock a rounded crown meets
row 26 and the falls pour from there between two dark rocks with green tops that hold the
lip from row 28 down (`mouth`), a shorter sheet breaking into the same eight strands. The top two rows of water, beside the clock, are still; the streaks run from row
28 down.

The art version is the whole composition: the falls from the panel's top edge to the pool,
the cliff's crowns and pines lower so the sky's bokashi shows in the upper corners.
"""
import json
import math
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import woodblock_kit as wk  # noqa: E402
from woodblock_kit import N, mix, near_calm, stops_colour, noise, hexof  # noqa: E402

SLUG = 'kirifuri-falls'
FRAMES = 32
SPEED = 160
META = {"title": "Kirifuri Falls", "category": "creative",
        "description": "After Katsushika Hokusai, Kirifuri Waterfall at Kurokami Mountain (c. 1832). "
                       "Bright water pours down the dark cliff in long veils while "
                       "the spray churns and ripples spread across the pool, and three pilgrims look up. "
                       "#ukiyoe #hokusai #pixelart"}

# ---- the print's colours

SKY = wk.SKY_YELLOW
# The water, darkest first: Hokusai's blue-grey lines down the water, the fall's pale
# blue-white body, and a streak's soft edge and its near-white core (luma about 165, 200,
# 228 and 248: a streak stands 30 and 48 above the body round it).
BAND = '#8DABC2'                              # the blue-grey lines down the sheet, the veils of spray
WATER = ['#B6CEDD', '#D9E8F0', '#F4F9FB']     # body, a streak's edge, a streak's core
POOL_RING = ['#3A6690', '#4A7499']            # a slow ripple ring on the pool: faint, fainter
KEY = '#163258'                               # the falls' Prussian keyline
POOL = ['#1F4776', '#2C5884']                 # the pool at the foot: deep, and its lighter top
MIST = '#E4ECEC'
FOAM = '#E4ECEC'

ROCK = {
    # family: (keyline, shadow, flat, lit top)
    'g': (hexof('pine', 1), hexof('pine', 2.5), hexof('pine', 4), hexof('pine', 6)),
    'b': (hexof('prussian', 1), hexof('prussian', 2.5), hexof('prussian', 4), hexof('prussian', 6)),
    'i': (hexof('indigo', 1), hexof('indigo', 2.5), hexof('indigo', 4), hexof('indigo', 6)),
}
CLIFF_BASE = hexof('indigo', 2)
PINE = hexof('pine', 3)
PINE_DK = hexof('pine', 1)
TRUNK = hexof('sumi', 3)
LEDGE = hexof('ochre', 3)
LEDGE_LIT = hexof('ochre', 5)
LEDGE_DK = hexof('ochre', 1)
HAT = hexof('ochre', 6)
HAT_DK = hexof('ochre', 3)
ROBE = hexof('paper', 8)
ROBE_DK = hexof('paper', 5)
LEG = hexof('sumi', 2)
SKIN = hexof('persimmon', 8)
BUNDLE = hexof('indigo', 6)
STAFF = hexof('ochre', 5)
SASH = hexof('indigo', 3)
ROBE_KEY = hexof('paper', 1)


def sky_stops(art):
    if art:
        return wk.art_sky(SKY, band=wk.BAND_PRUSSIAN, rows=16, top=1.0)
    return wk.face_sky(SKY)


# ---- the cliff

def silhouette(bumps):
    """The cliff's top edge as rounded crowns: {x: top row}, the highest crown at each column."""
    top = {}
    for x in range(N):
        best = N
        for (cx, cy, r) in bumps:
            dx = x + 0.5 - cx
            if abs(dx) < r:
                best = min(best, cy - math.sqrt(r * r - dx * dx))
        top[x] = best
    return top


def lobes_for(L, area):
    """Rounded rocks to cover the cliff: staggered rows of wide ellipses, each row half a rock
    across from the last, jittered, so they overlap like scales with no gap between."""
    rng = random.Random(L['seed'])
    out = []
    ys = sorted({y for (_, y) in area})
    y0 = ys[0] - 2
    r = 0
    y = y0
    while y < N + 6:
        x = -6 + (r % 2) * L['rock_w'] * 0.5 + rng.uniform(-3, 3)
        while x < N + 6:
            rx = L['rock_w'] * rng.uniform(0.55, 0.9)
            ry = L['rock_h'] * rng.uniform(0.75, 1.2)
            # greener high on the cliff where the pines grow, bluer low down by the water
            v = noise(int(x // 7), int(y // 6), L['seed'] + 17) + (y - 32) / 90.0
            fam = 'g' if v < 0.45 else ('b' if v < 0.82 else 'i')
            out.append((x + rng.uniform(-2.5, 2.5), y + rng.uniform(-2, 2), rx, ry, fam))
            x += L['rock_w'] * rng.uniform(0.75, 1.2)
        y += L['rock_h'] * rng.uniform(0.6, 0.85)
        r += 1
    return out


def boulder(px, cx, rx, fam):
    """One rounded rock over the pixels px: {(x, y): colour}, a keyline along its top and a lit band under it."""
    kl, sh, fl, lt = ROCK[fam]
    rim = wk.edge(px, sides=('top',))
    lit = {(x, y + 1) for (x, y) in rim if x + 0.5 < cx + rx * 0.3}
    return {p: kl if p in rim else lt if p in lit else sh if (p[0] + 0.5 - cx) / rx > 0.7 else fl for p in px}


def cliff(L):
    """The cliff: rounded rocks in pine green, Prussian blue and indigo, the lower ones in front
    of the upper like scales, each with its rounded top lit and keylined."""
    top = silhouette(L['crowns'])
    area = {(x, y) for x in range(N) for y in range(N) if y + 0.5 >= top[x]}
    out = {p: CLIFF_BASE for p in area}
    lobes = lobes_for(L, area)
    lobes.sort(key=lambda b: b[1])
    for (cx, cy, rx, ry, fam) in lobes:
        px = {(x, y) for (x, y) in area
              if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1.0}
        if not px:
            continue
        out.update(boulder(px, cx, rx, fam))
    # the edge against the sky: a dark keyline
    for p in wk.edge(area, sides=('top',)):
        out[p] = ROCK['i'][0]
    return out, area, top


PINE_SPRITE = ["..aaa..",
               ".aaaaa.",
               "bbbbbbb",
               "...t...",
               ".aaaa..",
               "bbbbbb.",
               "...t...",
               "...t..."]
PINE_SMALL = [".aa.",
              "aaaa",
              "bbbb",
              ".t..",
              ".t.."]


def pine(x0, y0, small=False):
    """A pine on the cliff's crown: flat tufts, pale on top and dark beneath, a sumi trunk."""
    rows = PINE_SMALL if small else PINE_SPRITE
    legend = {'a': PINE, 'b': PINE_DK, 't': TRUNK}
    return {(x0 + i, y0 + j): legend[ch] for j, row in enumerate(rows) for i, ch in enumerate(row)
            if ch in legend}


# ---- the falls

class Strand:
    """One lane of the sheet: a smooth path from the lip down, its points with arc length, a
    half-width at each point, and its own phase for the streaks."""

    def __init__(self, pts, w0, w1, off):
        self.P = np.array(pts, float)
        seg = np.sqrt((np.diff(self.P, axis=0) ** 2).sum(axis=1))
        self.s = np.concatenate([[0.0], np.cumsum(seg)])
        self.len = self.s[-1]
        self.w0, self.w1, self.off = w0, w1, off

    def near(self, x, y):
        """(distance, arc length, half-width) from the pixel's centre to the path."""
        q = np.array([x + 0.5, y + 0.5])
        d = np.sqrt(((self.P - q) ** 2).sum(axis=1))
        i = int(np.argmin(d))
        t = self.s[i] / self.len
        return d[i], self.s[i], self.w0 + (self.w1 - self.w0) * t


def strands(L):
    out = []
    rng = random.Random(L['seed'] + 1)
    for f, (x0, y0, x1, y1, bow, w0, w1) in enumerate(L['fingers']):
        split = L['split']
        pts = wk.path((x0, y0 - 4), ((x0, split - 2), (x0 + bow, split + 4), (x0 + bow, split + 4)),
                      ((x0 + bow + (x1 - x0 - bow) * 0.3, split + 10),
                       (x1, y1 - (y1 - split) * 0.35), (x1, y1)))
        st = Strand(pts, w0, w1, L['phases'][f] + rng.uniform(-0.04, 0.04))
        st.weak = f % 3
        out.append(st)
    return out


def falls_map(L):
    """Every pixel of the sheet above the split: {(x, y): (lane index, arc length)}, the lines
    between its lanes, and the keyline round it."""
    S = strands(L)
    water, lines = {}, set()
    for y in range(L['lip'], L['split'] + 1):       # one row more, for the keyline beside the last
        for x in range(N):
            hits = []
            for i, st in enumerate(S):
                d, s, w = st.near(x, y)
                if d <= w:
                    hits.append((d, i, s))
            if not hits:
                continue
            hits.sort()
            i = hits[0][1]
            water[(x, y)] = (i, hits[0][2])
            if len(hits) > 1 and abs(hits[0][0] - hits[1][0]) < 0.5 and y > L['lip'] + 1:
                lines.add((x, y))
    key = wk.ring(set(water))
    key = {p for p in key if p[1] >= L['lip'] and 0 <= p[0] < N and p[1] < N}
    return S, water, lines, key


class Lane:
    """One strand of the broken water under the sheet: its centre and half-width at each row, how far
    the water has come there, and the lane of the sheet it flows on from, whose streaks it carries
    on; `late` moves its own streaks out of step with its neighbours', little by little."""

    def __init__(self, L, S, finger, xs, ws, late=0.0, first=None):
        self.parent = S[finger]
        ys = L['lane_rows']
        self.first = L['split'] if first is None else first
        y = np.arange(L['split'], N) + 0.5
        c = np.interp(y, ys, xs)
        for _ in range(3):                                  # round the bends
            c = np.convolve(np.pad(c, 1, mode='edge'), [0.25, 0.5, 0.25], 'valid')
        self.x, self.w = c, np.interp(y, ys, ws)
        s0 = L['split'] - L['lip'] + 4
        self.s = s0 + np.cumsum(np.hypot(1.0, np.diff(c, prepend=c[0])))
        self.late = late * np.clip((y - L['split']) / 16.0, 0, 1)

    def at(self, y, L):
        """(centre, half-width, place in the streaks' measure) at row y."""
        j = y - L['split']
        return self.x[j], self.w[j], fall_coord(self.parent, self.s[j], L) + self.late[j]


def mouth(y0, rows, x0):
    """The lip the fall pours over on the face: dark rocks with green tops that stand before its upper
    corners, and the bend of the water between them. {(x, y): colour}"""
    legend = {'g': ROCK['g'][3], 'G': ROCK['g'][2], 'k': ROCK['g'][0], 'w': FOAM}
    return {(x0 + i, y0 + j): legend[ch] for j, row in enumerate(rows) for i, ch in enumerate(row) if ch in legend}


def broken_water(L, S):
    """The fall under the sheet, down to the pool: strands of unlike width that join and part, thin
    veils of spray between them, and the steps of the cliff that bite into its edges. Returns the
    strands' pixels {(x, y): (strand, place in the streaks' measure)}, the veils' (the same, by the
    nearest strand), and the rocks' and the foam's {(x, y): colour}."""
    lanes = [Lane(L, S, *a) for a in L['lanes']]
    strand, veil, rock, foam, leap = {}, {}, {}, {}, set()
    for (cx, cy, rx, ry, fam) in L['steps']:
        px = {(x, y) for y in range(L['split'], L['pool']) for x in range(N)
              if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1.0}
        rock.update(boulder(px, cx, rx, fam))
        # the water strikes the step's shoulder, leaps off its end and falls clear of it
        side = 1 if cx < L['foam_foot'][0] else -1
        end = max(x * side for x, _ in px) * side + side
        leap |= {q for x, y in px if y < cy for q in ((x, y - 1), (x + side, y))} | {(end, int(cy) + j) for j in range(3)}
    for y in range(L['split'], L['pool'] + 1):
        here = [(ln,) + ln.at(y, L) for ln in lanes if y >= ln.first]
        x0 = min(c - w for _, c, w, _ in here)
        x1 = max(c + w for _, c, w, _ in here)
        for x in range(N):
            q = x + 0.5
            if not x0 <= q <= x1 or (x, y) in rock:
                continue
            ln, c, w, m = min(here, key=lambda h: abs(q - h[1]) - h[2])
            (strand if abs(q - c) <= w else veil)[(x, y)] = (ln.parent, m)
    foam.update({q: FOAM for q in leap if q in strand or q in veil})
    # the foot is a heap of foam, lumpy on top, that bulges into the pool, a shade darker underneath
    heap = {(x, y) for (cx, up, rx, ry) in L['foam'] for y in range(L['pool'] - 4, L['pool'] + 1) for x in range(N)
            if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - L['pool'] + up) / ry) ** 2 <= 1.0}
    cx, rx, ry = L['foam_foot']
    heap |= {(x, y) for y in range(L['pool'], N) for x in range(N)
             if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - L['pool']) / ry) ** 2 <= 1.0}
    for (x, y) in sorted(heap):
        foam[(x, y)] = FOAM if (x, y + 1) in heap else WATER[0]
    return strand, veil, rock, foam


def fall_coord(st, s, L):
    """Where arc length s sits in the streaks' own measure. The water speeds up as it falls:
    a unit of the measure is 1 px at the lip and 1 + accel px at the foot, so a streak
    falls faster and draws out longer on its way down."""
    a = L['accel']
    return st.len / a * math.log(1 + a * s / st.len) if a else s


def streak_level(st, m, k, n, L):
    """The streak's level at place m in the streaks' measure of strand st in frame k: 0 the
    body, 1 a streak's soft edge, 2 its near-white core. Streaks are `period` apart in the fall's measure and
    slide `cycles` periods down a loop, each strand at its own phase. Going up a streak
    from below: a soft lead `lead` long, the bright core `core` long, a fading tail `tail`
    long. Every third streak of a strand is a weak one, its core only an edge tone."""
    P = L['period']
    pos = L['cycles'] * P * k / n + st.off * P - m
    j = math.floor(pos / P)
    rel = pos - j * P                  # 0 at a streak's head, growing up its tail
    if rel >= P - L['lead']:
        lv = 1
    elif rel < L['core']:
        lv = 2
    elif rel < L['core'] + L['tail']:
        lv = 1
    else:
        lv = 0
    if (j + st.weak) % 3 == 0:
        lv = min(lv, 1)
    return lv


# ---- the pilgrims

# Three pilgrims in wide straw hats and pale robes, each its own shape: the brim wider than
# the body, the robe keylined in a dark tone on its shadowed side, a dark sash at the waist and the hem flaring.
# The first holds a hand out before the chest, the elbow bent; the second stands
# straight with a staff taller than he is; the third stoops under an indigo bundle. Each is
# (x offset, rows, bottom row on the ledge).
PILGRIM_FIGS = [
    (0, [".kkk..",
         "kkkkK.",
         "..frd.",
         ".rrrRf",
         ".bbrr.",
         ".rrRd.",
         "rrrrRd",
         ".l..l."]),
    (7, [".....s",
         ".....s",
         "..kk.s",
         "kkkkKs",
         "..fd.s",
         ".rrRfs",
         ".bbbds",
         ".rrRds",
         ".rrRds",
         "rrrrRs",
         ".l.l.s"]),
    (13, [".ii....",
          "iiikkk.",
          "iikkkkK",
          "iiirfd.",
          ".irrRd.",
          "..bbbd.",
          ".rrrRd.",
          "rrrrrRd",
          ".l...l."]),
]
PILGRIM_LEGEND = {'k': HAT, 'K': HAT_DK, 'r': ROBE, 'R': ROBE_DK, 'd': ROBE_KEY, 'b': SASH,
                  'l': LEG, 's': STAFF, 'f': SKIN, 'i': BUNDLE}


def pilgrims(x0, base):
    """The three pilgrims, standing on the ledge with their feet on row `base`."""
    out = {}
    for dx, rows in PILGRIM_FIGS:
        top = base - len(rows) + 1
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in PILGRIM_LEGEND:
                    out[(x0 + dx + i, top + j)] = PILGRIM_LEGEND[ch]
    return out


def ledge(L):
    """The rocky ledge the pilgrims stand on, bottom left: a rounded ochre stone, lit along
    its top under a dark keyline, falling away to the pool on its right."""
    y0 = L['ledge']
    pts = wk.path((-1.0, y0 + 0.5), ((5, y0 - 0.6), (11, y0 - 0.6), (16, y0 + 0.5)),
                  ((20, y0 + 2), (22, y0 + 6), (23, 64.0)), (-1.0, 64.0))
    area = wk.polygon(pts)
    out = {p: LEDGE for p in area}
    top = wk.edge(area, sides=('top', 'right'))
    for (x, y) in top:
        if (x, y + 1) in area:
            out[(x, y + 1)] = LEDGE_LIT
    for p in top:
        out[p] = LEDGE_DK
    for p in wk.line(4, y0 + 5, 9, y0 + 7) + wk.line(13, y0 + 4, 16, y0 + 9):
        if p in area:
            out[p] = LEDGE_DK
    return out


# ---- the two versions

ART = dict(
    seed=3,
    crowns=[(3, 27, 10), (14, 20, 8), (24, 9, 5), (32, 12, 8), (40, 7, 5), (51, 16, 8), (62, 21, 8)],
    rock_w=15, rock_h=9,
    pines=[(9, 1, False), (19, 1, True), (46, 1, False), (56, 1, True)],
    lip=0, split=20,
    fingers=[(29.0, 0, 20.0, 52, -3.0, 1.6, 1.1), (31.0, 0, 25.0, 55, -1.5, 1.6, 1.2),
             (32.5, 0, 31.5, 57, 0.0, 1.6, 1.3), (34.0, 0, 38.0, 55, 1.5, 1.6, 1.2),
             (36.0, 0, 44.0, 51, 3.0, 1.6, 1.1)],
    pool=56, ledge=55, pilgrims=(0, 54),
    feet=[(22.5, 0.0), (27.0, 0.55), (33.0, 0.2), (39.0, 0.75), (43.5, 0.4)],
    mist=(31.0, 55.0, 13.0, 4.0),
    phases=(0.0, 0.55, 0.2, 0.75, 0.4),
    period=16.0, cycles=3, accel=0.35, lead=1.0, core=2.5, tail=3.0,
    rings=2, ring=(8.0, 34.0, 0.28),
    hold=3,
    sheet_lines=[(31, 1, 11), (34, 6, 15), (29, 11, 19)],
    # the broken water's strands: (the lane of the sheet each flows on from, its centre and its
    # half-width at each of lane_rows, how far its streaks fall behind, the row it starts at)
    lane_rows=(20, 28, 31, 38, 43, 46, 57),
    lanes=[(0, (27.0, 26.6, 24.6, 24.2, 24.0, 22.2, 21.8), (0.8, 0.8, 0.8, 0.9, 0.8, 0.8, 1.0), 2.0),
           (0, (28.6, 28.6, 27.2, 26.4, 26.6, 25.4, 25.0), (1.0, 1.0, 1.3, 1.1, 1.1, 1.2, 1.5)),
           (1, (30.6, 31.0, 30.4, 28.6, 28.4, 29.2, 29.4), (0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5), -3.0),
           (2, (32.6, 33.2, 33.0, 32.4, 32.6, 33.2, 33.2), (1.2, 1.4, 1.6, 2.0, 1.7, 1.6, 2.1)),
           (3, (34.8, 35.4, 35.8, 35.6, 36.0, 37.2, 36.8), (0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5), 3.0),
           (3, (36.2, 36.6, 37.0, 39.0, 39.2, 39.8, 39.6), (0.8, 0.7, 0.7, 1.0, 1.1, 1.0, 1.1), -2.0),
           (4, (37.4, 37.8, 38.0, 41.2, 41.6, 42.2, 42.2), (0.7, 0.7, 0.7, 0.6, 0.6, 0.6, 0.7), 2.0),
           (4, (38.0, 38.0, 38.0, 41.5, 42.0, 43.8, 44.4), (0.5, 0.5, 0.5, 0.5, 0.5, 0.6, 0.6), 4.0, 45)],
    foam=[(22.6, -1.3, 2.2, 1.3), (26.0, -0.4, 2.8, 2.6), (30.6, -1.3, 2.7, 1.6), (34.8, -0.4, 3.1, 3.2),
          (39.4, -1.4, 2.4, 1.5), (43.0, -0.6, 2.6, 2.2), (46.6, -1.2, 1.6, 1.0)],
    foam_foot=(34.4, 14.0, 3.0),
    # the steps of the cliff that bite into the fall's edges: (centre, half-width, half-height, stone)
    steps=[(40.6, 25.0, 4.6, 2.6, 'g'), (20.6, 34.0, 7.6, 5.0, 'b'), (45.0, 45.5, 7.6, 5.2, 'i'), (19.4, 49.5, 5.4, 2.8, 'g')],
    mouth={},
)

FACE = dict(
    seed=3,
    crowns=[(2, 13, 9), (61, 11, 8), (14, 38, 10), (32, 40, 14), (50, 38, 10)],
    rock_w=13, rock_h=8,
    pines=[(0, 1, False), (57, 1, True), (8, 1, True), (51, 1, False)],
    lip=26, split=32,
    fingers=[(29.5, 26, 21.0, 54, -1.0, 1.5, 1.1), (31.0, 26, 26.0, 57, -0.5, 1.5, 1.2),
             (32.5, 26, 32.0, 59, 0.0, 1.5, 1.3), (34.0, 26, 38.0, 57, 0.5, 1.5, 1.2),
             (35.5, 26, 44.0, 54, 1.0, 1.5, 1.1)],
    pool=58, ledge=57, pilgrims=(0, 56),
    feet=[(23.5, 0.0), (28.0, 0.55), (33.0, 0.2), (38.5, 0.75), (42.5, 0.4)],
    mist=(32.0, 57.0, 12.0, 3.0),
    phases=(0.0, 0.55, 0.2, 0.75, 0.4),
    period=16.0, cycles=3, accel=0.35, lead=1.0, core=2.5, tail=3.0,
    rings=2, ring=(8.0, 34.0, 0.25),
    hold=3,
    sheet_lines=[(31, 28, 33), (34, 30, 36)],
    lane_rows=(32, 36, 38, 43, 47, 50, 59),
    lanes=[(0, (28.4, 27.8, 25.8, 25.4, 25.2, 23.4, 23.0), (0.8, 0.8, 0.8, 0.9, 0.8, 0.8, 1.0), 2.0),
           (0, (29.8, 29.4, 28.2, 27.4, 27.6, 26.4, 26.0), (0.9, 0.9, 1.2, 1.0, 1.0, 1.1, 1.4)),
           (1, (31.2, 31.4, 30.8, 29.4, 29.2, 29.8, 30.0), (0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5), -3.0),
           (2, (32.8, 33.2, 33.0, 32.6, 32.8, 33.2, 33.4), (1.1, 1.2, 1.4, 1.8, 1.6, 1.5, 1.9)),
           (3, (34.4, 34.8, 35.2, 35.4, 35.8, 36.6, 36.4), (0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5), 3.0),
           (3, (35.6, 35.9, 36.2, 38.0, 38.4, 38.9, 38.8), (0.8, 0.6, 0.6, 0.9, 1.0, 0.9, 1.0), -2.0),
           (4, (36.7, 36.9, 37.0, 40.0, 40.6, 41.2, 41.2), (0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.7), 2.0),
           (4, (37.0, 37.0, 37.0, 40.2, 40.8, 42.6, 43.2), (0.5, 0.5, 0.5, 0.5, 0.5, 0.6, 0.6), 4.0, 49)],
    foam=[(23.4, -1.2, 2.0, 1.2), (26.6, -0.4, 2.7, 2.4), (30.8, -1.3, 2.4, 1.4), (34.6, -0.4, 2.8, 2.9),
          (38.8, -1.3, 2.2, 1.4), (41.9, -0.6, 2.4, 2.0), (45.2, -1.1, 1.5, 0.9)],
    foam_foot=(34.2, 12.6, 3.0),
    steps=[(21.8, 39.5, 7.8, 4.4, 'b'), (43.6, 47.5, 7.6, 5.0, 'i'), (20.6, 53.0, 5.4, 3.0, 'g')],
    mouth=mouth(28, ["gggGw......wwgG..",
                     "GGGGGw.....w.GGgg",
                     "kGGGkk.......kGGG",
                     ".kkk.........kkGk"], 24),
)


def compose(L, stops, n, keep):
    base = {}
    for y in range(N):
        c = stops_colour(stops, y)
        for x in range(N):
            base[(x, y)] = c
    rocks, area, top = cliff(L)
    base.update(rocks)
    for (x, sink, small) in L['pines']:
        # each pine stands on the crown below its trunk, its foot sunk `sink` rows into it
        rows = PINE_SMALL if small else PINE_SPRITE
        tx = x + (1 if small else 3)
        y = int(math.ceil(top[tx] - 0.5)) - len(rows) + 1 + sink
        base.update({p: c for p, c in pine(x, y, small).items() if 0 <= p[0] < N and 0 <= p[1] < N})
    # the pool at the foot
    for y in range(L['pool'], N):
        for x in range(N):
            if (x, y) in area:
                base[(x, y)] = POOL[0] if y > L['pool'] + 3 else POOL[1]
    S, water, lines, key = falls_map(L)
    # the sheet as far as the split, and the broken water under it
    strand, veil, rock, foam = broken_water(L, S)
    water = {p: (S[i], fall_coord(S[i], s, L)) for p, (i, s) in water.items() if p[1] < L['split']}
    water.update(strand)
    water.update(veil)
    water = {p: at for p, at in water.items() if p not in foam and p not in L['mouth']}
    lines = {p for p in lines if p[1] < L['split']}
    key = {p for p in key if p[1] < L['split']} | {p for p in wk.ring(set(water)) if L['split'] <= p[1] < L['pool']}
    key -= set(water) | set(rock) | set(foam) | set(L['mouth'])
    for p in key:
        if p in area:
            base[p] = KEY
    base.update(rock)
    base.update(foam)
    base.update(L['mouth'])
    # Hokusai's blue-grey lines on the broad sheet, and the same tone for the veils of spray
    sheet = {(x, y) for (x, y0, y1) in L['sheet_lines'] for y in range(y0, y1 + 1)}
    sheet = {p for p in sheet if p[1] < L['split']}
    lines = {p for p in lines if p not in water} | (sheet & set(water))
    bands = lines | set(veil)
    for p in water:
        base[p] = BAND if p in bands else WATER[0]
    for p in lines - set(water):
        base[p] = BAND
    pool = {(x, y) for y in range(L['pool'], N) for x in range(N)
            if (x, y) in area and (x, y) not in water and (x, y) not in key and (x, y) not in foam}
    figures = pilgrims(*L['pilgrims'])       # the spray never veils the pilgrims
    front = dict(ledge(L))
    front.update(figures)
    base.update(front)
    pool -= set(front)
    frames = []
    mx, my, rx, ry = L['mist']
    feet = [(x, L['pool'] + 0.5, off) for x, off in L['feet']]
    r0, r1, flat = L['ring']
    for k in range(n):
        f = dict(base)
        # the streaks pour down every strand; a line or a veil lifts one step under one
        for p, (st, m) in water.items():
            if not keep(*p):
                continue
            lv = streak_level(st, m, k, n, L)
            if p in bands:
                f[p] = BAND if lv == 0 else WATER[0 if p in veil else lv - 1]
            else:
                f[p] = WATER[lv]
        # slow ripple rings spread across the pool from where the water strikes it
        for (x, y) in pool:
            if not keep(x, y):
                continue
            dx, dy = x + 0.5 - mx, y + 0.5 - my
            e = math.hypot(dx, dy / flat)
            grad = math.hypot(dx / e, dy / (flat * flat * e)) if e else 1.0
            for j in range(L['rings']):
                age = (k / n + j / L['rings']) % 1.0
                r = r0 + (r1 - r0) * age
                if abs(e - r) / grad < 0.6:     # a ring one pixel thick, all the way round
                    fade = math.sin(math.pi * age)
                    if fade > 0.55:
                        f[(x, y)] = POOL_RING[1]
                    elif fade > 0.2:
                        f[(x, y)] = POOL_RING[0]
        # the spray at the foot: one slow swell a loop over the whole foot, a puff at five
        # places along it, swelling twice a loop at its own phase, and a slow churn
        breath = 0.5 - 0.5 * math.cos(2 * math.pi * k / n)
        for y in range(int(my - ry - 3), min(N, int(my + ry + 3))):
            for x in range(int(mx - rx - 3), int(mx + rx + 4)):
                if not (0 <= x < N) or not keep(x, y) or (x, y) in figures:
                    continue
                d = ((x + 0.5 - mx) / rx) ** 2 + ((y + 0.5 - my) / ry) ** 2
                a = max(0.0, 1.0 - d) * (0.5 + 0.4 * breath)
                for fx, fy, off in feet:
                    ph = 2 * math.pi * (2 * k / n + off)
                    pr = 2.2 + 0.9 * math.sin(ph)
                    dd = ((x + 0.5 - fx) / pr) ** 2 + ((y + 0.5 - fy + 0.5) / (pr * 0.7)) ** 2
                    a = max(a, (1.0 - dd) * (0.55 + 0.25 * math.sin(ph)))
                churn = 0.12 * math.sin(2 * math.pi * ((x + 0.5) / 7.0 - 2 * k / n)) \
                    * math.sin(2 * math.pi * ((y + 0.5) / 4.0 + k / n))
                a = a + churn if a > 0.1 else a
                lv = int(round(a * 3 - 0.2))
                if lv > 0:
                    f[(x, y)] = mix(f[(x, y)], MIST, min(0.9, 0.3 * lv))
        frames.append({p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N})
    # the foot's spray and rings hold every colour at least `hold` frames, so no pixel there
    # can flick up and back: a shorter run takes the colour before it
    foot = {(x, y) for y in range(max(0, int(my - ry - 3)), N) for x in range(N)}
    for p in foot:
        if p not in frames[0]:
            continue
        seq = steady([f[p] for f in frames], L['hold'])
        for f, c in zip(frames, seq):
            f[p] = c
    return frames


def steady(seq, hold):
    """A looping colour sequence with every run of one colour at least `hold` frames long:
    a shorter run takes the colour of the run before it, until none is left."""
    n = len(seq)
    seq = list(seq)
    for _ in range(4 * n):
        if len(set(seq)) == 1:
            return seq
        s0 = next(i for i in range(n) if seq[i] != seq[i - 1])
        runs, i = [], s0
        while True:
            j = i
            while seq[(j + 1) % n] == seq[i % n] and (j + 1) % n != s0:
                j += 1
            runs.append((i % n, j - i + 1))
            i = j + 1
            if i % n == s0:
                break
        short = [(a, ln) for a, ln in runs if ln < hold]
        if not short:
            return seq
        a, ln = min(short, key=lambda r: r[1])
        prev = seq[(a - 1) % n]
        for t in range(ln):
            seq[(a + t) % n] = prev
    return seq


def paint(v):
    L = ART if v.art else FACE
    stops = sky_stops(v.art)
    wk.sky(v, stops)

    def keep(x, y):
        if v.art:
            return True
        return not near_calm(x, y)

    frames = compose(L, stops, v.n, keep)
    wk.press(v, frames, 'falls', role='bg')


def moment_view(version, box, frames, scale=8, name=None):
    """A part of a version (box: x0, y0, x1, y1 inclusive) over the listed frames at `scale`."""
    rel = 'scene.json' if version == 'face' else os.path.join('art', 'scene.json')
    with open(os.path.join(wk.DESIGNS, SLUG, rel)) as fh:
        fr = wk.render_frames(json.load(fh))
    x0, y0, x1, y1 = box
    w, h = (x1 - x0 + 1) * scale, (y1 - y0 + 1) * scale
    cols = min(len(frames), 4)
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * (w + 8) - 8, rows * (h + 16)), (36, 36, 36))
    draw = ImageDraw.Draw(sheet)
    for i, k in enumerate(frames):
        cx, cy = (i % cols) * (w + 8), (i // cols) * (h + 16)
        crop = Image.fromarray(fr[k][y0:y1 + 1, x0:x1 + 1].astype('uint8'))
        sheet.paste(crop.resize((w, h), Image.NEAREST), (cx, cy + 16))
        draw.text((cx + 2, cy + 2), f'{version} {k}', fill=(200, 200, 200))
    out = os.path.join(wk.DESIGNS, SLUG, name or f'moment-{version}.png')
    sheet.save(out)
    print('moment:', out)
    return out


if __name__ == '__main__':
    _, problems, code = wk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED)
    wk.review(SLUG, face_keys=(0, 4, 8, 12), art_keys=(0, 4, 8, 12))
    moment_view('art', (14, 0, 49, 63), range(0, 8), scale=6, name='flow-art.png')
    moment_view('face', (14, 26, 49, 63), range(0, 8), scale=6, name='flow-face.png')
    wk.key_frames(SLUG, [0, 4, 8, 12, 16, 20, 24, 28], 'art', name='moments-art.png')
    wk.key_frames(SLUG, [0, 4, 8, 12, 16, 20, 24, 28], 'face', name='moments-face.png')
    if problems or code:
        sys.exit(f'PROBLEMS: {problems} check exit {code}')
