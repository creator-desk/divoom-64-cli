"""lime-kiln-lighthouse: San Juan Island, in the Washington series.

The picture. A bright morning as the rain clears over Haro Strait. A small white lighthouse stands on grey-gold rocks just
above the sea: a short octagonal tower with a slate gallery and a red cap, rising from a low house with a red hipped roof.
Across a narrow cove two madronas lean out over the water from our bank, their smooth bark orange-red and cinnamon, with
clusters of glossy leaves at the ends of the limbs. Offshore an orca passes in front of far blue islands.

The story, once a loop (48 frames at 200 ms), on the series' three-frame beat: the whale's breath rises, hangs and drifts
off behind it; the fin and the back slide past and sink; a breeze stirs the madrona leaves; a few slow glints
come and go, and the strait is quiet until the next breath. The frames are turned so that frame 0 shows the fin at its
tallest with the breath still hanging behind it, and the loop ends there again.

The face. The same cove, lower and smaller: the leaves keep to the left edge and the lamp house to the right one, clear of
every pixel the clock and date can light, and nothing at x 10-54 above row 28 changes. The art version comes closer.

The series' text pair, ramps and helpers come from its opener (skagit_tulips.py).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lime-kiln-lighthouse'
FRAMES, SPEED = 48, 200
META = {"title": "San Juan Island", "category": "nature",
        "description": "A small white lighthouse stands on the rocks of San Juan Island as an orca blows and slides past "
                       "offshore, and red-barked madronas lean out over the water. #washington #lighthouse #pixelart"}
# the series' pair, dark on a pale sky: relative luminance TEXT_MIN_LUMA or more behind it
TEXT = ('#0A2440', '#520832')
TEXT_MIN_LUMA = 0.275

# Shadow (0) to full light (10). The first group is the series'; the wa_haro_* ramps are this design's.
pk.register_ramps({
    # the rinsed sky (safe behind text from step 2.3): dusk blue (0-1), rain-washed blue (2-4), pale silver-blue (5-6), silver-gold light (7-10)
    'wa_sky': pk.make_ramp(['#39508E', '#5580BE', '#82B0DC', '#B2D2EA', '#DCE8E6', '#FAEDC6', '#FFE39C']),
    # rain cloud (safe from 3.6): slate-violet underside (0-3), lilac (4-6), cream where the light gets in (8-10)
    'wa_cloud': pk.make_ramp(['#3A3868', '#5C5C94', '#8486BA', '#AEB0D8', '#D6D2E6', '#F8EADC', '#FFF8E8']),
    # wet grass, leaves, moss, new wheat: blue-green shade to yellow-green light (safe from 5.5)
    'wa_grass': pk.make_ramp(['#0E3440', '#17563F', '#2C8046', '#62AE48', '#A8D45E', '#E8F29C']),
    # the strait: deep blue, silver-blue, pale morning shine
    'wa_haro_sea': pk.make_ramp(['#1B3A62', '#2C5C8A', '#4F88B2', '#84B2CE', '#BCD8E4', '#F8F4E2']),
    # islands and mountains over the water: near blue to far pale blue
    'wa_haro_isle': pk.make_ramp(['#2C5A84', '#4A7CA6', '#739FC4', '#A0C2DC', '#CADFEA', '#EEF2EA']),
    # sea rock: plum-grey shade to grey-gold sun
    'wa_haro_rock': pk.make_ramp(['#262340', '#454058', '#6E6670', '#9C8D82', '#CDB892', '#F6E6BC']),
    # white paint: blue shade to cream sun
    'wa_haro_white': pk.make_ramp(['#465A8C', '#6E84B4', '#9CB0D4', '#CCD8E8', '#F4F2EC', '#FFFCF0']),
    # the roofs: wet red
    'wa_haro_roof': pk.make_ramp(['#4A1430', '#7C2030', '#B23434', '#D8503E', '#F08460', '#FFC49C']),
    # madrona bark: cinnamon shade, orange-red, peeled gold
    'wa_haro_bark': pk.make_ramp(['#3E1630', '#74242C', '#AC3A28', '#DC6030', '#F69050', '#FFD090']),
    # madrona leaves: glossy deep green to a wet shine
    'wa_haro_leaf': pk.make_ramp(['#0C3038', '#145040', '#267844', '#58A646', '#A0D058', '#ECF6AC']),
    # the gallery, the lamp house's frame and the house's foot: slate green
    'wa_haro_slate': pk.make_ramp(['#1C3448', '#2E5060', '#4E7680', '#82A6A6', '#C0D6CC', '#F0F4E0']),
    # the orca
    'wa_haro_orca': pk.make_ramp(['#0C1430', '#1A2748', '#3A4E74', '#7C92B0', '#C4D2E0', '#F4F6F2']),
})


# ---- helpers from the series' opener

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
SUN = (-0.80, -0.60)                  # toward the sun: on the left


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
            on = (self.name == i) & (self.step >= 0)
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


# ---- the lighthouse: a short octagonal tower with three faces toward us, and the low house behind it

LIGHT = {
    True: ['.....rR.......................',
           '.....rR.......................',
           '....rrRR......................',
           '..rrrrRRqq....................',
           '.rrrrrRRRqq...................',
           '..DwoOOovD....................',
           '..DwoOOovD....................',
           '..DwoOOovD....................',
           '..DwoOOovD....................',
           'ggggggGGGGDD..................',
           'ghghGhGhDGDD..................',
           'ghghGhGhDGDD..................',
           'GGGGGGDDDDDD..................',
           '.TTTTTTTPPP...................',
           '.LLLMMMMSSS.........GG........',
           '.LLLMMMMSSS.........LS........',
           '.LLLMbMMSSS.........LS........',
           '.LLLMbMMSSS......rrrrrrrq.....',
           '.LLLMbMMSSS....rrrrrrrrrRqq...',
           '.LLLMMMMSSS..rrrrrrrrrrrRqqq..',
           '.LLLMMMMSSSRrrRrrrRrrrRrrRqqq.',
           '.LLLMMMMSSRRRRRRRRRRRRRRRRqqqq',
           '.LLLMMMMSSTTTTTTTTTTTTTTTPPPP.',
           '.LLLMMMMSSMMMMMMMMMMMMMMSSSSS.',
           '.LLLMMMMSSMMMbbMMMMdddMMSSSSS.',
           '.LLLMMMMSSMMMbbMMMMdddMMSSSSS.',
           '.LLLMMMMSSMMMbbMMMMdddMMSSSSS.',
           '.LLLMMMMSSMMMbbMMMMdddMMSSSSS.',
           '.LLLMMMMSSMMMMMMMMMdddMMSSSSS.',
           '.hhhGGGGDDGGGGGGGGGdddGGDDDDD.',
           '.hhhGGGGDDGGGGGGGGGdddGGDDDDD.'],
    False: ['...rR.............',
            '..rrRq............',
            '.rrrRRq...........',
            '..DOOv............',
            '..DOOv............',
            '..DOOv............',
            'gggGGGDD..........',
            'ghGhGDGD..........',
            'GGGGDDDD..........',
            '.TTTTPP...........',
            '.LLMMSS...........',
            '.LLMbSS.....GG....',
            '.LLMbSS.....LS....',
            '.LLMMSS...rrrrrq..',
            '.LLMMSS.rrrrrrrRq.',
            '.LLMMSRrrRrrrRrRqq',
            '.LLMMSRRRRRRRRRRqq',
            '.LLMMSTTTTTTTTTPP.',
            '.LLMMSMMMMMMMMMSS.',
            '.LLMMSMMbbMMddMSS.',
            '.LLMMSMMbbMMddMSS.',
            '.LLMMSMMbbMMddMSS.',
            '.LLMMSMMMMMMddMSS.',
            '.hhGGDGGGGGGddGDD.'],
}
PAINT = {'L': ('wa_haro_white', 9.4), 'M': ('wa_haro_white', 7.6), 'S': ('wa_haro_white', 4.2), 'T': ('wa_haro_white', 4.6),
         'P': ('wa_haro_white', 2.4), 'r': ('wa_haro_roof', 6.4), 'R': ('wa_haro_roof', 4.6), 'q': ('wa_haro_roof', 2.4),
         'w': ('wa_haro_isle', 8.6), 'v': ('wa_haro_isle', 5.4), 'O': ('wa_sky', 10), 'o': ('wa_sky', 8), 'g': ('wa_haro_slate', 7.4),
         'h': ('wa_haro_slate', 5.8), 'G': ('wa_haro_slate', 4.2), 'D': ('wa_haro_slate', 2.4), 'b': ('wa_haro_slate', 0.8),
         'd': ('wa_haro_roof', 3.4)}


# ---- the orca, heading right: hand-drawn poses from the head breaking the surface to the back going under; m: the dark waterline

ORCA = {
    True: {'head': ['.hhkk.', 'kkkkkk', '.mmmm.'],
           'back': ['...hhkkk...', '.kkkkkkkkk.', 'kkkkkkkkkkk', '..mmmmmmm..'],
           'rise': ['.....k.........', '.....kk........', '..sskkkhhkkk...', '.kkkkkkkkkwwkk.', 'kkkkkkkkkkkkkkk', '..mmm.mmmmmm...'],
           'full': ['.....k.........', '.....kk........', '.....kkk.......', '.....kkk.......', '..sskkkkhhkkk..', '.kkkkkkkkkwwkk.',
                    'kkkkkkkkkkkkkkk', '..mmm.mmmmmm...'],
           'sink': ['.....k.........', '.....kk........', '.....kkk.......', '..sskkkhhkkk...', '.kkkkkkkkkkkkk.', '..mmm.mmmmmm...'],
           'last': ['.....k.........', '.....kk........', '..sskkkkkkkk...', '...mmmmmmmm....'],
           'gone': ['...kkkkkkk.....', '....mmmmm......']},
    False: {'head': ['.hhk.', 'kkkkk', '.mmm.'],
            'back': ['..shkkk..', '.kkkkkkk.', '..mmmmm..'],
            'rise': ['....k.......', '....kk......', '.sskkhhkkk..', 'kkkkkkkwwkkk', '..mm.mmmm...'],
            'full': ['....k.......', '....kk......', '....kkk.....', '..skkkhhkk..', '.kkkkkkwwkk.', 'kkkkkkkkkkkk', '..mm.mmmm...'],
            'sink': ['....k.......', '....kk......', '..skkkhhkk..', '.kkkkkkkkkk.', '..mm.mmmm...'],
            'last': ['....kk......', '..skkkkkkk..', '...mmmmm....'],
            'gone': ['...kkkkk....', '....mmm.....']},
}
# the story's poses in which each shows
SHOWN = {3: 'head', 4: 'head', 5: 'back', 6: 'rise', 17: 'sink', 18: 'last', 19: 'gone', **{s: 'full' for s in range(7, 17)}}
SKIN = {'k': ('wa_haro_orca', 0.8), 'h': ('wa_haro_orca', 3.6), 's': ('wa_haro_orca', 6.2), 'w': ('wa_haro_orca', 9.4), 'm': ('wa_haro_sea', 3.4)}


# ---- the picture's plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 2.2), (10, 3.2), (20, 4.8), (28, 6.8), (34, 8.4)], low=30, hor=33,
        clouds=[(35, 3, 6, 3), (44, 2, 10, 5), (55, 6, 9, 7), (66, 8, 9, 6)],
        peaks=[(0, 27), (9, 26), (16, 24), (20, 22), (23, 23.4), (27, 20.6), (31, 24), (36, 26), (46, 24), (54, 27), (64, 26)],
        isles=[(0, 31), (8, 29.4), (15, 28), (22, 29.6), (27, 31), (32, 30), (40, 31.4), (64, 31)],
        house=(34, 40),
        top=[(30, 50), (32, 47.5), (33, 44), (35, 41.4), (40, 41), (52, 41), (64, 41)],
        foot=[(29, 50.4), (34, 52.4), (44, 53), (54, 54), (64, 53)],
        rocks=[(30, 47, 7.6), (34, 43, 8.2), (36, 48, 5.4), (39, 51, 3.0), (41, 44, 7.4), (45, 49, 5.8), (48, 43, 8.0), (50, 52, 2.8),
               (53, 47, 6.8), (57, 43, 7.6), (58, 51, 3.8), (62, 47, 5.2), (63, 43, 6.8)],
        bank=[(-1, 51), (4, 52), (10, 54.6), (15, 58), (19, 63.4), (64, 80)],
        limbs=[[(1, 56, 5.6), (2, 48, 5), (5, 40, 4.4), (8, 33, 3.6), (11, 26, 3)],
               [(7, 34, 2.8), (3, 26, 2.2), (3, 18, 1.6), (6, 10, 1)],
               [(11, 26, 2.8), (16, 19, 2.2), (23, 15, 1.5), (27, 11, 1)],
               [(12, 25, 2.2), (13, 17, 1.6), (13, 9, 1)],
               [(6, 60, 5), (12, 57.6, 4.2), (18, 56, 3.4), (23, 52, 2)],
               [(15, 56, 2.2), (17, 51, 1.4)]],
        tufts=[(1, 8, 4.4), (14, 5, 4.2), (8, 5, 4), (20, 7, 3.8), (5, 12, 3.4), (28, 9, 3.8), (13, 11.6, 3.2), (23, 13, 3),
               (1, 19, 3.8), (19, 15, 2.6), (29, 14, 2.6), (16, 49, 2.4), (25, 51, 2.2), (22, 48.4, 2.8)],
        sea=41, whale=13, size=True),
    False: dict(
        sky=[(0, 2.4), (10, 3.2), (19, 4.4), (28, 6.4), (37, 8.6)], low=33, hor=38,
        clouds=[(51, 1, 5, 4), (57, 3, 7, 6), (65, 5, 7, 7)],
        peaks=[(0, 32), (12, 31.4), (21, 31), (27, 29), (30, 27.4), (33, 28.8), (36, 27), (41, 30), (48, 31), (64, 31)],
        isles=[(0, 36), (9, 34.6), (17, 33.4), (25, 35), (30, 36), (36, 35), (44, 36.4), (64, 36)],
        house=(46, 45),
        top=[(37, 53), (40, 50), (43, 47), (46, 46), (55, 46), (64, 46)],
        foot=[(36, 53.4), (44, 55), (54, 56), (64, 55)],
        rocks=[(41, 51, 7.6), (45, 47, 8.2), (47, 52, 5.4), (50, 48, 7.2), (52, 55, 3), (55, 51, 6), (58, 47, 7.8), (61, 53, 4), (63, 49, 6.2)],
        bank=[(-1, 54), (4, 55), (9, 57.4), (14, 61), (17, 63.4), (64, 80)],
        limbs=[[(1, 58, 4.6), (2, 50, 4.2), (6, 42, 3.6), (9, 35, 3), (9, 29, 2.4)],
               [(8, 36, 2.2), (3, 28, 1.8), (3, 20, 1.2)],
               [(9, 30, 2.2), (12, 25, 1.5), (15, 23, 1)],
               [(9, 30, 1.8), (9, 22, 1.4), (7, 16, 1)],
               [(5, 61.6, 4.2), (12, 59.4, 3.4), (18, 57.4, 2.8), (23, 54, 1.8)],
               [(14, 58.4, 1.8), (16, 54, 1.2)]],
        tufts=[(1, 14, 3.4), (7, 12.6, 3.6), (3, 19, 3.2), (11, 17, 3), (0, 25, 3), (9, 22, 2.4), (14, 25, 2.2), (16, 52.4, 2.2), (26, 53.4, 2.2), (23, 51, 2.6)],
        sea=44, whale=21, size=False),
}
TURN = 10                             # the story's pose shown in frame 0


# ---- still things

def far_shore(im, P):
    """Pale mountains, then nearer islands, each rank hazier toward the water."""
    top = np.round(curve(P['peaks'], XX) + 0.5 * (vn(XX, 0 * XX, 2.4, 4) - 0.5))
    on = (YY >= top) & (YY < P['hor'])
    cap = (YY - top < np.clip((P['hor'] - 5.5 - top) * 0.75, 0, 5) + 2.4 * (vn(XX, 0 * XX, 1.5, 8) - 0.5)) & (top < P['hor'] - 6)
    s = np.where(cap, 8.8, 5.6) + 0.5 * ease((YY - top) / 9)
    im[on] = colours('wa_haro_isle', whole(s, 2))[on]
    top = np.round(curve(P['isles'], XX) + 0.9 * (vn(XX, 0 * XX, 2.0, 14) - 0.5))
    on = (YY >= top) & (YY < P['hor'])
    s = 2.6 + 1.3 * ease((YY - top) / 5) + 0.8 * (vn(XX, 2 * YY, 4, 18) > 0.6)
    im[on] = colours('wa_haro_isle', whole(s, 2))[on]


def strait(P):
    """The sea's step of wa_haro_sea: long calm bands, paler far off and toward the sun."""
    d = np.clip((YY - P['hor']) / (63 - P['hor']), 0, 1)
    bands = vn(0.07 * XX + 3, YY, 1.7, 31) * 0.6 + vn(0.14 * XX, 0.6 * YY, 1.9, 37) * 0.4
    s = 7.0 - 2.4 * d ** 0.8 + 2.4 * (bands - 0.5) + 0.9 * np.exp(-((XX - 8) / 22) ** 2)
    return whole(s, 2)


def shore(P):
    """The rocks under the lighthouse: hand-placed faces, each lit along its upper left edge. Returns the Tones and the
    waterline's row per column."""
    T = Tones()
    top = np.round(curve(P['top'], XX) + 1.5 * (vn(XX, 0 * XX, 2.2, 51) - 0.5) * (XX < P['house'][0] + 1))
    foot = np.round(curve(P['foot'], XX) + 1.6 * (vn(XX, 0 * XX, 2.6, 57) - 0.5))
    on = (YY >= top) & (YY < foot) & (XX >= P['top'][0][0])
    wx, wy = XX + 1.4 * (vn(XX, YY, 4, 61) - 0.5), YY + 1.4 * (vn(XX, YY, 4, 67) - 0.5)
    d = np.stack([np.hypot((wx - x) + 0.7 * (wy - y), 0.9 * (wy - y)) - t * 0.12 for x, y, t in P['rocks']])
    own = np.argmin(d, 0)
    near = np.sort(d, 0)
    s = np.array([t for _, _, t in P['rocks']])[own]
    s = np.where((near[1] - near[0] < 0.7) & (YY > top + 1), np.minimum(s - 2.4, 4), s)     # cracks between the faces
    s = s + 1.0 * (YY == top)
    s = np.where(YY >= foot - 2, np.minimum(s, 2.6), s)      # wet along the tide
    T.put(on, 'wa_haro_rock', whole(s))
    return T, foot


def limb(T, pts, seed):
    """A smooth limb as a round solid along (x, y, width) points: lit on the sun's side, in cinnamon shade on the other,
    with a few peeled gold patches and dark curls of old bark."""
    p = np.array(pts, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))])
    n = int(d[-1] * 5)
    t = np.linspace(0, d[-1], n)
    cx, cy, w = (curve(list(zip(d, p[:, i])), t) for i in range(3))
    gap = np.hypot(XX[..., None] - cx, YY[..., None] - cy) / (w / 2)
    i = np.argmin(gap, -1)
    r = np.take_along_axis(gap, i[..., None], -1)[..., 0]
    side = ((XX - cx[i]) * SUN[0] + (YY - cy[i]) * SUN[1]) / (w[i] / 2)
    s = 5.2 + 2.6 * side
    peel = vn(0.8 * XX, 0.35 * YY, 2.0, seed)
    s = s + 1.8 * (peel > 0.68) - 1.9 * (peel < 0.24) * (w[i] > 2.6)
    T.put(r <= 1.0, 'wa_haro_bark', whole(np.clip(s, 1, 9.4)))


def crown(T, tufts, seed, gust=None):
    """Clusters of glossy leaves, back to front: tufts (x, y, radius). Each is one round form with a ragged edge, bright
    toward the sun and deep green away from it, with a few whole leaves catching the light. gust: how far each is blown."""
    for i, (cx, cy, r) in enumerate(tufts):
        go = 1 if gust is not None and gust[i] > 0.5 else 0
        ux, uy = (XX - cx) / (1.2 * r), (YY - cy) / (0.8 * r)
        d = np.hypot(ux, uy) + 0.9 * (vn(XX - cx, YY - cy, 1.5, seed + i) - 0.5)
        s = 3.9 + 2.7 * (ux * SUN[0] + uy * SUN[1]) + 0.9 * (vn(XX - cx, YY - cy, 1.4, seed + 40 + i) - 0.5)
        T.put(d < 1.0, 'wa_haro_leaf', whole(np.clip(s + 0.9 * go, 0.8, 8)))
        for k in range(int(2.6 * r)):                     # whole leaves, two pixels long, pointing out of the tuft
            a = 6.283 * (k + 0.8 * float(_hash(k, i, seed))) / int(2.6 * r)
            out, down = np.cos(a), np.sin(a)
            q = 0.72 + 0.3 * float(_hash(i, k, seed + 1))
            tone = whole(4.6 + 3.2 * (out * SUN[0] + down * SUN[1]), 2) + 0.8 * go
            for far in (0, 1.2):
                T.dot(cx - go + out * (1.2 * r * q + far), cy + down * (0.8 * r * q + 0.6 * far), 'wa_haro_leaf', max(1.4, tone))


def grove(P, gust=None):
    """The near bank and its two madronas. gust: 0..1 per crown, how far its leaves are blown."""
    T = Tones()
    for i, pts in enumerate(P['limbs']):
        limb(T, pts, 80 + i)
    top = np.round(curve(P['bank'], XX) + 1.6 * (vn(XX, 0 * XX, 1.8, 91) - 0.5))
    on = YY >= top
    s = 6.8 - 0.55 * (YY - top) + 2.2 * (vn(XX, YY, 2.2, 93) - 0.5)
    T.put(on, 'wa_haro_rock', whole(np.clip(s, 1, 8)))
    T.put(on & (YY - top < 3 + 2 * vn(XX, 0 * XX, 2, 95)), 'wa_grass', whole(np.clip(6.4 - 1.2 * (YY - top) + 2 * (_hash(XX, YY, 97) - 0.5), 1, 8)))
    crown(T, P['tufts'], 100, gust)
    on = np.pad(T.step >= 0, 1)                           # no leaf hangs loose in the air
    T.step[~(on[:-2, 1:-1] | on[2:, 1:-1] | on[1:-1, :-2] | on[1:-1, 2:])] = -1
    return T


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = sky(P['sky'], P['low'])
        billows(im, [(x, y, rx, ry) for x, y, rx, ry in P['clouds']], 5, 4.4, 9.4)
        far_shore(im, P)
        sea = strait(P)
        rocks, foot = shore(P)
        on = (YY >= foot) & (XX > P['top'][0][0] - 1)          # the rocks' broken mirror
        depth = YY - foot
        mirror = np.clip(2.0 + 0.30 * depth, 0, 6) + 1.6 * (vn(0.2 * XX, YY, 1.3, 43) - 0.5)
        edge = XX + 1.5 * np.sin(1.9 * YY) - P['top'][0][0] - 0.5 * depth
        sea = np.where(on & (edge > 1) & (depth < 9), whole(np.minimum(sea, mirror), 2), sea)
        foam = (YY == foot) & (XX > P['top'][0][0] - 2) & (vn(XX, YY, 2.2, 47) > 0.42)
        sea = np.where(foam, 8.6, sea)
        wet = YY >= P['hor']
        im[wet] = colours('wa_haro_sea', sea)[wet]
        rocks.sprite(LIGHT[art], *P['house'], PAINT)
        _STILL[art] = im, sea, rocks
    return _STILL[art]


# ---- what moves

def breath(P, s):
    """How thick the whale's breath is, 0..1 per pixel, at pose s of the story: one bushy puff, narrow at the blowhole
    and wide above, that rises over three poses, hangs, then drifts left, spreads and thins."""
    age = s - 2
    if age <= 0 or age > 15:
        return None
    big = 1.0 if P['size'] else 0.8
    x0, y0 = P['whale'] + 3.5, P['sea'] - 2.5
    up = big * 10 * ease(age / 3.5)
    off = max(0, age - 4)
    a = np.zeros((N, N))
    for i in range(7):
        u = (i + 0.5) / 7
        r = big * (0.55 + 0.45 * ease(age / 4)) * (0.7 + 2.5 * u) * (1 + 0.05 * off)
        lean = 0.7 * np.sin(5 * u + 1) - off * (0.14 + 0.36 * u)
        a += 0.9 * (1 - ease((off - 1 - 9 * u) / 3)) * np.exp(-((XX - x0 - lean) / r) ** 2 - ((YY - y0 + up * u + 0.3 * off) / (0.8 * r)) ** 2)
    a = np.clip(a * (0.4 + 1.1 * vn(XX + off, YY + off // 2, 1.7, 121)), 0, 1)
    a = a * (1 - ease((age - 6) / 9)) * ease(age / 1.5)
    return np.select([a > 0.62, a > 0.36, a > 0.16], [1.0, 0.66, 0.33], 0.0)


def orca(im, P, s):
    """The head breaks the surface under the breath; then the back and the fin rise ahead of it, slide on and sink."""
    if s not in SHOWN:
        return
    rows = ORCA[P['size']][SHOWN[s]]
    x0 = P['whale'] + {3: 1, 4: 2, 5: 2}.get(s, (s - 6) // 2)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in SKIN:
                im[P['sea'] - len(rows) + 2 + j, x0 + i] = colours(SKIN[ch][0], np.array(SKIN[ch][1]))


GLINTS = {True: [(29, 59, 4, 20), (26, 37, 5, 24), (20, 57, 5, 26), (40, 58, 4, 18), (52, 61, 6, 22), (31, 61, 5, 29)],
          False: [(31, 50, 4, 20), (34, 42, 5, 24), (26, 58, 5, 26), (42, 60, 4, 18), (54, 61, 5, 22), (30, 54, 4, 29)]}


def frame_at(p, art):
    P = PLAN[art]
    back, sea, front = still(art)
    s = (p + TURN) % BEATS
    im = back.copy()
    for x, y, ln, at in GLINTS[art]:
        a = max(0.0, np.cos(np.pi * ((s - at + BEATS / 2) % BEATS - BEATS / 2) / 10))
        for i in range(ln):
            c = colours('wa_haro_sea', np.array(9.4))
            im[y, x + i] += (c - im[y, x + i]) * round(a * 4) / 4 * (1 if 0 < i < ln - 1 else 0.6)
    a = breath(P, s)
    if a is not None:
        im += (arr('#F4F8F4') - im) * 0.92 * a[..., None]
    orca(im, P, s)
    front.lay(im)
    gust = [ease(1 - abs(s - (27 - cx / 6)) / 3.2) 
            * (art or cy > 32 or cx + 1.2 * r < 7) for cx, cy, r in P['tufts']]          # beside the clock the leaves are still
    grove(P, gust).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'strait')


if __name__ == '__main__':
    skies = {'clearing': [(y, hexc(colours('wa_sky', np.array(s)))) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False]['sky'], PLAN[False]['low'])[0:28, 32]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
