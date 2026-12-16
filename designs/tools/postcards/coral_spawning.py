"""Coral Spawning: a reef at night a few days after the full moon, pink bundles rising from the corals like upside-down snow, an octopus crossing the sand, a diver's dim red lamp. For the Below the Surface series.

The place: the Great Barrier Reef, on the third to fifth night after a late spring full moon. Four corals stand round a lane of pale sand: a big brain coral with winding ridges, a violet branching staghorn, a table coral in two tiers and a green boulder dotted with polyps. Each polyp of the boulder holds a pink bundle of eggs and sperm, lets it go and swells a new one. The octopus is the white-striped or night octopus, pink to red, which hunts over reef and sand in the dark.

Bent facts: a real bundle is about 1 mm across, and here the near ones are drawn some hundred times too large; a real polyp gives one bundle a year, not one a loop; a few nights after full the moon rises late in the evening, after most corals have spawned, and here it already stands high.

Scale, measured on the drawing. The near reef and the octopus: about 15 px to the metre, so its 13 px from arm tip to arm tip are 0.9 m. The diver: 12 px from mask to fin tip, about 2.3 m, so 5 px to the metre and three times as far away.

The story, one a loop: a wave of release runs across the reef from left to right and is over the sand in frame 0; the octopus ripples out from the brain coral, stops to look up, and goes back; the diver hangs level, finning slowly, while the red lamp swings over the sand.

The motion: every stream lets one bundle go a loop from one place along one path, so each bundle takes the place of the one before it and the loop closes by itself. Near bundles climb 16 px a loop, middle ones 12, far ones 8. Streams are taken from a fixed list of numbers, and one that would touch another in any frame is left out. Each third of them moves on its own frame of three.

The face: plain water for the clock and date. Streams end below row 30 in the middle and climb all the way up the left side; the moon stands in the right corner.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'coral-spawning'
FRAMES, SPEED = 48, 200
META = {"title": "Coral Spawning", "category": "nature",
        "description": "A few nights after the full moon, a coral reef sends up clouds of pink bundles like upside-down snow, while an octopus crosses the sand and a diver watches by a dim red lamp. #coral #ocean #pixelart"}
# the series' light pair, for deep and dark water: a clock in ice white and a date in living-light cyan
TEXT_LIGHT = ('#F2FCFF', '#86F2E6')

# The series' ramps used here, unchanged: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'uw_open': pk.make_ramp(['#081450', '#0E3690', '#1C64C8', '#4298EC', '#92CCFA', '#E4F6FF']),
    'uw_teal': pk.make_ramp(['#06203E', '#0A4468', '#107494', '#34A6BC', '#86D4DA', '#E0F8F4']),
    'uw_sand': pk.make_ramp(['#284880', '#5484A8', '#94B4B8', '#D2D2B4', '#F4EACA', '#FFFBE8']),
    'uw_coral_violet': pk.make_ramp(['#1C1A5C', '#48348E', '#7C58C0', '#AC8CE0', '#D8C4F4', '#F8F0FF']),
    'uw_coral_gold': pk.make_ramp(['#34305C', '#74604C', '#B8923C', '#ECC450', '#FFE690', '#FFFBD4']),
    'uw_seagrass': pk.make_ramp(['#0A3858', '#12645E', '#2C9458', '#74C05C', '#C0E284', '#F4FCCC']),
    'uw_silver': pk.make_ramp(['#0E2A66', '#2C5C96', '#6C9CC4', '#B0CEDC', '#E8F2F0', '#FFFFFA']),
    'uw_black': pk.make_ramp(['#040614', '#0C1430', '#1C2A50', '#3C5078', '#7C90AC', '#CCD8E0']),
    'uw_red_lamp': pk.make_ramp(['#0C0A2C', '#3C1038', '#841E40', '#D03C44', '#F88468', '#FFDCB8']),
    'uw_skin': pk.make_ramp(['#241C3C', '#60383C', '#A0664C', '#D4986C', '#F2C49C', '#FFECD8']),
    'uw_suit': pk.make_ramp(['#070A22', '#14204E', '#28407C', '#4C6CA4', '#8CACCC', '#DCE8F0']),
    'uw_fin_yellow': pk.make_ramp(['#4C3C48', '#A47C34', '#F4C42C', '#FFE254', '#FFF2A0', '#FFFDE4']),
})
FINE = ('uw_open', 'uw_teal')   # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)

BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
TURN = 2 * math.pi / BEATS            # one turn a loop, a pose at a time
TICKS = FRAMES // 3                   # 16 moves a loop for what must share the 5% flash limit


def tick(k, slot):
    """The moves made by the frame k by a group that moves on the frame `slot` (0, 1 or 2) of every three: -1 to 15, where -1 is the last move of the loop before."""
    return (k - slot) // 3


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
LEAN = -0.42                          # columns a shaft of moonlight moves for each row down: from the upper right to the lower left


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


# ---- water and light

def water(stops, ramp_wander=0.0, seed=4):
    """The water column as steps of one ramp: stops of (row, step), straight between them. ramp_wander: how many steps the bands wander along their length, so that no depth is a ruled line."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    return s + ramp_wander * (vn(XX, YY * 2.2, 13.0, seed) - 0.5)


def shafts(beams, p=0, lean=LEAN, seed=6):
    """The steps that shafts of sun add to the water at each pixel. beams: hand-laid (column at row 0, half width there, columns wider for each row, strength in steps, last row it reaches, share of a loop it lags). Each is a broad soft band
    that leans with `lean`, strongest near the surface. Once a loop it drifts 1.2 px to the side and back and breathes by a tenth, so no pixel changes by more than a small step at a time."""
    out = np.zeros((N, N))
    for k, (x, half, grow, strong, reach, lag) in enumerate(beams):
        turn = TURN * p - 2 * math.pi * lag
        mid = x + lean * YY + 1.2 * math.sin(turn)
        wide = half + grow * YY
        core = ease((wide + 1.4 - np.abs(XX - mid)) / 2.8)
        grain = 0.82 + 0.36 * (vn((XX - mid) / np.maximum(wide, 1) * 3.0, 0 * XX, 1.0, seed + k) - 0.5)
        out = np.maximum(out, core * grain * strong * (1 + 0.10 * math.sin(turn + 0.9)) * ease(1.25 * (1 - YY / reach)))
    return out


def surface(T, depth=3, p=0, seed=9, ramp='uw_surface', strong=1.0):
    """The surface seen from below along the panel's top: `depth` rows of bright water broken by long level lenses of blue, smaller toward its lower edge, which is ragged. Each lens swells and fades once a loop in its own time."""
    edge = depth - 1 + 1.9 * vn(XX, 0 * XX, 5.0, seed)
    lens = vn(XX / (2.6 - 0.35 * YY).clip(1.2), YY * 1.35, 2.0, seed + 1)
    own = 2 * math.pi * vn(XX, YY * 3, 9.0, seed + 2)
    s = 7.6 - 1.1 * YY + 3.4 * (lens - 0.42) + 0.55 * np.sin(TURN * p + own)
    T.put(YY <= edge, ramp, whole(s * strong, 2))


def glow(x, y, reach=10.0, steps=3.0, flat=1.0):
    """The steps a light at (x, y) adds around it, strongest at its heart and gone at about twice `reach`: for an animal's own light, a lamp's haze, a torch on rock. flat under 1 squashes it."""
    return steps * np.exp(-(np.hypot(XX - x, (YY - y) / flat) / reach) ** 2)


def cone(x, y, angle, half=0.20, reach=34.0, steps=4.0):
    """The steps a lamp's beam adds: a wedge from (x, y) toward `angle` (radians, 0 right, positive down), `half` radians to either side, soft at its edges and fading along its length."""
    d, a = np.hypot(XX - x, YY - y), np.arctan2(YY - y, XX - x)
    off = np.abs((a - angle + math.pi) % (2 * math.pi) - math.pi)
    return steps * ease((half - off) / (half * 0.55)) * np.clip(1 - d / reach, 0, 1) ** 0.7


# ---- the corals

def labyrinth(seed, size=256, wave=5.2, rounds=40):
    """A field of winding ridges `size` across, 1 on a ridge and -1 in a groove: noise sharpened again and again by what lies near it less what lies further off. One ridge to the next: about four times `wave`."""
    y, x = np.mgrid[0:size, 0:size].astype(float)
    a = vn(x, y, 3.0, seed) - 0.5
    away = np.hypot(x - size // 2, y - size // 2)
    near, far = np.exp(-(away / wave) ** 2), np.exp(-(away / (1.7 * wave)) ** 2)
    f = np.fft.fft2(np.fft.ifftshift(near / near.sum() - far / far.sum()))
    for _ in range(rounds):
        a = np.clip(5.0 * np.real(np.fft.ifft2(np.fft.fft2(a) * f)) + 0.6 * a, -1, 1)
    return a


def dome(x, y, a, b, lump=0.0, seed=1, power=2.0):
    """A rounded coral head: (mask, light from -1 to 1 under the moon, up and to the right)."""
    u, v = (XX - x) / a, (YY - y) / b
    ang = np.arctan2(v, u)
    r = (np.abs(u) ** power + np.abs(v) ** power) ** (1 / power) * (1 + lump * (vn(ang * 3 + 9, 0 * XX, 1.0, seed) - 0.5))
    z = np.sqrt(np.clip(1 - r * r, 0, 1))
    return r < 1, np.clip(0.30 * u - 0.80 * v + 0.45 * z, -1, 1)


def brain(T, x, y, a, b, seed=5, pitch=4.0):
    """A big rounded brain coral: olive-gold ridges winding over a dome, darker grooves between them, each pixel the share of ridge it covers. pitch: cells of the field to a pixel at the dome's heart."""
    on, light = dome(x, y, a, b, 0.04, seed)
    field = labyrinth(seed)
    cover = np.zeros((N, N))
    for i in range(4):
        for j in range(4):
            u, v = (XX + (i - 1.5) / 4 - x) / a, (YY + (j - 1.5) / 4 - y) / b
            r = np.clip(np.hypot(u, v), 1e-6, 0.999)
            wide = np.arcsin(r) / r                       # the far side of the dome closes up toward its edge
            cover += field[(128 + v * wide * b * pitch).astype(int) % 256, (128 + u * wide * a * pitch).astype(int) % 256] > -0.1
    ridge = cover / 16
    T.put(on, 'uw_coral_gold', whole(np.clip(0.7 + 1.0 * light + (2.0 + 1.0 * light) * ridge, 0.2, 4.8), 2))


STAG = [  # each branch: (column, row) from its foot up, then its width in pixels at the foot
    ([(8, 0), (7, -6), (5, -12), (5, -18), (3, -24)], 3), ([(5, -12), (1, -16), (0, -20)], 2), ([(7, -6), (2, -8), (-3, -12), (-3, -16)], 2),
    ([(10, 0), (11, -7), (10, -13), (12, -20), (11, -28)], 3), ([(10, -13), (8, -17), (8, -22)], 2), ([(11, -8), (15, -12), (16, -17), (16, -23)], 2),
    ([(12, 0), (16, -5), (20, -9), (21, -15)], 3), ([(16, -12), (19, -15), (20, -20)], 2), ([(5, 0), (0, -4), (-5, -6)], 2)]


def staghorn(T, x, y, size=1.0, ramp='uw_coral_violet'):
    """Branching staghorn: round branches that fork at unlike heights, paler toward each tip, lit on the moon's side."""
    for path, wide in STAG:
        pts = [(x + size * px, y + size * py) for px, py in path]
        total = sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
        gone = 0.0
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            long = math.dist((x0, y0), (x1, y1))
            for i in range(int(long * 3) + 1):
                t = i / (long * 3)
                u = (gone + t * long) / total
                w = 2 if u < 0.86 else 1
                if wide == 3 and u < 0.35:
                    w = 3
                cx, cy = math.floor(x0 + (x1 - x0) * t + 0.5), math.floor(y0 + (y1 - y0) * t + 0.5)
                for j in range(w):
                    T.dot(cx + j, cy, ramp, [1.2, 2.6, 3.4][j + 3 - w] + 2.2 * u ** 2 + (1.4 if u > 0.9 else 0))
            gone += long


def table(T, x, y, half, foot, ramp='uw_teal'):
    """A table coral in two tiers: wide thin flat plates seen a little from above, their tops all short pale twigs, their edges uneven and their undersides dark, on a low foot set off the middle and lost in shade."""
    T.put((np.abs(XX - x - 2 - (YY - foot) * 0.2) < 2.3 + 0.5 * np.clip(YY - foot + 4, 0, 9)) & (YY > y) & (YY <= foot + 2), ramp, 0.7)
    for cx, cy, wide, rows in ((x - 0.50 * half, y + 5, 0.62 * half, 2), (x, y, half, 3)):
        for i in range(math.ceil(cx - wide), math.floor(cx + wide) + 1):
            u = (i - cx) / wide
            rim = cy + (1 if u < -0.35 else 0)               # the plate tips a little to the left
            back = rows - (abs(u) > 0.97) - (abs(u) > 0.88) - (rows > 2 and _hash(float(i), 4.0, 5.0) > 0.6)
            for j in range(back):
                T.dot(i, rim - j, ramp, (3.6 if j == 0 else 4.9) + 0.6 * u + 1.2 * ((i + j * 2) % 3 == 0) - 0.7 * (_hash(float(i), float(j), 3.0) < 0.3))
            if abs(u) < 0.90:
                T.dot(i, rim + 1, ramp, 1.5)
            if -0.35 < u < 0.6:
                T.dot(i, rim + 2, ramp, 0.8)


def polyps(x, y, a, b, gap=4.3, seed=8.0):
    """The places of a boulder's polyps: rows that bend with the dome, crowd toward its edge and never quite line up."""
    out = []
    for j in range(-8, 9):
        for i in range(-8, 9):
            p = (i + 0.5 * (j % 2) + 0.22 * (_hash(float(i), float(j), seed) - 0.5)) * gap / a
            q = (j * 0.95 + 0.50 * (_hash(float(i), float(j), seed + 1) - 0.5) + 0.28 * i) * gap / b
            r = math.hypot(p, q)
            if r < 1.35:
                s = math.sin(r) / max(r, 1e-6)
                out.append((int(round(x + a * s * p)), int(round(y + b * s * q))))
    kept = []
    for u, v in sorted(out, key=lambda s: math.hypot((s[0] - x) / a, (s[1] - y) / b)):
        if all(abs(u - m) > 3 or abs(v - n) > 3 for m, n in kept):
            kept.append((u, v))
    return kept


def boulder(T, x, y, a, b, seed=2, ramp='uw_seagrass'):
    """A boulder coral dotted with polyps, sea green."""
    on, light = dome(x, y, a, b, 0.10, seed)
    T.put(on, ramp, whole(np.clip(1.5 + 2.1 * light + 0.5 * (vn(XX, YY, 2.6, 4) - 0.5), 0.3, 4.0), 2))
    return light


def polyp(T, x, y, full, light, ramp='uw_seagrass'):
    """One polyp: a pale collar over a dark pit and, when it is set, the pink bundle swelling out of it. full: 0 empty, 1 rising, 2 ready."""
    for dx, dy in ((0, -1), (1, -1)):
        T.dot(x + dx, y + dy, ramp, 3.8 + 1.6 * light)
    for dx, dy in ((0, 1), (1, 1), (-1, 0)):
        T.dot(x + dx, y + dy, ramp, 0.5 + 0.6 * light)
    tones = {0: ((0.6, ) * 4, ramp), 1: ((2.2, 2.8, 1.8, 2.2), 'uw_spawn_bundle'), 2: ((6.0, 7.8, 4.4, 5.6), 'uw_spawn_bundle')}[full]
    for (dx, dy), s in zip(((0, 0), (1, 0), (0, 1), (1, 1)), tones[0]):
        T.dot(x + dx, y + dy, tones[1], s)


# ---- the octopus and the diver

OCTOPUS = {
    'reach': ['....MMm.......',
              '...MMmmm......',
              '...MmmmmMM....',
              '...mwmmmkem...',
              '...dmwmmmmm...',
              '.A..dmmmmma...',
              'A.aaammdmmaa..',
              'a..d.aad.a.aa.',
              '.aaa.a..aa..aA',
              '....Aa.A..a...'],
    'gather': ['.....MMm......',
               '....MMmmm.....',
               '....MmmmmMM...',
               '....mwmmmkem..',
               '....dmwmmmmm..',
               '.Aa..dmmmmm...',
               'a..aaammdmmaA.',
               'a..da.aad.a..a',
               '.aa..aa.a.a.a.',
               '....A...aA.a..'],
    'curl': ['....MMm.......',
             '...MMmmm......',
             '...MmmmmMM....',
             '...mwmmmkem...',
             'Aa.dmwmmmmm.A.',
             '..a.dmmmmm...a',
             '..aaammdmmaaa.',
             '.a..da.ad.a...',
             'a.Aa..aa..a.aA',
             '.......A...aa.'],
    'look': ['..MMm.........',
             '.MMmmm.MM.....',
             '.MmmmmmkeM....',
             '.mwmmmmmmm....',
             '.dmwmmmmm.....',
             'A.dmmmmm...A..',
             'a..ammdmma..a.',
             '.aa.a.dam.aaa.',
             '..a.aa.a.a....',
             'Aa...A.aa.aaA.']}
COAT = dict(M=('uw_spawn_octopus', 8.0), m=('uw_spawn_octopus', 5.6), d=('uw_spawn_octopus', 2.6), a=('uw_spawn_octopus', 4.4), A=('uw_spawn_octopus', 6.6), w=('uw_spawn_octopus', 8.8),
            k=('uw_black', 0.5), e=('uw_spawn_octopus', 10.0))
DIVER = {'swim': ['...kkkk......',
                  '.hhtttttl....',
                  '.gTtttTLLLFF.',
                  '..sTTT...L.FF'],
         'kick': ['...kkkk....F.',
                  '.hhtttttlLFF.',
                  '.gTtttTLLl...',
                  '..sTTT...FF..']}
KIT = dict(h=('uw_suit', 0.6), g=('uw_skin', 6.0), k=('uw_silver', 7.0), t=('uw_suit', 2.0), T=('uw_suit', 0.8), l=('uw_suit', 2.0), L=('uw_suit', 0.8), s=('uw_skin', 5.0), F=('uw_fin_yellow', 5.0))

pk.register_ramps({
    # the night octopus: plum shade, russet, warm rose light
    # an egg-and-sperm bundle in moonlight: violet shade, rose, soft pink, pale; and a more orange one
    'uw_spawn_bundle': pk.make_ramp(['#4C3C94', '#9C5CA4', '#E080A8', '#FFA8B4', '#FFD0CC', '#FFF0E4']),
    'uw_spawn_salmon': pk.make_ramp(['#4C3C94', '#A05C94', '#E4847C', '#FFAC88', '#FFD4B0', '#FFF0DC']),
    # the moon through water
    'uw_spawn_moon': pk.make_ramp(['#1C4C9C', '#3C78C4', '#74ACDC', '#B4D6E4', '#E8F0E0', '#FFFCE8']),
    'uw_spawn_octopus': pk.make_ramp(['#2A1238', '#6A2038', '#A83C34', '#D46444', '#F49C70', '#FFD8B0']),
})


# ---- the bundles

def release(x):
    """The move of the loop, 0 to 16, at which the wave of release reaches a column: it runs from left to right once a loop and is over the sand in frame 0."""
    return (x - 34) / 72 * TICKS


def drift(x, y, foot):
    """The column of a bundle that left column x at row foot, at the row y: all lean the same way in one slow current."""
    up = foot - y
    return x + 0.10 * up + 1.6 * math.sin(up / 11.0)


class Stream:
    """One stream: a bundle leaves the same place once a loop and climbs one path, so each is always in the place the one ahead of it had a loop before, and the loop closes by itself."""

    def __init__(self, x, y, late, rate, size, slot, hue, high, barred):
        self.late, self.rate, self.size, self.slot, self.hue = late, rate, size, slot, hue
        self.path = []
        for i in range(high):
            px, py = math.floor(drift(x, y - i, y) + 0.5), y - i
            if py < -2 or barred(px, py, size):
                break
            self.path.append((px, py))

    def clear(self, others):
        """Whether no bundle of this stream ever touches one of the others in any frame."""
        for k in range(FRAMES):
            mine = [q[:2] for q in self.now(k)]
            for s in others:
                gap = 1 + max(self.size, s.size)
                if any(abs(x - u) < gap and abs(y - v) < gap for u, v, *_ in s.now(k) for x, y in mine):
                    return False
        return True

    def now(self, k):
        """Every bundle of the stream in the frame k: (column, row, how far it has faded 0..1, steps since it left)."""
        t = (tick(k, self.slot) - self.late) % TICKS
        for lap in range(8):
            i = math.floor((t + lap * TICKS) * self.rate)
            if i < len(self.path):
                yield (*self.path[i], max(0.0, 1 - (len(self.path) - i) / 6), i)


PLAN = {
    False: dict(water=[(0, 2.3), (14, 1.75), (30, 1.6), (44, 1.9), (63, 2.0)], moon=(60, 8, 4.7), beams=[(62, 3, 0.10, 1.0, 46, 0.0), (74, 3, 0.10, 0.8, 50, 0.4)], sand=45,
                brain=(8, 65, 17.6, 16.4), stag=(0, 51, 0.82), table=(56, 41, 12, 50), boulder=(58, 63, 14, 14), octopus=(26, 50), diver=(29, 33), near=48, mid=50, far=90),
    True: dict(water=[(0, 2.0), (14, 1.5), (30, 1.3), (44, 1.6), (63, 2.0)], moon=(47, 10, 6.6), beams=[(52, 4, 0.12, 1.1, 46, 0.0), (66, 3, 0.10, 0.9, 52, 0.4), (36, 2, 0.08, 0.7, 40, 0.7)], sand=45,
               brain=(9, 62, 18, 17), stag=(1, 48, 1.0), table=(55, 35, 14, 46), boulder=(60, 62, 16, 16), octopus=(26, 50), diver=(28, 30), near=64, mid=80, far=130),
}
#            moves of the loop: how far the octopus has gone and its pose; frame 0 is move 0
WALK = [(0, 'reach'), (1, 'gather'), (3, 'curl'), (4, 'reach'), (6, 'gather'), (6, 'look'), (6, 'look'), (6, 'look'), (5, 'gather'), (3, 'curl'), (2, 'reach'), (0, 'gather'), (-2, 'curl'), (-3, 'reach'), (-3, 'gather'), (-1, 'curl')]


def moonlight(T, P, p):
    """The moon, a few days past full, seen up through the moving surface: a pale disc missing a sliver on its left, broken into level pieces that slide a little."""
    x, y, r = P['moon']
    rows = np.arange(N)
    slide = np.round(0.7 * np.sin(rows * 1.3 + TURN * p))[:, None]
    u, v = XX - x - slide, YY - y
    disc = np.hypot(u, v) < r
    dark = np.hypot(u - 0.42 * r, v * 0.92) > 1.02 * r
    gap = (np.round(v) == 2) & (np.abs(u + 1.5) < r * 0.45) | (np.round(v) == -3) & (np.abs(u - 2) < r * 0.4)
    T.put(disc, 'uw_spawn_moon', whole(np.where(dark, 3.0, np.clip(8.2 - 0.35 * np.hypot(u - 1.5, v + 0.5) - 1.8 * gap, 0, 10)), 2))


def water_at(art, p):
    """The night water with its shafts, the broken surface and the moon."""
    P = PLAN[art]
    sun = shafts(P['beams'], p)
    if not art:          # nothing changes behind the clock and the date
        base = shafts(P['beams'], 0)
        sun = base + (sun - base) * np.clip(np.maximum(np.maximum(9 - XX, XX - 55), YY - 28) / 4.0, 0, 1)
        sun = sun * np.clip((np.abs(XX - 31.5) - 12) / 10, 0.25, 1)
    x, y, r = P['moon']
    far_light = glow(P['diver'][0] + 6, P['diver'][1] + 2, 11.0, 1.8, 0.55)          # moonlit water that sets off the diver's dark suit
    T = Tones()
    T.put(YY < N, 'uw_open', whole(np.clip(water(P['water'], 0.5) + sun + glow(x, y, r * 1.5, 0.9) + far_light, 0, 10), 4))
    surface(T, 2, p if art else 0, ramp='uw_open', strong=0.5)
    moonlight(T, P, p)
    return T


def floor_at(art):
    """Far coral heads as dim shapes, then pale sand with low ripples."""
    P = PLAN[art]
    T = Tones()
    top = P['sand'] - 3.4 * vn(XX, 0 * XX, 7.0, 12) - 3.0 * vn(XX, 0 * XX, 3.4, 13) * (vn(XX, 0 * XX, 16.0, 3) > 0.4)
    T.put(YY >= top, 'uw_open', 1.6)
    T.put((YY >= top) & (YY < top + 1), 'uw_open', 3.4)
    deep = YY - P['sand']
    line = np.sin(np.clip(deep + 1.2, 0, None) ** 0.72 * 3.0 + 1.6 * vn(XX, YY * 2, 9.0, 4) * 2)
    T.put(deep >= 0, 'uw_sand', whole(np.clip(1.6 + 0.03 * deep + 0.5 * (line > 0.75) - 0.5 * (line < -0.8), 0, 10), 2))
    return T


def corals(art):
    """The four near corals, painted once: (tones, the light on the boulder, its polyps)."""
    P = PLAN[art]
    T = Tones()
    table(T, *P['table'])
    staghorn(T, *P['stag'])
    light = boulder(T, *P['boulder'])
    brain(T, *P['brain'])
    own = T.name == T.index('uw_seagrass')
    spots = [(x, y) for x, y in polyps(*P['boulder']) if 0 <= x < N and 0 <= y < N and all(own[min(N - 1, max(0, y + j)), min(N - 1, max(0, x + i))] for i in (-1, 2) for j in (-1, 2))]
    return T, light, spots


def swollen(k, i, x):
    """How full the polyp number i at column x is in the frame k: empty once the wave has passed, then a new bundle swells, then it is ready again."""
    since = (tick(k, i % 3) - round(release(x))) % TICKS
    return 0 if since < 6 else 1 if since < 9 else 2


def streams(art, T, spots):
    """Every stream of the picture, from a fixed list of numbers: near ones leave the corals themselves, far ones the reef behind."""
    P = PLAN[art]
    ox, oy = P['octopus']
    dx, dy = P['diver']

    def barred(near):
        def test(x, y, size):
            if not art and 9 - size < x < 56 and y < 30:
                return True
            if near and dx - 3 < x < dx + 14 and dy - 3 < y < dy + 6:
                return True
            if math.hypot(x - P['moon'][0], y - P['moon'][1]) < P['moon'][2] + 2:
                return True
            return near and ox - 4 < x < ox + 21 and oy - 2 < y < oy + 11
        return test
    rough = lambda i, s: float(_hash(float(i), 1.0, float(s)))  # noqa: E731
    solid = T.step >= 0
    crown = solid & ~np.vstack([np.zeros((6, N), bool), solid[:-6]])          # the upper rim of every coral
    crown &= (T.name != T.index('uw_coral_violet')) | ~np.vstack([np.zeros((2, N), bool), solid[:-2]])     # only the tips of the staghorn
    for x, y in spots:
        crown[y, x:x + 2] = True

    def late_at(x, i, share):          # most leave with the wave, the rest at any time
        return int(round(release(x) + (3.0 * (rough(i, 3) - 0.5) if rough(i, 4) < share else TICKS * rough(i, 3)))) % TICKS

    def climb(x, i, least, power):     # how high a stream goes: most end low; beside the clock they go all the way up
        return 70 if not art and (x < 4 or x > 57) and rough(i, 9) < 0.7 else int(least + 52 * rough(i, 6) ** power)

    def crowds(s):                     # a climbing bundle that would touch one still held by a polyp it did not come from
        for k in range(FRAMES):
            held = [(u, v) for i, (u, v) in enumerate(spots) if swollen(k, i, u) == 2]
            if any(step > 2 and abs(x - u) < 3 and abs(y - v) < 3 for x, y, _, step in s.now(k) for u, v in held):
                return True
        return False
    near, middle, far = [], [], []
    for i in range(6000):
        x, y = int(rough(i, 1) * 64), int(14 + 50 * rough(i, 2))
        if len(near) < P['near'] and crown[y, x] and solid[y, min(63, x + 1)]:
            s = Stream(x, y, late_at(x, i, 0.8), 1, 2, i % 3, 'uw_spawn_salmon' if rough(i, 5) < 0.3 else 'uw_spawn_bundle', climb(x, i, 11, 2.4), barred(True))
            if len(s.path) >= 9 and s.clear(near) and not crowds(s):
                near.append(s)
        elif len(middle) < P['mid'] and crown[y, x]:
            s = Stream(x, y, late_at(x, i, 0.5), 0.75, 1, i % 3, '', climb(x, i, 9, 2.2), barred(True))
            if len(s.path) >= 8 and s.clear(middle + near) and not crowds(s):
                middle.append(s)
        elif len(far) < P['far']:
            x, y = int(rough(i, 11) * 70 - 5), P['sand'] - 1 - int(9 * rough(i, 12))
            s = Stream(x, y, late_at(x, i, 0.5), 0.5, 1, i % 3, '', int(8 + 44 * rough(i, 16) ** 1.6), barred(False))
            if len(s.path) >= 5 and s.clear(far):
                far.append(s)
    return far, middle, near


def scene(art, k=0):
    """One frame as a picture."""
    P, p = PLAN[art], beat(k)
    key = art
    if key not in _STILL:
        C, light, spots = corals(art)
        _STILL[key] = floor_at(art), C, light, spots, streams(art, C, spots)
    floor, C, light, spots, (far, middle, near) = _STILL[key]
    im = np.zeros((N, N, 3))
    water_at(art, p).lay(im)
    floor.lay(im)
    pink = np.array(rgb('#F49CBC'), float)
    for s in far:
        for x, y, fade, _ in s.now(k):
            if 0 <= x < N and 0 <= y < N:
                im[y, x] = im[y, x] + (pink - im[y, x]) * round(0.37 * (1 - 0.6 * fade) * 12) / 12
    # the diver, with a dim red lamp that swings slowly over the sand
    dx, dy = P['diver']
    D = Tones()
    D.sprite(DIVER['kick' if (tick(k, 2) // 2) % 2 else 'swim'], dx, dy, KIT)
    angle = 1.85 + 0.13 * math.sin(TURN * p)
    lamp = cone(dx + 2, dy + 4, angle, 0.34, 24.0, 1.0) * (YY > dy + 3)
    hit = (P['sand'] + 3 - dy - 4) / math.tan(angle) + dx + 2
    pool = np.exp(-(((XX - hit) / 5.0) ** 2 + ((YY - P['sand'] - 2.5) / 2.6) ** 2)) * (YY >= P['sand'])
    red = np.round(np.maximum(lamp * 0.55 * (YY < P['sand']), pool * 0.62) * 8)[..., None] / 8
    im += (np.array([206.0, 66.0, 78.0]) - im) * red
    D.lay(im)
    D = Tones()
    D.dot(dx + 1, dy + 4, 'uw_red_lamp', 8.0)
    D.dot(dx + 2, dy + 4, 'uw_red_lamp', 6.0)
    # the octopus
    far_, pose = WALK[tick(k, 1) % TICKS]
    ox, oy = P['octopus']
    for i, w in enumerate((4.5, 3.5)):
        D.put((np.abs(XX - ox - far_ - 5.5) < w + 1) & (YY == oy + 9 + i) & (YY >= P['sand']), 'uw_sand', 2.0)
    D.sprite(OCTOPUS[pose], ox + far_, oy, COAT)
    D.lay(im)
    C.lay(im)
    D = Tones()
    for i, (x, y) in enumerate(spots):
        polyp(D, x, y, swollen(k, i, x), light[y, x])
    D.lay(im)
    for s in middle:
        for x, y, fade, _ in s.now(k):
            if 0 <= x < N and 0 <= y < N:
                im[y, x] = im[y, x] + (pink - im[y, x]) * round(0.72 * (1 - 0.7 * fade) * 12) / 12
    D = Tones()
    for s in near:
        for x, y, fade, i in s.now(k):
            low = 2.4 * fade
            if i == 0 or fade > 0.7:
                D.dot(x, y, s.hue, 5.4 - low)
                continue
            for (a, b), v in zip(((0, 0), (1, 0), (0, 1), (1, 1)), (6.2, 8.0, 4.2, 5.8)):
                D.dot(x + a, y + b, s.hue, v - low)
    D.lay(im)
    return im


_STILL, _FILM = {}, {}


def film(art):
    if art not in _FILM:
        _FILM[art] = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bundles')


if __name__ == '__main__':
    skies = {'night water': [(y, pk.shade('uw_open', s)) for y, s in PLAN[False]['water'] if y <= 30]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
