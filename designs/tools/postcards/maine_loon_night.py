"""maine-loon-night: a common loon calls on a still lake under the Milky Way, for the Maine series on a 64x64 LED panel.

The picture. A clear July night, looking south. The Milky Way leans up from the spruces on the far shore, clouds of rose and cream split by dark lanes, and stands again, darker and torn, in the lake. A loon lies low on
the water across that mirrored light: black head, red eye, dagger bill, a collar of white bars, checks on the back, a white breast. A second one floats far off. On the point at the right is a log camp with one lit
window, its light broken on the water; on the granite at the near edge a green canoe lies turned over.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The loon calls, neck stretched and bill open, and two rings spread through the mirrored stars; it draws its neck back and lies still; the far
bird lifts its bill and two small rings answer; the water settles; the loon stretches its neck and calls again. Three stars swell and fade, one after another, and so do their images.

The face. The Milky Way leans up the left side column, clear of every pixel the digits can light, and the lake lies eight rows lower. Nothing at x 10-54 above row 28 changes.

For copying: river, light_at and planes (a Milky Way from a hand-laid spine, clouds and lanes, callable at any place, so that lake() can ask for its mirror), ring_waves (rings as light and a one-pixel slip of what the
water mirrors), LOON, CAMP, near (the bow of an upturned canoe on stone), gold (a window's path on the water)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'maine-loon-night'
FRAMES, SPEED = 48, 200
META = {"title": "Loon Night", "category": "nature",
        "description": "A loon calls across a still dark lake in Maine and rings spread through the mirrored Milky Way, with a cabin window lit on the spruce shore and a canoe turned over on the rocks. "
                       "#maine #milkyway #pixelart"}
# the series' light pair, for dusk and night: a clock in warm white and a date in butter yellow
TEXT = ('#FFF8E6', '#FFDA78')

# Ramps, 11 steps, shadow (0) to full light (10). The first group is the series' own (lobster_boat_dawn.py); the me_loon_ ones are this picture's.
pk.register_ramps({
    # pink granite: violet shade (0-2), mauve (3-4), rose (5-6), pink granite (7-8), sunlit (9-10)
    'me_granite': pk.make_ramp(['#3A3464', '#6C5486', '#A87896', '#DCA09E', '#F8C8B0', '#FFEAD4']),
    # gull and loon, black and white: black (0-1), slate (2-4), back of a gull (5-6), pale grey (7-8), white (9-10)
    'me_gull': pk.make_ramp(['#0A1024', '#2A3450', '#5C6C90', '#98A8C8', '#D4DCEA', '#FFFFFA']),
    # lamps and lit windows, and whatever stands in lamplight: night blue (0-1), plum (2), brick rose (3-4), orange (5-6), butter (7-8), cream (9-10)
    'me_lamp': pk.make_ramp(['#1C2258', '#5A3068', '#BC5850', '#FF9C38', '#FFD66C', '#FFF6D0']),
    # dark wet ledge rock: ink (0-1), slate blue (2-4), blue grey (5-6), wet shine (7-10)
    'me_ledge': pk.make_ramp(['#101A38', '#232F54', '#3E4A74', '#6670A0', '#9CA2C8', '#E4DCE6']),
    # lily pads: deep water green (0-2), pad green (3-5), light green (6-7), shine (8-10)
    'me_lily': pk.make_ramp(['#0C2E48', '#145A5C', '#268A62', '#5EB674', '#A8DC98', '#ECF8CC']),
    # red and coral paint: wine (0-1), dark red (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'me_red': pk.make_ramp(['#3A0E34', '#7C1A3C', '#C42C34', '#F0543E', '#FF9A78', '#FFDCC0']),
    # weathered shingle: violet shade (0-2), slate lilac (3-4), silver lilac (5-7), sunlit (8-10)
    'me_shingle': pk.make_ramp(['#2E3060', '#54588C', '#8082B0', '#B0AACA', '#DECED4', '#FFF0DC']),
    # spruce: ink blue (0-1), blue spruce (2-3), spruce green (4-5), light green (6-7), sunlit tips (8-10)
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    # teal paint of boats and buoys, and green cloth: navy (0-1), deep teal (2-3), teal (4-5), aqua (6-7), pale (8-10)
    'me_teal': pk.make_ramp(['#0A2444', '#0E4C66', '#127C84', '#36AEA4', '#8CDCC8', '#E8FAEC']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'me_wood': pk.make_ramp(['#2A1C44', '#5C3852', '#94624E', '#C8945C', '#F0C88C', '#FFEECA']),
    # July night sky: ink blue (0-1), night blue (2-4), blue violet (5-6), violet (7-8), lilac (9-10)
    'me_loon_sky': pk.make_ramp(['#0C1244', '#172262', '#283888', '#454CA4', '#7266BC', '#B094D0']),
    # the Milky Way: blue violet (0-2), violet (3-4), orchid (5-6), rose cream (7-8), cream (9-10)
    'me_loon_galaxy': pk.make_ramp(['#3C449C', '#6256AE', '#9472C2', '#CE9CCC', '#F6CCC8', '#FFF2DC']),
    # the still lake that mirrors that sky: ink (0-1), deep blue (2-4), blue (5-6), periwinkle (7-8), pale lilac (9-10)
    'me_loon_water': pk.make_ramp(['#080E36', '#101C56', '#1C3278', '#33509C', '#6678C0', '#B8BCE6']),
    # the Milky Way in the water, a little darker and bluer: deep violet (0-2), violet (3-4), lilac (5-7), pale rose (8-10)
    'me_loon_glass': pk.make_ramp(['#24388A', '#48489C', '#7260B0', '#A484C4', '#CEA8D0', '#F2D2DA']),
})
FINE = ('me_loon_sky', 'me_loon_water')          # ramps laid in quarter steps; the others in half steps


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


# ---- the sky and its mirror

# top: the first row of water. sky: (row, step). spine: the Milky Way's middle line, from the horizon up (rows above the panel are seen only in the water). half: (share of the way along, half width).
PLAN = {
    True: dict(top=31, sky=[(-6, 1.0), (4, 2.0), (14, 3.25), (23, 5.0), (31, 7.0)],
               spine=[(39, 36), (36, 28), (31, 19), (26, 10), (19, 0), (12, -12)], half=[(0, 6.0), (0.3, 8.5), (0.6, 8.0), (1, 7.0)]),
    False: dict(top=39, sky=[(-6, 1.5), (8, 2.5), (20, 3.5), (30, 5.0), (39, 7.0)],
                spine=[(27, 43), (23, 35), (15, 26), (8, 16), (4, 6), (1, -8)], half=[(0, 5.5), (0.3, 7.5), (0.6, 6.5), (1, 6.5)]),
}
# clouds of light: (share of the way up, pixels off the spine, reach along, reach across, how bright); dark lanes: [(share, pixels off, half width), ...], how dark
CLOUDS = {True: [(0.16, -1.5, 5, 3.2, 0.62), (0.30, 2.6, 4.2, 2.4, 0.5), (0.40, -3.2, 5.5, 2.4, 0.55), (0.56, 1.8, 5, 2.6, 0.5), (0.72, -2.0, 6, 2.6, 0.4), (0.90, 1.4, 6, 2.8, 0.34)],
          False: [(0.13, -1.0, 4.5, 3.0, 0.62), (0.21, 3.4, 5, 2.2, 0.1), (0.31, -2.2, 6, 2.4, 0.55), (0.52, -0.4, 6, 2.2, 0.42), (0.68, -1.6, 6, 2.4, 0.45), (0.90, 1.4, 6, 2.8, 0.34)]}
LANES = {True: [([(0.0, 1.2, 0.3), (0.12, 0.8, 1.5), (0.30, -0.6, 1.7), (0.46, -0.6, 1.3), (0.60, -1.6, 0.9), (0.72, 0.8, 0.2)], 0.75), ([(0.36, 3.0, 0.2), (0.48, 4.2, 1.1), (0.70, 1.8, 1.4), (0.95, 0.4, 1.0)], 0.6)],
         False: [([(0.0, 0.8, 0.3), (0.10, 1.2, 1.0), (0.24, 0.6, 1.4), (0.36, 0.2, 1.3), (0.50, -0.8, 0.8), (0.62, -1.4, 0.2)], 0.75), ([(0.42, 2.6, 0.2), (0.54, 3.4, 1.0), (0.72, 1.8, 1.4), (0.95, 0.4, 1.0)], 0.6)]}


def river(P, x, y):
    """Each place's share of the way up the Milky Way (u), its distance along (s) and off it (d, plus to the right), for arrays of columns and rows."""
    pts = np.array(P['spine'], float)
    t = np.linspace(0, len(pts) - 1, 300)
    way = np.stack([curve(list(zip(range(len(pts)), pts[:, i])), t) for i in (0, 1)], 1)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(way, axis=0).T))])
    gap = np.hypot(x[..., None] - way[:, 0], y[..., None] - way[:, 1])
    k = gap.argmin(-1)
    return run[k] / run[-1], run[k], np.where(x > way[k, 0], 1, -1) * gap.min(-1)


def light_at(art, x, y):
    """How bright the Milky Way is, 0 .. 1, at arrays of columns and rows: clouds and lanes by hand, torn lengthways by grain that runs along the band."""
    P = PLAN[art]
    u, s, d = river(P, x, y)
    e = d + 2.2 * (vn(s, d, 7.0, 1) - 0.5)
    grain = 0.6 * vn(s / 2.2, d, 2.2, 5) + 0.4 * vn(s / 1.6, d, 1.2, 6) - 0.5
    w = np.interp(u, *zip(*P['half']))
    v = 0.40 * np.exp(-((np.abs(e) / w) ** 2.2))
    for a, b, rs, rd, up in CLOUDS[art]:
        v = v + up * np.exp(-(((u - a) * s.max() / rs) ** 2 + ((e - b) / rd) ** 2))
    v = v * (1 + 0.8 * grain)
    for path, up in LANES[art]:
        at = np.interp(u, [q[0] for q in path], [q[1] for q in path]) + 1.8 * (vn(s, 0 * s, 4.0, 8) - 0.5)
        wide = np.interp(u, [q[0] for q in path], [q[2] for q in path]) * (1 + 0.9 * grain)
        v = v - up * np.exp(-(np.abs(d - at) / np.maximum(0.2, wide)) ** 2.4) * (wide > 0.2)
    return np.clip(v, 0, 1)


def planes(g, levels=14):
    """The field cut into flat planes; a pixel that stands alone takes the middle value of its neighbours."""
    q = np.round(g * levels)
    p = np.pad(q, 1, mode='edge')
    near = np.stack([p[1 + a:N + 1 + a, 1 + b:N + 1 + b] for a in (-1, 0, 1) for b in (-1, 0, 1)])
    return np.where((near == q).sum(0) < 3, np.median(near, 0), q) / levels


QUIET = (16.0, 3.0, 46.0, 25.0)          # on the face: the even patch of night behind the clock and the date


def galaxy(art, x, y):
    g = light_at(art, x, y)
    if not art:
        x0, y0, x1, y1 = QUIET
        off = np.hypot(np.maximum(0, np.maximum(x0 - x, x - x1)), np.maximum(0, y - y1))
        g = g * ease((off - 0.4 + 1.6 * (vn(x, y, 3.0, 17) - 0.5)) / 3.0) * (off > 0)
    return planes(g)


# single stars by hand: (column, row, step of the galaxy ramp); unlike gaps and brightness, no line, no known figure
STARS = {
    True: [(3, 3, 8.5), (8, 11, 6), (5, 20, 7.5), (12, 24, 5.5), (10, 5, 5), (1, 14, 5), (34, 3, 9), (41, 8, 6), (38, 14, 7), (47, 4, 7.5), (52, 11, 9.5), (45, 19, 5.5), (58, 2, 5.5), (61, 9, 7), (56, 17, 6), (50, 23, 5), (62, 20, 5),
           (36, 6, 5), (17, 19, 5.5), (24, 22, 6)],
    False: [(14, 2, 7), (27, 1, 5.5), (40, 2, 7), (50, 5, 9.5), (58, 2, 8), (61, 11, 8.5), (53, 14, 5.5), (49, 21, 7), (57, 20, 5), (34, 29, 6), (43, 27, 8), (39, 33, 5), (3, 29, 7.5), (8, 35, 5.5), (1, 22, 5.5), (31, 33, 5.5), (29, 27, 5)],
}
# those that swell and fade once a loop, one after another: index in STARS -> pose at which it is brightest
SLOW = {True: {0: 8, 10: 18, 13: 26}, False: {4: 8, 5: 18, 12: 26}}


def star(art, i, p):
    """The step of star i at pose p."""
    v = STARS[art][i][2]
    return v + (1.5 * math.cos(2 * math.pi * (p - SLOW[art][i]) / BEATS) - 1.5 if i in SLOW[art] else 0)


def sky(T, art, p):
    P = PLAN[art]
    s = np.interp(YY, *zip(*P['sky']))
    g = galaxy(art, XX, YY)
    up = YY < P['top']
    T.put(up, 'me_loon_sky', whole(s + np.clip(g, 0, 0.28) / 0.28 * np.clip(6.0 - s, 0, 2.2), 4))
    T.put(up & (g > 0.28), 'me_loon_galaxy', whole(np.clip(1.0 + 11.5 * (g - 0.28), 0, 9.5), 2))
    for i, (x, y, _) in enumerate(STARS[art]):
        T.dot(x, y, 'me_gull' if i % 3 == 1 else 'me_loon_galaxy', whole(star(art, i, p), 2))


# ---- rings

HOME = {True: (14, 53), False: (5, 57)}          # the near loon: its first column and the row it floats on
AWAY = {True: (40, 40), False: (36, 48)}
RINGS = {art: [(HOME[art][0] + 8, HOME[art][1], born, 10.0, 2.9, 0.27, 5.0, 11) for born in (30, 2)] + [(AWAY[art][0] + 3, AWAY[art][1], born, 4.0, 1.5, 0.22, 4.4, 8) for born in (13, 17)] for art in (True, False)}

def ring_waves(art, p):
    """What the rings do to the water: (steps of light added, columns the mirrored sky is slipped by)."""
    up, slip = np.zeros((N, N)), np.zeros((N, N))
    for x, y, born, start, grow, flat, strong, life in RINGS[art]:
        t = (p - born) % BEATS
        if t > life:
            continue
        a = start + grow * t
        fade = strong * min(1, (t + 1.5) / 2.5) * (1 - t / (life + 1.0))
        for q in range(-int(a), int(a) + 1):
            if abs(q) > 0.9 * a:
                continue
            for side in (-1, 1):
                r, c = int(math.floor(y + side * flat * a * math.sqrt(1 - (q / a) ** 2) + 0.5)), x + q
                if not (0 <= c < N and PLAN[art]['top'] + 1 <= r < N):
                    continue
                soft = 0.7 if vn(q / 5.0 + 9 * side, born, 1.0, 4) < 0.36 else 1.0
                up[r, c] = max(up[r, c], fade * soft * (1.0 if side > 0 else 0.85))
                if r + 1 < N:
                    up[r + 1, c] = min(up[r + 1, c], -0.45 * fade) if up[r + 1, c] <= 0 else up[r + 1, c]
                    slip[r + 1, c] = 1 if fade > 0.8 else 0
                slip[r, c] = -1 if fade > 0.8 else 0
    return whole(up, 2), slip


# ---- the water

BILL = {art: (x + (17.5 if art else 15.5), y - 8.0) for art, (x, y) in HOME.items()}


def lake(T, art, shore, slip, p):
    """Still water: the sky turned over on the lake's own darker ramps, slipped a pixel here and there in pairs of rows, and the dark shore above it turned over too."""
    P = PLAN[art]
    top = P['top']
    d = YY - top
    pair = np.floor(d / 2)
    sway = np.round(1.3 * np.sin(pair * 2.3) * np.clip(d / 9.0, 0, 1))
    x, y = XX + sway + slip, top - 1 - d
    s = np.interp(y, *zip(*P['sky']))
    g = galaxy(art, x, y)
    on = YY >= top
    T.put(on, 'me_loon_water', whole(np.clip(s - 0.5 + np.clip(g, 0, 0.28) / 0.28 * np.clip(6.0 - s, 0, 2.2), 1.7, 10), 4))
    bx, by = BILL[art]                                                        # plain dark water behind the pale bill
    g = g * ease((np.hypot((x - bx) / 4.6, (YY - by) / 3.6) - 0.75) / 1.1 + 0.15)
    torn = vn(x / 5.0, YY, 1.0, 31) < 0.06 + 0.010 * d
    T.put(on & (g > 0.28) & ~torn, 'me_loon_glass', whole(np.clip(1.8 + 13.0 * (g - 0.28), 0, 9), 2))
    for i, (a, b, v) in enumerate(STARS[art]):                                # the brighter stars, each under its own
        if v >= 5.5 and 2 * top - 1 - b < N:
            T.dot(a, 2 * top - 1 - b, 'me_loon_glass', whole(star(art, i, p) - 1.0, 2))
    for yy in range(top, min(N, top + 17)):
        k = yy - top
        for xx in range(N):
            c = int(np.clip(xx + sway[yy, 0] * (k > 1), 0, N - 1))
            if top - 1 - k >= 0 and shore[top - 1 - k, c] and not (k > 2 and vn(xx / 4.0, yy * 1.0, 1.0, 33) < 0.05 * k - 0.1):
                T.dot(xx, yy, 'me_loon_water', 0.9 + 0.1 * k)


# ---- the shore and the camp

# spruces by hand: (column, height, half width, rows its foot stands above the water); low: (column, height) of the far wooded shore; ground: (column, height) of the near point
SHORE = {
    True: dict(far=[(0, 4.4), (5, 5.2), (10, 3.6), (16, 2.6), (24, 1.8), (32, 1.6), (40, 2.2), (46, 2.6), (63, 3)],
               trees=[(1, 10, 3, 2), (6, 7, 2, 2), (10, 5, 2, 1), (42, 5, 2, 0), (45, 9, 2, 1), (48, 7, 2, 2), (62, 15, 4, 1), (58, 10, 2, 2)],
               ground=[(37, 0), (40, 1), (46, 2), (50, 3), (63, 3)], camp=(49, 29)),
    False: dict(far=[(0, 3.6), (6, 4.4), (12, 2.8), (20, 1.8), (30, 1.4), (40, 2), (63, 3)],
                trees=[(1, 7, 2, 1), (5, 5, 2, 1), (43, 4, 2, 0), (46, 8, 2, 1), (48, 6, 2, 2), (62, 14, 4, 1), (58, 9, 2, 2)],
                ground=[(40, 0), (43, 1), (47, 2), (51, 3), (63, 3)], camp=(49, 37)),
}
# the camp: h chimney, R roof edge in starlight, r roof, W log, w the line between logs, y wall by the window, L lit window, l its lower panes, k eaves
CAMP = ['...hH........',
        '...hH........',
        '..RhHRRRRRR..',
        '.RrrrrrrrrrR.',
        'RrrrrrrrrrrrR',
        '.kkkkkkkkkkk.',
        '.WyLLyWWWWWW.',
        '.wyLLywwwwww.',
        '.WWWWWWWWWWW.',
        '.wwwwwwwwwww.']
CAMP_INKS = dict(h=('me_granite', 3.4), H=('me_granite', 1.4), R=('me_shingle', 4.6), r=('me_shingle', 1.2), k=('me_spruce', 0.2), W=('me_wood', 3.0), w=('me_wood', 1.6), y=('me_wood', 4.8), L=('me_lamp', 8.4))


def tree(T, x, foot, tall, half, light=0.0):
    """A far spruce against the night: narrow, its two sides out of step, starlight on the left."""
    for j in range(tall):
        for side in (-1, 1):
            part = (j + (side > 0) + x) % 3
            reach = 0 if j < 2 else int(round(half * (j / (tall - 1)) ** 0.8 * (0.55, 0.85, 1.1)[part]))
            for q in range(reach + 1):
                T.dot(x + side * q, foot - tall + 1 + j, 'me_spruce', 1.0 + light + (1.4 if side < 0 and q == reach and part else 0))


def shore(T, art):
    S, top = SHORE[art], PLAN[art]['top']
    far = np.interp(XX, *zip(*S['far'])) + 1.1 * (vn(XX, 0 * XX, 1.7, 41) - 0.5)
    T.put((YY < top) & (top - YY <= np.round(far)), 'me_spruce', 1.0)
    for x, tall, half, rise in S['trees']:
        tree(T, x, top - 1 - rise, tall, half)
    ground = np.round(np.interp(XX, *zip(*S['ground'])))
    T.put((YY < top) & (top - YY <= ground) & (ground > 0), 'me_spruce', 1.6)
    x, foot = S['camp']
    T.sprite(CAMP, x, foot - 1, CAMP_INKS)
    for q, s in ((1, 2.6), (2, 3.8), (3, 4.6), (4, 4.4), (5, 3.6), (6, 2.6)):          # its light on the ground
        T.dot(x + q, foot, 'me_lily', s)


# the window's broken light on the water: (rows below the shore, first column from the window's left edge, length, step)
GOLD = [(0, 0, 3, 7.4), (1, -1, 4, 6.4), (3, 1, 3, 7.0), (4, -1, 2, 5.0), (5, 0, 4, 6.4), (7, 0, 2, 6.4), (8, 2, 3, 5.0), (10, -1, 3, 5.6), (12, 1, 3, 5.0), (15, 0, 2, 4.4), (17, 1, 2, 4.0)]


def gold(T, art, p):
    x, top = SHORE[art]['camp'][0] + 2, PLAN[art]['top']
    for i, (y, a, long, s) in enumerate(GOLD):
        v = s + 0.6 * math.sin(2 * math.pi * (p / BEATS + 0.31 * i))
        for q in range(long):
            T.dot(x + a + q, top + y, 'me_lamp', whole(v, 2))


# ---- the near rocks and the canoe

# ledge: the crest of the granite, (column, rows above the panel's foot). keel and rail: the upturned canoe's top and its gunwale, (column, rows above the foot); it runs off the right edge, its bow on the stone
NEAR = {True: dict(ledge=[(34, 0), (36, 1), (40, 1.4), (41, 2.6), (47, 3), (48, 4.4), (56, 5), (57, 6), (63, 6)], keel=[(40, 4), (41, 6), (44, 8.2), (49, 10.2), (56, 11.8), (66, 13)], rail=[(40, 3.6), (45, 4.8), (52, 6.4), (60, 7.4), (66, 8)], cracks=[(47, 3, 2, -1), (59, 6, 5, -1)]),
        False: dict(ledge=[(39, 0), (41, 1), (44, 1.4), (45, 2.4), (53, 3), (54, 4), (63, 4)], keel=[(44, 3), (45, 4.8), (48, 6.6), (53, 8.2), (59, 9.2), (66, 10)], rail=[(44, 2.6), (49, 3.8), (55, 4.9), (61, 5.6), (66, 6)], cracks=[(51, 3, 3, 1), (60, 4, 4, -1)])}


def near(T, art):
    """The near shore: a granite ledge with the bow of a green canoe turned over on it."""
    P, h = NEAR[art], N - YY
    crest = np.round(np.interp(XX, *zip(*P['ledge']), left=-1))
    on = h <= crest
    step = 1.6 + 1.0 * (vn(XX - 0.8 * YY, YY, 4.0, 51) > 0.55) - 0.9 * (vn(XX + 0.5 * YY, YY * 0.6, 3.0, 52) < 0.28)
    T.put(on, 'me_granite', whole(np.where(h == crest, 3.6, step), 2))
    for x, y, long, way in P['cracks']:                                       # joints in the stone: 1 px, slanting, ending free
        for k in range(long):
            T.dot(x + way * (k // 2), N - y + k, 'me_ledge', 1.6)
    keel, rail = np.round(np.interp(XX, *zip(*P['keel']), left=-1)), np.round(np.interp(XX, *zip(*P['rail']), left=99))
    T.put((h > crest) & (h < rail) & (keel > 0), 'me_spruce', 0.2)
    hull = (h >= rail) & (h <= keel)
    T.put(hull, 'me_teal', whole(np.interp(h - rail, [0, 1, 4, 6], [0.8, 1.6, 2.8, 3.6]), 2))
    T.put(hull & (h == keel), 'me_teal', 4.6)
    T.put(hull & (h == rail), 'me_wood', 4.4)


# ---- the loons

# facing right. k black head and neck, m starlight on it, e eye, G bill, g its shaded edge, w white, v white in shade, d back, c checks, s smaller, duller checks toward the tail and the flank, r starlight along the back.
# The back is one long curve: highest just behind the neck, down to a short tail at the water; the last row is the broken waterline
BODY = ['..rsdcdcdcdkkkkw',
        '.rddddsdcddkkkkww',
        'rddddddddddddkkww',
        '.dd.vdvv.vvdvvw']
LOON = {'rest': ['..........mmkk',
                 '.........mkkkkk',
                 '.........kkkekkGGGG',
                 '.........kkkkkkgg',
                 '.....rrrrkwkwk',
                 '...rrdcdcdwkwkk'] + BODY,
        'lift': ['...........mmkk',
                 '..........mkkkkk.GG',
                 '..........kkkekkGG',
                 '..........kkkkkkg',
                 '..........kkkk',
                 '.....rrrrkwkwk',
                 '...rrdcdcdwkwkk'] + BODY,
        'call': ['............mmkk',
                 '...........mkkkkk.GG',
                 '...........kkkekkGG',
                 '...........kkkkkkgg',
                 '...........kkkk',
                 '..........wkwk',
                 '.....rrrrkwkwk',
                 '...rrdcdcdkkkkk'] + BODY}
LOON_INKS = dict(k=('me_gull', 0.4), m=('me_gull', 4.2), e=('me_red', 5.5), G=('me_gull', 7.6), g=('me_gull', 5.0), w=('me_gull', 9.6), v=('me_gull', 6.2), d=('me_gull', 1.0), c=('me_gull', 8.0), s=('me_gull', 5.6), r=('me_gull', 4.8))
# the second bird, far off, facing left
FAR = {'rest': ['.mk.....', 'gkk.....', '.kkrrr..', '.kkddddr', '.wkddddd', '.ww.ddd.'], 'call': ['gmk.....', '.kk.....', '.kkrrr..', '.kkddddr', '.wkddddd', '.ww.ddd.']}


def pose_of(p):
    """The near loon's pose at pose p of the loop."""
    if p in (4, 28):
        return 'lift'
    if p <= 3 or p >= 29:
        return 'call'
    return 'rest'



def loons(T, art, p):
    x, foot = HOME[art]
    for a, b, long, v in ((1, 1, 4, 0.9), (6, 1, 5, 0.9), (3, 2, 7, 0.9), (10, 1, 3, 5.4), (11, 2, 3, 4.0), (4, 3, 8, 1.2), (9, 5, 4, 1.4), (10, 7, 3, 1.4)):
        for q in range(long):
            T.dot(x + a + q, foot + b, 'me_loon_water', v)
    T.sprite(LOON[pose_of(p)] if art else [r[:4] + r[6:] for r in LOON[pose_of(p)]], x, foot, LOON_INKS)
    x, foot = AWAY[art]
    T.sprite(FAR['call' if 12 <= p <= 18 else 'rest'], x, foot, LOON_INKS)
    for q in (1, 2, 4):
        T.dot(x + q, foot + 1, 'me_loon_water', 0.9)


# ---- the picture

def scene(art, p=0):
    T, S = Tones(), Tones()
    shore(S, art)
    land = S.step >= 0
    up, slip = ring_waves(art, p)
    sky(T, art, p)
    lake(T, art, land, slip, p)
    gold(T, art, p)
    T.step = np.where((T.name >= 0) & (YY >= PLAN[art]['top']), np.clip(T.step + up, 0.4, 9.5), T.step)
    T.step[land] = S.step[land]
    for i, n in enumerate(S.names):
        T.name[land & (S.name == i)] = T.index(n)
    loons(T, art, p)
    near(T, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lake')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('me_loon_sky', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
