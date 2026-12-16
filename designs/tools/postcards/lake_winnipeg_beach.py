"""lake-winnipeg-beach: white pelicans glide low over the waves of Lake Winnipeg at sunset, for the Manitoba series on a 64x64 LED panel.

The picture. A lake as wide as a sea under a long yellow sunset, the sun low on the left and partly set, its broken gold path lying across the water. Three long, low, clean rollers come in to a wide beach, each with a lit
green-gold front, a dark blue hollow and a thin broken crest of cream, and the last one slides up the sand as a thin sheet that holds the colours of the sky. Three white pelicans on long black-edged wings, with
orange bills, glide in a loose line over the trough behind the second wave. Two people on paddle boards, one in a coral top and one in teal, cross the calm water beyond, lit down the side toward the sun. On the rose and gold sand lie a driftwood log and beach grass, and a weathered boardwalk with no rail
curves in from the lower right corner.

The story, once a loop (48 frames at 200 ms). The pelicans fly on and out at the left, the waves have the lake to themselves for a moment, and the line comes in again from the right to its first place. Each
roller travels to the place of the one before it, so the waves close exactly; the sheet drains down the sand and the next one runs up. The paddlers take a few strokes toward the sun and drift back, and the light in the wave
fronts warms and eases.

The face. The horizon is thirteen rows lower, under plain evening sky, and the sun stands in the left side column. Nothing at x 10-54 above row 28 changes.

Helpers to reuse: PLACES with roller (a long wave drawn from its place between the horizon and the sand), sheet (a thin sheet of water running up sand and back), PELICAN (a white pelican gliding, in three sizes), PADDLER (a
person standing on a board), walk (a boardwalk along a hand-laid line)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lake-winnipeg-beach'
FRAMES, SPEED = 48, 200
META = {"title": "Lake Winnipeg", "category": "nature",
        "description": "White pelicans glide low over the waves at a wide sandy beach on Lake Winnipeg as the sun sets, while two people on paddle boards cross the gold water and a weathered boardwalk curves down to the sand. "
                       "#manitoba #beach #pixelart"}
TEXT = ('#101E5A', '#5C0E34')          # the series' dark pair, for pale skies: a clock in storm blue and a date in deep berry
TEXT_MIN_LUMA = 0.315

# The series' ramps, as set by its opener: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # long evening sky: blue (0-1), periwinkle (2-3), lilac (4-5), peach rose (6), gold (7-8), pale yellow (9-10)
    'mb_evening': pk.make_ramp(['#3C66C4', '#7C98DE', '#BCB8E0', '#F6C4B8', '#FFD884', '#FFEE9C']),
    # big lake in low sun: deep blue (0-1), blue (2-3), periwinkle (4-5), rose (6-7), peach (8), gold (9-10)
    'mb_lake': pk.make_ramp(['#24468E', '#4672C0', '#8694D8', '#D8A2C6', '#FFC09A', '#FFE8A4']),
    # river water: deep teal blue (0-2), teal (3-4), green blue (5-6), pale jade (7-8), cream shine (9-10)
    'mb_river': pk.make_ramp(['#103458', '#185C7C', '#328A9C', '#6CB8B8', '#B4DECC', '#FCF6D6']),
    # beach sand: violet shade (0-2), rose (3-4), tan rose (5), gold sand (6-7), pale (8-10)
    'mb_sand': pk.make_ramp(['#664C86', '#A67292', '#DE9E88', '#FACC92', '#FFE6B2', '#FFF8DE']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'mb_wood': pk.make_ramp(['#281A48', '#58345A', '#945E50', '#CC925C', '#F2C686', '#FFEEC6']),
    # lamps, lit windows, and whatever stands in lamplight: night blue (0-1), plum (2), brick rose (3-4), orange (5-6), amber (7), yellow (8), cream (9-10)
    'mb_lamp': pk.make_ramp(['#1A2060', '#5A2E6C', '#C05054', '#FF9030', '#FFD05C', '#FFF6CC']),
    # foam, spray and mist: blue shade (0-2), pale blue (3-4), silver (5-6), pearl (7-8), warm white (9-10)
    'mb_mist': pk.make_ramp(['#5070BC', '#80A0DC', '#AEC8EE', '#D6E0F4', '#F6ECEC', '#FFFCF0']),
    # bison, dark fur, dark hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-10)
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mb_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'mb_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # a wave with the low sun behind it: navy (0-1), deep blue (2-3), sea green (4-5), green gold (6-7), gold (8), cream (9-10)
    'mb_winnipeg_wave': pk.make_ramp(['#1A2E74', '#24559A', '#2E8C94', '#8CC474', '#FFD860', '#FFF6C8']),
    # wet sand and the thin sheet on it, the sunset turned over: violet (0-2), mauve rose (3-4), rose (5-6), peach (7-8), gold (9-10)
    'mb_winnipeg_wet': pk.make_ramp(['#4E4690', '#7C62A6', '#B67EAC', '#EC9C98', '#FFC084', '#FFE69C']),
    # weathered planks at sunset: plum (0-1), violet (2-3), violet grey (4-5), silver (6-7), pale (8-10)
    'mb_winnipeg_plank': pk.make_ramp(['#38285C', '#645080', '#8E7C9C', '#BCA8B6', '#E6D0C0', '#FFF0D6']),
    # beach grass at sunset: plum blue (0-1), blue green (2-3), dull green (4-5), gold green (6-7), straw gold (8-10)
    'mb_winnipeg_grass': pk.make_ramp(['#2C2C60', '#2C5462', '#4C8258', '#94A850', '#ECCC68', '#FFF0B0']),
    # feathers in low sun: deep blue (0-1), blue (2-3), pale lilac (4-5), rose cream (6-7), white (8-10)
    'mb_winnipeg_feather': pk.make_ramp(['#3C5098', '#6E86C8', '#AAB6E2', '#E8D8E6', '#FFF4E0', '#FFFFF8']),
})
FINE = ('mb_evening', 'mb_lake')          # ramps laid in quarter steps; the others in half steps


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


# ---- sky and water

def sky(T, stops, sun, top):
    """The evening sky to the horizon `top` in quarter steps, warmer round the low sun at (column, row, radius)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r = sun
    s = s + 1.5 * np.exp(-((XX - x) / 17) ** 2 - ((YY - y) / 7.5) ** 2)
    T.put(YY < top, 'mb_evening', whole(np.clip(s, 0, 10), 4))


def streaks(T, marks):
    """Thin level clouds lit from below: marks of (first column, last column, row, ramp, step), laid by hand."""
    for a, b, y, ramp, step in marks:
        for x in range(a, b + 1):
            T.dot(x, y, ramp, step)


def disc(T, sun, top):
    """The low sun, cut by the horizon: orange with a gold heart."""
    x, y, r = sun
    d = np.hypot(XX - x, YY - y)
    T.put((d < r) & (YY < top), 'mb_lamp', whole(6.4 - 0.16 * (YY - y + r), 2))


def lake(T, P):
    """The water from the horizon to the sand: gold and rose far off, blue toward us, with long level ripples of unlike length and gap. Returns its steps."""
    top, sx = P['top'], P['sun'][0]
    s = np.interp(YY - top, *zip(*P['water']))
    near_sun = np.exp(-((XX - sx) / (9 + 0.6 * np.maximum(YY - top, 0))) ** 2)
    s = s + 1.4 * near_sun * np.clip(1.2 - (YY - top) / 16, 0, 1)
    rip = vn(XX / 9.0 + 0.6 * (YY % 5), YY * 1.0, 1.0, 11)
    s = s + np.where(rip > 0.74, 0.9, np.where(rip < 0.2, -0.6, 0)) * (YY > top)
    T.put(YY >= top, 'mb_lake', whole(np.clip(s, 0, 9.5), 2))
    for y, marks in P['path']:
        for a, n, step in marks:
            for x in range(a, a + n):
                T.dot(x, y, 'mb_lake' if step < 9 else 'mb_lamp', step if step < 9 else step - 1.2)


# ---- the rollers

def at(table, s):
    """A row of a table by place, smoothly between its rows: table of (place, value, value, ...)."""
    keys = [r[0] for r in table]
    return [float(curve(list(zip(keys, [r[i] for r in table])), np.array(s))) for i in range(1, len(table[0]))]


def roller(T, P, s, glow=0.0):
    """One long low wave at the place s, 0 (just rising, far out) to 4 (spent on the sand). P['places'] gives for each place its crest row at the middle, height, the column of its middle, half its length, how far its crest
    falls from left to right, and how much of it is foam; the next wave is always at s + 1, so a loop that moves each by one closes."""
    row, high, mid, half, fall, foam = at(P['places'], s)
    u = (XX - mid) / half
    h = high * np.clip(1.3 * (1 - np.abs(u) ** 2.4), 0, 1) * (0.84 + 0.32 * vn(XX, 0 * XX, 12.0, 21))
    crest = row + fall * (XX - 32) / 32 + 1.4 * (vn(XX, 0 * XX, 17.0, 31) - 0.5) + 1.6 * u ** 2
    d = YY - crest
    warm = whole(1.6 * np.exp(-((XX + 2.6 * d - P['sun'][0] - 4) / 17) ** 2), 2)
    f = d / np.maximum(h, 0.8)
    big = h > 0.8
    if big[0].sum() < 9:                                        # no loose scrap of a wave
        return
    T.put(big & (d >= -2.2) & (d < -0.5) & (h > 1.8), 'mb_lake', whole(1.8 + 0.8 * warm, 2))                       # its back, turned from the light
    tone = np.interp(f, [-0.2, 0.18, 0.42, 0.66, 0.9, 1.1], [6.8, 5.8, 4.4, 2.8, 1.2, 0.4])
    T.put(big & (d >= -0.5) & (d < h + 0.5), 'mb_winnipeg_wave', whole(tone + (warm + glow) * np.clip(1.3 - 1.5 * f, 0, 1), 2))
    T.put(big & (d >= h + 0.5) & (d < h + 1.5) & (h > 2) & (s < 2.9) & (vn(XX, 0 * XX, 6.0, 44) > 0.4), 'mb_lake', whole(2.4 + warm, 2))
    if foam > 0.04:                                             # the crest: broken cream, then a few tongues of foam down the front as the wave spends itself
        g = vn(XX - 3.0 * s, 0 * XX, 6.5, 41) + 0.25 * (vn(XX - 3.0 * s, 0 * XX, 2.2, 42) - 0.5)
        cap = big & (g < 0.22 + 0.78 * foam)
        deep = (h + 0.4) * np.clip(foam * 1.5 - 0.8 + 1.1 * (vn(XX - 3.0 * s, 0 * XX, 4.2, 43) - 0.5), 0, 1)
        T.put(cap & (d >= -0.5) & (d < 0.5 + deep), 'mb_mist', whole(np.where(d < 0.5, 8.6, 8.0 - 2.4 * (d > deep - 0.5)), 1))


def sheet(T, P, p):
    """The beach: dry sand, damp sand and the thin sheet of water that runs up it and drains once a loop. Returns the sheet's front edge by column."""
    x = XX[0]
    line = curve(P['shore'], x)
    reach = P['reach']
    run = np.interp(p % BEATS, *zip(*RUN))
    edge = np.round(line + reach * run + 1.0 * (vn(x, 0 * x, 8.0, 51) - 0.5) + 1.3 * run * (vn(x, 0 * x, 13.0, 52) - 0.5))
    high = np.round(line + reach + 1.4 + 1.0 * (vn(x, 0 * x, 9.0, 53) - 0.5))
    sand = YY >= line - 1
    slope = (YY - line) / 16.0
    dry = 5.6 - 2.4 * slope + 1.7 * (vn(XX + 1.6 * YY, YY * 2.4, 7.0, 54) - 0.5)
    T.put(sand, 'mb_sand', whole(dry, 2))
    for a, b, y, step in P['dips']:
        for i in range(a, b + 1):
            T.dot(i, y, 'mb_sand', step)
    wet = sand & (YY <= high)
    sx = P['sun'][0]
    shine = 2.6 * np.exp(-((XX - sx - 2) / 13) ** 2)
    T.put(wet, 'mb_winnipeg_wet', whole(3.4 + shine * 0.8 + 0.8 * (vn(XX / 6, YY, 1.0, 55) > 0.6), 2))
    film = sand & (YY <= edge)
    d = edge - YY
    T.put(film, 'mb_winnipeg_wet', whole(np.clip(6.4 - 0.35 * d + shine + 1.0 * (vn(XX / 7, YY, 1.0, 56) > 0.62), 2.5, 9.6), 2))
    T.put(film & (d == 0), 'mb_mist', 6.4 + 1.6 * (vn(XX, 0 * XX, 4.0, 57) > 0.45))
    T.put((YY == edge + 1) & sand & (run > 0.1), 'mb_winnipeg_wet', 2.6)
    return edge


# ---- things on the beach

def walk(T, path):
    """A weathered boardwalk with no rail, going away from us: path of (row, column of its middle, half its width), far to near. Planks lie across it, each one tone, with a dark joint between; they are 1 row deep far off and 2
    near us, and tip a little into the bend. A dark edge on the left shows that it stands clear of the sand."""
    y = np.clip(YY, path[0][0], 70)
    mid, half = (np.interp(y, [q[0] for q in path], [q[i] for q in path]) for i in (1, 2))
    on = (YY >= path[0][0]) & (np.abs(XX - mid) <= half)
    side = (YY >= path[0][0] + 1) & (XX < mid - half) & (XX >= mid - half - np.where(half > 4.4, 2, 1))
    T.put(side, 'mb_wood', 1.0)
    u = YY + 0.16 * (XX - mid) - path[0][0]
    far = u < 5.5
    n = np.where(far, np.floor(u / 2), 10 + np.floor((u - 5.5) / 3))
    joint = np.where(far, u - 2 * np.floor(u / 2) >= 1.0, (u - 5.5) - 3 * np.floor((u - 5.5) / 3) >= 2.0)
    T.put(on, 'mb_winnipeg_plank', whole(7.2 + 1.6 * (_hash(n, 0 * n, 5) - 0.5) - 2.2 * joint, 2))


LOG = ['.l.......................', '.llll....................', 'llmmlllll................', '.kkmmmmmlllllll..........', 'lkkkkmmmmmmmmmmlllllll...', '.k.k..kkkkkmmmmmmmmmmllh.', '............kkkkkkmmmmkh.', '...................kkkk..']
LOG_INK = dict(l=('mb_wood', 8.4), m=('mb_wood', 4.6), k=('mb_wood', 1.4), h=('mb_wood', 7.0))


# beach grass by hand, leaning toward the water: t gold tip, g blade, d shaded foot
GRASS = {'tall': ['..t.......', '..t...t...', 't..g..g..t', '.g.g.gg..g', '.gg.ggg.gg', '..ggdggdg.', '...gdgddg.', '...dddddd.', '....ddd...'], 'low': ['.t...t..', '..g..g.t', 't.gg.ggg', '.gdgggd.', '..dddd..']}
GRASS_INK = dict(t=('mb_winnipeg_grass', 8.0), g=('mb_winnipeg_grass', 5.0), d=('mb_winnipeg_grass', 2.0))


# ---- pelicans and paddlers

# white pelicans gliding toward the left, seen a little from above, the wings held out on one long shallow slant about twice as long as the body: w white, c the far wing in shade, s the seam under the body, k black rear edge and
# wing ends, o bill, O pouch
PELICAN = {
    'near': {'glide': ['...............kkk', '...........ccccckk', '.....ww..ccckk....', '.....wwwccck......', 'ooooowwwwwwwwwcc..', '..OO..swwwwss.....', '.....wwwwk........', '...wwwwkk.........', '.wwwkkk...........', 'kkkk..............'],
             'flat': ['............cckkkk', '.....ww..cccccck..', '.....wwwccck......', 'ooooowwwwwwwwwcc..', '..OO..swwwwss.....', '....wwwwwk........', '.wwwwwkkk.........', 'wwkkkk............'],
             'up': ['..............kk..', '.............ckk..', '............cck...', '.....ww...ccck....', '.....wwwccck......', 'ooooowwwwwwwwwcc..', '..OO..swwwwss.....', '.....wwwwk........', '...wwwkk..........', '..kkk.............'],
             'down': ['.....ww...........', '.....wwwcccc......', 'ooooowwwwwwcckkc..', '..OO..swwwwscckk..', '.....wwwwk...ckk..', '....wwwwk.....k...', '....wwkk..........', '....kk............']},
    'mid': {'glide': ['............kkk', '.........cccckk', '....ww.ccckk...', '....wwwcck.....', 'oooowwwwwwwcc..', '.OO..swwwss....', '....wwwwk......', '..wwwwkk.......', 'wwkkk..........'],
            'flat': ['..........ckkkk', '....ww.ccccck..', '....wwwcck.....', 'oooowwwwwwwcc..', '.OO..swwwss....', '...wwwwk.......', 'wwwwkkk........', 'kkk............'],
            'up': ['...........kk..', '..........ckk..', '.........cck...', '....ww..cck....', '....wwwcck.....', 'oooowwwwwwwcc..', '.OO..swwwss....', '....wwwk.......', '..wwkk.........', '..kk...........'],
            'down': ['....ww.........', '....wwwccc.....', 'oooowwwwwcckk..', '.OO..swwwsckk..', '....wwwk...kk..', '...wwwk........', '...kkk.........']},
    'far': {'glide': ['..........kk', '.......ccckk', '...ww.cck...', '...wwwck....', 'ooowwwwwwc..', '.O..swws....', '...wwwk.....', '.wwwkk......', 'wkk.........'],
            'flat': ['........ckkk', '...ww.ccck..', '...wwwck....', 'ooowwwwwwc..', '.O..swws....', '..wwwk......', 'wwwkk.......', 'kk..........'],
            'up': ['.........kk.', '........ckk.', '...ww..ck...', '...wwwck....', 'ooowwwwwwc..', '.O..swws....', '...wwk......', '..wkk.......'],
            'down': ['...ww.......', '...wwwcc....', 'ooowwwwcckk.', '.O..swwsckk.', '...wwk...k..', '..wwk.......', '..kk........']},
}
PELICAN_INK = dict(w=('mb_winnipeg_feather', 8.6), c=('mb_winnipeg_feather', 4.6), s=('mb_winnipeg_feather', 3.0), k=('mb_bison', 0.0), o=('mb_lamp', 5.4), O=('mb_warm', 3.8))
WINGBEAT = ['up', 'flat', 'down', 'flat']                  # one slow beat; the rest is gliding

# people standing on paddle boards, facing the sun at the left: f face, h hair, n neck, r rim of sunlight, t top, d the top's shade, l legs, p paddle, e its blade, b board
PADDLER = {'reach': ['....fh.....', '....fh..p..', '.....n.p...', '...rttp....', '...rtp.....', '....pd.....', '...pld.....', '..plll.....', '.p.r.l.....', 'e..r.l.....', 'ebbbbbbbbbb'],
           'pull': ['.....fh....', '.....fh....', '...p..n....', '...ptttd...', '...p.rtd...', '..p..rd....', '..p..rl....', '..p..ll....', '.e..r.l....', '.e..r.l....', '.bbbbbbbbbb']}
PADDLER_SMALL = {'reach': ['...fh....', '...fh..p.', '....n.p..', '..rttp...', '..rtp....', '...pd....', '..pll....', '.er.l....', 'ebbbbbbbb'],
                 'pull': ['....fh...', '....fh...', '..p..n...', '..pttd...', '..p.rd...', '.p..rl...', '.p..ll...', '.e.r.l...', '.bbbbbbbb']}
PADDLER_INK = [dict(f=('mb_skin', 4.2), h=('mb_bison', 0.4), n=('mb_skin', 3.4), r=('mb_lamp', 7.2), t=('mb_warm', 4.2), d=('mb_warm', 2.2), l=('mb_bison', 0.6), p=('mb_wood', 2.6), e=('mb_wood', 1.0), b=('mb_wood', 7.2)),
               dict(f=('mb_skin', 5.0), h=('mb_bison', 1.6), n=('mb_skin', 4.2), r=('mb_lamp', 7.2), t=('mb_river', 3.6), d=('mb_river', 1.6), l=('mb_bison', 0.6), p=('mb_wood', 2.6), e=('mb_wood', 1.0), b=('mb_wood', 7.2))]
# the paddlers by step, 16 a loop: how many columns they have gone toward the sun, and the drawing; a few strokes out and a slow drift back. The second is three steps ahead, so the two never move at once
STROKES = [(0, 'reach')] * 2 + [(1, 'pull')] * 2 + [(2, 'reach')] * 2 + [(3, 'pull')] * 2 + [(4, 'reach')] * 2 + [(3, 'reach')] * 2 + [(2, 'reach')] * 2 + [(1, 'reach')] * 2
RUN = [(0, 1.0), (4, 0.94), (9, 0.6), (14, 0.2), (18, 0.0), (21, 0.1), (25, 0.5), (29, 0.9), (32, 1.0)]          # how far up the sand the sheet lies, by pose

PLAN = {
    True: dict(
        top=17, sky=[(0, 0.25), (4, 1.25), (8, 3.5), (12, 6.0), (16, 8.0)], sun=(11.5, 14.6, 5.2),
        streaks=[(30, 50, 3, 'mb_evening', 3.75), (36, 60, 4, 'mb_evening', 5.5), (41, 49, 5, 'mb_evening', 6.5), (0, 8, 5, 'mb_evening', 5), (0, 14, 6, 'mb_evening', 6.5), (24, 39, 9, 'mb_evening', 7), (46, 63, 11, 'mb_evening', 7.5), (52, 63, 12, 'mb_evening', 8)],
        water=[(0, 7.2), (2, 6.2), (5, 4.6), (8, 2.8), (11, 1.2), (20, 0.8), (36, 1.0)],
        path=[(17, [(6, 12, 9.6)]), (18, [(8, 8, 9.6), (19, 3, 8.6)]), (19, [(5, 4, 9), (11, 7, 9.6)]), (20, [(9, 5, 9.6), (17, 5, 8.8)]), (21, [(6, 9, 9.4)]), (22, [(12, 7, 9.4)]), (23, [(7, 4, 9), (14, 6, 9.4)]), (24, [(10, 9, 9.2)]), (25, [(6, 5, 8.6), (15, 5, 9)]), (27, [(9, 8, 9)]), (29, [(13, 7, 8.6)]), (31, [(7, 6, 8.4)])],
        places=[(0, 23.5, 0.0, 34, 14, 0.5, 0.0), (1, 26, 1.9, 47, 19, 0.6, 0.0), (2, 37.0, 4.8, 22, 37, 1.4, 0.16), (3, 43.5, 4.6, 42, 46, 0.6, 0.45), (4, 48.5, 0.6, 32, 50, -1.0, 1.0)],
        shore=[(0, 48), (16, 47.6), (34, 46.4), (50, 45), (63, 44.4)], reach=4.8,
        dips=[(2, 9, 61, 4.6), (4, 14, 62, 4.2), (26, 36, 60, 5.2), (29, 35, 61, 4.6), (19, 25, 54, 5.6)],
        walk=[(51, 44, 2.6), (53, 43.4, 3.1), (55, 43.8, 3.7), (57, 45.4, 4.4), (59, 48, 5.1), (61, 51.5, 5.9), (64, 57.5, 7)], log=(7, 61),
        grass=[(54, 56, 'tall'), (58, 60, 'low')],
        order=(2, 0, 1), birds=[(1, 34, 'near', 12), (23, 34, 'mid', 3), (44, 36, 'far', 5)], sink=[(0, 0), (8, 0), (10, -5), (13, -1), (15, -1), (16, 0)],
        paddlers=[(21, 25, PADDLER), (37, 22, PADDLER_SMALL)]),
    False: dict(
        top=30, sky=[(0, 1.0), (3, 2.0), (16, 2.0), (23, 3.0), (26, 4.75), (29, 7.25)], sun=(5.0, 28.0, 4.6),
        streaks=[],
        water=[(0, 7.2), (2, 6.0), (4, 4.6), (7, 2.8), (10, 1.2), (20, 0.8), (34, 1.0)],
        path=[(30, [(1, 10, 9.6)]), (31, [(3, 7, 9.6), (13, 3, 8.6)]), (32, [(0, 4, 9), (6, 6, 9.6)]), (33, [(4, 5, 9.4), (11, 5, 8.8)]), (34, [(2, 8, 9.4)]), (35, [(7, 6, 9.2)]), (36, [(1, 5, 9)]), (38, [(5, 7, 9)]), (40, [(2, 6, 8.6)])],
        places=[(0, 35, 0.0, 34, 14, 0.5, 0.0), (1, 37.5, 1.7, 47, 18, 0.6, 0.0), (2, 45.8, 4.0, 22, 37, 1.2, 0.16), (3, 51, 3.8, 42, 46, 0.6, 0.45), (4, 54.6, 0.6, 32, 50, -1.0, 1.0)],
        shore=[(0, 53.4), (16, 53), (34, 52), (50, 52), (63, 52.4)], reach=4.0,
        dips=[(3, 11, 62, 4.6), (26, 34, 61, 5.0)],
        walk=[(56, 48, 2.5), (58, 48, 3.1), (60, 49.6, 3.8), (62, 52.4, 4.6), (64, 56, 5.4)], log=(3, 62),
        grass=[(55, 61, 'tall')],
        order=(1, 0, 2), birds=[(2, 45, 'near', 12), (23, 45, 'mid', 3), (44, 45, 'far', 5)], sink=[(0, 0), (8, 0), (10, -5), (16, 0)],
        paddlers=[(15, 36, PADDLER_SMALL), (29, 36, PADDLER_SMALL)]),
}


def pelicans(T, P, k):
    """The line of pelicans in frame k: one bird of the three moves in each frame (order: how many frames ahead each is), 8 columns at a time, over a lap of 128, so that the whole line is off the panel for a while. They come in high and sink with the wave they follow,
    so they stay over the trough behind it."""
    for n, (x0, foot, size, turn) in enumerate(P['birds']):
        step = (k + P['order'][n]) // 3
        x = (x0 - 8 * step + 18) % 128 - 18
        wide = len(PELICAN[size]['glide'][0])
        if not 6 - wide <= x <= N - 7:              # no scrap of a bird at the panel's edges
            continue
        q = (step - turn) % 16
        pose = WINGBEAT[q] if q < len(WINGBEAT) else 'flat' if (q // 4 + n) % 2 else 'glide'
        rows, y = PELICAN[size][pose], foot + int(round(np.interp(step % 16, *zip(*P['sink']))))
        ink = {(x + q, y - len(rows) + 1 + j) for j, row in enumerate(rows) for q, ch in enumerate(row) if ch != '.'}
        near = {(c + i, r + j) for c, r in ink for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1))}
        for c, r in {p for p in near - ink if p[1] > P['paddlers'][0][1]}:
            T.dot(c, r, 'mb_lake', 2.0)             # plain water round the bird, so no gold glint joins its wings
        T.sprite(rows, x, y, PELICAN_INK)


def scene(art, k=0):
    """Frame k. The far waves move on the first frame of each three, the second wave on the next and the near one with the sheet on the last, so that the panel never changes much at once."""
    P = PLAN[art]
    T = Tones()
    far, mid, near = (k // 3 / 16, (k + 1) // 3 / 16, (k + 2) // 3 / 16)
    sky(T, P['sky'], P['sun'], P['top'])
    streaks(T, P['streaks'])
    disc(T, P['sun'], P['top'])
    lake(T, P)
    sheet(T, P, near * BEATS)
    for i, u in enumerate((far, far, mid, near)):
        roller(T, P, i + u, 0.8 * math.sin(math.pi * u) ** 2)
    walk(T, P['walk'])
    x, y = P['log']
    for a, n, b in ((5, 8, -1), (9, 12, 0), (15, 11, 1)):                      # the log's long shadow
        for q in range(a, a + n):
            T.dot(x + q, y + b, 'mb_sand', 1.6)
    T.sprite(LOG, x, y, LOG_INK)
    for x, y, kind in P['grass']:
        T.sprite(GRASS[kind], x, y, GRASS_INK)
    uncross(T)
    for n, (x, y, rows) in enumerate(P['paddlers']):
        dx, pose = STROKES[((k + 1) // 3 + 3 * n) % 16]
        for q in range(2, len(rows[pose][-1]) - 1):
            T.dot(x - dx + q, y + 1, 'mb_lake', 2.4)
        T.sprite(rows[pose], x - dx, y, PADDLER_INK[n])
    pelicans(T, P, k)
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'shore')


if __name__ == '__main__':
    behind = frame_at(0, False)[4:25, 17:46] / 255                # the text's rows and columns and 2 px round them
    lin = np.where(behind <= 0.04045, behind / 12.92, ((behind + 0.055) / 1.055) ** 2.4)
    assert (lin @ np.array([0.2126, 0.7152, 0.0722])).min() >= TEXT_MIN_LUMA
    skies = {'evening': [(y, pk.shade('mb_evening', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
