"""snowy-range-flowers: scarlet paintbrush and blue-and-white columbine beside a clear blue lake under the long quartzite wall of the Snowy Range, in the Wyoming series on a 64x64 LED panel.

The picture. Seen from low down, a near bank of paintbrush and columbine, large and crisp, fills the lower left corner and the left side. Beyond it lies an intense blue lake, turquoise toward us with stones on its bed, and
a wall of silver and slate-blue rock runs the full width: a level, broken crest, ribs that fan and widen downward, snow aslant in the gullies and a long drift down to the water. A marmot lies on a flat sunlit rock.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A breath of wind nods the flowers one after another from the left while a cloud's shadow slides along the wall. A hummingbird comes in over the lake
from the right, hovers at a columbine and at a magenta paintbrush and leaves the way it came. The marmot sits up, whistles with a small stretch, looks round and settles flat again.

The face. The wall stands lower, under an even patch of noon sky with a small cloud in each side column. Nothing at x 10-54 above row 28 changes.

Light: high noon sun from the upper left. Text: the series' day pair. From the opener (teton_meadow.py): three ramps, Tones, over, poly, uncross, inks, sky, vn and the beat. Its own: the wy_snowy_* ramps; wall (RIBS, SNOW and
LEDGES are columns and shares of the way from crest to foot, so one drawing serves both versions); lake; COLUMBINE and BRUSH, flowers drawn by hand; MARMOT and BIRD."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'snowy-range-flowers'
FRAMES, SPEED = 48, 200
META = {"title": "Snowy Range", "category": "nature",
        "description": "Red paintbrush and blue columbine nod beside a clear blue lake under the snowy wall of the Snowy Range in Wyoming, where a marmot whistles and a hummingbird drops by. "
                       "#wyoming #wildflowers #pixelart"}
# the series' day pair, dark on pale
TEXT = ('#0E1C52', '#520C3A')

pk.register_ramps({
    # from the opener
    # high clear day sky: deep blue (0-1), sky blue (2-4), pale blue (5-6), silver (7-8), cream (9-10)
    'wy_day': pk.make_ramp(['#2E74D0', '#509AE8', '#82BEF6', '#B4DCFA', '#DEEEF8', '#FFF6E2']),
    # pine and spruce: ink blue (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'wy_pine': pk.make_ramp(['#0E1C46', '#123C5A', '#1C6258', '#408C56', '#90BC60', '#F0E694']),
    # meadow grass: blue shade (0-1), teal (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'wy_meadow': pk.make_ramp(['#14305E', '#17586A', '#2A8660', '#62B054', '#B4D666', '#FAF2A4']),
    # this design's own. Quartzite at noon: navy shade (0-1), slate blue (2-4), silver blue (5-7), pale silver (8), warm white (9-10)
    'wy_snowy_quartz': pk.make_ramp(['#24306A', '#465A98', '#6E80B4', '#A0A8CA', '#D2CCD2', '#FFF2DC']),
    # snow at noon: blue shade (0-3), pale blue (4-6), white (8-10)
    'wy_snowy_firn': pk.make_ramp(['#4C74C8', '#7CA2E6', '#ACCCF8', '#DCECFE', '#FFFEF6', '#FFFEF6']),
    # a clear high lake: deep blue (0-3), intense blue (4-5), turquoise (6-8), shine (9-10)
    'wy_snowy_lake': pk.make_ramp(['#0A2478', '#0E44AC', '#1470D8', '#18A6DC', '#58D8CE', '#F2FFF0']),
    # scarlet paintbrush: wine (0-1), crimson (2-3), scarlet (4-5), orange red (6-7), pale tip (8-10)
    'wy_snowy_scarlet': pk.make_ramp(['#3E0C38', '#86123C', '#CE1E36', '#FA4A30', '#FF8C50', '#FFDC9C']),
    # magenta paintbrush: plum (0-1), purple red (2-3), magenta (4-5), pink (6-7), pale tip (8-10)
    'wy_snowy_magenta': pk.make_ramp(['#3A0E50', '#801A70', '#C62688', '#F456A2', '#FF9AC4', '#FFE0E8']),
    # columbine: indigo (0-1), violet blue (2-4), clear blue (5-7), lilac white (8), white (9-10)
    'wy_snowy_columbine': pk.make_ramp(['#1E1E7C', '#3A3EC4', '#5C6CF2', '#8EA4FF', '#CCD6FA', '#FFFEF6']),
    # a marmot's coat: dark brown (0-2), brown (3-4), golden brown (5-7), buff (8), cream (9-10)
    'wy_snowy_marmot': pk.make_ramp(['#24142E', '#56302E', '#94542A', '#D28A36', '#F4C068', '#FFF0CC']),
    # a columbine's heart and the bird's bill side: ochre to yellow
    'wy_snowy_heart': pk.make_ramp(['#7A3A28', '#D08020', '#FFBC20', '#FFE05C', '#FFF6BC']),
    # a hummingbird: dark green (0-2), emerald (4-6), gold green (7-8)
    'wy_snowy_bird': pk.make_ramp(['#0A2A3A', '#0E6A4C', '#2CB45C', '#A0E46A', '#F0FFD0']),
    # stones on the bed seen through clear water: deep teal (0-2), sea green (3-6), pale green (7-10)
    'wy_snowy_bed': pk.make_ramp(['#0E4E84', '#1C7A9A', '#3E9EA2', '#7CC8B4', '#C8F0D0']),
})
FINE = ('wy_day',)          # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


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


def sky(T, stops, glow=None, ramp='wy_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or a fire."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the quartzite wall

def down(P, u, x):
    """The panel row at share u of the way from the crest (0) to the wall's foot (1) in column x."""
    top = np.interp(x, *zip(*P['crest']))
    return top + u * (P['foot'] - top)


# ridges by hand, fanning from the crest's higher stretches: (column and share where each starts, column and share where it ends, how far its lit side and its shaded side reach at the foot)
RIBS = [(3, 0.0, -5, 0.72, 3, 5), (6, 0.0, 7, 0.60, 2, 5), (14, 0.0, 8, 0.80, 2, 4), (17, 0.10, 18, 0.62, 3, 3), (22, 0.0, 24, 0.74, 3, 6),
        (31, 0.0, 25, 0.56, 4, 2), (33, 0.0, 34, 0.84, 4, 5), (36, 0.06, 43, 0.60, 2, 4), (45, 0.0, 44, 0.78, 2, 6), (48, 0.14, 53, 0.58, 2, 3), (56, 0.0, 54, 0.82, 3, 3), (59, 0.10, 63, 0.70, 3, 5)]
# snow by hand, as corners (column, share): tongues lying aslant in the gullies, unlike in length
SNOW = [[(10.4, 0.08), (12, 0.10), (9, 0.40), (4.6, 0.72), (1, 0.94), (-2, 0.94), (4, 0.62), (7.4, 0.36)],
        [(18.4, 0.02), (20.6, 0.06), (20.6, 0.30), (23.6, 0.56), (29, 0.84), (32, 0.98), (25, 0.94), (20.6, 0.66), (18.6, 0.36)],
        [(28.4, 0.44), (30.6, 0.36), (30.4, 0.56), (28, 0.70)],
        [(39.6, 0.04), (41.6, 0.04), (42.6, 0.26), (47.4, 0.50), (51, 0.66), (46, 0.60), (41.4, 0.40)],
        [(49.6, 0.72), (52, 0.70), (46, 0.98), (41, 0.98)],
        [(61.4, 0.04), (63, 0.08), (61.4, 0.36), (59, 0.62), (57, 0.60), (60, 0.34)]]
# level-ish ledges that hold a little snow: (column, share, length, rows it falls to the right)
LEDGES = [(13, 0.40, 3, 1), (35, 0.30, 3, 1), (55, 0.26, 3, 1)]


def wall(T, P):
    """The long quartzite wall: a level, broken crest; upright ribs, each a lit and a shaded face that widen downward and break into slabs; scree; snow aslant in the gullies and one long drift along the water."""
    crest = np.round(np.interp(XX, *zip(*P['crest'])))
    foot = P['foot']
    on = (YY >= crest) & (YY <= foot)
    u = (YY - crest) / (foot - crest)
    slab = np.floor((YY + 0.5 * XX) / 4)
    tone = 4.6 + 1.0 * (_hash(np.floor((XX + 0.5 * YY) / 4), slab, 4) - 0.5) + 1.2 * np.clip((u - 0.55) / 0.3, 0, 1)
    for i, (x0, u0, x1, u1, wl, wr) in enumerate(RIBS):
        v = np.clip((u - u0) / (u1 - u0), 0, 1)
        jog = np.round(1.4 * (_hash(np.floor((YY + 2 * i) / 3), 0 * YY, i) - 0.5))
        d = XX - np.round(x0 + (x1 - x0) * v + jog * (v > 0.1))
        inside = (u >= u0) & (u <= u1 + 0.12 * (_hash(XX, 0 * XX, i + 40) - 0.5))
        grain = _hash(0 * XX + i, np.floor((YY + 0.6 * d + i) / (3 + i % 3)), 7) - 0.5
        lit = inside & (d <= 0) & (d > -1.5 - wl * v)
        dark = inside & (d > 0) & (d < 1.2 + wr * v)
        fade = 1.6 * np.clip((v - 0.6) / 0.4, 0, 1)
        tone = np.where(lit, 6.8 + 0.8 * grain + 0.7 * (d == 0) - 0.5 * fade, tone)
        tone = np.where(dark, 2.2 + 1.0 * grain + 0.9 * (d > 1 + 0.6 * wr * v) + fade, tone)
    T.put(on, 'wy_snowy_quartz', whole(tone, 2))
    T.put(on & (YY == crest) & (T.step < 6), 'wy_snowy_quartz', 5.6)
    for i, pts in enumerate(SNOW):
        m = poly([(x, down(P, w, x)) for x, w in pts], np.round(1.2 * (_hash(np.floor(YY / 2), 0 * YY, i + 60) - 0.5))) & on
        right = m & ~np.roll(m, -1, axis=1)
        T.put(m, 'wy_snowy_firn', 8.5)
        T.put(right, 'wy_snowy_firn', 5.0)
    for x, w, long, fall in LEDGES:
        for q in range(long):
            r = round(down(P, w, x)) + round(fall * q / long)
            T.dot(x + q, r, 'wy_snowy_firn', 8.0)
            T.dot(x + q, r + 1, 'wy_snowy_quartz', 2.6)
    # the long drift at its foot: a lumpy upper edge, blue below, down to the water
    edge = np.interp(XX, *zip(*P['drift'])) + 1.2 * (vn(XX, 0 * XX, 3.0, 21) - 0.5)
    m = (YY >= np.round(edge)) & (YY <= foot)
    T.put(m, 'wy_snowy_firn', whole(8.6 - 1.5 * (YY - np.round(edge)) * (vn(XX, 0 * XX, 5.0, 8) > 0.35), 2))
    T.put(m & (YY == foot), 'wy_snowy_firn', whole(3.4 + 1.6 * (vn(XX, 0 * XX, 4.0, 5) > 0.5), 2))
    # dark low trees on the scree, two unlike clumps
    for x, r, rows in P['trees']:
        T.sprite(rows, x, r, dict(d=('wy_pine', 2.0), l=('wy_pine', 4.2)))


# ---- the sky's clouds

CLOUDS = {'big': ['......www.....', '...wwwwwww....', '.wwwwwwwwwwww.', 'wwwwwvwwwwvwww', '..vvvvvvvvvv..'], 'small': ['....ww..', '.wwwwww.', 'wwwwvwww', '..vvvv..']}


def clouds(T, P):
    for kind, x, r in P['clouds']:
        T.sprite(CLOUDS[kind], x, r, dict(w=('wy_snowy_firn', 8.6), v=('wy_snowy_firn', 5.6)))


# ---- the lake

def lake(T, P, p):
    """Clear water: deep blue under the wall, turquoise toward the near shore, where stones show on the bed; a few glints that swell and dim, and floes of last winter's ice."""
    foot = P['foot']
    near_ = np.interp(XX, *zip(*P['shore'])) - YY                      # rows up from the near shore
    s = np.interp(near_, [-1, 2, 5, 9, 14], [7.8, 7.0, 5.6, 4.2, 3.2])
    s = np.where(YY < foot + 4, np.minimum(s, 3.0), s)
    s = whole(s + 0.9 * (vn(XX / 6.0, YY, 1.0, 3) - 0.5), 1.25)
    T.put(YY > foot, 'wy_snowy_lake', s)
    for x, y, w, h, tone in P['bed']:                       # stones on the bed, seen through green water
        m = ((XX - x) / w) ** 2 + ((YY - y) / h) ** 2 < 1
        T.put(m, 'wy_snowy_bed', tone)
        T.put(m & ~np.roll(m, 1, axis=0), 'wy_snowy_bed', tone + 2.5)
    for x, r, rows in P['ice']:
        T.sprite(rows, x, r, dict(w=('wy_snowy_firn', 8.6), v=('wy_snowy_firn', 5.0), t=('wy_snowy_lake', 7.6), d=('wy_snowy_lake', 2.0)))
    for i, (y, marks) in enumerate(P['glints']):
        for j, (x, long) in enumerate(marks):
            lift = 1.0 * math.sin(2 * math.pi * p / BEATS + 1.9 * i + 2.3 * j)
            for q in range(x, x + long):
                T.dot(q, y, 'wy_snowy_lake', 7.6 + lift)


# ---- the marmot and its rock

# facing left: k dark cap and back, b brown back, g golden brown, y buff belly, w pale muzzle, x eye and nose, t tail
MARMOT = {
    'flat': ['..k..........', '.bkkb........', 'xwxkggbbb....', '.wwgggbbbbb..', '..yygggbbbbbt', '..ygyyggggttt'],
    'half': ['..k.........', '.bkkb.......', 'xwxkgg......', '.wwgggbbb...', '..yygggbbbb.', '..yygggbbbbt', '..ygyygggttt'],
    'up': ['..k.....', '.bkkb...', 'xwxkgg..', '.wwgggb.', '..yyggb.', '.gyyggbb', '.ggyggbbb', '.yyygggbb', '.yyygggbbt', '.ggyygggttt'],
    'whistle': ['..wkk...', 'xwxkkb..', '.xwkgg..', '..wggb..', '..yyggb.', '..yyggb.', '.gyyggbb', '.ggyggbbb', '.yyygggbb', '.yyygggbbt', '.ggyygggttt'],
    'back': ['....k...', '..bkkb..', '..ggkxwx', '..gggww.', '..yyggb.', '.gyyggbb', '.ggyggbbb', '.yyygggbb', '.yyygggbbt', '.ggyygggttt']}
MARMOT_INKS = dict(k=('wy_snowy_marmot', 1.6), b=('wy_snowy_marmot', 3.4), g=('wy_snowy_marmot', 5.6), y=('wy_snowy_marmot', 7.6), w=('wy_snowy_marmot', 9.4), x=('wy_snowy_marmot', 0.0), t=('wy_snowy_marmot', 2.4))
ACTS = [(0, 'flat'), (22, 'half'), (23, 'up'), (24, 'whistle'), (26, 'up'), (27, 'back'), (29, 'up'), (30, 'half'), (31, 'flat')]


def rock(T, P):
    """A flat sunlit slab in the shallows, running off the panel: a warm top, two leaning faces, a wet foot."""
    for pts, tone in P['rock']:
        T.put(poly(pts), 'wy_snowy_quartz', tone)


def marmot(T, P, p):
    T.sprite(MARMOT[[a for q, a in ACTS if p >= q][-1]], *P['marmot'], MARMOT_INKS)


# ---- flowers

COLUMBINE = {
    'open': ['.....B.....', '....BB.....', '.BBWBBWbb..', '..BWWwWWbb.', '..WWyywWW..', '.BWWyyoWwb.', 'BBBwWwwwbbb', '...bwbww...', '...bb.bb...', '...b...b...'],
    'turned': ['...BB......', '...BBW.bb..', '..WBBWWbbb.', '.WWWwWWWb..', 'BBWyywWw...', 'BBwyyowwbb.', '..wwwbw.bb.', '...bbb.....', '...bb......'],
    'nod': ['.......s..s', '......s..s.', '.BB..sB.s..', '..BBBBBb...', '.BWWwWBbbb.', 'BWWWwWWw.bb', 'B.WWywWw...', '...yoy.....']}
COLUMBINE_INKS = dict(B=('wy_snowy_columbine', 5.4), b=('wy_snowy_columbine', 3.0), s=('wy_snowy_columbine', 5.0), W=('wy_snowy_columbine', 10), w=('wy_snowy_columbine', 8.0), y=('wy_snowy_heart', 6.0), o=('wy_snowy_heart', 3.0))
BRUSH = {
    'tall': ['...t...', '.t.r.t.', '.r.rtr.', 't.rrR..', 'rt.rR.t', '.rrRRtr', '..rRtR.', 't.trRR.', 'rrrR..t', '.rRRrtr', '..rRRR.', '.trRd..', '..rd...', '...g...'],
    'mid': ['..t...', 't.r.t.', 'rtrR..', '.rrR.t', '..rRtr', 't.rRR.', 'rrRR..', '.rRRt.', '..Rd..', '..g...'],
    'small': ['.t..', '.r.t', 'trrr', '.rR.', 'trRr', '.Rd.', '..g.']}


def rim(T, rows, x, foot, step=1.2):
    """A 1 px dark green line round a near flower, so that its petals stay apart from what is behind it."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    T.dot(x + i + a, foot - len(rows) + 1 + j + b, 'wy_meadow', step)


def stem(T, x0, y0, x1, y1, step=4.6):
    """A thin stem from a flower down to the bank, bowing a little."""
    for y in range(int(y0), int(y1) + 1):
        u = (y - y0) / max(1, y1 - y0)
        T.dot(x0 + (x1 - x0) * u ** 1.6, y, 'wy_meadow', step)


def columbine(T, x, foot, kind, flip=False, nod=0):
    rows = [r[::-1] if flip else r for r in COLUMBINE[kind]]
    if kind in ('open', 'turned', 'nod'):
        rim(T, rows, x + nod, foot)
    T.sprite(rows, x + nod, foot, COLUMBINE_INKS)


def brush(T, x, foot, kind, colour, flip=False, nod=0, light=0.0):
    ramp = 'wy_snowy_' + colour
    ink = dict(t=(ramp, 7.4), r=(ramp, 5.4), R=(ramp, 3.8), d=(ramp, 2.0), D=(ramp, 1.8), g=('wy_meadow', 4.6))
    rows = [r[::-1] if flip else r for r in BRUSH[kind]]
    if kind in ('tall', 'mid'):
        rim(T, rows, x, foot)
    for j, row in enumerate(rows):
        row = ''.join('D' if ch == '.' and j > 1 and 0 < i < len(row) - 1 and '.' not in (row[i - 1], row[i + 1]) else ch for i, ch in enumerate(row))          # the gaps between bracts are wine red
        T.sprite([row], x + (nod if j < len(rows) * 0.55 else 0), foot - len(rows) + 1 + j, ink, light=light)


def bank(T, P):
    """The near bank: dark leaves under the flowers, lighter blades along its upper edge."""
    edge = np.interp(XX, *zip(*P['bank']))
    ragged = np.round(edge + 2.4 * (_hash(XX, 0 * XX, 12) - 0.5))
    on = YY >= ragged
    d = YY - ragged
    T.put(on, 'wy_meadow', whole(1.8 + 1.6 * (d < 3) + 1.5 * (vn(XX * 1.4, YY * 0.6, 2.4, 5) - 0.4), 1))
    for x, y, rows in P['leaves']:
        T.sprite(LEAVES[rows], x, y, dict(L=('wy_meadow', 6.6), l=('wy_meadow', 5.0), d=('wy_meadow', 3.2)))


LEAVES = {'lobed': ['.LL.Ll.', 'LLlLLll', '.lLlld.', 'Ll.l.ld', '...d...'], 'blade': ['....L', '...L.', '..Ll.', '..l..', '.Ll..', '.l...', 'l....'], 'blade2': ['L....', '.L...', '.lL..', '..l..', '..lL.', '...l.']}


# ---- the hummingbird: facing left. g green back, G lit green, r rose throat, w white breast, k bill and eye, v the wings' pale blur
BIRD = {'a': ['....vv...', '..GGvvv..', 'kkkGGvv..', '..rwGg...', '...wwGg..', '.....wGg.', '.......gg'], 'b': ['.........', '..GG.vvv.', 'kkkGGvvvv', '..rwGvv..', '...wwGg..', '.....wGg.', '.......gg']}
BIRD_INKS = dict(g=('wy_snowy_bird', 2.4), G=('wy_snowy_bird', 6.4), r=('wy_snowy_magenta', 5.0), w=('wy_snowy_firn', 8.0), k=('wy_snowy_bird', 0.4), v=('wy_snowy_firn', 6.4))


def bird(T, P, p):
    if p in P['bird']:
        x, y, flip = P['bird'][p]
        rows = BIRD['ab'[p // 2 % 2]]
        T.sprite(rows, x, y, BIRD_INKS, flip=flip)


# ---- the picture

TREE = ['..d....d.', '.dld..dl.', '.dldd.dld', 'ddldddldd']
TREE2 = ['.d...', 'dldd.', 'ddldd']
PLAN = {
    True: dict(
        sky=[(0, 0.0), (7, 1.5), (14, 3.0)],
        crest=[(-2, 14), (2, 13), (4, 12), (6, 12), (7, 13.4), (10, 13), (12, 11), (14, 10.6), (16, 11), (17, 12.4), (20, 11.6), (22, 11), (24, 12), (27, 11), (29, 10), (33, 9.6), (35, 10.4), (37, 12), (41, 12), (44, 13), (46, 11.6), (49, 12), (51, 13.6), (54, 13), (57, 14), (60, 14.4), (62, 13.6), (66, 14)],
        foot=33, drift=[(-1, 31), (8, 30), (16, 31.4), (24, 29), (30, 29.6), (38, 31.4), (46, 30), (54, 31), (64, 30)],
        trees=[(50, 33, TREE)], clouds=[('big', 42, 6), ('small', 11, 5)],
        shore=[(0, 38), (30, 51), (42, 54), (64, 54)],
        bed=[(38.0, 52.0, 2.6, 1.7, 3), (33.5, 48.4, 2.0, 1.4, 4), (42.5, 56.4, 2.4, 1.6, 2), (53, 61, 3.2, 1.4, 3), (61, 60.6, 2.2, 1.2, 4), (40.4, 48.0, 1.6, 1.0, 5)],
        ice=[(39, 38, ['..www...', 'wwwwvvw.', '.tttttt.']), (28, 36, ['.www.', 'ttttt'])],
        glints=[(36, [(56, 4)]), (40, [(33, 3)]), (42, [(38, 4)]), (46, [(40, 3)]), (50, [(41, 2)])],
        rock=[([(43, 51), (46, 49), (66, 48), (66, 58), (60, 58.6), (52, 57), (46, 57.6), (44, 55)], 3.6), ([(51, 53), (58, 51), (66, 52), (66, 58), (60, 58.6), (55, 57)], 5.2), ([(42.4, 51.4), (46, 48.6), (52, 48), (66, 47.4), (66, 51), (59, 52), (54, 51.4), (50, 53)], 8.2), ([(46, 48.6), (52, 48), (66, 47.4), (66, 49), (55, 49.6)], 9.2), ([(57.4, 52), (58.6, 52), (60, 58.4), (59, 58.4)], 1.6)],
        marmot=(48, 48),
        bank=[(-1, 31), (6, 33), (12, 38), (20, 45), (28, 52), (38, 57), (50, 61), (56, 64), (64, 68)],
        leaves=[(0, 44, 'lobed'), (12, 52, 'lobed'), (2, 63, 'lobed'), (24, 62, 'lobed'), (36, 64, 'lobed'), (20, 46, 'blade'), (30, 54, 'blade2'), (42, 61, 'blade'), (7, 47, 'blade2'), (17, 60, 'blade'), (-1, 56, 'lobed'), (21, 52, 'blade2')],
        flowers=[('brush', 11, 45, 'mid', 'scarlet', False, 60), ('brush', -2, 39, 'mid', 'magenta', False, 60), ('brush', 25, 56, 'mid', 'magenta', True, 64),
                 ('col', 14, 41, 'nod', False, 60), ('col', 1, 36, 'turned', False, 60), ('brush', 4, 52, 'tall', 'scarlet', False, 64), ('col', 11, 54, 'open', False, 64), ('brush', 22, 63, 'tall', 'scarlet', True, 66),
                 ('brush', 14, 65, 'mid', 'magenta', False, 66), ('col', -1, 63, 'turned', True, 66), ('col', 30, 63, 'turned', False, 66), ('brush', 42, 65, 'mid', 'scarlet', False, 66), ('brush', 50, 65, 'small', 'magenta', False, 66)],
        bird={p: (x, y, p > 18) for p, x, y in ((8, 58, 41), (9, 50, 41), (10, 42, 41), (11, 34, 43), (12, 26, 44), (13, 26, 44), (14, 26, 44), (15, 31, 48), (16, 32, 51), (17, 32, 51), (18, 32, 51), (19, 39, 46), (20, 48, 41), (21, 57, 41))}),
}
def lower(pts, by):
    return [(x, y + by) for x, y in pts]


PLAN[False] = dict(
    PLAN[True], sky=[(0, 1.9), (12, 2.4), (24, 3.6), (30, 4.4)],
    crest=[(x, 28.6 + 0.8 * (y - 11.6)) for x, y in PLAN[True]['crest']], foot=40, drift=lower(PLAN[True]['drift'], 7.4), trees=[(34, 40, TREE2)], clouds=[('small', 1, 8), ('small', 56, 15)],
    ice=[(38, 43, ['..www...', 'wwwwvvw.', '.tttttt.']), (58, 43, ['.www.', 'ttttt'])],
    glints=[(42, [(28, 3)]), (45, [(38, 4)]), (48, [(42, 3)]), (51, [(40, 2)]), (54, [(43, 2)])],
    rock=[(lower(pts, 5), tone) for pts, tone in PLAN[True]['rock']], marmot=(48, 53),
    shore=[(0, 42), (30, 54), (42, 57), (64, 57)], bed=[(37.6, 55.4, 2.6, 1.7, 3), (42, 59.4, 2.4, 1.5, 2), (61, 62.6, 2.2, 1.2, 4)],
    bird={p: (x, max(47, y), f) for p, (x, y, f) in PLAN[True]['bird'].items()})
WIND = dict(start=2, cross=9.0, rise=1.5, fall=3.0)


def breath(p, x):
    """A breath of wind at pose p in column x, 0 to 1: one a loop, from left to right."""
    t = p - WIND['start'] - WIND['cross'] * np.asarray(x, float) / N
    return np.where(t < WIND['rise'], ease(t / WIND['rise']), 1 - ease((t - WIND['rise']) / WIND['fall']))


def shade_of_cloud(p, art):
    """The steps a small cloud's shadow takes from the wall at pose p: it slides in at the left and is gone at the right before the loop joins."""
    c = -20 + 4.4 * (p - 1)
    d = np.abs(XX + 0.5 * (YY - 20) - c) + 4 * (vn(XX, YY, 6.0, 9) - 0.5)
    return -2.0 * ease((17 - d) / 9) * (1 if art else (YY >= 28) | (XX < 10) | (XX > 54))


def flowers(T, P, p):
    for what, x, y, kind, *rest in P['flowers']:
        nod = int(round(float(breath(p, max(0, x)))))
        if what == 'brush':
            colour, flip, root = rest
            if x >= 0:
                stem(T, x + 3, y, x + 3, root)
            brush(T, x, y, kind, colour, flip, nod)
        else:
            flip, root = rest
            stem(T, x + 6 + nod, y - 4, x + 6, root)
            columbine(T, x, y, kind, flip, nod)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    clouds(T, P)
    W = Tones()
    wall(W, P)
    if 1 <= p <= 28:
        W.step = np.where(W.step >= 0, np.clip(W.step + whole(shade_of_cloud(p, art), 2), 0, 10), -1)
    over(T, W)
    lake(T, P, p)
    rock(T, P)
    marmot(T, P, p)
    bank(T, P)
    flowers(T, P, p)
    uncross(T)
    bird(T, P, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'flowers')


if __name__ == '__main__':
    skies = {'noon': [(y, pk.shade('wy_day', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
