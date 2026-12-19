"""portland-head-surf: surf climbing dark ledges below a white lighthouse, in the Maine series on a 64x64 LED panel.

The picture. A plain white tower with a black lantern stands beside the keeper's house, white with a red roof, on a headland of dark slate whose tilted, split layers step down to the sea. The morning sun is low on the
right: it catches the tower's side, the gable and the broken end of every ledge. A small sloop leans to the wind offshore, under a clear salt-blue sky, and beach roses flower in the near corner.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). At frame 0 the fan of surf stands at its height. It thins, falls and runs back down the ledges in white threads; far out a green swell
gathers, comes in aslant with the light showing through it, whitens along its lip and bursts up the rock again. The sloop goes about, runs out on the other tack and comes back in; the roses nod once.

The face. Tower and house stand in the left column, clear of the digits, and the horizon lies twelve rows lower. Nothing at x 10-54 above row 28 changes.

How it is made. LAYERS is the rock, each layer's sunlit end laid by hand, placed for either version by PLAN's `place`; WAVE the swell at key poses; REACH the fan's outline by angle, grown and worn away by GROWN and WORN;
THREADS the water running back."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'portland-head-surf'
FRAMES, SPEED = 48, 200
META = {"title": "Portland Head", "category": "nature",
        "description": "Green surf bursts up dark ledges below a white lighthouse and its red-roofed house at Portland Head, a sloop heeling past and beach roses in front, in Maine. "
                       "#maine #lighthouse #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sea blue and a date in lobster red
TEXT = ('#0C2450', '#5C0A2A')

# The series' ramps, as its opener (lobster_boat_dawn.py) set them, and this design's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # salt-blue morning sky: salt blue (0-2), clear blue (3-4), pale blue (5-6), silver (7-8), cream (9-10)
    'me_morning': pk.make_ramp(['#2F6AB8', '#5592D6', '#86B8EA', '#B6D8F2', '#DDEBF0', '#FFF6E0']),
    # deep Atlantic water and the sun's path on it: deep blue-green (0-2), blue-green (3-5), pale aqua (6-7), rose (8), butter gold (9-10)
    'me_sea': pk.make_ramp(['#07283F', '#0D4A68', '#20748C', '#62AABA', '#F2C8B2', '#FFE492']),
    # green surf: deep green (0-2), sea green (3-5), light through a wave (6-7), foam (8-10)
    'me_surf': pk.make_ramp(['#0A3A4C', '#126460', '#2A9A80', '#72CCA4', '#BCECCC', '#F8FFF0']),
    # foam and spray: blue shade (0-2), pale blue (3-4), pale aqua (5-6), white (7-10)
    'me_foam': pk.make_ramp(['#4A7CB0', '#7CAED0', '#ACD4E4', '#D4ECF0', '#F4F8F4', '#FFFFFA']),
    # dark wet ledge rock: ink (0-1), slate blue (2-4), blue grey (5-6), wet shine (7-10)
    'me_ledge': pk.make_ramp(['#101A38', '#232F54', '#3E4A74', '#6670A0', '#9CA2C8', '#E4DCE6']),
    # spruce: ink blue (0-1), blue spruce (2-3), spruce green (4-5), light green (6-7), sunlit tips (8-10)
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    # birch and maple leaf: blue shade (0-1), deep green (2-3), leaf green (4-5), yellow green (6-7), sunlit (8-10)
    'me_leaf': pk.make_ramp(['#0C3A4C', '#1A6C58', '#44A048', '#94CC4C', '#DCEA74', '#FFFAC0']),
    # fern, meadow and blueberry leaf: blue shade (0-1), blue green (2-3), fern green (4-5), fresh green (6-7), sunlit (8-10)
    'me_meadow': pk.make_ramp(['#103250', '#175C5C', '#2E8C5C', '#6CBA68', '#BCDC84', '#FAF4B4']),
    # ripe blueberries, and denim or any blue cloth: ink (0-1), deep blue (2-3), blue (4-5), powder blue (6-8), bloom (9-10)
    'me_berry': pk.make_ramp(['#161C4A', '#2A3A80', '#4860B4', '#7C94D6', '#B4C8EE', '#EEF0FA']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-5), lilac white (6-7), warm white (8-10)
    'me_white': pk.make_ramp(['#3E5CA0', '#6E90C8', '#A4BEE4', '#D2DCF0', '#FFF0DC', '#FFFEF6']),
    # red and coral paint: wine (0-1), dark red (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'me_red': pk.make_ramp(['#3A0E34', '#7C1A3C', '#C42C34', '#F0543E', '#FF9A78', '#FFDCC0']),
    # lamps and lit windows, and whatever stands in lamplight: night blue (0-1), plum (2), brick rose (3-4), orange (5-6), butter (7-8), cream (9-10)
    'me_lamp': pk.make_ramp(['#1C2258', '#5A3068', '#BC5850', '#FF9C38', '#FFD66C', '#FFF6D0']),
    # sail canvas: violet shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'me_canvas': pk.make_ramp(['#5A5C96', '#8C88B8', '#C4B4CC', '#EED2C4', '#FFEACC', '#FFFBEE']),
    # gull and loon, black and white: black (0-1), slate (2-4), back of a gull (5-6), pale grey (7-8), white (9-10)
    'me_gull': pk.make_ramp(['#0A1024', '#2A3450', '#5C6C90', '#98A8C8', '#D4DCEA', '#FFFFFA']),
    # dark slate ledge with the low sun on it: ink (0-1), slate (2-4), mauve grey (5-6), warm stone (7-8), sunlit edge (9-10)
    'me_portland_ledge': pk.make_ramp(['#0E1734', '#22304F', '#414C6C', '#786E7C', '#CCA07A', '#FFE4AE']),
    # beach rose: plum (0-1), magenta (2-3), rose pink (4-6), pale pink (7-8), lit petal (9-10)
    'me_portland_rose': pk.make_ramp(['#4C1446', '#982468', '#E04A90', '#FA86B2', '#FFC0D0', '#FFF0EE']),
})
FINE = ('me_morning',)          # ramps laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


def sea(T, top, p=0, far=5.0, near=1.4, lift=0.8, ramp='me_sea', seed=2, on=None):
    """Open water from the horizon `top`: one ramp from `far` to `near`, with long low swells that draw together toward the horizon and roll one place nearer in a loop."""
    q = np.clip(YY - top, 0, None)
    deep = 5.2 * np.log(q / 3.0 + 1)
    wander = 1.5 * (vn(XX / 9.0, YY / 2.2, 1.0, seed) - 0.5) + 0.5 * (vn(XX / 3.0, YY, 1.0, seed + 1) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.62 + wander * 0.55 - p / BEATS))
    s = np.interp(q, [0, 3, 12, N - top], [far, far - 0.9, (far + near) / 2 - 0.3, near]) + lift * np.where(roll > 0.45, 1, np.where(roll < -0.5, -0.8, 0))
    T.put((YY >= top) if on is None else on, ramp, whole(s, 2))


# ---- the still picture: tower, house, ledges, roses

def span(x0, x1, y0, y1):
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


# the lantern: k black iron, K its sunlit edge, g lamp, G its bright side, s the shaded neck under the gallery
LANTERN = {True: ['...kK...',
                  '..kkkK..',
                  '.kkkkkK.',
                  '..kgGK..',
                  '..kgGK..',
                  '..kgGK..',
                  'kkkkkkKK',
                  '.kkkkkK.',
                  '.kkkkkK.'],
           False: ['..kK..',
                   '.kkkK.',
                   '..gG..',
                   '..gG..',
                   'kkkkKK',
                   '.kkkK.']}
IRON = dict(k=('me_ledge', 0.6), K=('me_ledge', 4.6), g=('me_lamp', 7.4), G=('me_lamp', 9.4))


def tower(T, P):
    """The plain white tower: three flat faces, blue shade on the left, lilac white in the middle, the morning sun on the right; its outline steps out on different rows on the two sides."""
    y0, y1 = P['rows']
    left, right = np.zeros((N, N)), np.zeros((N, N))
    for edge, at in ((left, P['left']), (right, P['right'])):
        for row, x in at:
            edge[YY >= row] = x
    wide = right - left + 1
    on = (YY >= y0) & (YY <= y1) & (XX >= left) & (XX <= right)
    q, r = np.round(left + 0.3 * wide), np.round(left + 0.66 * wide)
    T.put(on, 'me_white', np.where(XX < q, 2.6, np.where(XX < r, 6.2, 9.0)))
    for x, y in P['slits']:
        T.put(span(x, x, y, y + 1), 'me_ledge', 2.0)
    x, y = P['lantern']
    rows = LANTERN[P['big']]
    T.sprite(rows, x, y + len(rows) - 1, IRON)


# the keeper's house: r roof, R its sunlit edge, d its shaded foot, c chimney, C its sunny side, W sunlit gable, w shaded front, v shade under the eaves, g window
HOUSE = {True: ['......cC..........',
                '......cC..........',
                'qrrrrrrrrrrR......',
                'rrrrrrrrrrrWR.....',
                'rrrrrrrrrrWWWR....',
                'rrrrrrrrrWWgWWR...',
                'rrrrrrrrWWWgWWWR..',
                'ddddddddWWWWWWWWRR',
                'vvvvvvvWWWWWWWWWW.',
                'wgwwwgwWWgWWWggWW.',
                'wgwwwgwWWgWWWggWW.',
                'wwwwwwwWWWWWWWWWW.'],
         False: ['.cC.......',
                 '.cC.......',
                 'rrrrrR....',
                 'rrrrrWR...',
                 'rrrrWWWR..',
                 'rrrWWgWWR.',
                 'dddWWgWWWR',
                 'vvWWWWWWW.',
                 'wgWWWWggW.',
                 'wgWWWWggW.',
                 'wwWWWWWWW.']}
PAINT = dict(q=('me_red', 4.0), r=('me_red', 4.0), R=('me_red', 6.6), d=('me_red', 2.6), c=('me_red', 1.6), C=('me_red', 4.6), W=('me_white', 8.2), w=('me_white', 3.6), v=('me_white', 2.0), g=('me_ledge', 2.4))
LINK = ['rrrr', 'dddd', 'WWWW', 'WgWW', 'WWWW']


# the ledges, top layer first: (the sunlit end of its top edge (column, row), rows it falls away per column going inland, depth of its broken end, joints (columns inland from the end, how many rows deep),
# thin bedding lines (rows below the top, from, to in columns inland))
LAYERS = [((13, 26.0), 0.40, 4, ((7, 9),), ()),
          ((25, 28.6), 0.40, 4, ((12, 6),), ((2, 3, 9),)),
          ((31, 31.0), 0.37, 8, ((9, 8), (24, 7)), ((4, 12, 21),)),
          ((36, 37.6), 0.38, 4, ((17, 3),), ()),
          ((40, 40.8), 0.36, 9, ((6, 5), (20, 9)), ((5, 9, 18), (4, 24, 32))),
          ((45, 47.8), 0.35, 4, ((13, 3), (30, 3)), ()),
          ((49, 51.0), 0.34, 12, ((11, 11), (27, 8)), ((5, 2, 9), (6, 14, 24)))]


def ledges(T, P, only=None):
    """Tilted, split layers of slate that step down to the sea, thick and thin by turns, each rising toward the water and broken off there: a thin top edge, dark planes parted by a few deep leaning joints, and a blunt
    end that takes the low sun."""
    ox, oy, kx, ky = P['place']
    for i, ((x1, y1), fall, deep, joints, beds) in enumerate(LAYERS):
        if only is not None and i != only:
            continue
        ex, ey, f = ox + kx * x1, oy + ky * y1, fall * ky / kx
        deep = deep * ky
        back = ex - XX                                                     # columns inland
        step = sum((back > kx * c).astype(float) * (1 if j % 2 == 0 else -1) for j, (c, _) in enumerate(joints))
        d = YY - np.round(ey + f * np.clip(back, 0, 99) + step)
        nose = np.array([0, 0, 0, 1, 1, 1, 0, 0, -1, -1, -1, 0, 0, 1])[np.clip(d, 0, 13).astype(int)]
        nose = nose if i % 2 else -nose
        on = (back + nose >= 0) & (d >= 0)
        near = np.clip(1 - back / 20, 0, 1)                                # more light toward the sea
        slab = np.zeros((N, N)) + sum((back + 0.45 * d > kx * c).astype(float) for c, _ in joints)
        face = np.array([2.6, 3.6, 2.0, 3.2])[((slab * 3 + i) % 4).astype(int)]
        s = np.where(d < 1, 4.6 + 2.0 * near, face + 0.5 * (d < 3) - 0.6 * (d > 0.6 * deep))
        T.put(on, ROCK, whole(s, 2))
        for r, a, b in beds:
            T.put(on & (d == round(r * ky)) & (back >= a * kx) & (back <= b * kx), ROCK, 1.0)
        for c, long in joints:
            at = np.floor(back + 0.45 * d - kx * c)
            T.put(on & (at == 0) & (d < long * ky), ROCK, 0.6)
            T.put(on & (at == 1) & (d > 0) & (d < long * ky - 1), ROCK, 4.4 + near)      # the sunny lip inland of each joint
        wide = (2.6 + 0.28 * deep) - 0.34 * d + np.array([0, 0.6, -0.4, 0.4])[np.clip(d, 0, 99).astype(int) % 4]
        end = on & (back + nose < wide) & (d < deep + 1)
        T.put(end, ROCK, np.where(d < 1, 9.2, 7.8 - 1.4 * (back + nose >= wide - 1.2) - 0.25 * np.floor(d / 2)))
        T.put(end & (d == np.round(0.55 * deep) + (back + nose > 1)) & (back + nose > 0) & (deep > 5), ROCK, 3.0)        # a bed's dark line across the end


ROCK = 'me_portland_ledge'


def still(art):
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
        T.put(YY < N, 'me_morning', whole(s, 4))
        for x, y, long in P['cirrus']:
            for q in range(x, x + long):
                if q < N:
                    T.dot(q, y, 'me_morning', T.step[y, q] + (1.25 if q in (x, x + long - 1) else 2.25))
        B = Tones()
        row, end = P['turf']
        B.put(span(0, end - 6, row, row + 7), ROCK, 1.6)
        ledges(B, P)
        gx, gy = P['house']
        h = HOUSE[art]
        turf(B, P)
        B.sprite(h, gx, gy, PAINT)
        if art:
            B.sprite(LINK, gx + 17, gy, PAINT)
        tower(B, P['tower'])
        F = Tones()
        ledges(F, P, len(LAYERS) - 1)
        _STILL[art] = T, B, F
    return _STILL[art]


def turf(T, P):
    """Short grass on the headland's top, hanging over the first ledge in uneven tongues."""
    row, end = P['turf']
    hang = np.round(1.2 + 3.4 * vn(XX, 0 * XX, 3.2, 8))
    top = row + np.round(np.clip((XX - end + 5) / 2.5, 0, 9))
    on = (XX <= end) & (YY >= top) & (YY <= top + hang * np.clip((end - XX) / 5, 0.2, 1))
    T.put(on, 'me_meadow', np.where(YY == top, 6.0, whole(3.4 + 1.6 * (vn(XX, YY, 2.0, 3) - 0.5), 1)))


SLOOP = ['..W..........',
         '..WW.........',
         '.jWWWw.......',
         '.jjWWWw......',
         '.jjjWWWw.....',
         '.jjj.WWWw....',
         'jjjj.WWWWw...',
         'jjjjj.WWWWw..',
         '.jjjj.WWWWWw.',
         '.......WWww..',
         'h......h...hh',
         '.hhhhhhhhhhH.',
         '..hhhhhHHHH..']
SLOOP_INK = dict(W=('me_canvas', 9.4), w=('me_canvas', 6.4), j=('me_canvas', 7.6), h=('me_berry', 2.0), H=('me_red', 3.4))


# coming about: half turned, then bow on
TURN = ['...W....',
        '...WW...',
        '..jWWw..',
        '..jWWw..',
        '.jjwWWw.',
        '.jjwWWw.',
        '.jjwWWWw',
        '.jjwWWWw',
        '.jjwWWWw',
        '....WWw.',
        '.h..h..h',
        '.hhhhhh.',
        '..hhhHH.']
BOW = ['...W...',
       '...Ww..',
       '...Ww..',
       '..jWw..',
       '..jWw..',
       '..jWWw.',
       '..jWWw.',
       '..jWWw.',
       '..jWWw.',
       '....w..',
       '.h...h.',
       '.hhhhh.',
       '..hHh..']


def sloop(T, P, k):
    """The sloop's short run: in from the right on one tack, about, and out again leaning the other way, a pixel a frame; out of sight while the wave comes in."""
    x, y = P['sloop']
    if k >= 33 or k < 4:
        T.sprite(SLOOP, x - (k - 48 if k >= 33 else k), y, SLOOP_INK)
    elif k < 6:
        T.sprite(TURN, x - 2, y, SLOOP_INK)
    elif k < 8:
        T.sprite(BOW, x - 1, y, SLOOP_INK)
    elif k < 10:
        T.sprite(TURN, x - 2, y, SLOOP_INK, flip=True)
    else:
        T.sprite(SLOOP, x - 4 + k - 10, y, SLOOP_INK, flip=True)


ROSES = {5: ['.PP.p', 'PPrPp', 'pryYP', '.pPrp', '..pp.'], 4: ['.Pp.', 'PryP', 'pYrp', '.pp.'], 3: ['.Pp', 'PYp', 'pp.']}
ROSE_INK = dict(P=('me_portland_rose', 7.4), p=('me_portland_rose', 5.4), r=('me_portland_rose', 3.6), y=('me_lamp', 6.6), Y=('me_lamp', 8.4))


def bush(T, P, p):
    nod = 1 if 9 <= p <= 14 else 0
    for i, (x, y, a, b) in enumerate(P['leaves']):
        d = np.hypot((XX - x - nod * (i > 2)) / a, (YY - y) / b) + 0.5 * (vn(XX, YY, 1.6, 4 + i) - 0.5)
        own = 0.5 * (XX - x) / a - 0.8 * (YY - y) / b
        T.put(d < 1, 'me_leaf', whole(1.7 + np.select([own > 0.5, own > 0.0], [1.9, 0.8], -0.7) + 2.2 * (_hash((XX + YY // 2) // 2, YY // 2, i) - 0.5), 1))
    for x, y, n in P['roses']:
        T.sprite(ROSES[n], x + nod, y, ROSE_INK, flip=(x % 2 == 1))


# ---- the sea: one green wave, the fan, the water running back

# the swell at key poses: (pose, row of its crest at column 48, height of its face, how far its lip has whitened, column where it stands highest)
WAVE = [(8, 33.5, 0.8, 0, 72), (12, 35.5, 2.4, 0, 68), (16, 38.5, 4.6, 0, 64), (19, 41.5, 7.0, 0.1, 61), (22, 45, 9.4, 0.4, 57), (25, 48.5, 10, 0.9, 53), (27, 51, 8.6, 1.3, 50), (30, 54.5, 5.4, 1.4, 50), (33, 57.5, 3.0, 1.1, 50)]


def wave(T, P, p):
    """The swell that breaks: a green ridge that comes in aslant out of deep water, the light showing through its thin top, whitening along the lip until it goes over."""
    q = p if p >= 8 else p + BEATS
    if not 8 <= q < 33:
        return
    ks = [w[0] for w in WAVE]
    row, high, foam, peak = (float(np.interp(q, ks, [w[j] for w in WAVE])) for j in (1, 2, 3, 4))
    ox, oy, kx, ky = P['place']
    c = (XX - ox) / kx
    tall = ky * high * np.exp(-((c - peak) / np.where(c > peak, 19, 13)) ** 2)
    crest = oy + ky * (row - 0.16 * (c - 48)) - 0.45 * tall
    d = YY - np.round(crest)
    on = (d >= 0) & (d < np.round(tall)) & (YY > P['horizon'] + 1)
    u = d / np.maximum(tall, 1)
    s = 2.4 + (5.2 - 4.6 * u) * np.clip(tall / 5, 0.15, 1) + 1.4 * (vn(XX + 0.5 * d, 0 * YY, 1.8, 5) - 0.5) * (u > 0.15)
    T.put(on, 'me_surf', whole(np.clip(s, 1.0, 8), 1))
    if foam > 0:
        lip = (tall >= 1.6) * foam * (0.7 + 2.8 * vn(XX + 3 * (p // 2), 0 * XX, 2.8, 9)) * np.clip(tall / 4, 0, 1)
        T.put((d >= -1) & (d < lip) & on | (d == -1) & (lip > 1.6), 'me_foam', whole(np.where(d < 1, 8.8, 7.0) - 0.8 * (vn(XX, YY, 2, 3) > 0.6), 1))


def lace(T, P, p):
    """White water round the foot of the rock after the burst: level patches that spread, part and thin out on the sea's own green."""
    q = (p + STRUCK) % BEATS
    much = float(np.interp(q, [1, 4, 7, 10, 15, 20, 24], [0.0, 0.30, 0.52, 0.50, 0.34, 0.18, 0.0]))
    if much <= 0:
        return
    ox, oy, kx, ky = P['place']
    c, r = (XX - ox) / kx, (YY - oy) / ky
    from_rock = np.hypot((c - 48) / 22, (r - 56) / 8)
    n = 0.7 * vn((XX + 0.25 * q) / 6.5, YY / 1.5, 1.0, 21) + 0.3 * vn(XX / 2.4, YY, 1.0, 4)
    edge = n + 0.42 * from_rock - 0.12
    on = (edge < much) & (r > 46) & (c > 40)
    T.put(on, 'me_foam', whole(np.where(edge < much - 0.16, 8.4, 5.6) - 0.08 * q, 1))
    T.put((edge >= much) & (edge < much + 0.07) & (r > 46) & (c > 40), 'me_surf', 4.0)


# where the water runs back: (points from the top down, the pose it starts)
THREADS = [([(32, 32), (33, 35), (32, 37), (34, 40), (35, 43), (34, 46), (36, 48), (38, 51), (37, 54)], 3), ([(37, 39), (38, 41), (37, 44), (39, 47), (41, 49), (41, 52), (43, 54), (42, 57), (44, 60)], 4),
           ([(27, 34), (26, 37), (28, 40), (27, 43), (29, 46), (28, 49)], 5), ([(45, 50), (46, 53), (48, 55), (47, 58), (49, 61), (48, 64)], 5), ([(31, 44), (30, 47), (32, 50), (33, 53), (32, 56)], 6)]


def threads(T, P, p):
    """White threads that run back down the ledges after the fan has fallen, each going over one broken end after another, then drying from the top."""
    ox, oy, kx, ky = P['place']
    for j, (pts, start) in enumerate(THREADS):
        pts = [(ox + kx * x, oy + ky * y) for x, y in pts]
        run = 0
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            for x, y in pk.line(x0, y0, x1, y1)[:-1]:
                run += 1
                t = p - start - run / 3.0
                if 0 <= t < 9 and 0 <= x < N and 0 <= y < N:
                    T.dot(x, y, 'me_foam' if t < 5 else ROCK, (8.6, 8.2, 7.6, 6.6, 5.4, 5.6, 5.0, 4.4, 3.8)[int(t)] - 0.8 * (run % 5 == 0))


# the fan's outline at its height, by hand: (angle from upright in degrees, minus is inland; reach in rows), tall and short jets in no order
REACH = [(-88, 7), (-76, 14), (-69, 11), (-58, 19), (-52, 15.5), (-41, 23), (-37, 19), (-27, 27), (-21, 22), (-11, 32), (-6, 27.5), (-1, 29), (7, 19.5), (15, 25), (20, 22.5), (27, 15), (37, 18.5), (46, 12), (58, 14), (72, 8), (88, 6)]
STRUCK = 7
GROWN = [0.20, 0.38, 0.53, 0.65, 0.76, 0.85, 0.93, 1.0, 0.99, 0.95, 0.89, 0.80, 0.69, 0.56, 0.42, 0.28]          # how far the water reaches, pose by pose from the strike
WORN = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.07, 0.19, 0.28, 0.36, 0.44, 0.51, 0.59, 0.70, 0.83]              # how much of it has fallen out again
SPRAY = [(-33, 29, 1), (-17, 33, 0), (-7, 36, 1), (9, 29, 0), (22, 28, 1), (42, 21, 0), (-48, 24, 0), (-64, 21, 1), (53, 19, 0)]      # drops thrown clear: (angle, reach, 1 for a 2 px one)


def fan(T, P, p):
    """The wave bursting on the ledge: water thrown up in jets of unlike reach that lean apart as they climb, one white mass low down, fraying into spray at their tips; then it thins from within and falls back.
    White toward the sun, blue on the inland side of each jet and in the hollows."""
    q = (p + STRUCK) % BEATS
    if q >= len(GROWN):
        return
    (cx, cy), k = P['strike'], P['fan']
    grown, worn = GROWN[q], WORN[q]
    h = np.clip((cy + 4 * k - YY) / k, 0.01, 99)
    dx = (XX - cx) / k
    bend = 1 + 0.016 * h                                          # the jets lean apart as they climb
    ang, r = np.degrees(np.arctan2(dx / bend, h)), np.hypot(dx, h) - 3
    xs, ys = zip(*REACH)
    far = 26 * (np.interp(ang, xs, ys) / 26) ** P['sharp']         # taller jets and deeper gaps on the smaller face
    slope = np.interp(ang + 3, xs, ys) - np.interp(ang - 3, xs, ys)
    xx, yy = 46 + dx, 50 + (YY - cy) / k                          # the same water at either size
    fray = vn(ang / 2.6, r / 7.0, 1.0, 5) - 0.5
    reach = far * grown * (1 + 0.16 * fray) + 1.0 * fray
    on = (r < reach) & (YY <= cy + 5 * k)
    share = np.clip(r / np.maximum(reach, 1), 0, 1)
    lump = vn(xx + 0.4 * yy, yy, 3.4, 21)
    lace = vn(xx, yy * 0.7, 1.9, 11)
    on &= (share < 0.80) | (lace > 0.30)                          # holes in the tips
    if worn > 0:                                                  # it wears through, low down last
        on &= 0.75 * vn(xx + 0.3 * yy, yy * 0.6, 2.6, 13) + 0.25 * (1 - share) > 0.86 * worn - 0.02
    s = 8.8 - 0.30 * np.clip(slope, 0, 6) * (share > 0.35) - 1.9 * (lump < 0.34) - 0.9 * (lump < 0.48) - 1.0 * (share > 0.88) + 0.04 * np.clip(XX - cx, -18, 14) - 2.2 * worn
    T.put(on, 'me_foam', whole(np.clip(s, 3.0, 9.8), 1))
    if 4 <= q <= 12:
        for a, out, two in SPRAY:
            z = out * (grown + 0.04) + 1.0 - 1.3 * max(0, q - 8)
            x, y = cx + k * z * 1.25 * math.sin(math.radians(a)), cy + 1 - k * z * math.cos(math.radians(a))
            if y < P['top'] or T.names[T.name[min(63, max(0, int(round(y)))), min(63, max(0, int(round(x))))]] == 'me_white':
                continue
            T.dot(x, y, 'me_foam', 8.4 - 0.3 * q)
            if two:
                T.dot(x, y + 1, 'me_foam', 6.4 - 0.2 * q)


_STILL = {}
PLAN = {True: dict(cirrus=[(40, 7, 20), (46, 8, 12), (34, 11, 9)], sky=[(0, 1.25), (8, 2.0), (16, 3.0), (22, 4.25), (27, 5.75)], horizon=27, place=(0, 0, 1, 1), house=(0, 28), turf=(28, 32),
                   tower=dict(big=True, rows=(12, 28), left=[(12, 23), (18, 22), (25, 21)], right=[(12, 28), (15, 29), (22, 30)], slits=[(26, 16), (25, 22)], lantern=(22, 3)),
                   sloop=(50, 28), strike=(46, 50), fan=1.0, sharp=1.0, top=0, shore=30, leaves=[(19, 65, 7, 4), (3, 56, 8, 6), (12, 62, 9, 6), (2, 63, 8, 6)],
                   roses=[(2, 55, 5), (9, 60, 5), (-2, 61, 4), (4, 63, 4), (16, 63, 4), (8, 54, 3), (15, 58, 3)]),
        False: dict(cirrus=[], sky=[(0, 2.5), (24, 2.75), (30, 3.75), (39, 5.5)], horizon=39, place=(-9, 16.5, 0.94, 0.8), house=(0, 39), turf=(39, 21),
                    tower=dict(big=False, rows=(17, 39), left=[(17, 12), (26, 11), (35, 10)], right=[(17, 15), (22, 16), (44, 17)], slits=[(14, 23), (13, 31)], lantern=(11, 11)),
                    sloop=(50, 40), strike=(36, 56), fan=0.75, sharp=1.45, top=29, shore=20, leaves=[(16, 66, 6, 3), (2, 59, 7, 5), (9, 64, 8, 5), (1, 64, 7, 5)],
                    roses=[(1, 59, 5), (7, 62, 4), (-1, 64, 4), (13, 64, 3), (4, 64, 3), (7, 57, 3)])}


def scene(art, p, k=0):
    P = PLAN[art]
    A, B, F = still(art)
    T = Tones()
    over(T, A)
    sea(T, P['horizon'], p, far=4.6, near=1.8)
    sloop(T, P, k)
    wave(T, P, p)
    over(T, B)
    lace(T, P, p)
    fan(T, P, p)
    over(T, F)
    threads(T, P, p)
    bush(T, P, p)
    uncross(T)
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, beat(k), k).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'surf')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('me_morning', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
