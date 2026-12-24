"""monhegan-cliffs: a painter above the headlands of Monhegan Island, in the Maine series on a 64x64 LED panel.

The picture. A clear, windy July afternoon. From a grassy cliff top we look along the coast: three dark headlands, one behind another, drop sheer into the sea, each paler and bluer with distance, with grass and a
few spruces on top, broken planes of slate, violet and rust, and green surf far below at their feet. At the left a painter in a straw sun hat and a coral shirt stands at a light folding easel; the small canvas
shows a few plain bands of colour. A raft of nine eiders rides the swell offshore, and a gull hangs on the wind below us. Daisies and a low bayberry bush grow in the grass.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The swell runs in twice, and the white lace climbs and slides back at the foot of each headland, one after another; the painter lays a
stroke on the canvas, leans back to look, and holds the hat while a gust bends the grass; then the brush goes back to the canvas. The eiders rise and dip with the swell.

The face. The horizon lies lower, the near headland stands in the right-hand column beside the clock, and the painter and the two farther headlands are below it. Nothing at x 10-54 above row 28 changes.

Ramps, text colours and the helpers down to `streaks` are the series' own, from lobster_boat_dawn.py. New here, to copy:
- headland: a sea cliff from its crest, its nose and its foot, with hand-laid ribs broken into leaning blocks; one drawing serves face and art;
- ocean: deep water seen from a height, its swell in long slanting lines; lace: surf small with distance, climbing a cliff's foot;
- painter and easel; eiders; meadow (grass that bends in a gust), daisies, bayberry."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'monhegan-cliffs'
FRAMES, SPEED = 48, 200
META = {"title": "Monhegan Island", "category": "nature",
        "description": "A painter in a sun hat works at a small easel in the windy grass above Monhegan Island's dark headlands, green surf at their feet and a raft of eiders offshore, in Maine. "
                       "#maine #island #pixelart"}
TEXT = ('#0C2450', '#5C0A2A')          # the series' dark pair, for pale skies

pk.register_ramps({
    # salt-blue morning sky: salt blue (0-2), clear blue (3-4), pale blue (5-6), silver (7-8), cream (9-10)
    'me_morning': pk.make_ramp(['#2F6AB8', '#5592D6', '#86B8EA', '#B6D8F2', '#DDEBF0', '#FFF6E0']),
    # green surf: deep green (0-2), sea green (3-5), light through a wave (6-7), foam (8-10)
    'me_surf': pk.make_ramp(['#0A3A4C', '#126460', '#2A9A80', '#72CCA4', '#BCECCC', '#F8FFF0']),
    # foam and spray: blue shade (0-2), pale blue (3-4), pale aqua (5-6), white (7-10)
    'me_foam': pk.make_ramp(['#4A7CB0', '#7CAED0', '#ACD4E4', '#D4ECF0', '#F4F8F4', '#FFFFFA']),
    # spruce: ink blue (0-1), blue spruce (2-3), spruce green (4-5), light green (6-7), sunlit tips (8-10)
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    # fern, meadow and blueberry leaf: blue shade (0-1), blue green (2-3), fern green (4-5), fresh green (6-7), sunlit (8-10)
    'me_meadow': pk.make_ramp(['#103250', '#175C5C', '#2E8C5C', '#6CBA68', '#BCDC84', '#FAF4B4']),
    # ripe blueberries, and denim or any blue cloth: ink (0-1), deep blue (2-3), blue (4-5), powder blue (6-8), bloom (9-10)
    'me_berry': pk.make_ramp(['#161C4A', '#2A3A80', '#4860B4', '#7C94D6', '#B4C8EE', '#EEF0FA']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'me_wood': pk.make_ramp(['#2A1C44', '#5C3852', '#94624E', '#C8945C', '#F0C88C', '#FFEECA']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-5), lilac white (6-7), warm white (8-10)
    'me_white': pk.make_ramp(['#3E5CA0', '#6E90C8', '#A4BEE4', '#D2DCF0', '#FFF0DC', '#FFFEF6']),
    # red and coral paint: wine (0-1), dark red (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'me_red': pk.make_ramp(['#3A0E34', '#7C1A3C', '#C42C34', '#F0543E', '#FF9A78', '#FFDCC0']),
    # oilskins, orange and yellow paint, yellow trap wire, warm cloth: wine (0-1), rust (2-3), orange (4-5), amber (6), yellow (7-8), pale (9-10)
    'me_oilskin': pk.make_ramp(['#4E1A3A', '#A83428', '#EE6A1C', '#FFA81C', '#FFDC48', '#FFF6B0']),
    # moose, beaver, dark fur and hair: ink (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'me_moose': pk.make_ramp(['#1A1230', '#3E2438', '#6E4440', '#A46E4E', '#D6A678', '#FAE0B8']),
    # gull and loon, black and white: black (0-1), slate (2-4), back of a gull (5-6), pale grey (7-8), white (9-10)
    'me_gull': pk.make_ramp(['#0A1024', '#2A3450', '#5C6C90', '#98A8C8', '#D4DCEA', '#FFFFFA']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'me_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # the near headland: ink violet (0-1), dark slate violet (2-4), stone (5-6), rust to pale lichen (7-10)
    'me_monhegan_rock': pk.make_ramp(['#15173A', '#2B2A50', '#474468', '#70667E', '#A89498', '#E6D2BC']),
    # rust on the rock: wine (0-2), rust (3-5), ochre (6-10)
    'me_monhegan_rust': pk.make_ramp(['#33203F', '#5E3245', '#8C4A40', '#B86C44', '#DC9C62', '#F4CE98']),
    # the second headland, bluer
    'me_monhegan_mid': pk.make_ramp(['#22346A', '#34497F', '#4D6494', '#6F82AC', '#98A4C2', '#CCCCD8']),
    # the farthest headland, palest
    'me_monhegan_far': pk.make_ramp(['#3F6AA6', '#5580B6', '#6E96C6', '#8CAED4', '#AEC8E2', '#D2E0EE']),
    # the open sea in wind: navy (0-1), deep blue (2-4), blue (5-6), blue-green (7-8), pale crest (9-10)
    'me_monhegan_sea': pk.make_ramp(['#0B2C5C', '#114479', '#1B5F93', '#2F80A8', '#62AABC', '#C4E4E4']),
    # sun hat and bare canvas: violet shade (0-2), straw in shade (3-5), straw (6-8), cream (9-10)
    'me_monhegan_straw': pk.make_ramp(['#5A3C5C', '#946248', '#CC9850', '#F0CC78', '#FFE8AC', '#FFFAE4']),
})
FINE = ('me_morning',)          # laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='me_sunrise'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def streaks(T, marks, lift=1.0, ramp='me_sunrise'):
    """Thin level clouds lit from below: marks of (first column, row, length); each takes the sky's own ramp `lift` steps further on, its ends a step softer."""
    for x, y, long in marks:
        for q in range(x, x + long):
            if 0 <= q < N and 0 <= y < N:
                T.dot(q, y, ramp, T.step[y, q] + lift * (0.5 if q in (x, x + long - 1) else 1))



def lerp(pts, at):
    """Straight lines through hand-laid (place, value) points."""
    return np.interp(at, [a for a, _ in pts], [b for _, b in pts])


# ---- water

def ocean(T, top, p, rake=0.062):
    """Open sea from a height: blue at the horizon, deepest in the middle distance, greener toward us, with a swell in long slanting crest lines that draw together toward the horizon and roll in, two places a loop."""
    q = np.clip(YY - top, 0, None)
    base = np.interp(q, [0, 2, 10, 24, 44], [5.6, 4.6, 3.4, 2.8, 2.6])
    wander = 0.22 * (vn(XX, YY, 13.0, 5) - 0.5)
    roll = (4.6 * np.log(q / 5.0 + 1) - rake * XX * 12 / (q * 0.35 + 8) + wander - 2 * p / BEATS) % 1.0
    long = vn(XX + 3 * np.floor(YY / 2), np.floor(YY / 2) * 3.1, 9.0, 9)                # crests are long but break off
    crest = (roll > 0.76) & (long > 0.30)
    back = (roll > 0.34) & (roll < 0.62)
    T.put(YY >= top, 'me_monhegan_sea', whole(base + 1.5 * crest * np.clip(0.4 + q / 12, 0, 1) - 0.7 * back, 2))


def surge(p, late):
    """How high the white water stands at a headland's foot, 0 to 1: it climbs quickly and slides back slowly, twice a loop; late: poses after the near headland's."""
    u = ((p - late) / BEATS * 2) % 1.0
    return float(1 - ease(u / 0.62) if u < 0.62 else ease((u - 0.70) / 0.30))


def lace(T, foot, x0, x1, p, late, climb, spread, seed=3):
    """Surf at a cliff's foot, small with distance. foot: hand-laid (column, row) points of the waterline from x0 to x1; climb: rows the white reaches up the rock at its highest; spread: rows of green and broken
    white water in front of it."""
    up = surge(p, late)
    off = surge(p, late + 4)                                        # the wash slides out after it
    for x in range(max(0, x0), min(N - 1, x1) + 1):
        y0 = int(math.floor(lerp(foot, x) + 0.5))
        own = float(vn(x, 0, 3.1, seed))
        end = min(1.0, (x - x0 + 1.5) / 4.0)
        for j in range(int(spread * (1.15 - 0.5 * own) * end) + 1):
            y = y0 + j
            if 0 <= y < N:
                f = j / max(1.0, spread)
                T.dot(x, y, 'me_surf', whole(5.6 - 2.6 * f, 1))
                net = float(vn(x + 2.2 * j, 2.6 * j, 1.7, seed + 4))
                if net > 0.44 + 0.34 * f - 0.22 * off:
                    T.dot(x, y, 'me_foam', whole(7.6 - 3.2 * f, 1))
        tall = climb * up * (1.35 * own - 0.15) * end               # mounds of unlike height, with bare rock between
        for j in range(int(round(tall)) + 1 if tall > 0.2 else 0):
            if 0 <= y0 - j < N:
                T.dot(x, y0 - j, 'me_foam', 8.8 if j < tall - 1 else 6.0)


def skerries(T, rocks, ramp='me_monhegan_rock'):
    """Low broken rocks in the surf: (column, row of the foot, half width, height), each with a lit top at its left."""
    for x, y, half, tall in rocks:
        for j in range(tall):
            for q in range(-half + (j + 1) // 2, half - j // 2 + 1):
                T.dot(x + q, y - j, ramp, 6.0 if j == tall - 1 else 3.6 if q < 0 else 1.6)


# ---- the headlands

def headland(T, H, light=0.0):
    """A sea cliff seen from along the coast, from the panel's right to its nose on the left. H: crest, (column, row) points; nose, (row, column) points of its outer edge; foot, (column, row) points of the waterline;
    ribs, hand-laid [(column on the crest, column at the foot, tone)], each running to the next one; blocks, the rows between its breaks; ramp, rust, turf and trees."""
    crest, foot = np.round(lerp(H['crest'], XX)), np.round(lerp(H['foot'], XX))
    nose = lerp(H['nose'], YY) + H.get('rough', 1.0) * (np.floor(2.4 * _hash(np.floor(YY / 2.6), 0 * YY, H['seed'])) - 1) * (YY > crest + 1)
    on = (YY >= crest) & (YY <= foot) & (XX >= nose)
    v = np.clip((YY - crest) / np.maximum(1, foot - crest), 0, 1)
    which, tone = np.zeros((N, N)), np.zeros((N, N))
    for i, (a, b, s) in enumerate(H['ribs']):
        jag = np.floor(2.2 * _hash(np.floor((YY + 1.3 * i) / H['blocks']), 0 * YY + i, H['seed'] + 1)) - 0.6
        past = XX >= a + (b - a) * v + jag * H.get('rough', 1.0)
        which, tone = np.where(past, i, which), np.where(past, s, tone)
    dip = YY - H.get('dip', 0.30) * XX + 2.7 * which                # the breaks lean, and each rib has its own
    level = np.floor(dip / H['blocks'])
    s = tone + H.get('grain', 1.6) * (_hash(level, which, H['seed'] + 2) - 0.5) - 1.1 * v ** 2
    ledge = (dip % H['blocks'] < 1.0) & (_hash(level, which, H['seed'] + 3) > 0.45) & (tone > 1.6)
    s = np.maximum(s + 1.5 * ledge, 0.8)
    T.put(on, H['ramp'], whole(s + light, 1))
    for i, j in H.get('rust', ()):                                  # whole blocks of one rib stained with rust, from share to share of its height
        T.put(on & (which == i) & (v > j[0]) & (v < j[1]) & (_hash(level, which, H['seed'] + 5) > 0.45), 'me_monhegan_rust', whole(np.minimum(s, 4.4) + light, 1))
    deep = H['turf'][1] + np.floor(2.6 * vn(XX, 0 * XX, 2.2, H['seed'] + 4))
    T.put(on & (YY - crest < deep) & (XX >= nose), H['turf'][0], whole(np.where(YY - crest < 1, H['turf'][2] + 1.2, H['turf'][2] - 0.5 * (YY - crest)) + light, 1))
    for x, tall, half in H['trees']:
        y0 = int(lerp(H['crest'], x)) + 1
        for j in range(tall):
            for side in (-1, 1):
                r = 0 if j < 2 and tall > 3 else int(half * ((j + 1) / tall) ** 0.8 + (0.55 if side > 0 else 0.2))
                for q in range(r + 1):
                    T.dot(x + side * q, y0 - tall + j, H['wood'][0], H['wood'][1] + (1.3 if side < 0 and q == r else 0))


# ---- the painter

# y straw hat, Y its lit top, b its band, h hair, s skin, n skin in shade, r coral shirt, R its lit edge, d its shade, j jeans, k jeans in shade, w shoes, t brush, p paint on the brush
PAINTER = {
    'stroke': ['...YYYY.......', '...yyyyy......', '...bbbbb......', '.YYYyyyyyy....', '...hhhss......', '...hhhss.....tp', '..hhrrr...sst.', '..Rrrrrr..s...', '.RrrrrrRss....', '.Rrrrrdds.....',
               '..rrrdd.......', '..jjjjk.......', '..jjjkk.......', '..jjj.kk......', '..jjj.kk......', '..ww..www.....'],
    'lower': ['...YYYY.......', '...yyyyy......', '...bbbbb......', '.YYYyyyyyy....', '...hhhss......', '...hhhss......', '..hhrrr.......', '..Rrrrrr.....tp', '.Rrrrrr...sst.', '.RrrrrRR.ss...',
               '..rrrddss.....', '..jjjjk.......', '..jjjkk.......', '..jjj.kk......', '..jjj.kk......', '..ww..www.....'],
    'look': ['..YYYY........', '..yyyyy.......', '..bbbbb.......', 'YYYyyyyyy.....', '..hhhss.......', '..hhhss.......', '.hhrrr........', '.Rrrrrd.......', '.RrrrRR.......', '.Rrrdss.......',
               '..rrdss.......', '..jjjkss......', '..jjjkkss.....', '..jjj.kk.t....', '..jjj.kk..tp..', '..ww..www.....'],
    'raise': ['..YYYY........', '..yyyyy.......', '..bbbbb.......', 'YYYyyyyyy...p.', '..hhhss....t..', '..hhhss....t..', '.hhrrr...ss...', '.RrrrrR..s....', '.RrrrrRRs.....', '.Rrrrdds......',
               '..rrrdd.......', '..jjjjk.......', '..jjjkk.......', '..jjj.kk......', '..jjj.kk......', '..ww..www.....'],
    'hold': ['...YYYY....p..', '...yyyyy..t...', '...bbbbb..t...', '.YYyyyyyss....', '..hhhss..s....', 'hhhhhss..s....', '.hhrrr..s.....', '.RrrrrRRs.....', '.Rrrrrdd......', '.Rrrrdd.......',
               '..rrrdd.......', '..jjjjk.......', '..jjjkk.......', '..jjj.kk......', '..jjj.kk......', '..ww..www.....'],
}
PAINTER_INK = dict(Y=('me_monhegan_straw', 8.4), y=('me_monhegan_straw', 6.6), b=('me_berry', 2.4), h=('me_moose', 3.6), s=('me_skin', 7.4), n=('me_skin', 6.0), r=('me_red', 5.6), R=('me_red', 7.2), d=('me_red', 3.6),
                   j=('me_berry', 4.0), k=('me_berry', 2.4), w=('me_white', 8.0), t=('me_moose', 1.6), p=('me_surf', 7.6))


def pose_at(p):
    """The painter's pose: strokes until 7, a look from 8, the hat held through the gust from 15 to 22, another look, and back to the canvas."""
    for last, pose in ((2, 'stroke'), (5, 'lower'), (7, 'stroke'), (13, 'look'), (14, 'raise'), (22, 'hold'), (23, 'raise'), (28, 'look')):
        if p <= last:
            return pose
    return 'stroke'


# the canvas turned a little toward us: e its pale edge, a sky, c dark cliffs, q sea, g grass, l the ledge it stands on
CANVAS = ['...eeee', 'eeeaaae', 'eaaaace', 'eaaacce', 'eqqqcce', 'eqqqqqe', 'egqqqqe', 'eggggge', 'lllllll']
CANVAS_INK = dict(e=('me_monhegan_straw', 9.6), a=('me_morning', 4.5), c=('me_monhegan_rock', 2.6), q=('me_surf', 4.0), g=('me_meadow', 6.6), l=('me_wood', 6.4))


def easel(T, x, foot):
    """A light folding easel on three legs: two splayed in front, one darker behind; the canvas, 7 x 8 px, covers the joint, so nothing crosses."""
    for j in range(7):                                              # the back leg goes off to the right, behind
        T.dot(x + 4 + (j + 1) // 4, foot - 7 + j, 'me_wood', 3.0)
    for j in range(8):
        T.dot(x + 1 - (j + 1) // 3, foot - 7 + j, 'me_wood', 7.4)
        T.dot(x + 5 + (j + 2) // 3, foot - 7 + j, 'me_wood', 5.6)
    T.sprite(CANVAS, x, foot - 7, CANVAS_INK)


# ---- birds

# the raft: (columns and rows from its middle, kind, the way it faces); d a drake, white with a black stern and head, b a brown duck
RAFT = [(-11, 0, 'd', 1), (-7, 3, 'b', 1), (-6, -2, 'd', 1), (-2, 1, 'd', 1), (0, -3, 'b', -1), (1, 4, 'd', 1), (4, 0, 'b', 1), (5, -4, 'd', 1), (8, 3, 'd', -1)]
EIDER = {'d': (('me_gull', 1.4), ('me_gull', 9.4), ('me_gull', 8.6), ('me_gull', 0.4)), 'b': (('me_moose', 1.6), ('me_moose', 3.2), ('me_moose', 3.2), ('me_moose', 1.6))}


def eiders(T, x, y, p):
    """Nine eiders far off: a body of three pixels and a dark head a row higher at its front, lifted a row by each swell as it passes under them."""
    for a, b, kind, way in RAFT:
        up = math.sin(2 * math.pi * (2 * p / BEATS - 0.030 * a - 0.02 * b)) > 0.1
        for (name, step), (c, r) in zip(EIDER[kind], ((-1, 0), (0, 0), (1, 0), (1, -1))):
            T.dot(x + a + way * c, y + b - up + r, name, step)


GULL = {
    'hang': ['Kd........', '.dgg......', '..ggg.....', '..yWWWggd.', '...wWw..dK'],
    'lift': ['...K......', '...dg.....', '...ggg..dK', '..yWWWgg..', '...wWw....'],
}
GULL_INK = dict(W=('me_gull', 9.6), w=('me_gull', 8.0), g=('me_gull', 7.4), d=('me_gull', 6.0), K=('me_gull', 0.8), y=('me_oilskin', 6.2))


# ---- the cliff top

def gust(p, x):
    """The gust, 0 to 1, coming over the grass from the left between poses 12 and 26."""
    u = (p - 12 - 0.06 * np.asarray(x, float)) / 11.0
    return np.where((u > 0) & (u < 1), np.sin(math.pi * np.clip(u, 0, 1)) ** 0.8, 0.0)


def meadow(T, crest, p):
    """Wild grass from a hand-laid crest: combed streaks that lean with the wind, single blades on the skyline, and a paler band while the gust goes over."""
    top = np.round(lerp(crest, XX))
    d = YY - top
    g = gust(p, XX)
    lean = np.round(0.45 * (N - YY)) + 0.0
    streak = vn((XX - lean) * 1.0, YY * 0.22, 1.5, 21)
    broad = vn(XX, YY * 1.6, 9.0, 22)
    s = 4.6 + 2.0 * (streak - 0.5) * 1.5 + 1.8 * (broad - 0.5) - 0.06 * d + 1.2 * (d < 1.5) + 1.1 * g
    T.put(d >= 0, 'me_meadow', whole(s, 1))
    for i in range(22):                                             # blades on the skyline, all leaning downwind
        x = 1 + i * 2.95 + 1.5 * float(_hash(float(i), 1.0, 23))
        tall = 2 + int(2.6 * float(_hash(float(i), 2.0, 23)))
        if 9 < x < 18:                                              # none behind the painter's hand
            continue
        blade(T, x, lerp(crest, x) + 1, tall + 1, p, 5.6 + 2.0 * float(_hash(float(i), 3.0, 23)))


def blade(T, x, y, tall, p, step, name='me_meadow'):
    """One blade of grass: a 1 px stroke that bends to the right, further in the gust."""
    bend = 0.35 + 0.65 * float(gust(p, x))
    for j in range(int(tall)):
        u = j / max(1, tall - 1)
        T.dot(math.floor(x + bend * tall * 0.75 * u ** 1.6 + 0.5), y - j, name, step + 0.9 * u)


def daisy(T, x, y, tall, p, big=True):
    """An ox-eye daisy on a bending stem: white petals notched on one side round a yellow heart."""
    off = int(round(tall * 0.35 * (0.4 + float(gust(p, x)))))
    for j in range(tall):
        T.dot(x + off * j / tall, y - j, 'me_meadow', 2.6)
    x, y = x + off, y - tall
    for a, b, s in (((-1, 0, 8.4), (0, -1, 9.2), (1, -1, 8.8), (1, 0, 8.0), (0, 1, 6.4), (-1, 1, 6.0)) if big else ((-1, 0, 8.0), (0, -1, 8.6), (1, 0, 7.4))):
        T.dot(x + a, y + b, 'me_white', s)
    T.dot(x, y, 'me_oilskin', 7.0)


def bayberry(T, x, foot, half, tall):
    """A low bayberry bush: one rounded heap of small glossy leaves, lit at the upper left."""
    u, v = (XX - x) / half, (foot - YY) / tall
    on = (v >= 0) & (u ** 2 + v ** 2 < 1 + 0.35 * (vn(XX, YY, 1.6, 31) - 0.5))
    leaf = _hash(np.floor((XX + (YY % 4 >= 2)) / 2), np.floor(YY / 2), 32)
    T.put(on, 'me_spruce', whole(4.0 + 3.2 * (v - 0.5) - 1.8 * u + 2.6 * (leaf - 0.5), 1))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.0), (6, 2.5), (13, 5.0)], top=14,
        near=dict(crest=[(40, 10), (43, 8), (50, 7), (57, 5), (63, 4)], nose=[(8, 41), (14, 40), (24, 38.5), (34, 36), (40, 33), (43, 31)], foot=[(30, 43), (40, 44), (52, 46), (63, 49)], rocks=[(33, 46, 2, 2), (47, 50, 4, 4), (59, 51, 2, 2)],
                  ribs=[(36, 28, 4.4), (43, 37, 1.8), (46, 42, 4.6), (50, 46, 2.6), (52, 50, 1.0), (55, 53, 3.8), (59, 57, 1.8), (62, 61, 3.4)], blocks=5.2, seed=3, ramp='me_monhegan_rock',
                  rust=[(0, (0.08, 0.42)), (2, (0.1, 0.5)), (5, (0.12, 0.4))], turf=('me_meadow', 1.2, 5.0), trees=[(62, 7, 3), (52, 4, 1), (55, 6, 2), (59, 8, 2)], wood=('me_spruce', 2.0)),
        mid=dict(crest=[(26, 14), (28, 12), (34, 11), (40, 10), (46, 9)], nose=[(11, 27), (17, 26), (24, 24.5), (28, 22)], foot=[(21, 28), (32, 29), (46, 31)],
                 ribs=[(24, 20, 5.0), (28, 26, 2.4), (31, 29, 4.2), (34, 33, 1.8), (37, 36, 3.6)], blocks=4.2, seed=8, ramp='me_monhegan_mid', rough=0.6, grain=1.2,
                 turf=('me_monhegan_mid', 0.6, 5.4), trees=[(33, 1, 2), (39, 3, 5)], wood=('me_monhegan_mid', 0.6)),
        far=dict(crest=[(15, 15), (17, 13), (22, 12), (30, 12)], nose=[(12, 16), (18, 14.5), (21, 13)], foot=[(12, 20), (30, 21)], ribs=[(13, 11, 5.4), (17, 16, 3.4), (20, 20, 4.8), (23, 23, 3.0)], blocks=3.4, seed=5,
                 ramp='me_monhegan_far', rough=0.3, grain=0.8, turf=('me_monhegan_far', 0.2, 5.6), trees=[], wood=('me_monhegan_far', 1.0)),
        crest=[(0, 48), (14, 47), (26, 49), (38, 53), (50, 57), (63, 59)], painter=(3, 56), easel=(16, 55), raft=(12, 27), gull=(24, 33), bush=(54, 65, 8, 11),
        daisies=[(34, 63, 4, True), (40, 62, 3, False), (28, 62, 3, False), (3, 63, 3, True), (9, 64, 3, False)]),
    False: dict(
        sky=[(0, 2.4), (14, 2.75), (24, 3.5), (27, 5.0)], top=28,
        near=dict(crest=[(48, 17), (51, 15), (57, 13), (63, 12)], nose=[(14, 49), (22, 48), (34, 46), (44, 43), (50, 39)], foot=[(38, 49), (48, 50), (63, 53)], rocks=[(42, 52, 2, 2), (53, 55, 4, 4)],
                  ribs=[(44, 36, 4.4), (51, 44, 1.8), (53, 49, 4.6), (56, 53, 2.6), (58, 56, 1.0), (60, 59, 3.8)], blocks=5.2, seed=3, ramp='me_monhegan_rock',
                  rust=[(0, (0.08, 0.42)), (2, (0.1, 0.5)), (5, (0.12, 0.4))], turf=('me_meadow', 1.2, 5.0), trees=[(63, 7, 3), (56, 4, 2), (59, 7, 2)], wood=('me_spruce', 2.0)),
        mid=dict(crest=[(34, 28), (36, 26), (42, 25), (54, 25)], nose=[(25, 35), (30, 34), (36, 32.5), (40, 30)], foot=[(29, 40), (40, 41), (54, 43)],
                 ribs=[(32, 28, 5.0), (36, 34, 2.4), (39, 37, 4.2), (42, 41, 1.8), (45, 44, 3.6)], blocks=4.2, seed=8, ramp='me_monhegan_mid', rough=0.6, grain=1.2,
                 turf=('me_monhegan_mid', 0.6, 5.4), trees=[], wood=('me_monhegan_mid', 0.6)),
        far=dict(crest=[(23, 29), (25, 27), (30, 26), (38, 26)], nose=[(26, 24), (32, 22.5), (35, 21)], foot=[(20, 34), (38, 35)], ribs=[(21, 19, 5.4), (25, 24, 3.4), (28, 28, 4.8), (31, 31, 3.0)], blocks=3.4, seed=5,
                 ramp='me_monhegan_far', rough=0.3, grain=0.8, turf=('me_monhegan_far', 0.2, 5.6), trees=[], wood=('me_monhegan_far', 1.0)),
        crest=[(0, 51), (14, 50), (26, 52), (38, 55), (50, 59), (63, 61)], painter=(3, 59), easel=(16, 58), raft=(12, 37), gull=(27, 44), bush=(56, 66, 7, 9),
        daisies=[(35, 64, 4, True), (41, 64, 3, False), (29, 65, 3, False), (3, 65, 3, False)]),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], ramp='me_morning')
    if art:
        streaks(T, [(4, 5, 12), (8, 4, 13), (22, 8, 9)], 1.5, ramp='me_morning')
    ocean(T, P['top'], p)
    for key, late, climb, spread in (('far', -6, 0.5, 0), ('mid', -3, 1.6, 1.6), ('near', 0, 4.6, 4.5)):
        H = P[key]
        headland(T, H)
        lace(T, H['foot'], int(H['nose'][-1][1]) - 1, N - 1 if key == 'near' else H['foot'][-1][0], p, late, climb, spread)
        skerries(T, H.get('rocks', ()), H['ramp'])
    eiders(T, *P['raft'], p)
    gx, gy = P['gull']
    u = 2 * math.pi * p / BEATS
    T.sprite(GULL['lift' if p in (17, 18, 19, 20) else 'hang'], gx + int(round(1.4 * math.sin(u))), gy + 3 + int(round(1.5 * math.cos(u))), GULL_INK)
    meadow(T, P['crest'], p)
    bayberry(T, *P['bush'])
    for m in P['daisies']:
        daisy(T, m[0], m[1], m[2], p, m[3])
    easel(T, *P['easel'])
    T.sprite(PAINTER[pose_at(p)], *P['painter'], PAINTER_INK)
    x, y = P['painter']
    for i, (a, tall) in enumerate(((1, 3), (5, 2), (9, 3), (15, 2), (18, 3), (24, 3))):          # grass in front of the feet
        blade(T, x + a, y + 1, tall, p, 5.0 + i % 3)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'headlands')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('me_morning', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
