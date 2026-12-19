"""Bush Cabin: a small log cabin by a lake ringed in gold birch, smoke rising straight, split wood, a moose across the water. Northwest Territories series.

The picture: a clear still morning in the middle of September, the sun on the left, cold blue shade. A low cabin of weathered round logs, notched and crossed at the corner, stands on the near bank under a roof of sod, with a teal plank door, one lit window and a stovepipe. Gold birches and dark spruces ring the lake and lie doubled in it in level bands with ragged breaks. Two near birches frame the left side. A bull moose stands in the shallows off the point across the bay.

Scales, measured on the drawing. The cabin and the person: 7 px to the metre, so the person is 12 px or 1.7 m, the door 13 px or 1.9 m and the log wall 15 px or 2.1 m. The moose is about 1.75 times farther off: 4 px to the metre, 7 to 8 px or 2 m at the shoulder. The trees of the far shore: about 1.9 px to the metre, birches of 8 to 17 px or 4.5 to 9 m.

The story, one a loop: the person swings the axe and splits a round, carries one half and then the other to the pile, fetches a new round, sets it on the block and lifts the axe again. The pile is two deep: both halves go to its back row, out of sight behind the front one, and the new round comes from there, so the pile and the block end as they began. The moose lowers its head, drinks, lifts it dripping and looks across. Two leaves land on the lake, each with a small ring, and the smoke climbs, widens and fades.

The face: plain sky for the clock and date, with the far shore lower; the birches keep to the left edge and the smoke to the right, and nothing moves at columns 10 to 54 above row 28.

The ramps and most of the helpers are those of the series' opener, virginia_falls_nahanni.py; the nt_bush_ ramps are this picture's own.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bush-cabin-woodsmoke'
FRAMES, SPEED = 48, 200
META = {"title": "Bush Cabin", "category": "nature",
        "description": "Woodsmoke climbs straight up from a log cabin on a still northern lake ringed in gold birches, as someone splits wood and a moose drinks at the far shore. #cabin #moose #northwestterritories #pixelart"}
# the series' dark pair, for pale skies
TEXT = ('#101C54', '#680C34')

# The series' ramps used here, as the opener (virginia_falls_nahanni.py) sets them, then this picture's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear cold autumn day: strong blue (0-1), clear blue (2-3), pale blue (4-5), ice haze (6-7), pale gold over the land (8-10)
    'nt_day': pk.make_ramp(['#4588DA', '#70ACE8', '#9CCBF1', '#C8E3F0', '#F0ECD6', '#FFF2CE']),
    # woodsmoke: slate blue (0-2), dove blue (3-5), lilac grey (6-7), warm white (8-10)
    'nt_smoke': pk.make_ramp(['#465878', '#6E82A2', '#9AA8C0', '#C2C8D2', '#E6DFD8', '#FFF6E4']),
    # peat, turf cut open, mud: ink brown (0-1), peat (2-3), brown (4-5), dun (6-7), pale (8-10)
    'nt_peat': pk.make_ramp(['#1C1834', '#3E2C3A', '#664A40', '#947254', '#C6A47A', '#F2DEB4']),
    # gravel bar, stones of a clear bed: slate (0-1), blue grey (2-3), grey (4-5), warm grey (6-7), pale stone (8-10)
    'nt_gravel': pk.make_ramp(['#2C3C5A', '#586880', '#8A929C', '#B8B4AC', '#E0D4BE', '#FFF4DA']),
    # tundra crimson, dwarf birch: plum (0-1), wine (2-3), crimson (4-5), scarlet rose (6-7), pale (8-10)
    'nt_crimson': pk.make_ramp(['#2C1440', '#6A1A46', '#B02840', '#E2503C', '#FC946A', '#FFDCB0']),
    # sedge and tundra gold: teal brown (0-1), olive (2-3), old gold (4-5), gold (6-7), straw (8-10)
    'nt_sedge': pk.make_ramp(['#24384C', '#565C40', '#968A3C', '#D0B44A', '#F2DA80', '#FFF6CC']),
    # birch and aspen leaf in September, lit: plum brown (0-1), russet (2-3), amber (4-5), gold (6-7), yellow (8), pale (9-10)
    'nt_gold_leaf': pk.make_ramp(['#40284C', '#8C4C34', '#D28A22', '#F9BE2C', '#FFE064', '#FFF6BC']),
    # spruce, dark and lit: ink blue (0-1), spruce (2-3), green (4-5), sunlit olive (6-7), gold green (8-10)
    'nt_spruce': pk.make_ramp(['#0A1C3C', '#113A48', '#23583E', '#567C3C', '#A4AC4C', '#ECDC8A']),
    # moss, willow, low bushes still green: ink teal (0-1), deep green (2-3), moss (4-5), yellow green (6-7), pale (8-10)
    'nt_moss': pk.make_ramp(['#12304A', '#20524A', '#48783E', '#8CA046', '#CEC868', '#F8F0B2']),
    # birch bark: slate marks (0-1), blue shade (2-4), pearl (5-6), birch white (7-8), sunlit (9-10)
    'nt_birch': pk.make_ramp(['#2A2E54', '#667AA4', '#A4B4D0', '#DCDEE0', '#FFF4DC', '#FFFFF2']),
    # teal paint: indigo shade (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), in lamplight (8-10)
    'nt_teal_paint': pk.make_ramp(['#162452', '#17566E', '#22948E', '#5CC6A8', '#B8E6B0', '#FAFAD0']),
    # log walls, weathered: plum (0-1), brown (2-3), log brown (4-5), honey (6-7), in lamplight (8-10)
    'nt_log': pk.make_ramp(['#281A3E', '#543444', '#8C5C44', '#C48E54', '#F0C27C', '#FFECBC']),
    # boardwalk and dock, silvered: violet (0-1), brown grey (2-3), driftwood (4-5), warm silver (6-7), pale (8-10)
    'nt_board': pk.make_ramp(['#2C2648', '#5A4C5E', '#8E7A74', '#BEA68E', '#E6D0AC', '#FFF4D6']),
    # roofs, iron, boots, dark glass: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'nt_iron': pk.make_ramp(['#080A28', '#1C2446', '#3A466A', '#6E7E9A', '#B0BAC8', '#F2EEE0']),
    # lamp and lit window: indigo (0-1), plum (2-3), russet (4-5), amber (6-7), honey (8), cream (9-10)
    'nt_lamp': pk.make_ramp(['#1A1C58', '#583060', '#B85A48', '#FAA63E', '#FFDA78', '#FFFADC']),
    # antler: umber (0-1), brown (2-3), tan (4-5), horn (6-7), pale (8-10)
    'nt_antler': pk.make_ramp(['#382238', '#6C4440', '#A4744E', '#D2A872', '#F2D8A6', '#FFF4D4']),
    # moose, brown feathers: ink (0-1), near black brown (2-3), brown (4-5), russet tan (6-7), buff (8-10)
    'nt_moose': pk.make_ramp(['#120F2A', '#302032', '#583A38', '#8C6248', '#C69A6C', '#F4D8A8']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nt_skin': pk.make_ramp(['#341A30', '#6C3C36', '#A66A48', '#D69A6C', '#F4C69C', '#FFEAD4']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'nt_hair': pk.make_ramp(['#0A0A22', '#241A30', '#4C303A', '#805644', '#B88860', '#EAC496']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'nt_red_cloth': pk.make_ramp(['#3A1242', '#8C1E42', '#D63A3C', '#F86C50', '#FFAA86', '#FFE4CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'nt_blue_cloth': pk.make_ramp(['#121A4C', '#244480', '#4476B4', '#7CA8D8', '#BCD6EC', '#F8F8F0']),
    # spruce and pine bark: plum (0-1), brown (2-3), grey brown (4-5), tan (6-7), lit (8-10)
    'nt_bark': pk.make_ramp(['#221A3C', '#4A3448', '#7A584E', '#AE8460', '#DEB888', '#FFE8BC']),
    # ---- this lake's own
    # gold leaf turned over in still water: deep blue (0-1), plum brown (2-3), copper (4-5), old gold (6-7), pale gold (8-10)
    'nt_bush_gold_water': pk.make_ramp(['#173A62', '#4E4258', '#9A6238', '#D29A34', '#F0C65C', '#FBE6A2']),
    # spruce and bank in the water: ink blue (0-1), deep teal (2-4), dull green (5-7)
    'nt_bush_dark_water': pk.make_ramp(['#0B2146', '#12395A', '#1F5862', '#3F7668', '#7FA07C', '#C4CE9C']),
    # the open lake, holding the sky: ink blue (0-1), lake blue (2-4), clear blue (5-7), pale (8-10)
    'nt_bush_lake': pk.make_ramp(['#123060', '#1F5288', '#3C7EB6', '#70ACD8', '#AED4EA', '#EEF0E2']),
    # weathered logs in the low sun: plum (0-1), umber (2-3), brown (4-5), honey grey (6-7), pale gold (8-10)
    'nt_bush_log': pk.make_ramp(['#24183C', '#50364A', '#86604E', '#BC9064', '#E8C48A', '#FFEBC0']),
    # cut ends of split birch: rust (0-2), tan (3-5), pale wood (6-8), cream (9-10)
    'nt_bush_cut': pk.make_ramp(['#4A2A3C', '#86563E', '#C08E56', '#E8C284', '#FAE4B4', '#FFF8E0']),
})
FINE = ('nt_day',)          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='nt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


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


def shrubs(T, clumps, ramp='nt_crimson', light=0.0, seed=15):
    """Low bushes: hand-laid ragged domes (column, foot row, half width, height), lit on the upper left."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (y - YY) / b
        n = vn(XX, YY, 1.4, seed + k)
        own = 0.7 * u - 0.7 * v + 0.9 * (n - 0.5)
        T.put((u * u + v * v + 0.7 * (n - 0.5) < 1) & (YY <= y), ramp, np.select([own < -0.5, own < 0.1], [6.4, 4.6], 2.6) + light)

# ---- the far shore and its mirror

def crown(T, x, top, foot, half, light=0.0, seed=3):
    """A far birch or aspen in September: a ragged gold crown over a thread of white stem, pale toward the sun on the left and russet away from it."""
    low = foot - max(1, (foot - top) // 6)
    mid, tall = (top + low) / 2, (low - top) / 2 + 0.5
    for y in range(low, foot + 1):
        T.dot(x, y, 'nt_birch', 6.6 + light)
    u, v = (XX - x) / (half + 0.45), (YY - mid) / tall
    n = vn(XX, YY, 1.5, seed) - 0.5
    own = 0.8 * u + 0.6 * v + 0.8 * n
    T.put(u * u + np.abs(v) ** 2.4 + 0.7 * n < 1, 'nt_gold_leaf', np.select([own < -0.35, own < 0.15, own < 0.6], [8.2, 6.6, 5.0], 3.0) + light)


def far_spruce(T, x, top, foot, half, light=0.0):
    """A far spruce: a narrow ragged cone that only widens downward, a lighter side toward the sun."""
    for y in range(top, foot + 1):
        reach = min(half, int((y - top) * half / max(foot - top - 2, 1) + 0.6))
        for c in range(-reach, reach + 1):
            if abs(c) == reach and reach > 1 and (y + (c > 0)) % 3 == 0:
                continue
            T.dot(x + c, y, 'nt_spruce', (3.6 if c < 0 else 2.4 if c == 0 else 1.6) + light)


def far_shore(T, P):
    """The ring of gold round the lake: a low blue hill, then spruces and birches by hand, far ones first, down to one level row of bank."""
    foot = P['shore']
    T.put((YY >= curve_row(P['hill'])) & (YY <= foot), 'nt_spruce', whole(2.6 + 0.7 * (vn(XX, YY * 1.3, 2.4, 3) > 0.6), 2))
    for kind, x, top, half in P['trees']:
        if kind == 's':
            far_spruce(T, x, foot - top, foot, half)
        else:
            crown(T, x, foot - top, foot, half, seed=20 + x, light=-0.8 if kind == 'b' else 0.0)
    T.put(YY == foot, 'nt_sedge', whole(3.0 + 1.4 * (vn(XX, 0 * XX, 2.8, 4) > 0.5), 2))


def curve_row(pts):
    return np.interp(XX, [p[0] for p in pts], [p[1] for p in pts])


IN_WATER = {'nt_gold_leaf': ('nt_bush_gold_water', 0.80, 1.2), 'nt_spruce': ('nt_bush_dark_water', 0.9, 0.0), 'nt_birch': ('nt_bush_lake', 0.8, 1.6), 'nt_sedge': ('nt_bush_gold_water', 0.8, 0.0),
            'nt_moss': ('nt_bush_dark_water', 0.9, 0.0), 'nt_crimson': ('nt_crimson', 0.55, 0.0)}


def lake(T, P, shore, on, bands=False):
    """Water as still as glass: what stands above the level row `shore` turned over below it, each material on its own darker, bluer ramp, in broad level bands: rows go in pairs, every second pair a pixel out of line and a little darker, and
    hand-laid ragged breaks (row, first column, last column) let the open lake through. Where the sky is mirrored the lake keeps its own blue, paler far off. bands: for tall things near us, the open lake between every two bands further down."""
    src, name = T.step.copy(), T.name.copy()
    open_ = np.zeros((N, N), bool)
    for y, a, b in P['breaks']:
        open_[y, max(a, 0):b + 1] = True
    for y in range(shore + 1, N):
        pair = (y - shore - 1) // 2
        up = shore - 1 - 2 * pair
        for x in range(N):
            if not on[y, x]:
                continue
            q = min(N - 1, max(0, x + pair % 2))
            near_ = [(T.names[name[up, c]], src[up, c]) for c in (q, max(q - 1, 0), min(q + 1, N - 1))] if up >= 0 else [('nt_day', 0)] * 3
            names = [n for n, _ in near_]
            what = names[1] if names[1] == names[2] and names[0] != 'nt_birch' else names[0]          # a lone pixel takes the tone of its neighbours, so that the bands stay broad
            if what in IN_WATER and not open_[y, x] and not (bands and pair > 3 and pair % 4 == 2):
                ramp, k, add = IN_WATER[what]
                tone = src[up, q] if what == 'nt_birch' else float(np.mean([s for n, s in near_ if n == what])) + (1.0 if bands and what == 'nt_gold_leaf' else 0.0)
                T.dot(x, y, ramp, whole(whole(tone * k + add) - 0.5 * (pair % 2) - 0.03 * (y - shore), 2))
            else:
                s = float(np.interp(y - shore, [0, 8, 20, 34], P['blue'])) - 0.8 * (float(vn(x / 8.0, y * 1.3, 1.0, 7)) > 0.72)
                T.dot(x, y, 'nt_bush_lake', whole(s, 2))


# ---- the cabin

def cabin(T, P):
    """The cabin, seen from its corner at 7 px to the metre: the long wall on the left in the sun, foreshortened to `side` px, the gable end toward us in half shade, all its logs level. Five rounds of log a wall, 3 px each: a lit row, a
    middle one, a dark seam; at each corner the notched ends of the logs stand out by turns. A low roof of boards under sod, a plank door of 1.9 m (13 px), one small window without a bar and a stovepipe."""
    x0, foot, side, wide, tall, rise = P['cabin']
    c, r, eave = x0 + side, x0 + side + wide - 1, foot - tall
    mid = c + wide / 2 - 0.5
    # the walls, log by log
    for y in range(eave + 1, foot + 1):
        j = (foot - y) % 3                                            # 2 the lit top of a log, 1 its middle, 0 the seam
        for x in range(x0, c):
            T.dot(x, y, 'nt_bush_log', (7.8, 6.4, 3.0)[2 - j] - 0.5 * (float(vn(x / 4.0, y // 3 * 5.0, 1.0, 5)) > 0.66) - 2.6 * (y == eave + 1))
        for x in range(c, r + 1):
            T.dot(x, y, 'nt_bush_log', (5.4, 4.2, 1.6)[2 - j] - 0.5 * (float(vn(x / 4.0, y // 3 * 5.0, 1.0, 8)) > 0.66) - 2.0 * (y == eave + 1))
    # the gable above the walls
    for y in range(eave - rise, eave + 1):
        half = (y - (eave - rise)) * (wide / 2 + 1) / rise
        for x in range(N):
            if abs(x - mid) <= half and c <= x <= r:
                T.dot(x, y, 'nt_bush_log', 3.4 if (eave - y) % 3 else 1.6)
    # the notched corners: round pale log ends
    for k in range(0, tall // 3):
        y = foot - 3 * k - 1
        if k % 2 == 0:
            for col, step in ((c - 1, 8.4), (c, 6.6)):
                T.dot(col, y - 1, 'nt_bush_cut', step)
                T.dot(col, y, 'nt_bush_cut', step - 1.2)
            T.dot(r + 1, y - 1, 'nt_bush_cut', 5.4)
            T.dot(r + 1, y, 'nt_bush_cut', 4.2)
        else:
            T.dot(x0 - 1, y - 1, 'nt_bush_cut', 7.4)
            T.dot(x0 - 1, y, 'nt_bush_cut', 6.0)
            T.dot(r, y - 1, 'nt_bush_log', 6.0)
    # the roof: the sunny slope over the long wall, then the edge of the near slope pair
    over = 2
    for y in range(eave - rise - 1, eave + 1):
        u = (eave - y) / (rise + 1)
        a, b = x0 - over + u * (mid - c + over), c - over + u * (mid - c + over)
        for x in range(math.floor(a + 0.5), math.floor(b + 0.5) + 1):
            n = float(vn(x / 1.6, y * 1.0, 1.4, 6))
            T.dot(x, y, 'nt_moss', 6.6 + 1.0 * (n > 0.62) - 1.4 * (n < 0.32) if y < eave else 3.0)
            if y == eave:
                T.dot(x, y, 'nt_board', 6.6)
            elif n > 0.80:
                T.dot(x, y, 'nt_sedge', 7.0)
    for x in range(c - over, r + over + 1):
        u = abs(x - mid) / (wide / 2 + over)
        top = math.floor(eave - rise - 1 + u * (rise + 1) + 0.5)
        left = x < mid
        T.dot(x, top, 'nt_moss', 7.4 if left else 4.6)
        T.dot(x, top + 1, 'nt_board', 7.6 if left else 5.4)
        if c <= x <= r:
            T.dot(x, top + 2, 'nt_bush_log', 1.2)
    # the stovepipe
    px, py, long = P['pipe']
    for y in range(py, py + long):
        T.dot(px, y, 'nt_iron', 6.6 if y != py + 2 else 4.4)
        T.dot(px + 1, y, 'nt_iron', 3.0 if y != py + 2 else 2.0)
    # door and window
    dx, wx = P['door'], P['window']
    for y in range(foot - 12, foot + 1):
        for k, step in enumerate((5.2, 4.4, 5.0, 4.2, 3.4)):
            T.dot(dx + k, y, 'nt_teal_paint', step - (1.6 if y == foot - 12 else 0))
        T.dot(dx - 1, y, 'nt_board', 6.2)
        T.dot(dx + 5, y, 'nt_board', 4.0)
    for k in range(-1, 6):
        T.dot(dx + k, foot - 13, 'nt_board', 6.2 if k < 5 else 4.0)
    T.dot(dx + 1, foot - 6, 'nt_iron', 8.0)
    w, h = P['pane']
    for j in range(-1, h + 1):
        for i in range(-1, w + 1):
            edge = i in (-1, w) or j in (-1, h)
            T.dot(wx + i, foot - 10 + j, 'nt_board' if edge else 'nt_lamp', (7.0 if j == h or i == -1 else 4.6) if edge else 7.4 - 0.6 * j)


def ground(T, P):
    """The near bank: short sunlit grass with patches of moss and crimson, a ragged lip and one dark row at the water."""
    top = curve_row(P['bank']) + 0.9 * (vn(XX, 0 * XX, 1.8, 4) - 0.5)
    on = YY >= top
    n, m = vn(XX / 1.8, YY * 1.1, 1.5, 9), vn(XX / 3.2, YY, 2.4, 12)
    T.put(on, 'nt_moss', whole(5.4 + 0.9 * (n > 0.64) - 1.0 * (n < 0.28) - 0.10 * (YY - top), 2))
    T.put(on & (m > 0.63), 'nt_sedge', whole(5.6 + 0.8 * (n > 0.6) - 0.8 * (n < 0.3), 2))
    T.put(on & (YY - top < 1), 'nt_sedge', 7.0)
    return on


def pile(T, x, foot, rows):
    """The stacked wood: two deep against the long wall, cut ends toward us, each end 2 to 3 px of pale birch with a dark gap below and beside it; rows of unlike length, the bottom one first."""
    for j, row in enumerate(rows):
        y = foot - 3 * j
        at = x + row[0]
        long = sum(row[1:]) + len(row) - 2
        for c in range(at - 1, at + long + 1):
            for d in range(3):
                T.dot(c, y - d, 'nt_bush_cut', 0.6)
        for k, w in enumerate(row[1:]):
            for c in range(w):
                T.dot(at + c, y - 1, 'nt_bush_cut', 8.6 - 1.6 * (c == w - 1) - 0.8 * ((k + j) % 3 == 1))
                T.dot(at + c, y, 'nt_bush_cut', 6.6 - 1.4 * (c == w - 1) - 0.8 * ((k + j) % 3 == 1))
            at += w + 1


BLOCK = ['tttttt', 'qTTTTq', 'bBBBBd', 'bBBBdd', 'bBBBdd']
BLOCK_INK = dict(t=('nt_bush_cut', 8.2), T=('nt_bush_cut', 7.0), q=('nt_bush_cut', 5.6), b=('nt_bark', 6.4), B=('nt_bark', 4.8), d=('nt_bark', 2.8))


# ---- the person, 12 px or 1.7 m, and the wood. Each pose is 16 columns by 16 rows, the last row on the ground: the block stands at columns 0 to 5, the person at 9 to 12, facing left; turned round (flipped) they face the pile.
LEGS = ['.........tttq...', '.........tt.qq..', '........tt..qq..', '........tt...q..', '.......bbb..bbb.']
HEAD = ['.........hhhh...', '.........sehh...', '.........ssh....']
NONE = ['................'] * 4
WHO = {
    'raise': ['.............XX.', '............aXX.', '...........a.X..', '..........ssc...', '.........hhhhc..', '.........sehhc..', '.........sshccc.', '.........ccccc..', '.........cccd...', '.........cccd...', '.........cccd...'] + LEGS,
    'mid': ['...XX...........', '...XXX..........', '....a...........', '.....a..........', '.....a...hhhh...', '......ss.sehh...', '.......ccssh....', '........ccccd...', '.........cccd...', '.........cccd...', '.........cccd...'] + LEGS,
    'strike': ['................'] * 5 + ['.........hhhh...', '........sehhd...', '........sshcccd.', '.......cccccccd.', '.XX..ssccc.cccd.', '.XXaa.....cccd..'] + LEGS,
    'stand': NONE + HEAD + ['.........cccd...', '........cccccd..', '........ccccdd..', '........s.ccd...'] + LEGS,
    'grip': NONE + ['................', '.........hhhh...', '........sehhh...', '........sshccd..', '.......ccccccd..', '.......sc..ccd..', '.........cccd...'] + LEGS,
    'reach': NONE + ['................', '........hhhh....', '.......sehhh....', '.......sshcccd..', '......cccccccd..', '....sscc.cccd...', '.........cccd...'] + LEGS,
    'hold': NONE + HEAD + ['.........cccd...', '.......cccccd...', '......ssccddd...', '.........ccd....'] + LEGS,
    'lay': NONE + HEAD + ['.......ccccd....', '.....ssccccd....', '.........cccd...', '.........cccd...'] + LEGS,
    'low': NONE + HEAD + ['.........cccd...', '........cccccd..', '.XX...ssccddd...', '.XXaaaa..ccd....'] + LEGS,
}
WHO_INK = dict(h=('nt_hair', 0.8), s=('nt_skin', 5.8), e=('nt_skin', 3.4), c=('nt_red_cloth', 5.0), d=('nt_red_cloth', 2.8), t=('nt_blue_cloth', 3.2), q=('nt_blue_cloth', 1.8), b=('nt_peat', 3.2),
               a=('nt_bush_cut', 5.2), X=('nt_iron', 8.4))
WOOD_INK = dict(w=('nt_bush_cut', 8.6), W=('nt_bark', 6.0), v=('nt_bark', 3.6), m=('nt_bark', 4.8), o=('nt_bush_cut', 7.2))
# the wood on the block by name: rows standing on the block's top, which is 5 px above the ground, and the first column
ON_BLOCK = {'log': (1, ['wwww', 'WWWv', 'mWWv', 'WWmv']), 'split': (0, ['ww..ww', 'Wo..oW', 'Wo..oW', '.Wo.oW']), 'one': (0, ['ww', 'Wo', 'Wo', 'Wo']), 'none': (0, [])}
# the loop, pose by pose: (the person, turned round or not, what stands on the block, the axe left in the block or not, what is in the hands)
PART = ([('raise', 0, 'log', 0, 0)] * 3 + [('mid', 0, 'log', 0, 0), ('strike', 0, 'split', 0, 0), ('strike', 0, 'split', 0, 0), ('grip', 0, 'split', 1, 0), ('stand', 0, 'split', 1, 0), ('reach', 0, 'split', 1, 0), ('hold', 0, 'one', 1, 'half')]
        + [('hold', 1, 'one', 1, 'half'), ('lay', 1, 'one', 1, 'high'), ('lay', 1, 'one', 1, 'low'), ('stand', 1, 'one', 1, 0), ('stand', 0, 'one', 1, 0), ('reach', 0, 'one', 1, 0), ('hold', 0, 'none', 1, 'half')]
        + [('hold', 1, 'none', 1, 'half'), ('lay', 1, 'none', 1, 'high'), ('lay', 1, 'none', 1, 'low'), ('lay', 1, 'none', 1, 'round'), ('hold', 1, 'none', 1, 'log'), ('hold', 1, 'none', 1, 'log')]
        + [('hold', 0, 'none', 1, 'log'), ('reach', 0, 'log', 1, 0), ('reach', 0, 'log', 1, 0), ('stand', 0, 'log', 1, 0), ('stand', 0, 'log', 1, 0), ('grip', 0, 'log', 1, 0), ('low', 0, 'log', 0, 0), ('low', 0, 'log', 0, 0), ('mid', 0, 'log', 0, 0)])
HELD = {'half': (4, 6, ['ww', 'Wo', 'Wo', 'Wo']), 'high': (2, 5, ['www', 'ooo']), 'low': (2, 7, ['www', 'ooo']), 'round': (1, 6, ['wwww', 'WWWv']), 'log': (3, 5, ['wwww', 'WWWv', 'mWWv', 'WWmv'])}


def splitting(T, P, p):
    """The person, the block, the axe and the pile at one pose. Both halves go to the back row of the pile, out of our sight behind the front one, and the next round comes from there too: so the pile and the block are at the end as they were at the start."""
    x, foot = P['work']
    who, turned, on, axe, held = PART[p]
    if held:
        c, row, rows = HELD[held]
        c = 21 - c - len(rows[0]) + 1 if turned else c
        T.sprite(rows, x + c, foot - 15 + row + len(rows) - 1, WOOD_INK, flip=bool(turned))
    pile(T, *P['pile'])
    T.sprite(BLOCK, x, foot, BLOCK_INK)
    c, rows = ON_BLOCK[on]
    T.sprite(rows, x + c, foot - 5, WOOD_INK)
    if axe:
        for q, r in ((8, 7), (7, 8), (6, 9)):
            T.dot(x + q, foot - 15 + r, 'nt_bush_cut', 5.2)
        T.sprite(['X', 'X'], x + 5, foot - 5, dict(X=('nt_iron', 8.4)))
    T.sprite(WHO[who], x + (6 if turned else 0), foot, WHO_INK, flip=bool(turned))


# ---- the moose, 3.5 px to the metre: 7 px at the shoulder or 2 m, antlers of 1.4 m. One body, three heads; the legs end at the waterline, the last row.
MOOSE = {
    'up': ['.........A....A..', '.........AA.A.AA.', '..........AAAAA..', '......BBb.aabb...', '....BBbbbbbbbbb..', '.BBBbbbbbbbbbbbb.', '.Bbbbbbbbbb.bbnnn', '.bbm..bbbmm...nnn', '.l.k...l.k.....n.', '.l.k...l.k.......', '.l.k...l.k.......'],
    'look': ['.........A...A...', '.........AA.AA.A.', '..........AAAAA..', '......BBb.aabbbn.', '....BBbbbbbbbbbnn', '.BBBbbbbbbbbb.nnn', '.Bbbbbbbbbbb...n.', '.bbm..bbbmm......', '.l.k...l.k.......', '.l.k...l.k.......', '.l.k...l.k.......'],
    'mid': ['.................', '..........A....A.', '..........AA.AAA.', '......BBb..AAAA..', '....BBbbbbbaab...', '.BBBbbbbbbbbbbb..', '.Bbbbbbbbbbbbbbb.', '.bbm..bbbmm.bbnn.', '.l.k...l.k...nnn.', '.l.k...l.k....n..', '.l.k...l.k.......'],
    'down': ['.................', '.................', '...........A...A.', '......BBb..AA.AAA', '....BBbbbb..AAAA.', '.BBBbbbbbbb.aab..', '.Bbbbbbbbbbbbbb..', '.bbm..bbbmbbbbb..', '.l.k...l.k..bbbn.', '.l.k...l.k...nnn.', '.l.k...l.k....nn.'],
}
MOOSE_INK = dict(b=('nt_moose', 2.6), B=('nt_moose', 4.0), m=('nt_moose', 1.2), n=('nt_moose', 4.4), l=('nt_board', 5.4), k=('nt_board', 3.4), A=('nt_antler', 7.4), a=('nt_antler', 4.6))
MOOSE_PART = ['up'] * 6 + ['mid'] * 2 + ['down'] * 8 + ['mid'] * 2 + ['look'] * 10 + ['up'] * 4


def moose(T, P, p):
    """The bull in the shallows of the far point, his head by the pose; his small dark broken mirror, the waterline, and drops and rings while he drinks."""
    x, foot = P['moose']
    pose = MOOSE_PART[p]
    for row, a, b, step in ((1, 1, 1, 2.2), (1, 3, 3, 2.2), (1, 7, 7, 2.2), (1, 9, 9, 2.2), (2, 2, 4, 2.0), (2, 7, 9, 2.0), (4, 4, 9, 2.4)):
        for c in range(a, b + 1):
            T.dot(x + c, foot + row, 'nt_bush_lake', step)
    T.sprite(MOOSE[pose], x, foot, MOOSE_INK)
    for c in (0, 2, 4, 6, 8, 11):
        T.dot(x + c, foot, 'nt_bush_lake', 7.6)
    if pose == 'down':
        for c in (11, 16) if p % 4 < 2 else (10, 17):
            T.dot(x + c, foot + (c > 12), 'nt_bush_lake', 8.0)
    for start, c in ((16, 14), (18, 16), (20, 15)):                    # water running off his nose
        row = foot - 3 + 2 * (p - start)
        if 0 <= p - start < 3 and row <= foot + 1:
            T.dot(x + c, row, 'nt_bush_lake', 9.0)


# ---- what moves in the air

def pvn(x, y, sx, sy, tall, seed):
    """Smooth noise that repeats every `tall` rows (a whole number of cells of sy rows), so that smoke climbing through it closes the loop."""
    fx, fy = x / sx, y / sy
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    cells = round(tall / sy)
    a, b, c, d = (_hash(x0 + i, np.mod(y0 + j, cells), seed) for j in (0, 1) for i in (0, 1))
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def smoke(im, P, p):
    """Woodsmoke climbing from the stovepipe, quite straight in still air, 1 px a pose: one unbroken soft column, dense and narrow at the pipe, broader and fainter as it climbs, warm white toward the sun and blue on its other side."""
    x, foot, top, wide, much = P['smoke']
    u = np.clip((foot - YY) / (foot - top), 0, 1)
    climb = YY + p
    half = 1.2 + (wide - 1.2) * u ** 0.8
    mid = x + 0.5 * half * P['drift']
    edge = (XX - mid) / half + 0.7 * (pvn(XX, climb, 5.0, 4.0, 32, 5) - 0.5) * np.clip(1.5 * u, 0.1, 1)
    a = np.clip(1.5 - np.abs(edge) * 1.15, 0, 1) * much * (1 - 0.55 * u) * (YY <= foot)
    lump = pvn(XX, climb, 3.5, 4.0, 32, 9)
    tone = 8.4 - 2.2 * (edge > 0.25) - 1.0 * (lump < 0.36) + 0.8 * (lump > 0.68) - 0.8 * u
    if 'only' in P:
        a = a * P['only']
    a = whole(np.clip(a, 0, 0.9), 10)[..., None]
    return im * (1 - a) + colours('nt_smoke', whole(tone, 2)) * a


def leaf(T, P, p):
    """Two gold leaves, one after another: each lets go of a birch, sways down, lands on the lake, and a small ring of two open arcs opens round it and fades."""
    for start, x, y, down, drift in P['leaves']:
        i = (p - start) % BEATS
        fall = (down - y) // 2
        if i < fall:
            T.dot(x + drift * (i / fall) ** 3 + 0.6 * math.sin(0.9 * i), y + 2 * i, 'nt_gold_leaf', 8.6)
        elif i < fall + 7:
            at, j = x + drift, i - fall
            T.dot(at, down, 'nt_gold_leaf', 8.4 - 0.5 * j)
            r = 1 + (j + 1) // 2
            step = 8.0 - 0.6 * j
            for c in range(-r + 1, r):
                T.dot(at + c, down - 1 - (j > 3), 'nt_bush_lake', step - 0.8)
            for c in range(-r, r + 1):
                T.dot(at + c, down + 1 + (j > 3), 'nt_bush_lake', step)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.0), (8, 0.75), (14, 2.0), (20, 4.0)], shore=25, hill=((0, 15), (10, 17), (22, 18), (34, 15), (48, 13), (63, 15)),
        trees=(('s', 12, 11, 2), ('s', 19, 10, 2), ('s', 27, 11, 2), ('s', 35, 15, 2), ('s', 46, 17, 3), ('s', 51, 14, 2), ('s', 61, 17, 3), ('b', 15, 7, 2), ('g', 22, 8, 3), ('b', 30, 9, 2), ('g', 40, 13, 3), ('b', 49, 10, 2), ('g', 56, 12, 3), ('g', 63, 10, 2), ('g', 11, 8, 2), ('g', 26, 7, 2), ('g', 34, 8, 2), ('g', 18, 7, 2), ('g', 44, 8, 2), ('g', 59, 7, 2)),
        breaks=((29, 17, 27), (30, 9, 12), (30, 15, 31), (31, 9, 35), (32, 9, 32), (33, 9, 34), (34, 9, 36), (35, 9, 33), (36, 9, 35), (37, 9, 31), (33, 38, 43), (34, 45, 50)), blue=(5.6, 5.4, 4.6, 2.8),
        point=((0, 33), (4, 34), (8, 37), (11, 39)), point_foot=39,
        birches=((((3, 6), (3, 38)), 2, 38, ((13, 1), (19, 2), (26, 1), (33, 2))), (((8, 16), (8, 38)), 1, 38, ())),
        birch_leaves=((2, 3, 4, 3.4), (6, 7, 4, 3), (0, 9, 4, 3), (4, 13, 4, 2.8), (8, 15, 3.4, 2.6), (1, 19, 3.4, 2.4), (9, 21, 3, 2.4), (5, 24, 3, 2), (0, 28, 2.8, 2), (8, 28, 2.6, 1.8)),
        point_shrubs=((1, 38, 3, 4), (6, 39, 3, 3)),
        moose=(10, 40), bank=((0, 72), (7, 66), (9, 60), (14, 57.4), (22, 56), (34, 55), (64, 54)),
        cabin=(30, 58, 11, 20, 15, 5), pipe=(56, 29, 14), door=44, window=53, pane=(4, 4),
        work=(12, 61), pile=(31, 59, ((0, 2, 3, 2), (1, 3, 2), (1, 2, 3))),
        smoke=(56.5, 28, -6, 6.0, 0.95), drift=0.0,
        shrubs=((62, 64, 5, 3), (54, 65, 4, 3), (39, 65, 4, 2.4)), leaves=((1, 10, 24, 48, 6), (12, 11, 22, 46, 4)),
    ),
    False: dict(
        sky=[(0, 0.25), (4, 1.5), (24, 1.5), (30, 3.5)], shore=34, hill=((0, 27), (10, 28), (22, 29), (34, 28), (48, 28), (63, 28)),
        trees=(('s', 12, 8, 2), ('s', 19, 8, 2), ('s', 27, 8, 2), ('s', 35, 8, 2), ('s', 46, 8, 2), ('s', 51, 7, 2), ('s', 61, 12, 3), ('b', 15, 7, 2), ('g', 23, 8, 3), ('b', 30, 7, 2), ('g', 40, 8, 3), ('b', 49, 7, 2), ('g', 56, 8, 3), ('g', 63, 9, 2), ('g', 11, 6, 2), ('g', 26, 6, 2), ('g', 34, 6, 2), ('g', 18, 5, 2), ('g', 44, 6, 2), ('g', 59, 6, 2)),
        breaks=((36, 16, 25), (37, 9, 12), (37, 14, 29), (38, 9, 33), (39, 9, 33), (40, 9, 34), (41, 9, 32), (42, 9, 34), (43, 9, 30), (39, 36, 42)), blue=(5.6, 5.4, 4.6, 2.8),
        point=((0, 41), (4, 42), (8, 43), (11, 45)), point_foot=45,
        birches=((((3, 6), (3, 44)), 2, 44, ((13, 1), (19, 2), (26, 1), (33, 2), (39, 1))), (((8, 18), (8, 44)), 1, 44, ())),
        birch_leaves=((2, 5, 4, 3.4), (6, 9, 4, 3), (0, 11, 4, 3), (4, 16, 4, 2.8), (8, 19, 3.4, 2.6), (1, 23, 3.4, 2.4), (9, 26, 3, 2.4), (5, 30, 3, 2), (0, 34, 2.8, 2), (8, 34, 2.6, 1.8)),
        point_shrubs=((1, 44, 3, 4), (6, 45, 3, 3)),
        moose=(9, 47), bank=((0, 75), (7, 69), (9, 63), (14, 60), (22, 58.4), (34, 57.4), (64, 57)),
        cabin=(30, 60, 11, 20, 15, 5), pipe=(57, 31, 14), door=44, window=53, pane=(4, 4),
        work=(12, 63), pile=(31, 61, ((0, 2, 3, 2), (1, 3, 2), (1, 2, 3))),
        smoke=(57.5, 30, -6, 4.6, 0.95), drift=0.9, only=(XX >= 55) | (YY >= 28),
        shrubs=((62, 65, 5, 2.4),), leaves=((1, 10, 29, 53, 6), (12, 11, 28, 51, 4)),
    ),
}


_STILL = {}


def still(art):
    """Everything that never moves behind the people and animals: sky, far shore, lake, the near point with its birches and their mirror, the bank and the cabin."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    far_shore(T, P)
    lake(T, P, P['shore'], YY > P['shore'])
    before = (T.step.copy(), T.name.copy())
    foot = P['point_foot']
    top = curve_row(P['point'])
    T.put((YY >= top) & (YY <= foot) & (XX <= P['point'][-1][0]), 'nt_moss', whole(4.0 + 1.6 * (vn(XX, YY, 1.8, 6) > 0.55), 2))
    shrubs(T, P['point_shrubs'])
    for b in P['birches']:
        birch(T, *b)
    leaves(T, P['birch_leaves'], seed=30)
    mine = ((T.step != before[0]) | (T.name != before[1])) & (YY <= foot)
    flipped = np.zeros((N, N), bool)
    for y in range(foot + 1, N):
        if 0 <= 2 * foot + 1 - y < N:
            flipped[y] = mine[2 * foot + 1 - y]
    lake(T, P, foot, flipped, bands=True)
    ground(T, P)
    cabin(T, P)
    shrubs(T, P['shrubs'])
    _STILL[art] = T
    return T


def scene(art, p=0):
    """One pose as a picture."""
    P, S = PLAN[art], still(art)
    T = Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    leaf(T, P, p)
    moose(T, P, p)
    splitting(T, P, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return smoke(im, P, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        pose = {p: np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([pose[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bush_cabin')


if __name__ == '__main__':
    skies = {'day': [(y, pk.shade('nt_day', s)) for y, s in PLAN[False]['sky'][1:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
