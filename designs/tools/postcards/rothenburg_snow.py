"""rothenburg-snow: two snowy lanes that part at a crooked half-timbered house in Rothenburg ob der Tauber, a gate tower at the end of each, and somebody sweeping the house's step; Germany, on a 64x64 LED panel.

The picture. Early evening in falling snow, the lamps just lit, seen from the little square in front of the fork. In the middle leans a narrow yellow house with a steep red-brown roof under snow, one door and unequal
windows. To its left a cobbled lane climbs to a tall tower of buff stone with a tiled roof; to its right the other drops to a lower grey tower with a slate one. Gabled houses in rose, pale green, blue-grey and ochre
line the lanes. On the step somebody in a red coat, a yellow scarf and a knitted teal hat works with a straw broom; a brown and white dog sits in the open door and watches. Somebody with a lantern walks up the left lane, a child pulls a sledge out of
the right-hand gate, and a stone fountain stands iced in the corner. Snow is blue and lilac, and turns to rose and honey only near the lamps and the open door.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). Stroke by stroke the broom clears the step. The sweeper leans on it. A crack opens in the snow on the roof; the slab slides over
the eave and lands on the step. The dog lifts its nose, the sweeper looks up at the roof, and then bends to the broom again.

How the loop closes. The snow on the step at frame 0 is what the slab left, less the first stroke. The roof whitens again from the top of the bare patch down while the sweeping goes on: so it does in heavy snowfall, though in an hour
and not in seven seconds. The one with the lantern comes in at the left edge and leaves in the dark of the arch; the child comes out of the dark of the other arch and leaves at the right edge, both unseen before they set out
again. Near flakes fall 64 rows a loop, once down the panel, far ones 32, and every flake's sideways drift is one whole wave.

The face. Plain sky holds the clock and nothing changes at columns 10 to 54 above row 28: there the flakes are left out, and below it they come in over four rows. The house is drawn lower, the towers stand in the side columns.

Scale. The people on the step are 16 rows tall; the door, 12, and the house, 42 for about 8 m to the ridge, are drawn at little more than half their scale, as in a picture book, so that the sweeping can be seen. The towers, really some 25 to 35 m
high, stand 30 rows and more because they are farther off. Which lane climbs and which gate stands at its end follow the place (the Siebersturm to the left, the Kobolzeller gate below to the right); the houses' colours, the tower roofs, the fountain and
the view are invented.

New here: the ramps `de_snowsky`, `de_house_*`, `de_steps`, `de_lampsnow`; `gabled`, `tower`, `crooked`, `lane`, `lantern`, `warmth`, `coloured`, `flakes`, the sweeper `BODY` with `broom`, `DOG`, `AWAY`, `CHILD`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rothenburg-snow'
FRAMES, SPEED = 48, 200
META = {"title": "The Fork in the Road", "category": "creative",
        "description": "Snow falls on an old German town as the lamps are lit. Two lanes part at a crooked half-timbered house, a gate tower up each, and the step will not stay swept. "
                       "#germany #rothenburg #pixelart"}
TEXT_LIGHT = ('#FFF6EA', '#FFD482')                                 # the series' light text pair, for dusk skies

pk.register_ramps({
    'de_snow': pk.make_ramp(['#33487A', '#5E7CAE', '#92AACE', '#C2CCDE', '#EEDFD8', '#FFF4E6']),
    'de_cobble': pk.make_ramp(['#1C2236', '#3A4258', '#646A78', '#92928E', '#C2B8A2', '#EEE0C2']),
    'de_slate': pk.make_ramp(['#141A2E', '#2A3248', '#485268', '#727E90', '#A6AEB2', '#DEDCCC']),
    'de_cliff': pk.make_ramp(['#24304A', '#465470', '#707C90', '#9CA0A2', '#CCC4B0', '#F2E6CA']),
    'de_sandstone': pk.make_ramp(['#2A2840', '#524E62', '#807472', '#AE9678', '#DABD90', '#FBE6BE']),
    'de_tile': pk.make_ramp(['#2C1A30', '#5A2E3C', '#904A40', '#BC6E4C', '#E0A070', '#FAD8AC']),
    'de_thatch': pk.make_ramp(['#26222E', '#4A4040', '#74644E', '#A08C64', '#CCB88A', '#F0E2BC']),
    'de_timber': pk.make_ramp(['#1A1420', '#38282E', '#5E4238', '#8C664A', '#BE946A', '#EECC9C']),
    'de_limewood': pk.make_ramp(['#3C2830', '#745040', '#AC7E54', '#D8AE74', '#F4D6A2', '#FFF2D4']),
    'de_iron': pk.make_ramp(['#0C1020', '#1E2434', '#363E4E', '#5A626C', '#8E9090', '#D0C8B4']),
    'de_lamp': pk.make_ramp(['#3A2234', '#7E4434', '#C87C34', '#F8B44A', '#FFDC8C', '#FFF7DC']),
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_paint_red': pk.make_ramp(['#320E28', '#701830', '#B02A34', '#E04A3E', '#FA8C6C', '#FFD4BA']),
    'de_paint_yellow': pk.make_ramp(['#4E3038', '#966430', '#DA9C2C', '#FCCB46', '#FFE78C', '#FFF9D4']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'de_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'de_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'de_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    'de_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'de_fox': pk.make_ramp(['#26141E', '#602A26', '#A44C2A', '#D67C3E', '#F4B67A', '#FFEEDA']),
    'de_cat': pk.make_ramp(['#1C1820', '#40363A', '#6C5A52', '#98826E', '#C6B094', '#F2E4CA']),
    'de_canal': pk.make_ramp(['#070C20', '#101B38', '#1E3252', '#3A5470', '#7A8C98', '#D2CDB8']),
    # added here. A snowy evening sky: slate blue above, lilac grey over the roofs
    'de_snowsky': pk.make_ramp(['#22305A', '#34477A', '#4A608E', '#7085A8', '#A3ACC0', '#D8CFD0']),
    # house paint at dusk: violet in the shade, its own colour in what light is left
    'de_house_yellow': pk.make_ramp(['#2E2A50', '#64506A', '#A07C5C', '#D2A650', '#F2CE7C', '#FFEFBE']),
    'de_house_ochre': pk.make_ramp(['#2C2448', '#5A4058', '#8E6450', '#BC8E52', '#E2BE80', '#FFE8BE']),
    'de_house_rose': pk.make_ramp(['#2C2450', '#5A4672', '#946A86', '#C6929A', '#E8C0B0', '#FFE8D4']),
    'de_house_green': pk.make_ramp(['#1E2C4A', '#3C5268', '#628078', '#92AE8E', '#C4D2AA', '#F0F0D4']),
    'de_house_blue': pk.make_ramp(['#1C2448', '#364874', '#567298', '#86A0B8', '#BCC8CC', '#ECEEE4']),
    # what a lamp does to snow and stone: blue, lilac, rose, honey, cream
    'de_steps': pk.make_ramp(['#1C2038', '#343A54', '#565A70', '#827E88', '#B8A898', '#ECDCBE']),
    'de_lampsnow': pk.make_ramp(['#3A447A', '#706CA0', '#AC88A4', '#E0A88C', '#FACE96', '#FFEDC6']),
})
FINE = ('de_snowsky', 'de_snow')   # quarter steps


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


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


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m


# ---- the plan of each version

# rows from the ridge of the crooked house down; lanes as (left, right, row) from the gate down to the square; towers as (left, right, ridge, eave, foot)
PLAN = {
    True: dict(sky=[(0, 2.6), (14, 3.6), (30, 5.0), (46, 6.0)], ridge=6, eave=20, floor=31, base=47, step=48, foot=50,
               left=[(9, 13, 33), (8, 15, 39), (7, 18, 46), (9, 22, 52), (15, 30, 58), (20, 44, 64)], right=[(52, 56, 46), (51, 59, 50), (47, 62, 54), (38, 61, 59), (22, 52, 64)],
               west=(7, 15, 4, 11, 33), east=(49, 57, 16, 21, 46), fountain=(1, 62)),
    False: dict(sky=[(0, 2.4), (14, 3.0), (25, 3.6), (40, 5.0), (50, 6.0)], ridge=28, eave=35, floor=41, base=54, step=55, foot=57,
                left=[(3, 7, 42), (3, 11, 48), (5, 17, 54), (10, 24, 59), (16, 40, 64)], right=[(56, 60, 51), (54, 62, 54), (48, 64, 58), (36, 62, 62), (24, 60, 65)],
                west=(1, 9, 7, 14, 42), east=(54, 62, 19, 24, 51), fountain=None),
}
HOUSE = (22, 43)                        # its columns at the foot
SWEEP = 38                              # the sweeper's left column when standing back
LAMPS = {True: [(45, 33, 9.0), (4, 30, 7.0), (61, 38, 7.0)], False: [(45, 42, 8.0), (13, 40, 6.0), (61, 43, 6.0)]}


def lean(art, y):
    """How far the crooked house stands out of true at row y: nothing on the ground floor, one column where the upper floor begins, four at its ridge."""
    P = PLAN[art]
    y = np.asarray(y, float)
    u = np.clip((P['floor'] - y) / (P['floor'] - P['ridge']), 0, 1)
    out = np.where(y > P['floor'], 0, np.round(1.0 + 3.0 * u))
    return out if art else np.where((y <= P['floor']) & (y > P['eave']), 1, out)


# ---- walls, roofs, windows

def window(T, x, y, w, h, lit, bar=None, frame='de_timber', t=2.6):
    """A window: a dark frame round panes that are lit amber or slate dark; bar: the column of one upright bar."""
    T.put(box(x - 1, y - 1, x + w, y + h), frame, t)
    if lit > 0:
        T.put(box(x, y, x + w - 1, y + h - 1), 'de_lamp', whole(lit - 0.5 * (YY - y), 2))
    else:
        T.put(box(x, y, x + w - 1, y + h - 1), 'de_slate', whole(2.6 - 0.3 * (YY - y), 2))
    if bar is not None:
        T.put(box(x + bar, y, x + bar, y + h - 1), frame, t + 0.4)
    T.put(box(x - 1, y + h, x + w, y + h), 'de_snow', 5.4)                # snow on the sill


def gabled(T, x0, x1, apex, eave, base, paint, t, foot=None, beams=()):
    """A house with its gable toward us: a steep gable under a thick edge of snow, posts and rails of dark timber. foot: a sloping base as ((x, row), (x, row))."""
    m = (x0 + x1) / 2.0
    low = base if foot is None else np.interp(XX, [p[0] for p in foot], [p[1] for p in foot])
    half = (x1 - x0 + 1) / 2.0
    slope = (eave - apex) / (half + 1.0)
    roof = apex + np.abs(XX - m) * slope
    wall = (XX >= x0) & (XX <= x1) & (YY >= roof) & (YY <= low)
    T.put(wall, paint, whole(t - 0.05 * (YY - apex) + 0.5 * (vn(XX, YY, 3.0, x0 + 40) - 0.5), 2))
    for a, b, c, d in beams:
        T.put(box(a, b, c, d) & wall, 'de_timber', 3.0)
    edge = (XX >= x0 - 1) & (XX <= x1 + 1)
    T.put(edge & (YY >= roof) & (YY < roof + 1.6), 'de_tile', 2.6)
    T.put(edge & (YY >= roof - 2.4) & (YY < roof), 'de_snow', whole(np.where(XX < m, 5.4, 3.6), 4))
    return wall


def tower(T, spec, stone, t, kind, seed, side):
    """A square gate tower: its front and, two columns wide, the shaded side it turns to the square (side: 1 on the right, -1 on the left), stones of unlike tone, an arch at its foot with the lane going through, one or two slits, its own roof."""
    x0, x1, ridge, eave, foot = spec
    m = (x0 + x1) / 2.0 - side
    turned = XX > x1 - 2 if side > 0 else XX < x0 + 2
    body = box(x0, eave, x1, foot)
    stones = _hash(np.floor((XX + 2 * np.floor(YY / 2)) / 3.0), np.floor(YY / 2), seed)
    T.put(body, stone, whole(t + 0.9 * (stones - 0.5) - 1.9 * turned - 0.4 * (YY < eave + 2), 2))
    arch = ((XX - m) ** 2 / 5.0 + np.clip(foot - 3 - YY, 0, 9) ** 2 / 4.6 <= 1) & (YY <= foot) & (YY > foot - 7)
    ring = ((XX - m) ** 2 / 12.0 + np.clip(foot - 3 - YY, 0, 9) ** 2 / 12.0 <= 1) & (YY <= foot) & (YY > foot - 7)
    ring &= ~turned
    T.put(ring, stone, whole(t + 1.0 - 0.8 * (XX > m), 2))
    T.put(arch, 'de_canal', whole(1.6 + 0.5 * (foot - YY < 2), 2))
    c = (x0 + x1) / 2.0
    if kind == 'tent':                                     # a steep hipped roof with a short ridge
        for y in range(ridge, eave + 1):
            u = (y - ridge) / float(eave - ridge)
            h = 1.6 + ((x1 - x0) / 2.0 - 0.8) * u + (0.6 if y >= eave - 1 else 0)
            on = (YY == y) & (np.abs(XX - c) <= h)
            dark = XX - c > 0.4 * h
            T.put(on, 'de_tile', whole(np.where(dark, 2.2, 3.8) - 0.5 * (y % 2), 2))
            snow = on & ((vn(XX, YY * 1.5, 2.4, seed + 3) > 0.34 + 0.42 * u) | (y == eave) | (y < ridge + 2)) & (~dark | (y == eave) | (y < ridge + 2))
            T.put(snow, 'de_snow', whole(np.where(dark, 3.2, 4.8), 4))
        T.put((YY == ridge - 1) & (np.abs(XX - c) <= 1.6), 'de_snow', 5.4)
    else:                                                  # a low slate roof, four slopes meeting in a short ridge
        for y in range(ridge, eave + 1):
            d = 0.62 * (eave - y)
            on = (YY == y) & (XX >= x0 - 1 + d) & (XX <= x1 + 1 - d)
            dark = XX < x0 + 2 + 0.4 * d
            T.put(on, 'de_slate', whole(np.where(dark, 2.4, 3.6) - 0.5 * (y % 2), 2))
            T.put(on & ((y == eave) | (~dark & ((y < eave - 1) | (XX > x1 - 3)))), 'de_snow', whole(np.where(dark, 3.4, 4.8), 4))
        T.put((YY == ridge - 1) & (np.abs(XX - c) <= 1), 'de_snow', 5.4)
    T.put((YY == eave + 1) & (XX >= x0) & (XX <= x1), stone, t - 1.8)
    return arch


def lantern(T, x, y, side):
    """A wall lamp on a short bracket: its glass as wide as its cap."""
    for dx, dy, n, s in ((0, -1, 'de_iron', 1.6), (1, -1, 'de_iron', 1.6), (0, 0, 'de_lamp', 9.4), (1, 0, 'de_lamp', 8.6), (0, 1, 'de_lamp', 9.0), (1, 1, 'de_lamp', 7.6), (0, 2, 'de_iron', 2.0), (1, 2, 'de_iron', 2.0)):
        T.dot(x + dx, y + dy, n, s)
    T.dot(x + (2 if side > 0 else -1), y - 1, 'de_iron', 1.6)
    T.put(box(x, y - 2, x + 1, y - 2), 'de_snow', 5.6)


# ---- the crooked house

def slab(art):
    """The part of the roof over the step whose snow lets go."""
    P = PLAN[art]
    x0 = 23 + lean(art, YY)
    top = P['eave'] - (7 if art else 5) + np.round(1.6 * (vn(XX, 0 * XX, 3.0, 71) - 0.5) * 2)
    return (XX >= x0) & (XX <= x0 + 12 - np.round(1.2 * vn(YY, 0 * YY, 1.5, 9))) & (YY >= top) & (YY <= P['eave'])


def crooked(T, art, bare):
    """The house in the fork: a steep roof toward us, red-brown tiles under snow, an upper floor that juts out, posts, rails and single slanting braces, one door and unequal windows. bare: the mask of the roof without snow."""
    P = PLAN[art]
    a, b = HOUSE
    X = XX - lean(art, YY)
    sag = np.where(X < 29, 1, 0)                                  # floors and eaves have settled at one end
    ridge, eave, floor, base = P['ridge'], P['eave'], P['floor'], P['base']
    # roof
    u = np.clip((YY - ridge) / float(eave - ridge), 0, 1)
    on = (YY >= ridge) & (YY <= eave) & (X >= a + 6 - 8 * u) & (X <= b - 5 + 7 * u)
    T.put(on, 'de_tile', whole(3.9 - 1.0 * (YY % 2) + 0.7 * (_hash((XX + YY // 2 * 2) // 2, YY // 2, 4) - 0.5) - 0.8 * (X > b - 5 + 7 * u - 4), 2))
    show = (X > b - 7 + 7 * u) & (vn(XX, YY * 1.0, 2.6, 12) > 0.45)
    snow = on & ~bare & ~(show & (YY > ridge + 2))
    right = X > b - 9 + 7 * u
    T.put(snow, 'de_snow', whole(4.7 - 1.3 * right + 1.0 * (vn(XX, YY, 5.0, 14) - 0.5) - 0.05 * (YY - ridge), 4))
    T.put(on & (YY <= ridge + 1), 'de_snow', whole(5.8 - right, 4))
    T.put((YY == ridge - 1) & (X >= a + 8) & (X <= b - 7), 'de_snow', 5.8)
    lip = (YY == eave + 1 + sag) & (X >= a - 2) & (X <= b + 2)
    T.put((YY == eave + 1) & (X >= a - 2) & (X < 29), 'de_tile', 3.0)
    T.put(lip, 'de_timber', 1.6)
    T.put((YY == eave + sag) & (X >= a - 2) & (X <= b + 2) & ~shifted(bare, 0, 1) & ~bare, 'de_snow', whole(5.4 - 1.2 * right, 4))
    # chimney, off the middle
    c = b - 9 + int(lean(art, ridge))
    if art:
        T.put(box(c, ridge - 3, c + 3, ridge + 3), 'de_tile', whole(3.6 - 1.2 * (XX > c + 1), 2))
        T.put(box(c, ridge - 4, c + 3, ridge - 4), 'de_snow', 5.8)
    # upper floor, one column proud on each side
    up = (YY > eave + 1) & (YY < floor) & (X >= a - 1) & (X <= b + 1)
    T.put(up, 'de_house_yellow', whole(5.0 - 0.9 * ease((X - 34) / 9.0) - 0.9 * (YY == eave + 2), 2))
    low = (YY >= floor) & (YY <= base) & (X >= a) & (X <= b)
    T.put(low, 'de_house_yellow', whole(5.2 - 1.0 * ease((X - 36) / 8.0) - 1.0 * (YY == floor + 1), 2))
    T.put(low & (YY >= base - 1), 'de_cliff', whole(3.4 + 0.8 * (_hash(XX // 3, YY, 8) - 0.5), 2))
    wood = lambda m, t=2.2: T.put(m, 'de_timber', t)
    wood((YY == floor + sag) & (X >= a - 1) & (X <= b + 1), 2.6)
    for q in (a - 1, 35, b + 1):
        wood(up & (YY > eave + 1 + sag) & (X == q))
    for q in (a, b):
        wood(low & (X == q))
    # one slanting brace in the end bay of each floor, both leaning the same way
    h = floor - eave - 2
    wood(up & (np.abs((X - 37) - (YY - eave - 2) * 5.0 / max(h - 1, 1)) < 0.6) & (X > 35) & (X < b + 1) & art, 2.6)
    return low


def openings(T, art):
    """The door, open on a lamplit hall, and two windows, one wide and lit, one small and dark."""
    P = PLAN[art]
    s = int(lean(art, P['eave'] + 5))
    y = P['eave'] + (4 if art else 3)
    window(T, 25 + s, y, 6, 4 if art else 2, 7.4, bar=3 if art else None)
    top = P['base'] - (12 if art else 10)
    T.put(box(24, top - 1, 32, P['base']), 'de_timber', 2.0)
    T.put(box(25, top, 31, P['base']), 'de_lamp', whole(5.4 - 0.10 * np.abs(YY - top - 3) - 0.35 * np.abs(XX - 27), 2))
    T.put(box(30, top, 31, P['base']), 'de_cloth_green', whole(3.4 - 0.8 * (XX == 31), 2))       # the door leaf, standing open


# ---- the ground

def lane(T, art, pts, seed):
    """A trodden lane: cobbles showing between patches of snow."""
    c0 = np.interp(YY, [p[2] for p in pts], [p[0] for p in pts]) + 1.2 * (vn(YY, 0 * YY, 3.5, seed) - 0.5)
    c1 = np.interp(YY, [p[2] for p in pts], [p[1] for p in pts]) + 1.2 * (vn(YY, 0 * YY, 3.5, seed + 1) - 0.5)
    on = (YY > pts[0][2]) & (XX >= c0) & (XX <= c1)
    near = np.clip((YY - pts[0][2]) / 24.0, 0, 1)
    size = 2.0 + 1.6 * near
    row = np.floor(YY / 2)
    cell = np.floor((XX + row * 1.7 + 0.8 * _hash(row, 0 * row, seed)) / size)
    first = np.floor((XX - 1 + row * 1.7 + 0.8 * _hash(row, 0 * row, seed)) / size) != cell
    tone = 4.0 + 1.0 * (_hash(cell, row, seed + 2) - 0.5) - 0.9 * (first & (YY % 2 == 1)) - 0.5 * (YY % 2 == 1)
    T.put(on, 'de_cobble', whole(tone, 2))
    T.put(on & (vn(XX, YY * 2.2, 3.5, seed + 5) > 0.80) & (near > 0.4), 'de_snow', 3.0)
    T.put((YY > pts[0][2]) & (XX >= c0 - 1) & (XX < c0), 'de_snow', 4.6)
    T.put((YY > pts[0][2]) & (XX > c1) & (XX <= c1 + 1), 'de_snow', 2.2)


def stairs(T, art):
    """The house's step: a stone slab proud of the wall."""
    r = PLAN[art]['step']
    T.put(box(20, r, 47, r + 2), 'de_steps', whole(4.4 - 0.5 * (YY == r) + 0.8 * (YY == r + 2) - 0.9 * (np.isin(XX, (28, 37)) & (YY < r + 2)), 2))
    T.put(box(20, r + 3, 47, r + 4), 'de_steps', whole(2.0 - 0.8 * (YY == r + 4) - 0.5 * np.isin(XX, (28, 37)), 2))


FOUNTAIN = ['....ww.......',
            '....pq.......',
            '...xpq.......',
            '..wwwpqwwww..',
            '.wiiiIiiIIiw.',
            'wwiiIIIiiiiVw',
            'vwwwwwwwwwwVv',
            '.sWWWWWWWVVv.',
            '.saaacccbbbb.',
            '.saaacccbbbb.',
            '..aaacccbbb..',
            '..wwWWWWVVv..']
FOUNTAIN_INK = dict(w=('de_snow', 5.6), W=('de_snow', 4.6), V=('de_snow', 3.6), v=('de_snow', 3.0), i=('de_canal', 5.4), I=('de_canal', 7.0), p=('de_sandstone', 5.4), q=('de_sandstone', 3.4), x=('de_iron', 4.0), a=('de_sandstone', 5.0), c=('de_sandstone', 4.2), b=('de_sandstone', 3.0), s=('de_sandstone', 3.6))


def still(art, bare):
    """Everything that stands still, for a roof bare of snow where `bare` is set."""
    P = PLAN[art]
    T = Tones()
    T.put(YY < N, 'de_snowsky', whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 4))
    ground = lambda x0, x1, r, t: T.put((XX >= x0) & (XX <= x1) & (YY >= r), 'de_snow', whole(t + 1.1 * (vn(XX, YY * 1.6, 7.0, 5) - 0.5), 4))
    if art:
        tower(T, P['west'], 'de_sandstone', 4.6, 'tent', 3, 1)
        tower(T, P['east'], 'de_cliff', 4.4, 'low', 6, -1)
        T.put(box(12, 16, 12, 18), 'de_canal', 2.0)
        T.put(box(9, 23, 10, 25), 'de_lamp', 6.0)
        T.put(box(52, 29, 52, 31), 'de_canal', 2.0)
        gabled(T, 15, 24, 17, 25, 38, 'de_house_green', 4.4, beams=((15, 27, 24, 27),))
        window(T, 18, 29, 2, 3, 6.8)
        gabled(T, 42, 49, 24, 32, 48, 'de_house_blue', 4.2, beams=((42, 33, 49, 33),))
        window(T, 46, 36, 2, 3, 0)
        ground(0, 26, 34 + 0.3 * np.maximum(0, 9 - XX) + 0.5 * np.maximum(0, XX - 14), 3.3)
        ground(40, 63, 47, 3.1)
        ground(0, 63, 49, 3.5)
        gabled(T, -5, 6, 7, 19, 50, 'de_house_rose', 4.4, foot=((-5, 49), (6, 40)), beams=((-5, 21, 6, 21), (-5, 33, 6, 33)))
        window(T, 1, 24, 3, 5, 7.0, bar=None)
        window(T, 0, 13, 2, 3, 0)
        gabled(T, 58, 71, 15, 28, 56, 'de_house_ochre', 4.2, foot=((58, 49), (71, 58)), beams=((58, 29, 71, 29), (58, 41, 71, 41)))
        window(T, 61, 32, 3, 4, 6.8)
    else:
        tower(T, P['west'], 'de_sandstone', 4.6, 'tent', 3, 1)
        tower(T, P['east'], 'de_cliff', 4.4, 'low', 6, -1)
        T.put(box(6, 18, 6, 20), 'de_canal', 2.0)
        T.put(box(3, 26, 4, 28), 'de_lamp', 6.0)
        T.put(box(57, 30, 57, 32), 'de_canal', 2.0)
        gabled(T, 11, 23, 30, 38, 48, 'de_house_green', 4.4, beams=((11, 39, 23, 39),))
        window(T, 16, 42, 3, 3, 6.8)
        gabled(T, 43, 52, 32, 39, 53, 'de_house_blue', 4.2, beams=((43, 40, 52, 40),))
        window(T, 48, 43, 2, 3, 6.4)
        ground(0, 26, 43 + 0.45 * np.maximum(0, XX - 9), 3.3)
        ground(40, 63, 52, 3.1)
        ground(0, 63, 56, 3.5)
    lane(T, art, P['left'], 21)
    lane(T, art, P['right'], 31)
    crooked(T, art, bare)
    openings(T, art)
    stairs(T, art)
    for x, y, _ in LAMPS[art]:
        lantern(T, x, y, -1 if 40 < x < 50 else 1)
    return T


def warmth(art):
    """How much lamplight falls on each pixel, 0 to 1: round each lamp, and pools on the snow below it."""
    w = np.zeros((N, N))
    P = PLAN[art]
    for i, (x, y, r) in enumerate(LAMPS[art]):
        w = np.maximum(w, 0.75 * np.exp(-((XX - x - 0.5) ** 2 + (YY - y - 2) ** 2) / (0.42 * r * r)))
    s = P['step']
    w = np.maximum(w, 0.8 * np.exp(-(((XX - 30) / 10.0) ** 2 + ((YY - s - 2) / 5.0) ** 2)))
    a = (12, 44) if art else (13, 53)
    w = np.maximum(w, 0.5 * np.exp(-(((XX - a[0]) / 6.0) ** 2 + ((YY - a[1]) / 4.0) ** 2)))
    a = (56, 53) if art else (57, 57)
    w = np.maximum(w, 0.5 * np.exp(-(((XX - a[0]) / 7.0) ** 2 + ((YY - a[1]) / 3.5) ** 2)))
    return whole(w, 8)


def coloured(T, warm):
    """The painting in colour: under the lamps every material climbs its own ramp, and snow and stone turn through lilac and rose to honey."""
    U = T.copy()
    lit = T.isa('de_lamp')
    sky = T.isa('de_snowsky')
    U.lift(~lit & ~sky, 1.3 * warm)
    im = np.zeros((N, N, 3))
    U.lay(im)
    cold = T.isa('de_snow', 'de_cobble', 'de_cliff')
    k = np.where(cold, np.clip(1.15 * warm, 0, 1), 0)[..., None]
    c = colours('de_lampsnow', whole(np.clip(U.step + 0.7 * warm, 0, 9), 2))
    return im * (1 - k) + c * k


# ---- the sweeper, facing the step

BODY = {
    # bent to the stroke, broom drawn back
    'back': ['..tuut.....',
             '.tttTT.....',
             '.uuuuu.....',
             '.sessk.....',
             '.ssSSk.....',
             '..yyyy.....',
             '..yYrrrr...',
             '..rrrrrrr..',
             '..rrrrrRR..',
             '...rrrrRR..',
             '...rrrRRR..',
             '...RRRRRR..',
             '...dd.dd...',
             '...dd..dd..',
             '...dd..dd..',
             '..bbb.bbb..'],
    # reaching out along the step
    'reach': ['.tuut......',
              'tttTT......',
              'uuuuu......',
              'sessk......',
              'ssSSk......',
              '.yyyyr.....',
              '.yYrrrrr...',
              '..rrrrrrr..',
              '..rrrrrRR..',
              '...rrrrRRR.',
              '...rrrRRR..',
              '...RRRRRR..',
              '...dd..dd..',
              '..dd...dd..',
              '..dd....dd.',
              '.bbb...bbb.'],
    # leaning on the broom
    'rest': ['...tuut....',
             '..tttTT....',
             '..uuuuu....',
             '..sessk....',
             '..ssSSk....',
             '...yyyy....',
             '...Yyrrr...',
             '...rrrrrr..',
             '...rrrrRR..',
             '...rrrrRR..',
             '...rrrRRR..',
             '...RRRRRR..',
             '...dd.dd...',
             '...dd.dd...',
             '...dd.dd...',
             '..bbb.bb...'],
    # looking up at the roof: the hat tips back and the eye is higher; a face that juts is a snout
    'up': ['.....tuu...',
           '...uuttTT..',
           '..sessTT...',
           '..ssssuk...',
           '..ssSSk....',
           '...yyyy....',
           '...Yyrrr...',
           '...rrrrrr..',
           '...rrrrRR..',
           '...rrrrRR..',
           '...rrrRRR..',
           '...RRRRRR..',
           '...dd.dd...',
           '...dd.dd...',
           '...dd.dd...',
           '..bbb.bb...'],
}
INK = dict(t=('de_cloth_teal', 5.4), T=('de_cloth_teal', 4.0), u=('de_cloth_teal', 7.0), s=('de_skin', 4.8), S=('de_skin', 3.8), e=('de_hair', 0.4), k=('de_hair', 1.6), y=('de_paint_yellow', 6.4), Y=('de_paint_yellow', 4.4),
           r=('de_paint_red', 5.2), R=('de_paint_red', 3.6), g=('de_paint_yellow', 5.4), d=('de_denim', 2.6), b=('de_timber', 1.6))

# who does what, pose by pose; the snow's edge on the step (it lies from the step's left end to this column)
ACT = ['reach', 'reach', 'back', 'back'] * 3 + ['reach', 'reach'] + ['rest'] * 5 + ['up'] * 8 + ['back'] * 1
ACT = (ACT + ['reach', 'reach', 'back', 'back'])[:BEATS]
EDGE = [30, 30, 30, 30, 27, 27, 27, 27, 24, 24, 24, 24, 20, 20] + [20] * 7 + [33] * 11
EDGE = EDGE[:BEATS]
FALL = 18                               # the pose at which the slab starts to slide


BONE = 3.6                              # half an arm of the sweeper, shoulder to elbow and elbow to mitten, the same for both arms and in every pose
HANDLE = 9.0                            # the broom's handle above its straw


def arm(T, a, b, step, edge):
    """A sleeve two pixels thick from the shoulder a over its elbow, which hangs below, to the wrist at b. The build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE + 0.05, ('out of reach', a, b, round(float(far), 1))
    out = np.sqrt(max(BONE ** 2 - far ** 2 / 4, 0)) / far
    pts = [a, ((a[0] + b[0]) / 2 + dy * out, (a[1] + b[1]) / 2 - dx * out), b]
    path = [(np.floor(x0 + (x1 - x0) * i / 9 + 0.5), np.floor(y0 + (y1 - y0) * i / 9 + 0.5), abs(y1 - y0) > abs(x1 - x0)) for (x0, y0), (x1, y1) in zip(pts, pts[1:]) for i in range(10)]
    for x, y, steep in path:
        T.dot(x + steep, y + (not steep), 'de_paint_red', edge)
    for x, y, _ in path:
        T.dot(x, y, 'de_paint_red', step)


def sweeper(T, art, p):
    """The sweeper and the broom: the near hand at the upper part of the handle, the far one below it; the handle's end passes behind the coat."""
    P = PLAN[art]
    act, foot, r = ACT[p], P['foot'], P['step']
    x = SWEEP - (2 if act in ('rest', 'up') else {27: 2, 24: 4, 20: 5}.get(EDGE[p], 0))
    top = foot - 15
    if act in ('back', 'reach'):
        tip = (EDGE[p] + ((4 if EDGE[p] < 33 else 2) if act == 'back' else 1 if EDGE[p] > 20 else 2), r + 2)
        near = (x + 1, top + 7.6) if act == 'back' else (x - (EDGE[p] == 20), top + 8)
        shoulders = ((x + 5.5, top + 7), (x + 3, top + 6)) if act == 'back' else ((x + 5, top + 7), (x + 2.5, top + 6))
    else:
        tip, near = (x - 3, foot), (x - 1, top + 8)
        shoulders = (x + 5.5, top + 7), (x + 3, top + 6)
    joint = np.array([tip[0] + 2, tip[1] - 3], float)
    along = (np.array(near, float) - joint) / np.hypot(*(np.array(near, float) - joint))
    far = np.array(near) - (2.2 if act in ('back', 'reach') else -2) * along                       # standing, the far hand is the upper one
    broom(T, tip, joint + HANDLE * along)
    arm(T, shoulders[1], far, 4.4, 3.0)
    T.sprite(BODY[act], x, foot, INK)
    mitten(T, far, 4.6)
    arm(T, shoulders[0], near, 6.4, 3.4)
    mitten(T, near, 5.4)


def mitten(T, at, step):
    """A hand closed round the handle, two pixels each way."""
    x, y = np.floor(np.array(at) + 0.5)
    T.put(box(x - 1, y, x, y), 'de_paint_yellow', step)
    T.put(box(x - 1, y + 1, x, y + 1), 'de_paint_yellow', step - 1.0)


def broom(T, tip, end):
    """A straw broom: a handle from its end down to a slanting fan of straw whose ends touch the step at `tip`."""
    (tx, ty), (hx, hy) = tip, end
    for i in range(19):
        T.dot(np.floor(tx + 2 + (hx - tx - 2) * i / 18 + 0.5), np.floor(ty - 3 + (hy - ty + 3) * i / 18 + 0.5), 'de_timber', 3.4)
    for j, row in enumerate(['...M.', '..mm.', '.nmnm', 'nnmnm', 'nmnm.'] if abs(hx - tx - 2) > 1 else ['..M..', '..MM.', '..nm.', '.nnmn', '.nmnm']):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(tx + i - 1, ty - 4 + j, *dict(n=('de_thatch', 8.0), m=('de_thatch', 5.4), M=('de_paint_red', 4.4))[ch])


DOG = {
    'sit': ['..okk..',
            '.oookk.',
            'ooeokk.',
            'nccook.',
            '..coo..',
            '..cooo.',
            '..coooo',
            '..c.oo.'],
    'perk': ['nookk..',
             'coeokk.',
             '.cookk.',
             '..coo..',
             '..coo..',
             '..cooo.',
             '..coooo',
             '..c.oo.'],
}
DOG_INK = dict(k=('de_hair', 1.8), o=('de_hair', 4.2), c=('de_hair', 9.0), e=('de_hair', 0.0), n=('de_hair', 0.0))


# ---- two who come and go

# somebody with a lantern, seen from behind, going up the left lane: four sizes, two steps each
AWAY = [(['.uu..', '.uu..', '.kk..', 'yyyy.', 'cccc.', 'ccccc', 'cccCg', 'cccCl', '.cCCl', '.dd..', '.d.d.', '.b...'], ['.uu..', '.uu..', '.kk..', 'yyyy.', 'cccc.', 'ccccc', 'cccCg', 'cccCl', '.cCCl', '.dd..', '.d.d.', '...b.']),
        (['.uu.', '.kk.', 'yyy.', 'cccc', 'ccCl', 'ccCl', '.dd.', '.d..'], ['.uu.', '.kk.', 'yyy.', 'cccc', 'ccCl', 'ccCl', '.dd.', '..d.']),
        (['uu.', 'yy.', 'ccc', 'cCl', 'dd.', 'd..'], ['uu.', 'yy.', 'ccc', 'cCl', 'dd.', '.d.']),
        (['uu', 'cc', 'cl', 'dd'], ['uu', 'cc', 'cl', 'dd'])]
AWAY_INK = dict(u=('de_paint_yellow', 4.0), k=('de_hair', 2.4), y=('de_cloth_plum', 6.0), c=('de_cloth_green', 5.2), C=('de_cloth_green', 3.8), g=('de_iron', 2.0), l=('de_lamp', 9.0), d=('de_denim', 2.2), b=('de_timber', 1.4))
# a child coming up out of the right-hand gate with a sledge behind
CHILD = [(['pp', 'vv', 'vv', 'jj'], ['pp', 'vv', 'vv', 'jj']),
         (['.....pp.', '.....ks.', '.....vv.', '....xvvv', 'zzzx.vV.', 'qqqq.jj.'], ['.....pp.', '.....ks.', '.....vv.', '....xvvv', 'zzzx.vV.', 'qqqq.j.j']),
         (['.......pp..', '......pppp.', '......kses.', '......ksss.', '......vvv..', '....xxvvvv.', '....x.vvV..', '.ww.x.vVV..', 'zzzzz.jj...', 'qqqqqqj.j..'],
          ['.......pp..', '......pppp.', '......kses.', '......ksss.', '......vvv..', '....xxvvvv.', '....x.vvV..', '.ww.x.vVV..', 'zzzzz.jj...', 'qqqqqj..j..'])]
CHILD_INK = dict(p=('de_cloth_plum', 5.6), k=('de_hair', 0.8), s=('de_skin', 3.4), e=('de_hair', 0.0), v=('de_paint_yellow', 5.4), V=('de_paint_yellow', 4.0), x=('de_limewood', 4.0), z=('de_limewood', 6.0), q=('de_timber', 1.8), w=('de_cloth_teal', 5.0), j=('de_denim', 2.0))
WALKS = {
    True: dict(up=[(0, -6, 54), (5, 4, 51), (10, 11, 46), (17, 11, 40), (24, 10, 34)], down=[(0, 53, 46), (8, 53, 50), (17, 55, 55), (28, 66, 59)]),
    False: dict(up=[(0, -6, 62), (5, 3, 59), (10, 7, 55), (17, 6, 49), (24, 4, 43)], down=[(0, 57, 51), (8, 57, 54), (17, 57, 58), (28, 67, 62)]),
}


def walkers(T, art, p):
    """Both are off the panel, or in the dark of a gate, before they set out again."""
    q = (p + 9) % BEATS
    if q < 24:
        pts = WALKS[art]['up']
        x, y = (np.interp(q, [a[0] for a in pts], [a[i] for a in pts]) for i in (1, 2))
        n = 0 if q < 9 else 1 if q < 15 else 2 if q < 20 else 3
        T.sprite(AWAY[n][q // 2 % 2], round(float(x)), round(float(y)), AWAY_INK)
    q = (p + 17) % BEATS
    if q < 28:
        pts = WALKS[art]['down']
        x, y = (np.interp(q, [a[0] for a in pts], [a[i] for a in pts]) for i in (1, 2))
        n = 0 if q < 5 else 1 if q < 13 else 2
        rows = CHILD[n][q // 2 % 2]
        T.sprite(rows, round(float(x)) - (0, 4, 6)[n], round(float(y)), CHILD_INK)


# ---- snow on the step, the slab, the flakes

def step_snow(T, art, p):
    """The snow lying on the step up to the broom's edge, with the ridge the broom has pushed together, and the heap at the step's end."""
    r = PLAN[art]['step']
    e = EDGE[p]
    if e > 20:
        T.put((XX >= 20) & (XX <= e) & (YY >= r) & (YY <= r + 3 - (vn(XX, 0 * XX, 2.0, 92) > 0.6)), 'de_snow', whole(5.4 + 0.5 * (YY == r + 1) - 1.3 * (YY == r + 3), 4))
        T.put((XX >= e - 4) & (XX <= e) & (YY >= r - 1 - (np.abs(XX - e + 2) < 1)) & (YY < r), 'de_snow', 6.0)       # what the broom has pushed together
        T.put((XX == e) & (YY >= r) & (YY <= r + 2), 'de_snow', 4.0)
    heap = 3.0 if e <= 24 else 2.2
    T.put((((XX - 18) / 3.2) ** 2 + ((YY - r - 5) / heap) ** 2 <= 1) & (YY <= r + 5), 'de_snow', whole(5.4 - 0.7 * (YY - r - 2), 4))


def spray(im, art, p):
    """The puff of snow in front of the broom at the end of each stroke."""
    if ACT[p] != 'reach':
        return
    late = p > 0 and ACT[p - 1] == 'reach'
    x, y = EDGE[p] - 2, PLAN[art]['step']
    for dx, dy, a in (((-3, -1, .8), (-2, -3, .6), (-5, -2, .6), (-1, -1, .7)) if not late else ((-5, 0, .6), (-4, -3, .45), (-7, -1, .45), (-7, 1, .6))):
        q = (y + dy, x + dx)
        if 14 <= q[1] and q[0] < N:
            im[q] = im[q] * (1 - a) + colours('de_lampsnow', np.array(8.0)) * a


SLAB = ['..www.wwww...',
        '.wwwwwwwwwww.',
        'wWWWWwWWWWWww',
        'vWWvWWWWvWWWv',
        '.vv..vVVv.vv.']
SLAB_INK = dict(w=('de_snow', 7.0), W=('de_snow', 5.6), v=('de_snow', 3.6), V=('de_snow', 4.4))


def falling(T, art, p):
    """The slab on its way: it creeps to the eave, tips over it and drops in front of the wall."""
    P = PLAN[art]
    q = p - FALL
    if q == 1:
        T.sprite(SLAB, 24, P['eave'] + 1, SLAB_INK)
    elif q == 2:
        T.sprite(SLAB, 23, P['eave'] + (12 if art else 9), SLAB_INK)
    if q in (3, 4):
        r = P['step']
        for x, h in zip(range(20, 37), (2, 2, 3, 3, 4, 5, 5, 6, 6, 5, 5, 4, 4, 3, 3, 2, 1)):
            h = h - (q == 4) * (h > 2)
            T.put(box(x, r + 1 - h, x, r + 1), 'de_snow', whole(6.2 - 0.4 * (YY - r + 5), 4))


def roof_bare(art, p):
    """Where the roof shows its tiles at pose p: all of the slab once it has gone, then less and less as snow settles, from the eave up."""
    on = slab(art)
    q = (p - FALL) % BEATS
    if p == FALL - 1 or q == 0:                             # a crack opens above it as it starts to slide
        return on & (YY <= on.argmax(0)[None, :] + (0 if q else 1))
    if q > 26:
        return on & False
    grown = np.clip((q - 5) / 21.0, 0, 1)
    late = 0.22 * vn(XX, YY * 0.3, 3.5, 44) + 0.78 * (1 - (PLAN[art]['eave'] - YY) / 7.0)
    return on & (late >= grown * 1.02)


FAR = [(i * 64 / 30.0, _hash(i, 1, 3) * 32, i) for i in range(30)]
NEARF = [(3, 4), (10, 38), (16, 20), (22, 54), (29, 30), (35, 6), (49, 24), (54, 60), (58, 12), (61, 40)]


def flakes(im, art, p, front):
    """Falling snow at two depths, the same everywhere: far flakes fall a row a pose and repeat every 32 rows, near ones two rows a pose, once down the panel a loop. front: the near ones."""
    out = []
    if front:
        for i, (x, y) in enumerate(NEARF):
            c = int(round(x + 1.4 * np.sin(2 * np.pi * (p / BEATS + 0.37 * i))))
            r = (y + 2 * p) % 64
            out += [(c, r, .85), (c + 1, r, .6 if i % 2 else .85), (c + (i % 2), r + 1, .7)]
    else:
        for x, y, i in FAR:
            c = int(round(x + 1.0 * np.sin(2 * np.pi * (p / BEATS + 0.61 * i))))
            for q in (0, 32):
                out.append((c, (int(y) + p + q) % 64, .42))
    for c, r, a in out:
        r %= 64
        if not (0 <= c < N):
            continue
        if not art and 9 <= c <= 55:
            a *= float(np.clip((r - 27) / 4.0, 0, 1))
        if a <= 0:
            continue
        im[r, c] = im[r, c] * (1 - a) + (colours('de_snow', np.array(7.0))) * a


_STILL = {}


def scene(art, p=0):
    P = PLAN[art]
    bare = roof_bare(art, p)
    key = (art, bare.tobytes())
    if key not in _STILL:
        _STILL[key] = still(art, bare)
    T = _STILL[key].copy()
    warm = warmth(art)
    far = T.isa('de_snowsky') | (YY < P['eave'])
    im = coloured(T, warm)
    sky = im.copy()
    flakes(sky, art, p, False)
    im = np.where(far[..., None], sky, im)
    F = Tones()
    walkers(F, art, p)
    if P['fountain']:
        F.sprite(FOUNTAIN, P['fountain'][0], P['fountain'][1], FOUNTAIN_INK)
    perk = FALL < p < FALL + 9
    F.sprite(DOG['perk' if perk else 'sit'], 25, P['base'], DOG_INK)
    step_snow(F, art, p)
    falling(F, art, p)
    sweeper(F, art, p)
    front = coloured(F, warm * 0.8)
    im = np.where((F.step >= 0)[..., None], front, im)
    spray(im, art, p)
    flakes(im, art, p, True)
    return im


def frame_at(p, art):
    return scene(art, p)


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '0E80 1880 3280 1082 1B82 3883 1280 0E80 1680 1880 1280 1980 1C80 8C80 9280 1ED7 24D7 34D7 1F80 1680 1C80 2180 5380 3C80 2680 3680 5480 2680 5C80 3F80 2880 9980 9A80 2A54 3212 4854 2A80 3180 4180 2B80 6580 4280 2C13 1E37 2249 2D80 3E80 5E80 2E80 3480 4D80 3080 2380 2A80 3080 6E80 4480 32FC 3A82 5174 3448 4896 6880 3580 A680 A380 3680 2480 2480 3880 2880 2E80 3A80 4E80 7F80 3B58 4280 5A11 3B80 7980 4880 3C80 5180 8280 3F80 5480 8480 4280 2E80 3080 4280 5780 8680 4280 B380 AC80 4437 4B1F 6168 44B7 5AD3 892C 4680 5480 7080 4680 8480 4C80 4780 5D80 8C80 4A80 6080 8E80 4B80 3580 3380 4E80 2980 3980 4E80 C080 B480 4F35 65AA 90EA 4F75 551F 68F1 507E 5E7E 787F 5180 8F80 5080 5480 3C80 3680 54EC 69C1 94AB 5580 5780 7380 5680 3680 2880 56D2 71DA 9880 5806 5B43 7080 5880 7480 7480 5A80 2E80 3C80 5A80 6080 7080 5A80 7080 8480 5B3B 668C 8052 5D88 7280 9B7B 5E80 4280 3880 5E80 5880 6680 61AE 625A 77D3 6273 6B80 8573 6280 3F80 2C80 6280 8080 7880 6326 77B7 9E80 6480 6A80 7887 6519 7D33 A1CC 6580 667F 777F 672A 812A B12A 6780 4980 5680 6880 3580 3D80 6880 4F80 7780 6980 6180 6A80 6A80 6680 8180 6B2A 6B80 8A80 6B80 8080 A580 6D80 6980 7F80 6DC8 6DC8 7DC8 6E80 8C80 7E80 707E 7C7C 907E 7080 7480 7E80 7136 8580 A84B 714F 7174 8EED 7180 8280 B080 7280 8D80 BA80 7480 5280 5480 7480 6A80 6E80 7580 3C80 3E80 759D 76D7 9028 7780 5880 7C80 7880 D180 C180 78A4 934F BE4F 7984 7E83 9379 7992 73A5 84FF 7A80 9780 8380 7B80 8580 9480 7C80 7980 8180 7E80 9980 C280 7E85 86F5 B1BE 7F79 8AE5 A8EF 8081 7481 7289 8180 5B80 5280 8180 9480 BD80 81B8 7F34 965A 8280 4380 3F80 8280 6680 6380 8380 7780 8B80 84A5 7D11 87C8 8580 9E80 C680 8680 6180 8180 8683 8E7A 99A1 868E 9288 AEEA 8771 887F 95BC 8780 9280 B980 8882 9A98 C198 8980 7780 8E80 8A80 8180 9980 8C2A 7412 7E8C 8C80 7C80 7480 8C80 A480 CA80 8D80 DA80 C880 8E80 6480 5080 8F95 8F68 9966 9080 4A80 4080 9080 A080 C580 9131 982C BBE5 91A2 97C5 9ECD 9280 5280 3880 9280 AA80 CE80 9380 7400 5F80 9407 84DE 8980 9480 6A80 8680 9580 8080 8E80 9580 8280 5E80 95B6 9CFE BF4F 9693 A56C C856 9780 8580 7580 9880 AE80 D080 9884 917A 9923 9977 7A7B 7FBE 9A80 6E80 AC80 9ACC 89FF 97E6 9B06 AAE9 CB48 9B80 8980 8C80 9C72 9A72 BBCC 9CDD 9997 9B97 9DD8 A334 B3D8 9E7F B281 D27E 9F85 952E B52E A080 2680 3380 A080 5C80 3C80 A080 7480 8B80 A080 7C80 5C80 A080 8C80 6480 A0DB A799 C339 A180 8980 8D80 A27C 8E83 76A3 A285 929F 9980 A494 B78D D486 A680 7C80 B680 A6AF A150 BA50 A780 7680 7180 A822 AA40 C08A A970 B280 CB82 A9CD 8326 8180 AB80 9D80 B380 ABF6 B980 B293 AC80 7E80 5480 AC80 8680 5980 ACFB A2DD A0FA AD25 B82C D026 AE52 95BC A970 AE80 9280 8C80 AE80 9680 7880 AFB0 A8AB B78B B080 2A80 3480 B197 B1AD C3E8 B256 989B 955A B280 8A80 BE80 B68F C46D DA56 B780 8A80 5C80 B7EF A5B8 B1D7 B7F7 B8B6 C261 B980 9180 5680 B998 A349 992C BB07 A2E7 AB0C BB17 BFE1 D109 BB80 7780 4F80 BC80 3280 3680 BCCF B188 B5EE BD0C C88B DC18 BD80 9580 6C80 C085 BB82 C205 C16E AD4C 80A7 C38E C24B CC74 C680 9C80 5380 C880 3A80 3980 C880 7C80 3480 C880 8480 5880 C897 A070 9315 C9E4 B7A3 A707 CAC4 C095 C3AC CC1F C879 CD5F CC34 CE20 D89A CC8C B819 8AF9 D244 C06A BA19 D480 4280 3C80 D480 8A80 3A80 D584 C276 967C D64B C747 C2F1 D681 B478 8680 D768 D59E DB00 D880 AE80 7480 D943 BE70 B06D DA80 9C80 2C80 DBE3 D32C CB4B DC7E C78E BA7F DD81 BA80 A77D DE8F CD89 A3FC DF82 B87A 8075 E080 9880 3F80 E1A2 C6A7 9B90 E26E C634 B182 E280 A880 3280 E58E C3B3 A889 E680 5A80 4A80 EB80 B380 7180 EC80 A680 4480 EDC9 C0ED 8580 EE6C CB44 A209 F480 C080 4080 F880 B480 4A80 FA80 BE80 5A80 FC80 C880 6B80 FC80 CB80 4680 FD80 D280 5880 FE80 D280 7C80 FE80 D980 6980 FF80 E380 A080 FF80 EA80 B480 FF80 F080 C880'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(frame_at(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'snowfall')


if __name__ == '__main__':
    skies = {'snowy dusk': [(y, pk.shade('de_snowsky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
