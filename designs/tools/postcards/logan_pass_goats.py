"""logan-pass-goats: two mountain goats and a kid cross a boardwalk at Logan Pass while hikers wait, for the Montana series on a 64x64 LED panel.

The picture. A clear morning high in Glacier. A grey plank boardwalk runs up from our feet through a green meadow and bends away to the right. Two white mountain goats, deep in the shoulder, shaggy in the leg, with slim black horns and a beard,
and a kid half their length walk over it in file toward a rocky knoll at the left. Three small hikers, two in sun hats, with daypacks, stand well back on the boards, and the first holds out a hand to keep the others there. Drifts of yellow, pink and
orange flowers lie in the grass, a few patches of snow are left, and a layered, sharp-topped mountain of our own stands behind.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The goats walk on and go behind the knoll one by one. The kid stops on the planks, turns to look at the hikers, turns back and skips twice to catch up. The boards are
empty for a moment and the hand comes down. Then the file comes in from the right on the same lap, each animal only after it has gone, the hand goes up again, and they stand where they began.

The face. The mountain keeps to the left column under a plain sky. Nothing at x 10-54 above row 28 changes.

Ramps and helpers are the series' own, copied from going_to_the_sun.py. New here: massif (a layered mountain from hand-laid faces), walk (the boardwalk), meadow and drifts (flowers), knoll, GOATS and goat, HIKERS."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'logan-pass-goats'
FRAMES, SPEED = 48, 200
META = {"title": "Logan Pass", "category": "nature",
        "description": "Two mountain goats and a kid cross the boardwalk at Logan Pass in Glacier, among alpine flowers, while three hikers stand back and let them by. "
                       "#montana #mountaingoat #pixelart"}
TEXT = ('#08244A', '#561804')           # the series' dark pair, for pale skies

# The series' ramps this picture uses: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'mt_day': pk.make_ramp(['#2C7CDC', '#4C9EEC', '#7CC0F6', '#BEDCF4', '#FBDCC2', '#FFC890']),
    'mt_range': pk.make_ramp(['#34509C', '#5870B8', '#8C8AC8', '#CCA0B8', '#FCC6A0', '#FFEAC4']),
    'mt_rock': pk.make_ramp(['#1C1A48', '#3E3870', '#6E5A90', '#AC8AA0', '#E2BEAA', '#FFECCE']),
    'mt_rust': pk.make_ramp(['#32143E', '#682648', '#A84246', '#DC744C', '#FAB078', '#FFE6BE']),
    'mt_snow': pk.make_ramp(['#3C68B8', '#6C9CDC', '#A6CCF0', '#DAEAF6', '#FFF6E2', '#FFFFFA']),
    'mt_meadow': pk.make_ramp(['#0C4858', '#14744E', '#3CA44A', '#84CC50', '#CCE86E', '#FAFABA']),
    'mt_spruce': pk.make_ramp(['#071A3E', '#0A3852', '#125E5C', '#30866A', '#78B68A', '#CEE8BC']),
    'mt_goat': pk.make_ramp(['#586EB4', '#94A2D8', '#CCC8E6', '#F2DED8', '#FFF2D8', '#FFFFF4']),
    'mt_butter': pk.make_ramp(['#6C2E50', '#BE6444', '#F4A238', '#FFD04C', '#FFEA94', '#FFFBDC']),
    'mt_brush': pk.make_ramp(['#4C1446', '#9A2444', '#E8483C', '#FF7E4C', '#FFB884', '#FFEAD2']),
    'mt_bloom': pk.make_ramp(['#44308C', '#8048BC', '#C86CD0', '#F49EDA', '#FFD4EA', '#FFFCF8']),
    'mt_wood': pk.make_ramp(['#281F54', '#52447A', '#8C6A98', '#C898A0', '#ECCAAC', '#FFF0D2']),
    'mt_skin': pk.make_ramp(['#34142E', '#683034', '#A2583A', '#DA9060', '#FAC098', '#FFE8D2']),
    'mt_denim': pk.make_ramp(['#101C56', '#204288', '#3870BC', '#6AA4E0', '#AAD2F4', '#F0F8F6']),
    'mt_aqua': pk.make_ramp(['#10305E', '#126A8A', '#22A4AC', '#5CD4C8', '#AEF0DE', '#F2FEF2']),
    'mt_steel': pk.make_ramp(['#070920', '#141840', '#283262', '#50649C', '#92A6D4', '#E2EAF6']),
    'mt_bison': pk.make_ramp(['#1E0E30', '#4E2434', '#844034', '#BC6A42', '#EEAA70', '#FFE8C6']),
    'mt_white': pk.make_ramp(['#5066B4', '#8C9CD8', '#C6CAEC', '#F2E6E2', '#FFF4DC', '#FFFFF8']),
    # this picture's own: old grey boards, plum grey in shade, silver, warm pearl in the sun
    'mt_logan_board': pk.make_ramp(['#2E2850', '#5E5474', '#8E8292', '#BCACA8', '#E2D0B8', '#FFF2DA']),
})
FINE = ('mt_day',)                      # laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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


BEATS = beat(FRAMES - 1) + 1            # 32 poses a loop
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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def sky(T, stops, glow=None, ramp='mt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


def outline(pts):
    """For every column the row of a line through (column, row) points."""
    e = sorted(pts)
    return np.interp(XX, [q[0] for q in e], [q[1] for q in e])


# ---- the place

def massif(T, P):
    """The mountain: hand-laid faces (polygon, step), sunlit on the left and shaded on the right; one set of level beds, thick and thin, runs through all of them as broken dark and light lines, with thin rust beds; snow on a few ledges."""
    whole_ = np.zeros((N, N), bool)
    s = np.zeros((N, N))
    rough = np.round(1.4 * (vn(XX, YY, 2.6, 5) - 0.5))
    for pts, step in P['faces']:
        on = poly(pts, rough)
        whole_ |= on
        s = np.where(on, step, s)
    dip = np.floor(YY + 0.22 * XX - 4 + 1.6 * vn(XX, 0 * XX, 9.0, 7) + 0.5)
    for i, (row, deep, rust) in enumerate(P['beds']):
        shows = vn(XX, np.full((N, N), 9.0 * i), 4.0, 21) < 0.58
        s = np.where((dip == row) & shows, s + 0.9, s)
        s = np.where((dip == row + 1) & shows, s - 1.0, s)
    grain = vn(XX, YY * 1.3, 2.4, 9)
    s = s + np.select([grain > 0.76, grain < 0.22], [0.5, -0.5], 0.0)
    T.put(whole_, 'mt_rock', whole(np.clip(s, 0.8, 8.4), 2))
    for i, (row, deep, rust) in enumerate(P['beds']):
        if rust:
            band = whole_ & (dip > row + 1) & (dip <= row + 1 + deep) & (vn(XX, np.full((N, N), 3.0 * i), 5.0, 4) > 0.36)
            T.put(band, 'mt_rust', whole(np.clip(s - 0.6, 1.4, 6.4), 2))
    for pts, step in P['snow']:
        T.put(whole_ & poly(pts), 'mt_snow', step)


def meadow(T, P):
    """Grass in broad swells: the far rise, then the near ground from the row `P['ground']`, each swell lit along its crest and sinking to blue-green toward the next."""
    for pts, crest, foot, deep in P['swells']:
        top = outline(pts)
        on = YY >= np.round(top)
        d = (YY - top) / deep
        s = crest + (foot - crest) * np.clip(d, 0, 1) + 0.9 * (vn(XX / 2.4 + YY * 0.3, YY, 3.0, 3) - 0.5)
        s = s + 0.5 * (vn(XX, YY, 1.5, 8) > 0.74) * (YY > 40)
        T.put(on, 'mt_meadow', whole(s, 2))


def drifts(T, beds, keep):
    """Flowers in unlike drifts: (column, row, half width, half height, ramp, step, how many, size). Heads of 1 px far off and 2 px near us, with a darker foot; none where `keep` is true."""
    for i, (x, y, w, h, ramp, step, n, size) in enumerate(beds):
        for q in range(n):
            a, b = float(_hash(float(q), 1.0 + i, 5)), float(_hash(float(q), 20.0 + i, 5))
            r, t = math.sqrt(a), 2 * math.pi * b
            px, py = math.floor(x + w * r * math.cos(t)), math.floor(y + h * r * math.sin(t))
            if not (0 <= px < N - 1 and 0 <= py < N - 1) or keep[py, px] or keep[py, px + 1]:
                continue
            T.dot(px, py, ramp, step)
            if size > 1:
                T.dot(px + 1, py, ramp, step - 1.2)
            T.dot(px, py + 1, 'mt_meadow', 2.2)


# near flowers by hand: Y yellow, y its shade, O its heart; P pink, p its shade; R orange, r its shade; l a leaf, d the dark behind
PLANTS = {
    'lily': ['.Yy...', 'YyO.Yy', '.y.YyO', '.l..y.', '.ll.l.', '..lld.'],
    'aster': ['.Pp...', 'PYp.Pp', '.p.PYp', '.l..p.', '.dl.l.', '..lld.'],
    'brush': ['.R....', '.RrdR.', 'RRrdRr', '.RrRRr', 'dl.drl', '.l.ll.', '.lld..'],
}
PETAL = dict(Y=('mt_butter', 6.6), y=('mt_butter', 4.8), O=('mt_butter', 2.8), P=('mt_bloom', 6.4), p=('mt_bloom', 4.4), R=('mt_brush', 5.6), r=('mt_brush', 3.8), l=('mt_meadow', 5.6), d=('mt_meadow', 1.2))


def edges(P):
    """Left and right edge of the boardwalk on the row the goats walk on."""
    cols = np.nonzero(poly(P['walk'])[P['foot']])[0]
    return cols.min(), cols.max()


def walk(T, P):
    """The boardwalk: grey planks laid across, fine seams on every second row, the planks in unlike tones; a low pale kerb board on each side and a shadow on the grass away from the sun. Returns its mask."""
    on = poly(P['walk'])
    plank = np.searchsorted(np.array(sorted(P['seams'])), YY)
    seam = on & np.isin(YY, P['seams'])
    T.put(np.roll(on, 1, axis=1) & ~on, 'mt_meadow', 1.6)
    under = np.roll(on, 1, axis=0) & ~on
    under[0] = False
    T.put(under, 'mt_logan_board', 1.6)
    T.put(on, 'mt_logan_board', whole(6.2 + 0.5 * (plank % 3 == 1) - 0.5 * (plank % 4 == 0), 2))
    T.put(seam, 'mt_logan_board', 5.0)
    for q in P['joints']:
        for x, y in pk.line(*q):
            if on[y, x]:
                T.dot(x, y, 'mt_logan_board', 4.2)
    T.put(on & ~np.roll(on, 1, axis=1), 'mt_logan_board', 7.8)
    right = on & ~np.roll(on, -1, axis=1)
    T.put(right, 'mt_logan_board', 2.6)
    T.put(np.roll(right, -1, axis=1) & on, 'mt_logan_board', 7.2)           # the low kerb board on each side
    return on


def knoll(T, P):
    """The rocky knoll at the left that the goats go behind: a few broad leaning faces, lit from the left, grass on its back and a young fir. Painted over the goats."""
    for pts, name, step in P['knoll']:
        T.put(poly(pts), name, step)
    x, y = P['fir']
    T.sprite(FIR, x, y, dict(g=('mt_spruce', 5.4), d=('mt_spruce', 2.6), k=('mt_bison', 2.0)))


FIR = ['...g...', '...g...', '..gd...', '...gd..', '..ggd..', '.gg.dd.', '...gd..', '..ggdd.', '.gggdd.', 'gg.gdd.', '..ggddd', '.gggdd.', 'gggggdd', '...k...']


# ---- the goats, all drawn walking to the left. w sunlit wool, v half shade, s the far legs; k horns, nose and hooves, g the far ones, e the eye
LEGS = [
    ['.....wwvsss.wwvs', '....wwv..s..swvs', '....w....g..g.s.', '....k.........k.'],
    ['.....wwwv..sswvs', '.....sswv.ss..vs', '.....g..w.s...g.', '........k.g.....'],
    ['.....sssww.wwwvs', '....ss..wv.wv.ss', '....s....g.g..s.', '....g.........g.'],
    ['.....wwvss.wwvss', '.....wv.ss.wv.ss', '.....g..s.w...g.', '........g.k.....'],
    ['.....wwvs..swwvs', '.....wwvs..s.wvs', '......w.s..s..s.', '......k.g..g..k.'],
]
"""Four walking drawings, a quarter of a stride apart, and 4 standing. Trousers of long hair, then a short bare shank and a hoof."""
BODY = {
    # the leader: head up, long face, beard, the hump right over the forelegs
    'lead': ['....k.k.........',
             '...k.k..........',
             '...k.k..www.....',
             '..wwwwgwwwwww...',
             '.wwewwwwwwwwwvs.',
             'wwwwvwwwwwwwwwvs',
             'kww..wwwwwwwwwvs',
             '.bb..vwwwwwvwwvs',
             '.b...wwwwwvvwwvs',
             '.....wwvwvvvwwvs'],
    # the second: a younger nanny, head low, a lower back behind the hump
    'second': ['.......www......',
               '..k.k.wwwww.....',
               '.k.k.wwwwwwwwvs.',
               '.k.kwwwwwwwwwwvs',
               '.wwwgwwwwwwwwwvs',
               'wwewvwwwwwvwwwvs',
               'www..vwwwvvwwwvs',
               'ww...wwwwvvvwwvs',
               'kb...wwvwv.vwwvs'],
}
KIDS = {
    'stand': ['..k......', '..k......', '.wwws....', 'wwewv...w', 'kwwwwwwww', '...wwwwwv', '...wwwvwv', '...vwv.wv', '...w.s.sw', '...k.g.gk'],
    'a': ['..k......', '..k......', '.wwws....', 'wwewv...w', 'kwwwwwwww', '...wwwwwv', '...wwwvwv', '...wvs.wv', '..w..s.sw', '..k..g..k'],
    'b': ['..k......', '..k......', '.wwws....', 'wwewv...w', 'kwwwwwwww', '...wwwwwv', '...wwwvwv', '...vwv.wv', '....sw.ws', '....gk.kg'],
    'turn': ['...k.....', '...k.....', '..wwws...', '.wwew....', '.kwwwww..', '...wwwwv.', '...wwvwv.', '...wv.wv.', '...w.s.w.', '...k.g.k.'],
    'look': ['......k..', '......k..', '....swww.', 'w...vwe'+'ww', 'wwwwwwwwk', 'wwwwww...', 'wvwwwv...', 'wv.wwv...', 'ws.s.w...', 'kg.g.k...'],
    'leap': ['..k......', '..k......', '.wwws...w', 'wwewv..ww', 'kwwwwwwww', '...wwwwwv', '..wwwvvwv', '.ws....sw', 'kg.....gk'],
    'land': ['..k......', '..k......', '.wwws...w', 'wwewv..ww', 'kwwwwwwww', '...wwwwwv', '...wwwvwv', '...wv..wv', '..ws..sw.', '..kg..gk.'],
}
COAT = dict(w=('mt_goat', 8.4), v=('mt_goat', 5.4), s=('mt_goat', 2.4), k=('mt_steel', 0.6), g=('mt_steel', 3.2), e=('mt_steel', 0.6))

STEP = 4                                # columns a pose: a planted hoof keeps its pixels for two poses


def lead_at(P, p):
    """Where the first goat is at pose p: (left column, drawing). It sets off at once and is back three poses before the end; it is far off the panel in between."""
    x = P['file'][0]
    if p == 0 or p >= 29:
        return x, 4
    return (x - STEP * p, (p - 1) % 4) if p < 10 else (x + STEP * (29 - p), (p - 1) % 4)


def second_at(P, p):
    """The second goat leaves a pose later and comes back last but for the kid."""
    x = P['file'][1]
    if p in (0, 1):
        return x, 4
    q = p + (p < 29)                                                    # it pauses for one pose while the kid comes into view
    return (x - STEP * (p - 1), (p - 1) % 4) if p < 14 else (x + STEP * (32 - q), q % 4)


KID = ((0, 'stand', 0), (0, 'stand', 0), (0, 'stand', 0), (0, 'stand', 0), (-4, 'a', 0), (-8, 'b', 0), (-12, 'stand', 0), (-11, 'turn', 0), (-12, 'look', 0), (-12, 'look', 0), (-12, 'look', 0),
       (-11, 'turn', 0), (-18, 'leap', 3), (-24, 'land', 0), (-30, 'leap', 3), (-36, 'land', 0), (-40, 'a', 0))
"""The kid pose by pose: columns from its place in frame 0, drawing, rows off the ground. It waits for the others, so that all three never step at once, then stops on the planks, looks round and skips twice."""


def kid_at(P, p):
    x = P['file'][2]
    if p < len(KID):
        dx, pose, up = KID[p]
        return x + dx, pose, up
    return x + STEP * (32 - p), 'ab'[p % 2], 0


def goats(T, P, p):
    """The file at pose p: the kid is nearest to us, so it is drawn last. Nothing is drawn once only a scrap would show."""
    foot = P['foot']
    lo, hi = edges(P)
    for name, where in (('second', second_at), ('lead', lead_at), ('kid', kid_at)):
        at = where(P, p)
        x, pose, up = at if len(at) == 3 else (*at, 0)
        rows = (BODY[name][:] + LEGS[pose]) if name != 'kid' else KIDS[pose]
        wide = len(rows[0])
        if x > N - 4 or x + wide < P['hide'] + (6 if name == 'kid' else 3):
            continue
        mid = x + wide / 2
        y = foot - (lo <= mid <= hi) - up
        for i in range(1, wide - 1):                                    # a soft shadow on whatever it walks on, away from the sun
            q = x + i + 2
            if 0 <= q < N and up == 0:
                T.step[y + 1, q] = max(0.8, T.step[y + 1, q] - 1.2)
        T.sprite(rows, x, y, COAT)


# ---- the hikers, seen from the front, waiting. h hair, s skin, o an eye, a crown and A brim of the hat, b its band, c the shirt, d its shaded side, p pack straps, t shorts or trousers, u boots, n the pole
HIKERS = {
    'first': ['...aaa..', '...bbb..', '..AAAAA.', '...hso..', 's..hss..', 'sc.pcpd.', '.ccccccd', '...cccds', '...tttt.', '...t.tt.', '...u.uu.'],
    'first_down': ['...aaa..', '...bbb..', '..AAAAA.', '...hso..', '...hss..', '...pcpd.', '..cccccd', '..sccc.s', '...tttt.', '...t.tt.', '...u.uu.'],
    'middle': ['.hhh..', '.hsoh.', '.hssh.', '.pcpd.', 'ccccdd', 's.ccds', '.tttt.', '.t.tt.', '.u.uu.'],
    'last': ['.aaa..', 'AAAAA.', '.hso..', '.hss..', 'pcpd..', 'ccccs.', '.ttt..', '.t.t..', '.u.u..'],
}
WEAR = {
    'first': dict(h=('mt_bison', 1.4), s=('mt_skin', 5.0), o=('mt_skin', 2.6), a=('mt_butter', 8.4), A=('mt_butter', 7.0), b=('mt_butter', 5.4), c=('mt_aqua', 5.4), d=('mt_aqua', 3.4), p=('mt_brush', 3.4), t=('mt_denim', 2.2), u=('mt_bison', 2.0)),
    'middle': dict(h=('mt_bison', 2.4), s=('mt_skin', 7.6), o=('mt_skin', 4.4), c=('mt_bloom', 4.4), d=('mt_bloom', 2.6), p=('mt_denim', 3.0), t=('mt_steel', 4.0), u=('mt_bison', 2.0)),
    'last': dict(h=('mt_bison', 3.4), s=('mt_skin', 7.2), o=('mt_skin', 4.2), a=('mt_white', 7.6), A=('mt_white', 6.0), c=('mt_brush', 4.6), d=('mt_brush', 3.0), p=('mt_denim', 2.0), t=('mt_denim', 2.0), u=('mt_bison', 2.0)),
}


def hikers(T, P, p):
    """Three of them, back to front: the first holds out a hand, low, while there are goats about."""
    for name, x, y in P['hikers']:
        pose = name
        if name == 'first' and 15 <= p <= 17:
            pose = 'first_down'
        for q in range(5):
            if 0 <= x + q + 1 < N:
                T.step[y + 1, x + q + 1] = max(1.0, T.step[y + 1, x + q + 1] - 1.6)
        T.sprite(HIKERS[pose], x, y, WEAR[name])


# ---- the picture

GROUND = dict(
    swells=(([(-1, 35), (10, 35.4), (20, 35), (30, 33), (42, 28.6), (52, 26), (64, 23.6)], 5.0, 3.4, 12), ([(-1, 39), (12, 39.4), (24, 41), (36, 43), (50, 45), (64, 43)], 4.6, 2.8, 9), ([(-1, 56), (20, 57), (40, 56.6), (64, 56)], 4.2, 1.8, 9)),
    snow_near=((['.....www....', '..wwwwwwwvv.', 'wwwvvwwwwwvd', '.ddd.dvvvdd.'], 16, 39), (['....www', '.wwwwv.', 'wvvdd..'], 34, 33)),
    seams=(63, 61, 59, 57, 55, 53, 51, 49, 47, 45, 43), joints=((50, 37, 52, 40), (55, 35, 57, 37), (60, 33, 62, 35)), plain=42, foot=56, hide=10,
    walk=[(21, 66), (24, 60), (28, 54), (33, 48), (40, 42), (46, 38.4), (53, 35.4), (59, 33.4), (66, 31.6), (66, 34), (61, 35.8), (56, 38), (52, 41), (48, 46), (47, 50), (48, 55), (51, 61), (53, 66)],
    knoll=(([(-2, 38), (2, 37), (4, 38), (5, 41), (8, 43), (8, 46), (10.6, 49), (10, 52), (12, 54), (12, 58), (-2, 58)], 'mt_rock', 2.6), ([(-2, 38), (2, 37), (3, 41), (1, 44), (4, 48), (2, 52), (4, 58), (-2, 58)], 'mt_rock', 5.6),
           ([(3, 40), (5, 41), (7, 43), (6, 47), (4, 48), (1, 44)], 'mt_rock', 4.4), ([(4, 48), (7, 47), (8, 51), (6, 54), (7, 58), (4, 58), (2, 52)], 'mt_rock', 3.6), ([(-2, 46), (0, 46), (2, 49), (1, 50), (-2, 48)], 'mt_rock', 3.6), ([(3, 40), (5, 41), (7.4, 42.6), (7.4, 43.6), (4, 42)], 'mt_rock', 6.8),
           ([(6, 46.6), (9, 48), (9, 49), (6, 48)], 'mt_rock', 5.6), ([(-2, 36.6), (3, 36.6), (4.4, 39), (2, 38.6), (0, 39.6), (-2, 39)], 'mt_meadow', 5.4), ([(8, 52), (10.4, 51.6), (10.4, 53), (9, 53.6)], 'mt_meadow', 4.0), ([(0, 41.6), (2, 41.6), (1, 43)], 'mt_rust', 4.6)),
    fir=(0, 38), file=(10, 28, 48),
    drifts=((59, 43.6, 3, 1.6, 'mt_bloom', 5.8, 7, 1), (15, 35.6, 5, 0.8, 'mt_butter', 5.4, 9, 1), (36, 37.6, 5, 1.2, 'mt_butter', 5.6, 16, 1), (30, 35, 4, 1.0, 'mt_bloom', 5.2, 10, 1), (10, 40.4, 3, 1.4, 'mt_bloom', 5.6, 10, 1), (12, 57.6, 6, 0.8, 'mt_butter', 5.6, 9, 1), (60, 39, 3, 0.8, 'mt_butter', 5.4, 7, 1),
            (13, 59, 3, 0.8, 'mt_bloom', 6.0, 4, 2), (60, 59, 3, 1.0, 'mt_butter', 6.2, 4, 2)),
    plants=(), front=(('lily', 1, 63), ('aster', 8, 62), ('brush', 15, 64), ('aster', 52, 64), ('lily', 58, 63)),
    hikers=(('last', 59, 33), ('middle', 53, 35), ('first', 45, 37)))
PLAN = {
    False: dict(
        sky=[(0, 1.25), (4, 1.75), (14, 2.25), (20, 3.25), (25, 5.5), (29, 8.0), (33, 9.25)],
        range=(([(14, 36), (19, 32), (22, 30.4), (25, 28), (27, 27), (29, 29), (31, 30), (34, 29), (37, 31.4), (44, 35)], 6.4), ([(27, 27), (29, 29), (31, 30), (29, 33), (31, 36), (26, 36), (27, 31)], 3.6), ([(34, 29), (37, 31.4), (44, 35), (36, 36), (34, 32)], 3.6)),
        range_snow=(([(25, 29), (26.6, 28), (26.6, 31), (24.6, 32)], 8.0),),
        faces=(([(-2, 40), (-2, 12), (2, 7), (5, 5), (7, 8), (11, 9), (13, 15), (14, 22), (18, 28), (23, 35), (27, 40)], 3.0),
               ([(-2, 40), (-2, 12), (2, 7), (5, 5), (6, 11), (5, 18), (8, 25), (9, 32), (13, 40)], 6.2),
               ([(8, 9), (11, 9), (12, 16), (11, 23), (14, 30), (12, 30), (9, 22), (9, 14)], 4.8),
               ([(0, 16), (3, 20), (2, 28), (5, 34), (4, 40), (0, 40), (-1, 26)], 4.2)),
        beds=((9, 1, 0), (13, 1, 1), (18, 1, 0), (21, 1, 0), (25, 1, 1), (29, 1, 0), (33, 1, 0)),
        snow=(([(3, 19), (8, 20), (9, 21.6), (4, 20.6)], 8.4), ([(12, 24), (15, 26), (18, 30), (16, 30), (12, 26)], 4.6), ([(8, 28), (11, 30), (14, 34), (11, 33)], 8.0)), **GROUND),
    True: dict(
        sky=[(0, 0.0), (7, 0.75), (14, 2.75), (21, 5.75), (27, 8.5)],
        range=(([(34, 36), (40, 30), (43, 27), (45, 24), (47, 22), (49, 25), (52, 27), (55, 25), (59, 28), (66, 31), (66, 36)], 6.4), ([(47, 22), (49, 25), (52, 27), (50, 31), (52, 36), (46, 36), (47, 28)], 3.6), ([(55, 25), (59, 28), (66, 31), (66, 36), (56, 36), (55, 29)], 3.6)),
        range_snow=(([(45, 25), (46.6, 24), (46.6, 28), (44, 30)], 8.0),),
        faces=(([(-2, 13), (2, 12), (5, 14), (9, 13), (13, 10), (17, 9), (21, 5), (24, 1.6), (26, 2), (27, 5), (30, 7), (30, 13), (32, 15), (32, 21), (35, 23), (39, 29), (46, 34), (50, 40), (-2, 40)], 2.8),
               ([(-2, 13), (2, 12), (5, 14), (9, 13), (13, 10), (17, 9), (21, 5), (24, 1.6), (25, 6), (23, 11), (25, 17), (23, 23), (26, 30), (25, 40), (-2, 40)], 6.2),
               ([(26, 5), (30, 7), (30, 13), (32, 16), (31, 23), (28, 20), (27, 12)], 4.2), ([(17, 9), (19, 13), (17, 19), (20, 26), (18, 40), (11, 40), (13, 28), (11, 20), (15, 14)], 4.4),
               ([(4, 14), (6, 20), (4, 27), (7, 40), (0, 40), (1, 28), (-1, 22)], 4.2), ([(33, 24), (36, 26), (43, 35), (38, 37), (34, 31)], 4.2)),
        beds=((8, 1, 0), (12, 1, 1), (19, 1, 0), (23, 1, 1), (30, 1, 0), (35, 1, 0)),
        snow=(([(5, 16), (8, 17), (14, 19.6), (17, 22), (12, 21), (7, 18.4)], 8.2), ([(29, 21), (31, 23), (35, 29), (38, 34), (35, 33), (31, 27)], 4.6), ([(19, 26), (21, 27), (25, 34), (22, 35)], 8.0), ([(5, 27), (9, 29), (10, 31), (6, 30)], 8.0)), **GROUND),
}


def breeze(p, first=15, last=31):
    """The steps a breath of wind adds to the grass, one slanting soft front crossing the meadow from the left while the boards are empty."""
    u = (p - first) / (last - first)
    if not 0 < u < 1:
        return 0 * XX
    return 0.6 * np.exp(-((XX + 0.6 * (YY - 40) - (-24 + 112 * u)) / 9.0) ** 2) * np.clip((YY - 29) / 4, 0, 1)


_STILL = {}


def still(art):
    """Everything that never moves, and the mask of what the knoll will cover."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    for pts, step in P['range']:
        T.put(poly(pts), 'mt_range', step)
    for pts, step in P['range_snow']:
        T.put(poly(pts), 'mt_snow', step)
    massif(T, P)
    meadow(T, P)
    for rows, x, y in P['snow_near']:
        T.sprite(rows, x, y, dict(w=('mt_snow', 8.0), v=('mt_snow', 5.4), d=('mt_meadow', 2.0)))
    on = walk(T, P)
    clear = on | (np.roll(on, 1, axis=1)) | ((YY > P['foot'] - 11) & (YY <= P['foot'] + 1) & (vn(XX, YY, 5.0, 12) < 0.62))
    drifts(T, P['drifts'], clear)
    for kind, x, y in P['plants']:
        T.sprite(PLANTS[kind], x, y, PETAL)
    uncross(T)
    _STILL[art] = T
    return T


def scene(art, p=0):
    P, S = PLAN[art], still(art)
    T = Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    grass = T.name == T.index('mt_meadow')
    T.step = np.where(grass, np.clip(T.step + breeze(p), 0, 8), T.step)
    hikers(T, P, p)
    goats(T, P, p)
    knoll(T, P)
    for kind, x, y in P['front']:
        T.sprite(PLANTS[kind], x, y, PETAL)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'crossing')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('mt_day', i / 10))) for t in TEXT for i in range(17, 101)) >= 4.55
    skies = {'morning': [(y, pk.shade('mt_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
