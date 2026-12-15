"""wichita-mountains-longhorns: longhorns rest by a small lake among the worn granite of the Wichita Mountains, Oklahoma.

The picture. Late afternoon at the end of May. Round old domes and heaps of pink granite boulders, scrub oak in their clefts, stand straight up out of green prairie round a small still lake that
mirrors them in broken level strokes. On the near shore a red and white longhorn lies in the grass, her horns wide; a dark brindle one stands side-on behind her, and a cream one with a red head drinks at
the water's edge. A collared lizard, turquoise with a yellow head and two black collars, stands on a boulder at the left. Orange-red paintbrush and yellow coreopsis grow round them.
The sun is low on the left: pink-gold on the granite, violet in its shade, soft slate and peach in the sky.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The cow looks at us, flicks an ear and chews. The lizard does two push-ups. She turns her head to it, horns swinging through three
poses, and one ring spreads from the drinking cow's muzzle. The lizard darts a few pixels, looks, turns and runs back. She flicks an ear, turns to us again and chews.

The face. Plain sky lies behind the clock and the date; low domes lie below row 28 and higher ones in the side columns. Nothing at x 10-54 above row 28 changes.

Ramps: the ok_* ones, the text pair and the helpers Tones, sky, swell, uncross, inks come from tallgrass_bison.py. New here: ok_wichita_granite (ok_granite in low sun, pinker), ok_wichita_lizard.

Helpers to copy: stone (one worn dome or boulder in flat planes), crack, oak, lake (a broken mirror between two shores), cloud, bloom with FLOWERS, ring; LYING with LYING_HEADS, STANDING, DRINKING, LIZARD.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wichita-mountains-longhorns'
FRAMES, SPEED = 48, 200
META = {"title": "Wichita Mountains", "category": "nature",
        "description": "Longhorns rest by a small lake among the worn pink granite of the Wichita Mountains in Oklahoma, a collared lizard "
                       "on a boulder. #oklahoma #longhorn #pixelart"}
# the day and sunset pair of the Oklahoma series, dark on pale: a prairie-green clock and an oxblood date
TEXT = ('#0B3A22', '#6A0E1C')

# Ramps: shadow .. full light, 11 steps (0-10). The ok_* ones are the opener's (tallgrass_bison.py).
pk.register_ramps({
    # sunrise and day sky: slate blue (0-1), soft blue (2-3), lilac (4), peach (5-6), soft gold (7-8), pale gold (9-10)
    'ok_sky': pk.make_ramp(['#587CB2', '#8CAACE', '#C6C0D4', '#F6C0A6', '#FFD090', '#FFEEB8']),
    # storm cloud: ink-slate shade (0-2), slate blue (3-4), lilac-grey (5), mauve (6), rose-peach (7-8), peach-lit top (9-10)
    'ok_storm': pk.make_ramp(['#1C2A4C', '#34486E', '#566C98', '#8C88B0', '#C69CAC', '#F6B898', '#FFE0B4']),
    # mist and far hills: slate (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'ok_mist': pk.make_ramp(['#5670A0', '#7E90BE', '#AAB0D4', '#D2C8DE', '#F2DAD2', '#FFF0D8']),
    # prairie and field green: blue-green shade (0-2), grass (3-5), fresh green (6-7), sun through it (8-10)
    'ok_prairie': pk.make_ramp(['#123A48', '#1B5E48', '#348444', '#70AC42', '#BCCE58', '#F6E896']),
    # river and puddle water: slate ink (0-2), slate blue (3-5), lilac (6), peach shine (7-8), gold (9-10)
    'ok_river': pk.make_ramp(['#1C2850', '#3A5080', '#6A80AC', '#A8A0BE', '#ECBCA4', '#FFE6B4']),
    # granite: violet shade (0-2), mauve-grey (3-4), pink-brown (5-6), warm stone (7-8), cream (9-10)
    'ok_granite': pk.make_ramp(['#2C2648', '#564868', '#866C7C', '#B89086', '#E0BA98', '#FCE8C0']),
    # woodland leaf and fern: blue shade (0-2), deep leaf (3-4), leaf (5-6), new leaf (7-8), lit edge (9-10)
    'ok_leaf': pk.make_ramp(['#0A263C', '#0F483C', '#1E7040', '#4C9C42', '#9EC850', '#ECEE98']),
    # dark umber coats: near black (0-1), dark umber (2-3), umber (4-5), brown (6), gold rim (7-8), bright rim (9-10)
    'ok_umber': pk.make_ramp(['#140C26', '#2E1C34', '#52302E', '#82502F', '#D8923E', '#FFD88C']),
    # rust coats: wine shade (0-2), rust (3-4), rust-orange (5-6), orange (7-8), pale edge (9-10)
    'ok_rust': pk.make_ramp(['#48183A', '#842C2C', '#C05222', '#EA8034', '#FCB05C', '#FFE0A4']),
    # white-painted concrete, boards and paint: slate-blue shade (0-2), blue-grey (3-5), lilac-white (6), cream (7-10)
    'ok_white': pk.make_ramp(['#44548A', '#7486B4', '#A6B2D0', '#D6D4DE', '#F8E6CE', '#FFF8E4']),
    # orange flowers (butterfly weed, paintbrush): rust (0-2), red-orange (3-4), orange (5-6), amber (7-8), pale (9-10)
    'ok_orange': pk.make_ramp(['#74242C', '#B83C1E', '#EE6418', '#FF9026', '#FFBE4A', '#FFE898']),
    # yellow flowers and a meadowlark's breast: bronze (0-1), ochre (2-3), gold (4-5), yellow (6-8), pale (9-10)
    'ok_gold': pk.make_ramp(['#6A3A28', '#A8641E', '#DC9614', '#FAC820', '#FFE45C', '#FFF6BC']),
    # cream flowers (wild indigo, yucca): olive shade (0-2), straw (3-5), cream (6-8), white (9-10)
    'ok_cream': pk.make_ramp(['#5C6450', '#989468', '#CCC08C', '#F0E2AC', '#FCF2CC', '#FFFCEC']),
    # weathered wood, posts, bark: violet-brown (0-2), brown (3-4), grey-tan (5-6), silver board (7-8), cream (9-10)
    'ok_wood': pk.make_ramp(['#22183C', '#46304C', '#70504E', '#9C7A66', '#CEB08E', '#F8E6C0']),
    # moss and mossy rock: blue-black (0-1), dark moss (2-3), moss (4-5), gold-green (6-8), light through it (9-10)
    'ok_moss': pk.make_ramp(['#14263E', '#234A40', '#466E36', '#7E943A', '#BEBC54', '#F2EA94']),
    # this design's own: the same granite in low sun, pinker: violet shade (0-2), plum-mauve (3-4), rose (5-6), pink-gold (7-8), cream (9-10)
    'ok_wichita_granite': pk.make_ramp(['#2A2650', '#54487A', '#8E688A', '#D08C86', '#F4B892', '#FFE8BC']),
    # this design's own: a collared lizard's back, deep teal (0-2), turquoise (3-6), pale mint (7-10)
    'ok_wichita_lizard': pk.make_ramp(['#0C3A50', '#0F6E7C', '#1CA898', '#4CD4AC', '#A8F0C8', '#F0FFE4']),
})
FINE = ('ok_sky',)                    # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.90, -0.44)                  # toward the sun: low on the left


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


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


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='ok_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def swell(T, line, foot, crest=7.4, low=3.4, ramp='ok_prairie', seed=0, deep=14, comb=1.6, folds=1.5, slope=0.36, long=9.0, thick=1.5):
    """One long open rise under a hand-laid crest (column, row), down to row `foot` (or a line of its own). Sunlit at the crest, it sinks to cool shade `deep` rows below; broad folds run
    down its flank, and the wind combs the grass on it into long bowed streaks. slope: rows a streak falls for each column (minus the other way); long, thick: the size of
    a streak in pixels, larger toward us. Returns the depth of each pixel below the crest."""
    d = YY - np.round(curve(line, XX))
    last = np.round(curve(foot, XX)) if isinstance(foot, (list, tuple)) else foot
    on = (d >= 0) & (YY <= last)
    fold = vn(XX - 1.2 * d * np.sign(slope), d * 0.30, 13.0, seed) - 0.5
    bow = YY - slope * XX + 1.5 * np.sin(XX / 8.0 + seed)
    streak = vn(XX / long, bow / thick, 1.0, seed + 5) - 0.5
    v = np.clip(d / deep, 0, 1) ** 0.8
    s = crest + (low - crest) * v + 2 * folds * fold * np.clip(d / 3, 0.3, 1) + 0.5 * (d < 1)
    T.put(on, ramp, whole(np.clip(whole(s, 1) + whole(comb * streak * np.clip(d / 3, 0.3, 1), 1), 0.6, 9.4), 2))
    return d


# ---- what is alive. Sprites by hand, the sun on their left.

# the red and white cow lying down, facing left, without her head. W V U white in sun, half shade and shade; R r d red
LYING = ['.......RRRR.............',
         '.....RRRRRRRWWWWRRR.....',
         '....RRRRRrWWWWWWRRRRR...',
         '...WRRRrrWWRRWWRRrrrrr..',
         '..WWRrrrrWVRRrVVrrrrrrd.',
         '..WWVrrrVVVVrrrVVrrrrddd',
         '.WWVVVVVVVVVVrrVUrrrrddd',
         '.WVVVVVUVVVVVVVUUUrrrddU',
         '.WVVVUUUVVUUUVUUUVVVrUUU',
         '..VVUUddUUUUUUUUVVVVVUUU',
         '.WWVVVVVd.dddddWWVVVVVUd',
         'rrdddddd.......ddddUUdd.']
# her head, each pose with the place of its first column and row on the body. h g horn and its shaded side, e ear, k eye, p q n muzzle
LYING_HEADS = {
    'front': (-5, -6, ['hh..............h',
                       '.hh............hh',
                       '.hhh..........hhg',
                       '..hhhh..RR..hhhg.',
                       '....ghhhRRhhhgg..',
                       '...eeerRRRrreee..',
                       '....e.RRWWrr.e...',
                       '......kRWWrk.....',
                       '......RRWVrd.....',
                       '.......RWVr......',
                       '.......PPPQ......',
                       '.......NPQN......',
                       '........QQ.......']),
    'turn': (-6, -6, ['.h.............h.',
                      'hh.............hh',
                      'hhh............hh',
                      '.hhhh..RR....hhhg',
                      '...ghhRRRhhhhhg..',
                      '....eRRRRrreee...',
                      '.....RWRRrr.ee...',
                      '.....kWRrkr......',
                      '.....WWRrrd......',
                      '....WWRRrd.......',
                      '...PPPRrd........',
                      '...NPQrd.........',
                      '....QQ...........']),
    'side': (-6, -5, ['...h......h......',
                      '..hh......hh.....',
                      '..hhh....hhh.....',
                      '...ghh.hhhg......',
                      '.....gRhhg.......',
                      '.....RRRReee.....',
                      '....WRkRRRee.....',
                      '...WWRRRRrr......',
                      '..WWRRRrrrr......',
                      '.PPWRRrrrd.......',
                      '.NPQrrrd.........',
                      '..QQ.............']),
}
# the dark brindle cow standing, facing right, without her head. The letters j .. s are steps 0 .. 9 of ok_umber, t u T her rust streaks
STANDING = ['..qpppooooooo......',
            '.qpooonoooonoooooo.',
            '.oonotnnnotnnnotnoo',
            '.nnntnnnntnnnnunnno',
            '.nntnnmntunnmunntnn',
            '.mnmmmmumnmmmmmtmn.',
            '.mmmmmmmmmmmmmmmnn.',
            '.mnmmmllmmmmmmmmn..',
            '.m.nmm.llllll.nmm..',
            '.l.nml.......l.nml.',
            '.l.nm.l......l.nm..',
            '.l.om.l.......lnm..',
            '.l.om..l......lnm..',
            '...nm..l......lnm..',
            '...nm..l......lnm..',
            '...mm..k......kmm..']
STANDING_HEAD = (12, -7, ['h..............h',
                          'hh............hh',
                          '.hh...........hh',
                          '.hhhh......hhhg.',
                          '...ghhhTTohhgg..',
                          '....e.oTTo......',
                          '....eeTooknoo...',
                          '.....nToonnooo..',
                          '.....nnnnnnnoPP.',
                          '......nmnnnnPPP.',
                          '.......mmmmnnPN.',
                          '.........mm.QQ..'])
# the cream cow at the water, small, with a red head, facing right and drinking
DRINKING = ['...........h.....h',
            '..XXXXXXX..hh...hh',
            '.XXXXXXXXXX.hhThhg',
            'XXXXXXYXXXXXXTTTe.',
            'YXXXXYYYXXXXXTTT..',
            'Y.YYYYYYYYXX.TTt..',
            'Y.YYYYYYYY...TTt..',
            '..YZ...YZ....PP...',
            '..Y.Z..Y.Z........',
            '..Y.Z..Y.Z........']
COATS = {'lying': dict(W=('ok_white', 8.2), V=('ok_white', 6.6), U=('ok_white', 4.6), R=('ok_rust', 4.4), r=('ok_rust', 3.2), d=('ok_rust', 1.8)),
         'standing': inks('ok_umber', 0.7, T=('ok_rust', 4.6), t=('ok_rust', 3.5), u=('ok_rust', 2.7)),
         'drinking': dict(X=('ok_cream', 7.0), Y=('ok_cream', 5.0), Z=('ok_granite', 3.4), T=('ok_rust', 4.0), t=('ok_rust', 2.6))}
HORNS = dict(h=('ok_cream', 8.6), g=('ok_cream', 5.4), e=('ok_rust', 2.6), k=('ok_umber', 0.3))
MUZZLE = dict(P=('ok_wichita_granite', 7.4), Q=('ok_wichita_granite', 5.6), N=('ok_wichita_granite', 2.2))
# the collared lizard facing right: s t u turquoise from shade to sun, y head, k its two black collars, i eye, o legs
LIZARD = {
    'up': ['..........yy.',
           '........kyyiy',
           '......tktyyy.',
           '....uutktt...',
           'ssstuttttoo..',
           '....o.....o..',
           '...oo....oo..'],
    'down': ['.............',
             '.............',
             '..........yy.',
             '....uuuktyyiy',
             'sssttttktkyy.',
             '...oo...oo...',
             '..oo.....oo..'],
    'run': ['.............',
            '..........yy.',
            '.......tkyyiy',
            '...uuutktkyy.',
            '.stttttto....',
            's...o....oo..',
            '.....oo......'],
}
LIZARD_INKS = dict(t=('ok_wichita_lizard', 4.8), s=('ok_wichita_lizard', 3.4), u=('ok_wichita_lizard', 6.4), y=('ok_gold', 7.4), k=('ok_umber', 0.6), i=('ok_umber', 0.2), o=('ok_wichita_lizard', 2.0))


# ---- the land

def stone(T, x, y, rx, ry, lean=0.0, top=7.6, low=2.4, square=2.5, seed=0, ramp='ok_wichita_granite', seam=1.6, only=None):
    """One worn granite dome or boulder: a rounded solid lit from the sun's side in whole steps, so that its planes stay flat, over a darker seam where it meets what lies behind it.
    (x, y) its middle, rx, ry its half width and height, lean: columns its top tips to the right for each row."""
    u, v = (XX - x + lean * (YY - y)) / rx, (YY - y) / ry
    wob = 1 + 0.10 * (vn(XX, YY, 3.0, seed) - 0.5)
    r = (np.abs(u) ** square + np.abs(v) ** square) / wob
    on = r <= 1
    if only is not None:
        on &= only
    if seam:
        near = (np.abs(u * rx / (rx + 1)) ** square + np.abs(v * ry / (ry + 1)) ** square) / wob <= 1
        dark = near & ~on & (T.step >= 0) & (T.name == T.index(ramp))
        T.step[dark] = np.clip(T.step[dark] - seam, 0.6, 10)
    n = np.sqrt(np.clip(1 - np.clip(u * u + v * v, 0, 1), 0, 1))
    light = -0.74 * u - 0.50 * v + 0.30 * n
    s = np.where(light > 0.62, top, np.where(light > 0.30, top - 1, np.where(light > 0.02, top - 2.4, np.where(light > -0.34, low + 1, low))))
    s = s + 0.9 * (vn(XX, YY * 1.4, 3.0, seed + 30) > 0.80) - 0.9 * (vn(XX, YY * 1.4, 2.6, seed + 60) > 0.86)
    T.put(on, ramp, whole(np.clip(s, 0.6, 9.4)))
    return on


def crack(T, pts, deep=2.2, ramp='ok_wichita_granite'):
    """A joint in the rock along (x, row) points: one pixel a row, a few steps darker, its sunny lip a step lighter."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for i in range(int(max(abs(x1 - x0), abs(y1 - y0))) + 1):
            t = i / max(1, max(abs(x1 - x0), abs(y1 - y0)))
            x, y = int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t))
            if 0 <= x < N and 0 <= y < N and T.name[y, x] == T.index(ramp):
                T.step[y, x] = max(0.8, T.step[y, x] - deep)


def oak(T, x, y, rx, ry, step=3.0, seed=0):
    """A clump of scrub oak: a low ragged round of leaf, lit on the sun's side."""
    u, v = (XX - x) / rx, (YY - y) / ry
    on = np.hypot(u, v) <= 0.84 + 0.5 * (vn(XX, YY, 1.6, seed) - 0.3)
    T.put(on, 'ok_leaf', whole(np.clip(step + 1.9 * (-0.7 * u - 0.7 * v) + 1.2 * (vn(XX, YY, 1.5, seed + 9) - 0.5), 0.8, 8)))


def lake(T, src, far, near, dark=(), calm=None, seed=4):
    """Still water between two hand-laid shores (column, row), far and near. What stands above is turned over about the far shore on the water's own ramp, then broken into level strokes: pairs of
    columns share a tone, every second row slips sideways, more toward us. dark: (x, row, half width, half height, steps) where the water lies in shade, so that pale horns and coats stand out;
    calm: (x, row, half width, half height) of plain water, where a ring will show."""
    a, b = np.round(curve(far, XX)), np.round(curve(near, XX))
    on, d = (YY >= a) & (YY <= b), YY - a
    slip = np.round((0.6 + d / 5) * np.where(YY % 2 == 0, 1, -1) * (0.6 + 0.8 * vn(YY, 0 * YY, 1.0, seed)))
    col = np.clip(XX + slip, 0, N - 1).astype(int)
    up = np.clip(a - 1 - np.round(d * 1.9), 0, N - 1).astype(int)
    g = src @ np.array([0.299, 0.587, 0.114]) / 255
    g = (g + np.roll(g, 1, 1) + np.roll(g, -1, 1)) / 3
    s = 4.9 + 8.5 * (g[up, col] - 0.62)
    stroke = vn(XX / 5.0, YY * 1.0, 1.0, seed + 2)
    s = s + 1.5 * (stroke > 0.72) - 1.2 * (stroke < 0.24)
    for x, y, rx, ry, steps in dark:
        s = s - steps * (np.hypot((XX - x) / rx, (YY - y) / ry) < 0.8 + 0.4 * vn(XX / 4, YY, 1.0, seed + 7))
    if calm:
        x, y, rx, ry = calm
        s = np.where((np.hypot((XX - x) / rx, (YY - y) / ry) < 1) & (d > 1), 3.4 + 1.0 * (stroke > 0.62), s)
    s = s - 1.6 * (d < 1)
    T.put(on, 'ok_river', whole(np.clip(s, 1.2, 8)))


def cloud(T, lobes, base, lit=8.4, low=5.4):
    """A soft low cloud: a few broad unlike lobes (x, row, half width, half height) over one level base, peach on the sun's side and lilac-grey below."""
    for i, (x, y, rx, ry) in enumerate(lobes):
        u, v = (XX - x) / rx, (YY - y) / ry
        on = (u * u + v * v <= 1 + 0.2 * (vn(XX, YY, 2.5, i) - 0.5)) & (YY <= base)
        s = np.where(-0.55 * u - 0.75 * v > 0.42, lit, np.where(-0.55 * u - 0.75 * v > -0.12, (lit + low) / 2, low))
        T.put(on, 'ok_storm', whole(s))


FLOWERS = {
    # Indian paintbrush: ragged orange-red spikes of unlike height, two to a clump with green between (one solid tuft is a flame); coreopsis: notched yellow rays round a dark heart
    'brush': ('ok_orange', ['..o....', '.op....', '.nno.o.', 'onn.op.', '.mno.no', 'onm.nn.', '.ml..mo', '..g.gm.', '..gGg..']),
    'brush_small': ('ok_orange', ['.o...', 'on..o', '.no.n', 'nm.no', '.l.m.', '.gGg.']),
    'core': ('ok_gold', ['.rq.q', 'rqcpq', '.pcq.', 'q.op.', '..g..', '..gG.']),
    'core_small': ('ok_gold', ['rq.', 'qcp', '.po', '.g.']),
}


def bloom(T, kind, x, foot, flip=False):
    """One near flower with its last row at `foot` and a soft dark rim round it."""
    ramp, rows = FLOWERS[kind]
    px = {(x + i, foot - len(rows) + 1 + j): ch for j, row in enumerate(rows) for i, ch in enumerate(row[::-1] if flip else row) if ch != '.'}
    for (a, b), ch in px.items():
        for q in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
            if q not in px and 0 <= q[0] < N and 0 <= q[1] < N and T.name[q[1], q[0]] == T.index('ok_prairie') and ch not in 'gG':
                T.dot(*q, 'ok_prairie', 1.8)
    key = inks(ramp, -0.4 if ramp == 'ok_orange' else 0.0, g=('ok_prairie', 5.0), G=('ok_prairie', 6.4), c=('ok_rust', 2.0))
    for (a, b), ch in px.items():
        T.dot(a, b, *key[ch])


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.2), (6, 2.2), (11, 3.8), (16, 5.4), (24, 7.2)], glow=(0, 24, 34, 1.2, 0.4),
        cloud=[([(50, 12, 13, 3), (45, 9.5, 7, 4), (56, 10, 5, 3)], 12), ([(64, 5, 9, 2.4)], 5)],
        far=[(30, 22), (40, 19), (50, 17.6), (58, 19), (64, 18)],
        stones=[(63, 30, 11, 11, 0, 7, 3, 2.2, 1), (42, 31, 11, 13, 0.1, 7, 2.8, 2.3, 4), (17, 34, 19, 27, -0.1, 7.6, 2.8, 2.1, 2), (29, 31, 9, 15, -0.1, 7.2, 2.6, 2.4, 12), (-1, 30, 11, 15, 0, 7.4, 3, 2.3, 3),
                (53, 30, 7, 8, 0, 7.6, 2.6, 2.4, 14), (36, 29, 5, 6, 0.2, 7.6, 2.6, 2.6, 5), (10, 28, 6, 7, 0, 7.6, 2.4, 2.6, 6), (46, 29, 4, 4, -0.2, 7.8, 2.4, 2.8, 7), (22, 28, 5, 5, 0.2, 8, 2.4, 2.8, 8),
                (61, 29, 5, 4, 0, 7.8, 2.4, 2.6, 9), (3, 29, 4, 3, 0, 8, 2.4, 2.8, 10), (30, 30, 3.4, 2.6, 0, 8, 2.4, 2.8, 11), (17, 30, 3, 2, 0, 7.6, 2.4, 2.8, 15)],
        cracks=[[(19, 9), (21, 13), (21, 19)], [(8, 14), (6, 19)]],
        oaks=[(22.5, 20, 2.6, 2.4, 2.6, 5), (14, 25, 3, 2.4, 3, 3), (40, 28, 4, 3, 3, 2), (51, 26.5, 4.4, 3.6, 1.8, 6), (58, 28, 5, 3, 1.6, 7), (63, 25.5, 3, 4, 1.6, 9), (26, 29, 3, 2, 2.6, 8)],
        shore=[(-1, 31), (10, 30.4), (22, 31), (36, 30.4), (50, 31), (64, 30.6)],
        water=[(-1, 32), (8, 31.6), (20, 33), (34, 32), (46, 33), (56, 32), (64, 34)], near=[(0, 39), (9, 40), (15, 42), (26, 43), (38, 42), (50, 41), (64, 39)],
        dark=[(15, 37, 13, 5, 1.6), (54, 34, 12, 3, 1.4)],
        rocks=[(33, 32.4, 3, 1.8, 0, 7.8, 2.6, 2.8, 40), (5, 32, 2.6, 1.4, 0, 7.6, 2.6, 2.8, 41)],
        boulder=[(24, 65, 4, 5, 0, 7.4, 2.4, 2.8, 22), (8.5, 62, 16.5, 11.6, -0.1, 7.8, 2.4, 3.4, 20)], boulder_cracks=[[(2, 56), (4, 60), (3, 63)]],
        shade=[(60, 48, 9, 1.4), (53, 58, 9, 2.0), (33, 43.6, 12, 3.2)],
        specks=[(20, 45), (22, 47), (56, 47), (59, 50), (62, 48), (55, 52)],
        blooms=[('brush', 22, 62, 0), ('core_small', 28, 64, 0), ('brush_small', 33, 64, 1), ('core_small', 42, 64, 0), ('brush', 57, 61, 1),
                ('core', 52, 65, 1), ('brush_small', 60, 65, 0), ('core_small', 60, 52, 0)],
        standing=(35, 47), drinking=(0, 42), lying=(30, 58), lizard=(2, 52), crest=6.2, ring=(15, 39.4), calm=(17, 39, 13, 4)),
    False: dict(
        sky=[(0, 1.7), (12, 1.75), (19, 2.25), (24, 3.6), (28, 5.2), (34, 6.4)], glow=(0, 32, 30, 1.0, 0.34),
        cloud=[([(60, 9, 6, 2.4), (63, 7, 4, 3)], 9)],
        far=[(0, 32), (24, 32), (36, 30.6), (48, 32), (64, 31)],
        stones=[(62, 38, 10, 17, 0, 7, 3, 2.1, 1), (42, 39, 9, 11.5, 0, 7, 2.8, 2.1, 4), (4, 40, 12, 24.5, -0.03, 7.2, 2.8, 1.75, 2), (21, 39, 8, 9.6, -0.1, 7, 2.6, 2.1, 12), (31, 38, 5, 5, 0, 7.4, 2.6, 2.2, 5),
                (53, 37, 6, 6, 0, 7.8, 2.6, 2.2, 14), (13, 36, 5, 5, 0, 7.8, 2.4, 2.4, 6), (3, 36, 5, 5, 0, 8, 2.4, 2.4, 3), (26, 36, 3.4, 3, 0.2, 8, 2.4, 2.5, 8), (36, 36, 4, 3, -0.2, 7.8, 2.4, 2.5, 7)],
        cracks=[[(8, 18), (9, 23), (8, 28)]],
        oaks=[(13, 30.6, 2.2, 2, 2.6, 5), (18, 34.4, 3, 2, 3, 3), (33, 33.6, 3.4, 2.4, 3, 2), (51, 32.6, 4.4, 3.6, 1.8, 6), (58, 34, 5, 3, 1.6, 7), (63, 31.5, 3, 4, 1.6, 9)],
        shore=[(-1, 36.4), (10, 36), (22, 36.6), (36, 36), (50, 36.4), (64, 36)],
        water=[(-1, 37.4), (8, 37), (20, 38.4), (34, 37.4), (46, 38.4), (56, 37.4), (64, 39.4)], near=[(0, 44), (9, 45), (15, 47), (26, 48), (38, 47), (50, 46), (64, 44)],
        dark=[(15, 42, 13, 5, 1.6), (54, 39, 12, 3, 1.4)],
        rocks=[(31, 38, 3, 1.8, 0, 7.8, 2.6, 2.8, 40), (5, 37.4, 2.6, 1.4, 0, 7.6, 2.6, 2.8, 41)],
        boulder=[(24, 69, 4, 5, 0, 7.4, 2.4, 2.8, 22), (8.5, 67, 16.5, 11.6, -0.1, 7.2, 2.4, 3.4, 20)], boulder_cracks=[[(2, 61), (4, 63)]],
        shade=[(60, 53, 9, 1.4), (53, 62.4, 9, 2.0), (33, 48.4, 12, 3.2)],
        specks=[(20, 50), (22, 52), (56, 52), (59, 54), (62, 52), (55, 56)],
        blooms=[('brush', 22, 64, 0), ('brush', 57, 64, 1), ('core_small', 60, 56, 0), ('brush_small', 60, 50, 1)],
        standing=(35, 52), drinking=(0, 47), lying=(30, 62), lizard=(2, 57), crest=5.4, ring=(15, 44.4), calm=(17, 44, 13, 4)),
}
_STILL = {}

# what happens at each pose; nothing named: the cow looks at us, the lizard stands with its front raised
HEAD_WAY = {11: 'turn', **{p: 'side' for p in range(12, 22)}, 22: 'turn'}
CHEW = {5, 7, 9, 15, 17, 25, 27}
EAR = {3, 19}
LIZARD_WAY = {6: (0, 'down'), 8: (0, 'down'), 13: (2, 'run'), 14: (3, 'run'), 15: (4, 'up'), 16: (4, 'up'), 17: (4, 'up'), 18: (4, 'up'), 19: (4, 'back'), 20: (3, 'back_run'), 21: (1, 'back_run'), 22: (0, 'back'),
              23: (0, 'back')}
RING = range(11, 21)


def head_of(pose, chew, ear):
    """The lying cow's head in a pose: her jaw slips a pixel as she chews, and one ear lifts as it flicks."""
    x, y, rows = LYING_HEADS[pose]
    rows = list(rows)
    if chew:
        jaw = 3 if pose != 'side' else 2
        way = 1
        rows[-jaw:] = ['.' * way + r[:-way] for r in rows[-jaw:]]
    if ear:
        j = max(j for j, r in enumerate(rows) if 'e' in r)
        i = max(i for r in rows for i, ch in enumerate(r) if ch == 'e')
        rows[j] = ''.join('.' if ch == 'e' and i > 8 else ch for i, ch in enumerate(rows[j]))
        rows[j - 2] = rows[j - 2][:i] + 'e' + rows[j - 2][i + 1:]
    return x, y, rows


def still(art):
    if art in _STILL:
        return _STILL[art]
    P, A = PLAN[art], Tones()
    sky(A, P['sky'], P['glow'])
    for lobes, base in P['cloud']:
        cloud(A, lobes, base)
    A.put(YY >= np.round(curve(P['far'], XX)), 'ok_mist', whole(4 - 1.0 * (vn(XX, YY, 4.0, 3) > 0.55)))
    for q in P['stones']:
        stone(A, *q)
    for q in P['cracks']:
        crack(A, q)
    for q in P['oaks']:
        oak(A, *q)
    A.put(YY >= np.round(curve(P['shore'], XX)), 'ok_prairie', whole(4.4 + 1.2 * (vn(XX, YY, 3.0, 8) > 0.5)))
    im = np.zeros((N, N, 3))
    A.lay(im)
    L = Tones()
    lake(L, im, P['water'], P['near'], P['dark'], P['calm'])
    for q in P['rocks']:
        stone(L, *q)
    B = Tones()
    swell(B, P['near'], 64, crest=P['crest'], low=2.4, deep=18, seed=7, slope=-0.3, long=10, thick=1.8)
    for x, y, rx, ry in P['shade']:
        B.put(np.hypot((XX - x) / rx, (YY - y) / ry) < 0.8 + 0.4 * vn(XX, YY, 2.4, 9), 'ok_prairie', 1.8)
    for q in P['boulder']:
        stone(B, *q)
    for q in P['boulder_cracks']:
        crack(B, q)
    for i, (x, y) in enumerate(P['specks']):                 # far blooms, one by one at unlike distances
        B.dot(x, y, 'ok_gold' if i % 3 else 'ok_orange', 6.5 - i % 2)
        B.dot(x, y + 1, 'ok_prairie', 2)
    for q in P['blooms']:
        bloom(B, *q)
    uncross(A, 9)
    uncross(L, 9)
    uncross(B, 9)
    L.lay(im)
    B.lay(im)
    _STILL[art] = im, L, B
    return _STILL[art]


def ring(L, B, p, at):
    """The steps one ring adds to the water at pose p: two open arcs of a flat ellipse that grow from the drinking cow's muzzle and fade."""
    lift = np.zeros((N, N))
    if p in RING:
        r = 1.6 + 1.0 * (p - RING[0])
        for t in np.linspace(0, 2 * math.pi, 240):
            x, y = int(round(at[0] + r * math.cos(t))), int(round(at[1] + 0.34 * r * math.sin(t)))
            open_ = abs(math.sin(t)) < 0.62 or 2.2 < t < 2.6  # the gaps that keep it from closing into a hoop
            if not open_ and 0 <= x < N and 0 <= y < N and B.step[y, x] < 0:
                lift[y, x] = max(0, 6.6 - 0.16 * (p - RING[0]) - L.step[y, x])
    return lift


def frame_at(p, art):
    P = PLAN[art]
    still_, L, B = still(art)
    im = still_.copy()
    L.lay(im, ring(L, B, p, P['ring']), ('ok_river',))
    B.lay(im)
    C = Tones()
    for who, body, head in (('drinking', DRINKING, None), ('standing', STANDING, STANDING_HEAD), ('lying', LYING, head_of(HEAD_WAY.get(p, 'front'), p in CHEW, p in EAR))):
        key = dict(COATS[who], **HORNS, **MUZZLE)
        x, f = P[who]
        C.sprite(body, x, f, key)
        if head:
            C.sprite(head[2], x + head[0], f - len(body) + head[1] + len(head[2]), key)
    go, pose = LIZARD_WAY.get(p, (0, 'up'))
    x, f = P['lizard']
    flip = pose.startswith('back')
    C.sprite(LIZARD['run' if pose.endswith('run') else pose if pose in LIZARD else 'up'], x + go, f, LIZARD_INKS, flip=flip)
    C.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'longhorns')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('ok_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
