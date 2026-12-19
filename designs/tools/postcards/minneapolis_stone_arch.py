"""Stone Arch Bridge: cyclists cross the old stone arch bridge above the river falls in Minneapolis at blue hour. One of the Minnesota series.

The picture: a low pale granite and limestone bridge, level from edge to edge, on a row of round arches; the dark river under it and one low, wide step of falls in front; behind it the far bank's trees, the old riverside mills at the left
(brick, pale stone, grain silos) and plain towers with lit windows against deep blue and a last band of rose.

The bridge as laid out. Art version: the coping on row 28, a string course on row 32, every crown on row 34, every foot on row 47; openings 16, 14, 12 and 10 px wide, piers 4, 3, 2 and 1 px, so that from arch to arch it is 20, 17 and then
14 px. Face: coping 38, string course 42, crowns 44, feet 53; openings 14, 12, 10, 8 and 6 px, piers 4, 3, 2, 1 and 1 px, 18, 15, 12 and then 9 px from arch to arch. Each opening is a true half circle on plumb sides, the same to the left
and the right of its middle; a 1 px shade on the right is the lining of the arch. The even narrowing stands for the curve of the real bridge; the deck never leaves its row. There is a lamp over the middle of each pier.

Scale: people are 8 px for 1.7 m, so the 5 px parapet behind them is 1.06 m. A bicycle with its rider is 10 x 9 px, 2.1 x 1.9 m, a little large so that the wheels stay open rings. The bridge is far smaller than life against its people: its
real arches are about 24 to 30 m wide, which would be more than 110 px. We look from slightly above, so the riders show whole over the near parapet, with the far one behind them. In life the rail is iron on a low stone kerb, and one part of the bridge
is a steel truss; here it is stone and arches all the way. The real falls lie upstream, behind the bridge.

The story, one a loop: three cyclists ride across one after another, 4 px a pose on a lap of 128 px, so each is wholly out of the panel before it comes in again. While the deck by the parents is clear, their child runs along the parapet and back.
Four windows go on or off slowly and change back, the falls slide down a row a pose and the water holds the lights.

The face: plain sky for the clock and date between the mill and the towers; nothing moves at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'minneapolis-stone-arch'
FRAMES, SPEED = 48, 200
META = {"title": "Stone Arch Bridge", "category": "creative",
        "description": "Cyclists cross an old stone arch bridge above the river falls in Minneapolis at blue hour, with the old mills beside it and the city's windows lighting up behind. #minnesota #minneapolis #pixelart"}
# the series' light pair, for dusk and night: a clock in birch white and a date in fair-light pink
TEXT = ('#FFFAEC', '#FFC2DC')

# The series' ramps, from its opener: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # blue hour: deep blue (0-1), cobalt (2-3), blue (4-5), steel lilac (6-7), rose ember (8-10)
    'mn_blue': pk.make_ramp(['#0A1C4E', '#143A86', '#2E62B4', '#7392CE', '#CBA8C4', '#FFC8A0']),
    # water at night with lamps and a city in it: ink (0-1), night blue (2-4), violet (5-6), rose amber (7-8), lamp gold (9-10)
    'mn_night_water': pk.make_ramp(['#070F2E', '#0F2A58', '#28488A', '#7E6CA4', '#E89C7C', '#FFDC90']),
    # North Shore rock, black and red-brown: ink (0-1), plum slate (2-3), brown slate (4-5), red brown (6-7), lit edge (8-10)
    'mn_basalt': pk.make_ramp(['#10142E', '#2A2A46', '#4C4256', '#7E5A58', '#BC8A70', '#F6CFA4']),
    # white paint, boats, aprons: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mn_white': pk.make_ramp(['#4C68A4', '#8AA2CC', '#C4D0E2', '#EEEAE2', '#FFF8E8', '#FFFFFA']),
    # roofs, iron, boots, tyres: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'mn_iron': pk.make_ramp(['#0A0E28', '#1E2A46', '#3C4C68', '#70829A', '#B2BEC8', '#F2EEE0']),
    # lamps, lit windows, what stands in lamplight: night violet (0-1), plum (2-3), russet (4-5), amber (6-7), honey (8), cream (9-10)
    'mn_lamp': pk.make_ramp(['#1C2058', '#55305E', '#B0584A', '#F8A040', '#FFD878', '#FFF9DC']),
    # fair-light teal: ink blue (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), pale (8-10)
    'mn_teal': pk.make_ramp(['#101C50', '#14587C', '#1CA0A4', '#4CDCC8', '#AAF6E0', '#F4FFF8']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'mn_skin': pk.make_ramp(['#381A2E', '#6E3C34', '#A66A46', '#D69A6A', '#F4C69C', '#FFEAD6']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'mn_hair': pk.make_ramp(['#0C0A20', '#26182E', '#4E3038', '#805444', '#B8865E', '#E8C294']),
    # fair hair, then grey: use 3 to 6 for fair; umber (0-1), honey brown (2-3), fair (4-6), pale (7-10)
    'mn_fair_hair': pk.make_ramp(['#4C3040', '#8E6040', '#CC9A50', '#F0CC7C', '#FFE8B0', '#FFF8DE']),
    # the green canoe, green paint and green cloth: ink green (0-1), deep green (2-3), green (4-5), leaf green (6-7), sunlit (8-10)
    'mn_canoe': pk.make_ramp(['#0A2A34', '#0F5440', '#1E8A48', '#58BC54', '#B2E278', '#F4FCC8']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'mn_red_cloth': pk.make_ramp(['#3C1240', '#8A1E40', '#D03C3C', '#F46A4E', '#FFA884', '#FFE2CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'mn_blue_cloth': pk.make_ramp(['#121C4C', '#25447E', '#4474AE', '#7CA8D4', '#BAD6EC', '#F8F8F2']),
    # yellow cloth and raincoats: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'mn_yellow_cloth': pk.make_ramp(['#4E2C4C', '#9C5E3C', '#DC9C38', '#FCCC50', '#FFE998', '#FFFBE0']),
    # orange life jackets and cloth: wine (0-1), red orange (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'mn_orange_cloth': pk.make_ramp(['#481840', '#A4382E', '#F06A28', '#FF9E48', '#FFCC90', '#FFF2DA']),
    # violet cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'mn_violet_cloth': pk.make_ramp(['#241A56', '#4E3484', '#8258B0', '#B692D4', '#E2CAEC', '#FFF6FA']),
    # ---- this design's own
    # the bridge's pale granite and limestone at blue hour: night violet (0-1), blue mauve (2-3), dove (4-5), buff (6-7), lamplit honey cream (8-10)
    'mn_arch_stone': pk.make_ramp(['#232A5C', '#545A90', '#8F8CAE', '#CDB4A8', '#F8D89C', '#FFF4D0']),
    # the towers at blue hour: ink (0-1), deep blue (2-3), slate blue (4-5), dusk blue (6-7), last light (8-10)
    'mn_arch_tower': pk.make_ramp(['#0B1238', '#15245A', '#25407E', '#4A68A8', '#8C98C8', '#E0B8C8']),
    # the mills' brick at blue hour: ink plum (0-1), plum (2-3), dusk brick (4-5), rose brick (6-7), lit (8-10)
    'mn_arch_brick': pk.make_ramp(['#1E1440', '#42204E', '#743A58', '#A65C62', '#DC9878', '#FFDCA8']),
    # falling water at blue hour: night blue (0-1), blue (2-3), sky blue (4-5), pale blue (6-7), white (8-9), lamplit (10)
    'mn_arch_fall': pk.make_ramp(['#132A5C', '#2C5698', '#6A98D0', '#B2CCEA', '#EEF0F4', '#FFF2D4']),
    # the far bank's trees at blue hour: ink (0-1), blue green (2-4), dim green (5-7), lamplit (8-10)
    'mn_arch_trees': pk.make_ramp(['#0A1636', '#10284C', '#1B4458', '#3A6A60', '#8C9A6C', '#E8D49C']),
})
FINE = ('mn_blue',)          # laid in quarter steps; the other ramps in half steps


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


def sky(T, stops, glow=None, ramp='mn_blue'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the city behind: far blocks first

PAINT = {'d': ('mn_arch_tower', 2.0, 0.8, 5.0), 'g': ('mn_arch_tower', 3.4, 1.8, 7.0), 's': ('mn_arch_stone', 1.8, 0.8, 4.2), 'b': ('mn_arch_brick', 2.6, 1.2, 5.0)}


def tower(T, x, wide, top, foot, paint, side, cap=(), panes=()):
    """One plain block: a front, `side` columns turned away from the last light on its right, a 1 px lit edge on its left. cap: (first column from x, columns, rows up) pieces on its flat roof.
    panes: lit windows laid by hand, (column from x, row from the top, columns)."""
    ramp, front, shade, edge = PAINT[paint]
    for dx, long, high in ((0, wide, 0),) + tuple(cap):
        here = (XX >= x + dx) & (XX < x + dx + long) & (YY >= top - high) & (YY <= foot)
        turned = XX >= x + wide - side
        T.put(here, ramp, np.where(turned, shade, front))
        T.put(here & (XX == x + dx) & ~turned, ramp, edge)
    for dx, dy, long in panes:
        for i in range(long):
            if top + dy <= foot:
                T.dot(x + dx + i, top + dy, 'mn_lamp', 8.0 if (dx + dy) % 3 else 6.8)


def mill(T, x, wide, top, foot, paint, side, rows, gap, lit, light=0.0):
    """An old mill: a broad plain wall, a pale coping, small windows in level rows `rows` apart and `gap` columns apart, most of them dark; lit: the (column, floor) of those with a light in them."""
    ramp, front, shade, edge = {'brick': ('mn_arch_brick', 4.2, 2.2, 6.4), 'pale': ('mn_arch_stone', 4.4, 2.4, 6.4)}[paint]
    here = (XX >= x) & (XX < x + wide) & (YY >= top) & (YY <= foot)
    turned = XX >= x + wide - side
    T.put(here, ramp, np.where(turned, shade, front) + light)
    T.put(here & (YY == top), ramp, np.where(turned, shade + 1.4, edge) + light)
    for n, y in enumerate(range(top + 2, foot, rows)):
        for m, c in enumerate(range(x + 1, x + wide - side, gap)):
            T.dot(c, y, *(('mn_lamp', 8.4) if (m, n) in lit else (ramp, 1.4 + light)))


def silos(T, x, each, many, top, foot, house, light=0.0):
    """A row of plain grain silos: `many` pale tubes, `each` columns wide, lit at the left and shaded at the right, with a plain headhouse on top; house: (first column from x, columns, rows)."""
    tones = {3: (5.6, 4.4, 2.6), 4: (4.8, 5.8, 4.2, 2.6)}[each]
    dx, wide, tall = house
    T.put((XX >= x + dx) & (XX < x + dx + wide) & (YY >= top - tall) & (YY < top), 'mn_arch_stone', np.where(XX < x + dx + wide - 1, 4.2, 2.2) + light)
    for c in range(each * many):
        T.put((XX == x + c) & (YY >= top) & (YY <= foot), 'mn_arch_stone', tones[c % each] + light)
        T.dot(x + c, top, 'mn_arch_stone', tones[c % each] + 1.0 + light)


def bank(T, crest, foot, seed=4):
    """The trees of the far bank behind the deck: one low dark mass under a hand-laid crest of (first column, row) steps."""
    at = [c for c, _ in crest]
    top = np.array([r for _, r in crest], float)[np.clip(np.searchsorted(at, XX, side='right') - 1, 0, len(at) - 1)]
    n = vn(XX, YY * 1.2, 2.4, seed + 1)
    T.put((YY >= top) & (YY <= foot), 'mn_arch_trees', whole(1.8 + 1.0 * (n > 0.6) + 1.0 * (YY - top < 1), 1))


def windows(T, rows, p):
    """The few windows that change: (column, row, columns, the pose it starts at, whether it is lit at first). Each goes the other way over six poses, stays 10 poses and goes back, through plum and rose."""
    for x, y, long, at, on in rows:
        q = (p - at) % BEATS
        much = min(1, q / 6) if q < 16 else max(0, 1 - (q - 16) / 6)
        for i in range(long):
            T.dot(x + i, y, 'mn_lamp', 8.0 - 7.0 * much if on else 1.0 + 7.0 * much)


# ---- the bridge

def half(r, i):
    """How far the opening of an arch of radius r reaches to each side of its middle line, i rows below its crown: a true half circle, then plumb."""
    return r if i >= r else max(1, math.floor(math.sqrt(r * r - (r - i - 0.5) ** 2) + 0.5))


def piers(P):
    """The arches as laid out: the first column and the width of each opening."""
    out, x = [], P['start']
    for wide, pier in P['arches']:
        out.append((x, wide))
        x += wide + pier
    return out


def lamps_at(P):
    """The lamps' left columns: one above the middle of each pier, so that they narrow evenly with the arches."""
    return list(P['lamps'])


def opening(P):
    on = np.zeros((N, N), bool)
    for x, wide in piers(P):
        for y in range(P['crown'], P['foot'] + 1):
            h = half(wide // 2, y - P['crown'])
            on[y, max(0, x + wide // 2 - h):max(0, x + wide // 2 + h)] = True
    return on


def glow_at(P, reach, flat=1.0):
    """How much lamplight falls on each pixel, 0 to 1, from the nearest lamp."""
    d = np.min([np.hypot(XX - x - 0.5, (YY - P['deck'] + 4) * flat) for x in lamps_at(P)], 0)
    return np.exp(-(d / reach) ** 2)


def far_wall(T, P):
    """The far parapet behind the riders, 5 rows or about 1 m high, with a lamp on it over every pier and a pool of light round each."""
    D = P['deck']
    T.put((YY >= D - 5) & (YY < D), 'mn_arch_stone', whole(3.4 + 4.0 * glow_at(P, 5.0) + 1.0 * (YY == D - 5) - 0.6 * (YY == D - 2) + 1.4 * (YY == D - 1), 2))


def bridge(T, P):
    """The near face: the coping on the one row `deck`, the parapet, a string course, and the arches; every foot on the row `foot`."""
    D, crown, foot = P['deck'], P['crown'], P['foot']
    hole = opening(P)
    wall = (YY >= D) & (YY <= foot) & ~hole
    course = np.floor((YY - D) / 2)
    block = _hash(np.floor((XX + 2.0 * (course % 2) + course) / 4), course, 3)
    s = 4.2 + 0.7 * (block > 0.66) - 0.7 * (block < 0.28)
    s = s - 1.6 * np.clip((YY - crown - 2) / (foot - crown), 0, 1) + 2.2 * glow_at(P, 7.0, 0.62)
    ring = np.zeros((N, N), bool)
    for dy, dx in ((1, 0), (0, 1), (0, -1), (1, 1), (1, -1)):
        ring |= np.roll(np.roll(hole, -dy, 0), dx, 1)
    ring &= wall & (YY < crown + 7)
    s = np.where(ring, 6.2, s)
    T.put(wall, 'mn_arch_stone', whole(s, 2))
    T.put(YY == D, 'mn_arch_stone', whole(7.4 + 1.8 * glow_at(P, 6.0), 2))
    T.put(YY == D + 1, 'mn_arch_stone', 2.8)
    T.put(YY == D + 4, 'mn_arch_stone', 6.0)
    T.put(YY == D + 5, 'mn_arch_stone', 2.8)
    for x, wide in piers(P):                             # the lining of each arch, on the side turned to us
        for y in range(crown, foot + 1):
            h = half(wide // 2, y - crown)
            for i in range(P['lining']):
                T.dot(x + wide // 2 + h - 1 - i, y, 'mn_arch_stone', 1.8 - 0.8 * i)
    T.put((YY == foot) & ~hole, 'mn_arch_stone', 1.6)


def lamps(T, P):
    """Each lamp two pixels wide and two high, and its faint halo on the trees behind."""
    near = np.min([np.hypot(XX - x - 0.5, YY - P['deck'] + 6.5) for x in lamps_at(P)], 0)
    T.step = np.where(T.name == T.index('mn_arch_trees'), T.step + np.where(near < 2.2, 2.4, np.where(near < 3.6, 1.2, 0)), T.step)
    for x in lamps_at(P):
        for i in (0, 1):
            T.dot(x + i, P['deck'] - 7, 'mn_lamp', 9.0)
            T.dot(x + i, P['deck'] - 6, 'mn_lamp', 7.6)


# ---- the river and the falls

def river(T, top, low, seed=5):
    """Dark water, its tone falling toward us, in long level pieces."""
    s = np.interp(YY, [top, low], [4.8, 2.0])
    n = vn(XX / 7.0, YY * 1.1, 1.0, seed)
    T.put((YY >= top) & (YY <= low), 'mn_night_water', whole(s + 0.8 * (n > 0.7) - 0.6 * (n < 0.26), 2))


def lights(T, pieces, p):
    """What the water holds of the lamps and the sky: level pieces laid by hand on every second row, (row, first column, columns, step), each swelling and dimming once a loop."""
    for n, (y, x, long, step) in enumerate(pieces):
        for i in range(long):
            if 0 <= x + i < N and T.names[T.name[y, x + i]] == 'mn_night_water':
                T.dot(x + i, y, 'mn_night_water', step + 0.7 * math.sin(2 * math.pi * (p / BEATS + 0.37 * n)))


def falls(T, P, p, seed=4):
    """The falls: one level, wide, low step across the whole river. Threads of 1 px, gathered in pale tongues with blue water between, slide down a row a pose; broken foam at its foot, the dark pool below."""
    lip, foot = P['lip'], P['pool']
    at = np.mod(YY - p + np.floor(16 * _hash(XX, 0 * XX, seed)), 16)
    tongue = vn(XX, 0 * XX, 3.4, seed + 11)
    body = 4.4 + 3.6 * np.clip(1.6 * (tongue - 0.22), 0, 1) + 0.9 * (_hash(XX, 0 * XX + 5, seed) - 0.5) + 0.8 * (at < 6) - 0.8 * (at > 11) - 0.45 * (YY - lip - 1)
    T.put((YY >= lip) & (YY < foot), 'mn_arch_fall', whole(body, 2))
    T.put(YY == lip, 'mn_arch_fall', whole(6.4 + 2.4 * (tongue > 0.36), 1))
    up = np.floor(0.4 + 1.9 * vn(XX, 0 * XX, 2.8, seed + 2))
    T.put((YY >= foot - up) & (YY <= foot), 'mn_arch_fall', np.where(YY - foot + up < 1, 8.6, 7.4))
    T.put(YY > foot, 'mn_night_water', whole(2.6 + 0.8 * (vn(XX / 5.0, YY, 1.0, 7) > 0.6), 2))
    T.put((YY == foot + 1) & (vn(XX, 0 * XX, 2.6, seed + 5) > 0.45), 'mn_arch_fall', 4.6)
    for x, rows in P['rocks']:
        T.sprite(rows, x, foot, dict(k=('mn_basalt', 0.8), K=('mn_basalt', 2.6), l=('mn_basalt', 4.6)))


# ---- people on the deck, 8 px to 1.7 m: the parapet's 5 px are 1.06 m, a bicycle's 10 px 2.1 m

CYCLIST = [['....Mmm...', '....mss...', '...ccs....', '..dcccss..', 'R.dcc...bL', '.wwttbbww.', 'woowtbwoow', 'woowt.woow', '.ww.u..ww.'],
           ['....Mmm...', '....mss...', '...ccs....', '..dcccss..', 'R.dcct..bL', '.wwbttbww.', 'woowbtwoow', 'woow.uwoow', '.ww....ww.']]
RIDERS = [dict(M=('mn_blue_cloth', 8), m=('mn_blue_cloth', 6), s=('mn_skin', 7.6), c=('mn_red_cloth', 6.0), d=('mn_red_cloth', 4.4), t=('mn_blue_cloth', 4.4), b=('mn_teal', 5)),
          dict(M=('mn_white', 8), m=('mn_white', 5), s=('mn_skin', 3.8), c=('mn_teal', 6.4), d=('mn_teal', 4.6), t=('mn_violet_cloth', 4.4), b=('mn_orange_cloth', 5)),
          dict(M=('mn_violet_cloth', 7), m=('mn_violet_cloth', 5), s=('mn_skin', 8.2), c=('mn_yellow_cloth', 6.6), d=('mn_yellow_cloth', 4.6), t=('mn_blue_cloth', 3.6), b=('mn_canoe', 5))]
LAP, STEP = 128, 4
WALKER = {'stand': ['.hh.', '.hs.', '.ccd', '.ccd', '.ccs', '.tq.', '.tq.', '.uu.'], 'child': ['.hh.', '.hs.', '.ccs', '.cd.', '.tq.', '.uu.'], 'run': ['.hh.', '.hs.', 'sccs', '.cd.', '.tq.', 'u..u'], 'skip': ['.hh.', '.hs.', '.ccs', '.cd.', '.tu.', '.u..']}
LOOKS = [dict(h=('mn_fair_hair', 4.6), s=('mn_skin', 8.0), c=('mn_violet_cloth', 5.0), d=('mn_violet_cloth', 3.4), t=('mn_iron', 1.4), q=('mn_iron', 0.6), u=('mn_iron', 1.0)),
         dict(h=('mn_hair', 0.6), s=('mn_skin', 6.4), c=('mn_red_cloth', 5.4), d=('mn_red_cloth', 3.8), t=('mn_blue_cloth', 2.4), q=('mn_blue_cloth', 1.2), u=('mn_iron', 1.0)),
         dict(h=('mn_hair', 2.4), s=('mn_skin', 7.0), c=('mn_teal', 6.0), d=('mn_teal', 4.2), t=('mn_blue_cloth', 2.0), q=('mn_blue_cloth', 1.0), u=('mn_iron', 1.0))]
# the child's part, one entry for each of the 16 holding frames of a loop: (columns from the parents' side, pose, facing left). It runs along the parapet and back while no rider is near
PART = ((0, 'child', 0),) * 6 + ((-3, 'run', 1), (-6, 'skip', 1), (-8, 'child', 1), (-8, 'child', 0), (-5, 'run', 0), (-2, 'skip', 0)) + ((0, 'child', 0),) * 4


def cyclist(T, x, foot, look, turn):
    """A rider, 10 x 9 px. The wheels show the parapet's own tone (o) even in front of people, so that they stay open rings."""
    T.sprite(CYCLIST[turn % 2], x, foot, dict(RIDERS[look], w=('mn_iron', 1.0), u=('mn_white', 5), L=('mn_lamp', 10), R=('mn_red_cloth', 5.4), o=('mn_arch_stone', 6.0)))


# ---- the picture

PLAN = {
    True: dict(
        sky=((0, 0.6), (5, 2.0), (8, 3.4), (11, 5.4), (14, 8.0), (18, 9.6)),
        towers=((20, 5, 11, 'd', 2, (), ((1, 2, 2), (1, 5, 1), (1, 8, 2))), (33, 4, 13, 'd', 1, (), ((1, 2, 1), (1, 4, 2))), (46, 4, 12, 'd', 1, (), ((1, 2, 2), (1, 5, 1))), (60, 4, 8, 'd', 1, (), ((1, 3, 2), (2, 6, 1), (1, 10, 2))),
                (26, 6, 5, 'g', 2, ((1, 3, 1),), ((2, 2, 2), (1, 5, 3), (3, 8, 1), (1, 11, 2))), (38, 7, 2, 'd', 2, (), ((1, 3, 1), (2, 6, 2), (1, 9, 3), (1, 13, 2))), (52, 7, 6, 's', 2, ((0, 3, 2),), ((1, 3, 1), (3, 3, 1), (2, 6, 2), (1, 10, 1))),
                (43, 4, 16, 's', 1, (), ((1, 1, 1),)), (57, 4, 15, 'g', 1, (), ((1, 2, 2),))),
        mills=(('silos', (9, 3, 3, 8, 23, (0, 5, 2))), ('brick', (0, 9, 10, 23, 'brick', 2, 3, 2, ((1, 0), (2, 1)))), ('pale', (13, 8, 14, 23, 'pale', 1, 3, 2, ((2, 0),)))),
        changing=((40, 5, 1, 4, False), (28, 10, 2, 10, True), (54, 14, 2, 15, False), (62, 11, 1, 20, False)),
        bank=(((0, 18), (5, 17), (11, 18), (19, 18), (24, 19), (33, 18), (37, 19), (46, 18), (50, 19), (57, 18), (61, 19)), 24), deck=28, crown=34, foot=47, start=2, arches=((16, 4), (14, 3), (12, 2), (10, 1)), lamps=(-1, 19, 36, 51, 63),
        lining=1, lip=53, pool=58, rocks=((20, ('.Kl....', 'KKkKl..', 'KkkkKkk')), (47, ('..Kl', 'KkkK'))),
        lights=((49, 19, 3, 6.4), (49, 36, 2, 6.4), (49, 51, 2, 6.4), (51, 18, 4, 7.0), (51, 36, 3, 7.0), (51, 50, 3, 7.0), (51, 0, 2, 7.0), (60, 18, 4, 8.6), (60, 36, 3, 8.6), (60, 50, 4, 8.6), (60, 0, 3, 8.6), (62, 19, 3, 7.6), (62, 34, 4, 7.6), (62, 51, 3, 7.6), (62, 1, 3, 7.6)),
        riders=(6, 30, 64), walkers=((54, 0, 'stand', False), (58, 1, 'stand', True)), child=47),
    False: dict(
        sky=((0, 0.6), (14, 2.0), (24, 3.4), (27, 5.8), (30, 8.4), (32, 9.4)),
        towers=((50, 4, 16, 'd', 1, (), ((1, 3, 2), (1, 7, 1), (1, 11, 2))), (59, 5, 12, 'd', 1, (), ((1, 4, 1), (1, 8, 2), (2, 13, 1))), (53, 6, 8, 'g', 2, (), ((1, 3, 2), (2, 6, 1), (1, 10, 3), (1, 15, 1))),
                (20, 5, 28, 'd', 1, (), ((1, 2, 2),)), (27, 4, 27, 's', 1, (), ((1, 2, 1),)), (33, 6, 28, 'd', 2, (), ((2, 2, 2),)), (41, 5, 27, 'g', 1, (), ((1, 2, 1),)), (46, 4, 29, 'd', 1, (), ())),
        mills=(('silos', (9, 3, 2, 20, 33, (0, 4, 2))), ('brick', (0, 10, 16, 33, 'brick', 2, 3, 2, ((1, 0), (3, 1), (0, 2), (2, 3))))),
        changing=((55, 14, 2, 4, False), (60, 20, 2, 10, True), (61, 16, 1, 16, False), (55, 21, 2, 21, False)),
        bank=(((0, 30), (6, 29), (13, 30), (19, 31), (25, 30), (33, 31), (38, 30), (46, 31), (52, 30), (57, 29), (61, 30)), 34), deck=38, crown=44, foot=53, start=3, arches=((14, 4), (12, 3), (10, 2), (8, 1), (6, 1)), lamps=(0, 18, 33, 46, 56, 63),
        lining=1, lip=57, pool=61, rocks=((19, ('.Kl...', 'KkkKkk')), (46, ('..Kl', 'KkkK'))),
        lights=((55, 17, 3, 6.6), (55, 33, 2, 6.6), (55, 46, 2, 6.6), (55, 56, 2, 6.6), (55, 0, 2, 6.6), (63, 17, 4, 8.6), (63, 33, 3, 8.6), (63, 45, 3, 8.6), (63, 55, 3, 8.6), (63, 0, 3, 8.6)),
        riders=(6, 30, 64), walkers=((48, 0, 'stand', False), (52, 1, 'stand', True)), child=42),
}


def scene(art, p=0, q=0):
    P = PLAN[art]
    T = Tones()
    D = P['deck']
    sky(T, P['sky'])
    for t in P['towers']:
        x, w, top, paint, side, cap, panes = t
        tower(T, x, w, top, D - 5, paint, side, cap, panes)
    for kind, a in P['mills']:
        (silos if kind == 'silos' else mill)(T, *a)
    bank(T, *P['bank'])
    T.put(YY >= P['bank'][1], 'mn_arch_trees', 1.0)
    far_wall(T, P)
    windows(T, P['changing'], p)
    river(T, P['crown'] + 2, P['lip'] - 1)
    bridge(T, P)
    lamps(T, P)
    falls(T, P, p)
    lights(T, P['lights'], p)
    for x, look, kind, flip in P['walkers']:
        T.sprite(WALKER[kind], x, D - 1, LOOKS[look], flip=flip)
    dx, kind, flip = PART[q]
    T.sprite(WALKER[kind], P['child'] + dx, D - 1, LOOKS[2], flip=bool(flip))
    for look, start in enumerate(P['riders']):
        x = (start + STEP * p + 12) % LAP - 12
        if -6 < x < N - 4:                               # no lone scrap of a wheel at the panel's edges
            cyclist(T, x, D - 1, look, p + look)
    return T


def frame_at(p, art, q=None):
    im = np.zeros((N, N, 3))
    scene(art, p, p // 2 if q is None else q).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(beat(k), art, (k + 1) // 3 % 16), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'stone arch')


if __name__ == '__main__':
    skies = {'blue hour': [(y, pk.shade('mn_blue', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
