"""iqaluit-hillside: bright plain houses stepping up a bare rocky hill in Iqaluit above the tidal flat, in low evening sun, for the Nunavut series on a 64x64 LED panel.

The picture. The tide is out in August, the sun low and far out on the left. Nine small boxy houses in red, yellow, blue, green and white climb a bare hill of rounded grey-brown rock, each level on short legs, with a low plain roof, a bright side toward the sun
and a shaded one, and a long shadow over the rock; the far ones are smaller. Below them lies the wet mud with thin shining channels and three small open boats left leaning by the tide, and to the left the bay. Nearest us a gravel road runs along the shore, where three
children ride their bicycles, and at its edge a raven sits on a plain wooden power pole whose wires all leave to the left. The houses and boats are invented, and there is no tree, sign or church.

True scale. The eye is about 4 m above the flat. A pixel is about 12 cm where the children ride, so a child on a bicycle (1.4 m) is 12 px high; at the pole about 10 cm, so a raven (0.65 m) is 7 px; at the boats 20 to 25 cm (a boat of 3.5 to 4 m is 14 to 18 px); at the nearest houses
about 40 cm, so a house 4 m high with its legs and roof is 9 to 11 px, and the farthest ones 6.

The story, once a loop (48 frames at 200 ms). The children ride to the left along the road and off the panel; the raven bows and calls twice as they pass, then opens its wings for a moment over the empty road and settles. Then the children come in again from the right
and reach the places where the loop began; one enters only when all three have gone. The low sun's light walks down the channels once, and a thin curl of steam leaves one roof.

The face. The hill is lower and climbs steeply only to the right of the clock, which has plain sky. Nothing at x 10-54 above row 28 changes.

Helpers others may want: hump (a whaleback of bare rock from its crest), house (two kinds of plain northern house), cast (its long shadow), BOATS and boat (leaning on mud), BIKE, RIDER and LEGS (a child of 12 px), RAVEN, channel, curl. Ramps: nu_town_rock, nu_town_mud."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'iqaluit-hillside'
FRAMES, SPEED = 48, 200
META = {"title": "Iqaluit", "category": "creative",
        "description": "Bright boxy houses step up a bare rocky hill in Iqaluit above the tidal flat in low evening sun, small boats lying on the mud, children riding by on bicycles and a raven on a pole. #iqaluit #nunavut #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sound blue and a date in tundra wine
TEXT = ('#0A2856', '#5E1A20')

# The series' ramps used here, from the opener (narwhal_sound.py), then this picture's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # low-sun day: clear cool blue (0-2), pale blue (3-4), pearl (5-6), apricot cream (7-8), pale gold over the horizon (9-10)
    'nu_day': pk.make_ramp(['#4E8CD2', '#7EB2E6', '#B4D6F0', '#EBE6E4', '#FFE0B4', '#FFF0C6']),
    # white cloud in low sun: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'nu_cloud': pk.make_ramp(['#7896CE', '#A6B4DE', '#D4CCE0', '#F6DED2', '#FFF2DC', '#FFFFF8']),
    # a whale's breath, spray, waterfall mist: blue (0-2), silver blue (3-5), pearl (6-7), warm white (8-10)
    'nu_mist': pk.make_ramp(['#3E6AA8', '#6E98C8', '#A4C2E0', '#D4DCE8', '#FBEBD2', '#FFFCF0']),
    # ice-blue sound in low sun: deep blue (0-1), blue (2-3), ice blue (4-5), pale lilac (6), apricot (7-8), gold shine (9-10)
    'nu_sound': pk.make_ramp(['#0D2C62', '#1B5592', '#4A92C4', '#A9C6DC', '#F8CFA0', '#FFE9A8']),
    # dark headland rock and granite: ink blue (0-1), slate violet (2-3), plum grey (4-5), rose brown (6-7), amber edge (8-10)
    'nu_granite': pk.make_ramp(['#141B42', '#30345E', '#585478', '#8E7680', '#CCA084', '#FFDCA6']),
    # gravel beach and pitch: violet grey (0-2), mauve (3-4), stone (5-6), sand (7-8), cream (9-10)
    'nu_gravel': pk.make_ramp(['#33365F', '#5E5A7E', '#8E8292', '#BCA69C', '#E6CDA8', '#FFF0CE']),
    # green tundra, moss, sedge: blue teal (0-1), moss (2-4), sage green (5-6), gold green (7-8), pale (9-10)
    'nu_tundra': pk.make_ramp(['#123E56', '#2A6450', '#5A8C48', '#9AB250', '#DCD27A', '#FFF4BE']),
    # red house paint: plum (0-1), deep red (2-3), red (4-5), warm red (6-7), coral edge (8-10)
    'nu_house_red': pk.make_ramp(['#3A1242', '#7E1C40', '#C42E38', '#EC5840', '#FF9A70', '#FFE0BC']),
    # yellow house paint: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nu_house_yellow': pk.make_ramp(['#54304E', '#A0623E', '#DC9C34', '#FBCB48', '#FFE78C', '#FFFAD8']),
    # blue house paint: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'nu_house_blue': pk.make_ramp(['#12205C', '#20469A', '#3A78CC', '#70AAE4', '#B4D8F2', '#FFF4DC']),
    # green house paint: ink green (0-1), deep green (2-3), green (4-5), fresh green (6-7), pale (8-10)
    'nu_house_green': pk.make_ramp(['#0E2E50', '#14605C', '#2C9268', '#72BE7C', '#C0E09A', '#FFF8C8']),
    # white trim, doors, hulls: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nu_white': pk.make_ramp(['#4E6CB0', '#8CA2D4', '#C6CEE6', '#F2E6DC', '#FFF4DA', '#FFFFF8']),
    # roofs, steel, legs, tyres: ink (0-2), blue slate (3-4), slate (5-6), sheen (7-8), pale (9-10)
    'nu_steel': pk.make_ramp(['#0A1030', '#1E2A54', '#3E4E7C', '#7486AC', '#B4C0D4', '#F4ECDC']),
    # weathered wood, racks, planks, crates: plum (0-1), brown violet (2-3), driftwood (4-5), honey grey (6-7), cream (8-10)
    'nu_wood': pk.make_ramp(['#2A1C48', '#5C4058', '#927062', '#C8A07A', '#F0D0A0', '#FFF2D4']),
    # black-and-white seabirds, and a raven (0-4 only): ink (0-1), blue black (2-3), slate (4-5), silver (6-7), white (8-10)
    'nu_bird': pk.make_ramp(['#080C26', '#182044', '#3C4870', '#8A98BC', '#DCE0EA', '#FFFDF4']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nu_skin': pk.make_ramp(['#3A1A32', '#703C38', '#A86A46', '#D89A68', '#F6C69A', '#FFEAD4']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), grey silver (7-10)
    'nu_hair': pk.make_ramp(['#0C0A22', '#241A34', '#4A3040', '#76584E', '#AEA2A4', '#E8E2DE']),
    # jackets, life jackets, forklifts in orange: wine (0-1), red orange (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'nu_orange': pk.make_ramp(['#4A1840', '#A4343A', '#EE622E', '#FF9844', '#FFC888', '#FFF0D6']),
    # jackets in teal: navy (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'nu_teal': pk.make_ramp(['#10305C', '#146E84', '#28A2A0', '#66D0C0', '#B6EEDA', '#F6FEEE']),
    # jackets in plum and lilac: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'nu_plum': pk.make_ramp(['#24165A', '#522E86', '#8854B4', '#BA90D6', '#E4C8EC', '#FFF4F8']),
    # jeans, blue cloth: navy (0-1), denim (2-3), blue (4-5), light denim (6-7), pale (8-10)
    'nu_denim': pk.make_ramp(['#111E54', '#244684', '#4272B2', '#7AA4D6', '#B8D4EE', '#F6F6F0']),
    # bare hill rock of the town, grey with a little brown: indigo slate (0-1), slate grey (2-3), warm grey (4-5), stone (6-7), buff (8-9), cream (10)
    'nu_town_rock': pk.make_ramp(['#28284E', '#474764', '#74707C', '#A39888', '#D8C4A0', '#FFEAC4']),
    # wet tidal mud, browner than nu_mud: ink violet (0-1), dark brown (2-3), brown (4-5), wet tan (6-7), peach shine (8-10)
    'nu_town_mud': pk.make_ramp(['#28264A', '#4C3E52', '#775C5E', '#A48878', '#D8B89C', '#FFE2B8']),
})
FINE = ('nu_day',)          # ramps laid in quarter steps; the others in half steps


# ---- the opener's helpers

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


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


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


def sky(T, stops, glow=None, ramp='nu_day'):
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


# ---- the hill

def hump(T, crest, foot, base=5.0, seed=3, fall=0.22, sides=1.5):
    """One rounded whaleback of bare rock by its crest line, (column, row) points, filled down to the row `foot`: warm on the shoulder that climbs away from the low sun on the left, violet where it falls away from it, a lit rim, and darker with depth, in broad flat tones."""
    xs = [q[0] for q in crest]
    at = np.clip(XX, xs[0], xs[-1])
    top = curve(crest, at)
    on = (YY >= np.floor(top + 0.5)) & (YY <= foot) & (XX >= xs[0]) & (XX <= xs[-1])
    slope = (curve(crest, np.clip(XX + 2, xs[0], xs[-1])) - curve(crest, np.clip(XX - 2, xs[0], xs[-1]))) / 4          # under 0: it climbs to the right and faces the sun
    deep = YY - top
    grain = vn(XX - 0.9 * YY, YY * 1.5 + 0.25 * XX, 5.0, seed)
    s = base - sides * np.clip(slope / 0.5, -1.2, 1.3) - fall * np.clip(deep, 0, 11) + 1.2 * (deep < 1) + 0.9 * (grain > 0.66) - 0.9 * (grain < 0.30)
    T.put(on, 'nu_town_rock', whole(np.clip(s, 0.8, 8.6), 1))


def mats(T, tufts):
    """Low mats of moss and dwarf willow in the hollows, no tree: (first column, last column, row, ramp, step), each a ragged level scrap with a lit top."""
    for x0, x1, y, ramp, step in tufts:
        for x in range(x0, x1 + 1):
            up = 1 + (float(_hash(float(x // 2), float(y), 2)) > 0.45) * (x0 < x < x1)
            for j in range(up):
                if 0 <= x < N and T.names[T.name[y - j, x]] == 'nu_town_rock':
                    T.dot(x, y - j, ramp, step + 1.2 * (j == up - 1))


def crack(T, pts, step=1.6, ramp='nu_town_rock'):
    """A short dark joint in the rock along (column, row) points, ending free."""
    for x, y in along(pts, 8):
        x, y = math.floor(x + 0.5), math.floor(y + 0.5)
        if 0 <= x < N and 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, step)


# ---- the houses. Each stands level on short legs; the low sun is on the left, so every left face is bright and every right one in shade

def cast(T, x0, y, long=8, much=1.7):
    """The long shadow a house throws over the rock to the right from its last column x0 - 1 and the row of its feet y, falling away a little and thinning to a point."""
    for j in range(-2, 3):
        for x in range(x0 + max(0, j), x0 + long - 3 * abs(j - 1) + 2):
            if 0 <= x < N and 0 <= y + j < N and T.names[T.name[y + j, x]] in ('nu_town_rock', 'nu_tundra'):
                T.step[y + j, x] = max(1.0, T.step[y + j, x] - much)


def house(T, x, foot, sun, shade, tall, paint, kind='side', rise=2, legs=1, panes=(), door=None, roof=('nu_steel', 5.0), lit=6.4, dim=3.0, vent=None):
    """One plain northern house: x its left column, foot the last row of its legs, sun and shade the widths of its bright left face and its shaded right one, tall the rows of wall.
    kind 'side': the long wall faces the sun and a low roof slopes back above it; 'gable': the gable end faces the sun and the long wall is in shade under the roof.
    panes: (column, row, width, height) from the house's upper left corner; door: (column, width, rows)."""
    base = foot - legs
    top = base - tall + 1
    wide = sun + shade
    for yy in range(base + 1, foot + 1):                                   # the dark gap under the floor and its legs
        for c in range(x, x + wide):
            if 0 <= c < N:
                T.dot(c, yy, 'nu_steel', 5.6 if (c - x) % 4 == 0 or c == x + wide - 1 else 1.2)
    for c in range(x, x + sun):
        for yy in range(top, base + 1):
            T.dot(c, yy, paint, lit - 0.8 * (yy == base) + 0.6 * (c == x))
    for c in range(x + sun, x + wide):
        for yy in range(top, base + 1):
            T.dot(c, yy, paint, dim - 0.6 * (yy == top))
    name, s = roof
    if kind == 'side':
        for j in range(1, rise + 1):                                        # the roof plane leans back: each row starts further right
            for c in range(x - 1 + j, x + sun + min(shade, (shade + 1) // 2 + rise - j)):
                T.dot(c, top - j, name, s + (1.6 if j == rise else 0.4))
        for j in range(1, rise + 1):                                        # the top of the shaded gable
            half = (shade + 1) / 2 * (1 - (j - 0.5) / rise) if rise > 1 else 0
            for c in range(x + sun, x + wide):
                if abs(c + 0.5 - (x + sun + shade / 2)) < half:
                    T.dot(c, top - j, paint, dim)
        for c in range(x - 1, x + sun):
            T.dot(c, top - 1, name, s - 1.6)
    else:
        for j in range(1, rise + 2):                                        # the gable's rows, then the ridge: the edge of the roof in the sun, the wall under it, the roof going back over the shaded wall
            a = min(int(math.floor(sun / 2 * j / (rise + 0.5) + 0.35)), (sun - 1) // 2) if j <= rise else (sun + 1) // 2
            z = sun - a if j <= rise else a
            for c in range(x + a, x + z):
                T.dot(c, top - j, paint, lit)
            T.dot(x + a - 1, top - j, name, s + 3.2)
            for c in range(x + z, x + wide + 1):
                T.dot(c, top - j, name, s + (0.8 if j == rise + 1 else -0.8 if j > 1 else -1.6))
    for a, b, w, h in panes:
        for c in range(w):
            for r in range(h):
                T.dot(x + a + c, top + b + r, 'nu_steel', (2.2 if a < sun else 0.8) + (2.6 if (c == 0 and r == 0 and a < sun and w * h > 2) else 0))
    if vent is not None:                                                    # a short steel flue through the roof
        for r in range(2):
            T.dot(x + vent, top - rise - 1 - r - (kind == 'gable'), 'nu_steel', 3.0 + 4.0 * r)
    if door:
        a, w, h = door
        for c in range(w):
            for r in range(h):
                T.dot(x + a + c, base - r, 'nu_white', 7.6 if a < sun else 3.0)


# ---- the boats on the mud, drawn by hand, each with its own lean: W rail in the sun, w rail, H sunny side, h shaded side, b bottom, i the dark inside, t a thwart, m motor

BOATS = {
    # lying over toward us, so that we look into it, its bow up on the left
    'open': ['WW................',
             'HWWW............m.',
             'HHiiWWWW.......Wm.',
             '.HHitiiiWWWWWWWim.',
             '..HHHHiiitiiitiH..',
             '....HHHHHHHHHHhh..',
             '......hhhhhhhhh...'],
    # lying over away from us, bow up on the right: its whole side and bottom show
    'side': ['.............WW',
             '.........WWWWHH',
             'm...WWWWWHHHHh.',
             'mWWWHHHHHHHHh..',
             '.HHHHHHHHHHb...',
             '..bbbbbbbb.....'],
    # its bow turned toward us and to the left, its stern down on the right
    'bow': ['.......WWWW.',
            '....WWWiiiWm',
            'WWWWiiiiiiWm',
            'HHHWWWtttWh.',
            '.HHHHHWWWhh.',
            '..HHHHHHhhh.',
            '....bbbbh...'],
    # a small one far off, bow up on the left
    'row': ['WW........',
            'HHWWWWW...',
            '.HHHHHHWWW',
            '..bbbHHHh.',
            '.....bbb..'],
}


def boat(T, kind, x, foot, paint, flip=False, rail=8.4):
    rows = BOATS[kind]
    w = len(rows[0])
    for j, (a, b, s) in enumerate(((1, w - 2, 1.2), (4, w + 4, 2.0))):           # it lies in a little wet, and its shadow goes to the right
        for c in range(a, b):
            if 0 <= x + c < N and foot + j < N:
                T.dot(x + c, foot + j, 'nu_town_mud', s)
    T.sprite(rows, x, foot, dict(W=('nu_white', rail), w=('nu_white', 5.0), H=(paint, 5.6), h=(paint, 3.2), b=(paint, 4.2), m=('nu_steel', 1.8), **({'i': ('nu_steel', 2.4), 't': ('nu_wood', 5.6)} if kind == 'bow' else {'i': (paint, 0.6), 't': (paint, 2.6)})), flip=flip)


# ---- children on bicycles, riding to the left into the sun (drawn going right, then turned). k tyres, b frame, p bar and seat, M helmet in the sun, n its shade, h hair, s skin, c jacket, d its shade, t trousers, u shoe

BIKE = ['...p....p...',
        '.kk.b.bb.kk.',
        'k..k.bb.k..k',
        'k..k.b..k..k',
        '.kk......kk.']
RIDER = ['....MMM.....',
         '...nMMMM....',
         '...nhss.....',
         '....hss.....',
         '...dccc.....',
         '..ddcccc....',
         '..dddcc.cs..']
# the near leg, its foot down, forward, up and back
LEGS = [['...ttt......', '.....t......', '.....t......', '.....uu.....'],
        ['...tttt.....', '......t.....', '......uu....', '............'],
        ['...tttt.....', '.....uu.....', '............', '............'],
        ['...ttt......', '....t.......', '....uu......', '............']]


def kid(T, x, foot, look, turn=0):
    for a, b, j, m in ((1, 4, 1, 1.4), (7, 15, 1, 1.4), (10, 19, 2, 1.0)):          # the long shadow falls to the right
        for c in range(x + a, x + b):
            if 0 <= c < N and foot + j < N and T.names[T.name[foot + j, c]] == 'nu_gravel':
                T.step[foot + j, c] = max(1, T.step[foot + j, c] - m)
    ink = dict(KIDS[look], k=('nu_steel', 0.6), p=('nu_steel', 2.4))
    far = dict(t=(ink['t'][0], ink['t'][1] - 1.0), u=('nu_steel', 1.2))
    T.sprite(LEGS[(turn + 2) % 4], x, foot - 1, far, flip=True)
    T.sprite(BIKE, x, foot, ink, flip=True)
    T.sprite(LEGS[turn % 4], x, foot - 1, ink, flip=True)
    T.sprite(RIDER, x, foot - 4, ink, flip=True)


KIDS = [dict(M=('nu_house_yellow', 7.0), n=('nu_house_yellow', 4.4), h=('nu_hair', 0.6), s=('nu_skin', 6.0), c=('nu_teal', 5.4), d=('nu_teal', 3.4), t=('nu_denim', 3.4), u=('nu_white', 6.4), b=('nu_orange', 5.4)),
        dict(M=('nu_white', 8.0), n=('nu_white', 4.6), h=('nu_hair', 0.4), s=('nu_skin', 5.2), c=('nu_house_red', 5.2), d=('nu_house_red', 3.2), t=('nu_steel', 2.6), u=('nu_house_yellow', 5.6), b=('nu_teal', 5.6)),
        dict(M=('nu_denim', 6.4), n=('nu_denim', 4.2), h=('nu_hair', 1.4), s=('nu_skin', 6.6), c=('nu_plum', 6.2), d=('nu_plum', 4.2), t=('nu_denim', 3.0), u=('nu_orange', 5.0), b=('nu_house_yellow', 6.0))]


# ---- the raven, 7 px, facing right. k black, r the sheen on its back toward the sun, b bill, l legs

RAVEN = {
    'sit': ['.....kk..', '....kkkbb', '....kkk..', '...rkkkk.', '..rkkkk..', '.rkkk....', '.k.l.l...'],
    'bow': ['.........', '.....kk..', '....kkkbb', '..rkkkkk.', '..rkkkk..', '.rkkk....', '.k.l.l...'],
    'call': ['.......b.', '....kkkb.', '....kkkkb', '...rkkkk.', '..rkkkk..', '.rkkk....', '.k.l.l...'],
    'lift': ['r....kk..', 'rkk.kkkbb', '.rkkkkk..', '..rkkkkk.', '..rkkkk..', '.rkkk....', '.k.l.l...'],
    'wings': ['.rk......', '.rkk.....', '.rkkk.kk.', '..rkkkkbb', '..rkkkk..', '...rkkkk.', '..rkkkk..', '.rkkk....', '.k.l.l...'],
}


def raven(T, x, foot, pose):
    T.sprite(RAVEN[pose], x, foot, dict(k=('nu_bird', 0.6), r=('nu_bird', 4.2), b=('nu_bird', 1.6), l=('nu_bird', 1.0)))


def pole(T, x, top, wires):
    """The near power pole, 3 px wide, its foot below the panel; two wires, each from a small dark insulator, leave on its left side only."""
    for y in range(top, N):
        for i, s in enumerate((7.0, 4.8, 2.6)):
            T.dot(x + i, y, 'nu_wood', s - 0.9 * (float(_hash(float(i), float(y // 3), 4)) > 0.7))
    for down, drop in wires:
        T.dot(x - 1, top + down, 'nu_steel', 1.6)
        line(T, 0, top + down + drop, x - 2, top + down, 'nu_steel', 4.4)


# ---- the flat

def flat(T, on, top, seed=6):
    """Wet tidal mud from the row `top`: level bands, silver far off and browner toward us, with broken damp patches."""
    q = YY - top
    s = np.interp(q + 1.2 * (vn(XX / 7.0, YY, 1.0, seed + 4) - 0.5), [0, 3, 9, 20], [6.0, 5.2, 4.4, 3.8]) + 1.0 * (vn(XX / 8.0, YY / 1.6, 1.0, seed) > 0.74) - 0.8 * (vn(XX / 7.0, YY / 1.7, 1.0, seed + 2) > 0.76)
    T.put(on & (YY >= top), 'nu_town_mud', whole(s, 1))


def channel(T, runs, k):
    """Thin shining channels, laid by hand as (row, first column, last column) runs of wet, far to near, each touching the next or standing alone as a pool; a dark edge on the far side. Once a loop the low sun's light walks down them."""
    wet = {}
    for y, a, b in runs:
        for x in range(max(a, 0), min(b, N - 1) + 1):
            if T.names[T.name[y, x]] == 'nu_town_mud':
                wet[x, y] = min(x - a, b - x) == 0
    far, near = runs[0][0], runs[-1][0]
    for x, y in wet:
        if (x, y - 1) not in wet and T.names[T.name[y - 1, x]] == 'nu_town_mud':
            T.dot(x, y - 1, 'nu_town_mud', 2.4)
    for (x, y), end in wet.items():
        u = (y - far) / (near - far)
        t = (k / FRAMES + 0.16 - 0.5 * u - 0.10 * float(_hash(float(x // 3), float(y), 3))) % 1.0
        shine = math.sin(math.pi * t / 0.36) ** 2 if t < 0.36 else 0.0
        T.dot(x, y, 'nu_day', 3.6 - 1.0 * end + 5.4 * shine * (0.55 if end else 1.0))


# ---- steam from one roof vent

def curl(T, x, y, k, tall=8):
    """A thin curl of steam from (x, y), leaning with a light breeze to the right and swaying once in half a loop; it wears thin toward its top."""
    for i in range(tall):
        u = i / tall
        c = x + 0.45 * i + 0.9 * u * math.sin(2 * math.pi * (beat(k) / 16 - u * 0.9))
        for j in range(1 if i < 2 or i > tall - 2 else 2):
            T.dot(math.floor(c + 0.5) + j, y - i, 'nu_mist', 8.4 - 3.2 * u - 0.8 * j)


# ---- the picture

LAP = 120                             # each child goes on 5 px every second frame, 24 steps a loop, and comes in again on the right only when all three have gone
# the raven, by frame: it bows and calls twice as the children pass, opens its wings for a moment and settles
STORY = ((0, 'sit'), (6, 'bow'), (9, 'call'), (14, 'bow'), (17, 'call'), (21, 'bow'), (24, 'sit'), (27, 'lift'), (30, 'wings'), (34, 'lift'), (37, 'sit'))

PLAN = {
    True: dict(
        sky=[(0, 0.25), (6, 1.75), (12, 4.0), (18, 6.5), (24, 8.5)], glow=(-4, 20, 22, 1.2, 0.5),
        sea=26, mud=33,
        far=[(-1, 22.6), (3, 23.2), (8, 22.4), (12, 23.8), (17, 24.6), (24, 25)],
        humps=[([(20, 34), (25, 24), (31, 17.4), (38, 15.4), (44, 12.8), (50, 10.8), (57, 9.4), (66, 9.6)], 40, 5.0, 3),
               ([(15, 35), (20, 27), (26, 24.4), (34, 24.4), (42, 24.8), (50, 22), (57, 20.6), (66, 21.4)], 40, 4.6, 7),
               ([(9, 38), (13, 34.6), (20, 32.6), (29, 33), (37, 34.4), (46, 32.8), (55, 32.4), (66, 33.4)], 38, 4.4, 11),
               ([(22, 40.4), (26, 37.4), (33, 36), (40, 37), (46, 40.4)], 40, 5.2, 13), ([(8, 40.4), (11, 37), (16, 35.2), (22, 36.4), (27, 40.4)], 40, 5.2, 5), ([(41, 40.4), (46, 37), (54, 35.2), (62, 36), (70, 40)], 40, 5.2, 17)],
        cracks=[((50, 13), (52, 15), (52, 17)), ((46, 28), (48, 30), (48, 32)), ((14, 35), (18, 36.6), (20, 39))],
        mats=[(47, 51, 22, 'nu_tundra', 2.0), (45, 50, 33, 'nu_tundra', 2.2), (28, 31, 35, 'nu_tundra', 1.8)],
        cloud=[(20, 8, 2.6), (14, 7.4, 2.8), (26, 8.2, 2.0)],
        houses=[(0, dict(x=32, foot=16, sun=5, shade=2, tall=3, paint='nu_house_blue', panes=((1, 1, 1, 1),), vent=5)),
                (0, dict(x=43, foot=13, sun=4, shade=3, tall=3, paint='nu_house_yellow', kind='gable', rise=1, panes=((1, 1, 2, 1),))),
                (0, dict(x=54, foot=9, sun=6, shade=3, tall=4, paint='nu_house_red', panes=((1, 1, 2, 1),))),
                (1, dict(x=23, foot=25, sun=5, shade=4, tall=5, paint='nu_house_yellow', kind='gable', panes=((1, 1, 2, 2),))),
                (1, dict(x=36, foot=24, sun=8, shade=3, tall=5, paint='nu_white', roof=('nu_wood', 3.8), panes=((1, 1, 2, 2),), door=(5, 2, 3))),
                (1, dict(x=52, foot=21, sun=5, shade=5, tall=5, paint='nu_house_green', kind='gable', panes=((1, 1, 2, 2),))),
                (2, dict(x=15, foot=34, sun=9, shade=4, tall=5, paint='nu_house_red', panes=((1, 1, 3, 2),), door=(6, 2, 4))),
                (2, dict(x=33, foot=35, sun=6, shade=6, tall=6, paint='nu_house_blue', kind='gable', panes=((1, 1, 2, 2),))),
                (2, dict(x=51, foot=34, sun=9, shade=4, tall=5, paint='nu_house_yellow', panes=((5, 1, 3, 2),), door=(1, 2, 4)))],
        boats=[('side', 13, 45, 'nu_teal', False), ('bow', 51, 46, 'nu_orange', False), ('open', 31, 48, 'nu_white', False)],
        channels=[((34, 5, 8), (35, 7, 9), (36, 6, 8), (37, 2, 7), (38, 0, 4), (41, 9, 11), (43, 8, 10), (45, 9, 12), (46, 11, 15), (47, 13, 27), (48, 22, 30), (49, 24, 29), (50, 13, 26), (51, 6, 18), (52, 0, 11), (53, 0, 7)), ((41, 43, 48), (42, 46, 49), (44, 47, 49), (47, 49, 55), (48, 53, 63), (51, 44, 54), (53, 52, 60))],
        road=60, kids=((14, 0), (33, 1), (49, 0)), steam=(37, 8), pole=(6, 17)),
    False: dict(
        sky=[(0, 0.5), (5, 1.0), (14, 1.75), (22, 3.0), (27, 4.25), (35, 7.0)], glow=(-4, 27, 18, 0.4, 0.6),
        sea=36, mud=42,
        far=[(-1, 32.6), (4, 33.2), (9, 32.4), (13, 33.8), (17, 34.6), (24, 35)],
        humps=[([(20, 43), (25, 35), (31, 32.4), (38, 31), (44, 28.8), (50, 23), (55, 17.6), (59, 15.4), (66, 15.4)], 45, 5.0, 3),
               ([(14, 43), (19, 37.4), (26, 35.6), (34, 36), (42, 36), (50, 31.4), (57, 29), (66, 29.4)], 45, 4.6, 7),
               ([(9, 45), (13, 42.2), (20, 41), (29, 41.4), (37, 41.8), (46, 41), (55, 40.4), (66, 41)], 44, 4.4, 11),
               ([(22, 46.4), (26, 44.4), (33, 43.4), (40, 44.2), (46, 46.4)], 46, 5.2, 13), ([(8, 46.4), (11, 44.2), (16, 43.2), (22, 44), (27, 46.4)], 46, 5.2, 5), ([(41, 46.4), (46, 44.2), (54, 42.6), (62, 43.4), (70, 46)], 46, 5.2, 17)],
        cracks=[((58, 19), (59, 21), (57, 24)), ((14, 42), (18, 43), (20, 45))], mats=[(43, 48, 40, 'nu_tundra', 2.2), (27, 30, 42, 'nu_tundra', 1.8)],
        houses=[(0, dict(x=32, foot=31, sun=5, shade=2, tall=3, paint='nu_house_blue', panes=((1, 1, 1, 1),))),
                (0, dict(x=46, foot=28, sun=4, shade=3, tall=3, paint='nu_house_yellow', kind='gable', rise=1, panes=((1, 1, 2, 1),))),
                (0, dict(x=55, foot=16, sun=6, shade=3, tall=4, paint='nu_house_red', panes=((1, 1, 2, 1),), vent=6)),
                (1, dict(x=19, foot=36, sun=5, shade=4, tall=5, paint='nu_house_yellow', kind='gable', panes=((1, 1, 2, 2),))),
                (1, dict(x=41, foot=36, sun=7, shade=3, tall=4, paint='nu_white', roof=('nu_wood', 3.8), panes=((1, 1, 2, 2),), door=(4, 2, 3))),
                (1, dict(x=54, foot=30, sun=5, shade=5, tall=5, paint='nu_house_green', kind='gable', panes=((1, 1, 2, 2),))),
                (2, dict(x=13, foot=43, sun=8, shade=4, tall=4, paint='nu_house_red', panes=((1, 1, 3, 2),), door=(5, 2, 3))),
                (2, dict(x=29, foot=43, sun=6, shade=6, tall=5, paint='nu_house_blue', kind='gable', panes=((1, 1, 2, 2),))),
                (2, dict(x=50, foot=42, sun=9, shade=4, tall=5, paint='nu_house_yellow', panes=((5, 1, 3, 2),), door=(1, 2, 4)))],
        boats=[('side', 25, 52, 'nu_teal', False), ('bow', 46, 51, 'nu_orange', False), ('row', 9, 51, 'nu_house_yellow', False)],
        channels=[((43, 6, 9), (44, 8, 10), (45, 7, 9), (46, 3, 8), (47, 0, 5), (49, 21, 23), (50, 20, 23), (51, 14, 22), (52, 9, 17), (53, 10, 21), (54, 18, 33), (55, 24, 36), (56, 12, 27), (57, 0, 16), (58, 0, 9)), ((46, 58, 63), (47, 59, 61), (49, 58, 60), (51, 57, 61), (52, 48, 59), (54, 43, 51), (56, 56, 63))],
        road=62, kids=((14, 0), (33, 1), (49, 0)), steam=(61, 7), pole=(4, 24)),
}


def scene(art, k=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], P['glow'])
    if 'cloud' in P:
        for x, y, r in P['cloud']:
            on = np.hypot((XX - x) / (2.2 * r), (YY - y) / (0.8 * r)) < 1
            T.put(on & (YY < 8.5), 'nu_cloud', np.where(YY < y - 0.5, 7.0, 4.4))
    for n in ('nu_town_mud', 'nu_sound', 'nu_town_rock', 'nu_day'):
        T.index(n)
    top = curve(P['far'], np.clip(XX, P['far'][0][0], P['far'][-1][0]))
    T.put((YY >= top) & (YY < P['sea']) & (XX <= P['far'][-1][0]), 'nu_granite', whole(4.2 + 1.2 * (YY - top < 1), 1))
    T.put(YY >= P['sea'], 'nu_sound', whole(np.interp(YY, [P['sea'], P['mud'] + 3], [5.2, 3.6]) + 0.8 * (vn(XX / 6.0, YY * 1.2, 1.0, 3) > 0.7), 2))
    shore = P['mud'] + 1.6 * (vn(XX, 0 * XX, 6.0, 2) - 0.5) + 0.05 * (XX - 8)
    flat(T, YY >= shore, P['mud'])
    for i, (crest, foot, base, seed) in enumerate(P['humps']):
        hump(T, crest, foot, base, seed)
        for rank, h in P['houses']:
            if rank == i:
                house(T, **h)
    for _, h in P['houses']:
        cast(T, h['x'] + h['sun'] + h['shade'], h['foot'], 6 + h['tall'])
    for c in P['cracks']:
        crack(T, c)
    mats(T, P['mats'])
    for runs in P['channels']:
        channel(T, runs, k)
    for b in P['boats']:
        boat(T, *b)
    r = P['road']
    edge = r - 3 + 1.2 * (vn(XX, 0 * XX, 5.0, 8) - 0.5)
    T.put(YY >= edge, 'nu_gravel', whole(5.0 - 1.4 * (YY < edge + 1) - 0.4 * (YY > r + 1) - 1.0 * (vn(XX / 2.0, YY * 1.4, 1.6, 9) > 0.74) + 0.8 * (vn(XX / 2.0, YY * 1.4, 1.6, 12) > 0.76), 1))
    low = r + 3.4 + 1.6 * (vn(XX, 0 * XX, 4.0, 5) - 0.5)
    T.put(YY >= low, 'nu_town_rock', whole(4.4 + 1.4 * (YY < low + 1) - 1.2 * (vn(XX, YY, 3.0, 6) > 0.6), 1))
    for i, (x, odd) in enumerate(P['kids']):
        h = (k + odd) // 2
        x = (x - 5 * h + 20) % LAP - 20
        if -7 <= x <= N - 5:
            kid(T, x, r, i, h + i)
    x, y = P['pole']
    pole(T, x, y, ((3, 2), (7, 2)))
    raven(T, x - 3, y - 1, next(q for a, q in reversed(STORY) if k >= a))
    curl(T, *P['steam'], k)
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hillside town')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('nu_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
