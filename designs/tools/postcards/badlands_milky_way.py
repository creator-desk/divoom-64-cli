"""badlands-milky-way: the Milky Way arches over the Badlands at night, for the South Dakota series on a 64x64 LED panel.

The picture. A clear, moonless June night. The Milky Way is one broad arch: it rises from the skyline on the left, bends over the top and comes down on the right, pale blue in its left leg, violet overhead, rose and
cream where its heart sinks to the horizon, split lengthways by dark dust lanes. Under it stand the spires of the Badlands, nearly black, their level beds only just visible, with a thin starlit edge. On a swell of open
grass a child bends to the eyepiece of a small telescope and a grown-up stands beside; a dim red lamp on the ground, the kind stargazers use, reddens the sides turned to it. A coyote stands on a ridge at the right.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A shooting star crosses the sky inside the arch; the grown-up points up; the child straightens to look, and later bends to the eyepiece
again. The coyote looks round at them, trots behind a spire, and comes back to its place. Three stars swell and fade, one after another.

The face. The arch stands wider: its legs climb the two side columns and its crown passes above the clock, so that the clock and the date lie on one even patch of night sky. Nothing at x 10-54 above row 28 changes.

For copying: arch (a river of light along any bent spine, with hand-laid clouds and lanes), spires, wall and ledge (the badlands by starlight, in level beds), SCOPE, ADULT, CHILD, COYOTE, lamp.
Tones and the small helpers come from badlands_sunrise.py."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'badlands-milky-way'
FRAMES, SPEED = 48, 200
META = {"title": "Badlands Night", "category": "nature",
        "description": "The Milky Way arches over the dark spires of the Badlands in South Dakota while two stargazers share a small telescope and a coyote watches from a ridge. "
                       "#southdakota #milkyway #pixelart"}
# the series' dusk and night pair, light on dark: a clock in the cream of lit rock and a date in badlands pink
TEXT = ('#FFF2DC', '#FFB4A4')

# The first eight ramps are the series' own (badlands_sunrise.py); the sd_stars_ ones are this picture's.
pk.register_ramps({
    # dusk and night sky: ink (0-2), night blue (3-4), blue violet (5-6), violet rose (7-8), ember peach (9-10)
    'sd_night': pk.make_ramp(['#0A1034', '#161E5C', '#2C3488', '#5A50AC', '#A474BC', '#F2A4A4']),
    # June grass: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), evening gold green (8-10)
    'sd_grass': pk.make_ramp(['#1C2C64', '#1A5C6C', '#2E905C', '#70BA50', '#BCDC62', '#FAF4A0']),
    # sweet clover and other yellow flowers: teal green (0-1), leaf green (2-3), gold green (4), gold (5-6), yellow (7-8), pale (9-10)
    'sd_clover': pk.make_ramp(['#1E5C68', '#4C9C54', '#C2D040', '#FCCE30', '#FFE65C', '#FFFAC0']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # steel, rails, roofs, tyres: ink (0-2), blue slate (3-4), steel blue (5-6), pale steel (7-8), sunlit (9-10)
    'sd_steel': pk.make_ramp(['#10163E', '#26326C', '#4A5A9C', '#7C90C6', '#B8C4E4', '#FFE8CC']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'sd_skin': pk.make_ramp(['#3A1830', '#6E3436', '#A85C3E', '#DC9064', '#FCC09A', '#FFE8D4']),
    # plain cool cloth and denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'sd_cool': pk.make_ramp(['#12183E', '#1E3870', '#3666A4', '#669CCE', '#AED2EA', '#FCF6E8']),
    # the Milky Way's warm part: night violet (0-2), violet (3-4), orchid (5-6), rose (7-8), cream (9-10)
    'sd_stars_rose': pk.make_ramp(['#34358C', '#5646A6', '#8A5EBC', '#C880C0', '#F4B2C4', '#FFECDC']),
    # the Milky Way's cool part: night blue (0-2), blue violet (3-4), periwinkle (5-6), pale blue (7-8), ice (9-10)
    'sd_stars_blue': pk.make_ramp(['#30388E', '#4450AC', '#6474CA', '#92A4E4', '#C6D4F8', '#F4F6FF']),
    # badlands by starlight: black violet (0-2), ink violet (3-4), violet (5-6), lilac (7-8), starlit edge (9-10)
    'sd_stars_rock': pk.make_ramp(['#120C30', '#1E1646', '#36285E', '#5A4482', '#8A74B4', '#C0AEE0']),
    # the pale beds in that rock: plum violet (0-3), dusky rose (4-6), pink (7-10)
    'sd_stars_bed': pk.make_ramp(['#1E1440', '#34225A', '#583A78', '#845890', '#B484AC', '#E4B8C8']),
    # the coyote's coat by starlight: ink (0-1), grey brown (2-5), tan (6-7), pale (8-10)
    'sd_stars_coat': pk.make_ramp(['#120C2C', '#2E2240', '#584658', '#8C7478', '#C8AC98', '#F0DCC0']),
    # grass by a dim red lamp: blue-green night (0-2), plum (3-4), wine (5-6), red (7-8), coral (9-10)
    'sd_stars_red': pk.make_ramp(['#1A2E5E', '#32285A', '#5E2450', '#962A44', '#D8403C', '#FF9070']),
})
FINE = ('sd_night',)                  # laid in quarter steps; the others in half steps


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


def strata(rows, beds, shift):
    """Which rows of the rock are pale beds, 1 or 0: beds of (first row, rows deep), all level and nearly at one height from spire to spire; shift: rows this spire's own are out."""
    on = np.zeros_like(rows)
    for top, deep in beds:
        on = np.where((rows - shift >= top) & (rows - shift < top + deep), 1.0, on)
    return on


def spires(T, P, peaks, light=0.0):
    """Badlands spires by starlight, back ones first, each (column, row of its tip, columns it spreads left, right, lean of its crest in columns a row, rows its beds are out). It falls sheer at first, spreads until it
    meets its neighbours, and wanders a little as it goes, both edges the same way. The face left of its crest is turned to the sky's paler side, the other is nearly black; the beds are only just told apart."""
    for n, (x, top, wl, wr, lean, shift) in enumerate(peaks):
        open_ = T.step < 0
        t = YY - top
        pale = strata(YY, P['beds'], shift)
        crest = x + lean * t + 1.2 * (vn(0 * XX + 9.0 * n, YY, 2.7, 5) - 0.5)
        go = (1 - np.exp(-np.maximum(t, 0) / 6.0)) + 0.06 * t
        rough = 1.5 * (vn(0 * XX + 5.0 * n, YY, 2.6, 8) - 0.5)
        a, b = x - wl * go - rough * (t > 3), x + wr * go - rough * (t > 3)
        on = (t >= 0) & (XX >= np.round(a)) & (XX <= np.round(b))
        left = XX <= crest
        s = np.where(left, 4.2 - 0.07 * np.maximum(t, 0), 1.7) + light
        s = np.where((~left) & (XX >= np.round(b) - 1) & (t > 4), s + 0.7, s)      # a little sky light comes back round the dark side
        T.put(on, 'sd_stars_rock', whole(s, 2))
        T.put(on & (pale > 0), 'sd_stars_bed', whole(s + 0.4, 2))
        rim = on & (XX == np.round(a)) & (t < 12) & open_[np.maximum(0, YY.astype(int) - 1), np.maximum(0, XX.astype(int) - 1)]     # starlight on the edge that stands against the sky
        T.put(rim, 'sd_stars_rock', whole(7.6 - 0.2 * t, 2))
        T.put(on & (t < 1) & open_, 'sd_stars_rock', 7.5)


def wall(T, P, line):
    """The dark wall that joins the spires' feet: line, its top as (column, row) points."""
    d = YY - np.round(np.interp(XX, *zip(*line), right=99))
    pale = strata(YY, P['beds'], 0)
    s = 1.6 + 1.0 * (vn(XX, YY * 0.2, 2.4, 6) > 0.6)
    T.put(d >= 0, 'sd_stars_rock', whole(s, 2))
    T.put((d >= 0) & (pale > 0), 'sd_stars_bed', whole(s + 0.4, 2))


def ledge(T, P):
    """The long ridge the coyote walks on: a flat pale cap, broken a little, over a dark wall cut by a few unlike gullies."""
    L = P['ledge']
    top = np.round(np.interp(XX, *zip(*L['top']), left=99)) + 0
    d = YY - top
    s = 2.2 + 1.1 * (vn(XX, YY * 0.25, 2.6, 11) > 0.55)
    for a, b, wide in L['gullies']:
        off = XX - a - (b - a) * d / 14.0
        s = np.where((np.abs(off) < wide * (0.5 + d / 14.0)) & (d > 1), 1.0, np.where((off >= wide * (0.5 + d / 14.0)) & (off < wide * (0.5 + d / 14.0) + 1.5) & (d > 1), 4.0, s))
    pale = strata(YY, P['beds'], L['shift'])
    T.put(d >= 0, 'sd_stars_rock', whole(s, 2))
    T.put((d >= 2) & (pale > 0), 'sd_stars_bed', whole(s + 0.4, 2))
    T.put(d == 0, 'sd_stars_rock', 7.0)
    T.put((d == 1) & (vn(XX, 0 * XX, 2.1, 3) > 0.35), 'sd_stars_bed', 5.0)


# ---- the sky

def river(P):
    """Each pixel's place along the arch (s, in pixels from its left foot) and off it (d, plus inside the arch)."""
    pts = np.array(P['spine'], float)
    t = np.linspace(0, len(pts) - 1, 400)
    # a smooth closed-form walk through the hand-laid points (Catmull-Rom)
    q = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    i = np.minimum(t.astype(int), len(pts) - 2)
    f = (t - i)[:, None]
    a, b, c, e = q[i], q[i + 1], q[i + 2], q[i + 3]
    way = 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - e) * f ** 2 + (3 * b - a - 3 * c + e) * f ** 3)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(way, axis=0).T))])
    gap = np.hypot(XX[..., None] - way[:, 0], YY[..., None] - way[:, 1])
    k = gap.argmin(-1)
    go = np.gradient(way, axis=0)
    off = (XX - way[k, 0]) * -go[k, 1] + (YY - way[k, 1]) * go[k, 0]
    return run[k], np.where(off > 0, 1, -1) * gap.min(-1), run[-1]


def arch(P):
    """How bright the Milky Way is, 0 .. 1, and where along it each pixel lies, 0 .. 1. Unlike clouds of light and dark lanes are laid by hand as (share of the way along, pixels off the spine, ...); the grain runs along
    the river, so its edges are torn lengthways and never puff out like smoke or lie even like a rainbow."""
    s, d, long = river(P)
    u = s / long
    e = d + 2.4 * (vn(s, d, 8.0, 1) - 0.5)
    grain = 0.6 * vn(s / 2.4, d, 2.2, 5) + 0.4 * vn(s / 1.7, d, 1.2, 6) - 0.5
    w = np.interp(u, *zip(*P['half']))
    v = 0.50 * np.exp(-((np.abs(e) / w) ** 2.4))
    for a, b, rs, rd, up in P['clouds']:
        v = v + up * np.exp(-(((s - a * long) / rs) ** 2 + ((e - b) / rd) ** 2))
    v = v * (1 + 0.8 * grain)
    for path, up in P['lanes']:
        at = np.interp(u, [q[0] for q in path], [q[1] for q in path]) + 2.0 * (vn(s, 0 * s, 4.0, 8) - 0.5)
        wide = np.interp(u, [q[0] for q in path], [q[2] for q in path]) * (1 + 0.9 * grain)
        v = v - up * np.exp(-(np.abs(d - at) / np.maximum(0.2, wide)) ** 2.4) * (wide > 0.2)
    return np.clip(v, 0, 1), u


def planes(g, levels):
    """The field cut into flat planes; a pixel that stands alone takes the middle value of its neighbours."""
    q = np.round(g * levels)
    p = np.pad(q, 1, mode='edge')
    near = np.stack([p[1 + a:N + 1 + a, 1 + b:N + 1 + b] for a in (-1, 0, 1) for b in (-1, 0, 1)])
    return np.where((near == q).sum(0) < 3, np.median(near, 0), q) / levels


STAR = {'a': ('#FFF8E4', 0.96), 'b': ('#D8E6FF', 0.80), 'c': ('#F4CFE0', 0.60), 'd': ('#C4C8F4', 0.44)}


def night(art):
    """The whole still sky."""
    P = PLAN[art]
    s = np.interp(YY, *zip(*P['sky']))
    g, u = arch(P)
    sink = ease((YY - P['sink'] + 0.25 * (63 - XX) * (XX > 32)) / 9.0)                          # the river thins into the paler air over the horizon
    g = g * (1 - 0.85 * sink)
    if not art:                                                  # one even patch of night for the clock and the date
        x0, y0, x1, y1 = QUIET
        away = (np.abs(XX - (x0 + x1) / 2) / ((x1 - x0) / 2 + 1)) ** 4 + (np.maximum(0, y1 - YY) / (y1 - y0 + 1.5)) ** 4
        g = g * ease((away - 1) / 0.9 + 0.5 * (vn(XX, YY, 3.0, 17) - 0.5))
        g[int(y0):int(y1) + 1, int(x0):int(x1) + 1] = 0
    g = planes(g, 14)
    im = colours('sd_night', whole(np.clip(s + np.clip(g, 0, 0.3) / 0.3 * np.clip(5.0 - s, 0, 1.9), 0, 9.6), 4))
    core = g > 0.30
    warm = whole(ease((u + 0.25 * (vn(XX, YY, 6.0, 21) - 0.5) - P['turn'] + 0.16) / 0.32), 4)[..., None]      # from the cool ramp to the warm one in four even mixtures
    step = whole(np.clip(1.0 + 12.0 * (g - 0.30), 0, 9.6), 2)
    im[core] = (colours('sd_stars_blue', step) * (1 - warm) + colours('sd_stars_rose', step) * warm)[core]
    glitter = core & (_hash(XX, YY, 9) > 0.965 - 0.05 * g)        # single faint stars in the river itself
    glitter[1:] &= ~glitter[:-1]
    glitter[:, 1:] &= ~glitter[:, :-1]
    for x, y in P['plain']:                                      # two or three of them would make a small plus with their neighbours
        glitter[y, x] = False
    im[glitter] += (np.array(rgb('#FFF6EE')) - im[glitter]) * 0.5
    for row in P['stars']:
        for x, y in row[1:]:
            if (x, y) in P['skip']:
                continue
            if not art and QUIET[0] <= x <= QUIET[2] and y <= QUIET[3] + 2:
                continue
            c, a = STAR[row[0]]
            im[y, x] += (np.array(rgb(c), float) - im[y, x]) * a
    return im


def meteor(im, P, p):
    """One shooting star, a pixel to a column: its head moves along a short line and each place it has passed fades over five poses."""
    (x0, y0), (x1, y1), at, n = P['meteor']
    way = 1 if x1 > x0 else -1
    for x in range(x0, x1 + way, way):
        u = (x - x0) / (x1 - x0)
        age = p - at - u * n
        if 0 <= age < 6:
            y = int(math.floor(y0 + (y1 - y0) * u + 0.5))
            a = (1 - age / 6) * min(1, 0.4 + 2.0 * u) * min(1, 0.45 + 3 * (1 - u))
            im[y, x] += (np.array(rgb('#FFF6DC' if age < 1.5 else '#D8E0FF'), float) - im[y, x]) * round(a * 6) / 6


# ---- the watchers. Everything faces left; capital letters are the edges turned to the red lamp

# a small telescope on a tripod: a pale tube, its dark lens hood at the top, a short eyepiece turned up at its lower end
SCOPE = ['.kk.......',
         'kwwt......',
         '.wwt......',
         '...wt.....',
         '...wwt....',
         '....wwt.e.',
         '.....wwe..',
         '.....mm...',
         '....m.mM..',
         '...m..m.M.',
         '...m..m.M.',
         '..m...m..M']
# the child, who takes turns at the eyepiece: its feet stay in one place. h hair, s skin, c jacket, d its shade, t trousers, b boots
CHILD = {'peep': ['.......',
                  '.hhh...',
                  'shhh...',
                  'sshh...',
                  '..dcc..',
                  '..dccC.',
                  '...dcC.',
                  '...t.T.',
                  '...b.B.'],
         'half': ['..hh...',
                  '.shhh..',
                  '.sshh..',
                  '..dcc..',
                  '..dccC.',
                  '...dcC.',
                  '...dcC.',
                  '...t.T.',
                  '...b.B.'],
         'up': ['...shh.',
                '..sshh.',
                '...shh.',
                '...dcC.',
                '...dcC.',
                '...dcC.',
                '...dcC.',
                '...t.T.',
                '...b.B.']}
# the grown-up beside it, the lamp on the left
ADULT = {'rest': ['....hh..',
                  '...shhh.',
                  '...sshh.',
                  '....cc..',
                  '...Cccd.',
                  '...Cccd.',
                  '...Cccd.',
                  '...Cccd.',
                  '....Ttt.',
                  '....T.t.',
                  '....T.t.',
                  '...BB.bb'],
         'lift': ['....hh..',
                  '...shhh.',
                  '...sshh.',
                  '....cc..',
                  's.cCccd.',
                  '.cccccd.',
                  '...Cccd.',
                  '...Cccd.',
                  '....Ttt.',
                  '....T.t.',
                  '....T.t.',
                  '...BB.bb'],
         'point': ['s...hh..',
                   'c..shhh.',
                   '.c.sshh.',
                   '.cc.cc..',
                   '..cCccd.',
                   '...Cccd.',
                   '...Cccd.',
                   '...Cccd.',
                   '....Ttt.',
                   '....T.t.',
                   '....T.t.',
                   '...BB.bb']}
SCOPE_INK = dict(k=('sd_steel', 2.0), w=('sd_white', 6.5), t=('sd_white', 3.0), e=('sd_steel', 6.0), m=('sd_steel', 5.0), M=('sd_stars_red', 8.0))
ADULT_INK = dict(h=('sd_hide', 1.6), s=('sd_skin', 6.0), c=('sd_cool', 5.4), d=('sd_cool', 3.8), C=('sd_stars_red', 7.4), t=('sd_cool', 2.0), T=('sd_stars_red', 5.4), b=('sd_hide', 1.0), B=('sd_stars_red', 5.4))
CHILD_INK = dict(h=('sd_hide', 3.6), s=('sd_skin', 7.6), c=('sd_clover', 6.2), d=('sd_clover', 5.0), C=('sd_stars_red', 8.4), t=('sd_cool', 2.0), T=('sd_stars_red', 5.8), b=('sd_hide', 1.0), B=('sd_stars_red', 5.4))

# the coyote, facing left: k dark coat, l its paler back, p pale throat and muzzle, n nose, m far legs, t tail, T its dark tip
COYOTE = {'stand': ['..k.k......',
                    '..kkk......',
                    'nplkk......',
                    '...pkllll..',
                    '...pkkkkkt.',
                    '...pkk.kktt',
                    '...km..kmtt',
                    '...km..k.mT',
                    '...km..k.m.'],
          'look': ['....k.k....',
                   '....kkk....',
                   '....kklpn..',
                   '...pkklll..',
                   '...pkkkkkt.',
                   '...pkk.kktt',
                   '...km..kmtt',
                   '...km..k.mT',
                   '...km..k.m.'],
          'trot1': ['..k.k......',
                    '..kkk......',
                    'nplkk......',
                    '...pkllll..',
                    '...pkkkkktt',
                    '...pkk.kktt',
                    '..k.m..km.T',
                    '.k..m.k..m.',
                    '....m.k..m.'],
          'trot2': ['..k.k......',
                    '..kkk......',
                    'nplkk......',
                    '...pkllll..',
                    '...pkkkkktt',
                    '...pkk.kktt',
                    '...mk..mk.T',
                    '...mk..mk..',
                    '....k...k..']}
COYOTE_INK = {ch: ('sd_stars_coat', v) for ch, v in dict(k=1.2, l=3.6, p=6.6, n=0.2, m=3.4, t=2.8, T=0.4).items()}


def swell(T, P, p=0):
    """The swell of open grass they stand on, by starlight, with the red lamp's pool laid on a ramp of its own."""
    crest = np.round(curve(P['grass'], XX))
    d = YY - crest
    s = 1.9 - 0.10 * d + 0.9 * (vn(XX * 0.5 + 0.3 * YY, YY * 1.4, 2.6, 3) - 0.5)
    s = np.where((d == 0) & (vn(XX, 0 * XX, 3.3, 4) > 0.35) & (np.abs(XX - P['adult'][0] - 4) > 3), 2.6, s)        # the crest's starlight breaks off behind the grown-up's legs, or they cross
    s = np.where((d == 0) & (np.abs(XX - P['adult'][0] - 4) <= 3), 0.8, s)
    T.put(d >= 0, 'sd_grass', whole(np.clip(s, 0.2, 3), 2))
    for x, foot, tall in P['tufts']:
        for i, (a, h) in enumerate(((0, 0.7), (1, 1.0), (2, 0.6))):
            for j in range(max(1, int(round(tall * h)))):
                T.dot(x + a + 0.5 * i * j / tall, foot - j, 'sd_grass', 1.8 + 0.4 * j)
    x, y = P['lamp']
    r = np.hypot((XX - x - 0.5) / 12.0, (YY - y - 0.5) / 4.6)
    up = 5.2 * (1 - ease(r + 0.16 * (vn(XX, YY, 2.0, 5) - 0.5))) ** 1.3
    on = (d >= 0) & (up > 0.8)
    T.put(on, 'sd_stars_red', whole(0.6 + up, 2))


def lamp(T, P):
    """The red lamp: a low dark body, one bright red pane two pixels wide, a paler pixel in it."""
    x, y = P['lamp']
    T.dot(x, y, 'sd_stars_red', 9.4)
    T.dot(x + 1, y, 'sd_stars_red', 8.6)
    T.dot(x, y - 1, 'sd_stars_red', 8.0)
    T.dot(x + 1, y - 1, 'sd_stars_red', 8.0)
    for q in (0, 1):
        T.dot(x + q, y + 1, 'sd_steel', 1.0)
        T.dot(x + q, y - 2, 'sd_steel', 1.0)


# ---- the plan

# spires: (column, row of the tip, columns it spreads left, right, lean, rows its beds are out)
WEST = [(1, 25, 1.4, 1.8, 0.05, 0), (4.2, 31, 1.2, 1.6, 0.05, 0), (11.8, 27, 1.0, 1.6, 0.06, 0), (8, 16, 1.8, 1.6, 0.05, 0), (14.3, 33, 1.0, 1.4, 0.06, 0), (17.6, 22, 1.3, 1.7, 0.08, 0), (20.8, 32, 1.0, 1.8, 0.08, 0), (24, 41, 1.2, 1.8, 0.08, 0),
        (2.5, 38, 1.8, 2.2, 0.08, 0), (6.5, 34, 1.6, 2.0, -0.05, 0), (11, 37, 1.6, 2.2, 0.1, 0), (15.5, 41, 1.8, 2.2, 0.1, 0), (20, 44, 2.0, 2.2, 0, 0)]
WALL = [(0, 34), (5, 36), (10, 35), (14, 38), (19, 37), (23, 44), (26, 49), (27, 51)]
EAST = [(63.5, 30, 2, 3, 0, 1), (60.5, 25, 2.0, 2.4, 0.06, 0), (62.5, 37, 2.4, 3, 0, 0), (59.5, 43, 2, 2.4, 0.1, 1)]
LEDGE = dict(top=[(42, 52), (42.4, 48), (43.4, 44), (44.4, 41), (48, 41), (64, 41)], gullies=[(47.5, 46, 0.5), (51.5, 52.5, 0.8), (56, 55, 0.5)], shift=0)
ROCK = [(19, 1), (23, 2), (28, 1), (31, 2), (36, 1), (39, 1), (43, 2), (48, 1)]
QUIET = (17, 4, 45, 24)               # the columns and rows the clock and the date can light, with 2 px round them
PLAN = {
    True: dict(sky=[(0, 1.5), (10, 2.25), (22, 3.25), (32, 4.5), (39, 6.0), (46, 7.5)], sink=33,
               spine=[(1, 48), (4, 32), (12, 17), (27, 9.5), (43, 11.5), (56, 22), (62, 36), (64, 50)], half=[(0, 6.8), (0.3, 7.4), (0.6, 8.0), (0.8, 8.5), (1, 7.5)], turn=0.42,
               clouds=[(.12, 0.5, 9, 3.2, .40), (.28, -1.5, 8, 2.6, .30), (.42, 2, 7, 2.6, .30), (.54, -2, 8, 2.8, .36), (.68, 2.2, 7, 3.0, .42), (.80, -2.4, 8, 3.0, .44), (.86, 3, 6, 2.6, .36)],
               lanes=[([(0, 1.6, .5), (.15, -1, .9), (.3, 1.0, 1.2), (.45, -0.6, 1.2), (.6, 0.6, 1.5), (.75, 0, 1.9), (.9, 0.8, 1.6), (1, 0, 1)], .46), ([(.6, 0, 0), (.68, 4.2, .9), (.8, 5.8, 1), (.86, 7, 0)], .34)],
               stars=[('a', (20, 22), (44, 27), (6, 7), (58, 6), (33, 31)), ('b', (27, 20), (37, 19), (15, 35), (51, 3), (2, 15), (25, 34), (46, 22)), ('c', (31, 25), (22, 29), (40, 34), (18, 2), (61, 17), (9, 11), (50, 5), (36, 3)),
                      ('d', (24, 25), (35, 23), (29, 29), (41, 22), (12, 4), (3, 3), (62, 10), (42, 31), (20, 37), (30, 1))],
               plain=[(4, 23)], skip=[(35, 23), (41, 22), (31, 25)], wax=[(38, 27, 2), (16, 28, 13), (54, 8, 23)], meteor=((41, 21), (28, 28), 3, 6),
               beds=ROCK, west=WEST, east=EAST, wall=WALL, ledge=LEDGE, grass=[(-1, 54), (12, 53.6), (28, 52), (42, 52), (54, 53), (64, 55)], tufts=[(4, 62, 3), (13, 59, 2), (50, 61, 3), (58, 60, 2), (20, 63, 3)],
               scope=(18, 53), child=(27, 53), adult=(34, 54), lamp=(34, 55), coyote=(45, 40)),
}
PLAN[False] = dict(PLAN[True], west=[(17.4, 27, 1.3, 1.7, 0.08, 0) if q[0] == 17.6 else q for q in WEST],      # this spire stands lower, clear of the date
                   sky=[(0, 2.25), (10, 2.75), (22, 3.75), (30, 4.5), (38, 6.0), (45, 7.5)], sink=34,
                   spine=[(3, 50), (5, 30), (8, 13), (17, 1), (32, -1.5), (46, 1), (55, 13), (60, 30), (63, 50)],
                   plain=[(9, 11), (7, 13)], skip=[(46, 22), (33, 31), (42, 31), (29, 29), (44, 27)], wax=[(31, 38, 2), (3, 14, 13), (42, 37, 23)], meteor=((43, 29), (30, 35), 3, 6),
                   lanes=[([(0, 1.6, .5), (.12, -1, .9), (.25, 1.0, 1.2), (.35, -2, 1), (.5, -3, .8), (.62, -1.5, 1.2), (.75, 0, 1.9), (.9, 0.8, 1.6), (1, 0, 1)], .46)],
                   clouds=[(.12, 0.5, 9, 3.2, .40), (.24, -1.5, 8, 2.6, .30), (.36, 2, 6, 2.6, .34), (.47, 2, 7, 2.2, .40), (.57, 2, 7, 2.4, .40), (.68, 2.2, 7, 3.0, .42), (.80, -2.4, 8, 3.0, .44), (.86, 3, 6, 2.6, .36)])
_STILL = {}


# the coyote by pose: (drawing, columns from its own place, facing right)
TROT = {**{p: ('look', 0, False) for p in range(10, 14)}, 14: ('stand', 0, True), 15: ('trot1', 3, True), 16: ('trot2', 6, True), **{p: None for p in range(17, 25)},
        25: ('trot2', 6, False), 26: ('trot1', 3, False)}


def pose_of(p):
    """The grown-up, the child and the coyote at pose p."""
    child = 'half' if p in (8, 23) else 'up' if 8 < p < 23 else 'peep'
    adult = 'lift' if p in (5, 17) else 'point' if 5 < p < 17 else 'rest'
    return adult, child, TROT.get(p, ('stand', 0, False))


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = night(art)
    im = _STILL[art].copy()
    for x, y, at in P['wax']:                                   # a star that swells and fades once a loop
        u = ((p - at + BEATS / 2) % BEATS) - BEATS / 2
        a = math.cos(min(1, abs(u) / 6.0) * math.pi / 2) ** 2
        im[y, x] += (np.array(rgb('#FFFCF0'), float) - im[y, x]) * round(0.9 * a * 6) / 6
    meteor(im, P, p)
    adult, child, beast = pose_of(p)
    T = Tones()
    wall(T, P, P['wall'])
    spires(T, P, P['west'])
    ledge(T, P)
    x, foot = P['coyote']
    if beast:
        kind, dx, right = beast
        T.sprite(COYOTE[kind], x + dx, foot, COYOTE_INK, flip=right)
    spires(T, P, P['east'])
    T.put((YY >= 50) & (T.step < 0), 'sd_stars_rock', 1.5)     # no sky under the land's feet
    uncross(T)
    swell(T, P)
    T.sprite(SCOPE, *P['scope'], SCOPE_INK)
    T.sprite(ADULT[adult], *P['adult'], ADULT_INK)
    T.sprite(CHILD[child], *P['child'], CHILD_INK)
    lamp(T, P)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'starlight')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('sd_night', s)) for y, s in PLAN[False]['sky'] if y <= 30]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
