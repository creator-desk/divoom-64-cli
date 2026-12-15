"""coral-pink-dunes: Coral Pink Dunes, in the Utah series.

The picture. A clear day with the sun low on the right. One great dune of coral-pink sand fills the panel, and a single
knife-sharp crest runs down it in an S, from the summit against a deep blue sky to the near corner. Right of the crest
the sand glows peach, salmon and coral; left of it the slip face lies in cool violet. Fine wind ripples curve and fork
down the sunlit side, in two close tones. Far off are a softer dune, a low line of red cliffs and a few ponderosas.
Clumps of dune grass and a yellow-flowered mule's-ears plant stand in the near sand, each with its own shadow.

Something alive. A small horned lizard, flat and wide, with a crown of horns, fringed sides and a short thorny tail,
scuttles over the near sand from right to left in short bursts, stops, and scuttles on. Behind it stays its track:
paired dots, left and right by turns, with the faint line of its tail between them.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the lizard whole, stopped, its track behind it. It scuttles
on and goes over the crest. Then the wind gets up: the grass leans, a thin veil of sand streams off the
crest and the track is smoothed away by degrees. The wind drops, and a lizard comes in from behind the grass on the
right, onto clean sand. Meanwhile the shadow of one small cloud slides over the far dune.

The face. The dune is drawn again for the lower half: its crests stay at or below row 28, under plain sky. The art
version fills the panel with it.

Ramps: the series' ut_ ones it uses, copied from the opener, and its own ut_coral_ ones.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'coral-pink-dunes'
FRAMES, SPEED = 48, 200
META = {"title": "Coral Pink Dunes", "category": "nature",
        "description": "Coral pink sand dunes ripple under a deep blue sky in Utah while a little horned lizard "
                       "scuttles by, leaving its tracks for the wind to smooth. #utah #desert #pixelart"}
# the series' pair: a warm white clock and a honey-gold date
TEXT = ('#FFFAF0', '#FFD884')

pk.register_ramps({
    # the series' sky, sandstone, juniper and distance (see delicate_arch_snow.py)
    'ut_sky': pk.make_ramp(['#0A1C5C', '#10348A', '#1C54B4', '#3C84D8', '#80B8F0', '#CCE4FA']),
    'ut_rock': pk.make_ramp(['#34183E', '#642444', '#9C3438', '#D0502C', '#F0782C', '#FFA848', '#FFDC90']),
    'ut_juniper': pk.make_ramp(['#0A1E2C', '#14363A', '#235040', '#447048', '#7E9A54', '#C0C878']),
    'ut_far': pk.make_ramp(['#2A2C6C', '#444A94', '#6A70B4', '#9498CC', '#BCBCE0', '#E4DCEE']),
    # coral sand: 0-3 violet shade, 4 the rose half-shade, 5-7 coral and salmon, 8-10 peach in full sun
    'ut_coral_sand': pk.make_ramp(['#33256A', '#54408E', '#80509A', '#BE5C82', '#EA7068', '#FB9078', '#FFB694',
                                   '#FFE0BE']),
    # dune grass: plum at the root, dry olive, straw in the sun
    'ut_coral_grass': pk.make_ramp(['#3A2A4C', '#5A5440', '#8C8C48', '#CCBE68', '#F8E8A4']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=2.0):
    """Round tones to half steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def spline(pts, n=14):
    """A smooth line through points (Catmull-Rom)."""
    p = np.array([pts[0]] + pts + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-1]])


def inside(ring):
    """Which pixels' centres lie in a closed ring of points."""
    px, py = XX + 0.5, YY + 0.5
    got = np.zeros(px.shape, bool)
    for (ax, ay), (bx, by) in zip(ring, np.roll(ring, -1, axis=0)):
        if ay != by:
            got ^= ((ay > py) != (by > py)) & (px < ax + (bx - ax) * (py - ay) / (by - ay))
    return got


def away(line):
    """Each pixel's distance from a line of points."""
    d = np.full((N, N), 1e9)
    for x, y in line:
        d = np.minimum(d, (XX + 0.5 - x) ** 2 + (YY + 0.5 - y) ** 2)
    return np.sqrt(d)


def sky_stops(art):
    if art:
        return [(0, ramp('ut_sky', 0.6)), (10, ramp('ut_sky', 1.8)), (18, ramp('ut_sky', 3.4)), (26, ramp('ut_sky', 5.2)),
                (63, ramp('ut_sky', 6))]
    return [(0, ramp('ut_sky', 1.0)), (14, ramp('ut_sky', 2.2)), (25, ramp('ut_sky', 3.6)), (34, ramp('ut_sky', 5.4)),
            (63, ramp('ut_sky', 6))]


# ---- the land

# the far red cliffs: their top, column by column, and their foot
CLIFFS = {True: ([(0, 20), (4, 20), (5, 19), (9, 19), (10, 18), (16, 18), (17, 20), (22, 20), (23, 21), (40, 21)], 27),
          False: ([(0, 34), (4, 34), (5, 33), (9, 33), (10, 32), (16, 32), (17, 34), (22, 34), (23, 35), (40, 35)], 39)}
# ponderosas before them: column, foot row, height
PINES = {True: [(0, 27, 'tall'), (5, 27, 'small'), (9, 28, 'tall'), (15, 27, 'small')],
         False: [(0, 40, 'tall'), (5, 40, 'small'), (9, 41, 'tall'), (15, 40, 'small')]}
# a far ponderosa: flat clumps, left and right by turns, over a bare trunk (d dark, l lit, t trunk)
PINE = {'tall': ['..d..', '.dl..', '.ddl.', 'ddl..', '..ddl', '.ddl.', '..t..', '..t..'],
        'small': ['.d..', '.dl.', 'ddl.', '.ddl', '.t..', '.t..']}
# the far dune's skyline
FAR = {True: [(-2, 27), (5, 25.6), (12, 23.6), (18, 23.2), (25, 25), (34, 30), (44, 36)],
       False: [(-2, 39.4), (5, 38.4), (12, 37), (18, 36.8), (25, 38), (34, 42), (44, 46)]}
# the great dune: its S-shaped crest from the summit to the near corner, the skyline right of the summit, and the foot
# of the slip face, left of it
CREST = {True: [(45, 8.0), (43.6, 11), (40, 16), (35.6, 21), (34, 25.4), (37, 29.4), (42.6, 32.8), (45, 36.4), (41, 40.4),
                (31, 43.4), (19, 45.8), (8, 49.6), (-2, 55.5)],
         False: [(45, 29.0), (44, 31), (40.6, 34), (37, 37), (36, 39.8), (39, 42.4), (43, 44.8), (43.4, 47), (38, 49),
                 (28, 50.6), (17, 52), (7, 54.6), (-2, 58.4)]}
RIGHT = {True: [(45, 8.0), (49, 8.3), (55, 10.6), (60, 12.4), (66, 13.4)],
         False: [(45, 29.0), (49, 29.3), (54, 30.4), (60, 31.8), (66, 32.4)]}
FOOT = {True: [(45, 8.0), (41, 9.4), (35, 13.4), (28, 19.4), (20, 25), (10, 29.6), (-2, 33)],
        False: [(45, 29.0), (41, 30.2), (35, 32.4), (28, 36.4), (19, 40.4), (9, 43.4), (-2, 45.6)]}
# where a ripple splits in two: column, row, which way
FORKS = {True: [(50, 24, 1), (57, 37, -1), (36, 60, 1), (59, 17, -1)],
         False: [(50, 38, 1), (57, 46, -1)]}


def pine(im, x, foot, kind):
    """A far ponderosa, its left column and foot row given."""
    ink = {'d': ramp('ut_juniper', 1.8), 'l': ramp('ut_juniper', 4.2), 't': ramp('ut_rock', 1.4)}
    rows = PINE[kind]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink:
                im[foot - len(rows) + 1 + j, x + i] = arr(ink[ch])


def ripples(art):
    """The wind's ripples on the sunlit side, in steps of tone: long lines that fall to the right with the far skyline,
    level out, then fall to the left with the near crest. They wander, lie closer together far off, split in two where
    FORKS says, and fade out in patches."""
    z = 1.0 if art else 0.74
    top = 8 if art else 28
    a, b = (0.30, -0.0125) if art else (0.34, -0.0175)
    away_x = XX - 45
    row = (YY - top - a * away_x) / (1 + b * away_x)            # the ripple's own row below the summit
    near = np.clip(row / (55 * z), 0, 1.2)
    space = (3.4 + 1.9 * near) * (1 if art else 0.86)
    ph = row / space + 0.34 * np.sin(XX / 8.0 + YY / 15.0) + 0.7 * (vn(XX, YY, 13, 3) - 0.5)
    for x, y, turn in FORKS[art]:
        ph = ph + turn * np.arctan2(YY - y + 0.3, XX - x + 0.3) / (2 * math.pi)
    u = ph - np.floor(ph)
    # the strip the lizard crosses lies nearly smooth, so that its track shows
    off = np.abs(YY - path_row(art, XX)) / (5.5 * z)
    clean = ease((off - 0.75) / 0.5)
    patch = (0.5 + 0.5 * ease((vn(XX + 0.5 * YY, 1.4 * YY, 15, 8) - 0.22) / 0.2)) * clean
    dark = np.where(u * space < 1.15 + 0.25 * near, -0.9 - 0.15 * near, 0.0)
    lip = np.where((u * space > space - 1.1) & (near > 0.25), 0.5, 0.0)
    return (dark + lip) * np.round(patch * 2) / 2


def land(art):
    """The still scene but for the plants: the picture, the sand's tone per pixel, and which part each pixel is."""
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
    tops, foot = CLIFFS[art]
    for x in range(41):
        top = int(round(np.interp(x, [a for a, _ in tops], [b for _, b in tops])))
        for y in range(top, foot + 4):
            j = y - top
            wall = 3.6 + 2.0 * float(vn(x, 0, 1.6, 21)) if j else 5.7
            st = wall if j < 4 else 3.0
            im[y, x] = arr(ramp('ut_rock', st)) * 0.8 + arr(ramp('ut_far', 3.2)) * 0.2
    part = np.zeros((N, N), int)
    tone = np.zeros((N, N))
    sky_line = np.interp(XX, *np.array(FAR[art]).T)
    far = YY >= np.round(sky_line)
    down = YY - sky_line
    # the far dune: sunlit along the top, easing to rose at its foot, one soft shaded hollow
    tone[far] = (7.9 - 0.26 * down + 0.9 * (vn(XX + 1.5 * YY, 2 * YY, 12, 5) - 0.5))[far]
    part[far] = 1
    for x, f, h in PINES[art]:
        pine(im, x, f, h)
    crest, right, slip = spline(CREST[art]), spline(RIGHT[art]), spline(FOOT[art])
    shade = inside(np.vstack([crest, [(-4, crest[-1][1])], slip[::-1]]))
    sun = inside(np.vstack([crest[::-1], right, [(70, 70)], [(-4, 70)]]))
    d = away(crest)
    z = 1.0 if art else 0.72
    # the slip face: deepest under the crest, lifted by skylight toward its foot, with faint runs of sliding sand
    runs = (vn(XX * 1.0 + YY * 0.55, YY * 0.16, 2.6, 9 if art else 23) - 0.5) * 1.1
    tone[shade] = (1.5 + 1.9 * (1 - np.exp(-d / (9 * z))) + runs)[shade]
    part[shade] = 2
    # the sunlit side: brightest at the crest, coral lower down, with one broad swell across it
    swell = 1.0 * np.sin((XX * 0.6 + YY * 1.0) / (9.5 * z) + (0.6 if art else 2.2))
    lit = (5.6 if art else 6.1) + 2.4 * np.exp(-d / (6.0 * z)) + 0.7 * swell - 0.5 * ease((XX - 44) / 22)
    tone[sun] = (whole(lit) + ripples(art))[sun]
    tone[sun & (d < 0.8)] = 8.8
    part[sun] = 3
    sand = part > 0
    tone = np.where(part == 3, tone, whole(tone))
    for y in range(1, N - 1):                                   # no lone pixel of another tone in the shade
        for x in range(1, N - 1):
            near = {tone[y - 1, x], tone[y + 1, x], tone[y, x - 1], tone[y, x + 1]}
            if part[y, x] == 2 and len(near) == 1:
                tone[y, x] = near.pop()
    im[sand] = colours('ut_coral_sand', tone)[sand]
    return dict(im=im, tone=tone, part=part, d=d, crest=crest)


# ---- the lizard

# Facing left, seen from above and a little to the side. h the crown of horns, o the dark lower edge, b sandy tan, D the
# blotches, l the pale stripe, t the thorny tail, e the eye, g the legs
LIZARD = {
    'rest': ['....gg.....gg.....',
             '..h..gbggbgg......',
             '.ghhbbDDbbbbg.....',
             'gebblllllbbbbbt...',
             'gbbhbbDbbDDbbbttt.',
             '.oohhobbbbboo...tt',
             '..h.ggoboogg......',
             '...gg......gg.....'],
    'go': ['......gg..gg......',
           '..h..ggbggbg......',
           '.ghhbbDDbbbbg...tt',
           'gebblllllbbbbbttt.',
           'gbbhbbDbbDDbbbt...',
           '.oohhobbbbboo.....',
           '..hgg.obogg.......',
           '..gg.....gg.......']}
INK = {'h': '#4A242E', 'o': '#4A242E', 'b': '#CA9A5E', 'l': '#F2CE96', 'D': '#74402F', 't': '#6E3A30', 'e': '#1E1024',
       'g': '#6A3830'}
# its path: the body's middle row at a column, and its stops
PATH = {True: [(-12, 46), (2, 50), (14, 52.6), (30, 54), (44, 53), (56, 50), (68, 46), (80, 42)],
        False: [(-12, 53), (2, 55.4), (14, 57.4), (30, 58), (44, 57.4), (56, 55.8), (68, 53.6), (80, 51)]}
WAY = {-9: 64, -8: 58, -7: 52, -6: 46, -5: 46, -4: 46, -3: 40, -2: 34, -1: 28, 0: 22, 1: 22, 2: 22, 3: 22, 4: 22, 5: 22, 6: 16,
       7: 10, 8: 4, 9: -2, 10: -8, 11: -14}
GONE = 11                                   # the pose from which it is out of sight
WIND = (10, 22)                             # the gust, in poses


def path_row(art, x):
    return np.interp(x, *np.array(PATH[art]).T)


def lizard_at(p):
    u = p if p <= GONE else p - BEATS
    return u, WAY.get(u)


def lizard(im, art, p, L):
    """The lizard at pose p, with its shadow, on the sunlit sand only: past the crest it is out of sight."""
    u, nose = lizard_at(p)
    if nose is None:
        return
    moving = WAY.get(u - 1) != nose
    rows = LIZARD['go' if moving and u % 2 else 'rest']
    x0, y0 = nose, int(round(path_row(art, nose + 6))) - len(rows) // 2
    body = {(x0 + i, y0 + j): ch for j, row in enumerate(rows) for i, ch in enumerate(row) if ch in INK}
    for (x, y) in body:                     # the shadow falls to the left and a little toward us
        q = (x - 1, y + 1)
        low = y - y0 >= len(rows) // 2 + 1
        if low and q not in body and 0 <= q[0] < N and 0 <= q[1] < N and L['part'][q[1], q[0]] == 3:
            im[q[1], q[0]] = arr(ramp('ut_coral_sand', 3.2))
    for (x, y), ch in body.items():
        if 0 <= x < N and 0 <= y < N and L['part'][y, x] == 3:
            im[y, x] = arr(INK[ch])


def track(art):
    """Every mark of the whole crossing: {(x, y): how many steps darker}. Paired dots by turns, and the tail's line."""
    out = {}
    for x in range(-6, 70):
        y = path_row(art, x)
        if x % 4 == 0:
            out[(x, int(round(y)) - 2)] = 2.7
        if x % 4 == 2:
            out[(x, int(round(y)) + 2)] = 2.7
        if x % 9 != 8:
            out[(x, int(round(y)))] = 1.5
    return out


def gust(p):
    """How hard the wind blows at pose p, 0..1."""
    a, b = WIND
    return float(ease((p - a) / 3.0) * ease((b - p) / 3.0)) if a < p < b else 0.0


def lay_track(tone, art, p, L):
    """Press the track into the sand's tones: only behind the lizard, and smoothed away by the wind from right to left."""
    u, nose = lizard_at(p)
    for (x, y), deep in L['track'].items():
        if not (0 <= x < N and 0 <= y < N) or L['part'][y, x] != 3:
            continue
        if nose is not None and x < nose + 13:
            continue
        if nose is None:
            start = WIND[0] + 1.5 + 2.5 * (N - x) / N + 1.5 * float(_hash(x, y, 4))
            deep = deep * (1 - float(ease((p - start) / 5.0)))
        tone[y, x] -= deep


# ---- the plants

# dune grass: each clump's root and its blades as (lean, height, tone)
GRASS = {True: [((60, 63), [(-9, 7, 5), (-6, 11, 7), (-3, 14, 6), (0, 10, 8), (2, 15, 8.8), (5, 11, 7)]),
                ((53, 27), [(-4, 3, 5), (-2, 5, 7.5), (1, 6, 8.8), (4, 4, 7)])],
         False: [((60, 63), [(-7, 5, 5), (-4, 8, 7), (-2, 10, 6), (1, 11, 8.8), (4, 8, 7)]),
                 ((53, 40), [(-3, 2, 5), (-1, 4, 7.5), (2, 4, 8.8)])]}
# mule's-ears: upright grey-green leaves (g dark, m mid, l lit), yellow flowers (y, w lit, c the heart), its shadow s
EARS = ['.....yw.......',
        '..yw.yc.......',
        '..yc..g..yw...',
        '...g.ml..yc...',
        '.g.ml.ml.g.ml.',
        '.mlgml.mlgml..',
        '..mlgmlmlml...',
        'ss.gmlgmlg....',
        '.sssgggg......']
EARS_INK = {'g': ('ut_juniper', 2.6), 'm': ('ut_juniper', 5.4), 'l': ('ut_juniper', 8.0), 's': ('ut_coral_sand', 2.6)}
FLOWER = {'y': '#F8B828', 'w': '#FFE458', 'c': '#A85A20'}
EARS_AT = {True: (3, 54), False: (2, 55)}


def grass(im, art, p, L):
    """The clumps of dune grass, leaning to the left as the wind rises."""
    lean = -3.2 * gust(p)
    for (rx, ry), blades in GRASS[art]:
        for i in range(1, 8 if ry > 45 else 4):     # its shadow on the sand, to the left
            for q in ((rx - i - 1, ry + i // 4), (rx - i, ry + i // 4)):
                if 0 <= q[0] < N and q[1] < N:
                    im[q[1], q[0]] = arr(ramp('ut_coral_sand', 2.8))
        for k, (dx, h, st) in enumerate(blades):
            last = None
            for j in range(h + 1):
                t = j / h
                at = (int(round(rx + 0.2 * dx + (dx * 0.8 + lean * h / 12) * t ** 1.6)), ry - j)
                for xx, yy in pk.line(*(last or at), *at):      # unbroken, however far it leans
                    if 0 <= xx < N and 0 <= yy < N:
                        im[yy, xx] = arr(ramp('ut_coral_grass', 1.5 + (st - 1.5) * min(1, 0.25 + t)))
                last = at


def ears(im, art):
    x0, y0 = EARS_AT[art]
    for j, row in enumerate(EARS):
        for i, ch in enumerate(row):
            if x0 + i < N and y0 + j < N and ch != '.':
                im[y0 + j, x0 + i] = arr(FLOWER[ch]) if ch in FLOWER else arr(ramp(*EARS_INK[ch]))


# ---- wind and light

def cloud_shadow(tone, art, p, L):
    """The shadow of one small cloud, sliding to the left over the far dune once a loop."""
    z = 1.0 if art else 0.8
    cx = 40 - 1.6 * ((p + 8) % BEATS)
    cy = (28.5 if art else 40.4) + 0.12 * (cx - 10)
    r = np.minimum(((XX - cx) / 7.5) ** 2 + ((YY - cy) / (2.2 * z)) ** 2,
                   ((XX - cx - 4) / 5.0) ** 2 + ((YY - cy + 1.2) / (1.8 * z)) ** 2)
    tone[...] = np.where(L['part'] == 1, tone - 2.8 * ease((1.35 - r) / 0.7), tone)


def veil(im, art, p, L):
    """Sand blown off the upper crest: a thin, broken veil that streams to the left and fades, with the gust only."""
    g = gust(p)
    if g == 0:
        return
    z = 1.0 if art else 0.72
    top, low = (8, 28) if art else (29, 41)
    for y in range(top, low):
        row = np.nonzero(L['part'][y] == 3)[0]
        cx = int(row[row > 20][0])
        for i in range(int(15 * z)):
            x = cx - 1 - i
            if x < 0 or L['part'][y, x] == 3:
                continue
            wisp = float(vn((x + 1.5 * (p - WIND[0])) * 0.5, y + 0.2 * i, 2.8, 14)) * 0.5 + float(vn(x * 0.12 + 40, y, 1.7, 15)) * 0.7
            a = g * 0.85 * (1 - i / (15 * z)) * float(ease((wisp - 0.38) / 0.45))
            im[y, x] += (arr(ramp('ut_coral_sand', 7.2)) - im[y, x]) * a


_STILL = {}


def still(art):
    if art not in _STILL:
        _STILL[art] = land(art)
        _STILL[art]['track'] = track(art)
    return _STILL[art]


def frame_at(p, art):
    L = still(art)
    im, tone = L['im'].copy(), L['tone'].copy()
    cloud_shadow(tone, art, p, L)
    lay_track(tone, art, p, L)
    ch = tone != L['tone']
    im[ch] = colours('ut_coral_sand', tone)[ch]
    for x, f, h in PINES[art]:
        pine(im, x, f, h)
    veil(im, art, p, L)
    lizard(im, art, p, L)
    ears(im, art)
    grass(im, art, p, L)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'dunes')


if __name__ == '__main__':
    skies = {'day': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
