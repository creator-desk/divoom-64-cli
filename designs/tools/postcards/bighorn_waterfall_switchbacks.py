"""bighorn-waterfall-switchbacks: a road winds down the green Bighorn Mountains past a waterfall, for the Wyoming series on a 64x64 LED panel.

The picture. One pale road comes over a saddle and zigzags down a steep green mountainside in four legs of unlike length and slant, each wider than the last, with a low cut bank of bare earth above and a thin shade
line and a slope of fill below. Spruces hide part of the third leg. Beside it a stream falls in three leaps down a dark notch, thrown left and then right by its ledges, and passes under the last leg through a small
stone bridge. Broad shoulders, dark spruce clumps and a broken band of cream and rose limestone; three elk on the near meadow; paintbrush, yarrow and harebells in the corner. Clear late morning, sun from the left.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A small red van drives down, turning at each bend, behind the spruces and over the waterfall, and leaves at the foot; a small blue car climbs
the other way and they pass on straight legs, never on a bend. A cow elk lifts its head to watch and grazes again, the bull grazes a while, one cloud's shadow slides over the slope, a breath of wind nods the flowers.

The face. The same road, lower and flatter, under an even patch of sky; the waterfall stands in the right side column. Nothing at x 10-54 above row 28 changes.

The wy_ ramps and the first helpers (Tones to sky) are the series opener's, teton_meadow.py. New here: along, ribbon and road (a road as points with widths), slope, cliffs, spruces, notch and fall, bridge, flowers,
vehicle and place (size and drawing from the road itself), ELK, cloud_shadow."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bighorn-waterfall-switchbacks'
FRAMES, SPEED = 48, 200
META = {"title": "Bighorn Mountains", "category": "nature",
        "description": "A small camper van winds down the switchbacks of Wyoming's green Bighorn Mountains, over a waterfall and past grazing elk and wildflowers. "
                       "#wyoming #mountains #pixelart"}
# the series' day pair, dark on pale: a clock in night blue and a date in deep plum
TEXT = ('#0E1C52', '#520C3A')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # high clear day sky: deep blue (0-1), sky blue (2-4), pale blue (5-6), silver (7-8), cream (9-10)
    'wy_day': pk.make_ramp(['#2E74D0', '#509AE8', '#82BEF6', '#B4DCFA', '#DEEEF8', '#FFF6E2']),
    # cloud, mist and steam: blue shade (0-2), silver blue (3-5), pearl (6-7), rose white (8), warm white (9-10)
    'wy_cloud': pk.make_ramp(['#5C74BC', '#86A0DA', '#B2C2EC', '#DCDAF2', '#FBE4E2', '#FFFAEE']),
    # mountain rock, granite, grey stone, blue-grey: navy shade (0-2), slate blue (3-4), blue grey (5-6), pale (7-8), sunlit (9-10)
    'wy_rock': pk.make_ramp(['#18264E', '#2E4678', '#4E6CA0', '#7C98C2', '#B2C6DC', '#F2EEE6']),
    # pine and spruce: ink blue (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'wy_pine': pk.make_ramp(['#0E1C46', '#123C5A', '#1C6258', '#408C56', '#90BC60', '#F0E694']),
    # willow, aspen, reeds: teal shade (0-2), leaf green (3-4), willow (5-6), yellow green (7-8), sunlit (9-10)
    'wy_willow': pk.make_ramp(['#123A56', '#1E6A64', '#4A9C5C', '#8CC458', '#CCE26C', '#FFF6B4']),
    # meadow grass: blue shade (0-1), teal (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'wy_meadow': pk.make_ramp(['#14305E', '#17586A', '#2A8660', '#62B054', '#B4D666', '#FAF2A4']),
    # sagebrush and silver leaves: blue shade (0-2), blue green (3-4), silver green (5-7), pale silver (8), sunlit (9-10)
    'wy_sage': pk.make_ramp(['#24406E', '#3E6A88', '#6494A0', '#96BEB4', '#CADECA', '#FFF6DC']),
    # lupine blue: indigo (0-1), blue violet (2-3), lupine blue (4-5), light (6-7), pale tip (8-10)
    'wy_lupine': pk.make_ramp(['#221C6C', '#3C34A6', '#5E5CDC', '#8C92F6', '#C2C8FF', '#FAF2FF']),
    # yellow canyon rock and ochre earth: plum shade (0-1), rust rose (2-3), ochre (4-5), canyon yellow (6-7), pale (8-10)
    'wy_canyon': pk.make_ramp(['#5A2C64', '#9C4C62', '#DA8448', '#F8BC50', '#FFDE88', '#FFF6D2']),
    # travertine, pale stone, bare sand: blue shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'wy_travertine': pk.make_ramp(['#5A64A6', '#8C8CC6', '#C6AECE', '#F0CEBC', '#FFE8C0', '#FFFBEA']),
    # river and lake by day: deep blue (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'wy_water': pk.make_ramp(['#103068', '#1A5698', '#2C84C4', '#5CB2E0', '#A8DCF2', '#FCFAEE']),
    # weathered logs, bark, boards, reins: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'wy_log': pk.make_ramp(['#2A1C4A', '#58345A', '#8E5850', '#C48A60', '#EEC088', '#FFECC4']),
    # canvas and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), canvas cream (7-8), white (9-10)
    'wy_white': pk.make_ramp(['#4C66B0', '#8098D2', '#B6C4EA', '#E6DEEE', '#FFEEDA', '#FFFEF4']),
    # steel, iron pots, tools, tyres: ink (0-2), slate blue (3-4), steel blue (5-6), pale steel (7-8), glint (9-10)
    'wy_steel': pk.make_ramp(['#0E183E', '#243A6C', '#466298', '#7896C2', '#B6CCE2', '#FFF0DA']),
    # animal coats and hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8), cream (9-10)
    'wy_coat': pk.make_ramp(['#1E143A', '#4C2844', '#8A4840', '#C27C4A', '#EAB47C', '#FFECCC']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'wy_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'wy_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
})
FINE = ('wy_dawn', 'wy_day', 'wy_evening', 'wy_night')          # ramps laid in quarter steps; the others in half steps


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
SUN = (-0.86, -0.51)                  # toward the sun on the panel (right, down): low on the left, off the panel and behind us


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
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


def sky(T, stops, glow=None, ramp='wy_dawn'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or a fire."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- elk, facing left: n dark neck, h head, m muzzle, e ear, b back in the sun, t tan side, u belly, r pale rump, d near leg, f far leg, a antler
ELK = {'bull': ['a..a......', '.a.a.a....', '..aaa.....', '..he......', '.mhn.bbbb.', '...nnbbbbr', '...nntttrr', '...nnttttr', '....duuufd', '....d.f.df', '....d.f.df'],
       'bull low': ['.a..a.....', '..aaa.....', '..he.bbbb.', '.hhnnbbbbr', '.m.nntttrr', '....nttttr', '....duuufd', '....d.f.df', '....d.f.df'],
       'graze': ['....bbbb.', '..nnbbbbr', '..nntttrr', '.nn.ttttr', '.hn.duufd', 'hh..df.df', 'm...df.df'],
       'mid': ['....bbbb.', '.ennbbbbr', 'hhnntttrr', 'm.n.ttttr', '....duufd', '....df.df', '....df.df'],
       'up': ['.e.......', 'hhn......', 'mhn......', '..nnbbbb.', '..nnbbbbr', '...ntttrr', '....ttttr', '....duufd', '....df.df', '....df.df'],
       'calf': ['...bb.', '.nbbbr', 'hntttr', 'h.d.df', 'm.d.df']}
ELK_INKS = dict(n=('wy_coat', 2.2), h=('wy_coat', 3.8), m=('wy_coat', 1.0), e=('wy_coat', 5.6), b=('wy_coat', 7.6), t=('wy_coat', 6.4), u=('wy_coat', 5.0), r=('wy_coat', 9.2),
                d=('wy_coat', 3.0), f=('wy_coat', 2.0), a=('wy_coat', 8.6))


pk.register_ramps({
    # the granite of the notch, dark and wet: plum shade (0-2), violet slate (3-5), mauve (6-7), warm stone in the sun (8-10)
    'wy_bighorn_rock': pk.make_ramp(['#1A1C40', '#33305C', '#574E7C', '#8A7A9C', '#C6B2B8', '#F6E2CC']),
    # falling water by day, cooler than the pale road: blue (0-2), clear blue (3-4), pale blue (5-6), white (7-10)
    'wy_bighorn_fall': pk.make_ramp(['#2C62A8', '#4C90D2', '#8CC2EE', '#C6E4FA', '#EEF8FE', '#FFFFFA']),
})


# ---- the road

def along(path):
    """A road laid by hand as (column, row, width) points: a smooth line through them, sampled every third of a pixel. Returns columns, rows, widths and the distance travelled."""
    q = np.array(path, float)
    t = np.arange(len(q), dtype=float)
    u = np.linspace(0, len(q) - 1, 6000)
    i = np.clip(np.floor(u).astype(int), 0, len(q) - 2)
    f = (u - i)[:, None]
    m = np.gradient(q, t, axis=0)
    p = (2 * f ** 3 - 3 * f ** 2 + 1) * q[i] + (f ** 3 - 2 * f ** 2 + f) * m[i] + (3 * f ** 2 - 2 * f ** 3) * q[i + 1] + (f ** 3 - f ** 2) * m[i + 1]
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))])
    at = np.linspace(0, d[-1], int(d[-1] * 3))
    return tuple(np.interp(at, d, p[:, c]) for c in range(3)) + (at,)


def ribbon(path, flat=0.62):
    """The pixels of the road: a flattened brush drawn along it, so that it is wider across a bend than along a leg."""
    on = np.zeros((N, N), bool)
    for x, y, w in zip(*along(path)[:3]):
        on |= ((XX - x) / (w / 2)) ** 2 + ((YY - y) / (w * flat / 2)) ** 2 <= 1
    return on


def shifted(on, dy):
    out = np.zeros_like(on)
    if dy > 0:
        out[dy:] = on[:-dy]
    else:
        out[:dy] = on[-dy:]
    return out


def road(T, path, seed=4):
    """The road, pale and worn: a low cut bank of bare earth above each leg, a thin shade line and a paler slope of fill below it."""
    R = ribbon(path)
    R |= sum(np.roll(R, d, axis=a).astype(int) for d in (1, -1) for a in (0, 1)) > 2          # no single pixel of grass in the crook of a bend
    grass = (T.step >= 0) & np.isin(T.name, [T.index(n) for n in ('wy_meadow', 'wy_pine', 'wy_travertine')])
    size = np.interp(YY, [26, 44, 60], [1, 2, 2])
    wild = vn(XX, 0 * XX, 3.0, seed)
    for d in (3, 2):                                                          # the fill below: drier grass with a ragged lower edge
        S = shifted(R, d) & ~R & grass & (wild * 1.6 * size > d - 1.4)
        T.put(S, 'wy_meadow', 3.4)
    S = shifted(R, 1) & ~R & grass
    T.put(S, 'wy_meadow', 1.6)
    for d in (2, 1):                                                          # the cut above: ochre earth, broken by grass
        S = shifted(R, -d) & ~R & grass & ((wild > 0.30) if d == 1 else (wild * size > 1.0))
        T.put(S, 'wy_log', 5.6 if d == 1 else 6.4)
    T.put(R, 'wy_travertine', 7.4)
    inner = R & ~shifted(R, 1)
    T.put(inner & (YY > 30), 'wy_travertine', 6.0)
    return R


# ---- the mountain

def slope(T, spurs, top):
    """The mountainside below a hand-laid skyline: broad rounded spurs, far ones first, each a crest line (column, row) from its top down, with the columns its sunny side and its shaded side cover at the foot.
    Every side has three flat tones, the edge between them jogging a pixel."""
    n = vn(XX + 0.7 * YY, YY * 0.8, 8.0, 8)
    T.put(YY >= top, 'wy_meadow', whole(5.6 + 1.2 * (n > 0.56) - 0.8 * (n < 0.36), 1))
    for crest, wl, wr, lit in spurs:
        ys = [q[1] for q in crest]
        a, b = ys[0], ys[-1]
        u = np.clip((YY - a) / (b - a), 0, 1)
        mid = np.interp(YY, ys, [q[0] for q in crest]) + np.round(1.6 * (vn(0 * XX, YY, 2.6, a) - 0.5))
        left, right = wl * u ** 0.7, wr * u ** 0.7
        on = (YY >= np.maximum(a, top)) & (YY <= b) & (XX >= mid - left) & (XX <= mid + right)
        s = (XX - mid) / np.where(XX < mid, np.maximum(left, 0.1), np.maximum(right, 0.1))
        tone = np.select([s < -0.62, s < -0.02, s < 0.30, s < 0.72], [6.4, lit, lit - 3.0, lit - 3.8], lit - 2.6)
        T.put(on, 'wy_meadow', whole(tone + 0.9 * ((n > 0.6) * 1.0 - (n < 0.3)), 1))


def cliffs(T, pieces):
    """The limestone near the top: short broken walls of cream and rose, each (columns from, to, row of its top at either end, depth), a pale lip, leaning faces and a shaded foot."""
    for x0, x1, y0, y1, deep, seed in pieces:
        line = np.round(y0 + (y1 - y0) * (XX - x0) / (x1 - x0) + 1.2 * (vn(XX, 0 * XX, 2.4, seed) - 0.5))
        d = deep * (0.55 + 0.75 * vn(XX, 0 * XX, 3.2, seed + 2)) * np.clip(np.minimum(XX - x0 + 1, x1 - XX + 1) / 3, 0.3, 1)
        on = (XX >= x0) & (XX <= x1) & (YY >= line) & (YY < line + np.maximum(1, np.round(d)))
        face = _hash(np.floor((XX + 0.5 * (YY - line)) / 2.6), 0 * XX, seed)
        T.put(on, 'wy_travertine', whole(np.where(YY == line, 8.4, np.where(face > 0.62, 4.4, np.where(face > 0.3, 6.6, 7.6))), 1))


# spruces by hand, from 4 to 11 px: s sunny side, m middle, d shaded side
SPRUCE = {4: ['.m.', '.d.', 'smd', 'mdd'],
          5: ['.m..', '.md.', 'smd.', '.mdd', 'smdd'],
          6: ['..m..', '..d..', '.smd.', '.mdd.', 'smmd.', '.mddd'],
          8: ['...m...', '...d...', '..smd..', '..mdd..', '.smmd..', '..mddd.', '.smmdd.', 'smmddd.'],
          11: ['....m....', '....d....', '...smd...', '...mdd...', '..smmd...', '...mmdd..', '..smmdd..', '.smmdd...', '..mmmddd.', '.smmmddd.', 'ssmmddddd']}


def spruces(T, trees, light=0.0):
    """Spruces placed one by one: (column of the stem, foot, height), the far ones first."""
    for x, y, h in sorted(trees, key=lambda q: q[1]):
        rows = SPRUCE[h]
        T.sprite(rows, x - len(rows[0]) // 2, y, dict(s=('wy_pine', 5.6), m=('wy_pine', 4.0), d=('wy_pine', 2.2)), flip=False, light=light)


# ---- the waterfall

def notch(T, pts, mid, seed=6):
    """The rocky notch the stream has cut: its near left wall in shade, its right wall, which faces the sun, in leaning blocks of warm grey, darkest right beside the water. mid: the water's middle as (row, column) points."""
    jog = np.round(1.8 * (_hash(0 * XX, np.floor(YY / 2), seed) - 0.5))
    on = poly(pts, jog)
    g = _hash(np.floor((XX + 0.5 * YY) / 3), np.floor((YY - 0.4 * XX) / 4), seed + 2)
    d = XX - np.interp(YY, [q[0] for q in mid], [q[1] for q in mid])
    T.put(on, 'wy_bighorn_rock', whole(np.where(d < 0, 2.2 + 1.4 * (g > 0.6), np.select([g > 0.70, g > 0.30], [5.4, 4.2], 2.8)), 1))


# the cascade by hand, w bright, v middle, b bluer water, in upright threads: a thin leap, a ledge that throws it to the left, a second leap, a ledge that throws it back to the right, and a broader third one
# with a side thread, down to the road; then what comes out under the bridge
CASCADE = ['.......w..', '.......wb.', '.......wv.', '.......wv.', '.......wv.', '.......wb.', '........v.', '.......wv.', '.......wv.', '......wwvb', '....wwwvb.',
           '..wwvwb...', '..wvb.....', '..wvb.....', '..wvwb....', '..wvwb....', '...vwb....', '..wvwb....', '..wvwb....', '..wvwb....', '..wvwww...', '...wwvwwb.',
           '.....wvwb.', '.w...wvwvb', '.w...wvwvb', '.v...wvwvb', '.vb..wvwvb', '.vb..wvbvb', '.vb..wvwvb', '.w..bwvwvb', '.vb.wwvwvb', 'wv..wvwwvb', 'wwvwwwvwww', '.w.vwwww.v']
CREEK = ['..wvwvb..', '..wvwvb..', '..wvwwb..', '.wwvwv...', '.wvwwb...', '.wvwb....', 'wwvwb....', 'wvwwvb...', 'wvwbwvb..', 'wvwwwvb..']
WATER = {'w': 9.0, 'v': 6.2, 'b': 3.8}


def fall(T, parts, p, still=-1):
    """White water: parts of (drawing, column, top row, rows left out). Every column is a thread with its own phase, sliding two rows a pose along a run of sixteen inside the pale half of one ramp, so nothing blinks. still: the last row in which columns beside the clock hold their tone."""
    for i, (rows, x0, y0, gone) in enumerate(parts):
        for j, row in enumerate([r for k, r in enumerate(rows) if k not in gone]):
            for q, ch in enumerate(row):
                if ch in WATER:
                    wave = math.cos(2 * math.pi * ((y0 + j - 2 * p * (y0 + j > still or x0 + q > 54)) / 16 + 0.618 * (q + 5 * i) ** 2))
                    T.dot(x0 + q, y0 + j, 'wy_bighorn_fall', whole(np.array(min(9.4, WATER[ch] + 0.8 * wave)), 2))


def bridge(T, x0, x1, R, arch):
    """The small stone bridge where the road crosses the stream: two rows of pale blocks under the road's near edge and a dark opening, arch: (first column, last column, depth)."""
    under = shifted(R, 2) & ~R & (XX >= x0) & (XX <= x1)
    T.put(under, 'wy_bighorn_rock', whole(6.8 - 1.4 * (_hash(np.floor((XX + YY) / 2), YY, 3) > 0.5), 1))
    a, b, deep = arch
    low = np.max(np.where(R, YY, 0), axis=0)
    for x in range(a, b + 1):
        for q in range(1 + (x in (a, b)), deep + 1):
            T.dot(x, low[x] + q, 'wy_bighorn_rock', 0.2)


# ---- flowers

# j to s: steps of the ramp; paintbrush ragged red tufts, yarrow flat white heads, harebell nodding blue bells
FLOWER = {'brush': ['..R..', '.Rr..', '.rRr.', 'RrRd.', '.rrRd', '.RrR.', '..rd.', '..g..', '..g..'], 'brush low': ['.R..', 'RrR.', '.rRd', 'Rrrd', '.rd.', '.g..'], 'brush far': ['R', 'r'],
          'yarrow': ['.ww.w..', 'wWwWWw.', '.lwlwl.', '...g...', '..g....', '..g....', '..g....'], 'yarrow low': ['.wWw.', 'wlwlw', '..g..', '..g..'], 'yarrow far': ['ww'],
          'bell': ['..gg..', '.g..g.', 'BB..bB', 'bbb.bd', 'b.d...', '..g...', '..g...'], 'bell low': ['.gg.', 'BB.g', 'bb.B', '.g.b', '.g..'], 'bell far': ['B', 'b']}
FLOWER_INKS = dict(r=('wy_warm', 3.8), R=('wy_warm', 5.0), o=('wy_warm', 5.8), d=('wy_warm', 2.2), w=('wy_white', 8.4), W=('wy_white', 9.4), l=('wy_white', 5.0), g=('wy_meadow', 6.4), b=('wy_lupine', 5.0), B=('wy_lupine', 6.6))


def flowers(T, beds, nod):
    """Flowers by hand: (kind, column, lowest row). The large ones stand against a dark rim of grass; nod: columns the upper half leans."""
    for kind, x, y in beds:
        rows = FLOWER[kind]
        ink = dict(FLOWER_INKS, d=('wy_lupine', 3.4)) if kind.startswith('bell') else FLOWER_INKS
        lean = int(round(float(nod(x))))
        for j, row in enumerate(rows):
            T.sprite([row], x + (lean if j < len(rows) / 2 else 0), y - len(rows) + 1 + j, ink)


# ---- the camper van and the small car, no real model: W roof in the sun, g glass, c paint, l paint in the sun, d its shade, k tyres, o shade under the body, y lamps

VAN = {'side': {2: ['WWW', 'ccc'], 3: ['WWW.', 'cggc', 'kcck'], 4: ['WWWW.', 'cggcl', 'kccck'], 5: ['WWWWW.', 'cggcgg', 'cccccl', 'okoook'], 6: ['WWWWWW..', 'cggcggc.', 'cccccccl', 'ddddddcy', 'okkookko'],
                7: ['.WWWWWWW..', 'WWWWWWWWW.', 'cggcggcgg.', 'cccccccccl', 'dddddddddy', 'okkooookko']},
       'front': {2: ['WW', 'cc'], 3: ['WWW', 'cgc', 'kck'], 4: ['WWW', 'cgg', 'ccc', 'kok'], 5: ['WWWW', 'cggc', 'cccc', 'kook'], 6: ['WWWWW', 'cgggc', 'ccccc', 'ycccy', 'kooko'][:5], 7: ['WWWWW', 'cgggc', 'ccccc', 'ycccy', 'kooko']}}
CAR = {'side': {2: ['cc.', 'ccc'], 3: ['.cc.', 'cccc'], 4: ['.lg..', 'ccccc'], 5: ['.llg..', 'cccccc', 'okoook'], 6: ['..llg..', 'ccccccl', 'okoooko'], 7: ['..lllg...', '.cggcgg..', 'cccccccll', 'okkoookko']},
       'front': {2: ['cc', 'cc'], 3: ['ll', 'cc'], 4: ['lll', 'cgc', 'kok'], 5: ['lll.', 'cggc', 'cccc', 'kook'][:4], 6: ['.lll.', 'cgggc', 'ccccc', 'kooko'], 7: ['.lll.', 'cgggc', 'ccccc', 'kooko']}}
VAN_INKS = dict(W=('wy_warm', 5.8), g=('wy_steel', 3.0), c=('wy_warm', 3.8), l=('wy_warm', 5.4), d=('wy_warm', 2.8), k=('wy_steel', 0.6), o=('wy_log', 2.4), y=('wy_warm', 7.6))
CAR_INKS = dict(g=('wy_steel', 3.0), c=('wy_cool', 4.0), l=('wy_cool', 6.0), d=('wy_cool', 2.6), k=('wy_steel', 0.6), o=('wy_log', 2.4), y=('wy_white', 9.4))


def vehicle(T, kind, art, at):
    """The van or the car at `at` of the road's length; the size from the road's width there, the drawing from its heading."""
    xs, ys, ws, d = along(PLAN[art]['road'])
    i = int(np.clip(np.searchsorted(d, at), 0, len(d) - 1))
    a, b = max(0, i - 4), min(len(d) - 1, i + 4)
    dx, dy = xs[b] - xs[a], ys[b] - ys[a]
    if kind == 'car':
        dx, dy = -dx, -dy
    size = int(np.clip(math.floor(np.interp(ws[i], *zip(*PLAN[art]['sizes'])) + 0.5), 2, 7))
    rows = (VAN if kind == 'van' else CAR)['front' if abs(dx) < 1.1 * abs(dy) else 'side'][size]
    w = len(rows[0])
    lane = (0.16 if kind == 'van' else -0.10) * ws[i]
    x, foot = int(math.floor(xs[i] - w / 2 + 1.0)), int(math.floor(ys[i] + lane + 0.5)) + (size > 4)
    T.sprite(rows, x, foot, VAN_INKS if kind == 'van' else CAR_INKS, flip=dx < 0)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.5), (8, 3.5), (16, 5.5)],
        far=[(-1, 15), (8, 12), (18, 9), (26, 7.6), (36, 10), (46, 8), (56, 11), (65, 10)],
        top=[(-1, 6), (5, 4.4), (11, 5), (18, 8), (25, 11.4), (32, 13.4), (38, 13.6), (44, 11), (50, 7.4), (56, 5), (62, 4), (65, 4)],
        spurs=[([(6, 5), (9, 15), (16, 27), (20, 41), (26, 55)], 18, 16, 7.4), ([(52, 7), (46, 17), (42, 27), (36, 39), (34, 55)], 12, 14, 7.4), ([(62, 5), (63, 19), (66, 37), (70, 57)], 8, 9, 7.2), ([(27, 21), (25, 29), (29, 41), (31, 55)], 8, 8, 7.2)],
        cliffs=[(-2, 8, 10, 12, 4, 1), (11, 19, 14, 16.6, 3, 5), (43, 52, 15.4, 11, 4, 3), (61, 66, 10, 9, 4, 9)],
        road=[(37, 12.8, 1.2), (32, 15, 1.6), (25, 16.4, 1.9), (18.5, 17.6, 2.2), (16, 20, 2.5), (20, 22.4, 2.7), (29, 23.4, 2.9), (38, 24.6, 3.2), (43.4, 27.4, 3.6), (41, 31, 3.9), (32, 33.2, 4.1), (21, 34.4, 4.4), (10, 35.8, 4.8),
              (5.2, 39.4, 5.4), (9, 43.2, 5.8), (19, 44.6, 6.0), (31, 45, 6.3), (43, 46.4, 6.7), (54, 49, 7.2), (72, 55.6, 8.2)],
        sizes=[(1.2, 2), (2.4, 3), (3.2, 4), (4.4, 5), (5.8, 6), (7.0, 7)],
        notch=[(57, 11), (60, 10), (62, 16), (61, 22), (62, 28), (61, 33), (62, 40), (61, 48), (61, 64), (45, 64), (48, 55), (49, 46), (48, 38), (50, 32), (50, 24), (54, 19)],
        falls=[(CASCADE, 50, 11, ()), (CREEK, 48, 54, ())], mid=[(11, 58.5), (21, 58), (23, 54), (31, 55), (34, 57), (45, 56), (54, 52), (64, 50)],
        bridge=(46, 61, (49, 56, 4)),
        trees=[(24, 28, 5), (27, 28, 5), (34, 29, 4), (30, 29, 5), (3, 19, 4), (6, 20, 5), (1, 22, 5), (9, 22, 4), (12, 23, 5), (4, 23, 5), (22, 14, 4), (24, 13, 4), (44, 21, 4), (47, 22, 5), (50, 23, 4), (49, 20, 4), (62, 22, 5), (64, 30, 6), (62, 33, 5), (64, 41, 8), (62, 46, 6), (1, 31, 6), (5, 32, 6), (8, 31, 5), (40, 42, 6), (43, 42, 5), (46, 43, 5), (17, 41, 5), (20, 41, 6)],
        front=[(36, 38, 5), (28, 38, 6), (33, 39, 8), (30, 40, 6)],
        near=[(-1, 49), (8, 50), (18, 51), (30, 52), (38, 54), (43, 58), (47, 66)],
        elk=[('bull', 10, 60, False), ('cow', 21, 58, True), ('cow2', 34, 62, False)],
        beds=[('brush far', 5, 52), ('yarrow far', 1, 52), ('bell', -2, 57), ('brush', 3, 60), ('yarrow low', -1, 62), ('brush low', 9, 66), ('bell', 4, 66), ('brush low', -1, 66),
              ('yarrow low', 14, 65), ('bell low', 21, 64), ('brush low', 26, 65), ('yarrow low', 31, 66), ('bell low', 37, 66), ('brush low', 44, 66)],
    ),
}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 1.8), (12, 3.25), (22, 4.75), (30, 6.25)],
    far=[(-1, 33), (12, 30), (20, 27.4), (27, 26), (35, 27.6), (44, 26.4), (52, 30), (65, 30)],
    top=[(-1, 17), (5, 15.4), (10, 17), (15, 21.6), (19, 25.6), (25, 28.4), (32, 29.6), (38, 29.8), (43, 28), (47, 23.6), (52, 18), (57, 14.6), (62, 13.4), (65, 13.6)],
    spurs=[([(6, 16), (9, 24), (15, 34), (20, 46), (26, 60)], 18, 15, 7.4), ([(54, 17), (47, 26), (43, 34), (37, 45), (35, 60)], 12, 14, 7.4), ([(62, 14), (63, 26), (66, 42), (70, 60)], 8, 9, 7.2), ([(27, 33), (25, 38), (29, 46), (31, 58)], 8, 8, 7.2)],
    cliffs=[(-2, 7, 20, 22, 4, 1), (10, 17, 25, 28, 3, 5), (45, 53, 28, 22, 4, 3), (61, 66, 19, 18, 4, 9)],
    road=[(37, 29.2, 1.2), (32, 31, 1.6), (25, 32, 1.9), (19, 33, 2.1), (17.4, 34.8, 3.2), (21, 36.6, 2.7), (29, 37.2, 2.8), (38, 38, 3.1), (42.8, 40, 3.4), (40.4, 42.6, 3.7), (32, 43.8, 3.9), (21, 44.4, 4.2), (10.4, 45.4, 4.6),
          (5.6, 48, 5.0), (9, 50.4, 5.3), (19, 51.2, 5.6), (31, 51.4, 5.9), (43, 52.4, 6.3), (54, 54.4, 6.8), (72, 60, 7.8)],
    notch=[(57, 18), (60, 17), (62, 23), (61, 29), (62, 34), (61, 39), (62, 45), (61, 52), (61, 64), (45, 64), (48, 59), (49, 50), (48, 43), (50, 38), (50, 31), (54, 26)],
    falls=[(CASCADE, 50, 18, (4, 17)), (CREEK, 48, 58, (2, 4, 7, 8))], mid=[(18, 58.5), (27, 58), (29, 54), (36, 55), (39, 57), (50, 56), (58, 52), (64, 50)],
    bridge=(46, 61, (49, 56, 3)),
    trees=[(24, 42, 4), (27, 42, 4), (3, 28, 4), (6, 29, 5), (1, 31, 5), (9, 31, 4), (12, 32, 5), (4, 33, 5), (45, 33, 4), (48, 34, 5), (51, 35, 4), (62, 28, 5), (64, 35, 6), (62, 39, 5), (64, 46, 8), (62, 50, 5), (1, 40, 6), (5, 41, 6), (9, 41, 5), (41, 48, 5), (44, 49, 5), (47, 49, 4), (18, 49, 4), (21, 49, 5)],
    front=[(36, 48, 5), (28, 47, 6), (33, 48, 8), (30, 49, 6)],
    near=[(-1, 55), (8, 56), (18, 56.4), (30, 57), (38, 58), (43, 61), (47, 67)],
    elk=[('bull', 10, 64, False), ('calf', 23, 61, True), ('cow2', 34, 64, False)],
    beds=[('bell', -2, 61), ('brush', 4, 64), ('yarrow low', -1, 64), ('yarrow low', 17, 66), ('bell low', 30, 66), ('brush low', 44, 66)])


def still(art):
    """The parts that never change, and the parts that stand in front of the road."""
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='wy_day')
    far = np.round(curve(P['far'], XX))
    T.put(YY >= far, 'wy_rock', 5.6 + 1.0 * (YY == far))
    top = np.round(curve(P['top'], XX))
    slope(T, P['spurs'], top)
    T.put(YY == top, 'wy_meadow', 8.0)
    cliffs(T, P['cliffs'])
    notch(T, P['notch'], P['mid'])
    spruces(T, P['trees'])
    R = road(T, P['road'])
    bridge(T, *P['bridge'][:2], R, P['bridge'][2])
    return T, R


# The story, by pose. The van drives down and the small car climbs; each takes TRIP poses from one end of the road to the other, quicker the wider (and nearer) the road is.
TRIP, VAN_IN, CAR_IN = 22, 20, 4
# the elk that looks up: the pose from which each drawing holds; the bull grazes for a while in the middle of the loop
COW = [(0, 'graze'), (5, 'mid'), (6, 'up'), (15, 'mid'), (16, 'graze')]
BULL = [(0, 'bull'), (17, 'bull low'), (26, 'bull')]
SHADOW = dict(start=7, stop=25, lift=-1.3)
WIND = dict(start=20, cross=7.0, rise=2.0, fall=4.0)


def place(p, art, kind):
    """How far along the road a vehicle is at pose p, or None while it is off the panel."""
    _, _, w, d = along(PLAN[art]['road'])
    t = np.concatenate([[0], np.cumsum(np.diff(d) / w[1:] ** 0.5)])
    u = ((p - (VAN_IN if kind == 'van' else CAR_IN)) % BEATS) / TRIP
    if u > 1:
        return None
    return float(np.interp((u if kind == 'van' else 1 - u) * t[-1], t, d))


def breath(p, x):
    """A breath of wind at pose p in column x, 0 to 1: one a loop, from left to right."""
    t = p - WIND['start'] - WIND['cross'] * np.asarray(x, float) / N
    return np.where(t < WIND['rise'], ease(t / WIND['rise']), 1 - ease((t - WIND['rise']) / WIND['fall']))


def cloud_shadow(p, art):
    """The steps one soft cloud's shadow takes away at pose p: two joined rounds sliding from left to right up the slope, gone before the loop joins."""
    u = (p - SHADOW['start']) / (SHADOW['stop'] - SHADOW['start'])
    if not 0 < u < 1:
        return np.zeros((N, N))
    x, y = -24 + 112 * u, (30 if art else 42) - 8 * u
    r = np.minimum(np.hypot((XX - x) / 17, (YY - y) / 9), np.hypot((XX - x - 11) / 13, (YY - y + 4) / 8)) + 0.25 * (vn(XX - round(x), YY - round(y), 5, 4) - 0.5)
    s = SHADOW['lift'] * ease((1.25 - r) / 0.5)
    if not art:
        s = s * np.where((XX > 6) & (XX < 58), np.clip((YY - 28) / 4, 0, 1), 1)
    return whole(s, 4)


_STILL = {}


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    T = Tones()
    S, R = _STILL[art]
    over(T, S)
    W = Tones()
    fall(W, P['falls'], p, -1 if art else 27)
    over(T, W, ~R)
    for kind in ('car', 'van'):
        at = place(p, art, kind)
        if at is not None:
            V = Tones()
            vehicle(V, kind, art, at)
            over(T, V, None if art else (YY > 27) | (XX > 54))
    spruces(T, P['front'])
    near = np.round(curve(P['near'], XX))
    deep = YY - near
    T.put(deep >= 0, 'wy_meadow', whole(np.select([deep == 0, deep < 5], [6.8, 6.2], 5.4) - 2.6 * (YY > 60 + 2 * vn(XX, 0 * XX, 4, 7)) + 0.9 * (vn(XX * 0.5, YY, 3, 5) > 0.6), 1))
    for kind, x, y, flip in P['elk']:
        pose = {'cow': 'graze', 'calf': 'calf'}.get(kind) or [h for q, h in (BULL if kind == 'bull' else COW) if p >= q][-1]
        rows = ELK[pose]
        T.sprite(rows, x, y, ELK_INKS, flip=flip)
    flowers(T, P['beds'], lambda x: breath(p, x))
    uncross(T)
    return T


LAND = ('wy_bighorn_rock', 'wy_meadow', 'wy_pine', 'wy_travertine', 'wy_log', 'wy_rock')


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im, cloud_shadow(p, art) * (YY >= np.round(curve(PLAN[art]['top'], XX))), LAND)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'mountainside')


if __name__ == '__main__':
    skies = {'late morning': [(y, pk.shade('wy_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
