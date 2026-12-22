"""aberystwyth-starlings: thousands of starlings fold and stretch as one soft shape over the pier at Aberystwyth at sunset, then pour in under its deck to roost; United Kingdom, on a 64x64 LED panel.

The picture. A January sunset over Cardigan Bay, looking about south-west from the beach north of the pier. The sun is half down; the sky goes from apricot at the horizon through rose to violet, and the calm
bay gives it back under a broken path of light. From the left runs the short dark pier: a low long pavilion with a rounded high roof over an aisle, then a narrow level deck on thin iron legs, a rail, two small lit
windows, a row of dim ones and one lamp at the end. Over the sea hangs the flock, a veil of violet brown, dense where it folds over itself, thin at its rim, with a few single birds. An adult in navy, one in plum
with a red hat and a child in teal watch from the wet sand.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The shape swings and folds and drifts out past the pier's end (poses 0-8), draws out into a narrowing ribbon and pours down
and in under the deck (8-18), a few late birds after it (19-20); a short quiet; then birds come in loosely from the land and gather (21-31) into frame 0. Pose 32 is pose 0 for every bird.

The flock is a density field: 4200 points on a sheet that bends in the plane (`Flock`), counted into the pixels, softened and laid as six tones of one plum brown over the sky. The dark bands are the sheet's own
folds. One bird in forty is drawn by itself, a tone or two darker, which gives the veil its grain.

The face. The clock and the date stand on violet sky (uk_sunset steps 1.0-3.1); the flock flies low, from row 28 down, and may rise only at the right edge, beside the text.

The place. The pier of 1865 was about 240 m long; storms took its outer parts, and about 90-107 m are left (the sources differ). The listing describes cast-iron piles, an aisled pavilion of 1896 with a high
tunnel-vaulted roof at the land end and a narrow pier to seaward. Tens of thousands of starlings roost under it in winter. The real piles have braces; they are left out here.

Scale. The pier is seen side on, 42 m away. Art: 1.43 px a metre, horizon on row 40, the eye 3.5 m over the water; the outer 29 m of the pier stand in the picture, deck 6 m over low water, legs 4.2 m apart
(6 px), the pavilion 7.7 m high. Face: 1.1 px a metre, horizon on row 48. The people are about 10 m away: adults 10 and 9 rows, the child 6. A starling (0.21 m) is under a third of a pixel. The sun is drawn
several times its true width, as sunsets look.

From the series' opener (cotswold_frost.py): the uk_* ramps used here, the light text pair, beat, vn, ease, whole, colours, Tones, box, sky_steps. Its own: `Flock`, `veil`, `back`, `pier`, `hall`, `beach`, `people`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'aberystwyth-starlings'
FRAMES, SPEED = 48, 200
META = {"title": "Starlings over the Pier", "category": "nature",
        "description": "Thousands of starlings fold and stretch over the pier at Aberystwyth at sunset, then pour in under its deck to roost while a few people watch from the beach. "
                       "#wales #starlings #pixelart"}
# the series' light text pair, for dusk, sunset and lamplight
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    'uk_sunset': pk.make_ramp(['#2A2450', '#544078', '#965A80', '#DC7E6C', '#FAB070', '#FFE2A8']),
    'uk_dusk': pk.make_ramp(['#141C38', '#243256', '#405078', '#746C90', '#BC8494', '#F2B49C']),
    'uk_sand': pk.make_ramp(['#2C3040', '#565460', '#8A7E74', '#B8A284', '#DEC8A0', '#FAECCC']),
    'uk_sea': pk.make_ramp(['#101C34', '#203654', '#3A5674', '#627E94', '#9CB0B8', '#DCE0DA']),
    'uk_foam': pk.make_ramp(['#33486A', '#647E9C', '#98AEC0', '#C8D4D6', '#ECEAE0', '#FFFAEC']),
    'uk_iron': pk.make_ramp(['#0A0C18', '#1A1E2E', '#303646', '#50545E', '#848078', '#C8B898']),
    'uk_lamp': pk.make_ramp(['#3A2230', '#824630', '#CE7E30', '#FCB848', '#FFDE90', '#FFF8E0']),
    'uk_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    'uk_hair': pk.make_ramp(['#120C14', '#2C1C20', '#583426', '#8A5A36', '#C2905A', '#EED6A8']),
    'uk_cloth_red': pk.make_ramp(['#34102E', '#701632', '#AE2632', '#DC4C3C', '#F88E6C', '#FFD8BE']),
    'uk_cloth_yellow': pk.make_ramp(['#4E2E3C', '#966034', '#D89A30', '#FAC84C', '#FFE692', '#FFF8D6']),
    'uk_cloth_teal': pk.make_ramp(['#0E2A4E', '#145A78', '#208E94', '#58BEB0', '#A6E0CC', '#ECF8EA']),
    'uk_cloth_navy': pk.make_ramp(['#0C1230', '#1A2650', '#304476', '#5C74A2', '#9CB0CC', '#E4EAEE']),
    'uk_cloth_plum': pk.make_ramp(['#201240', '#46286A', '#744492', '#A67CBC', '#D6B6DC', '#F6ECF2']),
})
FINE = ('uk_sunset', 'uk_sea')   # quarter steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


class Flock:
    """Thousands of starlings as one soft body: a sheet of birds, each with a place (u along, v across) in it, that swings and folds like cloth in water. Where the sheet folds the birds lie
    behind one another and the veil is dark; those dark bands wander through it as it turns. The birds are counted into each pixel and only the density is painted (`veil`), so no bird is a square.

    One loop, in poses: `cloud` until each bird's own leaving time (the low u = -1 end first), then along `path`, an open curve out over the sea, down past the pier's end and in under the deck, narrowing all the way,
    to its own perch under it; then nothing; then in from the land, loosely, and back into the sheet, whose clock runs from below zero up to 0 again, so that pose 32 is pose 0."""

    def __init__(self, spec, seed=7):
        rng = np.random.default_rng(seed)
        self.q = spec
        n = spec['birds']
        r, a = np.sqrt(rng.random(n)), 2 * np.pi * rng.random(n)
        r = r ** 1.35                                                  # the core denser than the rim
        far = rng.random(n) < 0.20
        r[far] += rng.exponential(0.17, far.sum())                     # and a rim that thins out to single birds
        self.r = np.minimum(r, 1)
        edge = 1 + 0.10 * np.sin(2 * a + 0.8) + 0.07 * np.sin(3 * a + 2.1) + 0.05 * np.sin(5 * a)
        self.u, self.v = r * edge * np.cos(a), r * edge * np.sin(a)
        loose = rng.random(n) < 0.035                                    # birds that fly wide of the rest
        self.u[loose] *= 1 + 0.3 * rng.random(loose.sum())
        self.v[loose] *= 1 + 0.7 * rng.random(loose.sum())
        self.g = rng.normal(0, 1, (4, n))
        self.e = rng.random((4, n))
        t0, span = spec['leave']
        late = rng.random(n) < 0.02
        self.go = t0 + span * (1 + self.u) / 2 + 0.8 * self.g[0] + late * (1.5 + 2.5 * self.e[0])
        self.took = spec['fall'] * (0.92 + 0.16 * self.e[1])
        c0, cspan = spec['come']
        self.back = c0 + cspan * np.clip(0.3 * (1 - self.u) / 2 + 0.7 * self.e[2], 0, 1)

    def cloud(self, t):
        """The sheet at time t (poses; frame 0 at t = 0): the birds' columns and rows."""
        q = self.q
        w = 2 * np.pi / 26.0
        u, v = self.u, self.v
        T = t + q['clock']
        gone = ease(t / 11.0)                                           # it leans over, stretches and drifts out to sea before it goes down
        swell = 1 + 0.08 * np.sin(w * T + 0.4)
        still = 1 - 0.7 * self.r ** 2
        fold = 4.4 * u + 1.7 * v - 1.5 * w * T                          # the folds that run along the sheet
        x = u + 0.23 * still * np.sin(fold + q['turn']) + 0.14 * v * np.sin(w * T + 1.0)
        y = v * (0.86 + 0.20 * np.sin(1.9 * u + 1.2 * w * T + 0.9)) + 0.36 * np.sin(2.2 * u - w * T + 2.8) + 0.13 * still * np.sin(2.4 * u + 3.6 * v + 1.3 * w * T)
        lean = q['lean'][0] + (q['lean'][1] - q['lean'][0]) * gone + 0.08 * np.sin(w * T)
        (cx, cy), (dx, dy) = q['at'], q['drift']
        px, py = x * q['size'][0] * swell * (1 + q['draw'] * gone), y * q['size'][1] * (2 - swell) * (1 - 0.10 * gone)
        x = cx + dx * gone + 1.6 * np.sin(w * T) + px * np.cos(lean) - py * np.sin(lean) + 0.5 * self.g[1]
        y = cy + dy * gone + 0.8 * np.sin(1.3 * w * T) + px * np.sin(lean) + py * np.cos(lean) + 0.5 * self.g[2]
        return x, y

    def path(self, s):
        """The way down, s from 0 (still in the sheet) to 1 (under the deck), through the plan's points."""
        pts = np.array(self.q['path'], float)
        k = np.clip((s * (len(pts) - 1)).astype(int), 0, len(pts) - 2)
        t = (s * (len(pts) - 1) - k)[:, None]
        at = lambda i: pts[np.clip(i, 0, len(pts) - 1)]                  # noqa: E731
        a, b, c, d = at(k - 1), at(k), at(k + 1), at(k + 2)
        p = 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
        return p[:, 0], p[:, 1]

    def birds(self, p, every=1):
        """Where every bird in the air is at pose p."""
        q = self.q
        X, Y, on = np.zeros(len(self.u)), np.zeros(len(self.u)), np.zeros(len(self.u), bool)
        # going down
        s = np.clip((p - self.go) / self.took, 0, 1)
        x, y = self.cloud(float(p))
        gx, gy = self.path(ease(s) * 0.35 + s * 0.65)
        slim = q['slim'] * (1 - 0.72 * s)
        gx, gy = gx + slim * self.g[3], gy + 0.8 * slim * self.g[1] + 1.1 * np.sin(np.pi * s) * np.sin(5.0 * s - 0.9 * p)
        w = ease(s / 0.5)
        x, y = x * (1 - w) + gx * w, y * (1 - w) + gy * w
        end = ease((s - 0.72) / 0.28)                                    # each to its own place along the girders
        x0, x1, row = q['roost']
        x, y = x * (1 - end) + (x0 + (x1 - x0) * self.e[3] ** 0.8) * end, y * (1 - end) + (row + 1.2 * self.e[1]) * end
        a = s < 1
        X[a], Y[a], on = x[a], y[a], a
        # coming in
        t = p - BEATS
        c = np.clip((p - self.back) / (BEATS - self.back), 0, 1)
        b = c > 0
        x, y = self.cloud(float(t))
        far = (1 - c) ** 1.7
        dx, dy = q['from']
        x, y = x + far * (dx + 9 * self.g[0]), y + far * (dy + q['loose'] * self.g[3])
        X[b], Y[b] = x[b], y[b]
        go = (on | b) & (np.arange(len(on)) % every == 0)
        X, Y = X[go], Y[go]
        if q['roof']:                                                    # on the face the flock flattens out under the clock's space instead of rising into it
            free = ease((X - 54.5) / 4.0)
            Y = Y * free + (q['roof'] + 1.6 * np.log1p(np.exp((Y - q['roof']) / 1.6))) * (1 - free)
        return X, Y

    def density(self, p):
        """Birds a pixel, softened over about a pixel, so that a slow drift never makes a step."""
        x, y = self.birds(p)
        d = np.zeros((N + 8, N + 8))
        fx, fy = np.floor(x - 0.5), np.floor(y - 0.5)
        ax, ay = x - 0.5 - fx, y - 0.5 - fy
        for i, j, w in ((0, 0, (1 - ax) * (1 - ay)), (1, 0, ax * (1 - ay)), (0, 1, (1 - ax) * ay), (1, 1, ax * ay)):
            cx, cy = fx.astype(int) + i + 4, fy.astype(int) + j + 4
            ok = (cx >= 0) & (cx < N + 8) & (cy >= 0) & (cy < N + 8)
            np.add.at(d, (cy[ok], cx[ok]), w[ok])
        for ax_ in (0, 1):
            d = 0.16 * np.roll(d, 1, ax_) + 0.68 * d + 0.16 * np.roll(d, -1, ax_)
        return d[4:-4, 4:-4] * self.q['weight'] * (1 - 0.35 * ease((p - 1) / 8.0) * (p < 21))

    def single(self, p):
        """The pixels where one bird is near enough, or alone enough, to be seen by itself: one in forty."""
        x, y = self.birds(p, 40)
        on = np.zeros((N, N), bool)
        i, j = np.floor(x).astype(int), np.floor(y).astype(int)
        ok = (i >= 0) & (i < N) & (j >= 0) & (j < N)
        on[j[ok], i[ok]] = True
        return on


LEVELS = np.array([0.0, 0.16, 0.30, 0.44, 0.58, 0.71, 0.83])


def veil(im, d, seen, on):
    """Lay the flock's density over a picture inside `on`: in six tones, each a deeper mix of plum brown."""
    a = 1 - np.exp(-d)
    k = np.clip(np.round(a * 6.6), 0, 6).astype(int)
    k = np.where(seen, np.clip(k + 2, 3, 6), k)
    m = np.where(on, LEVELS[k], 0)[..., None]
    im[:] = im * (1 - m) + np.array(rgb(FLOCK), float) * m


FLOCK = '#1E1230'


# ---- the plan of each version

PLAN = {
    True: dict(
        horizon=40, sky=[(0, 1.1), (10, 2.4), (20, 4.0), (30, 5.8), (40, 7.7)], sun=(54, 15, 1.5), disc=(2, 3, 4, 4), dashes=[(1, 0, 3.4), (3, 1.5, 3), (3, -5, 0.6), (4, -1.5, 2.2), (6, 0.5, 3.6), (8, -2, 2.4), (8, 4.5, 0.7), (9, 2.5, 1.6), (11, 0.5, 2.6)],
        pier=dict(end=41, deck=36, foot=45, legs=(3, 6), hall=16, step=13, lamps=[(4, 32), (5, 32), (11, 32), (38, 34)]),
        shore=[(0, 57.5), (18, 55.5), (36, 53.6), (50, 53.0), (63, 51.6)],
        people=[('man', 41, 60), ('child', 37, 60), ('woman', 47, 59)],
        flock=dict(birds=4200, weight=0.20, at=(35, 16), drift=(23, 9), draw=0.02, size=(18.5, 9.0), lean=(-0.20, -0.36), turn=0.6, clock=8.0, leave=(7.5, 7.0), fall=5.5, slim=2.6, come=(20.5, 6.5), loose=6.0, roof=0,
                   path=[(51, 30), (48, 33), (45, 36.5), (41, 39.5), (34, 41), (25, 41)], roost=(4, 39, 38.2), **{'from': (-52, -6)})),
    False: dict(
        horizon=48, sky=[(0, 1.0), (12, 1.9), (25, 2.9), (28, 3.1), (38, 5.4), (48, 7.7)], sun=(55, 13, 1.5), disc=(2, 3, 3), dashes=[(1, 0, 2.6), (3, 1.5, 2.2), (4, -1.5, 1.8), (6, 0.5, 2.8), (7, 4.5, 0.8), (8, -1, 1.4)],
        pier=dict(end=33, deck=45, foot=52, legs=(2, 5), hall=12, step=9, lamps=[(5, 42), (30, 43)]),
        shore=[(0, 61.0), (18, 59.6), (36, 58.0), (50, 57.4), (63, 56.6)],
        people=[('man', 41, 63), ('child', 37, 63), ('woman', 47, 63)],
        flock=dict(birds=4200, weight=0.15, at=(35, 36.5), drift=(20, 1), draw=0.0, size=(18.0, 6.0), lean=(-0.08, -0.30), turn=0.6, clock=8.0, leave=(7.5, 7.0), fall=5.5, slim=2.0, come=(20.5, 6.5), loose=2.2, roof=29.5,
                   path=[(47, 38), (42, 40), (39, 44), (36, 47.5), (31, 49), (24, 49)], roost=(3, 31, 47.2), **{'from': (-52, -1)})),
}
CALM = (XX >= 10) & (XX <= 54) & (YY <= 27)

BODIES = {
    'man': ['.hh.',
            '.sh.',
            '.cc.',
            'cCcc',
            'cCcc',
            'cCcc',
            'cccc',
            '.tt.',
            '.tt.',
            '.tt.'],
    'woman': ['.rr.',
              '.sh.',
              'pPp.',
              'pPpp',
              'pPpp',
              'pPp.',
              'pppp',
              '.tt.',
              '.tt.'],
    'child': ['yy.',
              'sh.',
              'gGg',
              'gGg',
              'gg.',
              'tt.'],
}
INK = dict(h=('uk_hair', 0.8), s=('uk_skin', 3.6), c=('uk_cloth_navy', 1.6), C=('uk_cloth_navy', 2.6), t=('uk_iron', 1.2), r=('uk_cloth_red', 3.4), p=('uk_cloth_plum', 1.4),
           P=('uk_cloth_plum', 2.4), y=('uk_cloth_yellow', 4.0), g=('uk_cloth_teal', 1.6), G=('uk_cloth_teal', 2.8))


def sky(P, rows):
    """The sunset's step at given rows, brighter round the sun."""
    x, reach, up = P['sun']
    d = np.hypot((XX - x) * 0.8, (rows - P['horizon']) * 1.25)
    return sky_steps(P['sky'], rows) + up * np.clip(1 - d / reach, 0, 1) ** 1.3


def back(art, p):
    """All that lies behind the birds: the sky, the sun, the bay with the sun's broken path."""
    P = PLAN[art]
    h = P['horizon']
    x = P['sun'][0]
    im = colours('uk_sunset', whole(sky(P, YY), 4))
    for i, half in enumerate(P['disc']):                                  # half the sun is still up
        im[box(x - half, h - len(P['disc']) + i, x + half, h - len(P['disc']) + i)] = colours('uk_sunset', np.array(10.0 - 0.25 * i))
    sea = YY >= h
    dep = (YY - h) / (N - h)
    rip = vn(XX / (3.0 + 6 * np.maximum(dep, 0)), YY / 0.9, 1.0, 11) - 0.5
    step = sky(P, h - 1 - 1.7 * (YY - h)) - 1.0 + 1.1 * rip
    cool = (0.26 * np.clip(dep * 2.6, 0, 1))[..., None]                   # near the horizon only the sky's own warm tones, or gold and blue make khaki
    water = (1 - cool) * colours('uk_sunset', whole(step, 4)) + cool * colours('uk_sea', whole(3.2 - 1.4 * dep + 0.8 * rip, 4))
    im[sea] = water[sea]
    ph = 2 * np.pi * p / BEATS
    dash = np.zeros((N, N), bool)                                          # loose level dashes, unlike in length and place, with water between them and none touching the sun
    wid = 5.0 + 0 * XX
    mid = x + 0 * XX
    for i, (r, off, half) in enumerate(P['dashes']):
        half = half + 0.8 * np.sin(ph + 2.1 * i)
        dash |= (YY == h + r) & (np.abs(XX - x - off) <= half)
    lit = dash & sea
    gate = 0.6
    glow = whole(9.6 - 2.6 * dep - 1.4 * np.abs(XX - mid) / wid + 1.2 * (gate - 0.6), 2)
    im[lit] = (0.86 * colours('uk_sunset', glow) + 0.14 * im)[lit]
    return im


def pier(im, art, front):
    """The iron pier. front False: what stands behind the birds as they come in (the far row of legs); True: the near legs, deck, rail and hall."""
    P = PLAN[art]
    q = P['pier']
    end, deck, foot = q['end'], q['deck'], q['foot']
    first, gap = q['legs']
    iron = colours('uk_iron', np.array(1.1))

    def mix(on, col, a=1.0):
        im[on] = im[on] * (1 - a) + col * a

    col = XX.astype(int)
    if not front:
        far = (col % gap == (first + gap // 2 + 1) % gap) & (col < end - 1) & (YY > deck) & (YY < foot)
        mix(far, iron, 0.38)
        mix(box(0, deck + 1, end - 1, deck + 2), iron, 0.72)              # the far girder and the dark up among them
        return
    legs = (col % gap == first % gap) & (col <= end)
    mix(legs & (YY > deck) & (YY <= foot), iron)
    for i in range(1, 6):                                                # their reflections, broken and fading
        mix(legs & (YY == foot + i), iron, (0.55, 0.2, 0.42, 0.12, 0.2)[i - 1])
    T = Tones()
    T.put(box(0, deck, end, deck + 1), 'uk_iron', 1.2)
    T.put(box(0, deck, end, deck), 'uk_iron', 2.6)
    T.lay(im)
    mix(box(0, deck - 2, end, deck - 2), iron, 0.45)
    mix((YY == deck - 1) & (col % gap == first % gap) & (col <= end), iron, 0.5)


def hall(im, art):
    """The low pavilion at the land end: a long high roof, rounded, over a lower aisle; two small lit windows and a lamp at the pier's end."""
    q = PLAN[art]['pier']
    deck, w, s = q['deck'], q['hall'], q['step']
    T = Tones()
    top = deck - (11 if art else 8)
    aisle = deck - (5 if art else 4)
    T.put(box(0, aisle, w, deck - 1), 'uk_iron', 1.6)
    T.put(box(0, aisle, w + 1, aisle), 'uk_sunset', 1.0)
    for i in range(aisle - top):                                         # the high roof's end curves over
        cut = (3, 1, 1, 0, 0, 0)[min(i, 5)]
        T.put(box(0, top + i, s - cut, top + i), 'uk_sunset', (1.6, 0.8, 0.5, 0.3, 0.2, 0.2)[min(i, 5)])
        if i > 0:
            T.put(box(s - cut, top + i, s - cut, top + i), 'uk_sunset', 4.2 - 0.3 * i)      # the low sun along its seaward end
    for c in range(2, s - 2, 4):                                         # the leaded roof's seams
        T.lift(box(c, top + 1, c, aisle - 2), 0.5)
    T.put(box(0, aisle - 1, s, aisle - 1), 'uk_iron', 1.4)
    for c, v in ((1, 1.9), (3, 2.6), (6, 1.8), (9, 2.4)):                # the high windows under it, dim
        if c < s - 1:
            T.dot(c, aisle - 1, 'uk_lamp', v)
    T.put(box(w, aisle + 1, w, deck - 1), 'uk_sunset', 2.6)
    T.lay(im)
    for x, y in q['lamps']:
        im[y, x] = colours('uk_lamp', np.array(6.4))
        if y > aisle and x < w:
            im[y + 1, x] = colours('uk_lamp', np.array(4.6))


def beach(im, art, p):
    """The wet beach: dark sand that holds a little of the sky, and the last thin wave along its edge."""
    P = PLAN[art]
    xs, ys = zip(*P['shore'])
    ph = 2 * np.pi * p / BEATS
    line = np.interp(XX, xs, ys) + 0.5 * np.sin(XX / 5.0) + 0.6 * np.sin(ph + 1.0)
    on = YY >= np.round(line)
    dep = YY - line
    wet = np.clip(1 - dep / 5.0, 0, 1)
    grain = vn(XX / 3.4, YY / 0.9, 1.0, 41) - 0.5
    sand = 0.72 * colours('uk_sand', whole(0.9 + 0.7 * wet + 0.9 * grain, 2)) + 0.28 * colours('uk_sunset', whole(1.6 + 3.4 * wet + 0.8 * grain, 2))
    im[on] = sand[on]
    edge = np.round(line) == YY
    gap = (vn(XX / 4.0, 0 * XX, 1.0, 44) > 0.25) & ((XX < P['people'][1][1] - 3) | (XX > P['people'][2][1] + 4))      # none behind the people, where it would run into their heads
    im[edge & gap] = (0.62 * im + 0.38 * colours('uk_sunset', np.array(8.2)))[edge & gap]


def people(im, art, p):
    T = Tones()
    for name, x, foot in PLAN[art]['people']:
        rows = BODIES[name]
        for i in range(len(rows[0]) + 2):                                 # each stands on its own dark reflection in the wet sand
            y = foot + 1
            if y < N and 0 < i < len(rows[0]):
                im[y, x + i - 1] = 0.6 * im[y, x + i - 1]
        T.sprite(rows, x, foot, INK)
    T.lay(im)


FLOCKS = {art: Flock(PLAN[art]['flock']) for art in (True, False)}


def scene(art, p=0):
    P = PLAN[art]
    im = back(art, p)
    pier(im, art, False)
    veil(im, FLOCKS[art].density(p), FLOCKS[art].single(p), (YY < P['pier']['foot'] + 1) & (art | ~CALM))
    pier(im, art, True)
    hall(im, art)
    beach(im, art, p)
    people(im, art, p)
    return im


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'starlings')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('uk_sunset', i / 10))) for t in TEXT_LIGHT for i in range(0, 32)) >= 4.55
    skies = {'cardigan bay sunset': [(y, pk.shade('uk_sunset', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
