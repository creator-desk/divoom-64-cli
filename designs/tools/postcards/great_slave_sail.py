"""Great Slave Lake: a small sailboat heels in a fresh breeze among pink granite islands on an inland sea. Northwest Territories series.

The picture: a bright windy day in September, the sun on the left. A red sloop with an orange-red jib and a cream mainsail sails to the left, close to the wind, which blows from left to right; she leans away from it, and two people in yellow and teal jackets sit out on her high side. Low islands of smooth pink-grey granite carry thin gold birches and small spruces; on the left the horizon is open water, level and empty. A bald eagle glides by.

Scale: the boat is 5.9 m long. In the art she is drawn at 4.8 px to the metre, so 28 px, and a standing person would be 8 px; on the face at 3.6 px, so 21 px and 6 px. The eye is about 5 m above the water, so the island behind her is at 2.3 px to the metre (1.7 on the face): its trees are 6 to 7 m tall and its stone 5 m. The eagle's wings span 12 px (9 on the face), 2.5 m at the boat's distance.

The story, one a loop: the boat moves 3 px a pose on a lap of 96 px, which closes in 32 poses. She rises and dips by a pixel four times, passes behind the granite point on the left, goes out of view and comes in again from the right with the same people on the same side. The eagle moves on every third frame, when the boat holds still: across the sky in the art, once round in the right-hand column on the face. The waves roll downwind by their whole lane in a loop, and gusts turn some birch leaves pale side up.

How a large pale sail keeps within the limit of 5% of the panel jumping 20 L* in a step: every edge that moves 3 px has a band about 3 px wide beside it, half-way in lightness (the jib's bright leech, the wooden mast, the soft shade on both edges of the mainsail, the wooden gunwale), so that no pixel goes from sea to cream at once. The boat rises where her sail stands before open water, not before the dark spruces.

How it is drawn: RIG holds the sails and hull as outlines in metres; boat_cells gives each pixel the part that covers most of it, so the face and the art share one boat. WAVES are three sizes of hand-drawn wave. Islands are hand-laid crests, faces and cracks.

The face: plain sky behind the clock and date; nothing at columns 10 to 54 above row 28 changes.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'great-slave-sail'
FRAMES, SPEED = 48, 200
META = {"title": "Great Slave Lake", "category": "nature",
        "description": "A small sailboat leans into a September breeze among the pink granite islands of Great Slave Lake, past birches turning gold, while a bald eagle glides by. #sailing #northwestterritories #pixelart"}
# the series' dark pair, for pale skies: a clock in deep indigo and a date in tundra crimson
TEXT = ('#101C54', '#680C34')

# The series' ramps, from its opener (virginia_falls_nahanni.py): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear cold autumn day: strong blue (0-1), clear blue (2-3), pale blue (4-5), ice haze (6-7), pale gold over the land (8-10)
    'nt_day': pk.make_ramp(['#4588DA', '#70ACE8', '#9CCBF1', '#C8E3F0', '#F0ECD6', '#FFF2CE']),
    # cloud in low sun: blue shade (0-2), lilac (3-4), pearl (5-6), cream (7-8), white gold (9-10)
    'nt_cloud': pk.make_ramp(['#7090C6', '#A0B2DA', '#D0D0E2', '#F2E6DC', '#FFF4DC', '#FFFDF2']),
    # inland sea: navy (0-1), cobalt (2-3), sea blue (4-5), blue grey (6-7), whitecap (8-10)
    'nt_inland': pk.make_ramp(['#0A1E4C', '#143E7C', '#2868AC', '#6496C4', '#B8D2E2', '#FFFAEC']),
    # this design's own. The pink granite of the lake's east and north arms: blue-grey cracks and wet stone (0-1), mauve shade (2-3), rose grey (4-5), pink (6-7), sunlit (8-10)
    'nt_slave_granite': pk.make_ramp(['#262C56', '#5C5E88', '#A07F92', '#DA9F98', '#F7CFB8', '#FFF2DE']),
    # tundra crimson, dwarf birch: plum (0-1), wine (2-3), crimson (4-5), scarlet rose (6-7), pale (8-10)
    'nt_crimson': pk.make_ramp(['#2C1440', '#6A1A46', '#B02840', '#E2503C', '#FC946A', '#FFDCB0']),
    # tundra rust: plum brown (0-1), russet (2-3), rust orange (4-5), amber (6-7), straw (8-10)
    'nt_rust': pk.make_ramp(['#34204A', '#743640', '#B85E34', '#E2923C', '#FAC86C', '#FFEFC0']),
    # birch and aspen leaf in September, lit: plum brown (0-1), russet (2-3), amber (4-5), gold (6-7), yellow (8), pale (9-10)
    'nt_gold_leaf': pk.make_ramp(['#40284C', '#8C4C34', '#D28A22', '#F9BE2C', '#FFE064', '#FFF6BC']),
    # spruce, dark and lit: ink blue (0-1), spruce (2-3), green (4-5), sunlit olive (6-7), gold green (8-10)
    'nt_spruce': pk.make_ramp(['#0A1C3C', '#113A48', '#23583E', '#567C3C', '#A4AC4C', '#ECDC8A']),
    # moss, willow, low bushes still green: ink teal (0-1), deep green (2-3), moss (4-5), yellow green (6-7), pale (8-10)
    'nt_moss': pk.make_ramp(['#12304A', '#20524A', '#48783E', '#8CA046', '#CEC868', '#F8F0B2']),
    # birch bark: slate marks (0-1), blue shade (2-4), pearl (5-6), birch white (7-8), sunlit (9-10)
    'nt_birch': pk.make_ramp(['#2A2E54', '#667AA4', '#A4B4D0', '#DCDEE0', '#FFF4DC', '#FFFFF2']),
    # spruce and pine bark: plum (0-1), brown (2-3), grey brown (4-5), tan (6-7), lit (8-10)
    'nt_bark': pk.make_ramp(['#221A3C', '#4A3448', '#7A584E', '#AE8460', '#DEB888', '#FFE8BC']),
    # yellow paint: violet shade (0-1), ochre plum (2-3), mustard (4-5), yellow (6-7), in lamplight (8-10)
    'nt_yellow_paint': pk.make_ramp(['#3E2E5C', '#8C6048', '#D89C38', '#F8CA4A', '#FFE488', '#FFF8CC']),
    # teal paint: indigo shade (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), in lamplight (8-10)
    'nt_teal_paint': pk.make_ramp(['#162452', '#17566E', '#22948E', '#5CC6A8', '#B8E6B0', '#FAFAD0']),
    # white paint, snow on far peaks: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nt_white': pk.make_ramp(['#4660A2', '#849CCC', '#C0CCE2', '#EEE8E2', '#FFF6E2', '#FFFFF8']),
    # moose, brown feathers: ink (0-1), near black brown (2-3), brown (4-5), russet tan (6-7), buff (8-10)
    'nt_moose': pk.make_ramp(['#120F2A', '#302032', '#583A38', '#8C6248', '#C69A6C', '#F4D8A8']),
    # Dall sheep, swan, eagle's head: blue violet (0-1), lilac (2-3), pearl (4-5), warm white (6-8), white (9-10)
    'nt_fleece': pk.make_ramp(['#50609A', '#8E9CC8', '#C6CCDE', '#F0E8DC', '#FFF8E6', '#FFFFFA']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nt_skin': pk.make_ramp(['#341A30', '#6C3C36', '#A66A48', '#D69A6C', '#F4C69C', '#FFEAD4']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'nt_hair': pk.make_ramp(['#0A0A22', '#241A30', '#4C303A', '#805644', '#B88860', '#EAC496']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'nt_red_cloth': pk.make_ramp(['#3A1242', '#8C1E42', '#D63A3C', '#F86C50', '#FFAA86', '#FFE4CC']),
    # yellow cloth and rubber: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nt_yellow_cloth': pk.make_ramp(['#4C2C50', '#9C5E3C', '#E0A034', '#FED04E', '#FFEA98', '#FFFCE0']),})
FINE = ('nt_day',)          # ramps laid in quarter steps; the others in half steps
BEATS = 32          # poses a loop: three frames of 48 share two
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='nt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def birch(T, pts, wide, foot, marks, light=0.0):
    """A paper birch: a white trunk along (column, row) points, lit on the left, its last column in blue shade, short dark marks by hand, (row, length) each, all starting from the shaded side."""
    ys = np.array([q[1] for q in pts], float)
    l_ = np.floor(np.interp(YY, ys, [q[0] for q in pts]) - wide / 2 + 0.5)
    for c in range(wide):
        T.put((XX == l_ + c) & (YY >= ys[0]) & (YY <= foot), 'nt_birch', (8.6 if c < max(wide - 1, 1) else 3.6) + light)
    for y, long in marks:
        for c in range(long):
            T.dot(l_[y, 0] + wide - 1 - c, y, 'nt_birch', 0.8)


def leaves(T, clumps, light=0.0, ramp='nt_gold_leaf', seed=9, steps=(7.8, 6.2, 4.2, 2.4)):
    """Birch and aspen leaves in September: hand-laid ragged clumps (column, row, half width, half height), far ones first, each pale gold toward the sun on the left, amber and russet below, with notches in its edge. ramp: nt_gold_shade for trees in shade."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        n = vn(XX, YY, 1.5, seed + k)
        own = 0.75 * u + 0.6 * v + 1.0 * (n - 0.5)
        T.put(u * u + v * v + 0.9 * (n - 0.5) < 0.95, ramp, np.select([own < -0.45, own < 0.10, own < 0.6], steps[:3], steps[3]) + light)


def spruce(T, x, top, foot, wide, light=0.0, seed=3):
    """A narrow northern spruce: short boughs droop from one column, the two sides out of step, each lit at its left end."""
    for y in range(top, foot + 1):
        u = (y - top) / max(foot - top, 1)
        for side in (-1, 1):
            tier = (y + (side > 0) + seed) % 3
            reach = int(wide * (0.10 + 0.90 * u ** 0.7) * (0.50 + 0.28 * tier) * (0.85 + 0.35 * float(_hash(float(y // 3), float(side), seed))) + 0.5)
            for c in range(reach + 1):
                T.dot(x + side * c, y, 'nt_spruce', (2.0 + 2.4 * (c >= reach - 0.5) + 0.8 * (tier == 0) if side < 0 else 1.2 + 0.5 * (tier == 2)) + light)


def cloud(T, heads, base, light=0.0, ramp='nt_cloud', sun=-1, seed=3):
    """A clean white cloud. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, white toward the sun (1 right, -1 left) and pale blue away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = np.hypot(u - 0.40 * sun, v + 0.45)                          # distance from its lit brow
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own < 0.62, own < 0.98, own < 1.28], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)

# ---- the sea

WAVES = {          # short steep waves, windward slope on the left, a steep shaded front on the right; digits a and b: where a whitecap sits when the wave breaks
    'L': (['....pon....', '..onnnmlk..', 'nnmmmllkkkj'], ((3, -1, 8.6), (4, 0, 9.4), (5, 0, 9.4), (6, 0, 9.0), (7, 1, 8.4), (8, 1, 7.0), (2, 1, 6.4))),
    'M': (['..onm..', 'nnmmlkk'], ((1, 0, 7.4), (2, 0, 9.2), (3, 0, 9.2), (4, 0, 8.6), (5, 1, 7.4))),
    'S': (['.nn..', 'nmllk'], ((1, 0, 9.0), (2, 0, 8.8), (3, 1, 7.4))),
}
TONE = dict(zip('jklmnopqrs', (-2.0, -1.5, -0.8, 0.0, 0.8, 1.6, 2.4, 3.2, 4.0, 5.0)))


def breaking(p, at, long=11):
    """How much of a wave's crest is white at a pose: it grows over two poses, holds and wears away, once a loop."""
    i = (p - at) % BEATS
    return 0 if i >= long else (0.5, 0.8, 1, 1, 1, 1, 0.8, 0.8, 0.6, 0.4, 0.2)[i]


def sea(T, P, p):
    """The inland sea: one deep blue ramp, paler at the level horizon, with lanes of short steep waves that roll downwind to the right, every lane by its whole length in a loop, and here and there a small whitecap."""
    top = P['horizon']
    q = YY - top
    s = np.interp(q, [0, 1, 5, 14, 33], [5.0, 4.4, 3.8, 3.1, 2.4])
    n = vn(XX / 7.0, YY * 1.1, 1.0, 21)
    T.put(q >= 0, 'nt_inland', whole(s + 0.5 * (n > 0.70) - 0.5 * (n < 0.25), 2))
    base = s[:, 0]
    for k, (row, size, speed, waves) in enumerate(P['lanes']):
        rows, cap = WAVES[size]
        y = top + row
        for x, at in waves:
            c = (x + speed * p + 16) % 64 * 1.0 if speed * BEATS % 64 == 0 else x
            for turn in (0, -64):
                x0 = int(c) + turn - 0
                for j, line_ in enumerate(rows):
                    for i, ch in enumerate(line_):
                        if ch != '.' and y - len(rows) + 1 + j >= top + 1:
                            T.dot(x0 + i, y - len(rows) + 1 + j, 'nt_inland', base[min(y, N - 1)] + TONE[ch] * P['chop'])
                if at is not None:
                    much = breaking(p, at)
                    for i, (dx, dy, step) in enumerate(cap):
                        if i < math.ceil(much * len(cap)):
                            T.dot(x0 + dx, y - len(rows) + 1 + dy, 'nt_inland', step)


# ---- granite, birches and spruces

ROCK = 'nt_slave_granite'

def granite(T, pts, foot, faces=(), cracks=(), lichen=(), dark=3.0, light=0.0, wet=2, seed=4):
    """A low island of smooth pink-grey granite. pts: its crest as hand-laid (column, row) corners, left to right, straight edges that step and break; foot: the level row of the water; faces: (polygon, step) planes, pink toward
    the sun on the left and mauve away from it; cracks: polylines in blue-grey shade; lichen: (column, row, length) crusts; wet: rows of dark wet stone, dead level, along the water."""
    on = poly(list(pts) + [(pts[-1][0], foot + 1), (pts[0][0], foot + 1)]) & (YY <= foot)
    T.put(on, ROCK, dark + light)
    for f, step in faces:
        T.put(on & poly(f), ROCK, step + light)
    grain = vn(XX + 0.4 * YY, YY * 1.5, 2.6, seed)
    T.step = np.where(on, np.clip(T.step + 0.7 * (grain > 0.74) - 0.7 * (grain < 0.2), 0, 10), T.step)
    for path in cracks:
        for (x0, y0), (x1, y1) in zip(path, path[1:]):
            n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
            for i in range(n + 1):
                x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
                if 0 <= x < N and 0 <= y < N and on[y, x]:
                    T.dot(x, y, ROCK, 1.8)
    for x, y, long, ramp, step in lichen:
        for i in range(long):
            if 0 <= x + i < N and 0 <= y < N and on[y, x + i]:
                T.dot(x + i, y, ramp, step)
    T.put(on & (YY > foot - wet) & ((YY == foot) | (vn(XX, YY, 2.2, seed + 5) > 0.35)), ROCK, np.where(YY == foot, 0.2, 1.4))
    for x in range(N):          # a thin broken line of foam where the waves reach the stone
        if foot + 1 < N and on[foot, x] and float(vn(x / 2.6, foot, 1.0, seed + 8)) > 0.56:
            T.dot(x, foot + 1, 'nt_inland', 7.0)
    return on


def stem(T, x, top, foot, wide=1, light=0.0, marks=()):
    """A thin white birch stem, upright in its own column, its right side in blue shade."""
    for y in range(top, foot + 1):
        for c in range(wide):
            T.dot(x + c, y, 'nt_birch', (7.4 if c == 0 else 4.0) + light)
    for y in marks:
        T.dot(x + wide - 1, y, 'nt_birch', 0.8)


def gust(p, wide=5):
    """The steps a breeze adds to birch leaves: one leaf in three turns its pale side up for a few poses as the gust goes by from left to right, twice a loop."""
    own = _hash(XX // 2, YY // 2, 51)
    late = (p - 0.12 * XX - 5 * own) % (BEATS / 2)
    return np.where((own > 0.6) & (late < wide), 1.5, 0.0)


def island(T, land, p=0, free=1.0):
    """One island: its spruces and birches stand behind the crest of the stone, low red bushes in its hollows."""
    granite(T, *land['rock'], **land.get('more', {}))
    for s in land.get('spruces', ()):
        spruce(T, *s)
    for s in land.get('stems', ()):
        stem(T, *s)
    if 'leaves' in land:
        G = Tones()
        leaves(G, land['leaves'], light=land.get('light', 0.0), seed=land.get('seed', 9))
        T.put(G.step >= 0, 'nt_gold_leaf', whole(G.step + gust(p) * free * (G.step > 3), 2))
    for x, y, rows, ramp, step in land.get('bushes', ()):
        T.sprite(rows, x, y, inks(ramp, step))


# ---- the boat

BAR = [0]          # the bar of three frames being painted, 0 to 15

LEAN = 1 / 3          # the mast leans one column in three rows, away from the wind


def _at(*pts):
    """Points of the rig, given upright in metres as (from the bow, above the water), leaned with the boat."""
    return [(x + LEAN * (y - 0.95), y) for x, y in pts]


def _bow(a, b, c, n=9):
    """A curved edge from a to c drawn toward b."""
    t = np.linspace(0, 1, n)
    return [((1 - u) ** 2 * a[0] + 2 * u * (1 - u) * b[0] + u * u * c[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * b[1] + u * u * c[1]) for u in t]

HEAD, TACK, CLEW = (2.35, 7.2), (2.35, 1.25), (5.3, 1.4)          # the mainsail's corners
RIG = [          # far things first: (outline in metres, ramp, step)
    (_bow((0.10, 1.25), (1.9, 3.75), _at((2.35, 6.2))[0]) + _bow(_at((2.35, 6.2))[0], (3.0, 3.2), (2.75, 1.45)) + _bow((2.75, 1.45), (1.4, 1.1), (0.10, 1.25)), 'nt_red_cloth', 6.4),
    (_bow((0.10, 1.25), (1.9, 3.75), _at((2.35, 6.2))[0]) + _bow(_at((2.35, 6.2))[0], (2.5, 3.2), (1.9, 1.25)) + [(1.0, 1.2), (0.10, 1.25)], 'nt_red_cloth', 5.0),
    (_at(TACK, HEAD) + _bow(_at(HEAD)[0], (6.2, 4.9), _at(CLEW)[0]) + _bow(_at(CLEW)[0], (4.2, 1.15), _at(TACK)[0]), 'nt_white', 6.5),
    (_bow(_at(HEAD)[0], (6.2, 4.9), _at(CLEW)[0]) + _bow(_at(CLEW)[0], (4.15, 4.1), _at(HEAD)[0]), 'nt_white', 4.4),
    (_bow(_at(HEAD)[0], (6.2, 4.9), _at(CLEW)[0]) + _bow(_at(CLEW)[0], (5.1, 4.5), _at(HEAD)[0]), 'nt_white', 2.4),
    # the hull: its windward side, lifted out of the water, from a high bow to a low stern
    ([(0.0, 1.3), (1.4, 1.1), (3.4, 0.98), (5.9, 0.98), (5.6, -0.1), (0.75, -0.1), (0.35, 0.5)], 'nt_red_cloth', 4.6),
    ([(0.45, 0.45), (5.8, 0.4), (5.2, -0.1), (0.75, -0.1)], 'nt_red_cloth', 2.4),
    ([(0.0, 1.34), (1.4, 1.14), (3.4, 1.02), (5.95, 1.02), (5.95, 0.82), (3.4, 0.8), (1.4, 0.9), (0.05, 1.1)], 'nt_bark', 7.0),
]
_CELLS = {}


def boat_cells(px):
    """The boat at px pixels to the metre, as (columns from the bow, rows from the water, ramp, step): each pixel takes the part that covers most of it."""
    if px not in _CELLS:
        sub, W, H, x0, y0 = 6, int(8 * px) + 6, int(8 * px) + 6, 3, int(8 * px) + 2
        gx = (np.arange(W * sub) + 0.5) / sub - x0
        gy = (np.arange(H * sub) + 0.5) / sub
        X, Y = np.meshgrid(gx / px, (y0 - gy) / px)
        who = np.full(X.shape, -1)
        for k, (pts, _, _) in enumerate(RIG):
            on = np.zeros(X.shape, bool)
            j = len(pts) - 1
            for i, (xi, yi) in enumerate(pts):
                xj, yj = pts[j]
                if yi != yj:
                    on ^= ((yi > Y) != (yj > Y)) & (X < (xj - xi) * (Y - yi) / (yj - yi) + xi)
                j = i
            who[on] = k
        out = []
        for r in range(H):
            for c in range(W):
                cell = who[r * sub:(r + 1) * sub, c * sub:(c + 1) * sub]
                share = [int((cell == k).sum()) for k in range(len(RIG))]
                if sum(share) >= sub * sub * 0.5:
                    k = share.index(max(share))
                    out.append((c - x0, r - y0, RIG[k][1], RIG[k][2]))
        # the mast: one pixel to a row, one clean slope of a column in three rows, from the deck to the sail's head
        foot, top = round(-1.1 * px), round(-HEAD[1] * px)
        for r in range(foot, top - 1, -1):
            c = math.floor(2.35 * px + (foot - r) / 3 + 0.5)
            out = [q for q in out if q[1] != r or q[0] >= c or q[2] != 'nt_white']          # no sliver of the mainsail before the mast
            out.append((c, r, 'nt_bark', 7.7))
            if top + 1 < r <= -1.3 * px:
                out.extend((c + i, r, 'nt_white', 4.4) for i in ((1, 2, 3) if px > 4 else (1,)) if r > top + 1 + 3 * i)          # the mast's soft shadow on the sail
        out = [(c, r, ramp, step) for (c, r), (ramp, step) in {(c, r): (ramp, step) for c, r, ramp, step in out}.items()]
        cream = {(c, r) for c, r, _, step in out if step == 6.5}
        # a lone cream pixel between two shades is a hole in the sail
        _CELLS[px] = [(c, r, ramp, 4.4 if step == 6.5 and not {(c - 1, r), (c + 1, r)} & cream else step) for c, r, ramp, step in out]
    return _CELLS[px]


CREW = {          # two people sitting on the high side, leaning out to windward, seen from behind: toque or hair, a cheek, the jacket and its shade, a hand on the sheet
    4.8: (['hhh...', 'hss...', '.ccc..', '.cccd.', '..cccd', '...ccd'], ['hhh...', 'hss...', '.ccc..', 'zcccd.', '..cccd', '...ccd']),
    3.6: (['hh...', 'hs...', '.cc..', '.ccd.', '..cd.'], ['hh...', 'hs...', '.cc..', '.ccd.', '..cd.']),
}
WHO = (dict(h=('nt_red_cloth', 4.2), s=('nt_skin', 7.2), c=('nt_yellow_cloth', 6.0), d=('nt_yellow_cloth', 3.6)),
       dict(h=('nt_hair', 0.8), s=('nt_skin', 4.6), z=('nt_skin', 4.6), c=('nt_teal_paint', 5.2), d=('nt_teal_paint', 3.0)))


def bob(p):
    """The boat's rise on the waves: a pixel up and down, four times a loop, held a little longer while her sail passes the dark spruces."""
    return -1 if p in (3, 4, 5, 8, 9, 10, 19, 20, 21) or 24 <= p < 30 else 0


def boat(T, P, p):
    """The sailing boat at a pose, with her bow wave, her wash along the hull and the crew on the rail."""
    px = P['px']
    x, w = boat_x(P, p), P['water'] + bob(p)
    for c, r, ramp, step in boat_cells(px):
        if r < 0 or w + r <= P['water'] - 1:
            T.dot(x + c, w + r, ramp, step)
    rail = w - round(1.0 * px)
    for (c, sprite), who in zip(zip(P['seats'], CREW[px]), WHO):
        T.sprite(sprite, x + c, rail + 1, who)
    up = bob(p) < 0
    for dx, dy, step in P['wash'][1 if up else 0]:
        T.dot(x + dx, P['water'] + dy, 'nt_white', step)


def boat_x(P, p):
    """The bow's column: 3 px a pose to the left on a 96 px lap, which closes in 32 poses."""
    return (P['start'] - 3 * p + 34) % 96 - 34


def wake(T, P, p):
    """The foam the boat leaves behind her: broken pieces that stay where they were laid and wear away with age."""
    long = round(5.9 * P['px'])
    stern = boat_x(P, p) + long
    for c in range(N):
        age = (c - stern) / 3.0
        if 0 <= age < 9:
            for j, dy in enumerate((0, 1, 2)):
                h = float(_hash(float(c // 2), float(dy), 12))
                if h > 0.25 + 0.07 * age + 0.16 * j:
                    T.dot(c, P['water'] + dy, 'nt_inland', max(4.2, 8.6 - 0.55 * age - 0.8 * j))


# ---- the eagle

EAGLE = {          # long broad wings on one shallow slant, white head and tail; the first three glide to the right, 12 px for the art, then 9 px for the face, where the last one comes round toward us
    'level': ['bb..........', '.bbbb.......', '...bbb.WW...', 'WWbbbbbbWWy.', 'WWwabbbbb...', '....aabbbbb.', '.......aabbb'],
    'bank': ['.bb.........', '.bbbb.......', '...bbb......', '....bbbWW...', 'WWbbbbbbWWy.', 'WWwabbbb....', '.....abbb...', '......abbb..', '........abb.'],
    'flat': ['bbbb........', '..bbbbbWW...', 'WWbbbbbbWWy.', 'WWwabbbbb...', '.....aabbbbb', '.........abb'],
    'small': ['bb.......', '.bbb.WW..', 'WbbbbbWWy', 'WwabbbW..', '...abbb..', '.....abbb'],
    'small bank': ['.bb......', '.bbb.....', '..bbbWW..', 'WbbbbbWWy', 'WwabbbW..', '...abbb..', '....abbb.', '.....abb.'],
    'round': ['.....bb', '....bbb', '.WWbbb.', 'yWWbbW.', '.abbbW.', 'abbb...', 'abb....'],
}
EAGLE_INK = dict(b=('nt_moose', 2.8), a=('nt_moose', 5.0), W=('nt_fleece', 9.0), w=('nt_fleece', 5.0), y=('nt_yellow_paint', 5.4))


def eagle(T, P):
    """The bald eagle, once a loop: across the sky in the art; in the face she comes in from the right, circles and goes out again. She moves on every third frame, when the boat holds still: a (drawing, left column, lowest row, flipped) for each of 16 places."""
    place = P['eagle'].get(BAR[0] % 16)
    if place:
        pose, x, y, flip = place
        T.sprite(EAGLE[pose], x, y, EAGLE_INK, flip=flip)


# ---- the picture

BUSH = ['.op.', 'nonl', 'mnlk']
WASH = ([(-3, 0, 7.6), (-2, 0, 9.2), (-1, 0, 9.4), (0, 0, 9.4), (-1, -1, 9.0), (0, -1, 8.6), (1, -1, 9.0), (1, 0, 8.4), (2, 0, 9.0), (3, 0, 8.6), (5, 0, 8.6), (6, 0, 7.6), (9, 0, 8.0), (-4, 1, 6.6), (-2, 1, 8.2), (-1, 1, 7.4), (2, 1, 7.6), (4, 1, 8.0), (7, 1, 7.4), (14, 0, 7.6), (15, 0, 7.0), (21, 0, 7.4)],
        [(-2, 0, 8.6), (-1, 0, 9.4), (0, 0, 9.4), (1, 0, 9.4), (2, 0, 9.0), (0, -1, 8.8), (1, -1, 9.0), (3, 0, 8.4), (4, 0, 9.0), (7, 0, 8.4), (8, 0, 7.6), (-3, 1, 7.4), (0, 1, 7.8), (3, 1, 8.0), (11, 0, 8.0), (17, 0, 7.6), (18, 0, 7.0)])
PLAN = {
    True: dict(
        sky=[(0, 1.0), (10, 2.0), (20, 3.6), (30, 6.0)], horizon=30, px=4.8, water=53, start=17, seats=(16, 22), chop=1.1,
        clouds=((((15, 3.6, 2.6), (31, 3.6, 2.4), (19, 2, 3.6), (26, 1.6, 4.2)), 4), (((14, 25.4, 1.8), (21, 25, 1.6), (17.4, 24.6, 2.6)), 26)),
        lanes=((3, 'S', 0, ((14, 4), (33, None), (40, 20))), (7, 'S', 1, ((3, 9), (17, None), (27, 16), (46, 8), (55, None))), (11, 'M', 1, ((8, 2), (24, None), (36, 14), (53, 19))),
               (16, 'M', 2, ((1, 12), (16, None), (30, 23), (47, 5))), (21, 'L', 2, ((6, None), (26, 29), (44, 15))), (27, 'L', 2, ((0, 8), (19, 12), (41, None), (53, 1))), (32, 'L', 2, ((10, 17), (30, 6), (50, 26)))),
        wash=WASH,
        eagle={**{i: ('level', 43 + 4 * i, 11, False) for i in range(5)}, **{i: ('flat' if i < 12 else 'bank' if i < 14 else 'level', 4 * i - 21, 12 if 12 <= i < 14 else 11, False) for i in range(7, 16)}},
        far=(dict(rock=(((37, 35), (38, 33), (41, 32), (44, 30.6), (48, 31), (52, 30)), 35, ((((38, 33), (41, 32), (44, 30.6), (48, 31), (48, 32.6), (43, 33)), 6.4),), (((43, 32), (44, 34)),)), more=dict(dark=4.4, wet=1),
                  spruces=((42, 27, 31, 1), (47, 26, 31, 1)), leaves=((44.5, 28.6, 1.8, 1.8), (40, 30.4, 1.4, 1.2)), light=-0.8),
             dict(rock=(((46, 41), (46.5, 38), (49, 36), (49.5, 33), (53, 31), (57, 30.4), (58, 28.5), (64, 28)), 41,
                        ((((46, 41), (46.5, 38), (49, 36), (51, 41)), 6.2), (((49.5, 33), (53, 31), (57, 30.4), (58, 28.5), (64, 28), (64, 30), (58, 32), (54, 34), (50, 35)), 7.4), (((50, 35), (54, 34), (55, 41), (51, 41)), 4.8),
                         (((54, 34), (58, 32), (60, 41), (55, 41)), 6.0), (((58, 32), (64, 30), (64, 41), (60, 41)), 4.2)),
                        (((54, 33), (55, 37), (55, 41)), ((58, 31), (59, 36), (60, 41)), ((50, 35), (52, 38)), ((60, 34), (64, 35))),
                        ((52, 32, 2, 'nt_moss', 5.4), (56, 33, 2, 'nt_rust', 5.0), (61, 31, 2, 'nt_rust', 5.0), (57, 36, 1, 'nt_moss', 5.0))),
                  spruces=((53, 19, 31, 2), (61, 13, 29, 3)), stems=((57, 18, 30, 1), (50, 25, 32, 1), (64, 16, 28, 1)),
                  leaves=((57, 18, 2.6, 3), (59, 22, 2.4, 2), (55, 22.6, 2.4, 1.8), (57.6, 25.6, 2.6, 1.6), (50, 25.4, 2, 2.2), (49, 28.6, 1.8, 1.4), (64, 18, 2.4, 3), (63, 23.6, 2.4, 2)), light=-0.4)),
        near=(dict(rock=(((-1, 46), (3, 45), (8, 45.4), (10.6, 47), (11, 49), (14, 50.4), (15.4, 53), (15.6, 55), (17.4, 57.4), (18, 61)), 61,
                         ((((-1, 46), (3, 45), (8, 45.4), (10.6, 47), (9, 48), (3, 47.4), (-1, 49)), 8.0), (((3, 47.4), (9, 48), (7, 54), (3, 61), (-1, 61), (-1, 52)), 5.4), (((-1, 49), (3, 47.4), (1, 53), (-1, 55)), 6.6),
                          (((9, 48), (11, 49), (11, 54), (8, 61), (3, 61), (7, 54)), 4.2), (((11, 49), (14, 50.4), (14.6, 52), (11, 52)), 7.6), (((11, 52), (14.6, 52), (15.4, 55), (13, 61), (8, 61), (11, 55)), 5.4), (((15.6, 55), (17.4, 57.4), (18, 61), (14, 61)), 6.4)),
                         (((9, 47), (9, 49), (6, 55), (4, 59)), ((11, 50), (11, 53), (9, 58)), ((-1, 54), (2, 55)), ((15, 54), (13, 59))),
                         ((1, 47, 3, 'nt_moss', 5.4), (6, 47, 2, 'nt_rust', 5.0), (1, 51, 2, 'nt_rust', 4.4), (12, 54, 2, 'nt_moss', 4.8), (12, 51, 2, 'nt_rust', 5.0), (5, 52, 1, 'nt_rust', 5.0))), more=dict(dark=3.0),
                   spruces=((-1, 18, 46, 4),), stems=((3, 5, 45, 2, 0.0, (14, 21, 26, 32, 38, 43)), (9, 20, 46, 1, 0.0, (27, 35, 42))),
                   leaves=((1, 22, 3.6, 2.2), (6, 26, 2.8, 2), (0, 30, 3, 1.8), (3, 3, 3, 2.6), (1, 7, 3.4, 2.4), (6, 8, 3.4, 2.4), (4, 12, 4.4, 2.6), (0, 14, 3, 2.2), (7, 16, 3, 2), (2, 18, 4, 2.4), (6, 20, 2.6, 2),
                           (9, 21, 2.4, 2), (11, 24, 2.4, 1.8), (8, 26, 2, 1.6), (10, 29, 2.8, 1.8), (8, 33, 2, 1.4), (12, 33, 1.6, 1.2)),
                   bushes=((5, 46, BUSH, 'nt_crimson', 0.0), (11, 51, ['op', 'nl'], 'nt_crimson', 0.0))),),
    ),
}
PLAN[False] = dict(
    sky=[(0, 0.5), (4, 1.5), (24, 1.5), (29, 3.0), (36, 6)], horizon=36, px=3.6, water=55, start=18, seats=(11, 15), chop=1.1,
    clouds=((((14, 32.4, 1.8), (21, 32.6, 1.6), (17.4, 31.6, 2.4)), 33),),
    lanes=((3, 'S', 0, ((15, 4), (33, None), (24, 20))), (6, 'S', 1, ((3, 9), (17, None), (27, 25), (46, 14), (55, None))), (10, 'M', 1, ((8, 2), (24, None), (36, 18), (53, 27))),
           (14, 'M', 2, ((1, 12), (16, None), (30, 23), (47, 5))), (20, 'L', 2, ((6, None), (26, 29), (44, 15))), (26, 'L', 2, ((0, 8), (19, 21), (41, None), (53, 1)))),
    wash=[[q for q in w if q[0] < 9] for w in WASH],
    eagle={14: ('small', 60, 7, True), 15: ('small', 58, 8, True), 0: ('small', 55, 9, True), 1: ('round', 56, 12, False), 2: ('small bank', 55, 14, False), 3: ('small', 57, 15, False), 4: ('small', 60, 16, False)},
    far=(dict(rock=(((38, 40), (39, 38.4), (43, 37.4), (47, 36.6), (54, 36)), 40, ((((39, 38.4), (43, 37.4), (47, 36.6), (54, 36), (50, 38), (43, 39)), 6.4),), (((45, 37), (46, 40)),)), more=dict(dark=4.4, wet=1),
              spruces=((43, 33, 37, 1), (48, 32, 36, 1)), leaves=((45.4, 34.6, 1.8, 1.8), (41, 36.6, 1.4, 1.2)), light=-0.8),
         dict(rock=(((47, 45), (47.5, 42.6), (50, 41), (50.6, 39), (54, 37.4), (58, 37), (59, 35.6), (64, 35)), 45,
                    ((((47, 45), (47.5, 42.6), (50, 41), (51.6, 45)), 6.2), (((50.6, 39), (54, 37.4), (58, 37), (59, 35.6), (64, 35), (64, 36.6), (59, 38.4), (55, 40), (51, 40.6)), 7.4), (((51, 40.6), (55, 40), (56, 45), (51.6, 45)), 4.8),
                     (((55, 40), (59, 38.4), (61, 45), (56, 45)), 6.0), (((59, 38.4), (64, 36.6), (64, 45), (61, 45)), 4.2)),
                    (((55, 39), (56, 42), (56, 45)), ((59, 37), (60, 41), (61, 45)), ((51, 41), (53, 43))),
                    ((53, 38, 2, 'nt_moss', 5.4), (57, 39, 2, 'nt_rust', 5.0), (61, 37, 2, 'nt_rust', 5.0))),
              spruces=((54, 28, 37, 2), (62, 26, 35, 2)), stems=((58, 27, 36, 1), (51, 33, 38, 1)),
              leaves=((58, 28, 2.6, 2.2), (60, 31, 2, 1.6), (56.6, 31.4, 2, 1.4), (51, 33.4, 1.8, 1.8), (50, 36, 1.6, 1.2), (64, 29.6, 2, 2.4)), light=-0.4)),
    near=(dict(rock=(((-1, 49), (3, 48), (7, 48.4), (9.6, 50), (10, 52), (13, 53.4), (14, 56), (16, 58.4), (16.6, 62)), 62,
                     ((((-1, 49), (3, 48), (7, 48.4), (9.6, 50), (8, 51), (3, 50.4), (-1, 52)), 8.0), (((3, 50.4), (8, 51), (6, 56), (2, 62), (-1, 62), (-1, 55)), 5.4), (((-1, 52), (3, 50.4), (1, 55), (-1, 57)), 6.6),
                      (((8, 51), (10, 52), (10, 56), (7, 62), (2, 62), (6, 56)), 4.2), (((10, 52), (13, 53.4), (13.6, 55), (10, 55)), 7.6), (((10, 55), (13.6, 55), (14, 58), (12, 62), (7, 62), (10, 57)), 5.4), (((14.4, 57), (16, 58.4), (16.6, 62), (13, 62)), 6.4)),
                     (((8, 50), (8, 52), (5, 57), (4, 60)), ((10, 53), (10, 56), (8, 60)), ((-1, 57), (2, 58))),
                     ((1, 50, 3, 'nt_moss', 5.4), (5, 50, 2, 'nt_rust', 5.0), (1, 54, 2, 'nt_rust', 4.4), (11, 57, 2, 'nt_moss', 4.8), (11, 54, 2, 'nt_rust', 5.0))), more=dict(dark=3.0),
               spruces=((-1, 22, 49, 4),), stems=((3, 8, 48, 2, 0.0, (17, 24, 29, 35, 41, 46)), (8, 24, 49, 1, 0.0, (31, 38, 45))),
               leaves=((1, 25, 3.6, 2.2), (6, 29, 2.8, 2), (0, 33, 3, 1.8), (3, 6, 3, 2.6), (1, 10, 3.4, 2.4), (6, 11, 3.4, 2.4), (4, 15, 4.4, 2.6), (0, 17, 3, 2.2), (7, 19, 3, 2), (2, 21, 4, 2.4), (6, 23, 2.6, 2),
                       (9, 25, 2.4, 2), (10, 28, 2.4, 1.8), (7, 31, 2, 1.6), (9, 34, 2.8, 1.6), (7, 38, 2, 1.4)),
               bushes=((4, 49, BUSH, 'nt_crimson', 0.0), (10, 54, ['op', 'nl'], 'nt_crimson', 0.0))),),
)


def scene(art, k=0):
    """Frame k as a picture: waves, leaves and the boat on the first two frames of a bar of three, the eagle on the third."""
    p = beat(k)
    BAR[0] = (k + 1) // 3 % 16
    P = PLAN[art]
    free = 1.0 if art else (YY >= 28) | (XX < 9) | (XX > 55)          # on the face nothing beside the digits changes
    T = Tones()
    sky(T, P['sky'])
    for heads, base in P.get('clouds', ()):
        cloud(T, heads, base)
    sea(T, P, p)
    for land in P.get('far', ()):
        island(T, land, p, free)
    eagle(T, P)
    wake(T, P, p)
    boat(T, P, p)
    for land in P.get('near', ()):
        island(T, land, p, free)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im

_FILMS = {}


def film(art):
    """The 48 frames of a version."""
    if art not in _FILMS:
        _FILMS[art] = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
    return _FILMS[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sailboat')


if __name__ == '__main__':
    skies = {'day': [(y, pk.shade('nt_day', s)) for y, s in PLAN[False]['sky'][1:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
