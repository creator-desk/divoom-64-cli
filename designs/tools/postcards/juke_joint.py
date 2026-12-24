"""juke-joint: a pickup brings a guest to a small lit house in the dark Delta fields, somebody in the open door waves her in, and the truck rolls on; for 22 February 2028, on a 64x64 LED panel.

The picture. A low plank house, painted sea green a good while ago, under rusty tin with a few newer sheets. Ten coloured bulbs hang along the eaves, no two neighbours alike. The door stands open and throws gold light on the swept yard; the dancers are shadows in it, in ink and wine, and the guest keeps her cream dress, in shade against the light, so that two people never run together. A dog lies on the porch beside a chair. Behind lie bare field rows, some with rain standing in them, a dark tree line and the last band of dusk.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). An old pickup has pulled in and puts its lamps out. A dancer in the door lifts an arm and waves; the guest walks round the nose of the truck and up the steps, their hands meet, and the two dance off into the room while the next pair comes by.

How the loop closes. The pickup puts its lamps on and drives on across the yard and out on the left. Far out on the road beside the fields a pair of lamps is seen, going right; a little later a pickup turns in from the right with the next guest, its lamps sliding over the end wall and the porch, and stops where the first one stood. The bulbs dim a little one after another, once a loop; the dog's tail keeps the beat.

The face. The house stands low under a plain night sky with the light text pair; nothing changes above row 28. The art version lifts the house by eleven rows and shows the field in front of it under rain water, with door, window and bulbs standing in it upside down in broken dashes.

Facts, each from a page that was read. The Mississippi Blues Trail on a rural juke near Merigold: such jukes once dotted the fields of the Delta, the first were tenants' houses with the furniture cleared out for dancing, Christmas lights were strung across walls and ceiling. The Mississippi Encyclopedia: such lights are typical of a rural juke, and people danced to records. Wikipedia on juke joints: many had room for only a few couples; on shotgun houses: about 12 feet wide, one in Tupelo 15 feet wide and 30 long, wood frame with wood siding; on doors: 80 inches high; on the pickups of 1953 to 1956: 189.1 inches long. The health statistics centre of the CDC: women 63.5 inches tall on average, men 68.9.

Sizes, at 5.9 px to the metre by the door. Door 12 px for 2.03 m. People 10 px, 1.7 m. House 44 px from porch to back corner seen at a slant, 7.5 m, and 23 px to the ridge, 3.9 m; no page with the height of such a house was found. Pickup 28 px, 4.75 m.

Where it departs from them. The pickup stands nearer than the house and would be some 40 px long in true perspective; it is drawn at the house's scale. The door is a wide double one, 12 px or 2 m, so that a pair fits into it. The bulbs are 1 by 2 px, several times larger than life, or they would not be seen.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'juke-joint'
FRAMES, SPEED = 48, 200
META = {"title": "Juke Joint", "category": "creative",
        "description": "One small lit house in the wide dark of the Mississippi Delta: coloured bulbs under a rusty tin roof, dancers' shadows in the open door, a dog on the porch keeping the beat with its tail. An old pickup brings a guest, somebody in the door waves her in, and the truck rolls on for the next one. "
                       "#mississippi #delta #dancing #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ms_carnpurple': pk.make_ramp(['#1C0E3C', '#42206E', '#7238A8', '#A264CC', '#D2A2DE', '#F8E2EE']),
    'ms_carngreen': pk.make_ramp(['#06262C', '#0E4A40', '#1E7E4C', '#52B056', '#A6D876', '#F0F6BC']),
    'ms_carngold': pk.make_ramp(['#3C1C30', '#80481E', '#C8861C', '#F2B830', '#FFE07C', '#FFF8D0']),
    'ms_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ms_deltafield': pk.make_ramp(['#2C2034', '#54403E', '#82644A', '#B08E60', '#D8BC88', '#F6E6BE']),
    'ms_darkpine': pk.make_ramp(['#0A1A26', '#14323A', '#28504A', '#4E7658', '#92A270', '#E2DCA6']),
    'ms_nightfield': pk.make_ramp(['#0A0E24', '#141E40', '#263460', '#4A5684', '#8A8CAA', '#D8CCC4']),
    'ms_cobaltglass': pk.make_ramp(['#0C1050', '#1A2C9A', '#2E58D2', '#5E92EC', '#A8CCF8', '#F0F8F8']),
    'ms_bank': pk.make_ramp(['#241A2C', '#4C3838', '#7E6248', '#B49266', '#E0C48E', '#FCEEC4']),
    'ms_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'ms_camellia': pk.make_ramp(['#3C0A2C', '#861438', '#CC2A48', '#EE6078', '#FAAAB2', '#FFE8E2']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_dusk': pk.make_ramp(['#1A1848', '#3A2E72', '#74508E', '#C0748C', '#F0A47E', '#FFDCA4']),
    'ms_redrock': pk.make_ramp(['#3A1636', '#74283A', '#B24A34', '#DC7E48', '#F4B678', '#FFE8C0']),
    'ms_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'ms_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ms_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'ms_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ms_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ms_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ms_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ms_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ms_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ms_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ('ms_nightfield', 'ms_dusk',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version: base: the yard's row at the foot of the porch; road: the row the pickup's tyres stand on; far: the horizon; sky: (row, step) stops of the night
PLAN = {
    True: dict(base=44, road=50, far=30, sky=[(0, .9), (9, 1.6), (16, 2.6), (21, 3.8), (24, 4.8)], dusk=23),
    False: dict(base=55, road=61, far=41, sky=[(0, 1.0), (12, 1.8), (25, 3.0), (31, 4.2), (35, 5.0)], dusk=34),
}
DOOR = (8, 19)                                                                # first and last column of the open door
RUST, TREE = 22, 43                                                           # seeds of the rust on the roof and of the tree line


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- sky, fields and yard
STARS = {True: [(5, 4, 6), (13, 9, 5), (22, 3, 8), (31, 12, 5), (38, 5, 6), (45, 15, 5), (51, 3, 5), (58, 9, 8), (9, 17, 5), (18, 14, 6), (27, 17, 5), (54, 18, 6), (61, 15, 5), (36, 17, 5), (2, 12, 5), (47, 9, 5), (61, 2, 5)],
         False: [(3, 3, 6), (7, 11, 5), (4, 20, 5), (59, 5, 8), (61, 14, 5), (57, 22, 5), (62, 25, 6), (12, 2, 5), (50, 2, 5), (32, 1, 6), (8, 27, 5)]}


def land(T, art):
    P = PLAN[art]
    far, base = P['far'], P['base']
    T.put(YY < far, 'ms_nightfield', whole(np.broadcast_to(sky_steps(P['sky'], YY[:, 0])[:, None], (N, N)), 4))
    T.put((YY >= P['dusk']) & (YY < far), 'ms_dusk', whole(3.4 + .55 * (YY - P['dusk']), 4))
    for x, y, s in STARS[art]:
        T.dot(x, y, 'ms_nightfield', s + 1)
    # the far tree line, uneven, with one gap where the road goes through
    top = far - 1.6 - 2.4 * np.clip(1.5 * vn(XX, 0 * XX, 3.4, TREE) - .3, 0, 1)
    T.put((YY >= np.round(top)) & (YY <= far), 'ms_darkpine', 1.6)
    # the fields: long bare rows that run to one point on the horizon, rain standing in some of the furrows
    deep = np.maximum(YY - far, 0)
    T.put(YY > far, 'ms_deltafield', whole(1.7 + .03 * deep, 2))
    for k in range(-14, 15):
        line = along((51, far - 1.0), (51 + 5.2 * k, far + 14), .5) & (deep >= 2 + (k % 2) * 2)
        T.put(line, 'ms_deltafield', 3.0)
        if k in (-9, -2, 1, 4):                                               # rain standing in a furrow
            T.put(shifted(line, 1, 0) & (deep >= 4), 'ms_nightfield', 4.2)
    # the swept yard and the road that runs through it
    edge = base - 1.5 + 1.6 * vn(XX, 0 * XX, 7.0, 5)
    yard = (YY >= edge) & (YY <= P['road'] + (2 if art else 9))
    T.put(yard, 'ms_bank', whole(2.4 + .5 * (vn(XX / 3, YY, 2.0, 6) - .5), 2))
    for d in (-1, 1):
        T.put(yard & (YY == P['road'] + d) & (vn(XX / 4, 0 * XX, 1.0, 12 + d) > .25), 'ms_bank', 1.8)     # wheel tracks


def glow(art):
    """The light the house throws on the ground: gold out of the door, a little of all colours under the eaves."""
    base = PLAN[art]['base']
    d = YY - base + 1
    mid, half = 14, 6 + .75 * np.maximum(d, 0)
    fan = np.clip((half + 1.5 - np.abs(XX + .5 - mid)) / 3, 0, 1) * np.clip(1.1 - d / 15, 0, 1) * (d >= 0)
    soft = 1.0 * np.clip(1 - np.hypot((XX - 20) / 32, d / 11), 0, 1) * (d >= 0)
    return whole(3.6 * fan + soft, 2)


# ---- the house
BULBS = ('ms_carngold', 'ms_carnpurple', 'ms_camellia', 'ms_cobaltglass', 'ms_carngreen', 'ms_coral', 'ms_carnpurple', 'ms_carngold', 'ms_cobaltglass', 'ms_carngreen')
WALL = 'ms_seaglaze'


def house(T, art):
    """A low plank house on short piers, its porch side toward us and its gable end to the right, under rusty tin."""
    b = PLAN[art]['base']
    eave, deck, ridge = b - 17, b - 2, b - 23
    end = poly([(36, eave + 1), (41.5, ridge + 1), (46, eave - 1), (46, b - 3), (36, b)])
    T.put(end, WALL, whole(1.5 - .1 * ((YY + np.floor((XX - 36) / 3.5)) % 3 == 0) * 5, 2))
    T.put(poly([(36, b - 1), (46, b - 4), (46, b - 2.4), (36, b + 1)]), 'ms_hair', .8)
    front = box(3, eave, 36, deck - 1)
    T.put(front, WALL, whole(3.4 - .06 * (YY - eave) - .7 * ((YY - eave) % 3 == 2), 2))
    T.lift(front & (vn(XX / 5, (YY - eave) * 3.0, 1.0, 21) > .72), -.6)                # paint worn thin along the boards
    # rusty tin: sheets with seams that run down the slope
    roof = poly([(1, eave + 1), (38.6, eave + 1), (43, ridge), (6.4, ridge)])
    s = (XX + .5) + (YY + .5 - eave) * .75
    sheet = np.floor(s / 4)
    rust = vn(s, (YY - eave) * 1.5, 3.4, RUST) + .3 * (_hash(sheet, 0 * sheet, 5) - .5)
    T.put(roof, 'ms_redrock', whole(2.9 + 1.2 * (vn(s, YY - eave, 2.6, 9) - .5), 2))
    T.put(roof & (rust < .34), 'ms_tin', whole(3.2 + .8 * (vn(s, YY - eave, 2.6, 19) - .5), 2))
    T.lift(roof & (np.mod(s, 4) < 1), .9)
    T.put(roof & ~shifted(roof, 0, 1), 'ms_redrock', 5.0)
    T.put(along((43, ridge + .5), (47.4, eave - 1.2), .6), 'ms_redrock', 2.2)
    T.put(along((38.4, eave + .5), (42.6, ridge + .8), .6), 'ms_redrock', 4.0)
    T.put(box(1, eave, 38, eave), 'ms_redrock', 1.4)
    # porch: deck, piers, posts, steps
    T.put(box(2, deck, 37, deck), 'ms_haywood', 6.0)
    T.put(box(2, deck + 1, 37, deck + 1), 'ms_haywood', 2.6)
    T.put(box(3, deck + 2, 36, deck + 2), 'ms_hair', .8)
    for x in (4, 14, 24, 35):
        T.put(box(x, deck + 2, x + 1, deck + 2), 'ms_haywood', 3.4)
    for x in (3, 22, 36):
        T.put(box(x, eave + 1, x, deck - 1), 'ms_paint_cream', 4.6)
    # the window with its curtain
    T.put(box(25, eave + 4, 32, eave + 10), 'ms_paint_cream', 4.0)
    T.put(box(26, eave + 5, 31, eave + 9), 'ms_lamp', 6.0)
    T.put(box(26, eave + 5, 26, eave + 9) | box(31, eave + 5, 31, eave + 9) | box(26, eave + 5, 31, eave + 5), 'ms_lamp', 4.2)      # a plain curtain drawn aside
    # the open door
    x0, x1 = DOOR
    T.put(box(x0 - 1, deck - 13, x1 + 1, deck - 1), 'ms_paint_cream', 5.2)
    T.put(doorway(art), 'ms_lamp', whole(7.6 - .16 * np.abs(YY - (deck - 8)), 2))
    T.put(box(x0, deck - 1, x1, deck - 1), 'ms_haywood', 6.6)
    T.put(box(x0 + 1, deck + 1, x1 - 1, deck + 1), 'ms_haywood', 6.4)
    T.put(box(x0, deck + 2, x1, deck + 2), 'ms_haywood', 4.6)
    # a chair on the porch
    T.put(box(35, deck - 6, 35, deck - 1) | box(32, deck - 3, 35, deck - 3) | box(32, deck - 2, 32, deck - 1), 'ms_haywood', 6.4)


def doorway(art):
    deck = PLAN[art]['base'] - 2
    return box(DOOR[0], deck - 12, DOOR[1], deck - 1)


def bright(i, p):
    """How bright bulb i is: one after another they dim a little and come back."""
    return 7.4 - 2.6 * max(0, 1 - abs((p - 3.2 * i) % BEATS - 4) / 4)


def bulbs(T, art, p):
    """Coloured bulbs under the edge of the roof."""
    eave = PLAN[art]['base'] - 17
    for i in range(10):
        x = 2 + 4 * i
        y = eave + 1 + (1 if i % 2 else 0)
        c = BULBS[i]
        s = bright(i, p)
        T.put(box(x - 1, y, x + 1, y) & T.isa(WALL, 'ms_haywood'), c, whole(np.full((N, N), .35 * s), 2))      # its colour on the boards
        T.dot(x, y, c, s)
        T.dot(x, y + 1, c, s - 1.6)


# ---- people, ten rows high. A figure is laid out from its middle column and its feet, facing right; an arm is a chain of pixels from the shoulder, the last one the hand
LEGS = {'stand': [(-1, 3), (-1, 2), (-1, 1), (-1, 0), (1, 3), (1, 2), (1, 1), (1, 0)],
        'bend': [(-1, 3), (-2, 2), (-2, 1), (-3, 0), (1, 3), (2, 2), (1, 1), (1, 0)],
        'dip': [(-1, 3), (-1, 2), (-2, 1), (-2, 0), (1, 3), (2, 2), (2, 1), (1, 0)],
        'kick': [(0, 3), (0, 2), (-1, 1), (-1, 0), (1, 3), (2, 2), (3, 1)]}
SHOULDER = {1: (1, 6), -1: (-1, 6)}
ARM = {'low': [(2, 5), (3, 4), (4, 4), (5, 4)], 'mid': [(2, 5), (3, 5), (4, 5), (4, 6)], 'up': [(2, 6), (3, 7), (3, 8), (3, 9)],
       'wave': [(2, 6), (3, 7), (3, 8), (3, 9)], 'wag': [(2, 6), (3, 7), (4, 8), (4, 9)],
       'hang': [(2, 5), (2, 4), (2, 3), (3, 2)], 'swing': [(2, 5), (2, 4), (3, 3), (4, 3)], 'out': [(2, 5), (3, 5), (4, 6), (4, 7)], 'hip': [(2, 5), (3, 4), (2, 3)]}
REACH = {k: round(float(sum(np.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip([(1, 6)] + v, v))), 1) for k, v in ARM.items()}
assert 4.2 <= min(REACH.values()) and max(REACH.values()) <= 4.9, REACH


def figure(T, x, foot, who, legs, fore, aft, face=1, lean=0, on=None, lit=0):
    """One person; fore: the arm on the side they face, aft: the other; lean: the upper body's shift in pixels; lit: how many pixels of the dress, from the back, still have the porch's light."""
    body, skin, hair, skirt = who
    px = []
    for i, j in LEGS[legs]:
        px.append((i, j, body if not skirt else skin, -.6))
    if not skirt:
        px.append((0, 3, body, 0))
    if skirt:
        wide = 2 if legs in ('stand',) else 3
        px += [(i, 3, body, 0) for i in range(-1, 2)] + [(i, 2, body, -.3) for i in range(-wide + (legs != 'stand'), wide)]
    px += [(i, 4, body, 0) for i in (0, 1) if not skirt] + [(-1, 4, body, 0)] + ([(0, 4, body, 0)] if skirt else [])
    px += [(i + lean, j, body, 0) for j in (5, 6) for i in ((-1, 0, 1) if j == 6 or not skirt else (-1, 0))]
    head = [(-1, 9), (0, 9), (-1, 8), (0, 8), (-1, 7)] + ([(-2, 8), (-2, 7), (1, 9)] if skirt else [])
    px += [(i + lean, j, hair, 0) for i, j in head] + [(i + lean, j, skin, 0) for i, j in ((1, 8), (1, 7), (0, 7))]
    if lit:
        dress = {j: sorted(i for i, k, name, _ in px if k == j and name is body) for j in range(2, 7)}
        px += [(i, j, GUEST[0], 0) for j, row in dress.items() for i in row[:lit]]
    for how, side in ((aft, -1), (fore, 1)):
        if how:
            chain = ARM[how]
            px += [(side * i + lean, j, body if n < (1 if skirt else len(chain) - 1) else skin, 0 if n < len(chain) - 1 else 1.6) for n, (i, j) in enumerate(chain)]
    for i, j, (name, s), d in px:
        c, r = int(x + face * i), int(foot - j)
        if 0 <= c < N and 0 <= r < N and (on is None or on[r, c]):
            T.dot(c, r, name, s + d)


INK, WINE = ('ms_hair', 1.0), ('ms_camellia', 1.8)
HIM = (INK, ('ms_skin', 1.4), ('ms_hair', .3), False)                         # shadows against the light: ink and wine, so that two people never run together
HER = (WINE, ('ms_skin', 1.4), ('ms_hair', .3), True)
GUEST = (('ms_cloth_white', 6.6), ('ms_skin', 3.6), ('ms_hair', .5), True)
INSIDE = (('ms_paint_cream', 2.2), ('ms_skin', 1.4), ('ms_hair', .3), True)     # the same guest in the door: her cream dress in shade, lit along the edge toward the porch

# one couple's steps: (his column, legs, front arm, back arm, facing, lean), the same for her, about the middle of the pair
STEPS = {'hold': ((-3, 'bend', 'low', 'out', 1, 0), (4, 'dip', 'low', 'swing', -1, 0)),
         'rock': ((-3, 'dip', 'low', 'swing', 1, -1), (4, 'bend', 'low', 'out', -1, 1)),
         'under': ((-3, 'dip', 'up', 'swing', 1, 0), (3, 'bend', 'up', 'swing', -1, 0)),
         'turned': ((-3, 'bend', 'up', 'out', 1, 0), (3, 'dip', 'swing', 'up', 1, 0))}


def pair(T, art, mid, step, two=(HIM, HER), lit=0):
    foot, on = PLAN[art]['base'] - 4, doorway(art)
    for who, (dx, legs, fore, aft, face, lean) in zip(two, STEPS[step]):
        figure(T, mid + dx, foot, who, legs, fore, aft, face, lean, on, lit if who is INSIDE else 0)


# ---- the dog on the porch
DOG = [['..dd......', '.dekk.....', 'kddkdddd..', '.wwdddddt.'],
       ['..dd......', '.dekk...t.', 'kddkddddt.', '.wwddddd..']]


def dog(T, art, up):
    deck = PLAN[art]['base'] - 2
    T.sprite(DOG[up], 23, deck - 1, dict(d=('ms_dog', 6.4), e=('ms_hair', .3), k=('ms_dog', 2.4), w=('ms_dog', 8.0), t=('ms_dog', 7.0)))


# ---- the pickup: an old one of no make. p paint, P lit paint, q shade, g glass, k dark, c bumper, h hub, l headlamp, r tail lamp
TRUCK = ['..........PPPPPPP...........',
         '.........qggkggggq..........',
         '........qgggkggggq..........',
         '........qgggkggggq..........',
         '..PPPPPPPppppppppp.PPPPPPPPP',
         '.PpppppppqpppppppqqppppppppP',
         '.ppPPPPppqpppqppppqqPPPPqppq',
         'lpPppppPpqppppppppqPppppPqpr',
         'lPpkkkkpPqpppppppqPpkkkkpPqc',
         'cpkkkkkkpcccccccccpkkkkkkpk.',
         '..kkkkkk..........kkkkkk....',
         '...kkkk............kkkk.....']


def pickup(T, art, x, turn, lit):
    if x >= N or x < -28:
        return
    foot = PLAN[art]['road']
    paint = 'ms_paint_cream'
    T.sprite(TRUCK, x, foot, dict(p=(paint, 3.0), P=(paint, 4.2), q=(paint, 1.8), g=('ms_denim', 1.6), k=('ms_hair', .5), c=('ms_steel', 4.6), l=('ms_lamp', 9.6) if lit else (paint, 6.0), r=('ms_camellia', 4.6)))
    T.sprite(['.hh', 'hhs', 'hss'], x + 13, foot - 8, dict(h=('ms_hair', .5), s=('ms_skin', 3.4)), True)      # the driver
    for cx in (x + 4, x + 20):                                                # hub, and one bright nut that goes round with the wheel
        T.put(box(cx, foot - 2, cx + 1, foot - 1), 'ms_steel', 3.6)
        i, j = ((0, 0), (0, 1), (1, 1), (1, 0))[turn % 4]
        T.dot(cx + i, foot - 2 + j, 'ms_steel', 6.6)


def beams(T, art, x, power):
    """The headlamps on the dirt ahead, a long soft pool."""
    if power <= 0 or x < -20:
        return
    y = PLAN[art]['road'] - 1
    d = x - XX
    pool = np.clip(d / 4, 0, 1) * np.clip(1.15 - d / 24, 0, 1) * np.clip(1.2 - np.abs(YY - y) / (1.5 + .16 * np.maximum(d, 0)), 0, 1)
    T.lift((YY > PLAN[art]['base'] - 1), whole(3.0 * power * pool, 2))


def sweep(T, art, x, power):
    """While the pickup turns in, its lamps slide over the gable end and along the porch wall."""
    b = PLAN[art]['base']
    k = np.clip(1.1 - np.hypot((XX - x) / 6.5, (YY - b + 7) / 7), 0, 1)
    T.lift(T.isa(WALL, 'ms_haywood') & (YY < b) & (YY > b - 18), whole(2.6 * power * k, 2))


# ---- the tale, by pose
NOSE = {0: 35, 9: 34, 10: 32, 11: 29, 12: 25, 13: 20, 14: 15, 15: 10, 16: 5, 17: 0, 18: -5, 19: -10, 20: -15, 21: -20, 22: -25, 23: 99, 24: 60, 25: 55, 26: 50, 27: 45, 28: 41, 29: 38, 30: 36, 31: 35}
LAMPS = {0: .5, 1: 0, 8: .5, 9: 1, 23: 0, 24: 1}
SWEEP = {0: (30, 0), 23: (47, .4), 24: (46, .8), 25: (43, 1), 26: (39, 1), 27: (34, .8), 28: (29, .5), 29: (25, .2), 30: (25, 0)}
FAR = {0: None, 15: 63, 16: 61, 17: 59, 18: 58, 19: 57, 20: 58, 21: 60, 22: 62, 23: None}
WALK = {0: None, 1: (33, 0), 2: (31, 0), 3: (28, 0), 4: (26, 0), 5: (23, 0), 6: (21, 2), 7: (20, 4), 8: None}


def still(art):
    if art not in _STILL:
        T = Tones()
        land(T, art)
        T.lift(YY >= PLAN[art]['base'] - 1, glow(art))
        house(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def dancers(T, art, p):
    foot, on = PLAN[art]['base'] - 4, doorway(art)
    beat2 = 'dip' if p % 2 else 'bend'
    if p < 8 or p >= 29:                                                      # one of them waves the guest in, the other dances on out of sight
        q = p if p < 8 else p - 32
        sill = on | shifted(on, 1, 0) | shifted(on, -1, 0)                    # these two stand at the very front, before the frame
        if q < 2:
            figure(T, 8 if q == 1 else 10, foot, HIM, beat2, 'swing', 'hip', 1, 0, on if q == 1 else sill)
        x, legs, fore = {5: (14, beat2, 'mid'), 6: (12, beat2, 'mid'), 7: (10, 'stand', 'low')}.get(p, (16, beat2 if p % 2 else 'stand', 'wave' if p % 2 else 'wag'))
        figure(T, x, foot, HER, legs, fore, 'hang', 1, 0, sill)
    elif p < 12:                                                              # and takes her along
        pair(T, art, {8: 13, 9: 11, 10: 8, 11: 4}[p], ('hold', 'rock', 'hold', 'rock')[p - 8], (HER, INSIDE), 2 if p == 8 else 1)
    if 11 <= p < 29:                                                          # the next two come dancing by
        pair(T, art, {11: 23, 12: 20, 13: 18, 14: 16, 15: 15}.get(p, 14), ('hold', 'rock', 'hold', 'under', 'turned', 'under')[(p - 11) % 6])


def shade(T, art):
    """The dancers' shadows on the lit dirt, soft, spreading away from the door."""
    b = PLAN[art]['base']
    on = doorway(art) & T.isa('ms_hair', 'ms_camellia', 'ms_skin', 'ms_paint_cream', 'ms_cloth_white')
    d = np.maximum(YY - b, 0)
    col = np.clip(np.round(14 + (XX + .5 - 14) / (1 + .09 * d) - .5), DOOR[0], DOOR[1]).astype(int)
    thick = (on.sum(0) / 9.0)[col]
    T.lift((YY >= b) & (YY <= b + 7), whole(-2.0 * np.clip(thick, 0, 1) * np.clip(1.2 - d / 8, 0, 1), 2))


def mirror(T, art, p, nose, lit):
    """The field in front lies under rain: the sky stands in it, the dark shape of the house, and upside down the lights of the door, the window and the bulbs, broken into level dashes."""
    if not art:
        return
    w = PLAN[True]['road'] + 3                                                # the first row of water
    water = YY >= w - (vn(XX, 0 * XX, 6.0, 31) > .62)
    T.put(water, 'ms_nightfield', whole(4.0 - .14 * (YY - w), 4))
    ragged = np.floor(5 * _hash(0 * YY, YY, 3))
    dark = water & (XX > 2 + ragged % 3) & (XX < 48 - .4 * (YY - w) - ragged) & (YY >= w + 1)
    T.put(dark, 'ms_nightfield', 2.0)
    ripple = np.mod(YY - w, 3) == 2
    T.put(dark & ripple & (vn(XX / 5, YY * 3, 1.0, 4) > .55), 'ms_nightfield', 3.0)
    x0, x1 = DOOR
    seen = water & ~((XX > nose + 1) & (XX < nose + 27) & (YY < w + 4))        # the pickup stands before the foot of the door
    for k, (a, c, s) in enumerate(((0, 1, 5.2), (1, 0, 3.4), (0, 0, 5.0), (0, 1, 3.2), (1, 1, 4.6), (1, 0, 2.8))):
        T.put(seen & box(x0 + a, w + 1 + k, x1 - c, w + 1 + k), 'ms_lamp', s)
    for k, s in ((3, 3.6), (4, 2.4), (5, 3.4)):
        T.put(seen & box(26 + k % 2, w + k, 31, w + k), 'ms_lamp', s)
    for i in range(10):
        x = 2 + 4 * i
        y = w + 7 + i % 2
        T.put(water & box(x, y, x + 1, y), BULBS[i], whole(np.full((N, N), bright(i, p) - 1.8), 2))
        T.put(water & box(x - 1, y + 1, x, y + 1), BULBS[i], whole(np.full((N, N), bright(i, p) - 3.8), 2))
    if lit > 0 and 0 <= nose < N:
        T.put(box(nose, w + 1, nose + 1, w + 1) | box(nose - 1, w + 3, nose, w + 3), 'ms_lamp', 5.0 + 1.5 * lit)


def scene(p, art):
    p %= BEATS
    T = still(art)
    b = PLAN[art]['base']
    dancers(T, art, p)
    shade(T, art)
    sweep(T, art, *at_pose(SWEEP, p))
    bulbs(T, art, p)
    dog(T, art, p % 2)
    x = at_pose(FAR, p)
    if x is not None:                                                         # another pair of lamps, far out on the road
        T.put(box(x - 3, PLAN[art]['far'] + 1, x - 1, PLAN[art]['far'] + 1), 'ms_deltafield', 4.0)
        T.dot(x, PLAN[art]['far'] + 1, 'ms_lamp', 8.4)
    nose = at_pose(NOSE, p)
    beams(T, art, nose, at_pose(LAMPS, p))
    w = at_pose(WALK, p)
    if w:
        figure(T, w[0], b + 1 - w[1], GUEST, 'bend' if p % 2 else 'stand', 'low' if p == 7 else 'hang' if p % 2 else 'swing', 'swing' if p % 2 else 'hang', -1)
    pickup(T, art, nose, nose // 3, at_pose(LAMPS, p) > 0)
    mirror(T, art, p, nose, at_pose(LAMPS, p))
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'juke joint')


if __name__ == '__main__':
    skies = {'night': [(r, pk.shade('ms_nightfield', s)) for r, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
