"""skagit-tulips: Skagit Tulips, the opener of the Washington series.

The picture. Just after rain in the Skagit Valley. Long beds of tulips, red, yellow and purple, run away from us and draw
together on one red barn with a gambrel roof of wet metal. Near us whole tulips stand clear, a cup on a stem between
leaves like blades; behind them the cups shrink until each bed is one clean band of colour. A muddy path with silver
puddles leads to the barn door. Dark firs stand behind the barn, valley mist lies behind the firs, and over the mist
rise the snowy Cascades, rose and cream on the sun's side and blue in the shade. The bank of slate-violet rain cloud has
parted on a rinsed blue sky that turns silver-gold low down.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Seven snow geese, white with black wing tips, three near and four
small and far, lift off the green field at the left almost together. The near ones wheel low over the rows, the far ones
along the foot of the firs; then they settle where they stood and rest. A soft patch of sun slides across the tulips
once. Frame 0: the whole flock is in the air, the far four with open wings over the grass and the firs; the loop ends
just after they lift off again.

The face. The same scene, lower and a little smaller: the peaks keep below the date, the cloud keeps to the corners, and
nothing at x 10-54 above row 28 moves. The art version comes closer, with a higher range and the cloud right across.

For the rest of the series.

Text: TEXT, a deep rain-blue clock and a plum-red date, dark on a pale sky. Mist, silver water, snow and cloud are all pale,
so every place in the series can put one of them behind the clock; light text would need a dark sky, which the library
has in plenty, and would turn mist to grey. Keep every pixel behind the text at TEXT_MIN_LUMA or lighter in relative
luminance; SAFE gives the lowest step of each ramp that does (checked in __main__). A dusk or a forest needs a pale
patch there: afterglow, mist or a gap of sky.

Ramps: listed with their uses below, shadow (0) to full light (10). Light comes from low on the left (SUN).

Helpers: Tones (a painting kept as ramp and step, so that light can be laid on later), Tones.sprite (a hand-drawn
sprite of letters), sky, cloud (billows in the corners), billows (a whole bank, lit from the side), range_ (a snowy
range from a skyline and hand-placed spurs), mist, firs, hills, stroke, curve, vn, ease, whole, colours, ramp, arr,
beat, patch (the sliding sun), and flock, marks and geese (birds that keep 2 px apart).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'skagit-tulips'
FRAMES, SPEED = 48, 200
META = {"title": "Skagit Tulips", "category": "nature",
        "description": "Bands of red, yellow and purple tulips run to a red barn in the Skagit Valley, under the snowy "
                       "Cascades, as snow geese lift off and wheel over the rows. #washington #tulips #pixelart"}
# the series' pair: a deep rain-blue clock and a plum-red date, for pale rinsed skies and mist
TEXT = ('#0A2440', '#520832')
# the lowest relative luminance behind the text for 4.5:1 (the date is the lighter of the two), and the lowest step of
# each ramp that stays over it
TEXT_MIN_LUMA = 0.275
SAFE = {'wa_sky': 2.3, 'wa_cloud': 3.6, 'wa_mist': 3.1, 'wa_fir': 8.2, 'wa_snow': 2.7, 'wa_grass': 5.5, 'wa_water': 4.7,
        'wa_soil': 7.6, 'wa_tulip_red': 6.8, 'wa_tulip_yellow': 2.5, 'wa_tulip_purple': 7.0, 'wa_wood': 5.9, 'wa_barn': 7.9,
        'wa_skin': 6.0}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # the rinsed sky (safe behind text from step 2.3): dusk blue (0-1), rain-washed blue (2-4), pale silver-blue (5-6), silver-gold light (7-10)
    'wa_sky': pk.make_ramp(['#39508E', '#5580BE', '#82B0DC', '#B2D2EA', '#DCE8E6', '#FAEDC6', '#FFE39C']),
    # rain cloud (safe from 3.6): slate-violet underside (0-3), lilac (4-6), cream where the light gets in (8-10)
    'wa_cloud': pk.make_ramp(['#3A3868', '#5C5C94', '#8486BA', '#AEB0D8', '#D6D2E6', '#F8EADC', '#FFF8E8']),
    # mist and far hills (safe from 3.1): blue-green hills (0-3), pale blue mist (4-7), silver to warm white (8-10)
    'wa_mist': pk.make_ramp(['#2E5674', '#4E7E98', '#7FAABE', '#AFCFDA', '#DAE8E8', '#FBF3E0']),
    # fir, cedar, hemlock, salal (safe from 8.2, so keep trees off the text): blue-black to a wet mossy green
    'wa_fir': pk.make_ramp(['#0A1E34', '#0F3442', '#174E4C', '#2C7052', '#5E9A58', '#B4CC74']),
    # a snow peak (safe from 2.7): slate rock (0-2), blue shade (3-5), rose (6-7), cream sun (8-10)
    'wa_snow': pk.make_ramp(['#39487C', '#5A70AC', '#88A2D4', '#B8CAEA', '#EEDCE6', '#FFEADB', '#FFFCF2']),
    # wet grass, leaves, moss, new wheat: blue-green shade to yellow-green light (safe from 5.5)
    'wa_grass': pk.make_ramp(['#0E3440', '#17563F', '#2C8046', '#62AE48', '#A8D45E', '#E8F29C']),
    # silver water (safe from 4.7): deep channel (0-2), sea green-blue (3-5), silver (6-8), bright shine (9-10)
    'wa_water': pk.make_ramp(['#12304E', '#1F5874', '#4488A0', '#84B8C8', '#C4DEE4', '#FAF6E2']),
    # wet soil, mud, bark in shade, wet rock: plum-black to damp tan (safe from 7.6)
    'wa_soil': pk.make_ramp(['#1E1630', '#36243E', '#573A4A', '#82605E', '#B59480', '#E4CBAA']),
    # tulips, boats, coats, buoys: crimson shade (0-2), clear red (4-6), pink light (8-10); safe from 6.8
    'wa_tulip_red': pk.make_ramp(['#52103A', '#981638', '#D8202E', '#F6403A', '#FF7A64', '#FFC2AE']),
    # amber shade (0-2), clear yellow (5-7), cream (9-10); safe from 2.5
    'wa_tulip_yellow': pk.make_ramp(['#7A4420', '#B8741C', '#ECA81C', '#FFD02C', '#FFE668', '#FFF8BE']),
    # plum shade (0-2), violet (4-6), pale lilac (8-10); safe from 7.0
    'wa_tulip_purple': pk.make_ramp(['#2C1456', '#4C2086', '#7634B4', '#A258D4', '#CE92EC', '#F2D2FA']),
    # weathered wood: piles, docks, drift logs, fences, silver-grey when dry (safe from 5.9)
    'wa_wood': pk.make_ramp(['#221C34', '#44384C', '#6E5F6A', '#9C8F90', '#C8BDB2', '#F0E6D2']),
    # barn red: painted boards, darker and browner than the tulips (safe from 7.9)
    'wa_barn': pk.make_ramp(['#32102A', '#5E1A2C', '#8E2A30', '#B84238', '#DE7450', '#FFC094']),
    # skin for small figures: one step a person (2-4 deep, 5-6 brown, 7-8 tan, 9 fair), a step less in shade (safe from 6.0)
    'wa_skin': pk.make_ramp(['#3A1E2C', '#6A3A34', '#96583E', '#C2825A', '#E8B088', '#FFDCBC']),
})


# ---- helpers the series shares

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
SUN = (-0.86, -0.50)                  # toward the sun: on the left, through the parting cloud
LIGHT_BELOW = False


def curve(pts, x):
    """A smooth line through (x, row) points (a cosine ease between them)."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a breeze, a lamp, a cloud's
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

    def sprite(self, rows, x0, foot, legend, lean=0, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. lean: the top
        rows shift that many pixels, the middle rows half as many."""
        for j, row in enumerate(rows):
            up = 1 - (j + 0.5) / len(rows)
            dx = int(math.copysign(math.floor(abs(lean) * min(1.0, 1.7 * up) + 0.35), lean)) if lean else 0
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i + dx, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 2))[on]


def stroke(t, pts, name, step, wide=1.0, edge=None):
    """A tapering limb, trunk or post: pts (x, y, width); lit on the sun's side by `edge` steps."""
    for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
        n = int(3 * max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            u = i / n
            x, y, w = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, (w0 + (w1 - w0) * u) * wide
            k = max(1, int(round(w)))
            a = int(round(x - (k - 1) / 2))
            for j in range(k):
                lit = edge if edge and j == 0 else 0
                t.dot(a + j, y, name, step + lit - (0.8 if k > 2 and j == k - 1 else 0))


def sky(stops, low):
    """The rinsed sky: stops of (row, step of wa_sky), and silver-gold light low on the left at row `low`."""
    im = np.zeros((N, N, 3))
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    s = s + 1.5 * np.exp(-((XX - 4) / 30) ** 2 - ((YY - low) / 7.0) ** 2)
    im[:] = colours('wa_sky', whole(s, 3))
    return im


def cloud(im, puffs, seed=0, low=0.0, high=9.0):
    """A bank of rain cloud: puffs (x, y, radius, brighter by), back to front, flattened rounds that overlap into one
    mass: slate-violet underneath, lilac in the middle, a cream rim on the side the light comes from. low and high: the
    steps it may use (5 and up behind text)."""
    for i, (cx, cy, r, more) in enumerate(puffs):
        ux, uy = (XX - cx) / r, (YY - cy) / (0.62 * r)
        d = np.hypot(ux, uy) + 0.22 * (vn(XX, YY, 2.6, seed + i) - 0.5)
        toward = ux * SUN[0] + uy * 0.8 * (-1 if LIGHT_BELOW else 1) * SUN[1]
        s = 3.0 + more + 2.6 * toward * d + 2.2 * ease((d - 0.72) / 0.2) * (toward > 0.45)
        on = d < 1
        im[on] = colours('wa_cloud', whole(np.clip(s, low, high)))[on]


def billows(im, puffs, seed=0, low=2.0, high=9.0):
    """A bank of rain cloud lit from the side: puffs (x, y, radius across, radius down) melt into one soft form, which is
    shaded as a whole: pale crowns and shoulders toward the sun, slate-violet bellies, and a level, slightly ragged base
    a little under the middle of each puff."""
    fine = 4
    y, x = (np.mgrid[0:N * fine, 0:N * fine] + 0.5) / fine - 0.5
    total, base = np.zeros_like(x), np.zeros_like(x)
    for cx, cy, rx, ry in puffs:
        bump = 1 - ((x - cx) / rx) ** 2 - (np.minimum(0, y - cy) / ry) ** 2 - (np.maximum(0, y - cy) / (0.5 * ry)) ** 2
        w = np.exp(10 * np.clip(bump, -3, 1))
        total, base = total + w, base + w * (cy + 0.5 * ry)
    high_, base = np.log(total) / 10 + 0.20 * (vn(x, y, 2.8, seed) - 0.5), base / total
    dy, dx = np.gradient(np.log(total) / 10 * 6.0, 1 / fine)
    slope = np.sqrt(1 + dx ** 2 + dy ** 2)
    light = (-dx * -0.62 + -dy * -0.78) / slope
    tone = 3.3 + 5.6 * light - 1.8 * ease((y - base + 4.5) / 4)
    part = lambda a: a.reshape(N, fine, N, fine).mean((1, 3))
    on = part((high_ > 0).astype(float)) > 0.5
    im[on] = colours('wa_cloud', whole(np.clip(part(tone), low, high)))[on]


def range_(im, line, spurs, foot, seed=0, rock=0.5, warm=1.0, rough=0.8):
    """A snowy range. line: its skyline; spurs: ridges that fan down from the summits, each a list of (x, row), lesser
    ones starting part-way down. Snow left of a ridge is in the sun (rose to cream), right of it in blue shade; rock
    shows more toward row `foot`, where the mountain goes into the mist."""
    top = np.round(curve(line, XX) - rough * (vn(XX, 0 * XX, 2.1, seed) - 0.5) * 2)
    on = (YY >= top) & (YY <= foot)
    best, side = np.full((N, N), 99.0), np.zeros((N, N))
    for i, pts in enumerate(spurs):
        ys = [p[1] for p in pts]
        sx = np.interp(YY, ys, [p[0] for p in pts]) + 1.1 * (vn(YY, 0 * YY + i, 2.7, seed + 5 + i) - 0.5) * 2
        d = XX - np.round(sx)
        near = np.abs(d) + np.where(YY < ys[0], 40, 0) + np.where(YY > ys[-1] + 1, 40, 0)
        take = near < best
        best, side = np.where(take, near, best), np.where(take, d, side)
    deep = np.clip((YY - top) / np.maximum(1, foot - top), 0, 1)
    lit = side <= 0
    s = np.where(lit, 9.0 - 0.22 * best * warm, 4.6 + 0.16 * best) - 0.8 * deep
    s = s + 0.9 * (vn(XX + YY, 1.4 * YY, 2.6, seed + 21) - 0.5)
    stone = vn(1.3 * XX + 0.8 * YY, 0.9 * YY, 2.2, seed + 33) < rock * (deep - 0.12) * np.where(lit, 0.9, 1.15)
    s = np.where(stone, np.where(lit, 3.6, 2.0), s)
    im[on] = colours('wa_snow', whole(np.clip(s, 0, 9.6)))[on]
    return on


def mist(im, row, deep, strength=0.9, step=7.4, seed=0, on=None):
    """A low band of valley mist lying at `row`, `deep` rows to each side, with slow swells in its upper edge."""
    r = row + 1.6 * (vn(XX, 0 * XX, 11, seed) - 0.5)
    a = strength * ease(1 - np.abs(YY - r) / deep)
    a = np.round(a * 5) / 5
    if on is not None:
        a = np.where(on, a, 0)
    im[:] = im * (1 - a[..., None]) + colours('wa_mist', step + 0.08 * (24 - XX) / 8)* a[..., None]


def firs(im, trees, foot, base=2.4, seed=3, lit=1.6, name='wa_fir'):
    """Dark firs, back to front: trees (x, top row, half width at the foot). Narrow, drooping, boughs on unlike rows left
    and right, the sun's side a little lighter."""
    for i, (x, top, half) in enumerate(trees):
        h = max(1, foot - top)
        for y in range(int(top), int(foot) + 1):
            u = (y - top) / h
            for sd in (-1, 1):
                tier = ((y - top + (2 if sd > 0 else 0)) % 4) / 3.0
                w = half * u ** 0.85 * (0.62 + 0.5 * tier) + 0.15
                for k in range(0 if sd < 0 else 1, int(round(w)) + 1):
                    px = x + sd * k
                    if 0 <= px < N and 0 <= y < N:
                        s = base + (lit if sd < 0 and k >= w - 1 and u > 0.12 else 0) - 0.7 * (sd > 0 and k > 0)
                        s += 0.7 * (float(_hash(px, y, seed + i)) - 0.5)
                        im[y, px] = colours(name, np.array(whole(max(0, s))))
    return im


# the geese: size, pose each lifts off at, place in the flock (columns, rows), wing beat offset, where it stands (x, foot row)
FACE_FLOCK = [('near', 27, -20, -2, 2, 3, 44),
              ('near', 25.5, -7, -3, 2, 11, 43),
              ('near', 25.5, 23, 0, 2, 18, 43),
              ('far', 24.5, -9, -5, 0, 7, 38),
              ('far', 24, 0, -5, 2, 21, 38),
              ('far', 23.5, 9, -5, 3, 26, 38),
              ('far', 24, -16, -7, 2, 31, 38)]
ART_FLOCK = [('near', 24, -19, -2, 3, 3, 40),
             ('near', 25, -8, -4, 2, 10, 38),
             ('near', 25.5, 21, -1, 2, 17, 38),
             ('far', 24.5, -14, -4, 0, 6, 33),
             ('far', 24, -4, -3, 2, 19, 32),
             ('far', 29, 7, -6, 1, 24, 33),
             ('far', 27, 2, -2, 0, 29, 33)]


# ---- the picture's plan, for the art version and the face

R, Y, V = 'wa_tulip_red', 'wa_tulip_yellow', 'wa_tulip_purple'
PLAN = {
    False: dict(
        sky=[(0, 2.4), (10, 3.3), (19, 4.8), (27, 6.8), (33, 8.2)], low=27,
        clouds=[(53, -1, 8, 0), (60, 1, 9, .4), (63, 7, 7, .6), (12, -2, 8, -.2), (4, 0, 8, .4), (-1, 5, 6, .6)],
        line=[(0, 22), (4, 19.5), (9, 23), (15, 27), (21, 25.6), (28, 29), (35, 26.4), (42, 29.5), (50, 27), (57, 24.5), (64, 27)],
        spurs=[[(4, 19), (5, 25), (3, 33)], [(5, 23), (10, 29), (12, 35)], [(0, 24), (-3, 33)], [(21, 25), (20, 30), (22, 35)],
               [(14, 27), (14, 35)], [(22, 28), (27, 35)], [(35, 26), (36, 30), (34, 35)], [(37, 29), (42, 35)],
               [(57, 24), (56, 29), (58, 35)], [(50, 27), (49, 35)], [(58, 28), (63, 35)]],
        foot=37, hor=38, vx=40, f=46, wood=40,
        barn=(38, 39), far=[(0, 4.4), (20, 6.6), (31, 17), (64, 17)],
        firs=[(34, 30, 2), (37, 27, 3), (41, 26, 3), (45, 27, 3), (49, 25, 3), (53, 27, 3), (57, 24, 3), (61, 20, 4), (64, 23, 3), (31, 32, 2)],
        near=[(V, 'L', -2, 52), (R, 'L', 6, 54), (Y, 'M', 23, 55), (Y, 'L', 15, 54), (V, 'M', 41, 56), (V, 'L', 47, 54), (R, 'L', 56, 52)],
        path=[(34.0, 48.3), (36.1, 48.9), (35.2, 49.5), (31.6, 50.0), (26.3, 50.2), (20.7, 50.1), (16.2, 49.8),
              (14.2, 49.2), (15.1, 48.6), (18.7, 48.1), (24.0, 47.9), (29.6, 48.0), (34.0, 48.3)],
        farpath=[(17.4, 41.4), (20.3, 41.1), (23.4, 41.2), (25.8, 41.6), (27.0, 42.2), (26.5, 42.9), (24.6, 43.4),
                 (21.8, 43.6), (18.7, 43.5), (16.2, 43.1), (15.1, 42.5), (15.5, 41.9), (17.4, 41.4)],
        flock=FACE_FLOCK),
    True: dict(
        sky=[(0, 2.6), (8, 3.8), (16, 5.6), (22, 7.4), (28, 8.6)], low=20,
        clouds=[(-1, 5, 8, 4.6), (8, 4.4, 6.4, 5), (17, 4, 6, 2.6), (27, 6, 6, 2.4), (35, 6, 6, 4.4), (43, 6, 6.6, 6.2),
                (51, 7.4, 7, 3.4), (59, 7.4, 7, 6.4), (66, 8, 6, 5)],
        line=[(0, 17), (6, 14.5), (14, 9), (18, 12.5), (25, 17), (31, 15), (38, 19), (46, 16.5), (53, 13), (58, 15), (64, 18)],
        spurs=[[(14, 8), (15, 15), (12, 28)], [(15, 12), (21, 19), (24, 29)], [(9, 13), (4, 20), (1, 29)],
               [(31, 15), (30, 21), (32, 29)], [(33, 18), (39, 29)], [(25, 18), (26, 29)], [(53, 12), (52, 19), (54, 29)],
               [(54, 16), (60, 22), (63, 29)], [(46, 17), (45, 29)]],
        foot=32, hor=33, vx=36, f=52, wood=35,
        barn=(33, 35), far=[(0, 4.4), (18, 6.6), (28, 17), (64, 17)],
        firs=[(29, 23, 2), (33, 19, 3), (37, 18, 3), (41, 19, 3), (46, 17, 3), (50, 19, 3), (54, 18, 3), (58, 16, 3), (62, 11, 4), (26, 26, 2)],
        near=[(V, 'X', -4, 48), (R, 'L', 4, 53), (Y, 'L', 20, 54), (Y, 'X', 11, 50), (V, 'L', 37, 55), (V, 'X', 44, 50), (R, 'X', 55, 48)],
        path=[(34.7, 46.2), (33.6, 46.8), (29.9, 47.2), (24.5, 47.4), (18.9, 47.3), (14.6, 46.9), (12.8, 46.3),
              (13.8, 45.7), (17.5, 45.3), (22.9, 45.1), (28.5, 45.2), (32.8, 45.6), (34.7, 46.2)],
        farpath=[(24.3, 35.2), (26.4, 35.7), (27.1, 36.3), (26.1, 36.9), (23.9, 37.3), (20.8, 37.5), (17.9, 37.3),
                 (15.8, 36.8), (15.1, 36.2), (16.0, 35.6), (18.3, 35.2), (21.3, 35.0), (24.3, 35.2)],
        flock=ART_FLOCK),
}

# the field's beds, left to right: (near edge, far edge, flower) in camera heights from the vanishing line
BEDS = [(-9.6, -8.6, Y), (-8.3, -7.3, R), (-7.0, -6.0, V), (-5.7, -4.75, Y), (-4.45, -3.5, R), (-3.25, -2.3, V), (-2.1, -1.3, R),
        (-1.1, -0.36, Y), (0.06, 0.66, V), (0.9, 1.65, R), (1.9, 2.7, Y), (3.0, 3.9, V), (4.2, 5.2, R), (5.5, 6.6, Y)]
WALK = (-0.36, 0.06)                  # the path to the barn, where the puddles lie
# the puddles on it: (nearest, farthest distance, middle, half width), all in camera heights
PUDDLES = [(1.42, 2.1, -0.17, 0.19), (2.45, 3.9, -0.13, 0.16), (4.9, 9.0, -0.16, 0.17)]
BED_H = 0.30                          # how high the flowers stand, in camera heights


# ---- the field

def field(P):
    """The tulip field seen from low down: one ray per sample against long beds, each a block of leaves with flowers on
    top, and wet soil with puddles between them. Gives the painting and, per pixel, its distance."""
    T = Tones()
    S = 5
    votes, dist = {}, np.full((N, N), 99.0)
    far = np.interp(XX, [p[0] for p in P['far']], [p[1] for p in P['far']])
    for j in range(S):
        for i in range(S):
            X, Yp = XX + (i + .5) / S - .5, YY + (j + .5) / S - .5
            dy = (Yp - P['hor']) / P['f']
            dx = (X - P['vx']) / P['f']
            down = dy > 0.004
            dy = np.where(down, dy, 0.004)
            zt, zg = (1 - BED_H) / dy, 1 / dy
            xt, xg = dx * zt, dx * zg
            pool = vn(xg * 3, zg, 0.9, 77) > 0.66
            for z0, z1, mx, half in PUDDLES:
                u = (np.log(zg) - math.log(z0)) / math.log(z1 / z0) * 2 - 1
                pool |= np.hypot(u, (xg - mx - 0.05 * np.sin(2.6 * u + z0)) / half) < 1
            what = np.where(zg < far * 1.3, np.where(pool, 'pool', 'soil'), 'grass').astype(object)
            what = np.where(down, what, 'none')
            for a, b, c in BEDS:
                top = (xt >= a) & (xt <= b) & (zt < far) & down
                hit = np.where(dx > 0, (xt < a) & (xg >= a), (xt > b) & (xg <= b)) & down
                safe = np.where(np.abs(dx) > 1e-6, dx, 1e-6)
                ze = np.where(dx > 0, a, b) / safe
                hit &= ze < far
                what = np.where(top, c, what)
                what = np.where(hit, np.where(1 - dy * ze > BED_H * 0.6, c + '+', 'leaf'), what)
            if i == S // 2 and j == S // 2:
                dist = np.where(down, zt, 99)
            for w in set(what.ravel().tolist()) - {'none'}:
                votes[w] = votes.get(w, 0) + (what == w)
    names = sorted(votes)
    stack = np.stack([votes[w] for w in names])
    win = np.argmax(stack, 0)
    some = stack.max(0) > 4
    tops = {}
    for n_, w in enumerate(names):
        on = some & (win == n_)
        if w == 'soil':
            T.put(on, 'wa_soil', whole(2.2 + 1.8 * (vn(XX, 2 * YY, 2.4, 41) - 0.4)))
        elif w == 'pool':
            T.put(on, 'wa_water', whole(9.2 - 0.11 * (YY - P['hor']) + 1.2 * (vn(XX, 3 * YY, 5, 50) - 0.5)))
        elif w == 'grass':
            T.put(on, 'wa_grass', whole(5.2 + 1.6 * (vn(XX, 3 * YY, 4, 42) - 0.5)))
        elif w == 'leaf':
            T.put(on, 'wa_grass', whole(2.0 + 2.6 * (_hash(XX, YY // 2, 43) - 0.35)))
        elif w.endswith('+'):
            T.put(on, w[:-1], whole(3.8 + 1.4 * (_hash(XX, YY, 44) - 0.5)))
            T.put(on & (dist < LEAFY + 0.5), 'wa_grass', whole(2.4 + 1.2 * _hash(XX, YY // 2, 43)))
        else:
            T.put(on, w, whole(5.7 + 1.2 * (_hash(XX, YY, 44) - 0.5)))
            tops[w] = tops.get(w, np.zeros((N, N), bool)) | on
    cups(T, tops, dist)
    return T


# a tulip's cup at five sizes, lit from the left: 1 dark to 7 bright
CUP = {1: ['6', '3'],
       2: ['64', '52'],
       3: ['6.4', '754', '.3.'],
       4: ['6..4', '6754', '6543', '.42.'],
       5: ['6.7.4', '67543', '66543', '65432', '.432.']}


LEAFY = 1.55                          # nearer than this the beds show leaves, and whole tulips stand in them


def cups(T, tops, dist):
    """Single tulips over the near part of each bed, in staggered ranks, smaller and closer with distance until they
    melt into the clean colour of the far rows."""
    for c, on in tops.items():
        near = on & (dist < 3.4)
        T.put(near, c, whole(4.4 + 0.8 * _hash(XX, YY, 45)))
        T.put(near & (dist < 2.3), c, whole(3.0 + 1.0 * _hash(XX, YY, 45)))
        T.put(near & (dist < LEAFY), 'wa_grass', whole(1.8 + 1.7 * ease((vn(XX, 0.35 * YY, 1.3, 47) - 0.35) / 0.4)))
    y, rank = 0.0, 0
    ends = [int(np.where((dist < 3.4).any(1))[0].min()), N + 3]
    y = float(ends[0])
    while y < ends[1]:
        d = float(dist[min(63, int(y)), 32])
        if d < LEAFY:
            break
        size = 5 if d < 1.42 else 4 if d < 1.75 else 3 if d < 2.3 else 2
        rows = CUP[size]
        for x in range(-2 + (rank % 2) * ((size + 1) // 2), N + 2, size + (size > 2)):
            jig = int(_hash(x, rank, 48) * 1.99) if size > 2 else 0
            cx, cy = x + size // 2, int(y) - len(rows) // 2 + jig
            for c, on in tops.items():
                if 0 <= cx < N and on[min(63, max(0, cy)), cx]:
                    more = whole(1.4 * (float(_hash(x, rank, 49)) - 0.5), 2)
                    legend = {str(k): (c, (1.0 + k if size > 2 else 4.0 + 0.4 * k) + more) for k in range(1, 8)}
                    T.sprite(rows, x, int(y) + jig, legend)
        y += {5: 3.6, 4: 2.8, 3: 2.2, 2: 1.6}[size]
        rank += 1


# ---- near us: whole tulips, a cup on a stem with leaves like blades

TULIP = {
    'X': ['..5..6...',
          '.56.66.4.',
          '.5667654.',
          '.5667654.',
          '.5667543.',
          '.5666543.',
          '..565432.',
          '...4432..',
          '....g....',
          '....g...h',
          '.h..g..hk',
          '.hk.g.hk.',
          '.hkkg.hk.',
          '..hkghk..',
          '..hkghk..',
          '...hgk...',
          '...hgk...',
          '...hgk...'],
    'L': ['.5.6.4.',
          '.56654.',
          '.56754.',
          '.56643.',
          '.55432.',
          '..432..',
          '...g..h',
          'h..g.hk',
          'hk.g.hk',
          '.hkghk.',
          '.hkghk.',
          '..hgk..',
          '..hgk..',
          '..hgk..'],
    'M': ['5.6.4',
          '56754',
          '56643',
          '.532.',
          '..g..',
          'h.g.h',
          'hkghk',
          '.hgk.',
          '.hgk.',
          '.hgk.'],
}


# ---- the barn: gambrel roof of wet metal, plain boards, one door slid half open

BARN = {
    True: ['......TRRRRRRRRRRRRR.....',
           '....TTrTTRRRRRRRRRRRR....',
           '..TTrrrrrTTRRRRRRRRRRRR..',
           '..TrrrrrrrTUUUUUUUUUUUU..',
           '.TrrrDDDrrrTUUUUUUUUUUUU.',
           '.TrrrDDDrrrTUUUUUUUUUUUU.',
           'TrrrrrrrrrrrTUUUUUUUUUUUU',
           '.rrrrrrrrrrrvvvvvvvvvvvv.',
           '.rrrrrrrrrrrssssssssssss.',
           '.rrDDDdddrrrssssssssssss.',
           '.rrDDDdddrrrssssssssssss.',
           '.rrDDDdddrrrssssssssssss.',
           '.rrDDDdddrrrssssssssssss.',
           '.rrDDDdddrrrssssssssssss.'],
    False: ['....TRRRRRRRRR...',
            '..TTrTTRRRRRRRR..',
            '.TrrrrrTUUUUUUUU.',
            '.TrrDDrTUUUUUUUU.',
            'TrrrrrrrTUUUUUUUU',
            '.rrrrrrrvvvvvvvv.',
            '.rrrrrrrssssssss.',
            '.rDDddrrssssssss.',
            '.rDDddrrssssssss.',
            '.rDDddrrssssssss.',
            '.rDDddrrssssssss.'],
}


def barn(T, art, x0, foot):
    rows = BARN[art]
    B = {'T': ('wa_snow', 8.6), 'r': ('wa_barn', 6.0), 'R': ('wa_snow', 5.6), 'U': ('wa_snow', 3.6), 'v': ('wa_barn', 1.4),
         's': ('wa_barn', 3.4), 'D': ('wa_barn', 0.0), 'd': ('wa_barn', 4.2)}
    T.sprite(rows, x0, foot, B)
    for j, row in enumerate(rows):                       # boards: every third one a step darker
        for i, ch in enumerate(row):
            y, x = foot - len(rows) + 1 + j, x0 + i
            if ch in 'rs' and i % 3 == 2:
                T.step[y, x] -= 0.7
            if ch in 'RU' and i % 4 == 1:
                T.step[y, x] += 0.6


# ---- the snow geese

GOOSE = {'w': '#FFFDF6', 'W': '#B9C6E4', 'k': '#141A34', 'o': '#F08A5A', 'l': '#D8795C'}
# each flying pose: a slim body on a slight diagonal, the neck stretched out, the near wing (white) and the far one (lilac)
BIRDS = {
    'near': [['kk....kk.',
              '.kw...kW.',
              '..ww.WW..',
              '..wwwW.wo',
              '..wwwww..',
              'Wwwww....'],
             ['...kk....',
              '....kW...',
              '....WW.wo',
              '..wwwww..',
              'Wwwwww...',
              '..www....',
              '.kw......',
              'kk.......'],
             ['.......wo',
              '...wwwww.',
              'Wwwwwww..',
              '..wwwwWk.',
              '..www..k.',
              '.kw......',
              'kk.......'],
             ['..kk.....',
              '...kWW...',
              '....WW.wo',
              '..wwwww..',
              'Wwwwww...',
              '.www.....',
              'kkw......']],
    'far': [['k...k.',
             '.w.W.o',
             '.wwww.',
             'Ww....'],
            ['..k...',
             '..Wwwo',
             'Wwww..',
             '.w....',
             'k.....'],
            ['...wwo',
             'Wwww..',
             '.ww.k.',
             '.k....'],
            ['.k....',
             '..Wwwo',
             'Wwww..',
             '.w....',
             'k.....']],
}
STAND = {'near': ['...wo',
                  '...w.',
                  '.www.',
                  'kwww.',
                  '..l..'],
         'far': ['.wo',
                 'kww',
                 '.l.']}
# the first and the last moment of a flight: upright, wings raised, narrow enough to rise between its neighbours
SPRING = {'near': ['k..k.',
                   'kw.k.',
                   '.wWwo',
                   '.www.',
                   '.www.',
                   'W.l..'],
          'far': ['k.k',
                  '.wo',
                  'ww.',
                  '.l.']}
AIR = {'near': 17, 'far': 21}         # poses a goose is in the air
_PATHS = {}


def path(pts, u):
    """The wheel over the rows, u 0..1: a closed smooth curve through pts."""
    key = tuple(pts)
    if key not in _PATHS:
        q = np.array(pts, float)
        d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
        t = np.linspace(0, d[-1], 401)
        _PATHS[key] = list(zip(curve(list(zip(d, q[:, 0])), t).tolist(), curve(list(zip(d, q[:, 1])), t).tolist()))
    return _PATHS[key][int(round(400 * min(1, max(0, u))))]


def flock(P, p):
    """Each goose at pose p: (sprite rows, middle x, middle row, facing right, flying). P['flock'] lists the geese:
    (size, pose it lifts off at, its place in the flock (columns, rows), wing beat offset, x and foot row where it stands).
    The near geese share one path and the far ones another, so that birds in the air keep their distance."""
    out = []
    for size, off, ox, oy, wing, sx, sy in P['flock']:
        pts = P['path' if size == 'near' else 'farpath']
        u = ((p - off) % BEATS) / AIR[size]
        stand = STAND[size]
        hx, hy = sx, sy - len(stand) // 2
        if u >= 1 or u <= 0:
            out.append((stand, hx, hy, (sx + sy) % 2 == 0, False))
            continue
        pose = int(p + wing) % 4
        if min(u, 1 - u) * AIR[size] <= 1.01:
            out.append((SPRING[size], hx, sy + 1 - (len(SPRING[size]) + 1) // 2 - (size == 'far'), (sx + sy) % 2 == 0, True))
            continue
        x, y = path(pts, u)
        x1, x2 = path(pts, u - 0.04)[0], path(pts, u + 0.04)[0]
        air = min(1, min(u, 1 - u) / 0.22)
        air = air * air * (3 - 2 * air)
        x, y = x + ox, y + oy
        out.append((BIRDS[size][pose], x * air + hx * (1 - air), y * air + hy * (1 - air), x2 >= x1, True))
    return out


def pixels(rows, x, y, right):
    """A sprite's pixels {(x, y): letter} with its middle at (x, y)."""
    w, x0, y0 = len(rows[0]), int(round(x)), int(round(y)) - len(rows) // 2
    return {(x0 + (i if right else w - 1 - i) - w // 2, y0 + j): ch
            for j, row in enumerate(rows) for i, ch in enumerate(row) if ch != '.'}


def marks(P, p, clear=None):
    """The pixels of each goose at pose p, one {(x, y): letter} a bird. With clear(x, y), the cost of flying over a pixel, a
    bird in the air gives way by the fewest pixels that leave 2 px of air between all of them."""
    birds = flock(P, p)
    out = [pixels(*b[:4]) for b in birds]
    if clear is None:
        return out
    moves = [(math.hypot(dx, 1.3 * dy), dx, dy) for dx in range(-9, 10) for dy in range(-8, 9)]
    air = [k for k, b in enumerate(birds) if b[4] and b[0] not in SPRING.values()]
    taken = {(x + i, y + j) for k, m in enumerate(out) if k not in air for x, y in m for i in range(-2, 3) for j in range(-2, 3)}
    for k in air:
        best = None
        for far, dx, dy in sorted(moves):
            if best and far >= best[0]:
                break
            m = {(x + dx, y + dy): ch for (x, y), ch in out[k].items()}
            cost = far + sum(99 if q in taken else clear(*q) for q in m)
            if not best or cost < best[0]:
                best = cost, m
        if best[0] >= 99:
            raise ValueError(f'pose {p}: no room for goose {k}')
        out[k] = best[1]
        taken |= {(x + i, y + j) for x, y in out[k] for i in range(-2, 3) for j in range(-2, 3)}
    return out


def geese(im, P, p, clear=None):
    for mark in marks(P, p, clear):
        for (x, y), ch in mark.items():
            if 0 <= x < N and 0 <= y < N:
                im[y, x] = arr(GOOSE[ch])


# ---- the patch of sun

def patch(p):
    """Sunlight through the parting cloud, 0..1 per pixel at pose p: one soft patch that slides across the rows from
    the left once a loop."""
    lap = 112.0
    c = 20 + lap * p / BEATS          # 3.5 px a pose
    d = (XX + 0.5 * (YY - 46) - c + lap / 2) % lap - lap / 2
    return np.where(np.abs(d) < 26, 0.5 + 0.5 * np.cos(np.pi * d / 26), 0.0)


_STILL, _OPEN = {}, {}


def sky_room(art):
    """What it costs a goose to fly over a pixel: 99 (never) off the panel, within 2 px of the barn, over the near tulips
    and, on the face, in the clock's still space; a little over pale mist, where white would be lost."""
    if art not in _OPEN:
        back, T, F = still(art)
        x0, foot = PLAN[art]['barn']
        barn_ = np.zeros((N + 4, N + 4), bool)
        for j, row in enumerate(BARN[art]):
            for i, ch in enumerate(row):
                if ch != '.':
                    y, x = foot - len(BARN[art]) + 1 + j, x0 + i
                    barn_[y:y + 5, x:x + 5] = True
        cup = np.pad(F.step >= 0, 1)
        cup = cup[1:-1, 1:-1] | cup[2:, 1:-1] | cup[1:-1, 2:] | cup[1:-1, :-2]
        pale = (back @ [.299, .587, .114] > 110) & (T.step < 0)
        shut = barn_[2:-2, 2:-2] | cup | (YY < (22 if art else 28))
        _OPEN[art] = np.where(shut, 99.0, 2.5 * pale).tolist()
    room = _OPEN[art]
    return lambda x, y: room[y][x] if 0 <= x < N and 0 <= y < N else 99


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P['sky'], P['low'])
        if art:
            billows(im, P['clouds'], 5)
        else:
            cloud(im, P['clouds'], 5)
        range_(im, P['line'], P['spurs'], P['foot'], 3)
        mist(im, P['wood'] - 7, 5.5, 1.0, 7.8, 2)
        far = [(x, P['wood'] - 7 + int(3.4 * vn(x, 0, 4, 8)) + x % 2, 2) for x in range(0, N, 2)]
        close = [(x, P['firs'][3][1] + (1 if art else -1) + int(3.4 * vn(x, 0, 2.4, 9)), 5) for x in range(P['barn'][0], N, 2)]
        firs(im, far, P['wood'], 2.9, 6, 0.8)
        firs(im, close, P['wood'], 1.8, 12, 0.7)
        firs(im, P['firs'], P['wood'])
        T = field(P)
        barn(T, art, *P['barn'])
        F = Tones()
        for c, size, x, top in P['near']:
            rows = TULIP[size]
            legend = {str(k): (c, 1.6 + k) for k in range(1, 8)}
            legend.update(g=('wa_grass', 6.4), h=('wa_grass', 6.0), k=('wa_grass', 3.4))
            F.sprite(rows, x, top + len(rows) - 1, legend)
        _STILL[art] = im, T, F
    return _STILL[art]


def frame_at(p, art, birds=True):
    P = PLAN[art]
    back, T, F = still(art)
    im = back.copy()
    sun = 2.4 * patch(p) - 0.7
    T.lay(im, sun)
    rim = F.step >= 0
    cup = np.pad(rim & (F.name != F.index('wa_grass')), 1)
    rim = (cup[1:-1, :-2] | cup[1:-1, 2:] | cup[2:, 1:-1] | cup[:-2, 1:-1]) & ~rim
    im[rim] = colours('wa_grass', 1.0 + 0 * XX)[rim]
    F.lay(im, 0.6 * sun)
    if birds:
        geese(im, P, p, sky_room(art))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'tulips')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp(name, i / 10))) for t in TEXT
               for name, low in SAFE.items() for i in range(round(low * 10), 101)) >= 4.5
    skies = {'rinsed': [(y, ramp('wa_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False]['sky'], PLAN[False]['low'])[0:28, 32]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
