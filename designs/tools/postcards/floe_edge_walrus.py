"""floe-edge-walrus: walruses heaped on a drifting ice pan in deep blue water, for the Nunavut series on a 64x64 LED panel.

The picture. An August evening, the sun low and far out on the left. Five walruses lie heaped on a broad level pan of ice in deep blue water: a big cinnamon one with its head up and both tusks showing; one asleep on its side with a flipper
raised, its tusks over the edge; one with its great back to us; a young one with its chin on the sleeper; and a dark one at the left, half over the edge. The pan has a warm lit top, a blue side and a pale green foot under the water. Far off
stands a blue berg with two unlike peaks, and black guillemots with white wing patches and red feet sit and fly about. The place is invented from what such waters have in common.

Scale. A walrus of 3.2 m is 20 px long in the art version, 6.2 px to the metre at the pan; a guillemot of 0.35 m on the near water comes to 3 px and is drawn 5, so that its wing patch shows.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The dark one shuffles to the edge and slips in head first with a low splash. The big one looks after it, the young one lifts its head, and the pan, lighter now, floats
1 px higher, always level. The swimmer comes up in front of the pan, swims round to the left with head and tusks above the water while guillemots cross once, hauls itself out, turns about and lies down where it was, which is where the loop
began.

The face. The same scene from farther off (View): the berg stands in the left column, the clock has plain sky, and nothing at x 10-54 above row 28 changes.

How the animals are drawn. hulk() shades a hand-laid outline as one swelling body in flat tones; heads, flippers and the swimmer are hand-drawn sprites (PARTS, and FAR for the face); seam() keeps 1 px of dark between two bodies."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'floe-edge-walrus'
FRAMES, SPEED = 48, 200
META = {"title": "Walrus Floe", "category": "nature",
        "description": "Walruses lie heaped on a drifting pan of ice in Nunavut; one slips into the deep blue sea, swims round and hauls out again as black guillemots fly past a blue iceberg. #nunavut #walrus #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sound blue and a date in tundra wine
TEXT = ('#0A2856', '#5E1A20')

# The series' ramps used here, from its opener (narwhal_sound.py), then this picture's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # low-sun day: clear cool blue (0-2), pale blue (3-4), pearl (5-6), apricot cream (7-8), pale gold over the horizon (9-10)
    'nu_day': pk.make_ramp(['#4E8CD2', '#7EB2E6', '#B4D6F0', '#EBE6E4', '#FFE0B4', '#FFF0C6']),
    # a whale's breath, spray, waterfall mist: blue (0-2), silver blue (3-5), pearl (6-7), warm white (8-10)
    'nu_mist': pk.make_ramp(['#3E6AA8', '#6E98C8', '#A4C2E0', '#D4DCE8', '#FBEBD2', '#FFFCF0']),
    # deep blue open sea: ink blue (0-1), deep blue (2-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'nu_deep': pk.make_ramp(['#08204E', '#0E3C7C', '#2068AC', '#5C9ED0', '#AED4E8', '#FFF2D4']),
    # ice in low sun: glacier blue (0-1), clear blue (2-3), pale blue (4-5), lilac rose (6), amber cream (7-8), warm white (9-10)
    'nu_ice': pk.make_ramp(['#1C5AA0', '#4894D0', '#94C6E8', '#D6D0E0', '#FFDAB2', '#FFF8E4']),
    # ice wholly in shade, a blue berg: cobalt (0-1), blue (2-3), aqua blue (4-5), pale aqua (6-7), cold white (8-10)
    'nu_blue_ice': pk.make_ramp(['#103C88', '#1E6CB8', '#4AA4D8', '#8CCEE8', '#CDEAF2', '#FAFFFA']),
    # the drowned foot of ice: deep teal (0-1), teal (2-4), pale green (5-7), mint (8-10)
    'nu_foot': pk.make_ramp(['#0E4A74', '#1A7C94', '#42B0AC', '#86D6C0', '#C4F0D6', '#F2FFEE']),
    # tusk ivory, pale horn, antler: violet brown (0-1), brown gold (2-3), gold (4-6), pale gold (7-8), ivory (9-10)
    'nu_ivory': pk.make_ramp(['#4A3A60', '#96704E', '#DCA850', '#FFD678', '#FFEFB4', '#FFFDEC']),
    # black-and-white seabirds, and a raven (0-4 only): ink (0-1), blue black (2-3), slate (4-5), silver (6-7), white (8-10)
    'nu_bird': pk.make_ramp(['#080C26', '#182044', '#3C4870', '#8A98BC', '#DCE0EA', '#FFFDF4']),
    # ---- this picture's own
    # walrus hide in three coats. Cinnamon: plum (0-1), red brown (2-3), cinnamon (4-5), copper (6-7), honey (8-10)
    'nu_floe_cinnamon': pk.make_ramp(['#2A1638', '#5E2E3C', '#97502F', '#CB7C43', '#F0B272', '#FFE2B4']),
    # umber: ink plum (0-1), dark brown (2-3), umber (4-5), tan brown (6-7), buff (8-10)
    'nu_floe_umber': pk.make_ramp(['#1E1436', '#43283C', '#70443A', '#A06C4C', '#D6A274', '#FFDCAE']),
    # fawn: plum (0-1), mauve brown (2-3), fawn (4-5), sand (6-7), cream (8-10)
    'nu_floe_fawn': pk.make_ramp(['#32204A', '#6A4450', '#A87652', '#D6A268', '#F6CE94', '#FFEBC8']),
    # a guillemot's feet: wine (0-1), red (2-3), bright red (4-5), coral (6-7), pale (8-10)
    'nu_floe_foot': pk.make_ramp(['#5A1630', '#B8302C', '#F04E34', '#FF8054', '#FFB48C', '#FFE0CC']),
})
FINE = ('nu_day',)          # ramps laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='nu_day'):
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


def sound(T, rows, ramp='nu_sound', seed=4, on=None):
    """Calm water: rows of (first row, step), each a level band whose edge is broken into long pieces; far bands thin, near ones deep."""
    ys, ss = zip(*rows)
    at = YY + 1.5 * (vn(XX / 7.0, YY * 1.3, 1.0, seed) - 0.5) * np.clip((YY - ys[0]) / 8, 0, 1)
    s = np.interp(at, ys, ss)
    n = vn(XX / 8.0, YY * 1.1, 1.0, seed + 1)
    T.put((YY >= ys[0]) if on is None else on, ramp, whole(s + 0.5 * (n > 0.76) - 0.5 * (n < 0.2), 2))


def dashes(T, pieces, ramps=('nu_sound',)):
    """Still light on water, laid by hand: (row, first column, last column, step), only where one of `ramps` lies."""
    ok = [T.index(r) for r in ramps]
    for y, a, b, step in pieces:
        for x in range(max(a, 0), min(b, N - 1) + 1):
            if T.name[y, x] in ok:
                T.dot(x, y, ramps[0], step)


# ---- the ice

def berg(T, outline_, planes, water, foot=3):
    """The far iceberg, standing on the level row `water`: its outline as (column, row) corners; planes: (polygon, ramp, step) laid by hand, warm ones toward the sun and blue ones away from it; a dark waterline and a pale green foot under water."""
    on = poly(list(outline_) + [(outline_[-1][0], water + 1), (outline_[0][0], water + 1)]) & (YY <= water)
    T.put(on, 'nu_blue_ice', 3.6)
    for pts, ramp, step in planes:
        T.put(on & poly(pts), ramp, step)
    T.put(on & (YY == water), 'nu_blue_ice', 1.4)
    xs = np.nonzero(on.any(0))[0]
    for j in range(1, foot + 1):
        T.put((YY == water + j) & (XX >= xs[0] + 1.5 * j) & (XX <= xs[-1] - j) & (vn(XX, YY, 2.6, 5) > 0.25 * j), 'nu_foot', 5.0 - j)


# loose ice: W lit top, w softer top, b blue side, g the pale green foot
PANS = {'mid': ['.wWWw..', 'wWWWWwb', '.bbbbb.', '..gg...'], 'small': ['.WWw.', 'wWWbb', '.ggg.'], 'bit': ['wWb', '.g.']}


def pan(T, x, foot, size, flip=False):
    T.sprite(PANS[size], x, foot, dict(W=('nu_ice', 9.0), w=('nu_ice', 7.4), b=('nu_ice', 2.6), g=('nu_foot', 4.4)), flip=flip)


def slab(T, x0, x1, back, edge, water, notches=(), seed=3, dy=0):
    """The walruses' pan: a broad level slab from column x0 to x1. Its lit top is seen a little from above, from the row `back` to the level row `edge`; below that a blue side down to the row `water`, dark where it meets the sea, and a pale green foot
    under water. notches: (first column, last column, rows) bitten out of the edge."""
    back, edge = back + dy, edge + dy
    jag = np.round(1.6 * (vn(YY * 1.3, 0 * YY, 1.4, seed) - 0.5))
    u = np.clip((edge - YY) / max(edge - back, 1), 0, 1)
    a, b = x0 + 7.0 * u ** 1.2, x1 - 4.0 * u ** 1.5
    top = (YY >= back) & (YY <= edge) & (XX >= a) & (XX <= b)
    T.put(top, 'nu_ice', whole(8.2 + 0.8 * (vn(XX / 3.0, YY, 1.6, seed) > 0.6) - 1.2 * (vn(XX / 3.4, YY, 1.5, seed + 1) > 0.74) + 0.8 * (YY == edge), 1))
    side = (YY > edge) & (YY <= water) & (XX >= x0 + jag) & (XX <= x1 + jag)
    face = np.where(vn(XX, YY * 0.5, 2.6, seed + 2) > 0.52, 3.6, 2.6)
    T.put(side, 'nu_ice', whole(np.where(XX < x0 + 4, 6.6, face) - 1.2 * (YY == water), 1))
    for c0, c1, deep in notches:
        T.put(top & (XX >= c0) & (XX <= c1) & (YY > edge - deep), 'nu_ice', 4.4)
    for j, (inset, step) in enumerate(((-1, 5.6), (1, 4.6), (4, 3.2))):
        T.put((YY == water + 1 + j) & (XX >= x0 + inset) & (XX <= x1 - inset) & (vn(XX / 1.6, YY, 1.5, seed + 4) > 0.16 * j), 'nu_foot', whole(step - 0.8 * (vn(XX / 2.0, YY, 1.3, seed + 5) > 0.6), 1))


# ---- the walruses

COATS = ('nu_floe_cinnamon', 'nu_floe_umber', 'nu_floe_fawn')
LIGHT = (-0.66, -0.66, 0.36)


def closed(pts):
    """A smooth closed outline through hand-laid corners."""
    P = list(pts)
    return [tuple(q) for q in along(P[-2:] + P + P[:2], 6)[12:-6]]


def hulk(T, pts, coat, base=4.6, folds=(), belly=None, cut=99, rim=1.6):
    """One huge rounded body: a closed outline through hand-laid (column, row) points, shaded as one swelling form in flat tones, lit along its back from the left, with 1 px of dark round it wherever it lies against another. folds: (points, steps), creases
    of hide. belly: (polygon, steps). cut: the last row that shows."""
    on = poly(closed(pts)) & (YY <= cut)
    if not on.any():
        return on
    pad = np.pad(on, 1)
    out = np.argwhere(~pad) - 1
    d = np.zeros((N, N))
    q = np.argwhere(on)
    d[on] = np.sqrt(((q[:, None, :] - out[None, :, :]) ** 2).sum(2).min(1).astype(float))
    R = d.max()
    h = np.sqrt(np.clip(1 - (1 - np.clip(d / R, 0, 1)) ** 2, 0, 1)) * R
    for _ in range(2):
        h = (h + np.roll(h, 1, 0) + np.roll(h, -1, 0) + np.roll(h, 1, 1) + np.roll(h, -1, 1)) / 5
    gy, gx = np.gradient(h)
    lam = (-gx * LIGHT[0] - gy * LIGHT[1] + LIGHT[2]) / np.sqrt(gx ** 2 + gy ** 2 + 1)
    s = base + np.select([lam > 0.86, lam > 0.62, lam > 0.30, lam > 0.0], [1.6, 0.8, 0.0, -1.0], -2.0)
    for poly_, up in (belly or ()):
        s = np.where(poly(poly_), s + up, s)
    for path, up in folds:
        for x, y in along(path, 10):
            x, y = math.floor(x + 0.5), math.floor(y + 0.5)
            if 0 <= x < N and 0 <= y < N:
                s[y, x] = base + up
    over = np.roll(on, 1, 0)
    s = np.where(on & ~over & (lam > 0.2), np.maximum(s, base + rim), s)
    seam(T, on)
    T.put(on, coat, whole(s, 2))
    return on


def seam(T, on, own=None):
    """1 px of dark round a shape wherever it lies against another walrus; own: the mask of its own body, where no line is drawn."""
    near = on.copy()
    for a, k in ((0, 1), (0, -1), (1, 1), (1, -1)):
        near |= np.roll(on, k, a)
    if own is not None:
        near &= ~own
    T.put(near & ~on & np.isin(T.name, [T.index(c) for c in COATS]), 'nu_floe_umber', 0.6)


# heads and flippers. j .. s: steps 0 .. 9 of the coat; e an eye, M w the pale whiskered muzzle, T t the tusks
PARTS = {
    'front': [
        '..nooon..',
        '.qpponnm.',
        '.ppoonnm.',
        'oenoonekl',
        'nMMnnMMwl',
        'MMMMMMMwk',
        'MMMkkMMwk',
        '.wTkkTwk.',
        '.lTllTlk.',
        '..T..T...',
        '..t..t...'],
    'left': [
        '....qqqo..',
        '..qpppoon.',
        '.qeoonnnnm',
        'MMMoonnnmm',
        'MMMMnnnmml',
        'MwMwnmmmll',
        '.TkTkmmll.',
        '.T.Tkkl...',
        '.T.T......',
        '.t.t......'],
    'right': [
        '...qqqo...',
        '..pppoonm.',
        '.oppoonkm.',
        'opooonnMMM',
        'opoonnMMMM',
        'oonnnmwMwM',
        '.onnmmT.T.',
        '..nmm.T.T.',
        '......T.T.',
        '......t.t.'],
    'away': [
        '..opon..',
        '.opponm.',
        'oppoonml',
        'opoonnMM',
        'onnnnmMw',
        'nnnnmmkT',
        'nnnmmllT',
        '.nmmll.t'],
    'small': [
        '..npn..',
        '.nppom.',
        'neoonel',
        'MMMwMMl',
        'MMwkMMk',
        '.TkkTk.',
        '.T..T..',
        '.t..t..'],
    'asleep': [
        '..koppom..',
        '.kopponnm.',
        '.kppnnnnMM',
        'konkkknMMM',
        'konnnnMMMM',
        '.kmmnmMwMw',
        '.......TkT',
        '.......T.T',
        '.......t.t'],
    'flipper up': [
        '.q.p...',
        'qqpqo..',
        'qpppom.',
        '.oppom.',
        '..ponm.',
        '..oonmm',
        '..oonnm'],
    'flipper down': [
        'onm...',
        'ponml.',
        'ponnml',
        '.onnml',
        '.onnl.',
        'onnml.',
        'nk.k..'],
    'tail': [
        'p..o.n.',
        'qpoonnm',
        '.pponm.',
        '..onm..'],
    # swimming: the head and the back above the level water
    'swim left': [
        '....qqqo..........',
        '..qpppoon.........',
        '.qeoonnnnm........',
        'MMMoonnnnmm.......',
        'MMMMnnnnmmmm......',
        'MwMwnnnmmmmmll....',
        '.T.Tnnmmmmmmlll...',
        '.T.Tnmmmmmmlllllk.'],
    'swim right': [
        '.........pqqo.....',
        '........qponnm....',
        '.......ppoonkn....',
        '......ppoonnnMMM..',
        '.....qpoonnnMMMM..',
        '...qpoonnnnmwMwM..',
        '..poonnnnmmmmT.T..',
        'pponnnnnmmmmlT.T..'],
    'swim front': [
        '...nooon...',
        '..qpponnm..',
        '..ppoonnm..',
        '.oenoonekl.',
        '.nMMnnMMwk.',
        '.MMMMMMMwk.',
        'oMMMkkMMwkl',
        'onwTnnTwmlk',
        'onnTnnTmmlk'],
}

# the same for the face, where the group is farther off
FAR = {
    'front': [
        '..nno..',
        '.qponm.',
        'oeoonel',
        'MMMnMMl',
        'MMMkMMk',
        '.TkkTk.',
        '.T..T..',
        '.t..t..'],
    'left': [
        '...qqo..',
        '.qeponn.',
        '.poonnnm',
        'MMMonnml',
        'MwMwnmll',
        '.TkTkll.',
        '.T.T....',
        '.t.t....'],
    'right': [
        '..qqo...',
        '.ppokn..',
        'poponnn.',
        'opoonMMM',
        'oonnwMwM',
        '.nmmT.T.',
        '....T.T.',
        '....t.t.'],
    'away': [
        '.opon..',
        'opponm.',
        'ppoonMM',
        'onnnmMw',
        'nnnmmkT',
        '.nmml.t'],
    'small': [
        '.npn..',
        'neonem',
        'MMwMMl',
        'MwkMwk',
        'Tk.T..',
        't..t..'],
    'asleep': [
        '..kppm..',
        '.koponm.',
        'kpnnnnMM',
        'konkkMMM',
        '.kmmmMwM',
        '.....TkT',
        '.....t.t'],
    'flipper up': [
        'q.p..',
        'qpqo.',
        '.ppom',
        '.oonm',
        '.onnm'],
    'flipper down': [
        'onm..',
        'ponml',
        '.onml',
        '.onl.',
        'nnkl.'],
    'tail': [
        'p.o.m',
        'qpnnm',
        '.onm.'],
    'swim left': [
        '...qqo........',
        '.qeponn.......',
        'MMMonnnmm.....',
        'MMMMnnnmmm....',
        'MwMwnnmmmmll..',
        '.T.Tnmmmmmlll.',
        '.T.Tmmmmmmlllk'],
    'swim right': [
        '.......qqo....',
        '......ppokn...',
        '.....poonnMMM.',
        '....qoonnMMMM.',
        '..qponnnmwMwM.',
        '.ponnnnmmmT.T.',
        'ponnnnmmmlT.T.'],
    'swim front': [
        '..nno...',
        '.qponnm.',
        '.eoonel.',
        'MMMnMMwl',
        'MMMkMMwk',
        'nTnnTmlk',
        'nTnmTmlk'],
}


class View:
    """Where the group stands: points are laid for the art version and carried over to the face, smaller, about the pan's right end."""

    def __init__(self, scale=1.0, right=61.4, edge=48.0, to=None, parts=None, drop=0):
        self.k, self.right, self.edge, self.to, self.parts, self.drop = scale, right, edge, to or edge, parts or PARTS, drop

    def at(self, pts, dy=0):
        return [(self.right - (self.right - x) * self.k, self.to - (self.edge - y) * self.k + dy) for x, y in pts]

    def corner(self, kind, x, y, dy=0):
        """The corner of a head or flipper: its middle is carried over."""
        a, b = PARTS[kind], self.parts[kind]
        (cx, cy), = self.at([(x + len(a[0]) / 2, y + len(a) / 2)], dy)
        return math.floor(cx - len(b[0]) / 2 + 0.5), math.floor(cy - len(b) / 2 + 0.5)


def part(T, kind, x, y, coat, own=None, light=0.0, cut=99, parts=PARTS):
    """A head or a flipper of PARTS, its upper left corner at (x, y), joined to the body `own`."""
    rows = parts[kind][:max(0, cut - y + 1)]
    on = np.zeros((N, N), bool)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch not in '.Tt' and 0 <= x + i < N and 0 <= y + j < N:
                on[y + j, x + i] = True
    seam(T, on, own)
    T.sprite(rows, x, y + len(rows) - 1, inks(coat, light, e=('nu_floe_umber', 0.0), M=('nu_floe_fawn', 7.6), w=('nu_floe_fawn', 5.8), T=('nu_ivory', 9.4), t=('nu_ivory', 7.6)))


# the one at the edge, pose by pose: its body's outline, whether the water cuts it off, its head and flippers as (kind, column, row), and its creases
MOVER = {
    'rest': (((16.4, 40), (17, 35), (20, 31), (25, 31), (30, 34), (34, 39), (35.6, 44), (31, 46), (23, 46), (18, 44)), False, (('flipper down', 20, 43), ('left', 13, 27)), (((19, 36), (22, 39), (27, 39)), ((25, 33), (27.6, 37)), ((18, 40), (21, 42.4)))),
    'shuffle': (((14.4, 41), (15, 36), (18, 32), (23, 31.6), (29, 34), (33.4, 39), (34.6, 44), (30, 46), (22, 46.4), (16, 45)), False, (('flipper down', 19, 44), ('left', 10, 29)), (((17, 37), (20, 40), (25, 40)), ((24, 33), (27, 37)))),
    'lean': (((12, 45), (11, 40), (14, 35), (20, 32), (27, 33), (33, 38), (34.4, 44), (29, 46), (22, 47), (15, 48)), False, (('flipper down', 17, 45), ('left', 5, 35)), (((15, 38), (18, 41), (23, 41)), ((23, 34), (26, 38)))),
    'slide': (((5, 54), (6, 47), (11, 42), (18, 37), (25, 35), (30, 38), (31, 42), (26, 46), (20, 53)), True, (('tail', 27, 33), ('flipper down', 13, 45)), (((12, 43), (16, 46)), ((18, 38), (22, 43)))),
    'go': (((4, 54), (7, 48), (13, 45), (18, 44), (21, 47), (19, 54)), True, (('tail', 14, 41),), ()),
    'haul': (((7, 54), (7, 48), (10, 44), (16, 43), (20, 46), (20, 49), (17, 54)), True, (('right', 12, 38),), ()),
    'climb': (((6, 54), (7, 46), (11, 39), (16, 36), (22, 37), (26, 42), (26, 47), (19, 48), (15, 54)), True, (('right', 15, 30), ('flipper down', 20, 43)), (((12, 43), (16, 45)),)),
    'up': (((13, 54), (12, 45), (15, 37), (20, 32), (25, 32), (30, 37), (32, 44), (27, 46.4), (21, 47), (19, 54)), True, (('right', 17, 26), ('flipper down', 25, 41)), (((15, 39), (20, 41)), ((19, 34), (23, 37)))),
    'turn': (((15, 44), (15, 38), (18, 32), (24, 30.6), (30, 33), (33.4, 39), (35, 44), (30, 46), (20, 46)), False, (('flipper down', 18, 42), ('front', 17, 26)), (((19, 38), (23, 40), (28, 39)),)),
}


def mover(T, V, kind, water, dy=0):
    pts, cut, parts, folds = MOVER[kind]
    u = 'nu_floe_umber'
    low = 0 if cut else dy
    water = water if cut else 99
    on = hulk(T, V.at(pts, low), u, 5.0, cut=water, folds=[(V.at(f, low), -1.4) for f in folds])
    for name, x, y in parts:
        part(T, name, *V.corner(name, x, y, low), u, on, light=0.6, cut=water, parts=V.parts)


def swimmer(T, V, kind, x, water, under):
    """The walrus in the water, cut off level on the row `water`: under, the rows that do not show yet."""
    rows = V.parts[kind]
    part(T, kind, x, water - len(rows) + 1 + under, 'nu_floe_umber', light=0.6, cut=water, parts=V.parts)
    low = [c for c, ch in enumerate(rows[-1 - under]) if ch != '.']
    for c in range(low[0] - 2, low[-1] + 3):
        if vn(c / 1.7, float(x), 1.0, 4) > 0.3:
            T.dot(x + c, water + 1, 'nu_deep', 5.4 if c % 5 else 6.4)


def heap(T, V, p=0, dy=0):
    """The four that stay: p, the step of the loop, moves their heads as the other one slips off."""
    u, c, f = COATS[1], COATS[0], COATS[2]

    def P(*q):
        return V.at(q, dy)

    def put(kind, x, y, coat, own=None, light=0.0):
        part(T, kind, *V.corner(kind, x, y, dy), coat, own, light, parts=V.parts)
    # its back to us, far right: a great round back, the crown of its head turned away
    on = hulk(T, P((45, 44), (44.6, 38), (46, 33.6), (50, 30.6), (55, 30), (59, 32.6), (61.4, 38), (61, 43), (56, 45), (50, 45)), u, 4.0, folds=((P((49, 34), (53, 33), (57, 34)), -1.4), (P((48, 37), (53, 35.6), (58, 37)), -1.4)))
    put('away', 52, 26 - (7 <= p <= 10), u, on, -0.2)
    # the big one, its head raised; it looks after the one that leaves
    on = hulk(T, P((29, 44), (27.6, 38), (28.6, 33), (32, 29), (39, 28), (45, 31), (49, 36), (50, 43), (40, 45)), c, 4.4, folds=((P((30, 35), (34, 37), (38, 37.4), (42, 35)), -1.6), (P((32, 39), (35, 40.6), (39, 40.4)), -1.2), (P((42, 32), (45, 35)), -1.2)))
    put('flipper down', 30, 39, c, on, -0.2)
    look = 5 <= p <= 9
    put('left' if look else 'front', 30 - look, 21 + look * V.drop, c, on, 0.4)
    # a young one, its chin on the sleeper
    put('small', 41, 31 - (6 <= p <= 11), f, None, 0.4)
    # asleep on its side in front, a flipper up
    on = hulk(T, P((35, 44), (36, 40.6), (40, 38), (46, 37.6), (52, 39), (56, 42), (56, 45), (46, 46.4), (39, 46)), c, 5.4, belly=((P((35, 43), (43, 41.2), (51, 43), (52, 47), (35, 47)), 1.4),))
    put('flipper up', 48, 34, c, on, 0.9)
    put('asleep', 50, 42, c, on, 0.8)


# a low soft splash where it goes in, age by age, and the last water running off as it hauls out: W thick, w thin
SPLASH = (['...ww......', '..wWW..ww..', '.wWWWwwWWw.', 'wWWWWWWWWWw'], ['.ww.........', '.wWw....ww..', '..WWw..wWw..', '.wWWWwwWWWw.', 'wWWWWWWWWWWw'], ['..w......ww.', 'wwWWw..wWWww', '..wwWWwww.w.'])


def rings(T, x, y, half, much):
    """A level ripple spreading from (x, y): an open arc on the near side and a shorter one on the far side, never joined at the ends."""
    for side, reach, share in ((1, 0.84, 1.0), (-1, 0.62, 0.6)):
        for c in range(math.ceil(x - reach * half), math.floor(x + reach * half) + 1):
            q = math.floor(y + side * 0.22 * half * math.sqrt(1 - ((c - x) / half) ** 2) + 0.5)
            if 0 <= c < N and 0 <= q < N and T.names[T.name[q, c]] == 'nu_deep' and vn(c / 3.0, float(side), 1.0, 7) > 0.22:
                T.dot(c, q, 'nu_deep', 2.4 + whole(3.8 * much * share, 2))


def splash(T, x, water, age):
    if 0 <= age < len(SPLASH):
        T.sprite(SPLASH[age], x - len(SPLASH[age][0]) // 2, water, dict(W=('nu_mist', 7.6 - age), w=('nu_mist', 5.0 - 0.5 * age)))


# ---- the guillemots: K black, k blue black, W the white wing patch, b the bill, r the red feet
BIRDS = {
    'stand': ['.KK.', 'bKK.', '.KWk', '.KKkk', '..r.'],
    'float': ['.KK..', 'bKKWk', '.kkkk'],
    'up': ['.......kk', '.....kkk.', '....kWkk.', '.KK.kWk..', 'bKKKKKKKk', '...KKKrr.'],
    'far up': ['.....kk', '...kWk.', 'bKKKWKk', '..KKKrr'],
    'far down': ['bKKKKk.', '.KKWKrr', '..kWk..', '..kk...'],
    'down': ['.KKK.....', 'bKKKKKKk.', '..KKWKKrr', '...kWk...', '...kk....', '..k......'],
}


def bird(T, kind, x, foot):
    T.sprite(BIRDS[kind], x, foot, dict(K=('nu_bird', 0.6), k=('nu_bird', 2.2), W=('nu_bird', 9.4), b=('nu_bird', 3.0), r=('nu_floe_foot', 4.4)))


# ---- the picture

# what the one at the edge does at each step of the loop: a pose of MOVER, or where it swims as (kind, column, rows that do not show yet), or None, out of sight under the water
STORY = {
    True: (['rest'] * 3 + ['shuffle', 'lean', 'slide', 'go', None, None, None, None, ('swim front', 30, 5), ('swim front', 30, 0)]
           + [('swim left', x, 0) for x in (26, 22, 18, 14, 10, 6, 2)] + [('swim front', 1, 0), ('swim right', 0, 0), 'haul', 'climb', 'up', 'up', 'turn'] + ['rest'] * 5),
    False: (['rest'] * 3 + ['shuffle', 'lean', 'slide', 'go', None, None, None, None, ('swim front', 34, 3), ('swim front', 34, 0)]
            + [('swim left', x, 0) for x in (30, 27, 24, 20, 16, 13, 10)] + [('swim front', 9, 0), ('swim right', 9, 0), 'haul', 'climb', 'up', 'up', 'turn'] + ['rest'] * 5),
}
OFF = (9, 25)                         # the steps while it is off the ice: the pan floats 1 px higher
PLAN = {
    True: dict(
        sky=[(0, 0.75), (5, 2.5), (9, 5.0), (13, 7.0), (18, 8.5)], glow=(-4, 14, 24, 1.4, 0.6),
        berg=dict(outline_=((-1, 22), (-1, 17), (2, 14), (5, 12), (7, 7), (10, 4), (13, 4.4), (15, 7), (17, 11), (20, 13), (23, 12), (26, 13.4), (28, 16), (31, 22)), water=21,
                  planes=((((-1, 22), (-1, 17), (2, 14), (5, 12), (7, 7), (10, 4), (10, 9), (7, 14), (9, 18), (6, 22)), 'nu_ice', 8.2), (((-1, 22), (-1, 18), (3, 16), (7, 14), (9, 18), (6, 22)), 'nu_ice', 6.2), (((10, 4), (13, 4.4), (14, 8), (11, 13), (9, 18), (7, 14), (10, 9)), 'nu_ice', 9.0),
                          (((13, 4.4), (15, 7), (17, 11), (16, 16), (18, 22), (6, 22), (9, 18), (11, 13), (14, 8)), 'nu_blue_ice', 5.2), (((17, 11), (20, 13), (20, 22), (14, 22), (16, 16)), 'nu_blue_ice', 3.0),
                          (((11, 14), (14, 11), (13, 17), (9, 21)), 'nu_blue_ice', 6.8), (((20, 13), (23, 12), (24, 16), (22, 22), (18, 22), (19, 17)), 'nu_ice', 7.6), (((23, 12), (26, 13.4), (28, 16), (27, 22), (22, 22), (24, 16)), 'nu_blue_ice', 4.6), (((27, 15), (32, 22), (25, 22)), 'nu_blue_ice', 2.8))),
        rows=[(19, 5.2), (21, 4.6), (24, 4.0), (30, 3.2), (40, 2.6), (54, 2.2), (63, 1.8)],
        slab=dict(x0=20, x1=61, back=40, edge=48, water=51, notches=((33, 35, 1), (46, 47, 1))), view=View(), dive=(9, 51), lane=60,
        pans=((53, 62, 'mid', False), (44, 25, 'bit', False), (3, 33, 'small', False)), sit=((54, 58, 'stand'), (45, 60, 'float')),
        glints=((19, 33, 37, 7), (19, 44, 49, 7.6), (20, 37, 43, 6.4), (20, 52, 57, 7), (21, 47, 50, 6), (22, 55, 60, 5.6), (27, 0, 5, 7.4), (28, 2, 9, 6.4), (30, 0, 3, 8.4), (31, 8, 12, 5.6), (36, 0, 6, 6.6), (37, 3, 9, 5), (41, 0, 3, 5.6),
                (44, 2, 10, 3.6), (48, 0, 5, 4), (54, 0, 7, 3.4), (57, 12, 24, 3.2), (59, 28, 36, 3.2), (62, 4, 18, 2.8), (55, 46, 63, 4.6), (56, 43, 58, 5.2), (57, 48, 63, 5.6), (58, 41, 53, 5.4), (59, 40, 52, 5.0), (60, 43, 56, 4.6), (61, 38, 49, 4.0)), fly=(11, 23, 14, ((0, 0), (12, 3), (21, -2))),
    ),
    False: dict(
        sky=[(0, 0.5), (5, 1.0), (15, 1.75), (23, 2.25), (28, 3.5), (32, 5.25), (35, 7.5)], glow=(-4, 30, 22, 1.2, 0.6),
        berg=dict(outline_=((-1, 37), (-1, 24), (2, 20), (4, 15), (7, 13), (9, 15), (11, 20), (13, 24), (16, 28), (18, 27), (21, 28.6), (24, 37)), water=37,
                  planes=((((-1, 37), (-1, 24), (2, 20), (4, 15), (7, 13), (7, 18), (5, 24), (6, 30), (4, 37)), 'nu_ice', 8.2), (((-1, 37), (-1, 28), (2, 25), (5, 24), (6, 30), (4, 37)), 'nu_ice', 6.2), (((7, 13), (9, 15), (10, 19), (8, 24), (6, 30), (5, 24), (7, 18)), 'nu_ice', 9.0),
                          (((9, 15), (11, 20), (13, 24), (12, 30), (14, 37), (4, 37), (6, 30), (8, 24), (10, 19)), 'nu_blue_ice', 5.2), (((8, 25), (11, 22), (10, 29), (6, 35)), 'nu_blue_ice', 6.8), (((13, 24), (16, 28), (16, 37), (11, 37), (12, 30)), 'nu_blue_ice', 3.0),
                          (((16, 28), (18, 27), (19, 31), (18, 37), (14, 37), (15, 32)), 'nu_ice', 7.6), (((18, 27), (21, 28.6), (25, 38), (17, 38), (19, 31)), 'nu_blue_ice', 4.2))),
        rows=[(35, 4.8), (37, 4.1), (39, 3.5), (43, 2.8), (49, 2.3), (57, 1.9), (63, 1.6)],
        slab=dict(x0=28, x1=61, back=49, edge=55, water=58, notches=((38, 40, 1), (49, 50, 1))), view=View(0.8, 61.4, 48, 55, FAR, drop=2.5), dive=(19, 58), lane=62,
        pans=((3, 47, 'small', False), (13, 43, 'bit', False)), sit=((2, 57, 'float'),),
        glints=((35, 25, 30, 7), (35, 48, 53, 7.6), (36, 27, 33, 6.4), (36, 56, 61, 7), (37, 51, 55, 6), (42, 0, 5, 7.4), (43, 3, 9, 6), (45, 0, 2, 8.4), (50, 0, 6, 5.6), (51, 5, 12, 4.4), (59, 8, 19, 3.2), (62, 0, 9, 3),
                (55, 0, 8, 5.0), (56, 0, 11, 5.4), (57, 0, 9, 5.2), (58, 1, 12, 4.6), (62, 34, 47, 3.4)), fly=(11, 22, 31, ((0, 0), (13, 0))),
    ),
}


def scene(art, p=0):
    P = PLAN[art]
    V, now, dy = P['view'], STORY[art][p], -(OFF[0] <= p < OFF[1])
    T = Tones()
    sky(T, P['sky'], P['glow'])
    sound(T, P['rows'], 'nu_deep')
    berg(T, **P['berg'])
    dashes(T, [(y, a, b, step) for y, a, b, step in P['glints']], ('nu_deep',))
    for x, y, size, flip in P['pans']:
        pan(T, x, y, size, flip)
    uncross(T)
    (x, water), age = P['dive'], p - 6
    for old in (age, age - 3):
        if 0 <= old < 6:
            rings(T, x, water + 1, 5 + 2.4 * old, 1 - old / 7)
    if 10 <= p <= 13:
        rings(T, STORY[art][12][1] + 5, P['lane'], 6 + 2.4 * (p - 10), 1.1 - (p - 10) / 5)
    slab(T, **P['slab'], dy=dy)
    heap(T, V, p, dy)
    if isinstance(now, str):
        mover(T, V, now, water, dy)
    elif now:
        swimmer(T, V, now[0], now[1], P['lane'], now[2])
    splash(T, x, water, p - 5)
    for x, y, kind in P['sit']:
        bird(T, kind, x, y)
    first, last, row, flock = P['fly']
    if first <= p < last:
        for i, (x, y) in enumerate(flock):
            bird(T, ('' if art else 'far ') + ('up' if (p + i) % 2 else 'down'), 64 - 8 * (p - first) + x, row + y)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'walrus floe')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('nu_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
