"""acadia-cadillac-sunrise: the first sun on the pink granite of Cadillac Mountain, for the Maine series on a 64x64 LED panel.

The picture. From the bare summit we look down on the sea: a red-gold sun has just left its level horizon, and its broken path runs across blue water and silver fog. Humped spruce islands, each with a long
slope and one steep end, lie scattered in the fog, smaller with distance, and the wooded shore at the mountain's foot is a belt of tiny crowns. Near us are long straight-edged slabs of pink granite with slanting
cracks, lichen, blueberry tufts and a stunted spruce. Two people sit close under one blanket, a child points at the sun and someone in a yellow jacket and knit cap holds a steaming cup.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The sun shines and the child points; a low cloud slides over the lower half of the disc, the light goes red and draws back off the rock,
the child's arm sinks and the cup goes up; the cloud draws back, the light climbs the slabs again from the lower left and catches each shoulder, and the child's arm goes up. The sun stays at one height: a sun that
rose and then sank to close the loop would look false. The fog slides three pixels to the right and back.

The face. The horizon lies sixteen rows lower, with its own islands, and plain sky behind the text. Nothing at x 10-54 above row 28 changes.

Helpers. Tones, poly, uncross, inks, sky, vn, colours and beat are the opener's (lobster_boat_dawn.py). Own: isle, coast (a forest seen from far above), fog, path (light on sea and fog), bank (a low cloud), slabs with
FACETS and CRACKS (each facet a hand-laid polygon with its step in shade and the steps full sun adds), people, shadows, steam."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'acadia-cadillac-sunrise'
FRAMES, SPEED = 48, 200
META = {"title": "Cadillac Mountain", "category": "nature",
        "description": "The first sun reaches the pink granite of Cadillac Mountain in Maine, spruce islands scattered in silver fog far below, as a few people wrapped in blankets watch. "
                       "#maine #acadia #pixelart"}
TEXT = ('#0C2450', '#5C0A2A')         # the series' dark pair, for pale skies
TEXT_MIN_LUMA = 0.302

# The series' ramps used here (from lobster_boat_dawn.py), and this picture's own: shadow .. full light, 11 steps (0-10).

pk.register_ramps({
    # sunrise sky: salt blue (0-2), pale blue (3-4), rose (5-6), peach (7-8), butter yellow (9-10)
    'me_sunrise': pk.make_ramp(['#3F7CC6', '#74AAE2', '#B0CDEC', '#F4C6D0', '#FFCBA2', '#FFE99C']),
    # silver fog: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'me_fog': pk.make_ramp(['#6C8CC0', '#94AED4', '#B8CAE4', '#D6E0EE', '#F0EEF2', '#FFFAEE']),
    # pink granite: violet shade (0-2), mauve (3-4), rose (5-6), pink granite (7-8), sunlit (9-10)
    'me_granite': pk.make_ramp(['#3A3464', '#6C5486', '#A87896', '#DCA09E', '#F8C8B0', '#FFEAD4']),
    # spruce: ink blue (0-1), blue spruce (2-3), spruce green (4-5), light green (6-7), sunlit tips (8-10)
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    # fern, meadow and blueberry leaf: blue shade (0-1), blue green (2-3), fern green (4-5), fresh green (6-7), sunlit (8-10)
    'me_meadow': pk.make_ramp(['#103250', '#175C5C', '#2E8C5C', '#6CBA68', '#BCDC84', '#FAF4B4']),
    # ripe blueberries, and denim or any blue cloth: ink (0-1), deep blue (2-3), blue (4-5), powder blue (6-8), bloom (9-10)
    'me_berry': pk.make_ramp(['#161C4A', '#2A3A80', '#4860B4', '#7C94D6', '#B4C8EE', '#EEF0FA']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'me_wood': pk.make_ramp(['#2A1C44', '#5C3852', '#94624E', '#C8945C', '#F0C88C', '#FFEECA']),
    # red and coral paint: wine (0-1), dark red (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'me_red': pk.make_ramp(['#3A0E34', '#7C1A3C', '#C42C34', '#F0543E', '#FF9A78', '#FFDCC0']),
    # teal paint of boats and buoys, and green cloth: navy (0-1), deep teal (2-3), teal (4-5), aqua (6-7), pale (8-10)
    'me_teal': pk.make_ramp(['#0A2444', '#0E4C66', '#127C84', '#36AEA4', '#8CDCC8', '#E8FAEC']),
    # oilskins, orange and yellow paint, yellow trap wire, warm cloth: wine (0-1), rust (2-3), orange (4-5), amber (6), yellow (7-8), pale (9-10)
    'me_oilskin': pk.make_ramp(['#4E1A3A', '#A83428', '#EE6A1C', '#FFA81C', '#FFDC48', '#FFF6B0']),
    # sail canvas: violet shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'me_canvas': pk.make_ramp(['#5A5C96', '#8C88B8', '#C4B4CC', '#EED2C4', '#FFEACC', '#FFFBEE']),
    # moose, beaver, dark fur and hair: ink (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'me_moose': pk.make_ramp(['#1A1230', '#3E2438', '#6E4440', '#A46E4E', '#D6A678', '#FAE0B8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'me_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # the bay from high above: deep blue (0-2), salt blue (3-4), pale blue (5-6), rose (7-8), butter (9-10)
    'me_cadillac_sea': pk.make_ramp(['#20509A', '#3E78C0', '#74A6DE', '#B0CCEC', '#F8C8C4', '#FFE4A4']),
    # the sun and its light on the water: dull rose behind cloud (0-3), coral (4-5), red gold (6-7), gold (8-10)
    'me_cadillac_sun': pk.make_ramp(['#E890A0', '#F48484', '#FF6A48', '#FF8A2C', '#FFB83C', '#FFE684']),
    # spruce islands far below: ink blue (0-2), blue spruce (3-5), haze (6-10)
    'me_cadillac_isle': pk.make_ramp(['#0C2A4A', '#154456', '#2A6468', '#4E82A0', '#84A8D4', '#B4C8E6']),
    # lichen on the rock: slate (0-3), grey green (4-6), pale mint (7-10)
    'me_cadillac_lichen': pk.make_ramp(['#4A5078', '#7488A0', '#A4BCB4', '#D0DCC0', '#EEF2D4']),
})
FINE = ('me_sunrise', 'me_cadillac_sea')          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='me_sunrise'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


PLAN = {
    True: dict(top=21, sun=(15.5, 11), dy=0, sky=[(0, 0.0), (4, 0.75), (8, 2.25), (12, 4.5), (15, 6.5), (18, 8.25), (20, 9.25)]),
    False: dict(top=37, sun=(13.5, 28), dy=8, sky=[(0, 1.3), (12, 1.5), (20, 2.0), (25, 3.0), (29, 5.0), (32, 7.0), (35, 8.75), (37, 9.5)]),
}


# the sun's disc: half its width in every row; the last rows are still under the horizon
DISC = {True: [3, 4, 5, 6, 6, 6, 6, 6, 6, 5], False: [2, 4, 4, 5, 5, 5, 5, 4, 4, 2]}


def light_at(p):
    """How much of the sun is free of the cloud at pose p, 0 to 1: full at the loop's join, least about a third of the way through."""
    return float(1 - ease((p - 5) / 8.0) + ease((p - 16) / 11.0))


def front(p):
    """Where the edge of the sunlight stands on the rock, as a distance up from its lower left corner."""
    return -18 + 116.0 * float(np.clip(1 - ease((p - 5) / 9.0) + ease((p - 15) / 14.0), 0, 1))


# ---- the far picture

# the cloud: (columns back from its leading end, rows above the horizon of its top); it runs off the panel to the left
BANK = [(0, 2), (2, 3), (4, 3), (5, 4), (7, 5), (10, 5), (11, 4), (14, 4), (15, 5), (17, 6), (20, 6), (22, 5), (25, 5), (26, 4), (29, 5), (40, 5)]


def bank(T, top, sx, p):
    """A low bank of cloud beside the sun: it slides over the lower half of the disc and draws back, so the light dims softly. Flat heaps in lilac with a rose crest, a broken base, and clear sky under it, so that
    it is never a far mountain."""
    lead = int(round(4 + (sx + 10.5) * (1 - light_at(p))))
    for x in range(lead + 1):
        tall = int(round(np.interp(lead - x, [a for a, _ in BANK], [b for _, b in BANK])))
        for j in range(2, tall + 1):
            if j > 2 or (lead - x) % 9 not in (0, 1, 2, 5):
                T.dot(x, top - j, 'me_canvas', 5.5 if j == tall else 4.5 if j == tall - 1 else 3.5)


def bay(T, top, p):
    """The sea far below: one level row for a horizon, paler toward it, plain and calm, as it looks from a mountain."""
    q = YY - top
    s = np.interp(q, [0, 1, 4, 10, 20, 34], [5.0, 4.25, 3.5, 2.75, 2.0, 1.5])
    T.put(q >= 0, 'me_cadillac_sea', whole(s, 2))


# the sun's path: (rows below the horizon, [(first column from the sun, length), ...], step of the sun's ramp)
PATH = [(1, [(-5, 3), (1, 4)], 8.2), (2, [(-2, 4)], 8.6), (4, [(-4, 7)], 8.2), (5, [(2, 3)], 7.4), (7, [(-2, 5)], 8.2), (9, [(-1, 4)], 7.6), (10, [(-4, 3)], 7.2), (12, [(-2, 5)], 8.0), (14, [(0, 3)], 7.4),
        (15, [(-4, 4)], 7.6), (17, [(-1, 4)], 7.6), (20, [(-2, 3)], 7.2)]


def path(im, top, x, p, clear):
    """The sun's broken path on sea and fog, in its own red gold; each dash swells and dims by half a step once a loop, and all of it sinks with the light."""
    up = light_at(p)
    for i, (r, marks, step) in enumerate(PATH):
        for j, (a, n) in enumerate(marks):
            glim = 0.5 * math.sin(2 * math.pi * (p / BEATS + 0.31 * i + 0.43 * j))
            for q in range(x + a, x + a + n):
                if not clear[top + r, q]:
                    w = 0.9 if q not in (x + a, x + a + n - 1) else 0.6
                    im[top + r, q] = im[top + r, q] * (1 - w) + w * colours('me_cadillac_sun', whole(step + glim - 4.0 * (1 - up), 2))


# the islands: (column of the steep end, row of the waterline below the horizon, length, height, haze)
ISLES = {True: [(32, 2, 6, 1.4, 5.8), (46, 3, 8, 2.0, 5.2), (64, 2, 9, 1.8, 5.6), (8, 4, 9, 2.2, 5.0), (32, 7, 9, 3.0, 3.4), (54, 8, 11, 3.8, 3.2), (9, 11, 10, 4.0, 2.4), (33, 14, 12, 5.0, 1.6)],
         False: [(32, 2, 7, 1.6, 5.6), (42, 1, 6, 1.0, 6.0), (7, 4, 9, 2.2, 4.8), (39, 5, 9, 2.8, 3.8), (25, 9, 9, 3.9, 2.6), (6, 12, 10, 4.4, 2.0)]}


def isle(T, x1, foot, long, tall, haze, seed):
    """A spruce island seen from above: a long slope rising from the left, a hump near its right end and a steep side there, with a sliver of pale cliff. Returns the rows of
    it that stand clear of the fog."""
    clear = np.zeros((N, N), bool)
    for x in range(x1 - long + 1, x1 + 1):
        u = (x - (x1 - long)) / long
        up = np.interp(u, [0, 0.15, 0.4, 0.62, 0.85, 1.0], [0.1, 0.3, 0.62, 1.0, 0.95, 0.5]) * tall
        up = max(1, int(round(up + (0.9 * float(_hash(float(x // 3), 1.0, seed)) - 0.45) * (tall > 3.0))))
        for j in range(0, up):
            lit = 1.3 if j == up - 1 and u < 0.75 else 0.5 if (x + j) % 3 == 0 and j > 0 else 0
            T.dot(x, foot - j, 'me_cadillac_isle', haze + lit * (0.5 if haze > 4 else 1) - 0.4 * (j <= 0))
            if 0 <= x < N:
                clear[foot - j, x] = True
        if tall > 2.5 and x == x1:
            for j in range(0, up - 1):
                T.dot(x, foot - j, 'me_granite', 4.5)
    return clear


def coast(T, top):
    """The wooded shore at the mountain's foot, far below the summit: rows of small crowns in blue haze, its edge wandering."""
    edge = np.round(np.interp(XX, [0, 6, 13, 19, 27, 34, 42], [top + 24, top + 21, top + 23, top + 20.5, top + 20, top + 18, top + 18]))
    on = (YY >= edge) & (XX < 48)
    T.put(on, 'me_cadillac_isle', 3.0)
    for j, y in enumerate(range(top + 17, N, 2)):                               # crowns three or four pixels wide, each rank over the gaps of the one behind
        x = -2 + (j % 2) * 2
        i = 0
        while x < 48:
            wide = 3 + int(_hash(float(i), float(j), 8) > 0.55)
            tone = 4.6 - 0.14 * (y - top - 17) + 0.8 * (float(_hash(float(i), float(j), 9)) - 0.5)
            for q in range(wide):
                for r in range(3):
                    c, yy = x + q, y + r
                    if 0 <= c < 48 and yy < N and (on[yy, c] or (r == 0 and 0 < q < wide - 1 and on[min(63, yy + 1), c])) and not (r == 0 and q in (0, wide - 1)):
                        T.dot(c, yy, 'me_cadillac_isle', whole(tone + (1.0 if r == 0 else 0.3 if q == 0 else -0.8 if q == wide - 1 else 0), 2))
                        on[yy, c] = True
            x += wide
            i += 1
    return on


def fog(im, top, p, clear, shore):
    """Silver fog between the islands: one field of thickness in long soft banks, in five strengths, each bank pearl along its crest and lilac blue below, sliding a little to the right and back. The islands'
    heads stand clear of it, and it thins out behind the people."""
    q = YY - top
    slide = 3.0 * math.sin(2 * math.pi * p / BEATS)

    def body(y):
        return vn((XX - slide) / 17.0, y / 4.6, 1.0, 21) + 0.24 * (vn((XX - slide) / 5.0, y / 1.4, 1.0, 22) - 0.5)
    a = np.clip((body(YY) - 0.42) * 3.4, 0, 1) * np.interp(q, [0, 2, 5, 24, 34], [0, 0.4, 1, 1, 0.6])
    a = a * np.interp(XX + 0.5 * q, [42, 52], [1, 0.45])
    a = np.where(clear, 0.10 * a, np.where(shore, 0, a))
    a = np.where(np.roll(shore, -1, axis=0) | np.roll(shore, -2, axis=0), 0.4 * a, a)                # it thins out along the shore
    a = np.round(a * 5) / 5 * 0.84
    rise = body(YY) - body(YY - 1.6)
    tint = colours('me_fog', whole(np.clip(5.0 + 7.5 * rise + np.interp(q, [0, 8], [1, 0]), 3.0, 8.5), 1))
    im[:] = np.where((q >= 1)[..., None], im * (1 - a[..., None]) + tint * a[..., None], im)


# ---- the summit

# the slabs by hand: corners (column, row of the art version), step in shade, steps that full sun adds. Tops lean back, fronts face us in blue shade, left ends face the sun
TOP, FRONT, END = (3.7, 2.8), (1.8, 0.9), (4.0, 4.4)
FACETS = [
    ([(4, 55), (19, 50), (24, 52), (64, 50), (64, 64), (47, 64), (44, 61.6), (27, 60.6), (9, 61.4)], *TOP),
    ([(30, 57.4), (43, 57), (64, 52.4), (64, 57), (52, 60), (45, 61.6), (36, 61)], 4.2, 2.3),
    ([(4, 55), (9, 61.4), (9, 64), (3, 64)], *END),
    ([(9, 61.4), (27, 60.6), (44, 61.6), (47, 64), (47, 70), (9, 70)], *FRONT),
    ([(20, 45.5), (30, 44), (41, 43), (64, 43), (64, 51), (40, 53), (38.6, 51), (24, 52)], *TOP),
    ([(33, 44.4), (41, 45.6), (44, 48.6), (64, 46.6), (64, 48.6), (41, 51.4), (36, 51)], 3.5, 3.0),
    ([(20, 45.5), (24, 52), (24, 57), (19, 51)], *END),
    ([(24, 52), (38.6, 51), (40, 53), (64, 51), (64, 52.4), (43, 57), (24, 57.6)], *FRONT),
    ([(33, 51.4), (38.6, 51), (40, 53), (47, 52.4), (43, 57), (30, 57.4)], 2.7, 1.2),
    ([(41, 37), (49, 36), (50, 34.6), (64, 33), (64, 40), (56, 40.6), (55, 42.4), (44, 43)], *TOP),
    ([(50, 34.6), (64, 33), (64, 36), (57, 37.5), (52, 40.5)], 4.2, 2.3),
    ([(41, 37), (44, 43), (44, 49), (40, 45)], *END),
    ([(44, 43), (55, 42.4), (56, 40.6), (64, 40), (64, 46), (44, 48)], *FRONT),
    ([(50, 43), (55, 42.4), (56, 40.6), (59, 40.6), (57, 46.6), (49, 47.4)], 2.8, 1.2),
]
# cracks: corners of each broken line; none runs on from one slab to the next in the same column
CRACKS = [[(48, 38), (51, 40), (50, 42)], [(58, 36), (61, 39)], [(48, 44), (49, 48)], [(60, 42), (58, 45), (59, 47)], [(26, 46), (30, 48), (29, 51)], [(46, 49), (52, 50), (57, 49)], [(28, 53), (27, 56)], [(41, 53), (42, 55)],
          [(14, 55), (21, 58), (19, 60)], [(50, 57), (56, 60), (55, 63)], [(34, 59), (40, 60)]]
LICHEN = [(60, 35, 3), (52, 38, 2), (45, 50, 3), (46, 51, 2), (14, 56, 3), (15, 57, 2), (33, 59, 2), (44, 58, 4), (45, 59, 2), (24, 59, 2)]


def slabs(T, G, dy):
    """The summit's bare granite: long low steps with straight broken edges. G takes the steps that full sunlight adds to each pixel."""
    for pts, step, gain in FACETS:
        on = poly([(x if x < 64 else 66, y + dy) for x, y in pts])
        T.put(on, 'me_granite', step)
        G[on] = gain
    tops = G >= 2.5
    for pts in CRACKS:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            for x, y in pk.line(x0, y0 + dy, x1, y1 + dy):
                if 0 <= y < N and T.step[y, x] >= 0:
                    T.dot(x, y, 'me_granite', T.step[y, x] - 1.6)
                    G[y, x] = min(G[y, x], 1.0)
    rim = tops & ~np.roll(tops, -1, axis=0) & (np.roll(T.step, -1, axis=0) >= 0)              # the brink of every slab catches most light
    rim[N - 1] = False
    T.step[rim] += 0.5
    G[rim] += 1.4
    for x, y, n in LICHEN:
        for q in range(n):
            if y + dy < N:
                T.dot(x + q, y + dy, 'me_cadillac_lichen', 4.0 + (q % 2))
                G[y + dy, x + q] = 2.5


# ---- the people: each letter is (ramp, step in shade)
INK = dict(k=('me_moose', 1.0), s=('me_skin', 6.4), b=('me_teal', 3.4), B=('me_teal', 4.4), d=('me_teal', 2.0), c=('me_oilskin', 6.6), C=('me_oilskin', 5.6), m=('me_canvas', 0.6), M=('me_berry', 1.6), y=('me_oilskin', 5.8),
           Y=('me_oilskin', 4.6), t=('me_berry', 3.4), T=('me_berry', 2.4), n=('me_berry', 1.2), w=('me_teal', 6.0), o=('me_red', 5.4), O=('me_red', 4.0), h=('me_moose', 4.4))
PAIR = ['...kkk.......',
        '..kkkkk.mm...',
        '..kkkkkmmmm..',
        '..kkkkkMMMM..',
        '...ssk.skkk..',
        '..Bbbbbbssb..',
        '.Bbbbbbbbbbb.',
        '.Bcccbbbbbbbb',
        'BbbbbccccCbbb',
        'Bbbbdbbbbbccc',
        'Bbbbbdbbbbbbb',
        'bbb.bbbbdbbbb']
CUP = {'hold': ['..ttt.', '..TTT.', '..ssk.', '..ssk.', '..yyY.', 'wwyyyY', 'wsyYyY', '..yyyY', '..yyyY', '..n.n.', '..n.n.', '.nn.n.'],
       'sip': ['..ttt.', '..TTT.', '.wssk.', '.wssk.', '.syyY.', '.yyYyY', '..YyyY', '..yyyY', '..yyyY', '..n.n.', '..n.n.', '.nn.n.']}
CHILD = {'point': ['.....hhh', '.....hhh', '.s...ssh', '..o..ssh', '...ooooO', '.....ooO', '.....ooO', '.....T.T', '.....T.T'],
         'lift': ['.....hhh', '.....hhh', '.....ssh', '.....ssh', '...ooooO', '.so..ooO', '.....ooO', '.....T.T', '.....T.T'],
         'rest': ['.....hhh', '.....hhh', '.....ssh', '.....ssh', '....oooO', '....oooO', '...o.ooO', '...s.T.T', '.....T.T']}


# a stunted spruce, pressed low by the wind, and tufts of blueberry: steps of the ramps as j (0) to s (9)
SPRUCE = ['....n......', '...onk.....', '..pnmkk....', '...nmkkkl..', '.qonllkk...', '..nomlkkkl.', 'ponmmlkkj..', '.onllkkjjkk', '..nmlkkjk..', '....WW.....']
TUFTS = [(10, 60, ['.pq..q.', 'onpomqn', 'nmEnlmE']), (37, 49, ['.q.p.', 'pnmon', 'mlElm']), (57, 51, ['..q.p..', 'qnpmoq.', 'nEmlnEm']), (28, 62, ['.qp.q', 'pnmon', 'mElnm'])]


def green(T, G, dy):
    """What grows in the cracks."""
    leaf = inks('me_meadow', E=('me_berry', 4.0))
    for x, foot, rows in TUFTS:
        T.sprite(rows, x, foot + dy, leaf)
    T.sprite(SPRUCE, 52, 58 + dy, inks('me_spruce', W=('me_wood', 2.4)))


def shadows(G, dy):
    """The people's long shadows on the rock, away from the sun: less of its light is added there."""
    for x0, x1, foot, n in ((30, 38, 48, 9), (46, 49, 40, 9), (55, 58, 39, 8)):
        on = poly([(x0, foot + dy - 1), (x1, foot + dy - 2), (x1 + n, foot + dy + 0.2 * n - 1), (x0 + n, foot + dy + 0.3 * n + 1)])
        G[on & (G > 2)] *= 0.35


def child_pose(p):
    return {7: 'lift', 8: 'rest', 25: 'lift'}.get(p, 'rest' if 8 <= p <= 24 else 'point')


def cup_pose(p):
    return 'sip' if 11 <= p <= 17 else 'hold'


# the steam: (column, row of the art version), each place white once every half loop, the lower ones first
STEAM = [(52, 31), (52, 30), (51, 29), (51, 28), (52, 27), (52, 26), (53, 25), (52, 24)]


def steam(im, p, dy):
    for i, (x, y) in enumerate(STEAM if dy == 0 else STEAM[:4]):
        w = 0.8 * max(0.0, math.sin(2 * math.pi * (2 * p / BEATS + 0.3 - 0.10 * i))) * (1 - 0.06 * i)
        if cup_pose(p) == 'sip' and i < 3:
            w = 0
        im[y + dy, x] = im[y + dy, x] * (1 - w) + w * np.array(rgb('#FFF8F0'), float)


def people(S, p, dy):
    S.sprite(CUP[cup_pose(p)], 53, 39 + dy, INK)
    S.sprite(CHILD[child_pose(p)], 41, 40 + dy, INK)
    S.sprite(PAIR, 25, 49 + dy, INK)


def scene(art, p=0):
    """The picture at pose p: the far part as colour, the near part laid over it."""
    P = PLAN[art]
    top, dy = P['top'], P['dy']
    sx, first = P['sun']
    up = light_at(p)
    T = Tones()
    sky(T, P['sky'])
    half = DISC[art]
    for j, w in enumerate(half):
        for x in range(int(sx + 0.5) - w, int(sx + 0.5) + w):
            if first + j < top:
                T.dot(x, first + j, 'me_cadillac_sun', whole(7.8 - 3.2 * j / (len(half) - 1) - 2.6 * (1 - up), 2))
    bank(T, top, sx, p)
    bay(T, top, p)
    clear = np.zeros((N, N), bool)
    for k, (x1, row, long, tall, haze) in enumerate(ISLES[art]):
        clear |= isle(T, x1, top + row, long, tall, haze, k)
    shore = coast(T, top)
    im = np.zeros((N, N, 3))
    T.lay(im)
    fog(im, top, p, clear, shore)
    path(im, top, int(sx), p, clear | shore)
    R, G = Tones(), np.zeros((N, N))
    slabs(R, G, dy)
    shadows(G, dy)
    green(R, G, dy)
    S = Tones()
    people(S, p, dy)
    on = S.step >= 0
    over(R, S)
    G[on] = 0.9
    G[on & ~np.roll(on, 1, axis=1)] = 2.2                                       # the sun's edge on shoulders and hats
    far = (XX + 1.3 * (N - 1 - YY)) * 0.8
    lit = np.clip((front(p) - far) / 34.0 + 0.5, 0, 1)
    steam(im, p, dy)
    R.lay(im, lift=whole(G * lit, 2))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'summit')


if __name__ == '__main__':
    behind = film(False)[:, 4:25, 17:46] / 255.0                                # all that the text can touch, and 2 px round it, in every frame
    assert (np.where(behind <= 0.04045, behind / 12.92, ((behind + 0.055) / 1.055) ** 2.4) @ np.array([0.2126, 0.7152, 0.0722])).min() >= TEXT_MIN_LUMA
    skies = {'sunrise': [(y, pk.shade('me_sunrise', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
