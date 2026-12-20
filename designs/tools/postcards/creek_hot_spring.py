"""creek-hot-spring: two bathers in a rock pool where a hot spring falls into a cold river, steam through pines, the first stars; Idaho, held for 2028, on a 64x64 LED panel.

The picture. A September dusk in a forested canyon in the Idaho mountains, turning to night. A cold river runs across the middle of the view under dark canyon walls of pine, holding the last mauve
light of the sky. On our side of it, on the bank, a ring of rounded stones holds a small pool level and still; from under the lip of a dark rock ledge on the left the hot spring pours into it in one arcing thread, with drips lacing down the wet rock beside it. Two bathers sit
in the warm water at the pool's far edge with their shoulders and heads above it, in plain swimwear: one seen from behind, looking out over the river, the other turned toward the first. Steam rises off the
pool and the fall and drifts in soft bands through the pines on the bank. Above the canyon the first stars come out.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the steam lies across the pines, the fall runs, a few stars are out. The steam drifts slowly up and to the right; the
fall's threads run down; one star after another comes out and fades as the sky deepens, so that at every moment a few are just appearing; the bather in profile turns to look at the river and back.

The face. The clock and the date sit in the dark sky; the stars there are still, and nothing at x 10-54 above row 28 changes: the steam spreads level under the cold air below row 29, the fall and the
changing stars stay in the side columns.

"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'creek-hot-spring'
FRAMES, SPEED = 48, 200
META = {"title": "Creek Hot Spring", "category": "nature",
        "description": "Two bathers sit in a stone-ringed hot spring pool beside a cold mountain river in Idaho at dusk, the spring falling into it in threads, steam drifting through the pines and the first stars coming out. "
                       "#idaho #hotspring #pixelart"}
# the series' light pair, for dusk and night (from the opener)
TEXT_LIGHT = ('#FFF8EC', '#FFD266')

pk.register_ramps({
    # copied from the opener
    # dusk to blue hour: night blue (0-1), indigo (2-3), violet (4-5), mauve (6-7), coral rose (8-9), peach (10)
    'id_dusk': pk.make_ramp(['#0E1446', '#2A2A78', '#5C3C92', '#A0589A', '#E88A92', '#FFC8A8']),
    # starry night: ink (0-1), deep blue (2-3), night blue (4-5), blue (6-7), silver (8-9), star cream (10)
    'id_night': pk.make_ramp(['#04081E', '#0A1640', '#16306A', '#2E5494', '#7894C8', '#F2F2E0']),
    # lodgepole and fir: ink (0-1), blue green (2-3), pine (4-5), green (6-7), pale needles (8-9), sunlit (10)
    'id_lodgepole': pk.make_ramp(['#081626', '#102C3A', '#1C4646', '#366656', '#76987A', '#C4D8A6']),
    # bay and chestnut coats, hair, bark: ink (0-1), dark brown (2-3), chestnut (4-5), russet (6-7), tan (8-9), pale (10)
    'id_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    # red paint, here a swim top: plum (0-1), deep red (2-3), red (4-5), bright red (6-7), coral (8-9), pale (10)
    'id_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    # aqua cloth: navy teal (0-1), teal (2-3), aqua (4-5), pale aqua (6-7), mint (8-9), shine (10)
    'id_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'id_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # ---- Creek Hot Spring's own
    # the far canyon ridge in the dusk haze: ink (0-1), indigo (2-3), slate violet (4-5), lilac grey (6-7), mauve (8-10)
    'id_creek_ridge': pk.make_ramp(['#141838', '#22264E', '#363866', '#4E4C7C', '#6E6290', '#9478A4']),
    # the cold river at dusk: ink (0-1), navy (2-3), blue (4-5), violet (6-7), mauve rose (8-10)
    'id_creek_river': pk.make_ramp(['#0A1030', '#141E48', '#24306A', '#44488A', '#7A67A6', '#C092B6']),
    # the warm pool at dusk, green with its minerals: ink teal (0-1), deep teal (2-3), green teal (4-5), jade (6-7), pale jade (8-10)
    'id_creek_pool': pk.make_ramp(['#0A2030', '#103A44', '#1A5A5A', '#2E7C70', '#5EA290', '#A6CCB4']),
    # the pool's stones and the ledge, wet and dark, lilac where they face the sky: ink (0-1), slate (2-3), grey violet (4-5), lilac grey (6-7), pale (8-10)
    'id_creek_stone': pk.make_ramp(['#10101E', '#20203A', '#34344E', '#4E4A66', '#77708A', '#A89EB2']),
    # steam and falling water in the dusk light: blue violet (0-1), slate lilac (2-3), lilac (4-5), pearl lilac (6-7), pale (8-10)
    'id_creek_steam': pk.make_ramp(['#3A3C6A', '#5A5A88', '#7E7CA4', '#A49EC0', '#C8C0D8', '#ECE6F0']),
})
FINE = ('id_dusk', 'id_creek_ridge', 'id_creek_river', 'id_creek_steam')      # ramps laid in quarter steps; the others in half steps
SAFE_LIGHT = {'id_dusk': 4.8}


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


def uncross(T, lum=12, rounds=4, keep=None):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Still parts only; `keep`: pixels never changed."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hit = (c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)
        if keep is not None:
            hit &= ~keep[1:-1, :-2]
        hits = list(zip(*np.where(hit)))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]




# ---- the sky and the first stars

def sky(T, stops, glow):
    """The dusk sky on id_dusk from (row, step) stops, warmer toward the last light low over the canyon's far end: glow (column, row, reach, lift)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    gx, gy, reach, lift = glow
    s = s + lift * np.exp(-((XX - gx) / reach) ** 2 - ((YY - gy) / (0.5 * reach)) ** 2)
    T.put(YY < N, 'id_dusk', whole(np.clip(s, 0, 10), 4))


def star_alpha(star, p):
    """How far a star is out at pose p (0..1, in fifths): a still star always the same; a star coming out rises and sinks smoothly once a loop from its own phase."""
    x, y, kind = star
    if isinstance(kind, str):
        return 1.0 if kind == 'bright' else 0.6
    a = 0.5 - 0.5 * np.cos(2 * np.pi * (p / BEATS - kind))
    return np.round(a * 5) / 5


def stars(im, art, p, sky_mask):
    """Lay the stars over the sky: each one pixel of star cream mixed into the sky by how far it is out; none where the sky is hidden."""
    star = colours('id_night', np.full((N, N), 9.2))
    for st in STARS[art]:
        x, y, _ = st
        if not sky_mask[y, x]:
            continue
        a = star_alpha(st, p)
        im[y, x] = im[y, x] * (1 - a * 0.85) + star[y, x] * a * 0.85
    return im


# ---- the canyon

def wall(T, pts, foot, step, ramp, rim=None, tips=None, seed=1):
    """A canyon wall seen broadside from its own skyline through (column, row) points down to the row `foot`: a soft lit lip along the skyline, darker folds lower down; `tips`: (spacing, height) for a
    ragged edge of single pine tops standing up from the skyline."""
    rng = np.random.default_rng(seed)
    sk = curve(pts, XX[0]) + 0.6 * (vn(XX[0], 0 * XX[0], 2.5, seed) - 0.5)
    line = sk.copy()
    if tips:
        gap, h = tips
        x = rng.random() * gap
        while x < N + 2:
            hh = h * (0.6 + 0.6 * rng.random())
            for c in range(N):
                d = abs(c - x)
                if d <= 1.4:
                    line[c] = min(line[c], sk[int(min(N - 1, max(0, x)))] - hh * (1 - d / 1.6))
            x += gap * (0.7 + 0.7 * rng.random())
    on = (YY >= np.round(line)[None, :]) & (YY <= foot)
    fold = vn(XX * 0.8, YY * 1.4, 3.0, seed + 3)
    s = step - 0.6 * (fold > 0.62) + 0.4 * (fold < 0.3)
    T.put(on, ramp, whole(s, 4 if ramp in FINE else 2))
    if rim is not None:
        T.put(on & (YY <= np.round(line)[None, :]), ramp, rim)
    return on


def looped(f, p, speed):
    """A field drifting `speed` pixels a pose that comes back to itself after one loop: two copies a loop apart, crossfaded across it."""
    w = p / BEATS
    return (1 - w) * f(speed * p) + w * f(speed * (p - BEATS))


def river(T, art, p, on):
    """The cold river across the view: dark under the far bank where the forest is mirrored, then the dusk's glow mirrored in level broken bands on every second row, drifting slowly down-river to the
    left."""
    r0, r1 = PLAN[art]['river']
    rows = on
    q = (YY - r0) / max(1, r1 - r0)
    base = np.where(YY <= r0 + 1, 1.0, 2.6 + 0.8 * q)
    n = looped(lambda s: vn((XX + s) / 1.0, YY * 3.0, 3.2, 17), p, 0.5)
    band = (n > 0.6) & (YY > r0 + 1) & ((YY - r0) % 2 == 0)
    glow = np.exp(-((XX - PLAN[art]['glow'][0] - 20) / 40.0) ** 2)
    step = np.where(band, 3.8 + 1.6 * glow, base)
    T.put(rows, 'id_creek_river', whole(step, 4))


def bank(T, art):
    """Our bank of the river below it: dark wet ground and gravel, a little lilac on the stones that face the sky."""
    r1 = PLAN[art]['river'][1]
    on = YY > r1
    g = vn(XX * 1.2, YY * 1.6, 1.6, 23)
    T.put(on, 'id_creek_stone', whole(2.6 + 1.2 * (g > 0.62) - 0.6 * (g < 0.3) - 0.4 * (YY > 58), 2))


def outcrop(T, art):
    """The dark rock ledge on our bank that the spring comes out of: a broken mass stepped in ledges, each ledge's top caught in lilac with shade under its lip, the sky-facing top and the river-facing
    edge lighter; the rock under the spring darker where it is wet, with an irregular glint of sheen on it."""
    P = PLAN[art]
    on = poly(P['outcrop'])
    top = np.where(on.any(0), np.argmax(on, 0), N)[None, :]
    right = np.where(on.any(1), N - 1 - np.argmax(on[:, ::-1], 1), -1)[:, None]
    blocks = vn(XX / 1.0, YY / 2.0, 2.8, 29)
    s = 1.6 + 0.6 * (blocks > 0.62) - 0.4 * (blocks < 0.3)
    ledge = np.round(top + 6 + 2.0 * vn(XX, 0 * XX, 4.0, 31))
    for k in range(3):
        row = ledge + 6 * k + (k == 2)
        s = np.where(YY == row, 3.0, np.where(YY == row + 1, 1.0, s))
    s = np.where(YY <= top + 1, 4.0, s)
    s = np.where((XX >= right - 1) & (YY > top + 1), np.maximum(s, 2.6), s)
    x0, y0, y1, _ = P['fall']
    wet = (XX >= x0 - 2) & (XX <= x0 + 1) & (YY >= y0 - 1) & (YY <= y1 + 1)
    s = np.where(wet, 0.8, s)
    sheen = wet & (vn(XX * 1.7, YY * 1.3, 2.0, 53) > 0.55) & (YY > y0)
    s = np.where(sheen, 2.0, s)                                       # the wet rock under the lip, glinting here and there
    T.put(on, 'id_creek_stone', whole(s, 2))
    return on


# ---- the spring's fall and the pool

def fall(T, art, p):
    """The hot spring's fall from a dark notch under the ledge's lip: one 1 px thread that leaves the lip and drops into the pool in a single short curve, as poured water does, brighter beads running
    down it a row a pose four rows apart; where it meets the water a small ring of pale ripples, its two sides brightening in turn every four poses."""
    x0, y0, y1, dx = PLAN[art]['fall']
    T.dot(x0, y0 - 1, 'id_creek_stone', 0.4)
    T.dot(x0 + 1, y0 - 1, 'id_creek_stone', 0.4)
    last = x0
    for y in range(y0, y1 + 1):
        t = (y - y0) / max(1, y1 - y0)
        x = int(round(x0 + dx * t ** 0.4))
        bead = (y - p) % 4 == 0
        for c in range(min(last + 1, x), x + 1):                       # no gaps: the thread steps across where the curve runs flat
            T.dot(c, y, 'id_creek_steam', (3.6 if c < x else 4.6) + (1.8 if bead and c == x else 0))
        last = x
    xl = int(round(x0 + dx))
    side = (p // 4) % 2
    for ddx, ddy, lit in ((-1, 0, side == 0), (1, 0, side == 1), (-2, 1, False), (2, 1, False), (0, 1, True)):
        T.dot(xl + ddx, y1 + ddy, 'id_creek_pool', 7.0 if lit else 5.8)


def pool(T, art):
    """The rock pool on the bank where the spring lands, with the river just beyond: an ellipse of level warm water held by a ring of rounded stones, thin at the far rim and larger toward us, each stone
    lit lilac on its upper face with a dark joint beside it; the water a dusky green-teal with the sky's glow lying on it in broken pale strokes. Returns the water's mask."""
    cx, cy, a, b = PLAN[art]['pool']
    u, v = (XX - cx) / a, (YY - cy) / b
    d = np.sqrt(u ** 2 + v ** 2)
    ang = np.arctan2(v, u)
    near = np.clip(np.sin(ang), 0, 1)                                 # 0 at the far rim .. 1 at the near rim
    thick = (1.6 + 2.6 * near) / b
    band = (d >= 1) & (d < 1 + thick)
    water = d < 1
    widths = [3.1, 2.4, 3.7, 2.7, 3.3, 2.2, 4.0, 2.8, 2.6, 3.5, 3.0, 2.3, 3.6, 2.7, 3.2, 2.5, 3.9, 2.9, 2.6, 3.4, 2.8, 3.6]
    edges = np.cumsum([0.0] + widths)
    edges = edges / edges[-1] * 2 * np.pi - np.pi
    idx = np.clip(np.searchsorted(edges, ang) - 1, 0, len(widths) - 1)
    frac = (ang - edges[idx]) / (edges[idx + 1] - edges[idx])
    rad = (d - 1) / thick
    joint = (frac < 0.1) | (rad > 0.86)
    s = np.where(rad < 0.45, 5.0, 3.2) + 0.6 * (idx % 3 == 0) - 0.6 * (frac > 0.75)
    T.put(band, 'id_creek_stone', whole(s, 2))
    T.put(band & joint, 'id_creek_stone', 1.0 + 1.0 * (near < 0.2))
    ws = 4.2 + 1.0 * (v < -0.45) - 0.6 * (v > 0.5)
    sheen = (np.abs(v + 0.15) < 0.16) & (vn(XX / 1.0, YY * 4.0, 2.6, 37) > 0.55)
    T.put(water, 'id_creek_pool', whole(np.where(sheen, 5.8, ws), 2))
    return water


# ---- the bathers: shoulders and heads above the water at the pool's far edge, in plain swimwear

# h hair, H hair caught by the sky, z skin, s skin lit from the west, c swim top, n the river beyond showing through; each bather's last row sits on the waterline
DEEP = dict(h=('id_fur', 0.8), H=('id_creek_steam', 3.4), z=('id_skin', 2.8), s=('id_skin', 3.6), c=('id_red', 4.4))
TAN = dict(h=('id_fur', 3.0), H=('id_fur', 4.6), z=('id_skin', 5.4), s=('id_skin', 6.8), c=('id_teal', 3.6))
# the first bather from behind: a knot of hair on top, a round head rimmed in cool sky light along its top and west side, one ear and the neck in her own brown
BACK_DEEP = ['..HH..',
             '..hh..',
             '.HHhh.',
             '.Hhhhz',
             '..hhh.',
             '..zz..',
             'szcczz']
# the second bather: from behind, and turned toward the first in profile, forehead, nose and chin one clean edge of skin with the hair behind
BACK_TAN = ['.HHH..',
            '.hhhh.',
            '.hhhh.',
            '.hhhh.',
            '..zz..',
            'szcczz']
TURNED_TAN = ['.HHH..',
              '.shhh.',
              'sshhh.',
              '.shhh.',
              '..zz..',
              'szcczz']
BATHERS = {
    True: [dict(x=22, ink=DEEP, rows={'back': BACK_DEEP}),
           dict(x=34, ink=TAN, rows={'back': BACK_TAN, 'turned': TURNED_TAN})],
    False: [dict(x=20, ink=DEEP, rows={'back': BACK_DEEP[:1] + BACK_DEEP[2:]}),
            dict(x=32, ink=TAN, rows={'back': BACK_TAN[:3] + BACK_TAN[4:], 'turned': TURNED_TAN[:3] + TURNED_TAN[4:]})],
}


def bathers(T, art, p):
    """The two bathers at the pool's far edge, only shoulders and heads above the water: the first seen from behind, looking out over the river; the second turned toward the first for most of the loop
    and looking out with them for ten poses. A pale 1 px ripple on the water each side of each."""
    wl = PLAN[art]['waterline']
    for i, b in enumerate(BATHERS[art]):
        pose = 'turned' if i == 1 and not (12 <= p < 22) else 'back'
        rows = b['rows'][pose]
        T.sprite(rows, b['x'], wl - 1, b['ink'])
        w = len(rows[0])
        T.dot(b['x'] - 1, wl, 'id_creek_pool', 5.2)
        T.dot(b['x'] + w, wl, 'id_creek_pool', 5.2)


# ---- the pines on the bank

def pine(T, x, foot, top, seed, half):
    """A pine standing on the bank, its trunk down to the ground: a narrow spire of short drooping boughs, each bough wider at its foot than its top, its tips hanging a row low, now and then a row of
    bare trunk between boughs; the west edge of each bough caught faintly by the last light; under the lowest boughs the bare trunk for three rows to a dark root on the ground."""
    rng = np.random.default_rng(seed)
    low = foot - 4
    T.put((XX >= x) & (XX <= x + 1) & (YY >= top) & (YY <= foot), 'id_fur', 0.6)
    T.dot(x - 1, foot, 'id_fur', 0.4)
    T.dot(x + 2, foot, 'id_fur', 0.4)
    y = top
    while y <= low:
        th = 2 + int(rng.random() < 0.6)
        t = (y - top) / max(1, low - top)
        reach = half * (0.15 + 0.85 * t ** 0.8)
        lean = rng.random() - 0.5
        for j in range(th):
            yy = y + j
            if yy > low:
                break
            w = reach * (0.35 + 0.65 * (j + 1) / th)
            L, R = int(round(x + 0.5 - w + lean)), int(round(x + 0.5 + w + lean))
            for c in range(L, R + 1):
                T.dot(c, yy, 'id_lodgepole', 2.2 if c == L else 0.8)
            if j == th - 1 and reach > 1.5:
                T.dot(L - 1, yy + 1, 'id_lodgepole', 1.6)
                T.dot(R + 1, yy + 1, 'id_lodgepole', 0.8)
        y += th + (1 if (rng.random() < 0.35 and t < 0.75) else 0)
    T.dot(x, top - 1, 'id_lodgepole', 1.4)


# ---- the steam

def steam(art, p, open_river):
    """The steam as a veil in five fixed levels: soft plumes that leave the warm water and the fall's foot, rise and lean to the right as they thin, and one level band that spreads over the cold river;
    the grain in them rises and drifts right slowly and comes back to itself once a loop. On the face it stays below row 29."""
    P = PLAN[art]
    a = np.zeros((N, N))
    for x0, y0, height, lean, w0, strength in P['steam']:
        h = np.clip((y0 - YY) / height, 0, 1)
        centre = x0 + lean * h ** 1.4
        w = w0 + 0.36 * np.maximum(0, y0 - YY)
        fade = np.clip((y0 + 1 - YY) / 2.5, 0, 1) * (1 - h) ** 1.3
        a = np.maximum(a, strength * fade * np.exp(-((XX - centre) / w) ** 2))
    r0, r1 = P['river']
    a = np.maximum(a, P['riverhaze'] * np.exp(-((YY - (r0 + 2)) / 2.4) ** 2) * np.clip((XX - 10) / 12, 0, 1) * open_river)
    grain = looped(lambda s: vn((XX - s) / 1.6, (YY + 0.6 * s) * 1.8, 5.0, 43), p, 0.3)
    a = a * (0.4 + 0.9 * grain)
    if not art:
        a = a * np.where(XX < 10, 1.0, np.clip((YY - 29) / 5.0, 0, 1))
    return np.clip(np.round(a * 5) / 5, 0, 0.8) * 0.8


# ---- the picture

PLAN = {
    True: dict(sky=[(0, 2.0), (10, 3.0), (20, 4.0), (28, 5.2), (34, 6.2)], glow=(-6, 28, 30.0, 1.6),
               ridge=[(-2, 19), (8, 17.4), (18, 19.4), (26, 22.6), (34, 25)], wall=[(-2, 25), (10, 24), (20, 22), (32, 18), (44, 14), (56, 11), (66, 10)],
               river=(35, 43), outcrop=[(-1, 64), (-1, 29), (3, 27.6), (7.6, 28.4), (11.6, 30.4), (13.0, 33.0), (12.6, 37), (14.2, 42), (15.4, 47), (16.5, 64)],
               fall=(9, 44, 50, 4.0), pool=(28, 50.5, 16.5, 5.6), waterline=46,
               pines=[(54, 56, 9, 4, 6.0), (61, 54, 15, 9, 4.2), (47, 47, 31, 13, 2.2)],
               steam=[(16, 49, 16, 9, 1.4, 0.6), (29, 46, 22, 16, 1.2, 0.75), (41, 47, 18, 12, 1.6, 0.8)], riverhaze=0.35),
    False: dict(sky=[(0, 2.0), (8, 2.6), (20, 3.4), (26, 4.2), (36, 5.4)], glow=(-6, 32, 28.0, 1.2),
                ridge=[(-2, 29.6), (8, 28.4), (18, 30.0), (26, 33), (34, 35)], wall=[(-2, 34), (12, 33), (24, 31), (36, 28), (46, 25), (56, 22), (66, 21)],
                river=(39, 47), outcrop=[(-1, 64), (-1, 30), (3, 29.0), (7.0, 30.0), (9.6, 32.4), (10.4, 36), (10.2, 40), (11.6, 46), (12.4, 52), (13.5, 64)],
                fall=(7, 47, 54, 5.5), pool=(27, 54.5, 16.0, 5.0), waterline=50,
                pines=[(57, 61, 10, 4, 4.4), (62, 59, 17, 9, 3.0)],
                steam=[(13, 53, 16, 8, 1.4, 0.6), (27, 50, 20, 12, 1.2, 0.75), (39, 51, 18, 12, 1.6, 0.8)], riverhaze=0.3),
}
# the stars by version: (column, row, kind): 'bright' or 'dim' still, or a phase (0..1) when it comes out once a loop; placed by hand and nudged until no three within 22 px lie within a pixel of one line, so none makes a belt, a cross or a
# constellation; on the face the changing ones keep to the side columns and none sits behind the text
STARS = {
    True: [(4, 2, 'bright'), (11, 7, 0.1), (21, 1, 'dim'), (32, 9, 0.35), (33, 1, 'dim'), (47, 2, 0.6), (6, 12, 0.8), (15, 12, 'dim'), (37, 9, 0.22), (54, 1, 'bright'), (28, 14, 0.5), (36, 18, 0.9), (1, 9, 'dim'), (50, 4, 0.7), (9, 18, 0.45)],
    False: [(3, 3, 0.1), (5, 7, 0.55), (0, 20, 0.8), (3, 24, 0.3), (10, 4, 'dim'), (51, 1, 'dim'), (31, 1, 'dim'), (46, 27, 'dim'), (15, 27, 'bright'), (22, 26, 'dim'), (58, 3, 0.65), (61, 12, 0.9)],
}

STILL = {}


def still(art):
    """The still picture: sky, far ridge, the canyon wall, the river's bed (laid again each pose), our bank, the ledge, the pool, the pines; with the sky's mask."""
    if art in STILL:
        return STILL[art]
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], P['glow'])
    sky_mask = np.ones((N, N), bool)
    sky_mask &= ~wall(T, P['ridge'], P['river'][0] - 1, 3.4, 'id_creek_ridge', rim=4.4, seed=3)
    sky_mask &= ~wall(T, P['wall'], P['river'][0] - 1, 2.2, 'id_creek_ridge', rim=3.2, tips=(2.6, 2.6), seed=5)
    river(T, art, 0, (YY >= P['river'][0]) & (YY <= P['river'][1]))
    bank(T, art)
    outcrop(T, art)
    pool(T, art)
    for x, foot, top, seed, half in P['pines']:
        pine(T, x, foot, top, seed, half)
    sky_mask &= T.name == T.index('id_dusk')
    uncross(T)
    STILL[art] = (T, sky_mask)
    return STILL[art]


def frame_at(p, art):
    T0, sky_mask = still(art)
    T = T0.copy()
    river(T, art, p, T0.name == T0.index('id_creek_river'))
    fall(T, art, p)
    bathers(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    im = stars(im, art, p, sky_mask)
    a = steam(art, p, T0.name == T0.index('id_creek_river'))[..., None]
    im = im * (1 - a) + colours('id_creek_steam', np.full((N, N), 6.0)) * a
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'steam')


if __name__ == '__main__':
    # the sky behind the face's text: id_dusk at step 4.8 or less is safe behind the light pair
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT_LIGHT for n, v in SAFE_LIGHT.items() for i in range(0, round(v * 10) + 1)) >= 4.55
    skies = {'creek dusk': [(y, pk.shade('id_dusk', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
