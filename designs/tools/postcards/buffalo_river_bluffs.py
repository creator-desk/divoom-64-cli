"""buffalo-river-bluffs: two canoes drift down a jade river under a towering striped limestone bluff in the Ozarks while a kingfisher dives for its breakfast; Arkansas, on a 64x64 LED panel.

The picture. A soft mid-morning in November, seen from low over the water on the inside of a bend. On the left the bluff rises sheer out of the river, its near end in shade and running off the top
of the panel; then it bends away with the river into the sun and into haze: beds of cream, buff and grey that sink with distance, corners in and out of the light, ledges, dark and rust stains that
seep from the ledges and thin out downward, small dark cedars, and copper oaks along the edge. The river is jade: dark and clear in the wall's shade, bright beyond, the wall upside down in it, broken
into level dashes. On the right a pale gravel bar curves round with copper and gold willows on it. A blue canoe with two people (red and yellow life jackets) drifts near us, a red one with one
person (teal) far off at the bluff's foot. A belted kingfisher sits on a bare limb over the water: shaggy blue-grey head, heavy bill, white collar, blue breast band.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The canoes drift down the bend, one paddler dipping the blade once and steering, the other trailing a hand; one after the
other they go in behind the willows. The kingfisher tilts its head, drops off the limb, dives, splashes, comes up with a small silver fish, flies back and swallows it; rings spread and the broken
picture in the water settles. Oak leaves come down past the wall, lie on the water and ride it.

How the loop closes. Each canoe that goes in behind the willows is followed by another just like it: the next blue one comes in past the left edge, 64 columns behind, the next red one out from behind
the fallen blocks at the wall's foot, 44 columns behind, and both are where the first ones were when the loop comes round. The two of a kind are never in view together. A leaf still on its way rides on
through the join. The kingfisher is back on its limb.

The face. Plain sky holds the clock; the shaded end of the wall climbs the left column, the sunlit wall lies below row 26, the bird beside it on the right, and nothing at x 10-54 above row 28 changes.

The place. No one bluff is meant. Along the upper Buffalo National River the walls stand some 60 m or more over the water, streaked black and grey by manganese and red and brown by iron.

Scale. One pinhole camera per version, f = 64 px a metre at 1 m, the eye 3.4 m over the water, the horizon on row 36 (art) or 44 (face). The bluff is 58 m high all along, 70 to 400 m away: its
distance at each column follows from the row of its edge (`Wall`). A canoe is 4.9 m: the near one, 18 m off, is 17 px, true; the far one, 43 m off, is 7 px and drawn 9 so that its paddler reads.
Heads are drawn about three times life size. The kingfisher, 0.33 m, is drawn 11 rows tall, true for a bird 2 m from the eye; its dive is drawn larger than its distance.

The sun is behind the camera and to the left, as in the series' opener. The ar_* ramps, the text pair, `Tones`, `poly`, `shifted`, `curve`, `vn`, `stroke` and `beat` are the opener's
(hawksbill_crag.py); ar_buffalo_jade, `Wall`, `bluff`, `rim`, `river`, `bar`, `scrub`, `near`, `shown`, `wake`, `BIRD`, `rings` and `leaves` are this picture's own."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'buffalo-river-bluffs'
FRAMES, SPEED = 48, 200
META = {"title": "Buffalo River", "category": "nature",
        "description": "Two canoes drift down a jade river under a towering striped bluff in the Ozarks, copper oak leaves on the water, while a kingfisher dives for its breakfast. "
                       "#arkansas #ozarks #pixelart"}
TEXT = ('#081640', '#4C0C2A')          # the series' dark pair, for pale morning skies

pk.register_ramps({
    'ar_day': pk.make_ramp(['#33527A', '#5880A6', '#86AAC6', '#B6CBD2', '#E8DCC0', '#FFF1D2']),
    'ar_oak': pk.make_ramp(['#26203C', '#4E2E40', '#883F34', '#C0652F', '#EA9C48', '#FFDC92']),
    'ar_hickory': pk.make_ramp(['#2A2440', '#5C3E48', '#A06C38', '#D2A038', '#F2CC64', '#FFF0B4']),
    'ar_far': pk.make_ramp(['#3E5074', '#5F7494', '#8A93A4', '#B89C90', '#DEB68E', '#F8DEB4']),
    'ar_pine': pk.make_ramp(['#0E1C2A', '#183440', '#2A5048', '#4A6E4A', '#829258', '#C6C286']),
    'ar_bark': pk.make_ramp(['#191524', '#322A36', '#544642', '#7E6854', '#B0946E', '#E6CC9C']),
    'ar_leaf': pk.make_ramp(['#2C1C2A', '#5C3230', '#965030', '#CE8038', '#F0B45C', '#FFE6A6']),
    'ar_bluff': pk.make_ramp(['#24263C', '#444860', '#6E6C76', '#A2947E', '#D8C098', '#FCEBC4']),
    'ar_stain': pk.make_ramp(['#1A1824', '#36303A', '#64463C', '#966240', '#C49260', '#EACA98']),
    'ar_lichen': pk.make_ramp(['#26323A', '#46584E', '#707E62', '#9CA67C', '#C8CC9E', '#EEECC8']),
    'ar_grass': pk.make_ramp(['#17262E', '#30483E', '#566A46', '#868C52', '#BEB674', '#ECE0AC']),
    'ar_gravel': pk.make_ramp(['#2A2E3E', '#50545E', '#7E7C7A', '#AEA490', '#D8C8A6', '#F8EACA']),
    'ar_foam': pk.make_ramp(['#3A5068', '#688496', '#9CB2B8', '#CCD6D0', '#EEEADA', '#FFFAEA']),
    'ar_millred': pk.make_ramp(['#280E20', '#5C1828', '#982A2A', '#C84C36', '#EA8A60', '#FFCCA2']),
    'ar_white': pk.make_ramp(['#38425E', '#6A7896', '#9EA8BA', '#CED0CE', '#F0E8D6', '#FFFAEC']),
    'ar_paint_blue': pk.make_ramp(['#162040', '#28426C', '#446C98', '#7498B4', '#AEC6CE', '#E8EEE4']),
    'ar_kingfisher': pk.make_ramp(['#12203A', '#1E3E62', '#346690', '#6494B0', '#A8C4CC', '#F0F0E4']),
    'ar_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'ar_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'ar_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'ar_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'ar_wood': pk.make_ramp(['#1A1622', '#382C32', '#5E4A40', '#8C6E50', '#BE9C6E', '#ECD4A2']),
    'ar_iron': pk.make_ramp(['#0C0E18', '#1E222E', '#363C46', '#585E64', '#8C8A82', '#CEC2A4']),
    # the Buffalo's own water, clearer and greener than ar_jade: bottle green in the wall's shade (0-3), jade (4-6), the sky and the pale wall in it (7-10)
    'ar_buffalo_jade': pk.make_ramp(['#0C2A36', '#134C4E', '#23766A', '#4AA288', '#92CCA6', '#DCF0CC']),
})
FINE = ('ar_day', 'ar_far', 'ar_buffalo_jade', 'ar_foam')   # quarter steps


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the plan of each version

# f: pixels a metre at 1 m; h: the horizon's row; crest: the bluff's edge as (column, row), from which each column's distance follows
PLAN = {
    True: dict(f=64.0, h=36, dy=0, sky=[(0, 3.6), (6, 4.6), (14, 5.1), (24, 5.9), (34, 7.2)],
               crest=[(-2, -64), (4, -40), (9, -20), (14, -8), (17, 1.5), (27, 4.5), (30, 8.5), (38, 11), (41, 15.5), (46, 18.5), (49, 24), (53, 28.5), (57, 31.5), (62, 33)]),
    False: dict(f=64.0, h=44, dy=8, sky=[(0, 2.4), (4, 2.9), (8, 3.0), (25, 3.2), (32, 4.6), (42, 6.8)],
                crest=[(-2, -40), (2, -8), (5, 9), (8, 22), (10, 28.5), (18, 29.2), (21, 31), (30, 32), (33, 34), (41, 35), (45, 37.6), (51, 39.5), (56, 41), (62, 41.8)]),
}
EYE, TALL = 3.4, 58.0                  # metres: the eye over the water, the bluff


class Wall:
    """The bluff as one bending sheet: for each column its distance z, its foot's row and its edge's row; for each pixel its height Y in metres."""

    def __init__(self, P):
        x = np.arange(N, dtype=float)
        self.top = curve(P['crest'], x) + 1.6 * (vn(x, 0 * x, 5.0, 5) - 0.5)
        self.z = P['f'] * (TALL - EYE) / (P['h'] - curve(P['crest'], x))
        self.foot = P['h'] + P['f'] * EYE / self.z
        self.Y = EYE + (P['h'] - YY) * self.z / P['f']
        self.on = (YY >= np.round(self.top)) & (YY < np.round(self.foot))


# beds of the limestone, from the river up: (height of its top in metres, tone, how much its lip stands out): cream, buff and grey ones
BEDS = [(4, -1.8, 0.0), (11, 0.5, 0.7), (16, -1.8, 0.0), (25, 1.0, 1.0), (30, -1.5, 0.3), (38, 0.2, 0.9), (43, -2.1, 0.0), (52, 1.3, 0.8), (70, -0.4, 0.0)]
# faces of the wall between its corners: (from column, light 0..1, how far its left corner leans, columns a row); the river's bend turns the left ones out of the sun
FACES = {True: [(-5, 0.0, 0), (5, 0.16, 0.10), (11, 0.02, -0.06), (17, 0.80, 0), (22, 1.0, 0.05), (28, 0.30, -0.05), (31, 0.92, 0.04), (39, 0.42, -0.06), (42, 1.0, 0.05), (48, 0.55, 0), (52, 0.85, 0)],
         False: [(-5, 0.0, 0), (4, 0.16, 0.05), (8, 0.0, 0), (11, 0.95, 0), (19, 0.38, 0.05), (22, 1.0, -0.06), (31, 0.40, 0.05), (34, 0.95, 0), (43, 0.50, 0), (46, 0.85, 0)]}
# stains: (left column, metres up of the ledge it seeps from, metres long, for each column its share of that length, ramp, step)
STAINS = {True: [(1, 38, 34, (0.5, 1.0, 0.7), 'ar_stain', 1.6), (7, 25, 22, (0.4, 1.0, 0.5), 'ar_stain', 3.6), (12, 52, 34, (0.45, 0.8, 1.0, 0.3), 'ar_stain', 1.4),
                 (18, 52, 44, (0.30, 0.66, 1.0, 0.55, 0.35), 'ar_stain', 3.0), (22, 38, 24, (1.0, 0.7), 'ar_stain', 5.0), (28, 52, 54, (0.35, 1.0, 0.75, 0.3), 'ar_stain', 2.2),
                 (32, 25, 17, (0.8, 1.0), 'ar_stain', 5.2), (37, 38, 13, (1.0, 0.4), 'ar_stain', 5.2), (39, 52, 42, (0.65, 1.0, 0.4), 'ar_stain', 2.6), (44, 25, 18, (0.4, 1.0), 'ar_stain', 5.0)],
          False: [(0, 38, 34, (0.6, 1.0), 'ar_stain', 1.6), (5, 52, 30, (0.6, 1.0, 0.4), 'ar_stain', 1.6), (12, 52, 50, (0.45, 1.0, 0.35), 'ar_stain', 2.8), (18, 25, 18, (1.0, 0.4), 'ar_stain', 5.2),
                  (24, 52, 38, (0.35, 1.0, 0.72, 0.4), 'ar_stain', 2.6), (31, 38, 26, (1.0, 0.5), 'ar_stain', 5.2), (38, 52, 22, (0.4, 1.0), 'ar_stain', 3.0), (43, 38, 22, (1.0,), 'ar_stain', 5.2)]}


def bluff(T, W, art):
    """The striped wall: beds that sink toward the bend, corners in and out of the sun, ledges with shade under them, stains that hang from ledges and break."""
    on, Y = W.on, W.Y
    wob = 1.7 * (vn(XX, 0 * XX, 11.0, 23) - 0.5) * 2
    bed_at = np.zeros((N, N), int)
    tone = np.full((N, N), BEDS[-1][1])
    base = 0.0
    for i, (h1, t, lip) in enumerate(BEDS):
        m = (Y + wob >= base) & (Y + wob < h1)
        tone = np.where(m, t, tone)
        bed_at = np.where(m, i, bed_at)
        base = h1
    lit = np.zeros((N, N))
    for i, (x0, li, lean) in enumerate(FACES[art]):        # a corner steps a pixel to one side at some of the beds
        step = np.where((bed_at * 5 + i * 3) % 7 < 2, 1, 0)
        lit = np.where(XX >= np.round(x0 + lean * (YY - 20)) + step, li, lit)
    slope = np.abs(np.gradient(W.foot - 40 * PER(W)))
    thin = np.clip((PER(W) - 0.15) / 0.35, 0.25, 1) * np.where(slope > 0.5, 0.12, 1.0)        # beds too thin to tell apart run together with distance
    s = 2.8 + 4.1 * lit + tone * (0.55 + 0.35 * lit) * thin + 0.8 * (vn(XX / 9.0, Y / 7.0, 1.0, 29) - 0.5)
    # ledges: a lit lip and the shade under it, for part of the wall's length only
    for i, (h1, t, lip) in enumerate(BEDS[:-1]):
        if not lip:
            continue
        row = np.round(P_ROW(W, h1 - wob[0]))
        steep = np.maximum(np.abs(np.diff(row, prepend=row[0])), np.abs(np.diff(row, append=row[-1])))       # where the wall runs away from us its beds show only as tones
        run = (vn(XX, 0 * XX + i * 7, 10.0, 37) > 0.60 - 0.26 * lip) & (PER(W) > 0.22) & (steep <= 1) & (slope[0] <= 0.5)
        s = np.where(run & (YY == row), s + 1.0, s)
        s = np.where(run & (YY == row + 1), s - 1.9 * lip - 0.3, s)
    T.put(on, 'ar_bluff', whole(np.clip(s, 1.2, 9.0), 2))
    # stains: streaks side by side, each its own length, begun a little under the lip, strongest there and thinning to the rock's own tone
    for i, (c, h1, long, share, name, step) in enumerate(STAINS[art]):
        for w, q in enumerate(share):
            x = c + w
            r0 = int(round(P_ROW(W, h1 - wob[0])[x])) + 1 + int(_hash(c, w, 5) > 0.55) + int(6 * (1 - q))
            n = max(2, int(round(long * q * PER(W)[x])))
            for j in range(n):
                y, k = r0 + j, x + int(j > 0.62 * n and q > 0.9 and n > 9 and art) * (1 if i % 2 else -1)
                if not (0 <= y < N and 0 <= k < N and on[y, k]) or T.name[y, k] != T.index('ar_bluff'):
                    continue
                e = j / n
                if e > 0.72 or q < 0.62:
                    T.step[y, k] = max(1.4, T.step[y, k] - (1.6 if e < 0.86 else 0.9))
                elif not (e > 0.3 and _hash(x, y // 2, 9) > 0.88):
                    T.dot(k, y, name, step + (1.1 if art else 1.6) * lit[y, k] + 1.5 * e + 0.8 * (1 - q))
    foot = on & (YY >= np.round(W.foot) - 1)
    T.put(foot, 'ar_stain', whole(1.0 + 1.5 * lit, 2))


def P_ROW(W, height):
    """The row of a height in metres at each column."""
    return W.foot - height * PER(W)


def PER(W):
    return (W.foot - W.foot0) / EYE


# dark cedars on the ledges: (column, height in metres, size)
CEDARS = {True: [(3, 9, 2), (12, 26, 3), (21, 26, 2), (30, 40, 2), (35, 26, 2), (41, 40, 1), (17, 40, 2), (45, 12, 1), (49, 26, 1)],
          False: [(2, 26, 2), (7, 40, 2), (21, 26, 1), (31, 40, 1), (36, 26, 1), (45, 26, 1)]}
TUFT = {1: ['.g', 'Gg'], 2: ['.G.', 'gGg', '.gg'], 3: ['..G.', '.Gg.', 'GGgg', '.ggt']}


def cedars(T, W, art):
    wob = 1.7 * (vn(XX, 0 * XX, 11.0, 23) - 0.5) * 2
    for c, h1, size in CEDARS[art]:
        r = int(round(P_ROW(W, h1 - wob[0])[c]))
        T.sprite(TUFT[size], c - size // 2, r, dict(G=('ar_pine', 4.6), g=('ar_pine', 2.8), t=('ar_bark', 3.0)))


def rim(T, W, art, last):
    """Copper oaks with a few gold hickories and dark cedars along the bluff's edge, built of clumps of leaf, each tree smaller with distance, unlike in height, the sky between some of them."""
    rng = np.random.default_rng(21 if art else 5)
    x, spec, n = -2.0, [], 0
    while x < last:
        i = int(np.clip(x, 0, N - 1))
        r = max(1.3, 9.5 * PER(W)[i] * rng.uniform(0.40, 0.75))
        name = 'ar_pine' if n % 6 == 4 else 'ar_hickory' if n % 6 == 1 else 'ar_oak'
        spec.append((x, r, name, rng.uniform(-0.7, 0.7)))
        x += r * rng.uniform(1.1, 1.8)
        n += 1
    for x, r, name, dark in sorted(spec, key=lambda q: q[1]):
        i = int(np.clip(round(x), 0, N - 1))
        cy = W.top[i] - 0.75 * r
        clumps = [(x + r * rng.uniform(-0.75, 0.75), cy + r * rng.uniform(-0.8, 0.7), max(0.75, r * rng.uniform(0.34, 0.6))) for _ in range(int(5 + 2.2 * r))]
        for a, b, q in sorted(clumps, key=lambda c: c[1]):
            light = -0.62 * (a - x) / r - 0.8 * (b - cy) / r
            d = np.hypot((XX - a) / q, (YY - b) / (0.9 * q))
            own = -0.6 * (XX - a) / q - 0.7 * (YY - b) / q
            T.put((d < 1.0) & (YY <= W.top + 1.4), name, whole((4.4 if name != 'ar_pine' else 3.4) + dark + 1.5 * light + 0.7 * own, 2))


def far(T, P):
    """The wooded hills the river bends toward, two ridges deep in haze."""
    h = P['h']
    for up, amp, seed, step, x0 in ((7.5, 3.0, 7, 6.6, 40), (4.0, 2.4, 15, 5.0, 46)):
        crest = h - up - amp * (vn(XX, 0 * XX, 7.0, seed) - 0.5) + 0.7 * (vn(XX, 0 * XX, 1.6, seed + 1) - 0.5)
        T.put((YY >= np.round(crest)) & (YY <= h + 2) & (XX > x0), 'ar_far', whole(step + 1.2 * (vn(XX, YY, 2.4, seed + 2) - 0.5), 4))


# ---- the river

def river(land, W, P, p, rings):
    """What the water shows: the picture above it upside down, each pair of rows slid a little to one side and drawn out into level dashes, sunk into the jade; slack bright strips where the
    sky gets in; green and clear in the wall's shade. rings: (x, row, radius, strength) of the kingfisher's splash, which bends the picture where it passes."""
    u = p / BEATS
    foot = np.round(W.foot).astype(int)
    pair = np.floor(YY / 2)
    j = YY - W.foot
    slide = np.round(1.1 * np.sin(2 * np.pi * (u + _hash(pair, 0 * pair, 3))) + (0.4 + 0.10 * j) * 2.6 * (_hash(pair, 0 * pair, 5) - 0.5))
    x = np.clip(XX + slide, 0, N - 1)
    src = W.foot - 1 - 1.12 * (pair * 2 + 0.5 - W.foot) - 0.6
    for cx, cy, r, a in rings:
        d = np.hypot(XX - cx, (YY - cy) * 2.6)
        src = src + a * 3.0 * np.sin((d - r) * 1.3) * np.exp(-((d - r) / 2.6) ** 2)
    src = np.minimum(np.clip(np.round(src), 0, N - 1), np.maximum(foot - 2, 0)).astype(int)
    pic = np.zeros((N, N, 3))
    long = 3 + np.floor(3 * _hash(pair, 0 * pair, 9)) + 2 * (j > 12)              # level dashes: each takes one colour of the picture above
    at = np.clip(np.floor((x + 5 * _hash(pair, 0 * pair, 11)) / long) * long + long // 2, 0, N - 1).astype(int)
    pic += 0.85 * land[src, at] + 0.15 * land[src, x.astype(int)]
    lum = pic @ [0.299, 0.587, 0.114] / 25.5
    near = np.clip(j / 24, 0, 1)
    step = np.clip(0.8 + 0.66 * lum - 0.4 * near, 1.2, 8.0)
    gap = vn(XX + 3 * np.sin(2 * np.pi * (u + _hash(pair, 0 * pair, 7))), pair * 3.1, 5.5, 53)
    step = np.where(gap > 0.74, step + 0.6, step)          # a breath on the water
    step = np.where(gap < 0.18, step - 0.6, step)
    body = colours('ar_buffalo_jade', whole(step, 2))
    k = (0.34 - 0.10 * near)[..., None]
    return body * (1 - k) + pic * k, YY >= foot


# ---- the gravel bar and what stands on it

def bar(T, water, P):
    """The gravel bar on the inside of the bend: a long low curve, pale and dry on top, dark where it is wet, clear shallows round it."""
    dy = P['dy'] * 0.75
    shore = curve([(40, 41.2 + dy), (44, 40.6 + dy), (64, 40.0 + dy)], XX)
    near = curve([(43, 44.0 + dy), (45, 49.5 + dy), (47, 52.0 + dy), (52, 54.4 + dy), (58, 56.6 + dy), (64, 58.0 + dy)], XX) + 0.9 * (vn(XX, 0 * XX, 4.0, 61) - 0.5)
    on = (XX >= 43) & (YY >= np.round(shore)) & (YY < np.round(near))
    shallow = (XX >= 38) & ~on & (YY >= shore) & (YY < near + 3.5) & (YY > near - 1)
    water[shallow] = water[shallow] * 0.45 + colours('ar_buffalo_jade', whole(6.4 + 1.4 * (vn(XX, YY * 2, 3.0, 63) - 0.5), 4))[shallow] * 0.55
    g = vn(XX / 3.4, YY / 1.2, 1.0, 65) - 0.5
    T.put(on, 'ar_gravel', whole(6.0 + 2.0 * g + 0.10 * (YY - 46 - dy), 2))
    T.put(on & (YY >= np.round(near) - 1), 'ar_gravel', 3.6)
    for x, y, s in ((55, 52, 8.6), (60, 55, 4.6), (50, 52, 8.4), (61, 52, 8.2), (57, 53, 4.8)):
        T.dot(x, y + dy, 'ar_gravel', s)
        T.dot(x + 1, y + dy, 'ar_gravel', s - 0.8)
    return on


THICKET = [(45, 1), (46, 4.5), (47, 8), (48, 11.5), (49, 15.6), (50.4, 13.8), (52, 14.4), (53.4, 16.6), (55, 14), (57, 14.6), (58.5, 13), (60, 12.4), (62, 16), (65, 14)]      # its height in rows at each column


def scrub(T, P):
    """Willows and young sycamores on the bar's crest, copper, gold and the last green: ragged clumps of leaf over plum shade, tall enough to hide a canoe and whoever is in it."""
    dy = P['dy'] * 0.75
    rng = np.random.default_rng(8)
    T.put((XX >= 46) & (YY >= 50.5 + dy - curve(THICKET, XX) + 1.0) & (YY < 50.6 + dy + 1.6 * (vn(XX, 0 * XX, 2.6, 85) - 0.5)), 'ar_oak', whole(2.4 + 0.10 * (50 + dy - YY), 2))
    spec = []
    for _ in range(58):
        x = 46.8 + 18 * rng.random()
        spec.append((50.0 - (0.10 + 0.88 * rng.random()) * curve(THICKET, x), x, 1.0 + 0.9 * rng.random(), rng.random()))
    for y, x, r, a in sorted(spec):
        name = 'ar_oak' if x < 50.5 else 'ar_hickory' if x < 55.5 else 'ar_grass' if x < 59 else 'ar_oak'
        d = np.hypot((XX - x) / (1.15 * r), (YY - y - dy) / (0.9 * r))
        light = -0.6 * (XX - x) / r - 0.7 * (YY - y - dy) / r
        T.put((d < 1.0) & (YY > 50.2 + dy - curve(THICKET, XX) - 0.8 * (_hash(XX, 0 * XX, 87) > 0.6)), name, whole(3.9 + 1.0 * light + 1.2 * (a - 0.5) + 0.17 * (46 - y), 2))


# blocks fallen from the wall, at its foot on the near side: the far canoe comes out from behind them
def blocks(T, P):
    dy = P['dy'] * 0.8
    for pts, top, side in (([(-1, 36), (4, 33.5), (8, 35), (9, 42), (-1, 43)], 3.8, 2.4), ([(5, 36.4), (8, 34.8), (12, 35.6), (13.4, 42), (6, 43)], 4.4, 2.8)):
        on = poly([(x, y + dy) for x, y in pts])
        edge = on & ~shifted(on, 0, 1)
        T.put(on, 'ar_bluff', whole(side + 1.2 * (vn(XX, YY, 3.0, 91) - 0.5), 2))
        T.put(edge | (on & shifted(edge, 0, 1) & (XX < pts[1][0] + 1)), 'ar_bluff', top)
        T.put(on & (YY >= np.round(41 + dy)), 'ar_stain', 1.0)


# ---- the canoes

# near: two people drifting right. The one in the stern steers with the paddle trailed behind; the one in the bow trails a hand. R, r: red jacket; Y, y: yellow jacket; H, L, d: hull
CREW = {
    'drift': ['......KKKk.....cccc.',
              '......hSSS.....hSSS.',
              '......hSeS.....hSeS.',
              '.......SSn....c.SSn.',
              '......rRRa.....yYY..',
              '.....prRRa.....yYYa.',
              '..L.o.rRra.....yYyaL',
              '..LoLLLLLLLLLLLLLLaH',
              '.o.HHHHHHHHHHHHHHHa.',
              'b...dddddddddddddds.'],
    'look': ['......KKKk....cccc..',
             '......hSSS....hSSS..',
             '......hSeS....hSeS..',
             '.......SSn...c.SSn..',
             '......rRRa.....yYY..',
             '.....prRRa.....yYYa.',
             '..L.o.rRra.....yYyaL',
             '..LoLLLLLLLLLLLLLLaH',
             '.o.HHHHHHHHHHHHHHHa.',
             'b...dddddddddddddds.'],
    'dip': ['.......KKKk....cccc.',
            '.......hSSS....hSSS.',
            '.......hSeS....hSeS.',
            '........SSn...c.SSn.',
            '......rRRapo...yYY..',
            '......rRRa.o...yYYa.',
            '..L...rRr...o..yYyaL',
            '..HLLLLLLLLLLoLLLLaH',
            '...HHHHHHHHHHoHHHHa.',
            '....ddddddddddbddds.'],
}
NEAR_INK = dict(K=('ar_cloth_navy', 4.6), k=('ar_cloth_navy', 3.0), h=('ar_hair', 0.8), s=('ar_skin', 3.0), S=('ar_skin', 4.0), n=('ar_skin', 4.6), e=('ar_hair', 0.9),
                r=('ar_cloth_red', 4.0), R=('ar_cloth_red', 5.8), a=('ar_skin', 3.8), p=('ar_wood', 5.0), o=('ar_wood', 6.8), b=('ar_wood', 8.4),
                y=('ar_cloth_yellow', 4.6), Y=('ar_cloth_yellow', 6.2), c=('ar_hair', 3.6), L=('ar_white', 8.0), H=('ar_paint_blue', 4.6), d=('ar_paint_blue', 2.6))


def bow_ink():
    """The bow paddler is fair: the same letters, told apart by column in near()."""
    return dict(s=('ar_skin', 7.2), S=('ar_skin', 8.0), n=('ar_skin', 8.4), a=('ar_skin', 7.6), h=('ar_hair', 3.0), e=('ar_hair', 3.2))


FAR = ['...ggg....',
       '...hsn....',
       '..tTTa....',
       'L.tTTao.L.',
       'HLLLLLoLH.',
       '.dHHHHHd..']
FAR_INK = dict(g=('ar_white', 7.0), h=('ar_hair', 1.4), s=('ar_skin', 5.6), n=('ar_skin', 6.6), t=('ar_cloth_teal', 4.0), T=('ar_cloth_teal', 5.6), a=('ar_skin', 5.8), o=('ar_wood', 8.0),
               L=('ar_millred', 7.0), H=('ar_millred', 4.6), d=('ar_millred', 3.0))


def near(T, x, foot, pose):
    rows = CREW[pose]
    T.sprite([r[:13] for r in rows], x - 2, foot, NEAR_INK)
    ink = dict(NEAR_INK)
    ink.update(bow_ink())
    T.sprite([r[13:] for r in rows], x + 11, foot, ink)


def shown(im, mask, x0, x1, foot, deep, p, k0=0.62):
    """A boat's own picture in the water under it: mirrored about its waterline, darker, broken by a gap that crawls along it, melting away downward."""
    for j in range(deep):
        y, yy = foot + 1 + j, foot - j
        if y >= N:
            break
        for x in range(max(0, x0), min(N, x1)):
            xs = x + int(round(0.8 * np.sin(2 * np.pi * (p / 16 + j / 3.1))))
            if 0 <= xs < N and mask[yy, xs] and (j < 1 or vn(np.array(x - x0 + 0.0), np.array(j * 2.0), 2.2, 7) > 0.34):
                k = k0 * (1 - 0.8 * j / deep)
                im[y, x] = im[y, x] * (1 - k) + (0.60 * im[yy, xs] + 0.12 * np.array(rgb('#16444A'))) * k


def wake(im, x, row, length, p):
    """A slow wake: two thin lines of the water's own light, opening behind the stern and fading."""
    for i in range(length):
        c = x - 1 - i
        for y, on in ((row + 0 - i // 7, i % 5 != 3), (row + 1 + i // 5, i % 4 != 2)):
            if 0 <= c < N and 0 <= y < N and on:
                k = 0.60 * (1 - i / length)
                im[y, c] = im[y, c] * (1 - k) + colours('ar_foam', np.array(6.6)) * k


# ---- the kingfisher

# a belted kingfisher, facing the river: H, h: blue-grey; W: white; B: breast band; e: eye; k: bill; f: silver fish
BIRD = {
    'sit': ['....h.hh...',
            '...hHHhHhh.',
            '...HeHHHHh.',
            'kkkWHHHHhh.',
            '.kkkWWWHH..',
            '....WWHHH..',
            '....BBBHHh.',
            '....WWHHH..',
            '.....wHHhh.',
            '......t.hh.',
            '.........hh'],
    'tilt': ['.....h.hh..',
             '...hHHhHhh.',
             '...HHHHHHhh',
             '...HeHHHHh.',
             '..kWHWWHH..',
             'kkk.WWHHH..',
             '....BBBHHh.',
             '....WWHHH..',
             '.....wHHhh.',
             '......t.hh.',
             '.........hh'],
    'fish': ['....h.hh...',
             '...hHHhHhh.',
             'F..HeHHHHh.',
             'FFkWHHHHhh.',
             'fFkkWWWHH..',
             '.F..WWHHH..',
             '.f..BBBHHh.',
             '....WWHHH..',
             '.....wHHhh.',
             '......t.hh.',
             '.........hh'],
    'gulp': ['.kk........',
             '..kkhHHh.h.',
             '..kWHeHHHh.',
             '...WHHHHHhh',
             '....WWWHH..',
             '....WWHHH..',
             '....BBBHHh.',
             '....WWHHH..',
             '.....wHHhh.',
             '......t.hh.',
             '.........hh'],
    'drop': ['......hHHh',
             '....hHHHh.',
             '.hhHHHHWh.',
             'HHHHBWW...',
             'eHHWWW....',
             'kW.W......',
             'k.........'],
    'dive': ['....hh',
             '...hH.',
             '..HHh.',
             '.WHHh.',
             'HWBh..',
             'eHW...',
             'kH....',
             'k.....'],
    'up1': ['hh.........',
            'hHh....h.h.',
            '.HHh..HHhh.',
            '..HHhHHHeW.',
            '...HHBWWWkk',
            '..hHWWW...F',
            '.hh.WW....f',
            'h..........'],
    'up2': ['.......h.h.',
            '......HHhh.',
            'h.hHHHHHeW.',
            '.hHHHBWWWkk',
            '..HHWWW...F',
            '.HHhWW....f',
            '.Hh........',
            '.h.........'],
}
BIRD_INK = dict(H=('ar_kingfisher', 4.8), h=('ar_kingfisher', 3.2), W=('ar_white', 8.6), B=('ar_kingfisher', 3.6), w=('ar_white', 5.0), e=('ar_kingfisher', 0.2), k=('ar_iron', 1.6), t=('ar_iron', 3.0),
                f=('ar_white', 5.4), F=('ar_white', 9.4))
# what it does at each pose: (sprite, dx, dy from the perch) with the sprite's middle; None: under water
FLIGHT = {16: ('drop', -5, 2), 17: ('dive', -9, 11), 18: ('dive', -13, 23), 19: None, 20: None, 21: ('up1', -14, 24), 22: ('up2', -11, 15), 23: ('up1', -7, 7), 24: ('up2', -3, 1)}
SITS = {11: 'tilt', 12: 'tilt', 13: 'tilt', 14: 'tilt', 15: 'tilt', 25: 'fish', 26: 'fish', 27: 'fish', 28: 'fish', 29: 'fish', 30: 'gulp'}
PERCH = {True: (51, 17), False: (51, 28)}      # the bird's left column and top row when it sits


def branch(T, art):
    """The bare limb it fishes from, reaching in over the water from a tree beyond the right edge."""
    x, y = PERCH[art]
    y += 10
    for pts, st, wd in ((((64, y + 3), (59, y + 2), (55, y), (50, y - 0.6)), 4.0, 2), (((53, y), (50, y - 2)), 4.0, 1), (((60, y + 2), (57, y + 4), (55, y + 4.6)), 3.6, 1)):
        stroke(T, pts, 'ar_bark', st - 1.0, wd)


def stroke(T, pts, name, step, width=1):
    """A limb through (x, row) points, `width` pixels thick for its first half and one at its end."""
    k = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for t in np.linspace(0, 1, n):
            T.dot(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, name, step + 1.2)
            if width > 1 and k < len(pts) // 2:
                T.dot(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + 1, name, step - 1.6)
        k += 1


def bird(T, art, p):
    x, y = PERCH[art][0], PERCH[art][1]
    if p in FLIGHT:
        if FLIGHT[p] is None:
            return
        name, dx, dy = FLIGHT[p]
        if not art:
            dy = dy * 0.8
        T.sprite(BIRD[name], x + dx, y + int(round(dy)) + len(BIRD[name]) - 1, BIRD_INK)
    else:
        T.sprite(BIRD[SITS.get(p, 'sit')], x, y + 10, BIRD_INK)


SPLASH = {19: ['...o...', '.....o.', 'o..O...', '..oO.O.', '.O.OOo.', '..OOO..'], 20: ['.o.....', '.....O.', 'O..o..o', '..oO...', '.oOOoO.'], 21: ['.......', '.......', '.o...o.', '.oOOo..']}


def splash_at(art):
    x, y = PERCH[art]
    return x - 15, y + (36 if art else 29)


def ring_list(art, p):
    """Rings from the splash: they open and fade."""
    cx, cy = splash_at(art)
    out = []
    for start, last in ((19, 11), (22, 9)):
        q = p - start
        if 0 <= q < last:
            out.append((cx, cy, 2 + 1.5 * q, (1 - q / last) * (1.0 if start == 19 else 0.6)))
    return out


def rings(im, water, art, p):
    for cx, cy, r, a in ring_list(art, p):
        d = np.hypot(XX - cx, (YY - cy) * 2.6)
        k = np.round(np.clip(1 - np.abs(d - r) / 1.3, 0, 1) * a * 0.62 * 8) / 8 * water
        im[:] = im * (1 - k[..., None]) + colours('ar_foam', np.array(6.8)) * k[..., None]


# ---- leaves

def leaves(im, art, p, W, hide):
    """Oak leaves let go high up, come down turning, lie on the water and ride it at a pixel a pose until they pass behind the bar or off the panel. A leaf that is still
    on its way when the loop comes round goes on: the next lap's leaf is then a second one behind it."""
    for i, (x0, y0, land, vx, start, fall) in enumerate(LEAVES[art]):
        for lap in range(4):
            q = (p - start) % BEATS + lap * BEATS
            if q < fall:
                t = q / fall
                x = x0 + vx * q + 1.5 * np.sin(q * 0.75 + i)
                y = y0 + (land - y0) * t
                spots = ((0, 0, 7.0), (1, 0, 5.4)) if (q + i) % 4 < 2 else ((0, 0, 6.2), (0, 1, 4.8))
            else:
                x, y = x0 + vx * fall + 1.5 * np.sin(fall * 0.75 + i) + (q - fall), land
                spots = ((0, 0, 6.8), (1, 0, 5.2)) if i % 2 else ((0, 0, 5.6), (1, 0, 7.2), (2, 0, 4.8))
            for dx, dy, st in spots:
                c, r = int(round(x)) + dx, int(round(y)) + dy
                if 0 <= c < N and 0 <= r < N and not hide[r, c]:
                    im[r, c] = colours('ar_leaf', np.array(st))


LEAVES = {True: [(4, -3, 53, 0.55, 2, 15), (20, -3, 58, 0.5, 13, 17), (30, -3, 50, 0.45, 24, 14), (-6, 30, 61, 0.7, 20, 8), (12, -3, 44, 0.4, 28, 13)],
          False: [(2, -3, 58, 0.3, 2, 17), (6, 6, 61, 0.15, 13, 15), (-4, 20, 54, 0.6, 24, 11), (1, -3, 51, 0.4, 22, 14)]}


# ---- the story

NEAR0, FAR0 = 12, 35                   # where each canoe's stern is at pose 0
CREW_AT = ['drift'] * 3 + ['dip'] * 3 + ['drift'] * 14 + ['look'] * 8 + ['drift'] * 4


def near_x(p):
    """The near canoe's stern: 2 px a pose, 64 columns a lap; it is gone behind the bar's willows just as the next one comes in past the left edge."""
    return (NEAR0 + 2 * p + 17) % 64 - 17


def far_x(p):
    """The far canoe's stern: 44 columns a lap, from behind the fallen blocks to behind the willows."""
    return int(np.floor((FAR0 - 3 + 44 * p / BEATS) % 44)) + 3


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        W = Wall(P)
        W.per = P['f'] / W.z
        W.foot0 = P['h'] + 0 * W.foot
        A = Tones()
        A.put(YY < N, 'ar_day', whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 4))
        far(A, P)
        rim(A, W, art, 58)
        bluff(A, W, art)
        cedars(A, W, art)
        land = np.zeros((N, N, 3))
        A.lay(land)
        t = (np.round(np.clip((XX - 40) / 40, 0, 0.40) * 12) / 12 * W.on)[..., None]      # the morning's haze on the far end of the wall
        land = land * (1 - t) + colours('ar_day', np.array(6.0)) * t
        _STILL[art] = (P, W, land)
    return _STILL[art]


def frame_at(p, art):
    P, W, land = still(art)
    dy = P['dy']
    wet, on = river(land, W, P, p, ring_list(art, p))
    out = land.copy()
    out[on] = wet[on]
    T = Tones()
    bar(T, out, P)
    # the far canoe, then the near one, each with its picture in the water
    for who in ('far', 'near'):
        B = Tones()
        if who == 'far':
            x, foot = far_x(p), int(41 + 0.8 * dy)
            wake(out, x, foot, 9, p)
            B.sprite(FAR, x, foot, FAR_INK)
            w, deep = 10, 5
        else:
            x, foot = near_x(p), int(48 + 0.8 * dy)
            wake(out, x, foot, 15, p)
            near(B, x, foot, CREW_AT[p])
            w, deep = 18, 7
        B.lay(out)
        shown(out, B.step >= 0, x - 2, x + w, foot, deep, p)
        if who == 'far':                                   # the fallen blocks stand between the two
            B = Tones()
            blocks(B, P)
            B.lay(out)
    scrub(T, P)
    hide = T.step >= 0
    rings(out, on & ~hide, art, p)
    leaves(out, art, p, W, hide)
    T.lay(out)
    T = Tones()
    if p in SPLASH:
        cx, cy = splash_at(art)
        T.sprite(SPLASH[p], cx - 3, cy, dict(O=('ar_foam', 9.0), o=('ar_foam', 7.4)))
    branch(T, art)
    bird(T, art, p)
    T.lay(out)
    return out


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'drift')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ar_day', i / 10))) for t in TEXT for i in range(29, 101)) >= 4.55
    skies = {'ozark morning': [(y, pk.shade('ar_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
