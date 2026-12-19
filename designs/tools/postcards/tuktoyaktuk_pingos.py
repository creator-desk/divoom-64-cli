"""Pingos: an ice-cored hill alone on flat red tundra by the Arctic Ocean, with white swans going over. Northwest Territories series.

The picture: a clear cold afternoon early in September near Tuktoyaktuk, the low sun on the left. One big pingo stands out of dead-flat tundra: turf gold and russet toward the sun, plum in the long shade on the right, dwarf birch and bearberry running down its hollows, its top split by a crack where dark earth and a little blue ice show. A smaller one lies far off on the shore, in front of a grey strip of sea with a few lines of surf. Shallow ponds hold the sky; a plain boardwalk on short posts comes in from the left to a small platform and runs on to the hill's foot. Cotton grass, sedge and bearberry stand close to us.

Scale: the largest pingo is about 49 m high and 300 m across. Here it is 18 px by 52 px in the art, so its height is drawn at about twice its true share. The walkers are far nearer: 6 px for 1.7 m, 3.5 px to the metre. The swans are nearer still, 14 px for 1.4 m from bill to tail.

The story, one a loop: the swans cross from left to right, each beating its wings in its own time, and are wholly gone for a second or two before they come in again; their dark mirror crosses the near pond; a walker in yellow points and turns to follow them while the other looks through field glasses; a breath of wind bows the cotton grass from left to right; the surf swells and fades.

The face: plain sky for the clock and date, the whole hill under them, and the swans low, in front of the hill and the sea, so that nothing moves at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tuktoyaktuk-pingos'
FRAMES, SPEED = 48, 200
META = {"title": "Pingos", "category": "nature",
        "description": "Ice-cored hills rise alone from the flat red tundra by the Arctic Ocean near Tuktoyaktuk as white tundra swans fly over a boardwalk. #pingo #northwestterritories #pixelart"}
# the series' dark pair, for pale skies: a clock in deep indigo and a date in tundra crimson
TEXT = ('#101C54', '#680C34')

# The series' ramps used here, as the opener set them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear cold autumn day: strong blue (0-1), clear blue (2-3), pale blue (4-5), ice haze (6-7), pale gold over the land (8-10)
    'nt_day': pk.make_ramp(['#4588DA', '#70ACE8', '#9CCBF1', '#C8E3F0', '#F0ECD6', '#FFF2CE']),
    # grey Arctic sea: ink slate (0-1), slate (2-3), grey green (4-5), pale grey (6-7), foam (8-10)
    'nt_arctic_sea': pk.make_ramp(['#1C2C46', '#36506A', '#587888', '#8AA4A8', '#C4D0CC', '#F8F4E6']),
    # peat, turf cut open, mud: ink brown (0-1), peat (2-3), brown (4-5), dun (6-7), pale (8-10)
    'nt_peat': pk.make_ramp(['#1C1834', '#3E2C3A', '#664A40', '#947254', '#C6A47A', '#F2DEB4']),
    # tundra crimson, dwarf birch: plum (0-1), wine (2-3), crimson (4-5), scarlet rose (6-7), pale (8-10)
    'nt_crimson': pk.make_ramp(['#2C1440', '#6A1A46', '#B02840', '#E2503C', '#FC946A', '#FFDCB0']),
    # tundra rust: plum brown (0-1), russet (2-3), rust orange (4-5), amber (6-7), straw (8-10)
    'nt_rust': pk.make_ramp(['#34204A', '#743640', '#B85E34', '#E2923C', '#FAC86C', '#FFEFC0']),
    # bearberry leaf: wine ink (0-1), deep red (2-3), pure red (4-5), red orange (6-7), pale (8-10)
    'nt_bearberry': pk.make_ramp(['#3A0F3C', '#86163C', '#D42A34', '#F86040', '#FFA67C', '#FFE4C8']),
    # sedge and tundra gold: teal brown (0-1), olive (2-3), old gold (4-5), gold (6-7), straw (8-10)
    'nt_sedge': pk.make_ramp(['#24384C', '#565C40', '#968A3C', '#D0B44A', '#F2DA80', '#FFF6CC']),
    # cotton grass silk: violet blue (0-1), lilac (2-4), pearl (5-6), cream (7-8), white (9-10)
    'nt_cotton': pk.make_ramp(['#5C6498', '#949CC6', '#C8CADC', '#EEE6DC', '#FFF8E4', '#FFFFF6']),
    # boardwalk and dock, silvered: violet (0-1), brown grey (2-3), driftwood (4-5), warm silver (6-7), pale (8-10)
    'nt_board': pk.make_ramp(['#2C2648', '#5A4C5E', '#8E7A74', '#BEA68E', '#E6D0AC', '#FFF4D6']),
    # roofs, iron, boots, dark glass: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'nt_iron': pk.make_ramp(['#080A28', '#1C2446', '#3A466A', '#6E7E9A', '#B0BAC8', '#F2EEE0']),
    # Dall sheep, swan, eagle's head: blue violet (0-1), lilac (2-3), pearl (4-5), warm white (6-8), white (9-10)
    'nt_fleece': pk.make_ramp(['#50609A', '#8E9CC8', '#C6CCDE', '#F0E8DC', '#FFF8E6', '#FFFFFA']),
    # goose's head, raven, loon: blue black (0-2), slate (3-5), silver (6-7), white (9-10)
    'nt_goose': pk.make_ramp(['#06081E', '#1A203E', '#464E6C', '#8C92A4', '#D4D4D4', '#FFFCF0']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nt_skin': pk.make_ramp(['#341A30', '#6C3C36', '#A66A48', '#D69A6C', '#F4C69C', '#FFEAD4']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'nt_hair': pk.make_ramp(['#0A0A22', '#241A30', '#4C303A', '#805644', '#B88860', '#EAC496']),
    # grey hair: slate (0-2), grey (3-5), silver (6-8), white (9-10)
    'nt_grey_hair': pk.make_ramp(['#3A405E', '#666E88', '#969EB0', '#C4C8D2', '#E6E8E8', '#FFFEF6']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'nt_blue_cloth': pk.make_ramp(['#121A4C', '#244480', '#4476B4', '#7CA8D8', '#BCD6EC', '#F8F8F0']),
    # yellow cloth and rubber: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nt_yellow_cloth': pk.make_ramp(['#4C2C50', '#9C5E3C', '#E0A034', '#FED04E', '#FFEA98', '#FFFCE0']),
    # a pingo's turf in low sun: plum shade (0-1), wine brown (2-3), russet (4-5), old gold (6-7), straw (8-10)
    'nt_pingos_turf': pk.make_ramp(['#2E1C48', '#5E2E48', '#9C4A38', '#CE8A3C', '#EEC262', '#FFEAAE']),
    # a shallow tundra pond under a blue sky: ink blue (0-1), peat blue (2-3), sky blue (4-6), pale shine (7-10)
    'nt_pingos_pond': pk.make_ramp(['#16285C', '#2C5490', '#4C88C4', '#84B8E2', '#C6E0EC', '#FFF4D6']),
    # ice laid bare in the top: deep blue (0-2), blue (3-5), pale ice (6-10)
    'nt_pingos_ice': pk.make_ramp(['#1C3470', '#3A70AC', '#70B0D4', '#A8DCE8', '#DCF4F2', '#FFFFF4']),
})
FINE = ('nt_day',)          # ramps laid in quarter steps; the others in half steps
YY, XX = np.mgrid[0:N, 0:N].astype(float)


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


# ---- the land

def hill(T, P):
    """The big pingo: its skyline laid by hand, turf folds that run down from unlike heights of the crest, gold toward the sun on the left and long plum shade on the right, and a split top with dark earth and a little blue ice in it."""
    xs, ys = zip(*P['crest'])
    top = np.interp(XX, xs, ys)
    foot = np.interp(XX, *zip(*P['foot']))
    on = (XX >= xs[0]) & (XX <= xs[-1]) & (YY >= np.floor(top + 0.5)) & (YY <= np.floor(foot + 0.5))
    x0, y0 = P['peak']
    down = np.clip((YY - y0) / (P['foot'][1][1] - y0), 0, 1)
    # every fold is a line from the crest to the foot: (column at the top, column at the foot, share of the way down where it starts, step left of it, step right of it)
    turf = np.full((N, N), P['folds'][0][3], float)
    line_ = []
    for a, b, start, left, right in P['folds']:
        at = a + (b - a) * down ** P['bend'] + 3.0 * (vn(0 * XX + a, YY - y0, 4.0, 4) - 0.5) * np.minimum(1, 2 * down)
        line_.append((at, start, left, right))
    for at, start, left, right in line_:
        turf = np.where((XX >= at) & (down >= start), right, turf)
        turf = np.where((np.abs(XX - at + 1.0) < 1.0) & (down >= start), left, turf)
    share = (XX - x0) / (0.35 + 0.65 * down)          # a column that leans out with the slope
    n = vn(share / 2.0, (YY - y0) / 3.4, 1.0, 21)
    T.put(on, 'nt_pingos_turf', whole(turf + 0.5 * (n > 0.72) - 0.5 * (n < 0.24), 2))
    # moss gold near the crest, then dwarf birch and bearberry in ragged patches that lie down the slope
    m = vn(share / 2.2, (YY - y0) / 4.0, 1.0, P['seed']) + 0.40 * (down - 0.66)
    T.put(on & (m > 0.58), 'nt_pingos_turf', whole(np.clip(turf - 1.4, 1.0, 10), 2))
    T.put(on & (m > 0.73), 'nt_crimson', whole(np.clip(turf * 0.55 + 0.6, 1.0, 4.2), 2))
    T.put(on & (m < 0.20) & (XX < x0), 'nt_sedge', whole(turf * 0.86, 2))
    for ramp, x, y, step in P['top']:
        T.dot(x, y, ramp, step)
    return on


def far_hill(T, rows):
    """A far pingo in the haze: hand-laid (row, first column, last column, where its shade begins)."""
    for y, a, b, mid in rows:
        for x in range(a, b + 1):
            T.dot(x, y, 'nt_rust', 4.6 if x < mid else 2.4)


def tundra(T, P):
    """Dead-flat tundra: long level patches of sedge gold, rust and crimson, thin far off and deeper near us."""
    h = P['coast']
    q = np.clip(YY - h, 0, None)
    deep = 7.5 * np.log(q / 2.2 + 1)
    n = vn(XX / (2.2 + 0.34 * q), deep, 2.1, 12)
    m = vn(XX / (1.6 + 0.24 * q), deep * 1.3, 1.7, 13)
    on = YY >= h
    T.put(on, 'nt_rust', whole(np.interp(q, [0, 5, 14, 26], [5.0, 4.0, 3.2, 2.8]) + 0.8 * (m > 0.66), 2))
    T.put(on & (n > 0.56), 'nt_crimson', whole(np.interp(q, [0, 5, 14, 26], [4.6, 4.2, 3.6, 3.0]) + 0.9 * (m > 0.62) - 0.8 * (m < 0.25), 2))
    T.put(on & (n < 0.30), 'nt_sedge', whole(np.interp(q, [0, 5, 14, 26], [5.4, 4.6, 3.6, 3.0]) + 0.8 * (m > 0.6), 2))


def sea(T, P, p):
    """A strip of the Arctic Ocean behind the land, with a few short pale lines of surf along the shore that swell and fade once a loop."""
    h, c = P['horizon'], P['coast']
    T.put((YY >= h) & (YY < c), 'nt_arctic_sea', np.where(YY == h, 3.6, 4.6))
    for k, (y, a, b) in enumerate(P['surf']):
        up = 0.5 + 0.5 * math.sin(2 * math.pi * p / BEATS + 1.9 * k)
        for x in range(a, b + 1):
            if T.names[T.name[y, x]] == 'nt_arctic_sea':
                T.dot(x, y, 'nt_arctic_sea', round(2 * (6.8 + 1.8 * up - 0.8 * (x in (a, b)))) / 2)


def pond(T, rows, P):
    """A shallow pond: hand-laid (row, first column, last column) runs, a dark peat edge along its far side, the blue of the sky turned over in it, and broken level pieces of the hill's own colours under the hill."""
    here = np.zeros((N, N), bool)
    for y, a, b in rows:
        here[y, max(a, 0):min(b, N - 1) + 1] = True
    edge = here & ~np.vstack([np.zeros((1, N), bool), here[:-1]])
    r0, r1 = rows[0][0], rows[-1][0]
    u = (YY - r0) / max(r1 - r0, 1)
    n = vn(XX / 5.0, YY * 1.1, 1.0, 7)
    T.put(here, 'nt_pingos_pond', whole(np.interp(u, [0, 1], P['shine']) + 0.6 * (n > 0.72) - 0.5 * (n < 0.2), 2))
    T.put(edge, 'nt_pingos_pond', 1.6)
    return here


# ---- the boardwalk

def boardwalk(T, P):
    """A plain wooden boardwalk on short posts: straight edges, one width in metres, plank joints that close up far off, a dark edge on its shaded side; and the level platform, whose front edge lies on one row."""
    h = P['horizon']
    for (x0, y0), (x1, y1) in P['walk']:
        for y in range(y1, min(y0, N - 1) + 1):
            mid = x1 + (x0 - x1) * (y - y1) / (y0 - y1)
            half = P['board'] * (y - h)
            a, b = math.floor(mid - half + 0.5), math.floor(mid + half + 0.5)
            b = max(b, a + 1)
            joint = y >= h + 9 and (y - h) % 2 == 0
            for x in range(a, b):
                T.dot(x, y, 'nt_board', (6.2 if joint else 7.6) - 0.8 * (x == b - 1))
            if y > h + 6:
                T.dot(b, y, 'nt_board', 1.2)
                if y > h + 12:
                    T.dot(b + 1, y, 'nt_board', 2.6 if y % 5 == 0 else 1.0)
    a, b, y0, y1, slant = P['deck']
    c0, c1, top = P['level']
    for y in range(top, y1 + 1):
        for x in range(c0, c1 + 1):
            T.dot(x, y, 'nt_board', 7.6 if y == y1 else 5.0 if x % 3 == 2 else 5.8)
    for y in range(y0, y1 + 1):
        s = round(slant * (y1 - y))
        for x in range(a + s, b + 1 + s):
            T.dot(x, y, 'nt_board', 7.6 if y == y1 else 5.0 if (x - s - a) % 3 == 2 else 5.8)
    for x in range(c0, b + 1):
        T.dot(x, y1 + 1, 'nt_board', 2.6)
        T.dot(x, y1 + 2, 'nt_board', 4.2 if x in P['posts'] else 0.6)
        if x in P['posts']:
            T.dot(x, y1 + 3, 'nt_board', 3.4)


WALKERS = {
    # six rows tall, 1.7 m: hood or hair, face, jacket, jacket, legs, legs
    'stand': ['.hh..', '.hs..', 'ccd..', 'ccd..', '.tt..', '.t.t.'],
    'up': ['.hh.a', '.hsc.', 'ccc..', 'ccd..', '.tt..', '.t.t.'],
    'out': ['.hh..', '.hsca', 'ccc..', 'ccd..', '.tt..', '.t.t.'],
    'glass': ['.hh..', '.hsk.', 'cca..', 'ccd..', '.tt..', '.t.t.'],
}


def walkers(T, P, k):
    """Two walkers on the platform. The one in yellow points at the swans, follows them round and lets the arm fall when they have gone; the one in blue looks through field glasses."""
    for (x, foot), who, part in P['people']:
        pose, left = 'stand', False
        for start, name, way in part:
            if k >= start:
                pose, left = name, way
        T.sprite(WALKERS[pose], x - (1 if left else 0), foot, WHO[who], flip=left)


WHO = (
    dict(h=('nt_hair', 0.8), s=('nt_skin', 5.0), a=('nt_skin', 5.6), c=('nt_yellow_cloth', 6.4), d=('nt_yellow_cloth', 4.2), t=('nt_blue_cloth', 1.6)),
    dict(h=('nt_grey_hair', 6.4), s=('nt_skin', 7.6), a=('nt_skin', 7.2), k=('nt_iron', 1.0), c=('nt_blue_cloth', 5.0), d=('nt_blue_cloth', 3.0), t=('nt_iron', 2.0)),
)

# ---- the swans

SWAN = {
    'up': ['..w...........',
           '..WWw.........',
           '...WWWw.......',
           '....WWWw......',
           'wWWWWWWWWWWWHk',
           '.vwWWWWv......'],
    'half': ['.wWw..........',
             '...WWWWw......',
             'wWWWWWWWWWWWHk',
             '.vwWWWWv......'],
    'down': ['wWWWWWWWWWWWHk',
             '.vwWWWWWv.....',
             '...wWWWw......',
             '...vWWw.......',
             '..vWw.........'],
}
BELOW = {'up': 1, 'half': 1, 'down': 4}          # rows below the line of the neck
FLAP = ('up', 'half', 'down', 'half')
LAP, STEP = 144, 3


def swans_at(P, k):
    """Where each swan is in frame k: (column, row of its neck, pose). All keep one pace, 3 px a frame, each beats its wings in its own time, one pose every three frames, and a lap is 144 px, so that the line is wholly gone before it comes in again."""
    out = []
    for i, (x, y, beat_) in enumerate(P['swans']):
        at = (x + STEP * k + 40) % LAP - 40
        if at < -6 or at > N - 5:          # no lone neck or tail at the panel's edge
            continue
        out.append((at, y, FLAP[((k + i) // 3 + beat_) % 4]))
    return out


def swans(T, P, k):
    for x, y, pose in swans_at(P, k):
        T.sprite(SWAN[pose], x, y + BELOW[pose], dict(W=('nt_fleece', 9.0), H=('nt_fleece', 9.0), w=('nt_fleece', 6.0), v=('nt_fleece', 3.0), k=('nt_goose', 0.6)))


def mirrored(T, P, k, water):
    """The swans' dark mirror in the near pond: a long neck and a body turned over, two rows deep whatever the wings do, only on open water."""
    for x, y, _ in swans_at(P, k):
        row = round(P['horizon'] + P['mirror'][0] + P['mirror'][1] * (P['horizon'] - y))
        for dy, a, b in ((0, 2, 12), (-1, 3, 7)):
            for c in range(x + a, x + b + 1):
                if 0 <= c < N and water[row + dy, c]:
                    T.dot(c, row + dy, 'nt_pingos_pond', 2.2)


# ---- the near ground

def mounds(T, clumps, light=0.0):
    """Dwarf birch and bearberry close to us: hand-laid low mounds (ramp, column, foot row, half width, height), each of small leaves, bright at the upper left and dark at the foot."""
    for k, (ramp, x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (y - YY) / b
        n = vn(XX, YY, 1.35, 40 + k)
        own = 0.55 * u - 0.75 * v + 1.0 * (n - 0.5)
        T.put((u * u + v * v + 0.6 * (n - 0.5) < 1) & (YY <= y), ramp, np.select([own < -0.62, own < -0.2, own < 0.25], [5.4, 4.4, 3.2], 1.6) + light)


TUFT = (
    ['.Ww.', 'WWWw', 'Ww.w'],
    ['.WW..', '.WWWw', '..w.w'],
)


def cotton(T, heads, p):
    """Cotton grass: (column, foot row, height, delay): a thin stem with a ragged silk tuft. A breath of wind crosses from the left once a loop, and each head bows a pixel and streams out as it passes."""
    for x, y, tall, late in heads:
        bowed = int(2 <= p - late < 9)
        for j in range(tall):
            T.dot(x + (bowed and j > tall * 0.6), y - j, 'nt_sedge', 5.0 if j > 1 else 3.6)
        T.sprite(TUFT[bowed], x - 1 + bowed, y - tall + 1, dict(W=('nt_cotton', 8.6), w=('nt_cotton', 4.6)))


def sedge(T, blades, p):
    """Sedge: (column, foot row, height, step): separate blades that all lean downwind, a pixel further while the wind passes."""
    for x, y, tall, step in blades:
        for j in range(tall):
            T.dot(x + (j > tall * 0.55) + (j == tall - 1 and 4 <= p - x // 6 < 11), y - j, 'nt_sedge', step + 1.2 * (j > tall * 0.5))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.25), (10, 1.0), (22, 1.75), (30, 3.0), (34, 6.5)], horizon=35, coast=39, surf=((38, 0, 4), (38, 9, 14), (37, 15, 18), (36, 20, 22), (38, 60, 63)),
        shadow=54,
        far=(((34, 5, 8, 8), (35, 3, 9, 7), (36, 2, 10, 7), (37, 1, 11, 8), (38, -1, 13, 8)),),
        crest=((14, 41), (18, 39.7), (21.6, 37.8), (25, 34.9), (28, 32), (31, 29.1), (33.4, 27), (35.4, 25.5), (37.6, 24.6), (40, 24.3), (42.4, 24.4), (44, 25.2), (45, 26.6), (46, 28.2), (47.2, 28.4), (48.4, 27.3), (49.8, 26.6), (51.6, 27), (53.4, 28.4), (55.6, 30.7), (58.4, 33.6), (61, 36.1), (64, 38.3), (68, 40.1)),
        foot=((14, 41), (42, 43), (68, 41)), peak=(43, 24), bend=0.9, seed=43,
        folds=((34, 14, 0.0, 6.0, 5.8), (37, 25, 0.20, 7.0, 5.2), (41, 37, 0.10, 6.4, 5.0), (44, 47, 0.12, 5.4, 4.0), (46, 52, 0.16, 3.8, 2.8), (50, 58, 0.22, 3.6, 2.3), (53, 64, 0.16, 2.8, 1.8)),
        top=(('nt_peat', 44, 25, 2.6), ('nt_peat', 45, 27, 1.4), ('nt_peat', 45, 26, 2.0), ('nt_peat', 46, 29, 1.0), ('nt_pingos_ice', 46, 28, 7.4), ('nt_pingos_ice', 47, 28, 6.0), ('nt_pingos_ice', 47, 29, 5.0), ('nt_pingos_ice', 48, 28, 4.0), ('nt_pingos_ice', 48, 29, 3.4), ('nt_peat', 49, 27, 1.8), ('nt_peat', 49, 28, 1.2), ('nt_peat', 49, 29, 1.0), ('nt_peat', 47, 30, 1.0), ('nt_peat', 48, 30, 1.0), ('nt_peat', 48, 31, 1.6)),
        ponds=(((44, 48, 63), (45, 44, 63), (46, 50, 63)), ((44, 3, 19), (45, 0, 25), (46, 0, 28), (47, 0, 27), (48, 2, 22)),
               ((52, 36, 47), (53, 32, 55), (54, 30, 60), (55, 30, 63), (56, 31, 63), (57, 34, 63), (58, 39, 60), (59, 45, 54))), shine=(4.6, 3.0), mirror=(5, 0.6),
        walk=(((21, 50), (34, 43)),), board=0.11, deck=(9, 23, 50, 53, 0.4), level=(0, 9, 52), posts=(1, 6, 11, 16, 21),
        people=(((17, 52), 0, ((0, 'up', False), (10, 'out', False), (19, 'stand', False), (28, 'up', True), (37, 'up', False))), ((12, 52), 1, ((0, 'glass', False), (16, 'stand', False), (29, 'glass', True), (39, 'glass', False)))),
        swans=((49, 14, 0), (36, 7, 1), (22, 12, 2), (11, 5, 3), (-2, 10, 0)),
        mounds=(('nt_rust', 24, 64, 6, 3), ('nt_crimson', 33, 64, 6, 4), ('nt_rust', 43, 65, 7, 5), ('nt_crimson', 52, 65, 7, 5), ('nt_rust', 62, 64, 5, 5), ('nt_bearberry', 38, 66, 6, 4), ('nt_bearberry', 58, 66, 5, 4), ('nt_crimson', 13, 66, 7, 4), ('nt_crimson', 1, 64, 4, 5), ('nt_rust', 6, 65, 4, 3)),
        sedge=((27, 62, 5, 4.4), (29, 63, 7, 5.0), (44, 62, 6, 4.8), (46, 63, 8, 4.4), (55, 62, 6, 4.4), (63, 61, 7, 4.8), (9, 62, 5, 4.4)),
        cotton=((33, 62, 9, 5), (38, 63, 7, 7), (49, 62, 10, 10), (55, 63, 7, 11), (61, 63, 9, 13)),
    ),
}


def lowered(P, d):
    """The same land for the face, d rows lower, so that the whole hill stands under the date, and a little slimmer and further right, which leaves blue sky for the swans."""
    def across(x):
        return 48.6 + (x - 46.6) * 0.84

    Q = dict(P)
    for key in ('horizon', 'coast'):
        Q[key] = P[key] + d
    for key in ('crest', 'foot'):
        Q[key] = tuple((across(x), y + d) for x, y in P[key])
    Q['peak'] = (across(P['peak'][0]), P['peak'][1] + d)
    Q['folds'] = tuple((across(a), across(b), *rest) for a, b, *rest in P['folds'])
    Q['top'] = tuple((ramp, x + 2, y + d, step) for ramp, x, y, step in P['top'])
    Q['surf'] = tuple((y + d, a, b) for y, a, b in P['surf'])
    for key, by in (('far', (d,)), ('ponds', (d, d, d - 2))):
        Q[key] = tuple(tuple((row[0] + e, *row[1:]) for row in rows) for rows, e in zip(P[key], by))
    Q['walk'] = tuple(tuple((x, y + d) for x, y in w) for w in P['walk'])
    a, b, y0, y1, slant = P['deck']
    Q['deck'], Q['level'] = (a, b, y0 + d, y1 + d, slant), (*P['level'][:2], P['level'][2] + d)
    Q['people'] = tuple(((x, y + d), *rest) for (x, y), *rest in P['people'])
    return Q


PLAN[False] = dict(
    lowered(PLAN[True], 4),
    sky=[(0, 0.25), (4, 1.5), (28, 1.5), (36, 2.5), (38, 5.0)],
    swans=((47, 40, 0), (31, 34, 1), (15, 39, 0), (0, 33, 1)), mirror=(17, 0.6),
)


def scene(art, k=0):
    """Frame k as a picture."""
    P, p = PLAN[art], beat(k)
    T = Tones()
    sky(T, P['sky'])
    sea(T, P, p)
    tundra(T, P)
    for f in P['far']:
        far_hill(T, f)
    big = hill(T, P)
    x0 = P['shadow']          # the hill's long shade on the flat land behind it
    T.step = np.where((YY >= P['coast']) & (YY < P['coast'] + 5) & (XX > x0 + 2.2 * (YY - P['coast'])) & ~big, np.maximum(T.step - 1.5, 0.8), T.step)
    for rows in P['ponds']:
        water = pond(T, rows, P)
    mirrored(T, P, k, water)
    boardwalk(T, P)
    walkers(T, P, k)
    mounds(T, P['mounds'])
    sedge(T, P['sedge'], p)
    cotton(T, P['cotton'], p)
    swans(T, P, k)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'pingos')


if __name__ == '__main__':
    skies = {'day': [(y, pk.shade('nt_day', s)) for y, s in ((4, 1.5), (24, 1.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
