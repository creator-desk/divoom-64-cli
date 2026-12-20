"""hells-canyon-boat: a small jet boat climbs white water between brown canyon walls, bighorn sheep on a ledge, deep blue shade; Idaho, held for 2028, on a 64x64 LED panel.

The picture. Late morning deep in Hells Canyon, on the Snake between Idaho and Oregon, seen from the water looking up the river. The canyon is a steep V: ridges of grass and stepped basalt rimrock
come down on both sides in layers, a strip of clear sky between them, and a far wall closes the view in warm haze. The sun is high in the south-east, so the east wall on the left lies in deep blue shade
and the west wall on the right is lit tawny brown. The river comes down out of the V, green-blue, and breaks into a rapid in front of us: rows of standing waves with broken white crests and lace. A small
open jet boat, plain aluminium with a teal band and a low windscreen, climbs the rapid upstream: its driver stands at the console and two passengers in life jackets sit behind, the jet's boil white behind
the stern. On a grassy bench above a band of rimrock on the near right spur, two bighorn sheep watch it, a ram and a ewe who grazes. Below them the spur's talus foot runs down to the water.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the boat in the rapid. It works up the face of the waves a column at a time, rides a row high over the crest with
spray off the bow, and the current eases it back down to where it began: a jet boat holding and climbing in white water. The ram lifts his head at the spray; the ewe lifts hers a moment later and grazes
again. The waves stand still; their lace crawls slowly.

The face. The canyon's walls stand in the side columns; the strip of sky between them holds the clock. The far wall, the rapid, the boat and the sheep lie below row 28.

Scale (a person is 1.7 m). The eye is 2 m above the water; a point Y m ahead and Z m up lies H - (Z - 2) f / Y rows down, f = 100 px (art H = 46 at the far bend, face H = 50). The boat is 20 m out,
5 px a metre: 5 m long is 24 px with its raised bow; the seated passengers show 4 rows above the gunwale, the standing driver 6. The sheep are 17 m out on a bench 4 m over the water, 6 px a metre: 1.6 m
nose to tail is 10 px, the back 6 rows over the ground, legs 2 rows.

Copied from the opener (sawtooth_stanley_dawn.py on idaho-a): the text pair TEXT, the ramps id_day, id_steel, id_white, id_fur, id_skin, id_orange, id_teal, id_denim, id_yellow; Tones, poly, uncross,
inks, vn, ease, colours, whole, beat. Its own ramps, id_hells_*: canyon rock, tawny grass, the wall in shade, the far haze, the river, foam, the sheep's coat.

Helpers here: `wall` (one ridge of a canyon wall from its skyline, lit or in shade), `far`, `river`, `rapid` (standing waves, still, only their lace crawling), `bench` and `bank` (the sheep's ledge and
the spur's foot), `boat`, `spray`; the sheep are sprites."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hells-canyon-boat'
FRAMES, SPEED = 48, 200
META = {"title": "Hells Canyon", "category": "nature",
        "description": "A small jet boat climbs a white-water rapid on the Snake River deep in Hells Canyon, Idaho, between brown canyon walls in deep blue shade, while two bighorn sheep watch from a ledge. "
                       "#idaho #canyon #pixelart"}
# the series' dark pair, for pale skies (from the opener)
TEXT = ('#0A1E4C', '#4E1248')

pk.register_ramps({
    # copied from the opener
    'id_day': pk.make_ramp(['#123C96', '#1E5CBC', '#3E84D6', '#7CB0E8', '#BEDAF0', '#F4F0E0']),
    'id_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    'id_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    'id_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    'id_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    'id_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'id_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'id_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    # ---- Hells Canyon's own
    # canyon rock, basalt: deep blue shade (0-1), blue violet (2-3), plum brown (4-5), brown (6-7), warm tan (8-9), sunlit (10)
    'id_hells_rock': pk.make_ramp(['#121838', '#2A2E5A', '#584256', '#8A5C46', '#BC8456', '#E8BA80']),
    # tawny grass on the slopes: deep blue shade (0-1), slate (2-3), umber (4-5), tawny brown (6-7), tan gold (8-9), pale straw (10)
    'id_hells_grass': pk.make_ramp(['#18203E', '#3C4458', '#6C5A4C', '#A47A4A', '#CEA062', '#F0D4A0']),
    # the far canyon in haze: blue (0-1), slate violet (2-3), mauve (4-5), haze rose (6-7), pale haze (8-9), white haze (10)
    'id_hells_far': pk.make_ramp(['#34406E', '#5A5E88', '#867C94', '#AC9A98', '#CCB8A8', '#ECDCCC']),
    # the river: deep blue green (0-1), dark teal (2-3), teal (4-5), green blue (6-7), pale (8-9), shine (10)
    'id_hells_river': pk.make_ramp(['#0A1A36', '#10344E', '#18566A', '#2E8086', '#7CB6BC', '#DCF0EE']),
    # bighorn coat: ink (0-1), dark grey brown (2-3), grey brown (4-5), fawn (6-7), pale tan horn (8-9), cream rump (10)
    'id_hells_sheep': pk.make_ramp(['#1C1626', '#3A2E36', '#64524E', '#927A62', '#C4AA88', '#F0E6D2']),
    # the wall in shade: deep blue (0-1), blue (2-3), slate blue (4-5), pale blue (6-7), haze (8-10)
    'id_hells_shade': pk.make_ramp(['#141C40', '#26325E', '#3C4C80', '#5C6C9E', '#8E9CC0', '#C6CEE0']),
    # foam and spray: blue in shade (0-3), pale blue (4-5), pearl (6-7), white (8-10)
    'id_hells_foam': pk.make_ramp(['#2A3C6C', '#58729E', '#8EA8CA', '#BED0E2', '#E6EEF4', '#FFFFFF']),
})
FINE = ('id_day', 'id_hells_far', 'id_hells_river')      # ramps laid in quarter steps; the others in half steps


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
    """A painting kept as ramp and step for each pixel instead of colour (from the opener). A step of -1: nothing."""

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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Still parts only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = list(zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, float(i)) for i, ch in enumerate('jklmnopqrs')}, **more)


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the canyon

def sky(T, stops):
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, 'id_day', whole(s, 4))


def far(T, top, foot, seed=3):
    """The far canyon closing the view, in haze: laid down from its own skyline, a lit lip, its sunlit left flank warmer than its right, a few rimrock lines across it, paling toward its foot."""
    line = curve(top, XX)
    on = (YY >= line) & (YY <= foot)
    deep = YY - line
    peak = top[int(np.argmin([p[1] for p in top]))][0]
    lit = XX < peak + 0.5 * deep
    s = np.where(lit, 6.2, 4.6) + 0.06 * deep
    rim = (np.abs(((YY + 0.25 * XX) % 5.0) - 2.5) < 0.5) & (vn(XX / 2.0, YY, 1.0, seed) > 0.4) & (deep > 2)
    T.put(on, 'id_hells_far', whole(np.where(deep < 1, s + 1.0, s - 1.0 * rim), 4))


def wall(T, skyline, side, light, bands=(5.0, 0.05, 0.4), foot=64, seed=5, haze=0.0, far=False):
    """One ridge of a canyon wall, laid down from its own skyline (x, row points running from the panel's edge in toward the river) to row `foot`: steep slopes of grass broken by basalt rimrock, the
    rock in nearly level ledges (the lava flows the canyon is cut through), each with a lit top and a dark underside, of unlike spacing and broken into unlike lengths, so they never read as stripes or
    bricks. A lit lip runs along the skyline. side 'L' or 'R': which edge of the panel the ridge comes from. light 0: the ridge stands in deep blue shade (id_hells_shade); above 0: its sunlit slopes
    are that many steps brighter (id_hells_grass over id_hells_rock), dimming a little down the slope. bands: (rows between ledges, lean in rows a column, share of rock). haze lifts it toward the sky; far: the whole ridge in the warm haze of id_hells_far."""
    line = curve(skyline, XX)
    inner = min(p[0] for p in skyline) if side == 'R' else max(p[0] for p in skyline)
    on = (YY >= line) & (YY <= foot) & ((XX >= inner) if side == 'R' else (XX <= inner))
    dd = YY - line
    h, lean, rock = bands
    v = (YY + lean * XX + 2.0 * vn(XX / 6.0, 0 * XX, 1.0, seed)) / h
    band = np.floor(v)
    frac = v - band
    gap = vn(XX / 3.5, band * 3.1, 1.0, seed + 2)
    thick = rock * (0.6 + 0.8 * _hash(band, 0 * band, seed + 3))
    is_rock = (frac < thick) & (gap > 0.32) & (dd >= 1)
    top = is_rock & (frac < 1.0 / h)
    under = is_rock & ~top & (frac > thick - 1.0 / h)
    grain = vn(XX / 2.5, YY / 1.5, 1.0, seed + 4) - 0.5
    lip = dd < 1
    if far:
        T.put(on, 'id_hells_far', whole(np.where(is_rock, np.where(under, 4.6, 5.6), 6.8 + 0.6 * grain) + 0.6 * lip - 0.04 * dd, 4))
        return on
    if light <= 0:
        g = 4.8 + 0.6 * grain + haze + 0.8 * lip
        r = np.where(under, 2.6, np.where(top, 4.2, 3.4)) + 0.4 * grain + haze
        T.put(on & ~is_rock, 'id_hells_shade', whole(g, 2))
        T.put(on & is_rock, 'id_hells_shade', whole(r, 2))
        return on
    sun = light * (1 - 0.3 * np.clip(dd / 16.0, 0, 1))
    g = 3.0 + sun + 0.7 * grain + haze + 0.8 * lip
    r = np.where(under, 2.0 + 0.3 * sun, np.where(top, 3.4 + 1.0 * sun, 2.4 + 0.8 * sun)) + 0.4 * grain + haze
    T.put(on & ~is_rock, 'id_hells_grass', whole(g, 2))
    T.put(on & is_rock, 'id_hells_rock', whole(r, 2))
    return on


def river(T, banks, top):
    """The river from the far bend toward us: green-blue, paler far off where it mirrors the haze, darker near, in level bands; banks: (left bank points, right bank points) as (x, row)."""
    left, right = banks
    lx, rx = curve([(p[1], p[0]) for p in left], YY), curve([(p[1], p[0]) for p in right], YY)
    on = (YY >= top) & (XX >= lx) & (XX <= rx)
    q = np.clip((YY - top) / 10.0, 0, 1)
    band = vn(XX / 9.0, YY / 0.8, 1.0, 51)
    s = 6.2 - 2.0 * q + 0.9 * (band > 0.6) - 0.9 * (band < 0.3)
    T.put(on, 'id_hells_river', whole(s, 4))
    return on


def rapid(T, waves, calm, p, seed=60):
    """The rapid: a few clear standing waves across the river, each (x0, x1, crest row, rows of back, lean in rows a column). Down the panel each is a jade back paling up to its crest, the crest white
    only where it breaks (in unlike lengths) and pale jade elsewhere, then one row of thin lace trailing below the breaking part and a dark trough in front of it. A crest runs nearly level, stepping a
    row here and there, never arched into a dome. Between the waves and in front of the boat (rows from `calm` down) the water runs smooth, with a few long pale glints. The waves stand still; their
    breaks and lace crawl a column in four poses."""
    water = T.name == T.index('id_hells_river')
    crawl = XX - p / 4.0
    glint = (YY >= calm) & (vn(crawl / 5.0, YY / 0.6, 1.0, seed + 9) > 0.72)
    T.put(water & (YY >= calm), 'id_hells_river', whole(5.4 - 0.1 * (YY - calm), 4))
    T.put(water & glint, 'id_hells_river', 6.6)
    for i, (x0, x1, crest, back, lean) in enumerate(waves):
        mid, half = (x0 + x1) / 2, (x1 - x0) / 2
        cols = water & (np.abs(XX - mid) <= half)
        c = np.round(crest + lean * (XX - mid) + 1.4 * (vn(XX / 5.0, 0 * XX + 5.0 * i, 1.0, seed + 40 + i) - 0.5))
        dy = YY - c
        breaks = vn(crawl / 3.0, 0 * XX + 7.0 * i, 1.0, seed + i) > 0.46
        breaks &= np.abs(XX - mid) < half - 1
        for k in range(back):
            T.put(cols & (dy == -back + k), 'id_hells_river', 4.6 + 2.4 * (k + 1) / back)
        T.put(cols & (dy == 0), 'id_hells_river', 7.6)
        T.put(cols & (dy == 0) & breaks, 'id_hells_foam', 9.0)
        lace = breaks & (vn(crawl / 1.4, 0 * XX + 3.0 * i, 1.0, seed + 20 + i) > 0.5)
        T.put(cols & (dy == 1) & lace, 'id_hells_foam', 6.8)
        T.put(cols & (dy == 1) & ~lace, 'id_hells_river', 3.4)
        T.put(cols & (dy == 2), 'id_hells_river', 1.2)


# short rock marks on the open grass below the sheep's ledge: (columns from its left end, rows below its top, length), at uneven heights and off the pair's middle
MARKS = ((1, 7, 2), (9, 11, 3), (17, 6, 2), (21, 10, 2))


def bench(T, x0, x1, top, seed=71):
    """The ledge the sheep stand on, a short uneven grassy step in the lit spur: its top wanders a row up and down in unlike lengths and dips into the slope at both ends; two rows of grass over earth, and
    under it a lip of brown rock one to three rows deep with a ragged foot. The slope behind the sheep and just below is open grass, so no
    rock band runs along the ledge. No straight shelf, no even notches."""
    mid, half = (x0 + x1) / 2, (x1 - x0) / 2
    edge = np.clip((np.abs(XX - mid) - half + 3) / 3, 0, 1)
    line = top + np.round(2.2 * (vn(XX / 3.3, 0 * XX, 1.0, seed) - 0.5) + 2 * edge)
    on = (XX >= x0) & (XX <= x1)
    # the slope behind the sheep and just under the ledge is open grass, so no rock band runs along it
    grain = vn(XX / 2.5, YY / 1.5, 1.0, seed + 6) - 0.5
    T.put(on & (YY >= line - 9) & (YY < line), 'id_hells_grass', whole(7.4 + 0.8 * grain - 0.15 * edge * 4, 2))
    below = on & (YY >= line + 2) & (YY < line + 13)
    T.put(below, 'id_hells_grass', whole(6.6 + 0.8 * grain - 0.08 * (YY - line), 2))
    # a few short rock marks at uneven heights below, none long or level enough to read as a mouth under the pair
    for dx, dy, n in MARKS:
        T.put((XX >= x0 + dx) & (XX < x0 + dx + n) & (YY == top + dy), 'id_hells_rock', 3.6)
    T.put(on & (YY == line), 'id_hells_grass', 8.2)
    T.put(on & (YY == line + 1), 'id_hells_grass', 6.2)
    deep = np.clip(np.round(-0.6 + 3.4 * vn(XX / 2.2, 0 * XX, 1.0, seed + 5) * (1 - edge)), 0, 3)
    lip = on & (YY >= line + 2) & (YY < line + 2 + deep)
    T.put(lip, 'id_hells_rock', whole(5.8 - 0.5 * (YY - line - 2), 2))
    return line


def bank(T, skyline, water, seed=75):
    """The foot of the near right spur where it meets the river: a lit slope of talus, tan with darker boulders, down to a dark wet line at the water."""
    line = curve(skyline, XX)
    inner = min(p[0] for p in skyline)
    on = (YY >= line) & (XX >= inner) & (YY < water)
    boulder = vn(XX / 1.6, YY / 1.2, 1.0, seed) > 0.62
    T.put(on, 'id_hells_rock', whole(7.6 - 0.12 * (YY - line) + 0.6 * (vn(XX, YY, 1.0, seed + 1) - 0.5), 2))
    T.put(on & boulder, 'id_hells_rock', whole(4.0 + 1.4 * (vn(XX / 1.6, (YY + 1) / 1.2, 1.0, seed) < 0.62), 2))
    T.put(on & (YY == water - 1), 'id_hells_rock', 2.0)


# ---- the boat: a generic open aluminium river jet boat, bow to the right and raised as it climbs, so the stern sits lower than the bow; its gunwale rises toward a pointed bow and its stem rakes back to
# the keel. Scale: standing 1.75 m, the gunwale about 0.65 m over the floor, so a standing head is 1.1 m over the gunwale and a seated head (0.9 m over a seat 0.45 m up) 0.7 m.
# g lit gunwale line, H the darker side band, t teal stripe, D the hull's foot in shade, c console, w windscreen, k hair, v sun hat, s S skin (fair, brown), o y r life jackets (orange, yellow, red), O Y R
# their lit sides
BOAT = {
    # the face's boat, 20 m out, 5 px a metre: seated heads 4 rows over the stern's gunwale (3.5), the driver 6 (5.5)
    False: ['................k........',
            '................s........',
            '......v....v....rRw......',
            '......s....S....rRww...gg',
            '......oO...yY...rRc.gggH.',
            '......oO...yY..gggggHHHt.',
            'gggggggggggggggHHHHHttt..',
            'HHHHHHHHHHHHHHHtttttDD...',
            'tttttttttttttttHDDDD.....',
            'DDDDDDDDDDDDDDDD.........'],
    # the art's boat, 15 m out, 6.7 px a metre: seated heads 5 rows over the stern's gunwale (4.7), the driver 7 (7.4)
    True: ['....................kk..........',
           '....................ks..........',
           '........vv....vv....rR..........',
           '........ks....kS....rR.w.......g',
           '........oO....yY....rR.ww...gggD',
           '........oO....yY....rRccwgggHHH.',
           '........oO....yY..ggggggHHHHttt.',
           'ggggggggggggggggggHHHHHHttttHD..',
           'HHHHHHHHHHHHHHHHHHttttttHHHDD...',
           'ttttttttttttttttttHHHHHHDDD.....',
           'HHHHHHHHHHHHHHHHHHHHDDDD........',
           'DDDDDDDDDDDDDDDDDDDD............'],
}
BOAT_INK = dict(g=('id_steel', 9.6), H=('id_steel', 2.8), t=('id_teal', 5.4), D=('id_steel', 1.6), c=('id_steel', 2.4), w=('id_denim', 7.6),
                k=('id_fur', 1.0), s=('id_skin', 5.0), S=('id_skin', 2.8), v=('id_white', 6.0), o=('id_orange', 3.4), O=('id_orange', 4.6), y=('id_yellow', 3.0), Y=('id_yellow', 4.2),
                r=('id_orange', 2.2), R=('id_orange', 3.2))


def boat(T, art, x, keel, wake):
    """The jet boat, its keel on row `keel` (moved up a row as a whole to bob, never rocked in halves). Under it its shadow on the water, a dark row the hull's length; the bow wave folds off where the
    raised forefoot meets the water; behind the stern, at the waterline, the jet's boil: a low white tail as tall as the stream, its core brightest, fading behind; wake 0..1 its length."""
    rows = BOAT[art]
    T.sprite(rows, x, keel, BOAT_INK)
    foot = len(rows[-1].rstrip('.'))
    hull = len(rows[-2].rstrip('.'))
    for i in range(1, hull + 2):
        T.dot(x + i, keel + 1, 'id_hells_river', 0.8 if i < hull - 2 else 1.6)
    for dx, dy, st in ((0, 0, 8.6), (1, 0, 7.6), (2, 0, 6.6), (1, -1, 7.0), (3, 0, 5.6)):
        T.dot(x + foot + dx, keel + dy, 'id_hells_foam', st)
    n = int(round((9 if art else 7) * wake))
    for j in range(n):
        T.dot(x - 1 - j, keel, 'id_hells_foam', 9.4 - 0.5 * j)
        if j < n - 2:
            T.dot(x - 1 - j, keel - 1, 'id_hells_foam', 7.0 - 0.6 * j)


def spray(T, x, y, size):
    """Spray thrown off the bow as it meets a crest: a soft fan leaning back over the bow, white at its heart and pale blue at its edges; it grows and sinks over several poses."""
    if size <= 0:
        return
    d = np.hypot((XX - x + 1.4 * size) / (2.8 * size + 0.4), (YY - y + 0.6 * size) / (1.7 * size + 0.4))
    fan = (d < 1) & (XX <= x + 1) & (YY <= y + 1)
    T.put(fan & (d < 0.5), 'id_hells_foam', 9.2)
    T.put(fan & (d >= 0.5), 'id_hells_foam', 7.2)


# ---- bighorn sheep, facing left, 6 px a metre at 17 m: 1.6 m nose to tail is 10 px, the back 6 rows over the ground. Each has a curved body, its back rounded and its chest deeper than its flank, a
# short neck rising forward to a head held against the lit spur, a pale muzzle and rump and four thin mid-brown legs in two close pairs, the front pair under the deep chest and the hind pair under
# the rump, a body's length apart.
# c horn, C its shaded turn, m pale muzzle, f coat, F lit back, d chest in shade, W pale rump, l near legs, k far legs
SHEEP = {
    # the ram, head up and alert: one curled horn mass round behind the eye, its tip under it; his front pair of legs close together under the chest, the hind pair under the rump
    'ram up': ['.cc.......',
               'fCc.......',
               'mfcFFFF...',
               '..fffffFW.',
               '..dffffffW',
               '..dd...ff.',
               '..lk...kl.'],
    # the ram at ease, his head forward, a row lower, a foreleg stepping forward
    'ram': ['..........',
            '.cc.FFF...',
            'fCcffffFW.',
            'mfcffffffW',
            '.ddd...ff.',
            '.l.k...kl.',
            '.l.k...kl.'],
    # the ewe, head up: two small spikes
    'ewe up': ['.cC......',
               '.ff......',
               'mffFFF...',
               '..ffffFW.',
               '..dfffffW',
               '..dd..ff.',
               '..lk..kl.'],
    # the ewe grazing: her back level, her neck down to the grass
    'ewe': ['.........',
            '...FFFF..',
            '..ffffffW',
            '.ffdffffW',
            'cf.dd.ff.',
            'm..lk.kl.',
            '...lk.kl.'],
}
SHEEP_INK = dict(c=('id_hells_sheep', 8.8), C=('id_hells_sheep', 6.6), m=('id_hells_sheep', 9.2), f=('id_hells_sheep', 4.4), F=('id_hells_sheep', 5.8), d=('id_hells_sheep', 3.8),
                 W=('id_hells_sheep', 10.0), l=('id_hells_sheep', 4.0), k=('id_hells_sheep', 3.0))


# ---- the plan of each version: shapes laid by hand (x, row)

PLAN = {
    True: dict(
        sky=[(0, 5.6), (14, 6.3), (28, 7.0)],
        far=dict(top=[(14, 31), (22, 24), (28, 20), (32, 19), (37, 22), (44, 27), (52, 33)], foot=46),
        walls=[
            # the left wall beyond, in shade, hazed; the near left ridge, deep blue
            dict(skyline=[(0, 2), (14, 4), (18, 12), (22, 22), (26, 33), (29, 46)], side='L', light=0.0, bands=(4.0, -0.06, 0.3), foot=46, seed=9, haze=1.4),
            dict(skyline=[(0, -1), (9, 0), (11, 10), (13, 22), (16, 34), (20, 44), (24, 50)], side='L', light=0.0, bands=(5.0, -0.05, 0.3), seed=11),
            # the right wall beyond, lit, hazed; the near right spur coming down to the ledge
            dict(skyline=[(64, -1), (52, 0), (48, 8), (45, 18), (41, 28), (38, 37), (36, 46)], side='R', light=4.0, bands=(4.5, 0.08, 0.3), foot=46, seed=7, far=True),
            dict(skyline=[(64, 4), (59, 10), (54, 17), (48, 21), (42, 24), (38, 28), (36, 33), (35, 42), (35, 50)], side='R', light=4.8, bands=(5.5, 0.06, 0.4), seed=13),
        ],
        river=dict(banks=([(28, 46), (18, 49), (0, 52), (0, 64)], [(37, 46), (41, 50), (44, 53), (64, 57), (64, 64)]), top=46),
        rapid=dict(waves=[(10, 46, 54, 1, 0.0), (32, 60, 59, 1, -0.08), (0, 10, 50, 1, 0.05)], calm=62),
        bench=(36, 61, 35), bank=dict(skyline=[(64, 44), (56, 47), (49, 50), (44, 53)], water=57),
        boat=(5, 60), sheep=((39, 'ram'), (51, 'ewe'))),
    False: dict(
        sky=[(0, 4.9), (4, 5.6), (25, 6.2), (38, 6.8)],
        far=dict(top=[(14, 37), (22, 31), (28, 27), (32, 27), (37, 29), (44, 33), (52, 38)], foot=50),
        walls=[
            dict(skyline=[(0, 8), (10, 10), (14, 20), (18, 28), (25, 38), (29, 50)], side='L', light=0.0, bands=(4.0, -0.06, 0.3), foot=50, seed=9, haze=1.4),
            dict(skyline=[(0, -1), (8, 0), (9, 14), (11, 26), (15, 38), (20, 48), (24, 54)], side='L', light=0.0, bands=(5.0, -0.05, 0.3), seed=11),
            dict(skyline=[(64, -1), (55, 0), (53, 10), (50, 20), (46, 30), (41, 40), (38, 50)], side='R', light=4.0, bands=(4.5, 0.08, 0.3), foot=50, seed=7, far=True),
            dict(skyline=[(64, 10), (60, 16), (56, 22), (51, 26), (46, 29), (41, 33), (37, 38), (36, 46), (36, 54)], side='R', light=4.8, bands=(5.5, 0.06, 0.4), seed=13),
        ],
        river=dict(banks=([(29, 50), (18, 53), (0, 56), (0, 64)], [(38, 50), (42, 54), (45, 57), (64, 61), (64, 64)]), top=50),
        rapid=dict(waves=[(14, 44, 52, 1, 0.0), (28, 54, 59, 1, -0.08), (0, 12, 58, 1, 0.05)], calm=62),
        bench=(37, 61, 39), bank=dict(skyline=[(64, 50), (56, 52), (49, 55), (45, 57)], water=61),
        boat=(9, 61), sheep=((40, 'ram'), (52, 'ewe'))),
}


_STILL = {}
_LEDGE = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'])
        far(T, **P['far'])
        for w in P['walls']:
            wall(T, **w)
        river(T, **P['river'])
        line = bench(T, *P['bench'])[0]
        bank(T, **P['bank'])
        uncross(T)
        _STILL[art] = T
        _LEDGE[art] = line
    return _STILL[art]


# the story by pose: the boat's offset (columns), whether it rides a row high over the crest, the spray's size, the ram's look, the ewe's pose
SURGE = [0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 4, 4, 4, 3, 3, 3, 3, 2, 2, 2, 2, 1, 1, 1, 1, 0, 0]
HIGH = (11, 12, 13, 14)
SPRAY = {12: 0.6, 13: 1.0, 14: 1.0, 15: 1.0, 16: 0.6, 17: 0.3}
RAM_UP = range(12, 22)
EWE_UP = range(14, 24)


def scene(art, p=0):
    P = PLAN[art]
    T = still(art).copy()
    rapid(T, **P['rapid'], p=p)
    bx, keel = P['boat']
    x = bx + SURGE[p]
    boat(T, art, x, keel - (p in HIGH), 1.0 - 0.3 * (p in HIGH))
    w = len(BOAT[art][0])
    spray(T, x + w - 1, keel - (7 if art else 5), SPRAY.get(p, 0.0) * (1.3 if art else 1.0))
    for sx, who in P['sheep']:
        up = p in (RAM_UP if who == 'ram' else EWE_UP)
        rows = SHEEP[who + ' up' if up else who]
        foot = int(max(_LEDGE[art][sx:sx + len(rows[0])])) - 1      # hooves on the ledge's lowest grass under it: none hangs in the air
        T.sprite(rows, sx, foot, SHEEP_INK)
    uncross(T, lum=6, rounds=3)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'rapid')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('id_day', i / 10))) for t in TEXT for i in range(49, 101)) >= 4.55
    skies = {'hells canyon day': [(y, pk.shade('id_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
