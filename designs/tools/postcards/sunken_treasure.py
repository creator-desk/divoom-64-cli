"""Sunken Treasure: two divers find an iron-bound chest of gold on a reef, the high carved stern of a galleon behind them. An adventure film that never was: no skull, no flag, no name, nobody's characters. Part of Film IV: Summer Matinee.

The picture: one shaft of sun falls through deep blue-green water on a wooden chest that has tipped over on the sand. Its lid is thrown back and a heap of coins has poured out, with a silver goblet and three cut gems in it. One diver swims in from the left over the sand with a torch in her far hand and lifts a coin into the light; the other, in a dark hood and a pale mask, drifts over backwards on the right and throws up both hands. Behind them a galleon leans on the reef, seen from its starboard quarter: two rows of stern windows, a carved rail, planks that end in a ragged hole, bare ribs, the stump of a mast and two slack ropes. Pink reef fish scatter through the light.

Scale, in the art: 11 px to the metre at the divers (she is 28 px from head to fin tip, 2.5 m, about 4.5 m from our eye; he is a little nearer, 12 px to the metre), 18 px at the chest (21 px, 1.2 m wide, 2.8 m away) and 4 px at the galleon (12 m away: 9 m of it stand clear of the reef). On the face the chest is 17 px to the metre, the divers keep their scale, and the galleon is 3 px, 16 m away.

What is bent: gold does not glow under water, it only throws back the sun, but here its light warms the sand and the divers. Wood seldom lasts in warm seas, where shipworm eats it. The coins are drawn about six times too large, so that each is a coin. And real divers leave a wreck as they find it, which is why the coin goes back.

The story, one a loop: frame 0 is the discovery, the coin held up, both hands in the air, the fish flung apart. She lays the coin back on the heap, his hands sink and the fish gather; the coin slides to the foot of the heap while a slow wave of light runs over the gold; she picks it up again and lifts it, and all begins anew.

The motion: she moves on the first frame of every three, he on the second, the fish on the third, 16 moves a loop, so no two ever change the picture together. The wave of light and the bubbles take the shared beat of 32 poses.

The face: the clock and date stand on open water above the wreck. The shaft comes down through the column on the right, where he floats clear of the sand with one fish and his bubbles above him; another fish darts up the column on the left; nothing changes at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sunken-treasure'
FRAMES, SPEED = 48, 200
META = {"title": "Sunken Treasure", "category": "creative",
        "description": "Two divers find an old wooden chest spilling gold coins beside a sunken galleon; one lifts a coin into the light as small fish scatter. #ocean #adventure #pixelart"}
TEXT = ('#FFFFF4', '#FFEFA8')          # a clock in warm white and a date in pale gold, on deep blue-green water

# This design's own ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # water: ink blue, deep blue-green, sea green, then the shaft of sun in aqua and cream
    'fm_sunk_water': pk.make_ramp(['#04182E', '#083E5A', '#0C667E', '#2494A4', '#7CD0C8', '#F4FCE0']),
    # the galleon, seen through the water: ink teal, slate, old wood, pale wood in the sun
    'fm_sunk_hull': pk.make_ramp(['#05203A', '#10384C', '#3A5658', '#7C7E62', '#C0AC78', '#F2E0AC']),
    'fm_sunk_sand': pk.make_ramp(['#0A3450', '#245E74', '#5C8A88', '#B0A880', '#F2CC88', '#FFF2C8']),
    'fm_sunk_rock': pk.make_ramp(['#0A1E3C', '#1E3A5C', '#3C5C74', '#6C8084', '#B0A890', '#F0DCB0']),
    'fm_sunk_gold': pk.make_ramp(['#3A1428', '#7E3418', '#C87018', '#F8B020', '#FFE05C', '#FFFCD4']),
    'fm_sunk_chest': pk.make_ramp(['#1C1024', '#42202C', '#70382C', '#A45C34', '#D89450', '#FFD490']),
    'fm_sunk_iron': pk.make_ramp(['#0A1024', '#1E2A40', '#3E4C60', '#70808A', '#B4BCB0', '#FFF0CC']),
    'fm_sunk_skin': pk.make_ramp(['#2C1828', '#5C3434', '#8C543C', '#BC7C54', '#E8B488', '#FFE4C4']),
    'fm_sunk_hair': pk.make_ramp(['#0E0A18', '#2A1A28', '#5C3028', '#A05C34', '#D89C5C', '#FCDCA0']),
    'fm_sunk_rose': pk.make_ramp(['#2C0C34', '#641848', '#AC2C5C', '#E85870', '#FF9C94', '#FFE0CC']),
    'fm_sunk_navy': pk.make_ramp(['#060A20', '#101C44', '#243C74', '#4868A4', '#84A8CC', '#DCECF0']),
    'fm_sunk_lilac': pk.make_ramp(['#1C1448', '#40348C', '#7464C0', '#A898E4', '#D4CCF8', '#FAF6FF']),
    'fm_sunk_steel': pk.make_ramp(['#142848', '#34587C', '#6890AC', '#A4C8D0', '#DCF0E8', '#FFFFF4']),
    'fm_sunk_green': pk.make_ramp(['#04302C', '#08644C', '#14A068', '#54D88C', '#A8F8BC', '#F0FFE8']),
})
WATER, HULL, SAND, ROCK, GOLD, CHEST, IRON = ('fm_sunk_' + n for n in ('water', 'hull', 'sand', 'rock', 'gold', 'chest', 'iron'))
SKIN, HAIR, ROSE, NAVY, LILAC, STEEL, GREEN = ('fm_sunk_' + n for n in ('skin', 'hair', 'rose', 'navy', 'lilac', 'steel', 'green'))
FINE = (WATER,)                          # ramps laid in quarter steps; the others in half steps

TICKS = FRAMES // 3                   # 16 moves a loop
SS = 6                                # sub-pixels to a side, for everything laid by outline


def tick(k, slot):
    """The moves made by the frame k by a group that moves on the frame `slot` (0, 1 or 2) of every three, so that no two groups share a step."""
    return ((k - slot) // 3) % TICKS


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds. 32 poses a loop."""
    return k // 3 * 2 + min(k % 3, 1)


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
    """Round tones to whole steps (per=2: half steps, 4: quarter steps), so that shapes stay crisp."""
    return np.round(step * per) / per

YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, bent light) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, y0, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its first row on row y0; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def mask(points):
    """The pixels that a polygon covers by half or more; points in panel pixels, a pixel's middle at its whole number."""
    gy, gx = np.mgrid[0:N * SS, 0:N * SS]
    px, py = (gx + 0.5) / SS - 0.5, (gy + 0.5) / SS - 0.5
    inside = np.zeros(px.shape, bool)
    for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]):
        if y0 != y1:
            inside ^= ((y0 > py) != (y1 > py)) & (px < (x1 - x0) * (py - y0) / (y1 - y0) + x0)
    return inside.reshape(N, SS, N, SS).mean((1, 3)) >= 0.5


def segment(T, a, b, name, step):
    """A 1 px line."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) + 0.5) or 1
    for i in range(n + 1):
        T.dot(math.floor(a[0] + (b[0] - a[0]) * i / n + 0.5), math.floor(a[1] + (b[1] - a[1]) * i / n + 0.5), name, step)


def rods(T, parts, warm=None, rim=0.0):
    """Tapering rods, the first the furthest: ((x, y), (x, y), half width, half width, ramp, step). Each pixel goes whole to the rod that covers most of it; a pixel with open water above it is lit, one with open water below it is shaded. warm: steps added by the gold's light; rim: steps added on the left edge, toward the shaft of sun."""
    gy, gx = np.mgrid[0:N * SS, 0:N * SS]
    px, py = (gx + 0.5) / SS - 0.5, (gy + 0.5) / SS - 0.5
    owner = np.full(px.shape, -1)
    for i, (a, b, ra, rb, *_) in enumerate(parts):
        dx, dy = b[0] - a[0], b[1] - a[1]
        q = np.clip(((px - a[0]) * dx + (py - a[1]) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1)
        owner[np.hypot(px - a[0] - q * dx, py - a[1] - q * dy) <= ra + (rb - ra) * q] = i
    cells = owner.reshape(N, SS, N, SS).transpose(0, 2, 1, 3).reshape(N, N, -1)
    share = np.stack([(cells == i).mean(-1) for i in range(len(parts))])
    on, best = share.sum(0) >= 0.5, share.argmax(0)
    for y, x in zip(*np.nonzero(on)):
        up, down = y > 0 and not on[y - 1, x], y < N - 1 and not on[y + 1, x]
        T.dot(x, y, parts[best[y, x]][4], parts[best[y, x]][5] + 0.9 * up - 0.9 * (down and not up) + (warm[y, x] if warm is not None else 0) + rim * (x > 0 and not on[y, x - 1]))


def bend(a, b, upper, lower, side):
    """The elbow or knee between a and b: side 1 or -1 says to which side it goes."""
    d = min(math.dist(a, b), upper + lower - 0.01)
    u = (upper ** 2 - lower ** 2 + d * d) / (2 * d)
    h = math.sqrt(max(upper ** 2 - u * u, 0)) * side
    ex, ey = (b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b)
    return a[0] + ex * u - ey * h, a[1] + ey * u + ex * h


# ---- the plan of both versions

PLAN = {
    True: dict(
        water=[(0, 5.5), (14, 4.6), (30, 3.6), (46, 3.0), (63, 2.6)],
        shaft=(49, 5, 40, 13, 3.2), bed=44,
        stern=(1, 43, 1.0), chest=(36, 52, 0.96),
        one=(21, 45), two=(57, 13), school=(35, 23), shade=(58, 52, 6)),
    False: dict(
        water=[(0, 4.5), (14, 4.25), (25, 4.0), (30, 3.75), (48, 3.0), (63, 2.6)],
        shaft=(60, 4, 45, 10, 2.8), bed=48,
        stern=(0, 51, 0.74), chest=(34, 54, 0.9),
        one=(19, 50), two=(59, 24), school=(33, 32), shade=(59, 60, 6)),
}


# ---- the water and the one shaft of sun

def shaft(art):
    """The shaft of sun: strength 0 to 1 at every pixel. It widens on its way down to the chest, its right edge crisp and its left one soft."""
    x0, w0, x1, w1, _ = PLAN[art]['shaft']
    t = YY / PLAN[art]['bed']
    mid, half = x0 + (x1 - x0) * t, w0 + (w1 - w0) * t
    u = (XX - mid) / half
    s = ease((u + 1.15) / 0.5) * ease((1.08 - u) / 0.28)
    inner = 0.72 + 0.28 * (np.abs(u - 0.15) < 0.42)          # a brighter band within it
    return s * inner * np.clip(1.25 - 0.35 * t, 0, 1)


def sea(T, art):
    P = PLAN[art]
    s = np.interp(YY, [r for r, _ in P['water']], [v for _, v in P['water']])
    s = s + (0.5 if art else 0.2) * (vn(XX, YY * 2.2, 13.0, 4) - 0.5)
    lift = P['shaft'][4] * shaft(art)
    if not art:                          # behind the clock the shaft is only just there, and it gathers below the date
        lift = lift * np.clip(np.maximum((YY - 23) / 4, (XX - 44) / 3), 0.06, 1)
    T.put(YY < N, WATER, whole(s + lift, 4))


# ---- the galleon's stern

def stern(T, art):
    """The high carved stern, leaning to the left on the reef and seen from its starboard quarter: the flat end of the ship with two rows of windows under a curved rail, drawn in below to the rudder; then the side running off to the right, a deck lower at each step, broken open, its ribs bare. u runs to the right and v up, in art pixels; the whole ship is turned by its lean."""
    x0, y0, size = PLAN[art]['stern']
    lean = math.radians(-17)

    def at(u, v):
        u, v = u * size, v * size
        return x0 + u * math.cos(lean) + v * math.sin(lean) + 10 * size, y0 - u * math.sin(lean) * 0.5 - v * math.cos(lean)

    def face(points, name, step):
        on = mask([at(*p) for p in points])
        T.put(on, name, step)
        return on

    grain = 0.9 * (vn(XX / 3.0, YY * 1.4, 1.6, 8) - 0.5)
    sun = 1.8 * shaft(art)
    # the mast stump, broken off short, and its ropes
    high = 40 if art else 34.5
    rods(T, [(at(25, 16), at(27, high), 1.4 * size, 0.9 * size, HULL, 3.0)])
    T.dot(*at(27.4, high + 1.2), HULL, 5.5)
    tip = at(27, high - 1)
    for (u, v), sag in (((16, 31), 1.6), ((37, 16), 2.4)):
        end = at(u, v)
        pts = [(tip[0] + (end[0] - tip[0]) * q, tip[1] + (end[1] - tip[1]) * q + sag * size * 4 * q * (1 - q)) for q in np.linspace(0, 1, 9)]
        for a, b in zip(pts, pts[1:]):
            segment(T, a, b, HULL, 3.6 if art else 4.2)
    # the far side's ribs, then this side: poop, quarterdeck, and planks that end in a ragged hole
    for u, h in ((29, 19), (33, 17), (37, 14)):
        a, m, b = at(u, 3), at(u + 2.6, h * 0.6), at(u + 0.6, h)
        rods(T, [(a, m, 0.8, 0.75, HULL, 1.8), (m, b, 0.75, 0.55, HULL, 2.0)])
    side = face([(14, -3), (42, -3), (42, 2), (39, 5), (36, 3.5), (33, 8.5), (30, 7), (28.5, 13.5), (27, 12), (26.4, 22), (21.6, 23.5), (21, 31), (14, 34)], HULL, whole(2.7 + grain + sun, 2))
    for v, end in ((2, 38), (6.5, 33), (11, 28), (15.5, 26.5), (20, 26.5), (26, 21.4)):          # wales: long seams that sweep up toward the stern, each under a paler edge
        for u in np.linspace(14, end, 90):
            for dv, st in ((0, 1.2), (1.1, 4.2)):
                x, y = (int(math.floor(c + 0.5)) for c in at(u, v + dv + 4.0 * max(0, (30 - u) / 16) ** 2 - 1.5))
                if 0 <= x < N and 0 <= y < N and side[y, x]:
                    T.dot(x, y, HULL, st)
    for u, v in ((19.5, 14.2), (24.5, 12.6), (20.5, 5.4), (26, 4.4)):          # plain square ports
        x, y = (int(round(c)) for c in at(u, v))
        for j in range(2):
            for i in range(2):
                T.dot(x + i, y - j, HULL, 0.2)
        T.dot(x, y - 2, HULL, 4.8)
        T.dot(x + 1, y - 2, HULL, 4.8)
    segment(T, at(14, 34.2), at(21, 31.2), HULL, 6.0)
    segment(T, at(21.8, 23.7), at(26.4, 22.2), HULL, 5.6)
    for u, h in ((30, 19), (34, 17), (38, 14.5), (42, 10)):
        a, m, b = at(u - 1, 1), at(u + 2.4, h * 0.55), at(u, h)
        rods(T, [(a, m, 1.0, 0.85, HULL, 4.4), (m, b, 0.85, 0.6, HULL, 5.2)])
    # the flat of the stern: drawn in to the rudder low down, widest at the lower gallery, much narrower above
    face([(7, -3), (10, -3), (11, 2), (14.4, 5.5), (17.6, 8), (17.4, 12), (15.6, 18), (14.2, 25), (14, 31), (12, 32.6), (8.5, 33.2), (5, 32.6), (3, 31), (2.8, 25), (1.4, 18), (-0.4, 12), (-0.6, 8), (2.6, 5.5), (6, 2)], HULL, whole(4.0 + grain + 0.6 * sun, 2))
    rods(T, [(at(8.5, -3), at(8.5, 6), 0.9, 0.9, HULL, 1.2)])
    for v, lo, hi, st in ((7.4, -1.8, 18.8, 6.4), (15.8, 0.4, 17.4, 6.6), (24, 2, 14.2, 7.0)):          # the galleries' ledges, each over a line of shade
        a, b = at(lo, v), at(hi, v)
        n = int(round(b[0])) - int(round(a[0]))
        for i in range(n + 1):
            x, y = int(round(a[0])) + i, int(math.floor(a[1] + (b[1] - a[1]) * i / n + 0.5))
            T.dot(x, y, HULL, st)
            if 0 < i < n:
                T.dot(x, y + 1, HULL, 1.6)
    wide, pitch = (2, 4) if art else (1, 3)
    for v, many, mid in ((9.4, 4, 8.6), (17.6, 3, 8.6)):          # windows, level with their ledge
        for i in range(many):
            x = int(round(at(mid, v)[0] - (many * pitch - (pitch - wide)) / 2 + i * pitch))
            y = int(round(np.interp(x, (at(0, v)[0], at(17, v)[0]), (at(0, v)[1], at(17, v)[1]))))
            for j in range(4 if art else 3):
                for c in range(wide):
                    T.dot(x + c, y - j, HULL, 0.3)
    rail = [(2.4, 25), (2.2, 31.4), (5, 33), (8.5, 33.6), (12, 33), (14.8, 31.4), (14.4, 25)]          # the carved rail round the top
    for a, b in zip(rail, rail[1:]):
        segment(T, at(*a), at(*b), HULL, 7.4)
    for n, (u, v) in enumerate(((5, 28.6), (8.4, 29.6), (11.8, 28.4))):          # three carved scrolls under it
        x, y = (int(round(c)) for c in at(u, v))
        for dx, dy, st in ((0, 0, 6.6), (1, 0, 5.6), (0, 1, 5.4), (1, 1, 1.8)) if art else ((0, 0, 6),):
            T.dot(x + dx, y + dy + (n == 1), HULL, st)


# ---- the sea bed

def bed(T, art, warm):
    P = PLAN[art]
    far = P['bed'] + 1.4 * np.sin(XX / 9.0 + 1.0) + 1.2 * (vn(XX, 0 * YY, 5.0, 12) - 0.5)
    ridge = far - 4.5 * np.clip(1 - np.abs(XX - 16) / 20.0, 0, 1) - 2.5 * (vn(XX, 0 * YY, 3.5, 17) - 0.3)
    T.put(YY >= ridge, ROCK, whole(2.0 + 1.0 * (vn(XX, YY, 2.6, 13) - 0.5) + 0.9 * shaft(art), 2))
    s = 2.6 + 0.045 * (YY - P['bed']) + 1.1 * (vn(XX / 3.4, YY * 1.3, 2.4, 21) - 0.5) + 1.6 * shaft(art) * (YY < P['bed'] + 14)
    T.put(YY >= far, SAND, whole(s + warm, 2))


CORAL = {
    'fan': ['...k...k..',
            '.k.l.k.l.k',
            '.l.lkl.l.l',
            'kl.mlm.mkl',
            '.lm.mmlmm.',
            '..lmmmmm..',
            '...lmmn...',
            '....mn....'],
    'tubes': ['....kk.',
              'kk..oo.',
              'oo..lm.',
              'lm.klm.',
              'lmkklmn',
              'lmoolmn',
              'lmlmlmn',
              'lmlmlmn'],
    'round': ['...kkl...',
              '.kklllml.',
              'klmlmllmm',
              'llmllmmln',
              'lmllmmlmn',
              '.mmlmmnn.']}
REEF = {True: (('round', LILAC, -3, 58, 4.2), ('tubes', ROSE, 57, 63, 4.6), ('round', ROSE, 50, 64, 3.4)),
        False: (('round', LILAC, -4, 63, 4.2),)}


def reef(T, art, warm):
    tone = dict(k=2.2, l=1.1, m=0.0, n=-1.2, o=-2.6)
    for name, ramp, x, foot, st in REEF[art]:
        rows = CORAL[name]
        T.sprite(rows, x, foot - len(rows) + 1, {c: (ramp, st + v) for c, v in tone.items()})


# ---- the chest and the gold

def chest(T, art):
    """An iron-bound chest tipped over to the left, its lid thrown back. u to the right along its front, v up; (x, y) is its lower left corner."""
    x0, y0, size = PLAN[art]['chest']
    tip = math.radians(13)

    def at(u, v):
        u, v = u * size, v * size
        return x0 + u * math.cos(tip) + v * math.sin(tip) * -0.6, y0 - u * math.sin(tip) - v * math.cos(tip)

    def face(points, name, step):
        on = mask([at(*p) for p in points])
        T.put(on, name, step)
        return on

    grain = 0.8 * (vn(XX / 2.6, YY * 1.6, 1.4, 31) - 0.5)
    # the lid, thrown back: we look into its hollow, so its rim is bright and its inside dark
    face([(-0.4, 9), (-0.6, 15.6), (0.6, 17.8), (3, 18.6), (15.4, 18.6), (18, 17.8), (19.4, 15.6), (19.2, 9)], CHEST, 6.8)
    face([(18.6, 9), (19.2, 15.6), (18, 17.8), (20.8, 16.8), (22, 14.6), (21.4, 10)], CHEST, 2.0)
    face([(1, 9), (1, 15), (2.2, 16.6), (16.4, 16.6), (17.6, 15), (17.4, 9)], CHEST, whole(2.2 + grain + np.clip(YY - y0 + 17, 0, 9) * 0.16, 2))
    for u in (3.6, 13.0):
        face([(u, 9), (u + 2, 9), (u + 2, 18.8), (u, 18.8)], IRON, 3.6)
        segment(T, at(u + 0.4, 17.9), at(u + 1.6, 17.9), IRON, 7.6)
    # the end wall to the right, in shade, then the front
    face([(17, 0), (21, 2.4), (21.4, 10.5), (17.6, 9)], CHEST, 2.2)
    face([(0, 0), (17.4, 0), (18, 9), (-0.4, 9)], CHEST, whole(4.9 + grain, 2))
    for v in (3, 6):
        segment(T, at(0.4, v), at(17, v), CHEST, 3.0)
    for u in (3.8, 13.2):
        face([(u, -0.2), (u + 2, -0.2), (u + 2, 9.2), (u, 9.2)], IRON, 4.0)
        for v in (1.4, 7.4):
            T.dot(*at(u + 0.8, v), IRON, 7.6)
    segment(T, at(-0.4, 9), at(18, 9), IRON, 6.0)
    for du, dv, st in ((0, 7.6, 6.6), (1.2, 7.6, 5.6), (0, 6.4, 5.4), (1.2, 6.4, 0.5)):          # the lock
        T.dot(*at(9.6 + du, dv), IRON, st)
    segment(T, at(0, 0.2), at(17.2, 0.2), CHEST, 1.6)
    return at


COINS = [['.kkk.', 'kllll', 'mllmm', '.nnn.'],          # lying flat
         ['.kk..', 'klll.', 'klllm', '.nmmn'],          # tilted to the right
         ['..kk.', '.kllk', 'klllm', 'nmmn.'],          # tilted to the left
         ['.kkl.', 'klmkl', 'kmmll', 'kllmm', '.nnn.'],          # standing, its face to us
         ['kk.', 'llm', 'llm', 'mmn', '.n.']]          # standing, nearly edge-on
TONE = dict(k=9.2, l=7.2, m=5.8, n=2.2)


def heap(T, art, at, p):
    """The gold: a mound in the chest's mouth, a tongue over its lower corner and a wide spill down the sand, all of separate coins; a slow wave of light runs down it once a loop."""
    x0, y0, _ = PLAN[art]['chest']
    mouth = mask([at(0.6, 9), at(1.6, 12), at(5, 14.4), at(9, 14), at(13, 12.2), at(17, 11), at(17.4, 9)])
    tongue = mask([at(-1, 9.6), at(4.6, 12), at(7.4, 9.6), at(6, 4), at(7, -1), (x0 + 8, y0 + 4), (x0 - 10, y0 + 4), (x0 - 6, y0 - 1), (x0 - 3.4, y0 - 5)])
    spill = mask([(x0 - 14, y0 + 6.4), (x0 - 10, y0 + 2.6), (x0 - 5, y0 - 1), (x0 + 4, y0 - 1), (x0 + 12, y0 + 2.5), (x0 + 15, y0 + 5), (x0 + 7, y0 + 8.4), (x0 - 6, y0 + 8.8)])
    on = mouth | tongue | spill
    T.put(on, GOLD, 2.4)
    wave = beat_wave(p, YY * 1.0 + XX * -0.35)
    spots = []
    for r in range(0, 16):
        for c in range(0, 16):
            x = c * 4.5 + 2.2 * (r % 2) + 1.5 * (_hash(c, r, 5) - 0.5)
            y = r * 2.9 + y0 - 24 + 1.2 * (_hash(c, r, 6) - 0.5)
            if 0 <= int(y) < N and 0 <= int(x) < N and on[int(y), int(x)]:
                spots.append((y, x, int(_hash(c, r, 7) * 4.99)))
    spots += [(y0 + a, x0 + b, n) for a, b, n in LOOSE]
    for y, x, n in sorted(spots):
        rows = COINS[n]
        yy, xx = min(N - 1, int(round(y))), min(N - 1, max(0, int(round(x))))
        lit = -0.9 + 1.5 * _hash(x, y, 9) + 1.2 * wave[yy, xx]
        T.sprite(rows, xx - 2, yy - 2, {c: (GOLD, s + lit * (0.6 if c in 'kl' else 0.9)) for c, s in TONE.items()})


LOOSE = ((9, -15, 0), (6, -20, 2))          # coins that rolled away from the rest: rows down and columns right of the chest's corner


def beat_wave(p, along):
    """A slow wave of light once a loop: 0 to 1 on every pixel."""
    u = ((along - 18) / 58.0 - p / 32.0 + 0.35) % 1.0
    return np.where(u < 0.34, np.sin(np.pi * u / 0.34) ** 2, 0)


GOBLET = ['kllmmn',
          'lkllmn',
          'olmmmo',
          '.lmmn.',
          '..mn..',
          '..lm..',
          '.klmn.']


def riches(T, art):
    """A silver goblet lying in the gold, and three cut gems."""
    x0, y0, _ = PLAN[art]['chest']
    T.sprite(GOBLET, x0 + 5, y0 - 3, dict(k=(STEEL, 9.4), l=(STEEL, 7.4), m=(STEEL, 5.4), n=(STEEL, 3.2), o=(STEEL, 1.6)))
    for x, y, ramp in ((-4, 1, ROSE), (-9, 4, GREEN), (9, -13, ROSE)):
        T.sprite(['.kl', 'klm', 'lmn'], x0 + x, y0 + y, dict(k=(ramp, 8.6), l=(ramp, 6.2), m=(ramp, 4.6), n=(ramp, 2.8)))


# ---- the divers

HEAD_ONE = ['.bb.hhh..',          # looking to the right: dark curls tied back, a clear mask with both eyes in it, a regulator
            'bbbhHHhh.',
            'bbhhhhhhh',
            '.hfffffff',
            '.hfgeGgef',
            '.hfgegGef',
            '..sfffsff',
            '..sssrrr.',
            '...ssrRr.']
HEAD_TWO = ['...nnnnn.',          # a dark hood, the head tipped back and turned to the left: a pale mask with a glint in its corner, eyes wide, the mouthpiece and the chin under it
            '..nNNnnnn',
            '.fffffffn',
            '.fwgggGfn',
            'fgeigeifn',
            'fggGzggfn',
            '.ffffffsn',
            '.rrssssn.',
            'Rrrszsn..',
            '..zzzn...']
PALM = ['.s..',          # an open hand: the fingers as one soft block, the thumb out toward the head
        'sss.',
        'sss.',
        'ssSs',
        '.zz.']


def warmth(art):
    """The steps that the gold's warm light adds round it."""
    x0, y0, _ = PLAN[art]['chest']
    return 3.4 * np.exp(-(np.hypot(XX - x0 + 3, (YY - y0 - 1) / 0.75) / 17.0) ** 2)


def diver_one(T, art, hand, warm, kick):
    """She swims down from the left, her head by the gold and her fins high: the near arm to the coins, a torch in the far hand."""
    x, y = PLAN[art]['one']
    s, h = (x - 4, y + 4), (x - 10.5, y + 1)
    far = (x - 1.5, y + 11)
    el = bend((x - 3, y + 5), far, 3.8, 4.0, 1)
    k1, k2 = (x - 15, y - 2 - 0.6 * kick), (x - 15, y + 0.5 + 0.6 * kick)
    a1, a2 = (x - 19, y - 4.4 - kick), (x - 19.4, y - 0.6 + kick)
    f1, f2 = (x - 24.5, y - 8.4 - 1.5 * kick), (x - 25.5, y - 2 + 2 * kick)
    w = 0.6 * warm
    rods(T, [(a2, f2, 0.9, 1.6, GREEN, 3.6), (h, k2, 1.6, 1.3, NAVY, 3.4), (k2, a2, 1.2, 0.9, NAVY, 3.4),
             ((x - 3, y + 5), el, 1.2, 1.0, ROSE, 3.2), (el, far, 1.0, 0.8, ROSE, 3.4),
             ((x - 5.5, y - 0.4), (x - 11.6, y - 3.2), 1.7, 1.5, STEEL, 6.2),
             (a1, f1, 1.0, 1.8, GREEN, 5.8), (h, k1, 1.8, 1.4, NAVY, 5.0), (k1, a1, 1.3, 0.95, NAVY, 5.2),
             (s, h, 2.5, 1.9, ROSE, 3.8)], w)
    T.sprite(['mllk', 'mmlk'], int(far[0]), int(far[1]) - 1, dict(k=(GOLD, 10), l=(STEEL, 6.0), m=(STEEL, 3.4)))
    skin = 4.4
    T.sprite(HEAD_ONE, x - 4, y - 6, dict(h=(HAIR, 2.0), H=(HAIR, 4.2), b=(HAIR, 1.4), f=(GREEN, 6.6), g=(SKIN, skin + 1.2), G=(SKIN, skin + 2.2), e=(HAIR, 0), s=(SKIN, skin + 0.4), S=(SKIN, skin + 1.4), r=(STEEL, 4.0), R=(STEEL, 7.0)))
    near = (x - 2.4, y + 6.2)
    el = bend(near, hand, 6.0, 6.4, 1)
    rods(T, [(near, el, 1.5, 1.2, ROSE, 5.6), (el, hand, 1.2, 1.0, ROSE, 6.0)], w)
    T.sprite(['sS', 'zs'], int(round(hand[0])), int(round(hand[1])) - 1, dict(s=(SKIN, skin + 1.4), S=(SKIN, skin + 2.2), z=(SKIN, skin)))


LIMBS = {          # his joints, from the middle of his head: hip, then knee, ankle and fin tip of the far leg and the near one, the hands low and the hands up
    True: dict(hip=(-6, 12.5), far=((-3.4, 18), (0.2, 21.4), (3.6, 25)), near=((-11, 12.2), (-13, 17), (-17.5, 19.6)),
               low=((-10.5, 8.5), (4, 13)), high=((-10.5, -3.5), (3.4, -7))),
    False: dict(hip=(-5, 13), far=((-1.6, 18.4), (0.2, 23.2), (1.6, 28)), near=((-10.6, 10.6), (-14.4, 9.4), (-18.8, 8.2)),
                low=((-6, 9), (2, 13)), high=((-7, 8), (2, -6)))}


def diver_two(T, art, up, warm, kick):
    """He floats back from the gold on the right, his body leaning away from it, knees bent and fins trailing. up: 0 hands low, 1 both thrown up."""
    x, y = PLAN[art]['two']
    J = LIMBS[art]

    def at(p, dx=0.0, dy=0.0):
        return x + p[0] + dx, y + p[1] + dy
    neck, hip = at((0, 5)), at(J['hip'])
    ux, uy = (hip[0] - neck[0]) / math.dist(neck, hip), (hip[1] - neck[1]) / math.dist(neck, hip)          # down his back; (uy, -ux) points behind him

    def back(q, off):
        return neck[0] + ux * q + uy * off, neck[1] + uy * q - ux * off
    L, R = back(1.6, -2.0), back(1.4, 2.2)
    hl, hr = (tuple(a + (b - a) * up for a, b in zip(at(lo), at(hi))) for lo, hi in zip(J['low'], J['high']))
    el, er = bend(L, hl, 4.4, 4.6, -1), bend(R, hr, 5.0, 5.2, 1)
    k2, a2, f2 = at(J['far'][0]), at(J['far'][1], 0, 0.5 * kick), at(J['far'][2], 0, kick)
    k1, a1, f1 = at(J['near'][0], 0, -0.5 * kick), at(J['near'][1], 0, -0.5 * kick), at(J['near'][2], 0, -kick)
    w = 0.6 * warm
    skin = 6.4

    def palm(hx, hy, flip):
        T.sprite(PALM, int(round(hx)) - 2, int(round(hy)) - 4, dict(s=(SKIN, skin + 1.2), S=(SKIN, skin + 0.4), z=(SKIN, skin - 1)), flip=flip)
    palm(*hr, True)          # the far hand, behind his head and the tank on its way up
    rods(T, [(R, er, 1.3, 1.1, LILAC, 2.8), (er, hr, 1.1, 0.9, LILAC, 3.2),
             (back(0.6, 3.4), back(7.6, 3.6), 1.5, 1.5, STEEL, 6.4),
             (a2, f2, 0.8, 1.6, LILAC, 4.4), (hip, k2, 1.9, 1.6, LILAC, 2.2), (k2, a2, 1.5, 1.1, LILAC, 2.4),
             (a1, f1, 0.9, 1.8, LILAC, 6.0), (hip, k1, 2.0, 1.7, LILAC, 3.4), (k1, a1, 1.6, 1.2, LILAC, 3.6),
             (back(5, 0), hip, 2.3, 1.9, LILAC, 3.4),
             (back(0.6, 0), back(5.6, 0), 2.5, 2.5, NAVY, 1.6),
             (L, el, 1.4, 1.15, LILAC, 3.8), (el, hl, 1.15, 0.9, LILAC, 4.2)], w, 1.3)
    segment(T, back(1.2, -0.4), back(6.4, -0.6), STEEL, 4.6)          # the vest's strap
    segment(T, back(5.8, -1.8), back(6.2, 1.8), STEEL, 3.4)
    for a, b in ((hip, k1), (k1, a1), (L, el)):          # a pale panel down the side of the suit
        segment(T, a, b, LILAC, 7.0)
    T.sprite(HEAD_TWO, x - 4, y - 5, dict(n=(NAVY, 1.2), N=(NAVY, 3.2), f=(STEEL, 7.6), w=(STEEL, 10), g=(SKIN, skin + 0.2), G=(SKIN, skin + 1.2), i=(STEEL, 8.6), e=(HAIR, 0.6), s=(SKIN, skin - 0.2), z=(SKIN, skin - 1.8), r=(GREEN, 3.0), R=(GREEN, 5.4)))
    hose = [(x - 3.6, y + 4), (x - 3, y + 6), (x + 0.4, y + 7), (x + 3.6, y + 5.6)]          # from the mouthpiece over the shoulder to the tank
    for a, b in zip(hose, hose[1:]):
        segment(T, a, b, GREEN, 3.0)
    palm(*hl, False)


# ---- the fish

FISH = {          # all heading left: one fin above, one below, a forked tail on a thin stem
    'large': ['...kk....',
              '.kekkk..k',
              'kkllllkk.',
              '..mmmm..m',
              '...mm....'],
    'middle': ['..kkk..k',
               'kekllkk.',
               '..mmm..m',
               '..mm....'],
    'small': ['.kk.k',
              'kelk.',
              '.mm.m'],
    'up': ['.kk.....',          # darting up and away
           'kekk....',
           'klllkk..',
           '.mllll.k',
           '..mmmlk.',
           '......k.'],
    'turn': ['.kk..',          # turning, seen half from in front
             'kelk.',
             'llllk',
             '.mm..']}
FISH['down'] = [row.translate(str.maketrans('km', 'mk')) for row in FISH['up'][::-1]]
# each fish: its place in the school, its drawing there, where it darts to when the school bursts, and its drawing then, heading left or not; places from the school's middle
SCHOOL = {
    True: (((-2, -11), 'middle', (-4, -19), 'up', True), ((5, -8), 'small', (5, -19), 'turn', False), ((-8, -5), 'large', (-5, -10), 'large', True), ((1, -3), 'middle', (5, -7), 'up', False),
           ((4, 3), 'small', (4, 1), 'small', False), ((-9, 2), 'middle', (-12, 2), 'down', True), ((-3, 6), 'large', (-2, 8), 'middle', True)),
    False: (((1, -1), 'middle', (0, -1), 'up', True), ((-8, 0), 'large', (-15, 0), 'middle', True), ((-27, -8), 'small', (-28, -19), 'up', True), ((-2, 4), 'small', (-7, 5), 'down', True),
            ((26, -24), 'small', (26, -28), 'up', True))}


def fishes(T, art, t):
    cx, cy = PLAN[art]['school']
    burst = (1.0, 1.0, 0.9, 0.75, 0.6, 0.45, 0.3, 0.15, 0, 0, 0, 0, 0.1, 0.45, 0.75, 0.92)[t]
    out = t >= 12 or t < 2
    for (ax, ay), calm, (bx, by), fled, left in SCHOOL[art]:
        x, y = cx + ax + (bx - ax) * burst, cy + ay + (by - ay) * burst
        rows = FISH[fled if out else calm]
        T.sprite(rows, int(round(x)) - len(rows[0]) // 2, int(round(y)) - len(rows) // 2, dict(k=(ROSE, 7.8), l=(ROSE, 6.6), m=(ROSE, 5.0), e=(ROSE, 0.4)), flip=left != out)


# ---- the story

def story(art, t):
    """Her hand, and the one coin, at the move t: put back on top of the gold, it slides to the foot, where she picks it up again and lifts it into the light."""
    x, y = PLAN[art]['one']
    x0, y0, _ = PLAN[art]['chest']
    light, top, foot = (x + 7.4, y - 1.4), (x + 8, y + 5), (x + 5.4, y + 9)
    keys = {0: light, 1: light, 2: light, 3: None, 4: None, 5: top, 6: None, 7: None, 8: None, 9: foot, 10: foot, 11: None, 12: None, 13: light, 14: light, 15: light, 16: light}
    known = [k for k in sorted(keys) if keys[k]]
    hand = tuple(float(np.interp(t, known, [keys[k][i] for k in known])) for i in (0, 1))
    if t <= 5 or t >= 10:
        coin = (hand[0] + 2, hand[1] - 1)
    else:
        q = min(1, (t - 5) / 3)
        coin = (top[0] + 2 + (foot[0] - top[0]) * q, top[1] - 1 + (foot[1] - top[1]) * q)
    return hand, coin


UP = (1, 1, 1, 1, 0.85, 0.65, 0.45, 0.25, 0.1, 0, 0, 0, 0.3, 0.7, 1, 1)


def air(T, art, p):
    """Short strings of bubbles from both divers, climbing and thinning out."""
    for (x, y), start, top in (((PLAN[art]['one'][0] + 4, PLAN[art]['one'][1] - 5), 4, 12 if art else 30), ((PLAN[art]['two'][0] + (-5 if art else 0), PLAN[art]['two'][1] - (2 if art else 7)), 18, -3)):
        for i in range(3):
            u = ((p - start) % 32 - 3 * i) * 1.5
            if 0 <= u <= y - top:
                T.dot(x + 1.2 * math.sin(0.4 * u + i), y - u, STEEL, 8.0 - 0.6 * i)


def scene(art, k=0):
    """One frame as a picture."""
    im = np.zeros((N, N, 3))
    p = beat(k)
    t1, t2, t3 = tick(k, 0), tick(k, 1), tick(k, 2)
    warm = warmth(art)
    T = Tones()
    sea(T, art)
    stern(T, art)
    if not art:          # smaller and further off on the face, so its pale wood is lit a little more
        T.step[(T.name == T.index(HULL)) & (T.step > 3)] += 0.9
    bed(T, art, warm)
    sx, sy, wide = PLAN[art]['shade']          # his soft shadow on the sand
    T.step[T.name == T.index(SAND)] -= whole(1.3 * np.exp(-(((XX - sx) / wide) ** 2 + ((YY - sy) / 1.7) ** 2) ** 2), 2)[T.name == T.index(SAND)]
    air(T, art, p)
    diver_two(T, art, UP[t2], warm, (0, 0.5, 1, 0.5)[t2 % 4])
    fishes(T, art, t3)
    at = chest(T, art)
    heap(T, art, at, p)
    riches(T, art)
    reef(T, art, warm)
    hand, coin = story(art, t1)
    diver_one(T, art, hand, warm, (0, 0.6, 1, 0.6)[t1 % 4])
    T.sprite(['.kk.', 'kllm', 'kllm', '.mn.'], int(round(coin[0])) - 1, int(round(coin[1])) - 2, dict(k=(GOLD, 9.6), l=(GOLD, 8.0), m=(GOLD, 6.2), n=(GOLD, 4.0)))
    lx, ly = PLAN[art]['one'][0] + 3, PLAN[art]['one'][1] + 10.5          # her torch's beam, on the sand and the gold
    far, turn = np.hypot(XX - lx, YY - ly), np.abs(np.arctan2(YY - ly, XX - lx) - 0.05)
    T.lay(im, lift=1.6 * ease((0.5 - turn) / 0.25) * np.clip(1 - far / 14, 0, 1) * (XX > lx), only=(SAND, GOLD, ROCK))
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'divers')


if __name__ == '__main__':
    skies = {'deep water': [(y, hexc(film(False)[0][y, 31])) for y in range(4, 26)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
