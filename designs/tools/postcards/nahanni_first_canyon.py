"""First Canyon: two small canoes on a green river between immense limestone walls, and Dall sheep on a ledge, for the Northwest Territories series on a 64x64 LED panel.

The picture: a high clear September sun on the right. The South Nahanni cuts about 1000 m deep here. On the left the wall stands in the sun, cream, grey and ochre beds that climb to each buttress and fall into each gully; on the right it stands in cool slate shade. Between them a hazy
wall closes the gap, and a pale strip of river turns out of sight at its foot. A side valley on the left is full of gold aspen and dark spruce, with crimson bushes on the bank. On two shelves at the right, much nearer to us, stand a ram with curled amber horns, a ewe and a lamb.

Scale, from an eye about 6 m above the water: pixels a metre = rows below the far waterline / eye height. The near canoe is 14 px for 5.2 m, 2.7 px to the metre, and a seated paddler shows 3 px above the rail, 1.1 m; the far one 10 px, 1.9 px to the metre. At the near canoe's scale the wall would be 2700 px tall. At its own foot, one row below the far
waterline, it is about 0.17 px to the metre: 170 px, of which the panel shows the lowest quarter. The sheep are 2.2 times nearer than the near canoe: the ram's back is 6 px above its hooves, 1 m.

The story, one a loop: the canoes cross to the right with a steady stroke and pass behind the sheep's rock; the river is empty for a moment; they come in again at the left. The three sheep watch them go, then the ram and the ewe graze and lift their heads as the canoes come back, and the lamb
takes a step, turns and comes back. Three gold leaves drift down, and the bands of light on the river slip a pixel.

The face: the waterline lies five rows lower and the walls are drawn again, with plain sky for the clock and date. Nothing moves at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'nahanni-first-canyon'
FRAMES, SPEED = 48, 200
META = {"title": "First Canyon", "category": "nature",
        "description": "Two small canoes paddle a green river between the immense limestone walls of First Canyon on the South Nahanni, as white Dall sheep watch from a ledge above the autumn gold. #nahanni #northwestterritories #pixelart"}
# the series' dark pair, for pale skies: a clock in deep indigo and a date in tundra crimson
TEXT = ('#101C54', '#680C34')

# The series' ramps used here, copied from its opener (virginia_falls_nahanni.py): shadow .. full light, 11 steps (0-10). The nt_first_* ones are this design's own.
pk.register_ramps({
    # clear cold autumn day: strong blue (0-1), clear blue (2-3), pale blue (4-5), ice haze (6-7), pale gold over the land (8-10)
    'nt_day': pk.make_ramp(['#4588DA', '#70ACE8', '#9CCBF1', '#C8E3F0', '#F0ECD6', '#FFF2CE']),
    # glacier green: deep pine teal (0-1), green (2-3), jade (4-5), milky jade (6-7), pale (8-10)
    'nt_glacier': pk.make_ramp(['#0C3848', '#14625E', '#30937C', '#70BEA0', '#BCE2C8', '#FAFAE0']),
    # tundra crimson, dwarf birch: plum (0-1), wine (2-3), crimson (4-5), scarlet rose (6-7), pale (8-10)
    'nt_crimson': pk.make_ramp(['#2C1440', '#6A1A46', '#B02840', '#E2503C', '#FC946A', '#FFDCB0']),
    # birch and aspen leaf in September, lit: plum brown (0-1), russet (2-3), amber (4-5), gold (6-7), yellow (8), pale (9-10)
    'nt_gold_leaf': pk.make_ramp(['#40284C', '#8C4C34', '#D28A22', '#F9BE2C', '#FFE064', '#FFF6BC']),
    # spruce, dark and lit: ink blue (0-1), spruce (2-3), green (4-5), sunlit olive (6-7), gold green (8-10)
    'nt_spruce': pk.make_ramp(['#0A1C3C', '#113A48', '#23583E', '#567C3C', '#A4AC4C', '#ECDC8A']),
    # roofs, iron, boots, dark glass: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'nt_iron': pk.make_ramp(['#080A28', '#1C2446', '#3A466A', '#6E7E9A', '#B0BAC8', '#F2EEE0']),
    # Dall sheep, swan, eagle's head: blue violet (0-1), lilac (2-3), pearl (4-5), warm white (6-8), white (9-10)
    'nt_fleece': pk.make_ramp(['#50609A', '#8E9CC8', '#C6CCDE', '#F0E8DC', '#FFF8E6', '#FFFFFA']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nt_skin': pk.make_ramp(['#341A30', '#6C3C36', '#A66A48', '#D69A6C', '#F4C69C', '#FFEAD4']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'nt_hair': pk.make_ramp(['#0A0A22', '#241A30', '#4C303A', '#805644', '#B88860', '#EAC496']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'nt_red_cloth': pk.make_ramp(['#3A1242', '#8C1E42', '#D63A3C', '#F86C50', '#FFAA86', '#FFE4CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'nt_blue_cloth': pk.make_ramp(['#121A4C', '#244480', '#4476B4', '#7CA8D8', '#BCD6EC', '#F8F8F0']),
    # yellow cloth and rubber: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nt_yellow_cloth': pk.make_ramp(['#4C2C50', '#9C5E3C', '#E0A034', '#FED04E', '#FFEA98', '#FFFCE0']),
    # First Canyon's limestone in the sun: violet grey (0-1), warm grey (2-3), grey buff (4-5), pale buff (6-7), cream (8-10); no rose in it
    'nt_first_sun': pk.make_ramp(['#3E4468', '#6E6E84', '#A39A90', '#CDBD9A', '#F0E1B8', '#FFF8DE']),
    # its ochre beds and stains: violet brown (0-1), brown (2-3), ochre (4-5), straw (6-7), pale (8-10)
    'nt_first_ochre': pk.make_ramp(['#423E60', '#7A6454', '#B08A4C', '#D6B062', '#F0D896', '#FFF2CC']),
    # the wall in shade: ink blue (0-1), deep slate (2-3), slate blue (4-5), blue grey (6-7), pale (8-10)
    'nt_first_shade': pk.make_ramp(['#1A2347', '#333F66', '#546484', '#7E8CA2', '#AEB8BC', '#DEE2D8']),
    # far walls in the haze: blue (0-1), silver blue (2-4), pearl (5-6), pale cream (7-10)
    'nt_first_haze': pk.make_ramp(['#5E80B4', '#86A2C6', '#AEBECE', '#D2D2C6', '#F0E6CA', '#FFF6DE']),
})

FINE = ('nt_day',)                    # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='nt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def dashes(T, pieces, ramps=('nt_river',)):
    """Still light on water, laid by hand: (row, first column, last column, step), only where one of `ramps` lies."""
    ok = [T.index(r) for r in ramps]
    for y, a, b, step in pieces:
        for x in range(max(a, 0), min(b, N - 1) + 1):
            if T.name[y, x] in ok:
                T.dot(x, y, ramps[0], step)


def shrubs(T, clumps, ramp='nt_crimson', light=0.0, seed=15):
    """Low bushes: hand-laid ragged domes (column, foot row, half width, height), lit on the upper left."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (y - YY) / b
        n = vn(XX, YY, 1.4, seed + k)
        own = 0.7 * u - 0.7 * v + 0.9 * (n - 0.5)
        T.put((u * u + v * v + 0.7 * (n - 0.5) < 1) & (YY <= y), ramp, np.select([own < -0.5, own < 0.1], [6.4, 4.6], 2.6) + light)


def flying_leaves(T, flights, p):
    """A few gold leaves on the wind: (first pose, first column, first row, columns a pose, rows a pose, poses), each one pixel, dipping as it goes."""
    for k, (start, x, y, dx, dy, long) in enumerate(flights):
        i = p - start
        if 0 <= i < long:
            T.dot(x + dx * i, y + dy * i + 1.4 * math.sin(1.1 * i + k), 'nt_gold_leaf', 8.4 if (i + k) % 2 else 6.6)


# ---- the canyon

# the strata, counted in rows up from the water at the scale 1: (first row, kind, steps added). One table for every wall, so that the same beds run through the whole canyon.
# c: a sheer bed of cream limestone, g: a grey one, o: an ochre one, t: a thin slope of broken stone
STRATA = ((-9, 'g', -0.6), (3, 'c', 0.2), (7, 'o', -0.4), (9, 'g', -0.5), (13, 'c', 0.7), (18, 't', 0.2), (20, 'g', -0.7), (23, 'o', 0.0), (27, 'c', 0.8), (32, 'g', -0.5), (34, 'o', -0.5), (37, 'c', 0.3), (41, 'g', -0.8),
          (44, 'c', 0.7), (50, 't', 0.0), (52, 'g', -0.5), (56, 'c', 0.5), (62, 'o', -0.2), (66, 'c', 0.5), (72, 'g', -0.4), (90, 'g', 0))
KIND = np.array([{'c': 0, 'g': 1, 'o': 2, 't': 3}[k] for _, k, _ in STRATA])


def wall(T, W, level):
    """One immense wall of layered limestone, stepping back behind the next. W: line, its hand-laid outline; foot, the row where it meets its stones; faces, hand-laid (column at the top, column at the foot, step, rows its beds drop there): the
    beds climb to each buttress and fall into each gully, so they break there; scale, the share of the strata's rows at the left and right end of the panel; cracks, (column, first and last row, lean); ramps for cream and ochre."""
    n = W.get('seed', 1)
    tall = W.get('top', 0)
    u = np.clip((YY - tall) / (W['foot'] - tall), 0, 1)
    at = [a + (b - a) * u for a, b, _, _ in W['faces']]
    drop, tone = np.full((N, N), float(W['faces'][0][3])), np.full((N, N), float(W['faces'][0][2]))
    for i, (_, _, step, d) in enumerate(W['faces']):
        tone = np.where(XX >= at[i] - 0.5, step, tone)
        if i:
            d0, part = W['faces'][i - 1][3], np.clip((XX - at[i - 1]) / np.maximum(at[i] - at[i - 1], 1), 0, 1)
            drop = np.where(XX >= at[i - 1], d0 + (d - d0) * part, drop)
    scale = np.interp(XX, [0, 63], W['scale'])
    high = (level + 0.5 - YY - drop * (1.15 - u)) / scale + 0.9 * (vn(XX / 5.0, 0 * XX, 1.0, n) - 0.5)
    bed = np.searchsorted([b for b, _, _ in STRATA], high, side='right') - 1
    bed = np.clip(bed, 0, len(STRATA) - 1)
    on = poly(W['line'], np.round(W.get('rough', 1.6) * (_hash(bed + 0.0, 0 * XX, n) - 0.5))) & (YY <= W['foot'])
    kind = KIND[bed]
    add = np.array([a for _, _, a in STRATA])[bed]
    up, down = np.roll(bed, 1, 0), np.roll(bed, -1, 0)
    slab = _hash(np.floor((XX + 3 * bed) / (3 + 2 * _hash(bed + 0.0, 1.0 + 0 * XX, n))), bed + 0.0, n + 4)
    run = vn(XX / 4.5 + 7.0 * bed, 0 * XX, 1.0, n + 2)
    k = W.get('relief', 1.0)
    s = tone + k * (add + 0.9 * (slab > 0.74) - 0.9 * (slab < 0.22))
    s = s + k * (1.1 * ((up != bed) & (run > 0.34)) - 1.7 * ((down != bed) & (run > 0.28)))
    for x, a, b, lean in W.get('cracks', ()):
        s = s - 1.8 * k * ((XX == np.floor(x + lean * (YY - a) + 0.5)) & (YY >= a) & (YY <= b))
    cream, ochre = W.get('ramps', ('nt_first_sun', 'nt_first_ochre'))
    T.put(on, cream, np.clip(s, 0.6, 9.0))
    T.put(on & (kind == 2) & (s > W.get('warm', 3.4)), ochre, np.clip(s, 0.6, 9.0))
    return on


def scree(T, heaps, ramp='nt_first_sun'):
    """Fans of broken stone at the foot of a wall: hand-laid (outline, step), paler toward the sun, with soft streaks that run down them."""
    for k, (pts, step) in enumerate(heaps):
        T.put(poly(pts), ramp, whole(step - 0.8 * (vn(XX + 0.6 * YY, YY / 4.0, 1.6, 30 + k) > 0.66), 2))


def valley(T, P):
    """A side valley that opens between two walls: its hazy back wall, then hand-laid slopes (outline, step, how much of it is gold), far ones first, each a wood of small crowns: every crown a lit pixel or two over a darker one, gold aspen or dark spruce."""
    back, step = P['valley'][0]
    on = poly(back)
    T.put(on, 'nt_first_haze', whole(step + 1.3 * (_hash((YY + XX // 4) // 3, 0 * XX, 51) > 0.5) - 1.0 * ((YY + XX // 4) % 3 == 2) * (vn(XX / 3.0, YY, 1.0, 52) > 0.4), 2))
    for k, (pts, step, gold) in enumerate(P['valley'][1:]):
        on = poly(pts, 1.4 * (vn(XX, YY, 1.5, 60 + k) - 0.5))
        row = np.floor((YY + (XX % 4 > 1)) / 2)
        crown, up = _hash(np.floor(XX / 2), row, 61 + k), (YY + (XX % 4 > 1)) % 2 == 0
        wood = vn(XX, YY * 1.2, 3.4, 70 + k) + 0.5 * (crown - 0.5) < gold
        s = step + 0.9 * up - 0.7 + 1.0 * (crown - 0.5) + 0.5 * (XX % 2 == 0)
        T.put(on & wood, 'nt_gold_leaf', whole(s, 2))
        T.put(on & ~wood, 'nt_spruce', whole(s - 1.8, 2))


def grove(T, trees):
    """Far trees, 1 to 9 px tall: hand-laid (column, foot row, height, kind): g a gold birch or aspen, s a dark spruce, c a crimson bush; each lit on the left and dark at its foot."""
    for x, foot, tall, kind in trees:
        for j in range(tall):
            y = foot - j
            if kind == 's':
                half = min((tall - 1 - j) * 0.36, 2.4)
                for c in range(-int(half + 0.5 * ((j + x) % 2)), int(half + 0.5 * ((j + x + 1) % 2)) + 1):
                    T.dot(x + c, y, 'nt_spruce', 3.6 if c < 0 else 2.2 if c == 0 else 1.2)
            else:
                v = (j + 0.5) / tall
                half = {'g': 0.31, 'c': 0.85}[kind] * tall * math.sqrt(max(0, 1 - (2 * v - 1.05) ** 2))
                for c in range(-round(half), round(half) + 1):
                    own = c / max(half, 1) - 1.5 * (v - 0.5) + 1.3 * (float(_hash(float(x + c), float(y), 8)) - 0.5)
                    T.dot(x + c, y, 'nt_gold_leaf' if kind == 'g' else 'nt_crimson', (8.2 if own < -0.5 else 6.6 if own < 0.3 else 4.2) - (kind == 'c') * 0.8)


# ---- the river

def river(T, P, p):
    """The clear green river from the far bend to our feet: dark under the shaded wall, pale green under the sunlit one, each lying in it as level bands with ragged breaks that slip a pixel and back once a loop."""
    top = P['level']
    q = YY - top
    shift = np.round(1.3 * np.sin(2 * math.pi * p / BEATS + 1.9 * (YY // 2)) * (q > 3))
    x = XX + shift
    band = vn(x / 7.0, YY // 1 * 1.7, 1.0, 5)
    s = np.interp(q, [0, 2, 6, 12, 22], P['green'])
    shade = np.interp(YY, *zip(*P['edge'])) + 5.0 * (vn(x / 30.0, YY * 1.3, 1.0, 9) - 0.5)
    dark = x < shade
    s = np.where(dark, s - 1.9 + 0.6 * (band > 0.68), s + 1.2 * (band > 0.56) + 0.8 * (band > 0.72) - 0.7 * (band < 0.24))
    T.put(YY >= top, 'nt_glacier', whole(np.clip(s, 0.6, 8.6), 2))
    dashes(T, [(y, a + int(shift[y, 0]), b + int(shift[y, 0]), st) for y, a, b, st in P['glints']], ('nt_glacier',))


# ---- the canoes: the bow on the left; L sunlit rim, M side, D its shaded end, i the dark inside
HULL = {'near': ['L............M', 'LLLLLLLLLLLLMM', '.MMMMMMMMMMMD.'],
        'far': ['L........M', 'LLLLLLLLMM', '.MMMMMMMD.']}
# a paddler from the gunwale up: h hat or hair, s skin, V life jacket toward the sun, v away from it
CREW = {'near': ['.hh', '.sh', 'VVv'], 'far': ['sh', 'Vv']}
# the stroke, four poses: the paddle's pixels from the paddler's left column and the gunwale's row (column, row), a dark shaft then the pale blade: reach, pull, finish, and up across the knees
STROKE = {'near': (((-1, -1), (-2, 0), (-3, 1), (-4, 1), (-4, 2)), ((-1, -1), (-1, 0), (-2, 0), (-2, 1), (-2, 2)), ((0, -1), (0, 0), (1, 1), (1, 2)), ((0, -1), (-1, -1), (-2, -2), (-2, -2))),
          'far': (((-1, -1), (-2, 0), (-3, 1)), ((-1, -1), (-1, 0), (-1, 1)), ((0, 0), (1, 1), (2, 2)), ((-1, -1), (-2, -2), (-3, -3)))}
SEATS = {'near': (3, 9), 'far': (2, 6)}


def gone(p):
    """How far a canoe has come at pose p: three columns a pose while the paddles pull and two while they swing back, 80 columns a loop, so that it is out of sight for a while before it comes in again."""
    return p // 4 * 10 + (0, 3, 6, 8)[p % 4]


def canoe(T, size, x, foot, p, hull, people, clear):
    """A canoe going left, its waterline on row `foot`, two people in it. clear: the first column where it may show (the sheep's rock hides the rest)."""
    H = HULL[size]
    x = N - (N - x + gone(p)) % 80
    for r, a, b, st in ((0, 1, 4, 6.6), (1, 3, 7, 5.6), (1, 9, 11, 5.2)):
        dashes(T, [(foot + r, x + len(H[0]) - 1 + a, x + len(H[0]) - 1 + b, st)], ('nt_glacier',))
    C = Tones()
    C.sprite(H, x, foot, dict(L=(hull, 6.6), M=(hull, 4.8), D=(hull, 3.0), i=(hull, 1.2)))
    rim = foot - 1
    for c, who in zip(SEATS[size], people):
        C.sprite(CREW[size], x + c, rim - 1, who)
    for c, who in zip(SEATS[size], people):
        shaft = STROKE[size][p % 4]
        for i, (a, b) in enumerate(shaft):
            C.dot(x + c + a, rim + b, 'nt_first_ochre', 8.8 if i >= len(shaft) - (2 if size == 'near' else 1) else 3.0)
    for k in range(1, len(H[0]) - 1):
        for r, st in ((1, 0.8), (2, 1.8)):
            if 0 <= x + k < N and (r == 1 or k % 5 > 1):
                C.dot(x + k + r - 1, foot + r, 'nt_glacier', st)
    on = (C.step >= 0) & (XX >= clear)
    for i, name in enumerate(C.names):
        T.put(on & (C.name == i), name, C.step)


# ---- the sheep, facing right: W sunlit wool, w wool in shade, l a far leg, k a hoof, e the eye, n the nose, O the ram's horn in the sun, o its dark side, q the ewe's short horn
RAM = {'up': ['......OOo.', '.....OoWO.', '......OWWW', '.WWWWWOOWn', 'WWWWWWWW..', 'WWWWWWWw..', '.Wwwwwww..', '.Wl...Wl..', '.kk...kk..'],
       'mid': ['.......OO.', '.WWWWWOoWO', 'WWWWWWWOWW', 'WWWWWWWWWn', '.Wwwwwww..', '.Wl...Wl..', '.kk...kk..'],
       'down': ['.WWWWW....', 'WWWWWWWOO.', 'WWWWWWOoWO', '.WwwwwwOWW', '.Wl...WlWn', '.kk...kk..']}
EWE = {'up': ['.....qq...', '....q.WW..', '......WeWn', '.WWWWWWW..', 'WWWWWWWw..', '.wwwwww...', '.Wl..Wl...', '.kk..kk...'],
       'mid': ['......qq..', '.WWWWqWW..', 'WWWWWWWeWn', 'WWWWWWWw..', '.wwwwww...', '.Wl..Wl...', '.kk..kk...'],
       'down': ['.WWWWW....', 'WWWWWWWqq.', 'WWWWWWWqWW', '.wwwwww.eW', '.Wl..Wl.WW', '.kk..kk..n']}
LAMB = {'stand': ['...wW..', '....WWn', 'WWWWW..', 'wWWWw..', '.wwww..', '.W..l..', '.k..k..'],
        'step': ['...wW..', '....WWn', 'WWWWW..', 'wWWWw..', '.wwww..', '..Wl...', '..kk...']}
WOOL = dict(W=('nt_fleece', 8.2), w=('nt_fleece', 4.6), l=('nt_fleece', 3.4), k=('nt_iron', 5.0), e=('nt_fleece', 0.4), n=('nt_iron', 4.4), O=('nt_first_ochre', 5.4), o=('nt_first_ochre', 2.4), q=('nt_first_ochre', 4.2))


def flock(T, P, p):
    for who, pose, dx, flip in acts(p):
        x, foot = P['sheep'][who]
        T.sprite({'ram': RAM, 'ewe': EWE, 'lamb': LAMB}[who][pose], x + dx, foot, WOOL, flip=flip)


# who does what: (first pose, pose of the drawing, columns moved, turned round); all three watch the canoes go by, then the ram and the ewe graze, and the lamb takes a step and comes back
ACTS = {'ram': ((0, 'up', 0, False), (11, 'mid', 0, False), (12, 'down', 0, False), (18, 'mid', 0, False), (19, 'up', 0, False)),
        'ewe': ((0, 'up', 0, False), (6, 'mid', 0, False), (7, 'down', 0, False), (14, 'down', 1, False), (21, 'mid', 1, False), (22, 'up', 1, False), (27, 'up', 0, False)),
        'lamb': ((0, 'stand', 0, False), (3, 'step', 0, False), (4, 'stand', 1, False), (15, 'stand', 1, True), (17, 'step', 1, True), (18, 'stand', 0, True), (24, 'stand', 0, False))}


def acts(p):
    """What each animal does at pose p: (animal, drawing, columns moved, turned round)."""
    return [(who,) + [a for a in ACTS[who] if a[0] <= p][-1][1:] for who in ('ewe', 'ram', 'lamb')]


def ledge(T, P):
    """The sheep's two shelves, much nearer than the walls: each a lit lip, then beds of the same rock that fall away into shade. P['shelves']: (outline, row of the lip, rows of half-light below it, steps of the shade)."""
    T.put(poly(P['back']), 'nt_first_shade', whole(1.6 + 0.5 * (vn(XX, YY * 1.5, 3.0, 23) > 0.66), 2))
    for k, (pts, lip, soft, deep) in enumerate(P['shelves']):
        on = poly(pts)
        q = YY - lip + 0.10 * XX
        bed = np.searchsorted([1, 4, 6, 10, 13, 17], q)
        slab = _hash(np.floor((XX + 4 * bed) / (4 + 3 * _hash(bed + 0.0, 2.0 + 0 * XX, 9 + k))), bed + 0.0, 14 + k)
        joint = np.roll(bed, -1, 0) != bed
        s = deep + 0.5 * (bed % 2) + 1.1 * (slab > 0.66) - 0.8 * (slab < 0.25) - 1.2 * (joint & (slab < 0.8))
        T.put(on, 'nt_first_shade', np.clip(s, 0.6, 9))
        T.put(on & (q < soft + 1.6 * (slab - 0.5)), 'nt_first_sun', whole(np.clip(5.2 - 0.5 * q + 0.8 * (slab > 0.6) - 1.0 * joint, 1, 9), 2))
        T.put(on & (YY <= lip), 'nt_first_sun', np.where(slab > 0.2, 8.4, 7.0))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.75), (8, 2.0), (18, 4.5), (40, 7)], level=42, green=(6.6, 5.6, 4.6, 3.6, 2.6),
        walls=(
            dict(line=((20, 22), (23, 19), (25, 16), (27, 14), (29, 15), (31, 18), (35, 20), (44, 21), (44, 43), (20, 43)), foot=42, top=14, faces=((20, 20, 4.2, 1), (26, 25, 5.6, 0), (31, 31, 3.8, 1), (38, 38, 5, 0)), scale=(0.6, 0.7), relief=0.5,
                 ramps=('nt_first_haze', 'nt_first_haze'), seed=3, rough=1.0),
            dict(line=((31, 42), (31.5, 33), (33, 31), (33.5, 25), (35, 23), (35.5, 16), (37, 14), (37.5, 8), (40, 6), (41, 1), (44, -1), (66, -1), (66, 43), (31, 43)), foot=42, top=0,
                 faces=((34, 30, 6.6, 1), (39, 36, 4.4, 0), (43, 40, 7.2, 2), (47, 46, 5.0, 0), (51, 51, 3.2, 3), (60, 60, 3.2, 3)), scale=(0.72, 1.05), cracks=((42, 18, 29, -0.1), (45, 5, 14, 0.1), (45, 26, 36, -0.1)), seed=5, rough=1.2),
            dict(line=((58, 44), (58, 33), (59.4, 30), (59.4, 22), (58, 20), (58, 11), (59.4, 9), (59.4, 3), (61, -1), (66, -1), (66, 45)), foot=44, top=0, faces=((60, 58, 7.4, 2), (64, 63, 4.6, 0)), scale=(0.8, 1.2), seed=8),
            dict(line=((-2, -2), (16, -2), (17, 3), (20, 5), (20.5, 12), (23, 14), (23.5, 22), (25, 24), (25.5, 32), (27, 34), (27, 43), (-2, 43)), foot=42, top=0,
                 faces=((-2, -2, 2.2, 0), (9, 12, 3.4, 3), (14, 18, 2.2, 0), (19, 23, 4.2, 2), (25, 27, 4, 0)), scale=(1.15, 0.75), ramps=('nt_first_shade', 'nt_first_shade'), cracks=((11, 4, 16, 0.1), (6, 10, 22, 0.1), (19, 16, 27, 0.1)), seed=2, relief=1.0)),
        valley=((((49, 9), (60, 7), (60, 43), (51, 43), (51, 22)), 5.6), (((62, 19), (59, 22), (56, 27), (53, 32), (49, 36), (49, 43), (62, 43)), 5.6, 0.62), (((50, 25), (52, 28), (55, 33), (58, 38), (60, 43), (45, 43), (47, 37), (49, 31)), 5.0, 0.36)),
        scree=((((30, 44), (32, 38), (37, 40), (43, 44)), 6.0),),
        trees=((53, 41, 7, 's'), (58, 41, 8, 's'), (55, 42, 5, 'g'), (61, 43, 6, 'g'), (50, 43, 4, 'g'), (63, 45, 9, 's'), (58, 45, 6, 'g'), (54, 45, 5, 'g'), (56, 45, 5, 's'), (48, 44, 3, 's'), (46, 44, 3, 'g'), (51, 45, 2, 'c'), (61, 46, 2, 'c'), (43, 43, 2, 's'), (40, 43, 2, 'g'), (36, 42, 2, 'g')),
        edge=((42, 27), (46, 28), (52, 27), (63, 20)),
        glints=((43, 28, 33, 8.4), (45, 30, 36, 7.4), (58, 44, 49, 6.6), (60, 50, 57, 6.4), (61, 41, 45, 6.2)),
        back=((-2, 30), (14, 30), (17, 34), (20, 40), (20, 50), (-2, 50)),
        shelves=((((-2, 34), (10, 34), (13, 35), (12, 38), (9, 41), (4, 42), (-2, 41)), 34, 2, 2.6), (((-2, 47), (19, 47), (22, 48), (22, 53), (24, 57), (25, 61), (27, 66), (-2, 66)), 47, 4, 2.8)),
        sheep=dict(ram=(11, 46), ewe=(1, 33), lamb=(1, 46)), near=(44, 58), far=(30, 52), clear=19, bushes=((23, 63, 3, 2.4), (18, 64, 3.4, 3.4), (12, 64, 2.6, 2.2)), leaves=((1, 12, 37, 1, 0.6, 22), (9, 5, 44, 1, 0.5, 20), (5, 17, 45, 1, 0.4, 20))),
    False: dict(
        sky=[(0, 0.25), (4, 1.5), (24, 1.5), (29, 3), (46, 6)], level=47, green=(6.2, 5.0, 4.0, 3.1, 2.3),
        walls=(
            dict(line=((14, 33), (17, 31), (19, 29), (21, 27), (23, 28), (25, 30), (33, 32), (33, 48), (14, 48)), foot=47, top=27, faces=((14, 14, 4.2, 1), (22, 21, 5.6, 0), (26, 26, 3.8, 1), (33, 33, 5, 0)), scale=(0.5, 0.6), relief=0.5,
                 ramps=('nt_first_haze', 'nt_first_haze'), seed=3, rough=1.0),
            dict(line=((24, 47), (24.5, 42), (26, 40), (26.5, 36), (28, 34), (28.5, 30), (31, 28), (36, 27), (42, 27.4), (46, 26), (47, 22), (49, 19), (54, 17), (54, 48), (24, 48)), foot=47, top=26,
                 faces=((28, 23, 6.6, 1), (31, 29, 4.4, 0), (34, 33, 7.2, 1), (39, 39, 5.0, 0), (43, 43, 3.2, 2), (53, 53, 3.2, 2)), scale=(0.5, 0.75), cracks=((36, 31, 38, 0.0),), seed=5, rough=1.2),
            dict(line=((50, 49), (50, 38), (51, 36), (51, 27), (49.6, 25), (49.6, 18), (51, 16), (51.6, 9), (54, 7), (55, 2), (58, -1), (66, -2), (66, 50)), foot=49, top=0, faces=((52, 49, 7.2, 3), (56, 53, 4.6, 0), (60, 58, 7, 3), (64, 63, 4.6, 0)), scale=(0.7, 1.15), cracks=((58, 10, 24, 0.05), (61, 28, 38, 0)), seed=8, rough=1.2),
            dict(line=((-2, -2), (11, -2), (11.6, 4), (13, 6), (13.4, 14), (15, 16), (15, 24), (17, 26), (17.5, 36), (19, 38), (20, 48), (-2, 48)), foot=47, top=0,
                 faces=((-2, -2, 2.2, 0), (6, 8, 3.4, 3), (9, 13, 2.2, 0), (13, 17, 4.2, 2), (16, 20, 4, 0)), scale=(1.15, 0.75), ramps=('nt_first_shade', 'nt_first_shade'), cracks=((8, 8, 20, 0.1), (4, 14, 26, 0.1), (13, 20, 32, 0.1)), seed=2, relief=1.0)),
        valley=((((42, 27), (48, 23), (52, 22), (52, 48), (43, 48), (44, 36)), 5.6), (((54, 29), (51, 32), (48, 36), (45, 40), (42, 43), (42, 48), (54, 48)), 5.6, 0.62), (((42, 34), (45, 37), (48, 41), (51, 48), (38, 48), (40, 42)), 5.0, 0.36)),
        scree=((((23, 49), (25, 44), (29, 46), (35, 49)), 6.0), (((51, 50), (56, 45), (60, 42), (66, 40), (66, 51)), 6.0)),
        trees=((45, 46, 7, 's'), (49, 47, 8, 's'), (47, 47, 5, 'g'), (42, 48, 4, 'g'), (55, 49, 8, 's'), (51, 49, 6, 'g'), (45, 49, 5, 'g'), (48, 49, 5, 's'), (59, 50, 6, 'g'), (63, 50, 7, 's'), (40, 48, 3, 's'), (37, 48, 3, 'g'), (48, 50, 2, 'c'), (57, 50, 2, 'c'), (33, 48, 2, 's'), (29, 47, 2, 'g')),
        edge=((47, 20), (51, 21), (57, 20), (63, 16)),
        glints=((48, 21, 25, 8.4), (50, 23, 29, 7.4), (61, 40, 46, 6.4), (62, 50, 55, 6.2)),
        back=((-2, 33), (14, 33), (17, 38), (20, 43), (21, 52), (-2, 52)),
        shelves=((((-2, 37), (9, 37), (12, 38), (10, 41), (7, 44), (3, 45), (-2, 44)), 37, 2, 2.6), (((-2, 50), (18, 50), (21, 51), (21, 56), (22, 60), (23, 66), (-2, 66)), 50, 4, 2.8)),
        sheep=dict(ram=(10, 49), ewe=(1, 36), lamb=(1, 49)), near=(42, 61), far=(27, 57), clear=17, bushes=((19, 63, 3, 2.2), (14, 64, 3.2, 3.2), (8, 64, 2.6, 2)), leaves=((1, 15, 42, 1, 0.55, 22), (9, 7, 49, 1, 0.45, 20), (5, 19, 50, 1, 0.35, 20))),
}


def scene(art, p=0):
    """One pose as a picture."""
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    for W in P['walls']:
        wall(T, W, P['level'])
    river(T, P, p)
    valley(T, P)
    scree(T, P['scree'])
    grove(T, P['trees'])
    step, name = T.step.copy(), T.name.copy()
    uncross(T)
    wet = name == T.index('nt_glacier')          # the river moves, so it keeps its own tones
    T.step[wet], T.name[wet] = step[wet], name[wet]
    canoe(T, 'far', P['far'][0], P['far'][1], p, 'nt_blue_cloth', (dict(h=('nt_hair', 1), s=('nt_skin', 7), V=('nt_red_cloth', 5.6), v=('nt_red_cloth', 4)), dict(h=('nt_hair', 1), s=('nt_skin', 4), V=('nt_yellow_cloth', 6), v=('nt_yellow_cloth', 4.4))), P['clear'])
    canoe(T, 'near', P['near'][0], P['near'][1], p, 'nt_red_cloth', (dict(h=('nt_hair', 1), s=('nt_skin', 5), V=('nt_yellow_cloth', 6.6), v=('nt_yellow_cloth', 4.6)), dict(h=('nt_blue_cloth', 3), s=('nt_skin', 7.6), V=('nt_yellow_cloth', 6.6), v=('nt_yellow_cloth', 4.6))), P['clear'])
    ledge(T, P)
    shrubs(T, P['bushes'], light=-0.6)
    flock(T, P, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    im = im[:, ::-1].copy()              # painted with the sun on the left, as the helpers have it, and turned over: the sun stands on the right here
    G = Tones()
    flying_leaves(G, P['leaves'], p)
    G.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        pose = [np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([pose[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'canyon')


if __name__ == '__main__':
    skies = {'day': [(y, pk.shade('nt_day', s)) for y, s in PLAN[False]['sky'][1:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
