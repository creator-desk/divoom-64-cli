"""stock-tank-windmill: Windmill and Stock Tank, in the Texas series.

The picture. Sunset on the Texas plains. An old steel windmill of the American water-pumping kind stands over a stock
tank: a round wheel of many narrow curved blades seen at an angle, a plain tail vane on a short boom, and an open tower
on four splayed legs. The low sun, down on the left, turns its steel rose-cream against the deep upper sky. Long streaks
of high cloud run rose and coral under blue-violet, over a thin band of gold and a flat horizon with a few far fence
posts. The tank is round, low and ribbed, full to the brim, and holds the pink of the sky. Two longhorns, dark russet
with wide curving horns, stand close together at the water: one looks out, one drinks.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): 32 poses. The wheel turns slowly
and a thin stream runs from the pipe into the tank. A breeze crosses the grass from the left, the wheel turns a little
faster and the rings spread further; the one that drinks lifts its head, looks out and lowers it again, the other
switches its tail, and the breeze drops. Frame 0: one drinking, one standing, the wheel turning.

The wheel. Each pixel gathers the blades it covers (`wheel`), and the blades move on by at most about a third of their
spacing from pose to pose, so light and shade creep round, no pixel comes and goes faster than the beat allows, and the
eye can follow which way it turns. The blades differ: a few are duller, in a pattern that repeats every half turn
(every third of a turn on the face), so the loop closes after eight blades (`turn_at`). On the face the wheel is nine
pixels wide, so the gaps between its blades are shaded steel and its outline stays whole.

The face. The same scene from further back: the mill stands at the right edge, its wheel in x 55-63 and its still vane
clear of the digits, and nothing at x 10-54 above row 28 changes. The art version comes closer.

Text: the series' pair (TEXT). Its helpers vn, ease, colours, whole and beat are the opener's
(bluebonnets_hill_country.py). This design's own ramps: tx_tank_sky (blue-violet, magenta, rose, coral, gold),
tx_tank_steel, tx_tank_water (water that holds that sky) and tx_tank_hide.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'stock-tank-windmill'
FRAMES, SPEED = 48, 200
META = {"title": "Windmill and Stock Tank", "category": "nature",
        "description": "An old steel windmill turns over a stock tank on the Texas plains under a pink sunset sky, "
                       "where longhorns come to drink. #texas #sunset #pixelart"}
# the series' pair: a warm white clock and a gold date, on the deep upper sky
TEXT = ('#FFF6E0', '#FFD080')

# Shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # the pinkest sky of the series: the opener's blue-violet (0-2), then magenta, rose, coral and a thin band of gold
    'tx_tank_sky': pk.make_ramp(['#1A1650', '#2C2880', '#553A9C', '#A04AA0', '#E05E92', '#FF8A8C', '#FFB886', '#FFE0A0']),
    # the opener's gold grass
    'tx_grass': pk.make_ramp(['#33243C', '#684638', '#A4743A', '#DCA646', '#F8D274', '#FFF2B8']),
    # galvanised steel in a pink evening: plum-violet, lilac, rose-cream
    'tx_tank_steel': pk.make_ramp(['#2A2152', '#4E4280', '#8C78AC', '#CDB0C4', '#F8DCCC', '#FFF8E6']),
    # water that holds the sky
    'tx_tank_water': pk.make_ramp(['#3A2A78', '#7A3E92', '#C8588E', '#F4808C', '#FFB49A', '#FFE8CC']),
    # longhorn hide: plum in shade, russet in the light
    'tx_tank_hide': pk.make_ramp(['#1E1230', '#3A1A34', '#642A36', '#94443A', '#CC7448', '#F6B878']),
})


# ---- helpers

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


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def dot(im, x, y, name, step):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = arr(ramp(name, max(0, min(10, step))))


# ---- the picture's plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 0.6), (9, 1.9), (17, 3.2), (24, 4.9), (31, 6.2), (37, 7.4), (42, 8.8), (45, 9.6)],
        horizon=46,
        # streaks of high cloud: first and last column, row at the first, rise to the last, depth, steps brighter
        streaks=[(-6, 25, 7, -3, 3.4, 2.5), (4, 32, 12, -3, 3.6, 2.5), (-8, 19, 17, -2, 3.2, 2.3), (8, 34, 22, -3, 3.2, 2),
                 (-5, 22, 27, -2, 2.8, 1.7), (53, 72, 21, -2, 2.8, 1.8), (18, 38, 32, -2, 2.2, 1.3),
                 (50, 74, 30, -2, 2.4, 1.4), (-6, 13, 34, -1, 1.8, 1.1), (54, 72, 9, -3, 2.6, 2.2)],
        wheel=(43, 15.5, 9.2, 12.8, 16), vane=(25, 11, 8, 8), feet=(43.5, 47, 8.4), neck=8, bays=(0.16, 0.50, 0.96),
        tank=(36, 52, 15, 4.2, 5), pipe=(44, 46, 6),
        cows=[('up', 1, 49), ('drink', 11, 56)],
        fence=[(54, 2), (61, 3)],
        tufts=[('big', 2, 63), ('small', 14, 64), ('big', 53, 62), ('small', 60, 58)],
        seed=3),
    False: dict(
        sky=[(0, 0.4), (14, 1.4), (24, 2.6), (28, 3.8), (33, 5.4), (39, 6.8), (44, 8.4), (48, 9.6)],
        horizon=49,
        streaks=[(-6, 24, 31, -2, 3, 2.2), (14, 47, 35, -3, 3, 1.8), (-6, 18, 39, -1, 2.2, 1.4), (26, 54, 41, -2, 2.2, 1.2),
                 (-8, 12, 25, -1, 2.2, 1.8), (30, 55, 29, -2, 2.0, 1.5)],
        wheel=(59, 15, 4.6, 9.6, 12), vane=(47, 12, 6, 6), feet=(58.4, 50, 5.0), neck=8, bays=(0.10, 0.50, 0.96),
        tank=(38, 54, 14, 3.6, 4), pipe=(48, 49, 5),
        cows=[('up', 3, 52), ('drink', 14, 58)],
        fence=[(4, 2), (21, 2), (28, 2)],
        tufts=[('big', 2, 63), ('small', 12, 64), ('big', 54, 63)],
        seed=5),
}


# ---- the sky

def sky(P):
    """Deep blue-violet, magenta, rose, coral and a thin band of gold, brighter to the left where the sun has gone down,
    with long ragged streaks of high cloud lit from below."""
    rows, steps = [r for r, _ in P['sky']], [v for _, v in P['sky']]
    s = np.interp(YY, rows, steps)
    s = s + 0.8 * np.exp(-((XX - 12) / 22) ** 2 - ((YY - P['horizon']) / 9) ** 2)
    s = whole(s, 3)
    for i, (x0, x1, row, rise, deep, lit) in enumerate(P['streaks']):
        u = np.clip((XX - x0) / (x1 - x0), 0, 1)
        line = row + rise * u + 1.4 * (vn(XX, 0 * XX, 7, i + P['seed']) - 0.5)
        h = deep * np.sin(np.pi * u) ** 0.7 * (0.55 + 0.8 * vn(XX, 0 * XX, 4, i + 40))
        under = line - YY                       # rows above the streak's lit lower edge
        on = (u > 0) & (u < 1) & (under >= 0) & (under < h)
        s = np.where(on, s + lit * np.where(under < 1, 1.0, 0.6), s)
    return colours('tx_tank_sky', np.clip(s, 0, 10))


# ---- the plain

def plain(im, P, g):
    """Gold grass under the last light: level drifts, bare trodden ground round the tank and a few dark tufts."""
    h = P['horizon']
    t = np.clip((YY - h) / (N - h), 0, 1)
    tx, ty, rx, ry, wall = P['tank']
    s = 7.4 - 4.2 * t ** 0.8 + 2.4 * (vn(XX * 0.35, YY, 2.2, P['seed'] + 8) - 0.5)
    bare = np.hypot((XX - tx + 4) / (rx + 11), (YY - ty - wall - 0.5) / 5.4)
    s = np.where(bare < 1 + 0.25 * (vn(XX, YY, 3, 9) - 0.5), s - 0.4 - 1.6 * ease((XX - tx + 10) / 16), s)
    s = s + 1.2 * g
    im[YY >= h] = colours('tx_grass', whole(np.clip(s, 0.8, 8.5), 2))[YY >= h]
    for x, tall in P['fence']:
        for y in range(tall):
            dot(im, x, h - 1 - y + (tall > 2), 'tx_tank_hide', 3.0)


TUFTS = {'big': ['....l....', '.l..a....', '.a..a..l.', '..a.ab.a.', 'l.abab.a.', '.ababbab.', '..bbbbb..'],
         'small': ['..l..', 'l.a..', 'a.a.l', '.aba.', '.bbb.']}


def tufts(im, P, g):
    """A few clumps of dry grass near us, pale at the tips, that lean a pixel as the breeze passes."""
    for kind, x0, foot in P['tufts']:
        rows = TUFTS[kind]
        lean = g[min(63, foot - 2), min(63, x0 + 3)] > 0.5
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in 'lab':
                    dx = 1 if lean and j < len(rows) // 2 else 0
                    dot(im, x0 + i + dx, foot - len(rows) + 1 + j, 'tx_grass', {'l': 7.0, 'a': 5.2, 'b': 2.4}[ch])


# ---- the windmill

def turn_at(p, total=8):
    """How far the wheel has turned at pose p, in blades: slow, faster while the breeze blows, slow again; `total` blades a
    loop, after which the pattern of its blades comes round again."""
    u = np.arange(BEATS) / BEATS
    v = 0.20 + 0.14 * ease((u - 0.2) / 0.2) * (1 - ease((u - 0.68) / 0.2))
    v = v * total / v.sum()
    return float(v[:p].sum())


# how bright each blade is, over and above the light: an old wheel, with duller and rustier blades in two like halves
BLADES = {16: [0.5, -0.4, 0.9, 0.1, -1.6, 0.6, -0.2, -1.0], 12: [0.8, 0.1, 0.6, -0.7]}


def wheel(im, P, turn):
    """The round wheel seen at an angle: many narrow curved blades in a ring, open near the middle, on a small hub."""
    cx, cy, hw, hh, count = P['wheel']
    S = 6
    sub = (np.arange(S) + 0.5) / S - 0.5
    small = hw < 7
    cover, tone = np.zeros((N, N)), np.zeros((N, N))
    for dy in sub:
        for dx in sub:
            u, v = (XX + dx - cx) / hw, (YY + dy - cy) / hh
            r = np.hypot(u, v)
            a = np.arctan2(v, u)
            if small:                              # even out the blades along the slim ellipse
                a = a + 0.17 * np.sin(2 * a)
            b = (a / (2 * np.pi) * count - turn) % count
            f = b % 1
            on = (r < 1) & (r > 0.30) & (f < 0.68)
            own = np.array(BLADES[count])[np.floor(b).astype(int) % len(BLADES[count])]
            t = 7.0 + own + 1.5 * (0.35 - f) * 2 + 1.3 * (-0.75 * u + 0.2 * v) - 1.6 * (r < 0.45)
            if small:                              # too small for sky between the blades: shaded steel instead
                gap = (r < 1) & (r > 0.30) & ~on
                t = np.where(gap, 2.6, t)
                on = on | gap
            cover += on
            tone += on * t
    part = cover / S ** 2
    step = np.where(cover > 0, tone / np.maximum(cover, 1), 0)
    a = np.clip(whole((part - 0.2) / 0.5, 3), 0, 1)[..., None]
    im[:] = im * (1 - a) + colours('tx_tank_steel', whole(np.clip(step, 1, 9.6), 2)) * a
    big = hw > 7
    for j in range(-1, 2 if big else 1):
        for i in range(-1, 2 if big else 1):
            if not big or abs(i) + abs(j) < 2 or (i, j) == (-1, -1):
                dot(im, cx + i, cy + j, 'tx_tank_steel', 3.2 - 1.2 * i - j * 0.6)


def vane(im, P):
    """The tail: a boom back from the hub and a flat plate, plain, cut on a slant at both ends."""
    cx, cy = P['wheel'][:2]
    x0, y0, w, h = P['vane']
    for x, y in pk.line(x0 + w - 1, cy - 1, cx, cy):
        dot(im, x, y, 'tx_tank_steel', 3.4)
    for i in range(w):
        grow = h / 2 - (h / 2 - 1.5) * (i / (w - 1)) ** 1.3
        for y in range(int(round(cy - 1 - grow)), int(round(cy - 1 + grow)) + 1):
            dot(im, x0 + i, y, 'tx_tank_steel', (7.6 if i < 2 else 6.4) - (1.8 if y > cy else 0) - 0.12 * i)


def tower(im, P):
    """Four splayed legs of angle steel, the far pair fainter, with one level girt and slanting braces."""
    cx, cy = P['wheel'][:2]
    fx, fy, half = P['feet']
    top = cy + P['neck']

    def leg(side, end):
        return lambda y: cx + (fx - cx) * (y - top) / (end - top) + side * (0.8 + (half - 0.8) * (y - top) / (end - top))

    def steel(y, more=0.0):
        return 5.6 - 4.4 * ease((y - top - 4) / (fy - top - 10)) + more

    def girder(f, y0, y1, more, faint=0.0):
        for y in range(int(math.ceil(y0)), int(y1) + 1):
            x = int(round(f(y)))
            if x < N:
                im[y, x] = faint * im[y, x] + (1 - faint) * arr(ramp('tx_tank_steel', steel(y, more)))

    lf, rf = leg(-1, fy), leg(1, fy)
    bays = [top + (fy - top) * t for t in P['bays']]
    girder(leg(-0.30, fy - 2), bays[1] + 1, fy - 2, 1.4, 0.45)
    girder(leg(0.46, fy - 2), bays[1] + 1, fy - 2, 1.4, 0.45)
    for i, (a, b) in enumerate(zip(bays, bays[1:])):
        p, q = (rf, lf) if i % 2 else (lf, rf)
        for x, y in pk.line(p(a), a, q(b), b):
            dot(im, x, y, 'tx_tank_steel', steel(y, 0.4))
    for x, y in pk.line(lf(bays[1]), bays[1], rf(bays[1]), bays[1]):
        dot(im, x, y, 'tx_tank_steel', steel(y, 0.2))
    girder(rf, top, fy, -0.4)
    girder(lf, top, fy, 1.4)


# ---- the tank

def tank(im, P, p, muzzle=None):
    """A round, low tank of ribbed steel, brimful, holding the pink of the sky, and the rings from the pipe's stream."""
    cx, cy, rx, ry, wall = P['tank']
    u = (XX - cx) / rx
    edge = np.sqrt(np.clip(1 - u ** 2, 0, 1))
    front = np.round(cy + ry * edge)
    on = (np.abs(u) <= 1) & (YY >= cy) & (YY <= front + wall)
    s = 5.6 - 3.6 * ease((u + 0.8) / 1.6) + 0.8 * np.exp(-((u + 0.55) / 0.22) ** 2) * 2
    s = s - 1.3 * (np.round(YY - front) == 3) - 2.0 * (YY >= front + wall)
    im[on] = colours('tx_tank_steel', whole(np.clip(s, 0.4, 8.4), 2))[on]
    r = np.hypot(u, (YY - cy) / ry)
    top = r <= 1.04
    im[top] = colours('tx_tank_steel', whole(7.6 - 2.4 * ease((u + 1) / 2) + 1.2 * (YY > cy), 2))[top]
    water = np.hypot((XX - cx) / (rx - 1), (YY - cy) / (ry - 0.75)) <= 1.0
    w = 5.8 + 0.5 * (YY - cy) - 1.6 * ease((u + 0.2) / 1.1)
    px, py, reach = P['pipe']
    sx, sy = px - reach, cy - 1
    breeze = ease((p - 7) / 5) * (1 - ease((p - 22) / 7))
    d = np.hypot(XX - sx, (YY - sy) * 3.0)
    ring = np.cos(2 * np.pi * (d / 6.4 - p / 4.0)) > 0.35
    w = w + whole((2.0 + 0.8 * breeze) * ring * np.exp(-d / (11.0 + 7 * breeze)) * (d > 1.5), 2)
    if muzzle:                                             # small rings where one drinks
        d = np.hypot(XX - muzzle[0], (YY - muzzle[1]) * 2.4)
        w = w + whole(2.0 * (np.cos(2 * np.pi * (d / 5.0 - p / 8.0)) > 0.3) * (d < 6.5), 2)
    im[water] = colours('tx_tank_water', np.clip(whole(w, 2), 0, 10))[water]
    # the pipe from the mill's foot, and its thin stream
    for y in range(py, int(cy - ry) + 1):
        dot(im, px, y, 'tx_tank_steel', 4.4)
        dot(im, px + 1, y, 'tx_tank_steel', 1.6)
    for x in range(sx, px + 1):
        dot(im, x, py - 1, 'tx_tank_steel', 5.0)
        dot(im, x, py, 'tx_tank_steel', 1.8)
    for y in range(py + 1, int(sy) + 1):
        dot(im, sx - (1 if y > py + 1 else 0), y, 'tx_tank_water', 9.7)


# ---- the longhorns

HIDE = {'k': ('tx_tank_hide', 0.6), 'd': ('tx_tank_hide', 2.0), 'b': ('tx_tank_hide', 3.4), 'r': ('tx_tank_hide', 5.0),
        'l': ('tx_tank_hide', 6.6), 'm': ('tx_tank_hide', 1.2), 'h': ('tx_tank_steel', 8.8), 'H': ('tx_tank_steel', 5.0)}
COWS = {
    'up': ['...h.......h.',
           '...hh.....hh.',
           '....HhhkhhH..',
           '.llllllbbbb..',
           'brrrrrrbbkbb.',
           'brbbbbbbb.bbm',
           'd.bbbbbbd....',
           'd.dbdddbd....',
           '..d.d..d.d...',
           '..k.k..k.k...'],
    'half': ['....h.......h',
             '....hh.....hh',
             '.llllHhhkhhH.',
             'brrrrrrbbbb..',
             'brbbbbbbbkbb.',
             'd.bbbbbbd.bbm',
             'd.dbdddbd....',
             '..d.d..d.d...',
             '..k.k..k.k...'],
    'drink': ['......h.....h',
              '.llll.hh...hh',
              'brrrrrrHhkhH.',
              'brbbbbbbbkbb.',
              'd.bbbbbbd.bbm',
              'd.dbdddbd....',
              '..d.d..d.d...',
              '..k.k..k.k...'],
}
# the standing one switches its tail
COWS['tail'] = [('.' + r[0] + r[2:]) if 6 <= j < 8 else r for j, r in enumerate(COWS['up'])]
STORY = {12: 'half', 13: 'half', 22: 'half', 23: 'half', **{p: 'up' for p in range(14, 22)}}


def shadow(im, x0, foot):
    """A longhorn's shadow: long and level, away from the light."""
    im[foot, x0 + 2:x0 + 18] *= np.array([0.66, 0.56, 0.72])


def cow(im, pose, x0, foot):
    rows = COWS[pose]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in HIDE:
                dot(im, x0 + i, foot - len(rows) + 1 + j, *HIDE[ch])


# ---- frames

def gust(p):
    """The breeze at pose p, 0..1 per pixel: one soft band crossing from the left, once a loop."""
    c = -24 + 5.6 * (p - 3)
    d = (XX + 0.5 * (YY - 50) - c) / 24.0
    return np.where(np.abs(d) < 1, 0.5 + 0.5 * np.cos(np.pi * d), 0.0)


def frame_at(p, art):
    P = PLAN[art]
    im = sky(P)
    plain(im, P, gust(p))
    vane(im, P)
    tower(im, P)
    wheel(im, P, turn_at(p, 8))
    (a, ax, ay), (b, bx, by) = P['cows']
    shadow(im, ax, ay)
    shadow(im, bx, by)
    drinking = p not in STORY
    tank(im, P, p, (bx + 13.5, by - 3) if drinking else None)
    tufts(im, P, gust(p))
    cow(im, 'tail' if p in (4, 5, 25, 26) else a, ax, ay)
    cow(im, STORY.get(p, b), bx, by)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'mill')


if __name__ == '__main__':
    skies = {'sunset': [(y, ramp('tx_tank_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
