"""Great Bear Lake: a giant lake trout glides under a small fishing boat in very clear water.

The picture: early evening, the low sun on the left. The view is cut by the waterline, one level bright row across the whole width. Above it lie the lake, two ranks of long low hills (no particular ones) and an open aluminium boat with two anglers; below it clear water a few metres deep and a bed of pale stones that goes blue with distance.

The cut: in the art the waterline is row 27, so that 58% of the picture is under water, because the water is the subject. On the face it is row 41, the highest that keeps both heads, the hills and the rod below row 28, the foot of the sky kept for the text.

Scale: the hull is 48 px for a boat of 4.9 m, 9.8 px to the metre. A seated angler stands 12 px (1.25 m) above the floor, 8 of them in view over the rail. The trout is 24 px from nose to tail and 5 px deep: a fish of 1.2 m would be 12 px beside the hull, so this one swims at half the boat's distance, between us and the boat.

The story, one a loop: the trout passes under the boat at 3 px a pose, its shadow on the near stones, the head steady while the rear body and the tail swing through five drawn poses twice a lap. It goes out at the right, is wholly out of view for five poses and comes in at the left; 32 poses of 3 px are the 96 columns of a lap, so the last pose meets the first. The angler at the stern leans out and points down at it, the one at the bow turns round to look, and both sit back as it leaves. The boat rides a pixel higher while it is away. Bands of sunlight wander over the stones and the sun's path glints. The spoon hangs above the trout's way and is never taken.

The face is the same scene 14 rows lower over a shallower bed (1.7 m against 2.6 m), without the clouds; the sky behind the clock never changes.

Copied from the opener (virginia_falls_nahanni.py): the nt_ ramps listed first, beat, vn, colours, whole, Tones and sky. The nt_bear_ ramps and everything from far() on are this design's own.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'great-bear-trout'
FRAMES, SPEED = 48, 200
META = {"title": "Great Bear Lake", "category": "nature",
        "description": "Low sun on Great Bear Lake in the Northwest Territories: two anglers in a small aluminium boat, and a giant lake trout gliding beneath them over pale stones in very clear water. #greatbearlake #northwestterritories #pixelart"}
TEXT = ('#101C54', '#680C34')          # the series' dark pair: a clock in deep indigo, a date in tundra crimson

# The series' ramps used here, copied from the opener (virginia_falls_nahanni.py): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # low gold sun: cold blue (0-1), lilac grey (2-3), apricot rose (4-5), gold (6-8), pale gold (9-10)
    'nt_low_sun': pk.make_ramp(['#6494D2', '#A0AED6', '#E8BCA8', '#FFC878', '#FFDE8C', '#FFF3C4']),
    # vast clear lake: deep blue (0-1), blue (2-3), clear turquoise (4-5), thin water over pale stones (6-8), sun (9-10)
    'nt_clear': pk.make_ramp(['#0C2E68', '#175C98', '#2E94BC', '#78C2C6', '#C4DECC', '#FFF6DA']),
    # raised steel pipes: indigo (0-1), slate (2-3), steel (4-5), silver (6-7), shine (8-10)
    'nt_pipe': pk.make_ramp(['#1E2654', '#465480', '#8090AE', '#B6C0CC', '#E4E2DC', '#FFF8E4']),
    # roofs, iron, boots, dark glass: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'nt_iron': pk.make_ramp(['#080A28', '#1C2446', '#3A466A', '#6E7E9A', '#B0BAC8', '#F2EEE0']),
    # lake trout: deep green (0-1), olive slate (2-3), grey green (4-5), spotted gold (6-7), silver belly (8-10)
    'nt_trout': pk.make_ramp(['#12303E', '#345048', '#667A5C', '#A2A878', '#DAD6B0', '#FFF8E4']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nt_skin': pk.make_ramp(['#341A30', '#6C3C36', '#A66A48', '#D69A6C', '#F4C69C', '#FFEAD4']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'nt_hair': pk.make_ramp(['#0A0A22', '#241A30', '#4C303A', '#805644', '#B88860', '#EAC496']),
    # grey hair: slate (0-2), grey (3-5), silver (6-8), white (9-10)
    'nt_grey_hair': pk.make_ramp(['#3A405E', '#666E88', '#969EB0', '#C4C8D2', '#E6E8E8', '#FFFEF6']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'nt_red_cloth': pk.make_ramp(['#3A1242', '#8C1E42', '#D63A3C', '#F86C50', '#FFAA86', '#FFE4CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'nt_blue_cloth': pk.make_ramp(['#121A4C', '#244480', '#4476B4', '#7CA8D8', '#BCD6EC', '#F8F8F0']),
    # yellow cloth and rubber: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nt_yellow_cloth': pk.make_ramp(['#4C2C50', '#9C5E3C', '#E0A034', '#FED04E', '#FFEA98', '#FFFCE0']),
    # green cloth, green canoe: ink green (0-1), deep green (2-3), green (4-5), leaf green (6-7), sunlit (8-10)
    'nt_green_cloth': pk.make_ramp(['#0C2840', '#145046', '#288450', '#64B45C', '#B6DC80', '#F6FAC8']),
    # violet cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'nt_violet_cloth': pk.make_ramp(['#221856', '#4C3286', '#8058B4', '#B492D8', '#E2CAEE', '#FFF6FA']),
    # ---- this design's own
    # long low hills across the lake: blue (0-2), haze blue (3-5), lilac (6-7), peach haze (8-10)
    'nt_bear_hill': pk.make_ramp(['#2C4A8C', '#4C72B0', '#7C9ACC', '#AEB6D6', '#E2C6C8', '#FCE2C0']),
    # the lake's surface in low sun: deep blue (0-1), blue (2-3), pale blue (4-5), lilac (6), apricot gold (7-8), pale gold (9-10)
    'nt_bear_lake': pk.make_ramp(['#1A4684', '#2E6CAA', '#6298C8', '#B4B4CC', '#FFC484', '#FFEEB4']),
    # pale stones seen through a few metres of water: deep blue (0-1), blue green (2-3), sea grey (4-5), pale stone (6-8), sunlit (9-10)
    'nt_bear_stone': pk.make_ramp(['#103A6C', '#26688E', '#5A98A4', '#9CC2B2', '#D6DEBE', '#FFF6D2']),
    # the same for ochre stones: blue plum (0-1), slate (2-3), dun (4-5), sand (6-8), sunlit (9-10)
    'nt_bear_ochre': pk.make_ramp(['#1C3864', '#486884', '#86948C', '#C0B690', '#EAD6A2', '#FFF2C8']),
})
FINE = ('nt_low_sun',)          # ramps laid in quarter steps; the others in half steps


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


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def sky(T, stops, glow=None, ramp='nt_low_sun'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))

# ---- the light above the water

def far(T, P):
    """Sky, low sun, two ranks of long low hills and the open lake up to the waterline."""
    top, wl = P['horizon'], P['wl']
    sky(T, P['sky'], P['glow'], 'nt_low_sun')
    T.step = np.where(YY < top, np.round(4 * np.maximum(T.step - P['deeper'] * np.clip((np.hypot(XX - 6.5, 1.3 * (YY - P['sun'][1] - 2.5)) - 44) / 15, 0, 1), 0)) / 4, T.step)          # the sky away from the sun is deeper
    for y, a, b, step in P['bars']:
        for c in range(a, b + 1):
            T.dot(c, y, 'nt_low_sun', step - 0.75 * (c in (a, b)))
    x, y = P['sun']
    for j, (a, b) in enumerate(((1, 4), (0, 5), (0, 5), (0, 5), (0, 5), (1, 4))):
        for c in range(a, b + 1):
            T.dot(x + c, y + j, 'nt_low_sun', 10)
    for crest, step, seed in P['hills']:
        line = np.floor(np.interp(XX, [q[0] for q in crest], [q[1] for q in crest]) + top + 0.5)
        T.put((YY >= line) & (YY < top), 'nt_bear_hill', whole(step + 1.6 * np.clip(1 - np.abs(XX - x - 2) / 16, 0, 1) + 0.5 * (vn(XX / 2.2, YY, 2.0, seed) > 0.62), 2))
    q = YY - top
    T.put((q >= 0) & (YY < wl), 'nt_bear_lake', whole(np.interp(q, [0, 2, wl - top], [3.8, 2.8, 2.0]) - np.interp(q, [0, 2, 3], [1.4, 0.4, 0]) * np.clip((XX - 44) / 10, 0, 1) + 0.5 * (XX < 57) * (vn(XX / 6.0, YY, 1.0, 4) > 0.66), 2))


def path(T, P, p):
    """The sun's path: level pieces laid by hand, (rows below the horizon, first and last column, step), each slowly brighter and dimmer once a loop."""
    for j, a, b, step in PATH:
        for c in range(a, b + 1):
            T.dot(c, P['horizon'] + j, 'nt_bear_lake', whole(step + 0.5 * math.sin(2 * math.pi * (p / BEATS + 0.23 * j)), 2))

PATH = ((0, 2, 11, 9.0), (1, 0, 4, 8.2), (1, 6, 13, 8.8), (2, 7, 11, 8.2), (2, 14, 16, 7.0))


# ---- below the waterline

FOCAL = 56.0          # pixels: one metre at a distance of 56 m is one pixel


def deep(T, P):
    """The water from the waterline down, blue at eye level where one looks far through it, thinner and greener toward the stones."""
    d = YY - P['wl']
    T.put(d >= 0, 'nt_clear', whole(np.interp(d, *zip(*P['water'])) + 0.5 * (vn(XX / 7.0, YY / 1.6, 1.0, 6) > 0.7), 2))


def bed_at(P):
    """The distance in metres of the bed seen at each pixel, the bed lying `deep` metres under the eye."""
    return FOCAL * P['deep'] / np.clip(YY + 0.5 - P['wl'], 0.5, None)


def stones(T, P):
    """The bed. Far off, stones on a jittered lattice laid out in metres, which lose contrast and colour to the water until only blue is left; near us P['near'], laid by hand, far ones first: (column, foot row, half width, height, tone, ochre or not). Returns how strongly the bed shows at each pixel."""
    d = YY + 0.5 - P['wl']
    T.put(d > P['bed'] + 4, 'nt_bear_stone', whole(np.interp(d, [P['bed'] + 4, P['bed'] + 12], [4.0, 2.0]), 2))
    k, away = 0, P['deep'] * 3.5
    while away > 4.3:
        pitch, px = 0.50 + 0.035 * away, FOCAL / away
        x = -34.0 / px - pitch * float(_hash(float(k), 1.0, 3))
        while x < 34.0 / px + 1:
            k += 1
            h = [float(_hash(float(k), float(i), P['seed'])) for i in range(6)]
            half = pitch * (0.36 + 0.34 * h[2] ** 2) * px
            stone(T, 31.5 + (x + 0.3 * (h[0] - 0.5)) * px, P['wl'] + P['deep'] * FOCAL / (away + 0.5 * pitch * (h[1] - 0.5)), half, half * (0.5 + 0.3 * h[3]), 4.8 + 1.4 * h[4], h[5] > 0.7, math.exp(-max(away - 4.6, 0) / 2.6), k)
            x += pitch * (0.85 + 0.5 * h[2])
        away -= pitch * 0.72
    for k, (x, foot, half, tall, tone, ochre) in enumerate(P['near']):
        stone(T, x, foot, half, tall, tone, ochre, 1.0, 40 + k)
    return np.clip((d - P['bed']) / 6.0, 0, 1)


def stone(T, x, foot, half, tall, tone, ochre, clear, seed):
    """One stone: a broad lit top that tips toward the sun on the left, a middle face, a shaded one on the right and at the foot, a dark gap round it. clear: 1 near us, falling to 0 as the water hides it."""
    u, v = (XX - x) / half, (YY + 0.5 - (foot - 0.5 * tall)) / (0.56 * tall)
    rough = 0.20 * (vn(XX, YY, max(1.8, half / 2.0), seed) - 0.5) * (clear > 0.5)
    lean = 0.08 * (seed % 5 - 2)
    body = np.abs(u + 0.3 * lean * v) ** 2.6 + np.abs(v + lean * u) ** 2.4 + rough
    on = body < 1
    on &= on.sum(1, keepdims=True) > 3          # no one-pixel horn on top of a stone
    haze = np.interp(YY, [foot - 6, foot + 1], [4.2, 3.9])
    T.put((np.abs(u) ** 2.6 + np.abs(v - 0.30) ** 2.4 < 1.15) & (YY > foot - 0.6 * tall), 'nt_bear_stone' if clear > 0.3 else 'nt_clear', whole(haze + (1.4 - haze) * clear, 2))
    edge = v + 0.40 * u + rough + lean
    s = np.select([edge < -0.16, edge < 0.50], [tone - 0.1, tone - 1.9], tone - 3.1)
    s = np.where((u > 0.60) & (edge > -0.5), tone - 3.0, s)
    T.put(on, ('nt_bear_ochre' if ochre else 'nt_bear_stone') if clear > 0.3 else 'nt_clear', whole(haze + (s - haze) * clear, 2))


def bands(P, p, on_bed):
    """Sunlight bent by the surface: soft level bands that wander across the stones, closer together far off, and roll one place toward us in a loop. Steps to add."""
    z = np.clip(bed_at(P), 3, 18)
    run = 1.5 * np.log(z) * 2.2 + 0.85 * (vn(XX / 9.0, YY / 5.0, 1.0, 11) - 0.5) * 2 + 0.25 * np.sin(XX / 5.5 + YY / 3.0)
    w = np.cos(2 * math.pi * (run + p / BEATS))
    w2 = np.cos(2 * math.pi * (0.7 * run + 0.5 * vn(XX / 7.0, YY / 4.0, 1.0, 23) + XX / 60.0 + p / BEATS))
    return P['light'] * (0.9 * np.clip(w, 0, 1) ** 2 + 0.6 * np.clip(w2, 0, 1) ** 2) * on_bed


# ---- the trout

TROUT = {          # five poses by hand, the head at the right; the first number: rows its top lies above the level pose's
    'glide': (0, [
        '............dd..........',
        'd..........dddd.........',
        'dd...d..dddddddddddd....',
        '.ddddddddddsddddddsddd..',
        '..dddmsmmsmmmsmmmtmmemm.',
        '.dd..mmmmmmmmmmmmmmmmjjj',
        'dd.....bbbbbbbbbbbbbbbb.',
        'd....fw...ffw..fffw.....',
        '...............fw.......']),
    'away': (0, [
        'd...........dd..........',
        'dd...d.....dddd.........',
        '.dddddd.dddddddddddd....',
        '..dddddddddsddddddsddd..',
        '.dd.mmsmmsmmmsmmmtmmemm.',
        'dd...mmmmmmmmmmmmmmmmjjj',
        'd....fbbbbbbbbbbbbbbbbb.',
        '.....w....ffw..fffw.....',
        '...............fw.......']),
    'far': (1, [
        '.d......................',
        '.dd..d......dd..........',
        '.ddddd.....dddd.........',
        '..dddddddddddddddddd....',
        '.ddddddddddsddddddsddd..',
        '.d..mmsmmsmmmsmmmtmmemm.',
        '.....mmmmmmmmmmmmmmmmjjj',
        '.....fbbbbbbbbbbbbbbbbb.',
        '.....w....ffw..fffw.....',
        '...............fw.......']),
    'toward': (0, [
        '............dd..........',
        '...........dddd.........',
        'd....d.ddddddddddddd....',
        'dd...ddddddsddddddsddd..',
        '.ddddmsmmsmmmsmmmtmmemm.',
        '..ddmmmmmmmmmmmmmmmmmjjj',
        '.dd..bbbbbbbbbbbbbbbbbb.',
        'dd...fw...ffw..fffw.....',
        'd..............fw.......']),
    'near': (0, [
        '............dd..........',
        '...........dddd.........',
        '.......ddddddddddddd....',
        '.....ddddddsddddddsddd..',
        '.d..ddsmmsmmmsmmmtmmemm.',
        '.ddddmmmmmmmmmmmmmmmmjjj',
        '..ddmmbbbbbbbbbbbbbbbbb.',
        '.dd..bb...ffw..fffw.....',
        '.d...fw........fw.......']),
}
BEAT = ('away', 'far', 'far', 'far', 'away', 'glide', 'glide', 'glide', 'toward', 'near', 'near', 'near', 'toward', 'glide', 'glide', 'glide')
SKIN = dict(d=('nt_trout', 1.4), m=('nt_trout', 3.8), s=('nt_trout', 8.0), t=('nt_trout', 6.6), b=('nt_trout', 8.4), j=('nt_trout', 2.0), f=('nt_trout', 2.4), w=('nt_trout', 9.8), e=('nt_iron', 0.2))
LAP = 96          # columns a loop, 3 a pose


def trout_at(p):
    """The column of its tail at pose p: 3 px a pose, wholly out of view for five poses."""
    return (START + 3 * p + 32) % LAP - 32

START = 17


def trout(T, P, p):
    up, rows = TROUT[BEAT[p % len(BEAT)]]
    if -20 <= trout_at(p) <= 60:          # under four columns in view is a scrap, not a fish
        T.sprite(rows, trout_at(p), P['trout'] - up + len(rows) - 1, SKIN)


def shade(P, p):
    """The trout's shadow on the stones, thrown to the right of it and toward us by the low sun: steps to take away."""
    x, y = trout_at(p) + 12 + 6, P['shadow']
    d = np.hypot((XX - x) / 12.5, (YY - y - 0.25 * np.sin((XX - x) / 3.0)) / 2.4)
    return 2.6 * np.clip(1.5 - d * 1.2, 0, 1)


# ---- the boat and its crew

SHEER = ((0, 5), (27, 6), (36, 7), (43, 8))          # rows of hull above the waterline, by column from the transom
KEEL = ((0, 3), (33, 2), (37, 1), (40, 0), (42, -1), (43, -2), (44, -3), (45, -4), (46, -5), (47, -6))          # rows below it


def boat(T, P, up):
    """An open aluminium boat side on, its bow to the right, `up` rows above its lowest: pale rail, one pressed ridge, a green band, a shaded chine, and below the waterline its drowned part in the water's colours."""
    wl = P['wl']
    for c in range(LONG):
        hi = [h for at, h in SHEER if at <= c][-1]
        lo = [h for at, h in KEEL if at <= c][-1]
        for r in range(-hi, lo + 1):
            y = wl + r - up
            s = 8.8 if r == -hi else 4.4 if r == -hi + 1 else 5.2 if r < -1 else 4.4
            s -= 1.0 * (c > 41 and r > -hi) + 0.6 * (r == lo)
            T.dot(P['boat'] + c, y, 'nt_pipe', s)
        if c < 42:
            T.dot(P['boat'] + c, wl - 3 - up, 'nt_green_cloth', 4.2)
    for rows, dx, ink in (MOTOR,):
        T.sprite(rows, P['boat'] + dx, wl + 5 - up, ink)

LONG = 48
MOTOR = (['.hhh.', 'hhhhc', 'hhhhc', 'kkkkc', '..lcc', '..l..', '..l..', '..l..', '..l..', '..l..', 'q.ll.', 'qlll.', 'q.l..'], -5,
         dict(h=('nt_iron', 3.4), k=('nt_iron', 1.6), l=('nt_iron', 4.4), c=('nt_iron', 2.4), q=('nt_pipe', 7.4)))


def drowned(T, P, up):
    """Whatever of the boat lies below the waterline takes the water's colours: the hull pale green under the surface and dark at the keel, the outboard's leg deep blue."""
    d = YY - P['wl']
    for name in ('nt_pipe', 'nt_iron', 'nt_green_cloth'):
        on = (d > 0) & (T.name == T.index(name))
        T.put(on, 'nt_clear', np.where(XX < P['boat'], 0.8 + 0.8 * (T.step > 4) + 5.0 * (T.step > 7), np.select([d + up < 2, d + up < 3], [5.6, 4.2], 2.0)))


# the one at the stern: grey hair, yellow life jacket over a violet fleece; the one at the bow: green knitted hat, orange life jacket over a navy jumper
STERN = {
    'sit': [
        '..hhh....',
        '..hss....',
        '..hss....',
        '..cs.....',
        '.vvvv....',
        'cvvVc....',
        'cvvVcc...',
        'cvvV.cs..'],
    'lean': [
        '.........',
        '...hhh...',
        '...hhs...',
        '...hhss..',
        '..vvvs...',
        '.vvvvcc..',
        'cvvvVcc..',
        'cvvV.....'],
}
ARM = ['cc...', '.cc..', '..cc.', '...ss', '....s']          # the pointing arm, over the rail and down the hull's side
BOW = {
    'ahead': [
        '.hhh.....',
        '.kss.....',
        '.kss.....',
        '.cs......',
        'vvvVcccs.',
        'vvvVccc..',
        'vvvV.....',
        'vvVV.....'],
    'turn': [
        '.hhh.....',
        '.ssk.....',
        '.ssk.....',
        '..sc.....',
        'vvvVcccs.',
        'vvvVccc..',
        'vvvV.....',
        'vvVV.....'],
}
STERN_INK = dict(h=('nt_grey_hair', 6.4), s=('nt_skin', 7.6), v=('nt_yellow_cloth', 6.2), V=('nt_yellow_cloth', 4.2), c=('nt_violet_cloth', 3.4))
BOW_INK = dict(h=('nt_green_cloth', 4.4), k=('nt_hair', 1.0), s=('nt_skin', 4.4), v=('nt_red_cloth', 6.0), V=('nt_red_cloth', 4.2), c=('nt_blue_cloth', 1.8))


def leaning(p):
    return p < 7 or p >= 24


def crew(T, P, p, up):
    wl, x = P['wl'], P['boat']
    T.sprite(STERN['lean' if leaning(p) else 'sit'], x + 11, wl - 5 - up, STERN_INK)
    T.sprite(BOW['turn' if p < 10 or p >= 27 else 'ahead'], x + 30, wl - 5 - up, BOW_INK)


ROD = ((37, 9), (38, 9), (39, 10), (40, 10), (41, 11), (42, 11), (43, 11), (44, 12), (45, 12), (46, 12), (47, 12), (48, 12), (49, 12), (50, 12), (51, 11), (52, 11), (53, 10))
THREAD = 54


def tackle(T, P, up):
    """The bent rod, its thin line and the small spoon hanging well above the trout's way. The line stops a row short of the bright waterline on both sides and goes on a column further along, as the water bends it."""
    wl, x = P['wl'], P['boat']
    for c, r in ROD:
        T.dot(x + c, wl - r - up, 'nt_iron', 1.2 if c < 46 else 2.2)
    for r in range(wl - 9 - up, wl - 1):
        T.dot(x + THREAD, r, 'nt_bear_hill', 5.2)
    for r in range(wl + 2, wl + P['line']):
        T.dot(x + THREAD + 1, r, 'nt_clear', 5.6)
    T.dot(x + THREAD + 1, wl + P['line'], 'nt_red_cloth', 5.6)
    T.dot(x + THREAD + 1, wl + P['line'] + 1, 'nt_red_cloth', 7.4)


def lift_at(p):
    """The boat rides a pixel higher while the trout is away."""
    return 1 if 15 <= p < 21 else 0


PLAN = {
    True: dict(wl=27, horizon=20, deep=2.6, deeper=0.5, bars=((2, 40, 51, 2.75), (3, 34, 47, 3.5), (6, 20, 27, 4.25), (7, 17, 32, 5.0), (8, 47, 60, 4.0), (9, 52, 63, 4.75)), bed=18, light=1.0, seed=5, boat=6, trout=36, shadow=59, line=6,
               sky=[(0, 0.25), (6, 1.0), (12, 2.75), (20, 6.0)], sun=(4, 6), glow=(6.5, 9, 14, 2.2, 0.6),
               water=((0, 2.6), (4, 2.8), (10, 3.6), (18, 4.0), (40, 4.0)),
               hills=((((0, -5), (14, -6.4), (30, -8), (44, -6.6), (64, -5)), 3.2, 3), (((0, -2), (12, -3), (26, -4), (40, -5.6), (54, -5), (64, -6.4)), 1.2, 7)),
               near=((5, 53, 4.5, 4, 5.0, 0), (15, 52, 3.5, 3, 5.6, 1), (24, 53, 5, 3.6, 4.8, 0), (35, 52, 4, 3.4, 5.8, 0), (45, 53, 5.5, 4.4, 5.2, 1), (57, 52, 4, 3.2, 5.2, 0), (64, 53, 3, 3, 5.6, 1),
                     (0, 58, 6, 5, 5.6, 1), (43.5, 59, 3, 3, 4.6, 1), (18.5, 60, 3, 3, 4.8, 0), (12, 58, 6.6, 5.6, 5.2, 0), (25, 59, 5, 5, 6.0, 1), (37, 58, 6.5, 4.8, 5.0, 0), (50, 59, 6.6, 6, 5.8, 0), (62, 58, 4.6, 5, 4.8, 1),
                     (5, 65, 7.6, 6.6, 4.8, 0), (19, 66, 7.6, 6.4, 5.8, 0), (32, 66, 5.4, 5.6, 5.0, 1), (45, 67, 8, 8, 5.2, 0), (59, 66, 7, 7, 5.8, 0))),
    False: dict(wl=41, horizon=34, deep=1.7, deeper=1.25, bars=(), bed=14, light=1.0, seed=5, boat=6, trout=46, shadow=62, line=3,
                sky=[(0, 0.25), (4, 1.0), (16, 1.0), (25, 1.0), (29, 1.75), (34, 4.0)], sun=(4, 22), glow=(6.5, 25.5, 12, 3.2, 0.55),
                water=((0, 2.4), (3, 2.7), (8, 3.5), (12, 3.6), (40, 3.6)),
                hills=((((0, -5), (14, -5.4), (30, -6), (44, -5.6), (64, -5)), 3.2, 3), (((0, -2), (12, -3), (26, -3.6), (40, -4.6), (54, -4.4), (64, -5.4)), 1.2, 7)),
                near=((8, 58, 3.2, 2.6, 4.4, 0), (29, 57, 3.6, 2.4, 4.6, 1), (49, 58.4, 4, 3, 4.2, 0), (61, 57, 3, 2.2, 4.6, 0), (19, 59.4, 4.4, 3.2, 4.4, 0), (38, 60, 3.4, 3, 5.0, 1),
                      (1, 62, 5.6, 5, 5.0, 1), (12, 62.4, 3.2, 3, 4.8, 0), (55, 63, 6.6, 5.6, 4.8, 0), (28, 64, 6.6, 5.4, 4.6, 0), (45, 63, 3, 2.6, 4.8, 1), (18, 65.6, 4.4, 4, 5.0, 1),
                      (7, 69, 7.4, 6, 4.4, 0), (39, 69, 7.6, 6.8, 4.8, 0), (24, 69.4, 4, 3.4, 4.6, 0), (51, 68, 3.6, 3.4, 4.6, 0), (61, 69.6, 5, 4.6, 5.0, 1))),
}
_STILL = {}


def still(P):
    T = Tones()
    far(T, P)
    deep(T, P)
    on_bed = stones(T, P)
    return T, on_bed


def scene(art, p=0, parts=('path', 'trout', 'boat', 'crew')):
    """One pose as a picture."""
    up = lift_at(p)
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(P)
    S, on_bed = _STILL[art]
    T = Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    T.step = np.where(on_bed > 0, np.clip(T.step + whole(bands(P, p, on_bed), 2) - ('trout' in parts) * whole(shade(P, p), 2), 0.5, 9.5), T.step)
    if 'path' in parts:
        path(T, P, p)
    if 'boat' in parts:
        if 'crew' in parts:
            crew(T, P, p, up)
        boat(T, P, up)
        drowned(T, P, up)
        if 'crew' in parts:
            tackle(T, P, up)
            if leaning(p):
                T.sprite(ARM, P['boat'] + 17, P['wl'] - 2 - up, STERN_INK)
    T.put(YY == P['wl'], 'nt_clear', 8.6 + 0.7 * (vn(XX / 5.0, YY, 1.0, 2) > 0.5))          # the waterline: one level bright row across the whole width
    if 'trout' in parts:
        trout(T, P, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_FILM = {}


def film(art):
    if art not in _FILM:
        pose = [np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)]
        _FILM[art] = [pose[beat(k)] for k in range(FRAMES)]
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'trout')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('nt_low_sun', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
