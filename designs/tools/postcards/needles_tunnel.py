"""needles-tunnel: a small red car squeezes out of a one-lane granite tunnel on the Needles Highway in South Dakota, on a 64x64 LED panel.

The picture. Tall granite needles, grey-violet with rosy sunlit edges, stand side by side at unlike heights and leans, split by slanting joints. At the foot of one a narrow, rough tunnel has been cut, hardly
wider than the car that comes out of it. A white mountain goat stands on a ledge above; a few dark pines, June grass and a pale boulder lie along the bend. The sun is low on the left.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Lamps glow in the dark of the tunnel; the car grows by hand-drawn sizes, eases out between the walls, comes round the bend and goes
behind the boulder. The goat looks down at it, turns round to watch it go, turns back and flicks an ear; a cliff swallow crosses behind the needles; the lamps of the next car light the tunnel, which brings the first picture back.

The face. Plain sky behind the text: the needles climb only in the side columns and stay low between them, and the tunnel is lower and smaller. Nothing at x 10-54 above row 28 changes.

Ramps and the helpers Tones, poly, uncross, inks and sky come from the series' opener, badlands_sunrise.py. Its own: needle (a weathered needle from two edges), stone (a rounded boulder), CAR, GOAT.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'needles-tunnel'
FRAMES, SPEED = 48, 200
META = {"title": "Needles Highway", "category": "nature",
        "description": "A little red car squeezes out of a one-lane tunnel between tall granite needles in South Dakota's Black Hills, while a mountain goat looks down "
                       "from its ledge. #southdakota #blackhills #pixelart"}
# the series' day pair, dark on pale: a clock in night violet and a date in deep wine
TEXT = ('#1C1250', '#520A30')

# the series' ramps, as the opener (badlands_sunrise.py) sets them: shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # clear June day sky: deep blue (0-2), sky blue (3-4), pale blue (5-6), lilac pearl (7-8), cream (9-10)
    'sd_day': pk.make_ramp(['#4488D8', '#6CAEEC', '#9CCEF6', '#CCE2F8', '#F2E6F0', '#FFF2D4']),
    # June grass: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), evening gold green (8-10)
    'sd_grass': pk.make_ramp(['#1C2C64', '#1A5C6C', '#2E905C', '#70BA50', '#BCDC62', '#FAF4A0']),
    # pine and spruce: ink violet (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'sd_pine': pk.make_ramp(['#141C50', '#16405E', '#206660', '#468E58', '#98BE64', '#F2E494']),
    # Black Hills granite: deep violet (0-2), grey violet (3-4), lilac grey (5-6), rosy stone (7-8), sunlit (9-10)
    'sd_granite': pk.make_ramp(['#2A2860', '#50488C', '#8272B0', '#B89CC6', '#ECC4C4', '#FFEED0']),
    # red barn paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'sd_barn': pk.make_ramp(['#420E42', '#841A48', '#C82C40', '#F05844', '#FF9C70', '#FFDEB4']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # wood, bark, posts: plum (0-2), violet brown (3-4), warm brown (5-6), honey (7-8), sunlit (9-10)
    'sd_wood': pk.make_ramp(['#2C1848', '#5C3458', '#945A5C', '#C88C70', '#F0C494', '#FFEEC6']),
    # steel, rails, roofs, tyres: ink (0-2), blue slate (3-4), steel blue (5-6), pale steel (7-8), sunlit (9-10)
    'sd_steel': pk.make_ramp(['#10163E', '#26326C', '#4A5A9C', '#7C90C6', '#B8C4E4', '#FFE8CC']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
    # lamps, lit windows, coals: plum (0-1), red rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'sd_lamp': pk.make_ramp(['#401A56', '#94305A', '#E4603C', '#FFA63A', '#FFD870', '#FFF8D4']),
    # ground, boards and walls near a lamp by night: night blue (0-2), plum (3-4), rose brown (5-6), amber (7-8), cream (9-10)
    'sd_lamplit': pk.make_ramp(['#141850', '#3C2C6C', '#7C4272', '#C46C5C', '#F8AC5C', '#FFEAAC']),
    # plain cool cloth and denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'sd_cool': pk.make_ramp(['#12183E', '#1E3870', '#3666A4', '#669CCE', '#AED2EA', '#FCF6E8']),
})
FINE = ('sd_dawn', 'sd_day', 'sd_evening', 'sd_night')          # ramps laid in quarter steps; the others in half steps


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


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


def sky(T, stops, glow=None, ramp='sd_day'):
    """The sky: stops of (row, step of the ramp); glow: (column, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- granite

def needle(T, left, right, seed=1, lit=7.6, dark=3.0, half=0.5, every=10, slant=0.45, rough=1.8, shade=None):
    """A weathered granite needle. left, right: its edges as (row, column) points, top first. Slanting joints split it into slabs, each standing a little out of line with the one above, so that
    neither the outline nor the edge of the shade runs straight from top to foot. shade: a mask that lies in a neighbour's shadow."""
    a, b = (np.interp(YY, [p[0] for p in q], [p[1] for p in q]) for q in (left, right))
    top = left[0][0]
    v = YY + slant * (1 if seed % 2 else -1) * (XX - a) + 40
    cut, k = [0.0], 0
    while cut[-1] < 130:                                          # joints at uneven distances
        k += 1
        cut.append(cut[-1] + every * (0.5 + 1.1 * float(_hash(float(k), 1.0, seed))))
    cut = np.array(cut)
    slab = np.searchsorted(cut, v, side='right') * 1.0
    calm = np.clip((YY - top - 2) / 4, 0, 1)
    a = np.round(a + rough * calm * (_hash(slab, 0 * slab, seed + 11) - 0.5))
    b = np.round(b + rough * calm * (_hash(slab, 0 * slab, seed + 12) - 0.5))
    on = (YY >= top) & (YY <= left[-1][0]) & (XX >= a) & (XX <= b)
    w = np.maximum(b - a, 1)
    u = (XX - a) / w + 0.34 * (_hash(slab, 0 * slab, seed + 5) - 0.5) + 0.22 * (vn(XX * 0.4, YY, 4.0, seed + 6) - 0.5)
    tone = np.select([u < half - 0.12, u < half + 0.08, u < half + 0.34], [lit, (lit + dark) / 2 + 0.3, dark + 0.5], dark - 0.6)
    tone = tone + 1.1 * (_hash(slab, 0 * slab + 2, seed) - 0.5)
    if shade is not None:
        tone = np.where(shade, np.minimum(tone, dark + 0.9 * (tone > 5) - 0.3), tone)
    near = v - cut[np.clip(slab.astype(int) - 1, 0, len(cut) - 1)]
    mid = 0.15 + 0.7 * _hash(slab, 0 * slab + 4, seed)
    tone = np.where((near < 1.0) & (np.abs((XX - a) / w - mid) < 0.36), tone - 2.2, tone)
    tone = np.where((near >= 1.0) & (near < 2.0) & (np.abs((XX - a) / w - mid) < 0.30) & (u < half), tone + 0.9, tone)
    rim = XX == a
    if shade is not None:
        rim = rim & ~shade
    tone = np.where(rim, lit + 1.4, tone)
    tone = np.where((XX == b) & (w > 3), dark - 1.4, tone)
    crown = on & ~np.roll(on, 1, axis=0) & (YY > 0)
    tone = np.where(crown & (u < 0.75), np.maximum(tone, lit + 0.8), tone)
    T.put(on, 'sd_granite', whole(tone, 1))


def pine(T, x, foot, rows, light=0.0):
    """A dark ponderosa or spruce drawn by hand: a letter for each pixel, j .. s the steps 0 .. 9 of sd_pine, t its trunk."""
    T.sprite(rows, x, foot, inks('sd_pine', light, t=('sd_wood', 3.5)))


PINE_TALL = ['...m...', '...o...', '..mn...', '..onl..', '...nml.', '.omnl..', '.onnml.', '...nl..', '..onnl.', '.onnmml', 'oonmml.', '...nll.', '.oonnml', 'onnnmll', '.onmml.', '...t...', '...t...']
PINE_MID = ['..m..', '..o..', '.onl.', '..nm.', '.onl.', 'onnml', '.onl.', '.onmm', 'onnml', '.nmll', '..t..']
PINE_LOW = ['..n..', '.onm.', '.nnl.', 'onnml', '.onm.', 'onnml', '..t..']

# ---- the car: a small plain one of our own, with the low sun on its left; seen from the front in four clean sizes, then turning, then from the side
# r paint, R sunlit paint, d paint in shade, g glass, G its glint, l lamp, k grille, b bumper, t tyre, h hub, s shade under it
CAR = {
    5: ['.ddd.', '.ggg.', 'ldddl', 'tssst'],
    7: ['.ddddd.', '.ggggg.', 'ddddddd', 'ldkkkdl', 'ddddddd', 'tssssst'],
    9: ['.RRRRrrr.', '.RgGgggd.', '.RGggggd.', 'RRRRRrrrd', 'llrrrrrll', 'rrkkkkkrd', 'bbbbbbbbb', 'ttssssstt'],
    11: ['..RRRRRrr..', '..RgGgggd..', '.RgGggggrd.', 'tRGgggggrdt', 'RRRRRRRrrrd', 'llrrrrrrrll', 'llrkkkkkrll', 'rrrkkkkkrrd', 'bbbbbbbbbbb', 'ttssssssstt'],
    'turn': ['...RRRRRRrrr...', '..RggRgGgggrd..', '..gggRGggggrd..', '.RgggRgggggrdt.', 'RRRRRRRRRRrrrd.', 'RRRRRRrrllrrrll', 'RRttRRrrllkkkll', 'RttttRrrrrkkkrd', 'rtthttrbbbbbbbb', '.tttttssttssstt', '..ttt...ss...ss'.replace('s', '.')],
    'side': ['....RRRRRr.......', '...RggRggGr......', '..RgggRgggGr.....', 'RRRRRRRRRRRRRRrr.', 'RRRRRRRRRRRRRRrll', 'RRtttRRRRRRtttrll', 'rtttttrrrrtttttrr', 'btthttddddtthttbb', '.tttttsssstttttss', '..ttt......ttt...'],
}
CAR_INKS = dict(R=('sd_barn', 7.0), r=('sd_barn', 5.6), d=('sd_barn', 4.0), g=('sd_cool', 1.6), G=('sd_cool', 6.4), l=('sd_lamp', 9.4), k=('sd_barn', 2.0), b=('sd_steel', 4.6), t=('sd_steel', 0.6),
                h=('sd_steel', 5.0), s=('sd_steel', 2.0))


def car(T, size, x, foot, light=0.0):
    """The car, its middle in column x and its tyres on row foot; light: steps added to everything but its lamps."""
    rows = CAR[size]
    T.sprite(rows, x - len(rows[0]) // 2, foot, {c: (n, s + (light if c != 'l' else 0)) for c, (n, s) in CAR_INKS.items()})


# ---- the mountain goat, 11 px from muzzle to rump, facing left: w sunlit wool, v wool, s wool in shade, k horns, hooves, nose and eye, h far hooves, b beard, e ear
GOAT = {
    'out': ['....k..k...', '...k..k....', '...k.k.....', '..wwwe..ww.', '.wkwwwwwwv.', 'wwwwwwwwvvv', 'kw.wwwwvvvv', '.b.wwwvvvvv', '.bb.wwvvvvs', '..b.wwvsvvs', '....w.s.sv.', '....k.h.hk.'],
    'down': ['.........ww.', '.......wwwv.', '..k.kwwwwvv.', '..k.kwwwvvvv', '..wwewwvvvvv', '.wkwwwwvvvvs', '.www.wvvvvvs', 'kww..wwvsvvs', '.bb..w.s.sv.', '..b..k.h.hk.'],
    'turn': ['.....k.k.', '.www.k.k.', '.wwwweww.', 'wwwwvwkww', 'wwwvvvwwk', 'wwvvvs.b.', 'wvvvvs...', 'wvvvvs...', 'wvvsvs...', '.w.s.v...', '.k.h.k...'],
    'right': ['.ww.........', '.wwww.......', '.wwwwvvk.k..', 'wwwwvvvk.k..', 'wwwvvvvsew..', 'wwvvvvvswkw.', 'wvvvvvs.www.', 'wvvsvvs..wwk', '.wv.s.v..bb.', '.kh.h.k..b..'],
}
GOAT_INKS = dict(w=('sd_white', 8.6), v=('sd_white', 6.6), s=('sd_white', 4.0), k=('sd_steel', 0.2), b=('sd_white', 8.0), e=('sd_white', 4.6), h=('sd_steel', 2.4))


def goat(T, x, foot, pose='out', ear=False):
    """The goat, hooves on row foot; pose: looking out or down to the left, half turned, or down to the right; ear: flicked up by a pixel."""
    rows = GOAT[pose]
    x += {'down': -1, 'right': 3, 'turn': 4}.get(pose, 0)                                           # its hooves stay put
    if ear:
        rows = [r.replace('e', 'w') if 'e' in r else r for r in rows]
    T.sprite(rows, x, foot, GOAT_INKS)
    if ear:
        j = next(i for i, r in enumerate(GOAT[pose]) if 'e' in r)
        T.dot(x + GOAT[pose][j].index('e') + 1, foot - len(rows) + j, 'sd_white', 6.0)


# a cliff swallow, 6 px, heading right: one long wing swept back and a short one
SWALLOW = {'up': ['bb....', '.bb...', 'wkkkk.', '..kwr.'], 'down': ['..b...', 'wkkkk.', '.bbwr.', 'bb....']}
SWALLOW_INKS = dict(k=('sd_steel', 1.6), b=('sd_steel', 3.0), w=('sd_white', 7.0), r=('sd_hide', 5.0))

# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.0), (12, 2.5), (24, 4.5), (30, 6.0)],
        # (left edge, right edge, seed, lit, dark, half, every), far ones first; edges as (row, column)
        needles=[
            ([(16, 33), (17, 32), (20, 32), (23, 30), (44, 29)], [(16, 34), (18, 36), (22, 37), (44, 40)], 8, 6.6, 4.6, 0.4, 8),
            ([(21, 37), (22, 36), (44, 35)], [(21, 39), (24, 41), (44, 43)], 9, 6.2, 4.4, 0.4, 8),
            ([(7, 1), (8, -1), (12, -3), (50, -6)], [(7, 3), (9, 5), (12, 6), (17, 8), (24, 9), (50, 11)], 4, 7.2, 3.0, 0.42, 9),
            ([(14, 56), (15, 55), (19, 53), (26, 52), (50, 49)], [(14, 58), (15, 60), (18, 61), (24, 65), (50, 68)], 15, 7.2, 2.8, 0.45, 9),
            ([(0, 43), (3, 42), (8, 42), (9, 40), (22, 39), (50, 35)], [(0, 48), (2, 50), (7, 51), (16, 52), (18, 54), (50, 56)], 12, 7.6, 3.0, 0.42, 16),
            ([(1, 13), (2, 11), (6, 10), (13, 9), (15, 7), (50, 5)], [(1, 15), (2, 17), (7, 18), (9, 20), (22, 21), (50, 22)], 7, 7.8, 3.0, 0.48, 10),
            ([(11, 25), (12, 23), (15, 22), (19, 21), (21, 19), (30, 17), (50, 14)], [(11, 27), (13, 29), (18, 30), (20, 33), (27, 34), (29, 37), (50, 40)], 22, 7.6, 3.2, 0.52, 12),
        ],
        behind=2, cast=4, shadow=[(38, 8), (56, 24), (56, 50), (34, 50)],
        tunnel=[(19, 47), (18, 41), (20, 36), (19, 31), (22, 28), (27, 27), (30, 30), (32, 34), (31, 39), (32, 47)],
        inner=[(30, 47), (30, 38), (28, 33), (28, 29), (32, 34), (31, 39), (32, 47)],
        floor=[(20, 48), (23, 42), (28, 42), (31, 48)],
        foot=46,
        road=[(19, 46), (18, 50), (19, 54), (24, 58), (33, 60), (64, 60), (64, 53), (46, 52), (38, 50.6), (34, 48.6), (32, 46)],
        tracks=[[(22, 46), (21, 50), (23, 54), (29, 57), (38, 58), (64, 58)], [(29, 46), (29, 49), (32, 52), (38, 54), (64, 55)]],
        goat=(38, 28), ledge=[(38.6, 31), (40.6, 28.6), (53, 28.6), (55, 31), (51, 32.6), (49, 36), (46, 33), (42, 33.4), (40, 32)],
        stones=[(58, 61, 13.5, 15.5), (45, 63, 6, 7)], cracks=[[(55, 51), (56, 54), (57, 56)]],
        pines=[(0, 50, 'tall'), (7, 51, 'mid'), (59, 47, 'mid')],
        path=[(0, 9, 25, 48), (2, 9, 25, 49), (3, 9, 25, 50), (4, 11, 26, 51), (5, 11, 26, 52), (6, 11, 27, 53), (7, 'turn', 29, 54), (8, 'turn', 31, 55), (9, 'turn', 33, 55), (10, 'side', 36, 56), (11, 'side', 39, 56),
              (12, 'side', 42, 56), (13, 'side', 45, 56), (14, 'side', 48, 56), (15, 'side', 51, 56), (16, None, 0, 0), (24, 5, 25, 43), (26, 5, 25, 44), (28, 7, 25, 45), (30, 7, 25, 46), (31, 9, 25, 47)],
        bird=(17, 3, [(14, 9), (24, 6), (34, 7), (41, 4)]),
    ),
}
# the face: the sky behind the text is plain; needles climb only in the side columns and stay below row 26 between them; the tunnel is lower and smaller
PLAN[False] = dict(
    sky=[(0, 1.0), (14, 2.5), (26, 4.25), (34, 5.5)],
    needles=[
        ([(30, 12), (31, 11), (54, 10)], [(30, 13), (32, 15), (33, 17), (54, 20)], 8, 6.6, 4.6, 0.4, 8),
        ([(30, 36), (32, 34), (33, 32), (40, 31), (54, 29)], [(30, 37), (31, 39), (35, 40), (40, 43), (54, 46)], 9, 6.4, 4.4, 0.4, 8),
        ([(15, 60), (16, 59), (20, 58), (29, 57), (54, 54)], [(15, 62), (17, 63), (21, 65), (54, 68)], 15, 7.2, 2.8, 0.45, 9),
        ([(2, 56), (4, 55), (9, 55), (10, 54), (27, 54), (29, 51), (32, 48), (36, 46), (40, 44), (54, 41)], [(2, 57), (3, 59), (7, 60), (8, 61), (54, 62)], 18, 7.4, 3.0, 0.40, 11),
        ([(6, 3), (8, 1), (10, -1), (54, -4)], [(6, 4), (7, 6), (11, 7), (12, 9), (25, 9), (28, 11), (54, 13)], 7, 7.8, 3.0, 0.5, 10),
        ([(27, 21), (28, 20), (30, 19), (31, 17), (38, 15), (54, 12)], [(27, 22), (29, 24), (30, 27), (33, 28), (34, 31), (41, 32), (43, 34), (54, 38)], 22, 7.6, 3.2, 0.52, 10),
    ],
    behind=3, cast=3, shadow=[(36, 34), (50, 27), (64, 17), (64, 56), (30, 56)],
    tunnel=[(17, 52), (16, 46), (18, 42), (17, 39), (20, 36), (25, 35), (28, 38), (30, 42), (29, 46), (30, 52)],
    inner=[(28, 52), (28, 45), (26, 41), (26, 37), (30, 42), (29, 46), (30, 52)],
    floor=[(18, 53), (21, 48), (26, 48), (29, 53)],
    foot=51,
    road=[(17, 51), (16, 54), (18, 58), (24, 61.6), (33, 63), (64, 63), (64, 57), (46, 56), (38, 55), (32, 53), (30, 51)],
    tracks=[[(20, 51), (19, 54), (22, 58), (29, 61), (38, 61.6), (64, 61.6)], [(27, 51), (28, 54), (32, 57), (38, 58), (64, 58)]],
    goat=(43, 45), ledge=[(41.6, 48), (43.6, 45.6), (57, 45.6), (59, 48), (55, 49.6), (50, 51), (47, 50), (45, 50.4), (43, 49)],
    stones=[(59, 64, 12.5, 13.5)], cracks=[[(57, 55), (58, 58), (59, 60)]],
    pines=[(0, 54, 'tall'), (7, 55, 'mid')],
    path=[(0, 9, 23, 53), (2, 9, 23, 54), (3, 9, 23, 55), (4, 11, 24, 55), (5, 11, 24, 56), (6, 11, 25, 57), (7, 'turn', 27, 58), (8, 'turn', 29, 59), (9, 'turn', 31, 59), (10, 'side', 34, 60), (11, 'side', 37, 60),
          (12, 'side', 40, 60), (13, 'side', 43, 60), (14, 'side', 46, 60), (15, 'side', 49, 60), (16, 'side', 52, 60), (17, None, 0, 0), (24, 5, 23, 49), (26, 5, 23, 50), (28, 7, 23, 51), (30, 7, 23, 52), (31, 9, 23, 52)],
    bird=(15, 4, [(7, 32), (20, 31), (34, 31), (54, 31)]),
)
PINES = dict(tall=PINE_TALL, mid=PINE_MID, low=PINE_LOW)


def stone(T, cx, cy, rx, ry, power=2.5, seed=1):
    """A rounded granite boulder as a small solid lit by the low sun, in five flat tones, with a few worn facets."""
    u, v = (XX - cx) / rx, (YY - cy) / ry
    n = 0.22 * (vn(XX, YY, 5.0, seed) - 0.5)
    q = np.abs(u) ** power + np.abs(v) ** power
    on = q <= 1
    x, y = (np.sign(t) * np.abs(t) ** (power - 1) for t in (u, v))
    z = np.clip(1 - q, 0, 1) ** ((power - 1) / power)
    f = (-0.72 * x - 0.62 * y + 0.30 * z) / np.sqrt(x * x + y * y + z * z + 1e-9) + n
    T.put(on, 'sd_granite', np.select([f > 0.80, f > 0.52, f > 0.22, f > -0.2], [9.0, 7.8, 6.2, 4.6], 3.2))


def grass(T, on):
    n = vn(XX * 0.6, YY * 1.4, 3.0, 4)
    T.put(on, 'sd_grass', whole(4.6 + 2.2 * (n - 0.4) - 0.10 * (YY - 50), 1))


def at_pose(P, p):
    """What the car does at pose p: (size or None, column, row)."""
    return [q[1:] for q in P['path'] if q[0] <= p][-1]


def glow_at(p):
    """How strongly the car's lamps fill the tunnel at pose p, 0 to 1."""
    return float(np.interp(p, [0, 2, 4, 5, 20, 24, 28, 31, 32], [0.8, 0.6, 0.2, 0, 0, 0.5, 0.9, 0.9, 0.8]))


# what the goat does: from pose, (drawing, ear flicked)
GOAT_LOOKS = [(0, 'down', False), (10, 'turn', False), (11, 'right', False), (17, 'turn', False), (18, 'out', False), (20, 'out', True), (21, 'out', False), (22, 'down', False)]


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    start, fast, way = P['bird']
    x = way[0][0] + fast * (p - start)
    flying = 0 <= p - start and x < way[-1][0]
    for i, (l, r, seed, lit, dark, half, every) in enumerate(P['needles']):
        if i == P['behind'] and flying:                     # the swallow passes behind the near needles
            T.sprite(SWALLOW['up' if (p - start) // 2 % 2 == 0 else 'down'], x, int(round(np.interp(x, *zip(*way)))), SWALLOW_INKS)
        needle(T, l, r, seed, lit, dark, half, every, shade=poly(P['shadow']) if i == P['cast'] else None)
    size, cx, foot = at_pose(P, p)
    g = glow_at(p)
    T.put(poly(P['tunnel']), 'sd_lamplit', 0.5)
    T.put(poly(P['inner']), 'sd_granite', 2.4)
    hole = poly(P['tunnel'])
    grass(T, (YY >= P['foot'] + 1.5 * np.sin(XX * 0.35)) & ~hole)
    way = poly(P['road'])
    T.put(way, 'sd_granite', 6.0)
    T.put(way & ~np.roll(way, -1, axis=0), 'sd_granite', 3.6)          # its near edge, a dark line against the grass
    for line in P['tracks']:                                          # two paler wheel tracks show the bend
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            for q in np.linspace(0, 1, 60):
                x, y = int(round(x0 + q * (x1 - x0))), int(round(y0 + q * (y1 - y0)))
                if way[min(63, y), min(63, x)]:
                    T.dot(x, y, 'sd_granite', 7.0)
    T.put(poly(P['floor']) & hole, 'sd_lamplit', 1.8)
    if g:
        d = np.hypot(XX - cx, (YY - foot + 3) * 0.8) if size else np.hypot(XX - P['path'][0][2], YY - P['foot'] + 5)
        lift = whole(3.6 * g * np.clip(1.25 - d / 11, 0, 1), 2)
        for name in ('sd_lamplit', 'sd_granite'):
            on = hole & (T.name == T.index(name))
            T.step[on] += lift[on]
    T.put(poly(P['ledge']), 'sd_granite', 4.0)
    top = poly(P['ledge'])
    T.put(top & ~np.roll(top, 1, axis=0), 'sd_granite', 8.6)
    s = T.step                                                    # no lone dark specks in the rock
    around = np.minimum.reduce([np.roll(s, d, axis) for d in (1, -1) for axis in (0, 1)])
    speck = (s >= 0) & (s < around - 0.9) & (T.name == T.index('sd_granite'))
    s[speck] = around[speck]
    if not art:                                                   # one lit pixel of rock beside the goat's chin would be a tongue
        T.step[41, 44] = T.step[42, 44]
    for x, y, kind in P['pines']:
        pine(T, x, y, PINES[kind])
    if size:
        car(T, size, cx, foot, -1.6 if size in (5, 7) else 0)
    for i, q in enumerate(P['stones']):
        stone(T, *q, seed=i + 3)
    for line in P['cracks']:
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            for q in np.linspace(0, 1, 9):
                T.dot(x0 + q * (x1 - x0), y0 + q * (y1 - y0), 'sd_granite', 2.6)
    pose, ear = [q[1:] for q in GOAT_LOOKS if q[0] <= p][-1]
    goat(T, *P['goat'], pose, ear)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'road')


if __name__ == '__main__':
    skies = {'sky': [(y, pk.shade('sd_day', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
