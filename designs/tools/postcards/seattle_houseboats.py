"""seattle-houseboats: Floating Homes, in the Washington series.

The picture. Late afternoon on Seattle's Lake Union, just after rain. Four small wooden homes lie side by side, each on
its own raft of logs: a teal one with shingled walls under a round barrel roof, a tall narrow mustard one with a steep
gable, a low barn-red cabin under one long wet roof, and a plum one with a roof that slants a single way. Lamps are lit
behind plain panes, pots of tulips and geraniums stand on the decks, and a sloping gangway joins two of the rafts. Under
every deck there is a dark gap, then the logs, then the water, so it shows at once that the homes float; the silver water
below holds the whole row upside down. Dark firs climb the hill behind, with mist at their feet, and on the left, where
the sky is clearing, a grey-blue heron stands on a piling against the light. The homes are invented: none is a real one.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. A paddler in a red rain jacket glides past in a yellow kayak, whole
and crisp at every step; the ripple spreads behind and rocks the reflections; when the kayak has gone and the water
lies quiet, the heron turns its head to look back and turns it again. The homes never move, only the water does.
Frame 0: the kayak is in front of the homes; the loop ends as it comes back in on the left.

The face. The same homes drawn again, lower, with the tops of the roofs below the date; only the plum one, out beyond
the date, stands tall. Nothing at x 10-54 above row 28 moves. The art version comes closer.

The sky, cloud, mist, fir and water ramps, the text pair and the helpers `Tones`, `sky`, `cloud` and `mist` are
the series' own (skagit_tulips.py). wa_home_* are this design's: teal, mustard and plum paint, wet roofs, lamplight and the
heron. Reflections keep each material's own hue: they are darkened, and only a little water is mixed in.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'seattle-houseboats'
FRAMES, SPEED = 48, 200
META = {"title": "Floating Homes", "category": "creative",
        "description": "A row of painted floating homes on Seattle's Lake Union after the rain, tulips in pots on the "
                       "decks, a kayak gliding past and a heron on a piling. #washington #seattle #pixelart"}
# the series' pair: a deep rain-blue clock and a plum-red date, for pale rinsed skies
TEXT = ('#0A2440', '#520832')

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
    # wet grass, leaves, moss, new wheat: blue-green shade to yellow-green light (safe from 5.5)
    'wa_grass': pk.make_ramp(['#0E3440', '#17563F', '#2C8046', '#62AE48', '#A8D45E', '#E8F29C']),
    # silver water (safe from 4.7): deep channel (0-2), sea green-blue (3-5), silver (6-8), bright shine (9-10)
    'wa_water': pk.make_ramp(['#12304E', '#1F5874', '#4488A0', '#84B8C8', '#C4DEE4', '#FAF6E2']),
    # tulips, boats, coats, buoys: crimson shade (0-2), clear red (4-6), pink light (8-10); safe from 6.8
    'wa_tulip_red': pk.make_ramp(['#52103A', '#981638', '#D8202E', '#F6403A', '#FF7A64', '#FFC2AE']),
    # amber shade (0-2), clear yellow (5-7), cream (9-10); safe from 2.5
    'wa_tulip_yellow': pk.make_ramp(['#7A4420', '#B8741C', '#ECA81C', '#FFD02C', '#FFE668', '#FFF8BE']),
    # weathered wood: piles, docks, drift logs, fences, silver-grey when dry (safe from 5.9)
    'wa_wood': pk.make_ramp(['#221C34', '#44384C', '#6E5F6A', '#9C8F90', '#C8BDB2', '#F0E6D2']),
    # barn red: painted boards, darker and browner than the tulips (safe from 7.9)
    'wa_barn': pk.make_ramp(['#32102A', '#5E1A2C', '#8E2A30', '#B84238', '#DE7450', '#FFC094']),
    # skin for small figures: one step a person (2-4 deep, 5-6 brown, 7-8 tan, 9 fair), a step less in shade (safe from 6.0)
    'wa_skin': pk.make_ramp(['#3A1E2C', '#6A3A34', '#96583E', '#C2825A', '#E8B088', '#FFDCBC']),
    # this design's paint: shingles and boards, wet, shade to late sun
    'wa_home_teal': pk.make_ramp(['#0C2A44', '#12485A', '#1C7078', '#3A9C98', '#7CC8B8', '#D2F0D8']),
    'wa_home_mustard': pk.make_ramp(['#4A2430', '#80482C', '#B87428', '#E4A032', '#F8CC60', '#FFF0B4']),
    'wa_home_plum': pk.make_ramp(['#28123C', '#482056', '#703672', '#9C5692', '#CC8CB8', '#F4D0DC']),
    # wet roofs: slate in shade to the sky's own shine
    'wa_home_roof': pk.make_ramp(['#1C2442', '#36426A', '#5C6C94', '#8C9EBE', '#C2D0E0', '#F8F4EA']),
    # the floats' logs and the mooring post: wet bark to worn wood
    'wa_home_log': pk.make_ramp(['#24182E', '#4A3040', '#785048', '#A87A58', '#D4AC80', '#F2DCB4']),
    # lamplight behind glass: plum, amber, cream
    'wa_home_lamp': pk.make_ramp(['#4A2038', '#94482E', '#DC8430', '#FFBE4C', '#FFE08A', '#FFF6D0']),
    # the heron: slate blue to pale grey
    'wa_home_heron': pk.make_ramp(['#1A2340', '#2E4066', '#4C648C', '#7C94B4', '#B8C8D8', '#F6F4EC']),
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


def mist(im, row, deep, strength=0.9, step=7.4, seed=0, on=None):
    """A low band of valley mist lying at `row`, `deep` rows to each side, with slow swells in its upper edge."""
    r = row + 1.6 * (vn(XX, 0 * XX, 11, seed) - 0.5)
    a = strength * ease(1 - np.abs(YY - r) / deep)
    a = np.round(a * 5) / 5
    if on is not None:
        a = np.where(on, a, 0)
    im[:] = im * (1 - a[..., None]) + colours('wa_mist', step + 0.08 * (24 - XX) / 8)* a[..., None]


def wood(im, trees, foot, name, base, lit, slope=0.5):
    """A rank of firs on a hill, back to front: trees (x, top row, half width at the foot). Each has a 1 px tip, boughs
    that widen in steps on unlike rows left and right, and a lighter edge toward the sun; its body runs down to `foot`."""
    for n, (x, top, half) in enumerate(trees):
        for y in range(int(top), int(foot) + 1):
            d = y - top
            for sd in (-1, 1):
                e = d + (1 if sd > 0 else 0) + n % 2
                w = 0 if e < 3 else max(1, int(round(min(half, slope * d + (0.6 if e % 3 == 2 else -0.4)))))
                for k in range(0 if sd < 0 else 1, w + 1):
                    if 0 <= x + sd * k < N and 0 <= y < N:
                        edge = sd < 0 and k == w and w > 1 and e % 3 == 2
                        more = lit if edge else 0.5 if sd < 0 and k == w else -1.1 if sd > 0 and k > 0 else 0
                        im[y, x + sd * k] = colours(name, np.array(whole(base - 0.6 * (n % 3 == 1) + more)))


# ---- the homes: small parts first

TEAL, MUSTARD, PLUM, RED = 'wa_home_teal', 'wa_home_mustard', 'wa_home_plum', 'wa_barn'
ROOF, LAMP, WOOD, LOG = 'wa_home_roof', 'wa_home_lamp', 'wa_wood', 'wa_home_log'


def box(T, x0, y0, x1, y1, name, step, skin='plain'):
    """A wall, ends included. shingle: short staggered shadows; lap: level boards; board: upright boards."""
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            s = step
            if skin == 'shingle':
                s -= 1.1 if (y - y1) % 2 == 0 and (x - x0 + (y1 - y) // 2 * 2) % 4 != 3 else 0
            elif skin == 'lap':
                s -= 0.9 * ((y1 - y) % 2)
            elif skin == 'board':
                s -= 0.9 * ((x - x0) % 3 == 2)
            T.dot(x, y, name, s)


def pane(T, x, y, w, h, bar=None, warm=0.0, frame='full'):
    """A lit window whose glass is w by h with its top left at (x, y), in a pale frame ('sill': only a sill below and a
    dark head above); bar: the column of the one upright that parts it into two panes side by side. No level bar, so it
    never makes a cross."""
    if frame == 'full':
        box(T, x - 1, y - 1, x + w, y + h, WOOD, 8.8)
    else:
        box(T, x, y - 1, x + w - 1, y - 1, WOOD, 1.0)
        box(T, x - 1, y + h, x + w, y + h, WOOD, 8.8)
    for j in range(h):
        for i in range(w):
            T.dot(x + i, y + j, LAMP, 8.6 + warm - 1.9 * j / max(1, h - 1) - (0.8 if i == w - 1 else 0))
    if bar is not None:
        box(T, x + bar, y, x + bar, y + h - 1, WOOD, 8.0)


def door(T, x, y, w, foot, name, step):
    """A plain painted door with a pale head and one small light, off centre."""
    box(T, x, y, x + w - 1, foot, name, step)
    box(T, x - 1, y - 1, x + w, y - 1, WOOD, 9.0)
    box(T, x + w - 1, y, x + w - 1, foot, name, step - 1.4)


POTS = {                              # r, y: flowers; g, h: leaves; p, q: the pot
    'tulips': ['r.y', 'ryr', 'ghg', 'pqq'],
    'reds': ['.r.', 'rRr', 'hgh', '.pq'],
    'yellows': ['y.y', 'gyg', 'pq.'],
    'bush': ['.rR.', 'rgrg', 'ghhg', '.pq.'],
}
POT = {'r': ('wa_tulip_red', 5.2), 'R': ('wa_tulip_red', 8.0), 'y': ('wa_tulip_yellow', 7.2), 'g': ('wa_grass', 5.6),
       'h': ('wa_grass', 3.2), 'p': ('wa_barn', 8.4), 'q': ('wa_barn', 6.0)}


def flowers(T, x, foot, kind):
    T.sprite(POTS[kind], x, foot, POT)


def raft(T, x0, x1, deck, water):
    """A home's float, side on: the pale deck, a dark gap with short posts in it, and the round logs lying in the water,
    whose first row is `water`."""
    for x in range(x0, x1 + 1):
        T.dot(x, deck, WOOD, 8.4 if x < x1 else 6.8)
        for y in range(deck + 1, water - 2):
            T.dot(x, y, WOOD, 0.3 if (x - x0) % 5 != 2 else 3.2)
        if x0 < x < x1:
            T.dot(x, water - 2, LOG, 4.2 if x - x0 == 8 else 6.8 - 1.0 * (x - x0 > 8))   # two logs end to end
            T.dot(x, water - 1, LOG, 1.8 if x - x0 == 4 else 3.4)                        # and the next one down


def teal_home(T, x, deck, low, rise, art):
    """Shingled teal under a barrel roof: ten wide, its walls `low` rows high and the round of the roof `rise` more."""
    spring = deck - low
    for i in range(-1, 11):
        u = min(1.0, abs(i - 4.5) / 6.0)
        top = spring - int(round(rise * math.sqrt(1 - u * u)))
        if 0 <= i <= 9:
            for y in range(top, deck):
                s = 6.3 - 1.1 * ((deck - 1 - y) % 2 == 0 and (i + (deck - 1 - y) // 2 * 2) % 4 != 3) - 1.6 * (i >= 8)
                T.dot(x + i, y, TEAL, s)
        thick = 2 if 0 <= i <= 9 else 3
        for j in range(thick):
            T.dot(x + i, top - 2 + j, ROOF, (9.2 if i < 4 else 7.4 if i < 7 else 5.4) - 3.4 * (j == thick - 1))


def mustard_home(T, x, deck, high, art):
    """Tall, narrow and mustard, with a steep gable: the front seven wide, the wet slope of the roof going back on the
    right over a side wall in shade. `high`: rows of wall below the eaves."""
    eave = deck - high
    box(T, x, eave, x + 6, deck - 1, MUSTARD, 6.6, 'lap')
    box(T, x + 7, eave + 1, x + 9, deck - 1, MUSTARD, 3.2, 'lap')
    n = 7 if art else 5
    for j in range(n + 1):                                # the gable, its left edge bright, its roof going back right
        half = 3.4 * j / n
        y = eave - n + j
        a, b = int(round(x + 3 - half)), int(round(x + 3 + half))
        box(T, a, y, b, y, MUSTARD, 6.6 - 0.9 * ((deck - 1 - y) % 2))
        for q in range(b + 1, b + (4 if j else 3)):
            T.dot(q, y, ROOF, 7.6 if q == b + 1 else 5.2)
        T.dot(a - 1, y, ROOF, 9.4)
    T.dot(x + 3, eave - n - 1, ROOF, 9.0)
    T.dot(x + 4, eave - n - 1, ROOF, 7.0)
    T.dot(x - 1, eave + 1, ROOF, 7.0)


def red_home(T, x, deck, high, slope, wide):
    """A low barn-red cabin seen from its long side: upright boards under one broad wet roof."""
    eave = deck - high
    box(T, x, eave, x + wide - 1, deck - 1, RED, 5.6, 'board')
    box(T, x, eave, x + wide - 1, eave, RED, 2.6)
    for j in range(slope):
        y = eave - slope + j
        inset = int(round((slope - 1 - j) * 0.5))
        for q in range(x - 1 + inset, x + wide + 1 - inset):
            s = 7.4 - 2.2 * (q - x) / wide - 1.2 * ((q - x) % 3 == 2)
            T.dot(q, y, ROOF, 8.2 if j == 0 else 3.0 if j == slope - 1 else s)


def plum_home(T, x, deck, high, wide, drop):
    """Plum, upright and plain, under a roof that slants a single way: high on the left, `drop` rows lower on the right."""
    for i in range(wide):
        top = deck - high + int(round(drop * i / (wide - 1)))
        for y in range(top, deck):
            T.dot(x + i, y, PLUM, 5.8 - 0.8 * ((deck - 1 - y) % 2) - 1.8 * (i >= wide - 2))
    for i in range(-1, wide + 1):
        top = deck - high + int(round(drop * min(max(i, 0), wide - 1) / (wide - 1)))
        T.dot(x + i, top - 2, ROOF, 7.8 - 0.2 * i)
        T.dot(x + i, top - 1, ROOF, 4.2)


def gangway(T, x0, y0, x1, y1):
    """A plank walk with one hand-rope between two posts, sloping from deck to deck."""
    for x in range(x0, x1 + 1):
        y = int(round(y0 + (y1 - y0) * (x - x0) / (x1 - x0)))
        T.dot(x, y, WOOD, 9.0)
        T.dot(x, y + 1, WOOD, 2.0)
        sag = 1 if x0 < x < x1 else 0
        T.dot(x, y - 4 + sag, WOOD, 3.0)
    for x, y in ((x0, y0), (x1, y1)):
        box(T, x, y - 4, x, y - 1, WOOD, 4.0)


def homes(art):
    T = Tones()
    D, W = PLAN[art]['deck'], PLAN[art]['water']
    if art:
        raft(T, 10, 23, D, W)
        teal_home(T, 10, D, 15, 5, art)
        pane(T, 12, D - 16, 5, 4, 2)
        box(T, 10, D - 10, 19, D - 10, TEAL, 2.2)          # a shadow line between the floors
        door(T, 11, D - 7, 3, D - 2, 'wa_tulip_red', 4.2)
        box(T, 10, D - 1, 14, D - 1, WOOD, 7.0)            # its step
        pane(T, 16, D - 7, 3, 3, frame='sill')
        flowers(T, 21, D - 1, 'tulips')
        flowers(T, 16, D - 1, 'yellows')

        m = D - 2
        raft(T, 26, 37, m, W)
        mustard_home(T, 26, m, 17, art)
        pane(T, 28, m - 18, 3, 4)
        pane(T, 27, m - 11, 5, 3, 2, frame='sill')
        box(T, 25, m - 7, 33, m - 7, ROOF, 8.0)            # a little roof over the porch
        box(T, 25, m - 6, 33, m - 6, MUSTARD, 1.6)
        door(T, 27, m - 5, 2, m - 1, TEAL, 3.4)
        flowers(T, 30, m - 1, 'reds')
        flowers(T, 34, m - 1, 'yellows')

        raft(T, 42, 53, D, W)
        red_home(T, 42, D, 9, 7, 11)
        pane(T, 48, D - 6, 4, 3, None)
        door(T, 44, D - 6, 2, D - 1, 'wa_tulip_yellow', 5.0)
        box(T, 49, D - 19, 50, D - 15, ROOF, 2.6)          # the stovepipe
        box(T, 49, D - 19, 49, D - 15, ROOF, 5.6)
        box(T, 49, D - 20, 51, D - 20, ROOF, 7.0)
        flowers(T, 49, D - 1, 'bush')
        gangway(T, 37, m, 42, D)

        raft(T, 56, 64, D, W)
        plum_home(T, 56, D, 24, 9, 4)
        pane(T, 58, D - 18, 4, 4, None)
        pane(T, 58, D - 9, 2, 3, frame='sill')
        door(T, 61, D - 7, 2, D - 1, TEAL, 5.4)
        flowers(T, 57, D - 1, 'tulips')
    else:
        raft(T, 10, 23, D, W)
        teal_home(T, 10, D, 10, 4, art)
        pane(T, 12, D - 11, 5, 3, 2)
        box(T, 10, D - 7, 19, D - 7, TEAL, 2.2)
        door(T, 11, D - 5, 2, D - 1, 'wa_tulip_red', 4.2)
        pane(T, 15, D - 5, 4, 2, frame='sill')
        flowers(T, 21, D - 1, 'tulips')

        m = D - 1
        raft(T, 26, 37, m, W)
        mustard_home(T, 26, m, 9, art)
        pane(T, 28, m - 9, 3, 3)
        door(T, 27, m - 4, 2, m - 1, TEAL, 3.4)
        box(T, 31, m - 4, 32, m - 3, LAMP, 8.0)
        flowers(T, 30, m - 1, 'reds')
        flowers(T, 34, m - 1, 'yellows')

        raft(T, 42, 53, D, W)
        red_home(T, 42, D, 7, 5, 11)
        pane(T, 48, D - 5, 4, 2, None)
        door(T, 44, D - 5, 2, D - 1, 'wa_tulip_yellow', 5.0)
        flowers(T, 49, D - 1, 'bush')
        gangway(T, 37, m, 42, D)

        raft(T, 56, 64, D, W)
        plum_home(T, 56, D, 25, 9, 4)
        pane(T, 58, D - 19, 4, 4, None)
        pane(T, 58, D - 10, 2, 3, frame='sill')
        door(T, 61, D - 7, 2, D - 1, TEAL, 5.4)
        flowers(T, 57, D - 1, 'tulips')
    return T


PLAN = {
    False: dict(deck=44, water=48, horizon=40, sky=[(0, 2.4), (10, 3.2), (19, 4.3), (27, 6.4), (36, 8.6)], low=32,
                clouds=[(63, 2, 7, .4), (57, 3, 5, 1.0), (3, 6, 5, 1.6), (-1, 5, 5, 1.4)],
                haze=[(0, 37), (4, 36), (9, 34), (14, 35), (20, 32), (24, 34), (28, 33), (33, 31),
                      (37, 33), (41, 30), (46, 31), (50, 28)],
                far=[(45, 32), (49, 29), (53, 26), (56, 21), (60, 15), (63, 11)], near=[(54, 31), (62, 18)],
                squash=1.75, kayak=58, heron=(1, 40), post=51),
    True: dict(deck=40, water=44, horizon=36, sky=[(0, 2.6), (8, 3.8), (16, 5.5), (24, 7.4), (34, 9.0)], low=26,
               clouds=[(62, 4, 8, .3), (54, 5, 7, .2), (46, 6, 6, .6), (39, 7, 4, 1.2), (12, 9, 5, 1.8), (6, 10, 4, 2.2)],
               haze=[(0, 31), (3, 29), (7, 30), (10, 27), (13, 28)], far=[(14, 25), (19, 20), (24, 22), (29, 17), (34, 19), (39, 14),
                    (44, 16), (49, 11), (54, 13), (59, 8), (63, 10)],
               near=[(22, 27), (41, 21), (36, 25), (46, 23), (52, 19)],
               squash=1.6, kayak=57, heron=(1, 36), post=47),
}


def scene(art):
    """Everything above the water, and which of its pixels are the homes."""
    P = PLAN[art]
    im = sky(P['sky'], P['low'])
    cloud(im, P['clouds'], 5, 4.2)
    wood(im, [(x, y, 4) for x, y in P['haze']], P['horizon'], 'wa_fir', 5.0, 0.5, 0.7)
    wood(im, [(x, y, 4) for x, y in P['far']], P['horizon'], 'wa_fir', 4.2, 0.8)
    wood(im, [(x, y, 4) for x, y in P['near']], P['horizon'], 'wa_fir', 2.4, 1.4)
    for y in range(1, P['horizon']):                  # no scraps of sky between the trees
        for x in range(1, N - 1):
            round_it = (im[y, x - 1], im[y, x + 1], im[y - 1, x], im[y + 1, x])
            if im[y, x].sum() > 330 and sum(c.sum() < 330 for c in round_it) >= 3:
                im[y, x] = im[y, x - 1] if im[y, x - 1].sum() < 330 else im[y, x + 1]
    mist(im, P['horizon'] - 2, 9, 1.0, 7.8, 2)
    lake = YY >= P['horizon']
    im[lake] = colours('wa_water', 7.9 + 0 * XX)[lake]
    T = homes(art)
    T.lay(im)
    return im, T.step >= 0


# ---- the water

# the kayak's middle: where it is at pose 0, and how far it glides in a pose; it is off the panel from pose 12 to 20
START, GLIDE = 30, 4
AWAY = 11


def kayak_x(p):
    """The column of the kayak's middle at pose p: in front of the homes at pose 0, away to the right, and back in from
    the left before the loop ends."""
    q = p % BEATS
    return START + GLIDE * q if q <= AWAY else START - GLIDE * (BEATS - q)


def stir(x, row, p):
    """How much the kayak's ripple rocks the water at column x, 0..1, at pose p: it reaches a column as the kayak passes
    and dies away over the next ten poses. Rows further from the kayak's path feel it a little later."""
    out = 0.0
    for lap in (0, BEATS):
        since = (p + lap) - (x - START) / GLIDE - 0.10 * abs(row) - 0.5
        out = max(out, float(ease(since / 2.5) * ease((13 - since) / 9.0)) if since > 0 else 0.0)
    return out


_SEEN = {}


def mirrored(art):
    """What the water shows when it is still: each pixel's colour for a sideways slip of -3..3 pixels, as an array
    7 x 64 x 64 x 3. The homes keep their own hues, a little darker; sky, mist and firs turn to steps of silver water."""
    if art in _SEEN:
        return _SEEN[art]
    P = PLAN[art]
    im, home = scene(art)
    lum = im @ np.array([0.299, 0.587, 0.114]) / 255
    out = np.zeros((7, N, N, 3))
    for y in range(P['water'], N):
        j = y - P['water']
        src = P['water'] - 1 - int(round(j * P['squash']))
        deep = j / (N - P['water'])
        for x in range(N):
            for slip in range(-3, 4):
                sx = min(N - 1, max(0, x + slip))
                if src >= 0 and home[src, sx]:
                    c = im[src, sx] * np.array([0.80, 0.78, 0.86])
                    thin = 0.32 if j < 5 else 0.12         # the rafts' own reflection is the palest
                    c = (1 - thin) * c + thin * colours('wa_water', np.array(6.0 if j < 5 else 4.0))
                else:
                    v = lum[max(0, src), sx]
                    c = colours('wa_water', np.array(whole(3.4 + 4.5 * ease((v - 0.22) / 0.6) - 2.7 * deep, 2)))
                out[slip + 3, y, x] = c
    _SEEN[art] = out
    return out


# silver dashes that lie on the water whatever the kayak does: (row under the waterline, first column, length)
SHINE = [(2, 0, 7), (3, 24, 3), (5, 37, 6), (6, 8, 4), (8, 52, 6), (9, 22, 5), (11, 0, 5), (12, 39, 8), (14, 14, 7), (15, 56, 7),
         (16, 30, 5), (18, 3, 8), (18, 46, 6), (19, 20, 6)]


def water(im, art, p):
    """The lake at pose p: the mirror of everything above it, cut into pairs of rows that slip sideways as the ripple
    passes, with the silver dashes over it."""
    P = PLAN[art]
    seen = mirrored(art)
    W = P['water']
    afloat = scene(art)[1][W - 1]
    for y in range(W, N):
        j = y - W
        if j < 2:                                      # each float's dark foot in the water, then a thread of light
            for x in range(N):
                foot = afloat[x] and j == 0
                im[y, x] = colours('wa_water', np.array((4.0 if (x + 2) % 11 == 0 else 1.4) if foot else 8.6 if (x + 3) % 10 > 1 else 7.4))
            continue
        rest = [0, 0, 1, 0, -1, 0, 1, 1, 0, -1, 0, 1][(j // 2) % 12] if j > 3 else 0
        for x in range(N):
            a = stir(x, y - P['kayak'], p)
            rock = (0.6 + 1.5 * min(1, j / 12)) * a * math.sin(2 * math.pi * (p / 8.0 - (j // 2) / 3.6))
            slip = int(round(min(3, max(-3, rest + rock))))
            im[y, x] = seen[slip + 3, y, x]
    for r, x0, n in SHINE:
        y = W + r
        if y < N:
            for x in range(x0, min(N, x0 + n)):
                im[y, x] = colours('wa_water', np.array(8.8 if 0 < x - x0 < n - 1 else 7.4))


# ---- the kayak

HULL = ['Y................Yy',
        '.yyyyyyyyyyyyyyyyy.',
        '.sYYYYYYYYYYYYYYY..',
        '..ddssssssssssdd...']
BODY = ['.HHH.',
        '.Hff.',
        '.hHH.',
        'hHHHH',
        'hHHHH',
        'hhHHh']
PAINT = {'Y': ('wa_tulip_yellow', 6.6), 'y': ('wa_tulip_yellow', 8.4), 's': ('wa_tulip_yellow', 2.6), 'd': ('wa_water', 0.4),
         'H': ('wa_tulip_red', 5.0), 'h': ('wa_tulip_red', 2.6), 'f': ('wa_skin', 7.0), 'a': ('wa_tulip_red', 6.6),
         'k': ('wa_wood', 0.6), 'B': ('wa_home_teal', 2.4)}
# the paddle's blades, from the middle of the hull's top row: the back one, then the front one (columns, rows)
STROKES = [((-8, -6), (7, 1)), ((-8, -6), (7, 1)), ((-9, -3), (8, -1)), ((-7, 1), (7, -6)), ((-7, 1), (7, -6)), ((-9, -1), (8, -3))]


def kayak(art, p):
    """The kayak's pixels at pose p, {(x, y): (ramp, step)}, whole, whether or not they are on the panel."""
    x, y = kayak_x(p), PLAN[art]['kayak']
    out = {}

    def rows(grid, x0, y0):
        for j, row in enumerate(grid):
            for i, ch in enumerate(row):
                if ch in PAINT:
                    out[x0 + i, y0 + j] = PAINT[ch]
    rows(HULL, x - 9, y)
    rows(BODY, x - 3, y - 5)
    (ax, ay), (bx, by) = STROKES[int((x - START) // GLIDE) % len(STROKES)]
    for q in pk.line(x + ax, y + ay, x + bx, y + by):
        out[q] = PAINT['k']
    for (cx, cy), sd in (((ax, ay), -1), ((bx, by), 1)):
        up = 1 if (by - ay) * sd < 0 else -1
        for dx, dy in ((0, 0), (sd, 0), (sd, -up), (2 * sd, -up)):
            out[x + cx + dx, y + cy + dy] = PAINT['B']
    gx = 2 if by > ay else -1                        # the arms reach to the shaft
    out[x - 1 + gx, y - 2] = PAINT['a']
    out[x + gx, y - 2] = PAINT['a']
    return out


def glide(im, art, p):
    """Lay the kayak, its reflection and its wake."""
    P = PLAN[art]
    x, y = kayak_x(p), P['kayak']
    if not -20 < x < N + 20:
        return
    d = np.hypot((XX - x + 1) / 15.0, (YY - y + 2) / 8.0)   # the water it has stirred turns from mirror to plain silver
    calm = np.where(YY > P['water'] + 1, np.round(4 * np.clip(0.8 * ease((1.15 - d) / 0.45), 0, 1)) / 4, 0)[..., None]
    im[:] = im * (1 - calm) + calm * colours('wa_water', 6.8 - 0.09 * (YY - P['water']))
    marks = kayak(art, p)
    for (q, r), (name, step) in marks.items():       # its colours in the water, broken into short level bars
        m = 2 * (y + 3) - r + 1
        if r <= y + 2 and y + 4 <= m < N and 0 <= q < N and (m + (q + m) // 5) % 2 == 0:
            im[m, q] = 0.55 * im[m, q] + 0.45 * colours(name, np.array(float(step)))
    for n, (dx, dy, w) in enumerate([(-12, 1, 3), (-17, 0, 4), (-17, 3, 4), (-24, -1, 4), (-25, 4, 5), (10, 2, 2)]):
        for i in range(w):
            q, r = x + dx + i, y + dy
            if 0 <= q < N and P['water'] <= r < N:
                im[r, q] = colours('wa_water', np.array(9.4 - 0.5 * (n > 2)))
    for (q, r), (name, step) in marks.items():
        if 0 <= q < N and 0 <= r < N:
            im[r, q] = colours(name, np.array(float(step)))


# ---- the heron on its piling

HERON = {
    'right': ['.kkww....',
              'k.wwyyy..',
              '..gg.....',
              '..g......',
              '..gg.....',
              '...gg....',
              '.bbBgg...',
              'bbBBBg...',
              'bbBBBw...',
              'bbbbb....',
              'k..ll....',
              '...l.l...',
              '..ll.l...'],
    'front': ['..kw.....',
              '..wwy....',
              '..gg.....',
              '..g......',
              '..gg.....',
              '...gg....',
              '.bbBgg...',
              'bbBBBg...',
              'bbBBBw...',
              'bbbbb....',
              'k..ll....',
              '...l.l...',
              '..ll.l...'],
    'back': ['..wwkk...',
              'yyyww.k..',
              '...g.....',
              '..g......',
              '..gg.....',
              '...gg....',
              '.bbBgg...',
              'bbBBBg...',
              'bbBBBw...',
              'bbbbb....',
              'k..ll....',
              '...l.l...',
              '..ll.l...'],
}
FEATHERS = {'k': ('wa_home_heron', 0.6), 'b': ('wa_home_heron', 2.2), 'B': ('wa_home_heron', 4.0), 'g': ('wa_home_heron', 3.6),
            'w': ('wa_home_heron', 7.4), 'y': ('wa_tulip_yellow', 2.2), 'l': ('wa_home_heron', 1.6)}


def looks(p):
    """Which way the heron looks at pose p: along the homes, and once, when the water is quiet, back over its shoulder."""
    return 'front' if p in (14, 19) else 'back' if 14 < p < 19 else 'right'


def piling(T, x, top, foot):
    """A mooring post, wet, with a paler worn head."""
    for y in range(top, foot + 1):
        for i in range(4):
            T.dot(x + i, y, LOG, [6.6, 5.2, 3.8, 2.2][i] - 0.8 * (y % 4 == 3) - (1.4 if y > foot - 3 else 0))
    box(T, x, top, x + 3, top, LOG, 8.6)


_ABOVE = {}


def frame_at(p, art):
    P = PLAN[art]
    if art not in _ABOVE:
        _ABOVE[art] = scene(art)[0]
    im = _ABOVE[art].copy()
    water(im, art, p)
    T = Tones()
    x, top = P['heron']
    piling(T, x + 1, top, P['post'])
    T.sprite(HERON[looks(p)], x, top - 1, FEATHERS)
    T.lay(im)
    for j in range(1, 9):                              # the post in the water
        for i in range(4):
            y = P['post'] + j
            q = x + 1 + i + (1 if (j // 2) % 2 else 0)
            if y < N and j % 4 != 3:
                im[y, q] = 0.45 * im[y, q] + 0.55 * colours(WOOD, np.array(2.6))
    glide(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'lake')


if __name__ == '__main__':
    skies = {'rinsed': [(y, ramp('wa_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False]['sky'], PLAN[False]['low'])[0:28, 32]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
