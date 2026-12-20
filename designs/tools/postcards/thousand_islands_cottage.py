"""thousand-islands-cottage: a single cottage with a flagpole fills a tiny granite island in the St. Lawrence, a rowing boat tied up, other islands beyond; Ontario, on a 64x64 LED panel.

The picture. Late afternoon in October among the Thousand Islands, the sun low on the right, just off the panel. A tiny island of pink granite in the river carries one cottage and almost nothing
else: white clapboard walls gone gold in the low sun, a steep green roof with a stone chimney, a small gable over the middle of the front, a porch along the front under its own roof, a red maple
behind the cottage's left end. A bare white flagpole with a gold ball stands on the rock at the left end, in front of the maple. A short wooden dock runs out from the rock on the right; a varnished rowing boat is
tied up alongside it, and someone sits near the end of the dock. Beyond, low wooded islands lie along the horizon, hazed toward lilac, and the river is deep blue with the sky's gold in it.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: all still, the person sitting on the dock. A small launch comes up the channel from the right and goes behind
the island; the person raises an arm to wave as it passes. Its wake rolls in, two low swells, and the rowing boat lifts and settles at its rope; then the river is calm again.

The face. The sky holds the clock; the cottage, its island, the flagpole, the dock and the boats lie below row 28.

Scale (a person is 1.7 m). The eye is 6 m above the river, from a neighbour's rock; the island is 40 m off at 4 px a metre in the art version (about 3 on the face). The cottage is 6.5 m wide and 6 m
deep: its front 25 px, its gable end 7 px seen at a slant, its walls 3.2 m (13 rows) and its roof 3 m more (12 rows). The flagpole is 9.5 m (38 px), the rowing boat 5 m (20 px), the dock 3 m (12 px).
The person sitting on the dock is 1.0 m from seat to crown (4 rows of body and head). The launch is 110 m out, where a metre is 1.4 px: 8 m long is 12 px, and its wake reaches the island as swells.

Ramps of the series (on_*) are copied from the opener, `algonquin_canoe_maples.py`; this design adds its own golden-hour ramps (on_ti_*): sky, river, granite, clapboard, roof and far islands."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'thousand-islands-cottage'
FRAMES, SPEED = 48, 200
META = {"title": "Island Cottage", "category": "nature",
        "description": "A single white cottage with a flagpole fills a tiny pink granite island in the St. Lawrence among the Thousand Islands in the late October sun, a rowing boat tied up at its "
                       "dock, as a launch goes by and its wake rocks the boat. #ontario #autumn #pixelart"}
# the series' text pairs: dark for pale skies, light for dusk, rain and night
TEXT = ('#0A1E4C', '#4E1248')
TEXT_LIGHT = ('#FFF8EC', '#FFD266')

pk.register_ramps({
    # ---- the series' ramps this design uses, as the opener set them
    'on_scarlet': pk.make_ramp(['#2C0C28', '#64142E', '#A8202C', '#E0382A', '#FF7A4C', '#FFD0AE']),
    'on_ember': pk.make_ramp(['#34122A', '#782A28', '#C04E20', '#F2841E', '#FFB64E', '#FFE8B2']),
    'on_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'on_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'on_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    'on_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    'on_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    'on_wood': pk.make_ramp(['#1C1424', '#3E2C34', '#6A4A40', '#9A7054', '#C8A07C', '#F0D6B4']),
    'on_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    'on_lamp': pk.make_ramp(['#3A1E24', '#8A4422', '#D88A2A', '#FFC24E', '#FFE69A', '#FFFCE8']),
    # ---- this design's golden hour
    # the sky: deep blue (0-2), soft blue (3-4), lilac (5-6), peach (7-8), pale gold (9-10)
    'on_ti_sky': pk.make_ramp(['#1E2A64', '#3C4E92', '#6C7EBC', '#AEA6CC', '#EEBEA6', '#FFE4AE']),
    # the river: ink (0-1), deep blue (2-3), blue (4-5), the sky's lilac and rose in it (6-8), gold glitter (9-10)
    'on_ti_river': pk.make_ramp(['#0A1436', '#172A5C', '#2A4682', '#5868A2', '#A6849E', '#FFD69C']),
    # pink granite in the low sun: blue grey cracks and shade (0-2), mauve (3-4), rose (5-6), apricot lit (7-10)
    'on_ti_granite': pk.make_ramp(['#22243A', '#4A4762', '#7E6878', '#BE8280', '#EEA888', '#FFDAB6']),
    # white clapboard: lilac shade (0-4), cream (6-7), gold in the sun (8-10)
    'on_ti_wall': pk.make_ramp(['#2E3460', '#5C6294', '#9696BE', '#D4C6CC', '#FCE2BA', '#FFF7E2']),
    # green roof and trim: shade (0-2), green (3-4), lit (5-10)
    'on_ti_roof': pk.make_ramp(['#0A1618', '#16292C', '#26423E', '#3A5E4C', '#6A8A5E', '#C4C48A']),
    # window glass: dark (0-3), the sun in it (8-10)
    'on_ti_glass': pk.make_ramp(['#0C1024', '#1C2240', '#34385E', '#6A6688', '#D8A870', '#FFE6A8']),
    # far wooded islands in haze: dark wood (0-3), hazed maples (4-6), sunlit edges (7-10)
    'on_ti_far': pk.make_ramp(['#1E2246', '#383A64', '#5E5680', '#8C6E8E', '#C08E92', '#F0C0A8']),
})
FINE = ('on_ti_sky', 'on_ti_river', 'on_ti_far')      # ramps laid in quarter steps; the others in half steps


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
YY0, XX0 = YY, XX


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and mirrors follow each material's own ramp. A step of -1: nothing."""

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

    def isa(self, *names):
        """The pixels painted in any of these ramps."""
        return np.isin(self.name, [self.names.index(n) for n in names if n in self.names])


def poly(pts, jx=0.0, jy=0.0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jx, jy: each pixel's middle moved by so much first (to make an edge wander)."""
    XX, YY = XX0 + jx, YY0 + jy
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4, keep=None):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. keep: a mask of pixels never changed."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = [(y, x) for y, x in zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))) if keep is None or not keep[y + 1, x]]
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- sky, far islands and the river

def sky(T, stops, glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift) round the low sun off the right edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.6 * r)) ** 2)
    T.put(YY < N, 'on_ti_sky', whole(np.clip(s, 0, 9.6), 4))


def far_islands(T, islands, horizon, seed=30):
    """Low wooded islands along the horizon, each a skyline of (x, row) points: dark spruce and pine hazed toward lilac, with soft patches of hazed red maple, the sunlit right edge of each crown
    a step paler, and a darker line where the island meets the water."""
    for i, line in enumerate(islands):
        top = curve(line, XX) + 0.9 * (vn(XX / 1.6, 0 * XX + i, 1.0, seed + i) - 0.5)
        x0, x1 = min(p[0] for p in line), max(p[0] for p in line)
        on = (YY >= np.round(top)) & (YY <= horizon) & (XX >= x0) & (XX <= x1)
        maple = vn(XX / 2.5, YY / 1.5, 1.0, seed + 5 + i) > 0.58
        edge = on & ~np.roll(on, -1, axis=1) | on & (YY == np.round(top))
        step = np.where(maple, 4.6, 2.6) + 0.15 * (horizon - YY)
        T.put(on, 'on_ti_far', whole(step, 4))
        T.put(edge & (YY < horizon - 1), 'on_ti_far', whole(np.where(maple, 6.2, 4.4), 4))
        T.put(on & (YY == horizon), 'on_ti_far', 1.6)


def river(T, top, stops, seed=40):
    """The river from the horizon down: the sky's lilac near the far islands, deepening to blue toward us, in long soft level bands of swell."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    band = vn(XX / 14.0, YY / 1.0, 1.0, seed) - 0.5
    on = YY > top
    T.put(on, 'on_ti_river', whole(s + 0.5 * band, 4))
    return on


def glitter(T, dashes):
    """The low sun's light on the river to the right: thin level dashes of unlike length in gold and rose, each (row, first column, length, step), more toward the far water under the sun."""
    river_i = T.index('on_ti_river')
    for y, x0, n, step in dashes:
        for x in range(x0, min(N, x0 + n)):
            if T.name[y, x] == river_i:
                T.dot(x, y, 'on_ti_river', step - (0.6 if x == x0 + n - 1 and n > 2 else 0.0))


def mirror(T, shore, x0, x1, top, depth=1.6, seed=45):
    """The river's mirror of what stands over a shore row, for columns x0..x1: each column turned over at the shore, mixed toward the river's deep blue (walls 60 percent), laid in level bands
    broken in ragged lengths and slid a column on the swell, fading with depth. shore: the waterline row; top: the highest row mirrored."""
    src_step, src_name = T.step.copy(), T.name.copy()
    river_i = T.index('on_ti_river')
    for x in range(max(0, x0), min(N, x1 + 1)):
        for y in range(shore + 1, min(N, 2 * shore - top + 1)):
            ys = 2 * shore - y
            if T.name[y, x] != river_i:
                continue
            far = (y - shore) / 12.0
            xs = int(np.clip(x + np.round(2.2 * (_hash(float(y), 0.0, seed + 1) - 0.5)), 0, N - 1))
            if src_name[ys, xs] in (-1, river_i, T.index('on_ti_sky')):
                continue
            br = vn(x / 7.0 + 0.3 * y, y / 1.3, 1.0, seed)
            if br > 0.82 - 0.3 * far:
                continue
            name = T.names[src_name[ys, xs]]
            s = src_step[ys, xs]
            if name in ('on_ti_wall', 'on_white'):
                T.step[y, x] = whole(min(6.4, 2.6 + 0.4 * s) - depth * far, 4)
            else:
                T.step[y, x] = whole(min(4.0, 1.2 + 0.3 * s) - depth * far, 4)


# ---- the island and the cottage

# the island's rock as hand-laid faces, in units of its box (0..1 across, 0 at its top row to 1 at the waterline), each with its step on on_ti_granite: the whole body in rose, the shoulders
# and ledge tops lit by the low sun from the right (the right shoulder brightest), the left end's face in mauve shade, then long straight cracks of grey blue that break
ROCK = [
    ([(0, 1), (0, 0.82), (0.04, 0.72), (0.05, 0.45), (0.1, 0.2), (0.16, 0), (0.8, 0), (0.86, 0.1), (0.9, 0.3), (0.94, 0.42), (0.97, 0.62), (1, 0.8), (1, 1)], 4.2),
    ([(0.16, 0), (0.8, 0), (0.75, 0.2), (0.6, 0.36), (0.4, 0.4), (0.09, 0.55), (0.22, 0.15)], 6.0),
    ([(0.05, 0.45), (0.1, 0.2), (0.16, 0.05), (0.22, 0.15), (0.15, 0.4), (0.07, 0.6)], 7.2),
    ([(0, 1), (0, 0.82), (0.04, 0.72), (0.07, 0.6), (0.12, 0.7), (0.1, 1)], 2.8),
    ([(0.12, 0.56), (0.3, 0.5), (0.33, 0.6), (0.14, 0.68)], 7.2),
    ([(0.4, 0.42), (0.6, 0.38), (0.62, 0.5), (0.43, 0.54)], 6.8),
    ([(0.33, 0.6), (0.43, 0.54), (0.62, 0.5), (0.66, 0.75), (0.6, 1), (0.36, 1)], 5.2),
    ([(0.76, 0), (0.86, 0.1), (0.9, 0.3), (0.94, 0.42), (0.86, 0.48), (0.75, 0.2)], 8.6),
    ([(0.62, 0.5), (0.86, 0.48), (0.94, 0.42), (0.97, 0.62), (1, 0.8), (1, 1), (0.6, 1), (0.66, 0.75)], 6.0),
]
# small clumps of red sumac and blueberry on the rock's ends: (u, v, width) in the box's units
SCRUB = [(0.03, 0.74, 3), (0.9, 0.31, 3)]
CRACKS = [((0.31, 0.1), (0.27, 0.5)), ((0.47, 0.58), (0.51, 0.92)), ((0.69, 0.2), (0.65, 0.48)), ((0.8, 0.6), (0.84, 0.92)), ((0.18, 0.72), (0.16, 1.0))]


def island(T, box, wl, seed=50):
    """The tiny island of pink granite in hand-laid faces (ROCK) over its box (left column, right column, top row) down to the waterline `wl`: flat faces with straight edges that step and
    break, lit apricot where they face the low sun, rose on the front, mauve in shade, a faint grain along each face, long straight cracks of grey blue broken in places, and a dark wet line at
    the waterline."""
    x0, x1, top = box
    at = lambda u, v: (x0 - 0.5 + u * (x1 - x0 + 1), top - 0.5 + v * (wl - top + 1))
    on = np.zeros((N, N), bool)
    grain = 0.5 * (vn(XX / 5.0, YY / 1.2, 1.0, seed) - 0.5)
    # each face's edges wander a little, so no edge is ruled
    jx, jy = 1.1 * (vn(XX / 1.7, YY / 1.3, 1.0, seed + 3) - 0.5), 0.9 * (vn(XX / 1.3, YY / 1.7, 1.0, seed + 4) - 0.5)
    for pts, step in ROCK:
        here = poly([at(u, v) for u, v in pts], jx, jy) & (YY <= wl)
        T.put(here, 'on_ti_granite', whole(step + grain, 2))
        on |= here
    for (ua, va), (ub, vb) in CRACKS:
        (xa, ya), (xb, yb) = at(ua, va), at(ub, vb)
        n = int(max(abs(xb - xa), abs(yb - ya))) + 1
        for j in range(n):
            t = j / max(1, n - 1)
            x, y = int(round(xa + (xb - xa) * t)), int(round(ya + (yb - ya) * t))
            if on[min(y, N - 1), x] and j % 7 != 5:
                T.dot(x, y, 'on_ti_granite', 2.0)
    T.step[on & (YY >= wl - 2)] = np.maximum(1.6, T.step[on & (YY >= wl - 2)] - 1.0)      # the rock darker where the river wets it
    T.put(on & (YY == wl), 'on_ti_granite', 1.0)
    for u, v, w in SCRUB:
        x, y = at(u, v)
        x, y = int(round(x)), int(round(y))
        for i in range(w):
            T.dot(x + i, y, 'on_scarlet', 3.0 + (1.6 if i == w - 1 else 0.6 * (i % 2)))
            if 0 < i < w - 1 or w < 3:
                T.dot(x + i, y - 1, 'on_scarlet', 4.6 if i == w - 2 else 3.6)
    return on


def ripples(T, rows, seed=47):
    """A few long thin pale lines on the open river, each (row, first column, last column): the light catching a slight swell, level and still, broken in places."""
    river_i = T.index('on_ti_river')
    for y, x0, x1 in rows:
        for x in range(x0, x1 + 1):
            if T.name[y, x] == river_i and _hash(float(x), float(y), seed) > 0.22:
                T.dot(x, y, 'on_ti_river', T.step[y, x] + 1.4)


# the cottage's plan for each version, in pixels: front wall's left column x, base row b (the porch's floor), front width wf, the gable end's width ws, wall height hw, roof height hr, porch
# posts' columns (from x), the window and door (columns from x), the front gable's half width and height, the chimney's column (from x)
COTTAGE = {
    True: dict(x=10, b=42, wf=25, ws=9, hw=13, hr=9, posts=(0, 6, 12, 18, 24), window=(8, 11), door=(20, 22), gable=(5, 7), chimney=4,
               side_window=(2, 4)),
    False: dict(x=16, b=51, wf=19, ws=7, hw=10, hr=7, posts=(0, 6, 12, 18), window=(8, 10), door=(14, 15), gable=(4, 5), chimney=3,
                side_window=(1, 2)),
}


def cottage(T, x, b, wf, ws, hw, hr, posts, window, door, gable, chimney, side_window):
    """The cottage from the front and a little to the right, the low sun on its right. The front wall faces us, lit gold at a slant; its right gable end faces the sun and is the brightest thing
    in the picture; the porch runs the width of the front under its own green roof, its posts evenly spaced and stopping on a level white rail, the wall behind it in lilac shade with one window
    and the door; a small gable over the middle of the front with one window; the main roof steep and green, lit at its right edge, a stone chimney at its left end."""
    top = b - hw                    # the eaves' row
    ridge = top - hr
    xr = x + wf                     # the gable end's first column
    apex = xr + ws // 2
    W = 'on_ti_wall'
    R = 'on_ti_roof'
    # the main roof's front plane, from the eaves to the ridge, its left rake leaning in; shingle courses as faint level noise, lit toward the right
    roof = poly([(x - 1.5, top + 0.5), (xr + 0.5, top + 0.5), (apex + 0.5, ridge - 0.5), (x + ws // 2 - 0.5, ridge - 0.5)])
    course = vn(XX / 3.0, YY, 1.0, 61) - 0.5
    T.put(roof, R, whole(3.0 + 0.8 * course + 1.4 * np.clip((XX - x) / wf, 0, 1) ** 2, 2))
    T.put(roof & (YY == ridge), R, whole(4.6 + 1.6 * np.clip((XX - x) / wf, 0, 1), 2))      # the ridge catching the sun
    # the gable end: wall below the eaves and the steep triangle up to the apex, bright in the sun
    side = (XX >= xr) & (XX < xr + ws) & (YY >= top) & (YY < b)
    tri = poly([(xr - 0.5, top + 0.5), (apex + 0.5, ridge + 0.5), (xr + ws - 0.5, top + 0.5)])
    T.put(side | tri, W, 9.0)
    # its rakes: the roof's own edge over the gable, from the eaves up to the ridge on both sides, so the gable's peak meets the ridge and nothing but the chimney rises above it
    for y in range(ridge, top + 1):
        k = (y - ridge) / max(1, top - ridge)
        T.dot(apex - k * (apex - xr + 0.6), y, R, 1.6)
        T.dot(apex + k * (xr + ws - apex - 0.4), y, R, 4.6)
    T.dot(apex, ridge, R, 5.0)
    # the front wall above the porch roof, lit at a slant
    T.put((XX >= x) & (XX < xr) & (YY >= top + 1) & (YY < b), W, 7.4)
    T.put((XX >= x - 1) & (XX <= xr) & (YY == top), R, 1.4)          # the eaves' shadow line
    # the front gable over the middle: a lit triangle with dark green rakes and one window
    gc, (gw, gh) = x + wf // 2, gable
    gtri = poly([(gc - gw - 0.5, top + 0.5), (gc + 0.5, top - gh - 0.5), (gc + gw + 0.5, top + 0.5)])
    T.put(gtri, W, 7.8)
    for y in range(top - gh, top + 1):
        k = (y - (top - gh)) / gh
        T.dot(gc - k * gw - 0.4, y, R, 1.2)
        T.dot(gc + k * gw + 0.4, y, R, 4.0)
    T.dot(gc, top - gh - 1, R, 2.0)
    # its window wider than tall, so the gable is no face with an eye
    gy = top - max(2, gh // 3)
    for yy in range(gy - (1 if gh > 5 else 0), gy + 1):
        for xx in (range(gc - 1, gc + 2) if gh > 5 else range(gc, gc + 2)):
            T.dot(xx, yy, 'on_ti_glass', 1.0)
    T.dot(gc + 1, gy - (1 if gh > 5 else 0), 'on_ti_glass', 8.0)
    # the porch: its roof two rows (one on the face) under the eaves' row, the shaded wall, posts, the rail and the floor's lit edge
    pr = top + (3 if hw > 10 else 2)
    T.put((XX >= x - 1) & (XX <= xr) & (YY >= pr) & (YY <= pr + (1 if hw > 10 else 0)), R, 3.4)
    T.put((XX >= x - 1) & (XX <= xr) & (YY == pr), R, 5.0)
    under = pr + (2 if hw > 10 else 1)
    rail = b - (3 if hw > 10 else 2)
    T.put((XX >= x) & (XX < xr) & (YY >= under) & (YY < rail), W, 0.0)
    T.put((XX >= x) & (XX < xr) & (YY == under), 'on_ti_glass', 1.6)            # the porch roof's shadow
    wx0, wx1 = window
    for yy in range(under + 1, rail - (1 if hw > 10 else 0)):
        for xx in range(x + wx0, x + wx1 + 1):
            T.dot(xx, yy, 'on_ti_glass', 1.2)
    T.dot(x + wx1, under + 1, 'on_ti_glass', 5.0)
    dx0, dx1 = door
    for yy in range(under + 1, rail):
        for xx in range(x + dx0, x + dx1 + 1):
            T.dot(xx, yy, 'on_red', 2.4 if xx == x + dx0 else 3.2)
    for px in posts:
        for yy in range(under, rail):
            T.dot(x + px, yy, W, 8.2 if px < wf - 1 else 9.0)
    T.put((XX >= x - 1) & (XX <= xr - 1) & (YY >= rail) & (YY < b), W, 8.0)
    T.put((XX >= x - 1) & (XX <= xr - 1) & (YY == b - 1), W, 5.4)
    # the gable end's window: dark glass, the sun in its top corner
    sx0, sx1 = side_window
    for yy in range(top + 2, top + 2 + (4 if hw > 10 else 3)):
        for xx in range(xr + sx0, xr + sx1 + 1):
            T.dot(xx, yy, 'on_ti_glass', 1.6)
    T.dot(xr + sx1, top + 2, 'on_ti_glass', 9.0)
    # the chimney: fieldstone, rising from the roof by its left end, lit on its right, a dark cap
    cx = x + chimney
    ctop = ridge - (3 if hr > 9 else 2)
    for yy in range(ctop, ridge + (4 if hr > 9 else 3)):
        T.dot(cx, yy, 'on_ti_granite', 3.4 + (0.8 if (yy % 2) else 0.0))
        T.dot(cx + 1, yy, 'on_ti_granite', 6.4 + (0.6 if (yy % 3 == 0) else 0.0))
    T.dot(cx, ctop, 'on_ti_granite', 1.6)
    T.dot(cx + 1, ctop, 'on_ti_granite', 2.4)
    # a low stone foundation under the gable end, where the rock falls away
    T.put((XX >= xr) & (XX < xr + ws) & (YY == b), 'on_ti_granite', 3.0)
    return dict(top=top, ridge=ridge, xr=xr, apex=apex)


def maple(T, cx, cy, r, seed=70):
    """A red maple behind the cottage's left end: a round crown of overlapping knobbed domes in scarlet with an orange heart, lit gold-red on the right by the low sun, shaded crimson on the left."""
    for i, (dx, dy, k) in enumerate(((0, 0, 1.0), (-0.45, 0.35, 0.7), (0.45, 0.25, 0.75), (0.1, -0.45, 0.6))):
        x, y, rr = cx + dx * r, cy + dy * r, r * k
        u, v = (XX - x) / (rr * 1.1), (YY - y) / rr
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.12 * np.sin(5 * turn + 1.7 * i) - 0.06 * np.sin(9 * turn + i)
        lit = np.hypot(u - 0.55, v + 0.35)
        tone = np.select([lit < 0.5, lit < 0.95, lit < 1.35], [7.0, 5.6, 4.2], 2.8) + 0.5 * (_hash(x, y, seed) - 0.5)
        T.put(d < 1, 'on_scarlet' if i != 2 else 'on_ember', whole(tone - (0.8 if i == 2 else 0.0), 2))


def flagpole(T, x, foot, top):
    """The bare flagpole on the rock at the island's left end, in front of the maple, clear of the launch's lane: a white pole one pixel wide, lit, a small gold ball at its top, a thin grey
    halyard down its right side to a cleat a little above its foot. No flag: the series has none."""
    for y in range(top, foot + 1):
        T.dot(x, y, 'on_white', 6.4 if y > top + 2 else 7.4)
    T.dot(x, top - 1, 'on_lamp', 6.0)
    for y in range(top + 1, foot - 4):
        T.dot(x + 1, y, 'on_white', 2.6)
    T.dot(x + 1, foot - 4, 'on_wood', 1.6)
    T.dot(x + 2, foot - 4, 'on_wood', 2.4)


def dock(T, x0, x1, deck, posts):
    """The short wooden dock from the rock: a lit plank top, its shaded edge under it, posts below into the river (none rising above the deck, so nothing makes a cross)."""
    for x in range(x0, x1 + 1):
        T.dot(x, deck, 'on_wood', 7.0 if x % 3 else 6.4)
        T.dot(x, deck + 1, 'on_wood', 3.0)
    for px in posts:
        for y in range(deck + 2, deck + 4):
            T.dot(px, y, 'on_wood', 2.0)


# ---- the rowing boat, the launch and the person

# the varnished rowing boat, bow to the right with its stem standing high: seen a little from above, so its far gunwale, the dark inside with two lighter seats and the near gunwale show;
# g lit gunwale, i inside, t seat, h varnished side, H its shade, d dark waterline; the art version's and the face's
SKIFF = {
    True: ['...................g',
           '.gggggggggggggggggg.',
           'giiitiiiiiiitiiiiig.',
           'ggggggggggggggggggg.',
           '.hhhhhhhhhhhhhhhhh..',
           '..HHHHHHHHHHHHHHH...'],
    False: ['.............g',
            '.gggggggggggg.',
            'giitiiiiitiig.',
            '.hhhhhhhhhhh..',
            '..HHHHHHHHH...'],
}
SKIFF_INK = dict(g=('on_wood', 7.6), i=('on_wood', 1.6), t=('on_wood', 5.0), h=('on_ember', 4.6), H=('on_ember', 2.8))


def skiff(T, x, wl, art, lift=0):
    rows = SKIFF[art]
    T.sprite(rows, x, wl - 1 - lift, SKIFF_INK)
    w = len(rows[0])
    for i in range(2, w - 3):
        T.dot(x + i, wl - lift, 'on_ti_river', 0.6)
        if i % 3:
            T.dot(x + i, wl + 1 - lift, 'on_ti_river', 1.4)
    return x + w - 1, wl - len(rows) - lift          # the stem's top


def rope(T, x0, y0, x1, y1):
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(n):
        t = i / max(1, n - 1)
        T.dot(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, 'on_wood', 5.6)


# the small launch heading left: cabin forward, a dark windscreen, white hull in the low light from behind it, a dark waterline; w W white (shade, lit), c cabin roof, g glass, d waterline
LAUNCH = {
    True: ['....cccc....',
           '...gggwW....',
           '.wwwwwwwwwWW',
           'wwwwwwwwwwWW',
           '.ddddddddddd'],
    False: ['..ccc...',
            '.gggW...',
            'wwwwwwWW',
            '.ddddddd'],
}
LAUNCH_INK = dict(w=('on_white', 5.6), W=('on_white', 7.4), c=('on_white', 6.6), g=('on_ti_glass', 1.0), d=('on_ti_river', 0.8))


def launch(T, x, wl, art):
    rows = LAUNCH[art]
    w = len(rows[0])
    T.sprite(rows, x, wl, LAUNCH_INK)
    # its bow wave at the left and a short wake trailing back and toward us on the right
    T.dot(x - 1, wl, 'on_ti_river', 8.0)
    for j in range(1, 13 if art else 9):
        y = wl + (j + 1) // 4
        if j % 3 != 2:
            T.dot(x + w - 1 + j, y, 'on_ti_river', 7.6 - 0.2 * j)


# the person sitting near the dock's end, seen a little from behind, looking out up the river to the left; legs over the dock's front edge. h H hair (shade, sunlit rim), e skin, c the cheek lit
# by the low sun on the right, t T sweater (shade, lit),
# a raised arm (sleeve), A hand, j light trousers, k shoes
PERSON = {
    'sit': ['.hH.',
            '.ec.',
            'tTt.',
            'tTt.',
            'jjj.',
            '.jj.',
            '.jj.',
            '.kk.'],
    'wave': ['...A',
             '.hHa',
             '.eca',
             'tTt.',
             'tTt.',
             'jjj.',
             '.jj.',
             '.jj.',
             '.kk.'],
}
PERSON_INK = dict(h=('on_fur', 0.6), H=('on_fur', 2.2), e=('on_skin', 3.4), c=('on_skin', 5.2), t=('on_teal', 2.6), T=('on_teal', 4.6), a=('on_teal', 4.0), A=('on_skin', 4.2),
                  j=('on_white', 2.4), k=('on_fur', 0.4))


def person(T, x, seat, pose):
    rows = PERSON[pose]
    # the hips' row (the row with j j j) sits on the deck's top row; the legs hang over its end
    hips = [i for i, r in enumerate(rows) if 'jjj' in r][0]
    T.sprite(rows, x, seat - 1 + (len(rows) - 1 - hips), PERSON_INK)


def swells(T, rows, water):
    """The launch's wake reaching the island: low swells, each a broken pale crest with a darker trough row behind it, rolling toward us a row a pose (faster nearer), over the open river only."""
    for (y, x0, x1, step) in rows:
        yy = int(y)
        for x in range(x0, x1 + 1):
            if not (0 <= yy < N - 1) or not water[yy, x] or _hash(float(x), float(yy), 81) < 0.25:
                continue
            T.dot(x, yy, 'on_ti_river', T.step[yy, x] + step)
            if water[yy - 1, x]:
                T.dot(x, yy - 1, 'on_ti_river', max(0.4, T.step[yy - 1, x] - 0.8))


# ---- the plan of each version: shapes laid by hand (x, row)

H = {True: 27, False: 34}
PLAN = {
    True: dict(
        sky=[(0, 1.2), (8, 2.6), (18, 5.0), (27, 7.8)], glow=(72, 23, 24, 2.0),
        far=[[(-1, 24), (3, 22.5), (7, 23), (11, 24.5), (14, 27)], [(44, 27), (47, 24.5), (52, 23.4), (57, 22.2), (62, 23), (65, 23.5)]],
        river=[(27, 5.4), (31, 4.0), (38, 3.0), (50, 2.2), (63, 1.4)],
        glitter=[(28, 54, 6, 9.0), (29, 60, 4, 8.6), (31, 51, 2, 8.2), (31, 57, 5, 8.6), (34, 60, 3, 8.0), (37, 54, 2, 7.4), (40, 59, 4, 7.4), (45, 58, 3, 9.6), (44, 60, 2, 8.8), (47, 60, 2, 8.4)],
        island=dict(box=(0, 55, 42), wl=52), ripples=[(56, 2, 22), (61, 8, 36), (47, 56, 63)],
        maple=(7, 31, 6.5),
        pole=(4, 47, 10),
        dock=(51, 62, 50, (54, 58, 62)),
        skiff=(40, 58), person=(55, 50), launch=36),
    False: dict(
        sky=[(0, 5.4), (4, 5.6), (25, 6.0), (34, 7.8)], glow=(72, 30, 20, 1.6),
        far=[[(-1, 32), (2, 30.8), (6, 31.4), (9, 34)], [(46, 34), (49, 32), (54, 31), (59, 30.4), (65, 31)]],
        river=[(34, 5.4), (38, 4.4), (46, 3.2), (63, 2.2)],
        glitter=[(35, 54, 5, 8.8), (36, 60, 3, 8.4), (38, 51, 2, 8.0), (38, 57, 4, 8.4), (41, 59, 3, 7.6), (45, 55, 2, 7.2), (52, 58, 3, 9.6), (51, 60, 2, 8.8), (54, 60, 2, 8.4)],
        island=dict(box=(10, 50, 50), wl=58), ripples=[(61, 2, 30), (45, 2, 14)],
        maple=(14, 43, 4.8),
        pole=(12, 54, 30),
        dock=(49, 61, 57, (52, 56, 60)),
        skiff=(43, 62), person=(55, 57), launch=41),
}
CALM = (YY < 28) & (XX >= 10) & (XX <= 54)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'], P['glow'])
        far_islands(T, P['far'], H[art])
        river(T, H[art], P['river'])
        mirror(T, H[art], 0, N - 1, H[art] - 6, depth=1.2)
        glitter(T, P['glitter'])
        mx, my, mr = P['maple']
        maple(T, mx, my, mr)
        island(T, **P['island'])
        cottage(T, **COTTAGE[art])
        flagpole(T, *P['pole'])
        wl = P['island']['wl']
        mirror(T, wl, 0, N - 1, wl - 40)
        ripples(T, P['ripples'])
        d = P['dock']
        dock(T, *d)
        uncross(T)
        T.water = T.isa('on_ti_river')
        _STILL[art] = T
    return _STILL[art]


# the story by pose: the launch comes in from the right at pose 4 and goes behind the island; the person waves while it passes; two swells roll in and lift the rowing boat; then calm
LAUNCH_FROM, LAUNCH_SPEED = 4, 2.0
WAVE = range(9, 15)
SWELLS = ((11, 2.0), (14, 1.6))          # (pose a swell leaves the launch's lane, its lift in steps)
LIFT = {20: 1, 21: 1, 24: 1, 25: 1}       # the rowing boat lifted a row as each swell passes under it


def scene(art, p=0):
    P = PLAN[art]
    T = still(art).copy()
    lane = P['launch']
    if p >= LAUNCH_FROM:
        # the launch goes behind the island: it shows only where the still picture is open river
        before = T.copy()
        lx = N + 1 - (p - LAUNCH_FROM) * LAUNCH_SPEED * (1.0 if art else 0.75)
        launch(T, lx, lane, art)
        hid = ~still(art).water
        T.step[hid], T.name[hid] = before.step[hid], before.name[hid]
    sx, swl = P['skiff']
    rows = []
    for p0, lift in SWELLS:
        if p >= p0:
            t = p - p0
            y = lane + 2 + t * (1.0 + 0.06 * t) * (1.0 if art else 0.8)
            if lane + 2 <= y < swl + 3:
                rows.append((y, 40 if art else 44, N - 1, lift))
    px, seat = P['person']
    clear = still(art).water & ~((np.abs(XX - px - 1.5) < 4) & (YY >= seat - 8) & (YY <= seat + 3))      # no crest beside the person's head
    swells(T, rows, clear)
    stem = skiff(T, sx, swl, art, LIFT.get(p, 0))
    d = P['dock']
    rope(T, stem[0], stem[1] + 1, stem[0] + 2, d[2] + 1)
    person(T, px, seat, 'wave' if p in WAVE else 'sit')
    uncross(T)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    skies = {'golden hour': [(y, pk.shade('on_ti_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
