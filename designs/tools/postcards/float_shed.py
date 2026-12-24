"""float-shed: somebody tests the rope of a giant paper fish, the jaw swings open, and the shed cat is asleep on its tongue; the Mississippi Gulf Coast, the opener of Mississippi, for 21 February 2028, on a 64x64 LED panel.

The picture. A big dark tin shed at night, two green work lamps. On a low trailer stands a huge friendly papier-mache fish with purple, green and gold scales mixed, a round eye, a soft coral lip and no teeth. A few scales near the tail are still bare paper. A painter in blue overalls stands on a stepladder at the tail and paints them; an older painter in a red shirt stands on a ladder behind the fish and paints its back fin; at the nose a woman in a teal shirt holds the rope, which runs from the lip down through a ring on the drawbar to her hands.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She steps back with the rope, the jaw swings down, and on the tongue lies a dark grey cat, asleep. It lifts its head and looks out, and both brushes stop. It thinks about it and lies down again.

How the loop closes. She steps forward again and lets the jaw up slowly over the sleeping cat, the painters go on, and the next test finds the cat where it was. Nothing is used up: the bare scales stay bare, the brushes only touch them.

The face. The same people at the same size round a longer, lower fish: its back lies from row 27 down, clock and date stand on the plain wall between the lamps with the light text pair, and nothing changes above row 28. The art version gives the fish the height of the shed, under one roof truss.

Facts, each from a page that was read. Our Mississippi Home on a Biloxi float builder: a float is built like a house on a trailer and has to be stable, a casino float takes a few months, an early float had a dragon with a moving head, floats are kept in a den. Rules of Pensacola's Grand Mardi Gras Parade: a float at most 13 feet high, 10 feet wide and 30 feet long. New Orleans Magazine: at most 18 feet high there, figures of papier-mache, fiberglass and foam on frames of wood and metal, painted by hand and with an airbrush. The Saint Louis guidelines for float builders: shapes on frames with papier-mache. OSHA 1926.1053: people face the ladder, nobody stands on a stepladder's top, it stands on level ground. The health statistics centre of the CDC: women 63.5 inches tall on average, men 68.9.

Sizes. The woman with the rope is 17 px tall; at 1.61 m that is about 10.5 px to the metre. The fish with its trailer is 50 px or 4.8 m long without the drawbar, 36 px or 3.4 m high on the face and 50 px or 4.8 m on the art version: under the 18 feet of New Orleans, over the 13 of Pensacola. The stepladder is 16 px (face) and 22 px (art), 1.5 and 2.1 m; no page with the size of a stepladder could be opened.

Where it departs from them. Heads are larger than life, over a third of a body, or they would be dots. A real float is up to twice as long; this one is short so that the whole fish stays in view. The cat is 10 px long, about twice its size. The rope's travel is shorter than the lip's. The treads of the stepladder are drawn longer than they look from the side.

Set here for the series: the ramps ms_shedwall, ms_shedfloor, ms_carnpurple, ms_carngreen, ms_carngold, ms_coral, ms_mouth, ms_papier; the light text pair on ms_shedwall; `along`, `elbow`, `turned`, `smooth`, `lamp`, `mix`, `scales`, `arm`, `hand`, `torso`, `leg`, `brush`, and the three heads.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'float-shed'
FRAMES, SPEED = 48, 200
META = {"title": "The Float Shed", "category": "creative",
        "description": "Late at night in a big shed on the Mississippi coast, painters on ladders finish a giant papier-mache fish for carnival. Somebody tests the rope, the jaw swings open, and there on the tongue lies the shed cat, fast asleep. It looks up, thinks about it and curls up again, so the jaw is let up very, very slowly. "
                       "#mardigras #mississippi #pixelart"}
# the series' text pairs: dark for grey-gold afternoons, white sand and rain light; light for night, dusk, dark pines and dim rooms
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ms_shedwall': pk.make_ramp(['#0C1626', '#18303E', '#335052', '#747660', '#C6AA70', '#FBE8B8']),
    'ms_shedfloor': pk.make_ramp(['#14162A', '#322F42', '#5C5054', '#927C68', '#CEAE80', '#F8E2B4']),
    'ms_carnpurple': pk.make_ramp(['#1C0E3C', '#42206E', '#7238A8', '#A264CC', '#D2A2DE', '#F8E2EE']),
    'ms_carngreen': pk.make_ramp(['#06262C', '#0E4A40', '#1E7E4C', '#52B056', '#A6D876', '#F0F6BC']),
    'ms_carngold': pk.make_ramp(['#3C1C30', '#80481E', '#C8861C', '#F2B830', '#FFE07C', '#FFF8D0']),
    'ms_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ms_mouth': pk.make_ramp(['#2C1230', '#5E2A40', '#9A5248', '#CC865A', '#F0BE84', '#FFEAC4']),
    'ms_papier': pk.make_ramp(['#3C3850', '#6E6674', '#A29488', '#CEBC9E', '#F0E0BC', '#FFF8E4']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'ms_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ms_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ms_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ms_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ms_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ms_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ms_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ms_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ms_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ms_barncat': pk.make_ramp(['#0A0A16', '#1C1A2A', '#38324A', '#6A6072', '#AEA09A', '#F2E6D0']),
    'ms_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('ms_shedwall',)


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


# ---- the plan of each version

# back, belly: outline of the fish as (column, row) points from the tail's root to the nose; mouth: the line of the closed lips from the hinge to the nose; jaw: lower edge of the lower jaw when it is shut;
# eye: middle and radius; ring: where the rope turns on the drawbar; lad: rows of the tread the painter on the left stands on and of the ladder's top; back_man: middle column and row of the collar of the painter behind the back
PLAN = {
    True: dict(back=[(3, 40), (9, 39.5), (14, 37), (19, 31.5), (25, 25), (31, 21), (37, 19.6), (42, 21.4), (46, 26), (48.4, 32), (49, 37)], belly=[(3, 43), (9, 44.5), (15, 48.5), (21, 52.4), (27, 53.4), (32, 51)],
               mouth=[(33.5, 36.4), (36.5, 38.8), (40.5, 39.8), (45, 39), (49, 36.4)], jaw=[(48.8, 40), (46, 44), (41, 47), (33.5, 49)], eye=(42, 28.5), gill=(37, 31),
               fin=[(22, 28), (24, 21.6), (27.4, 16.4), (31.6, 13.2), (35.6, 12.6), (37.8, 14.6), (37.6, 20.5), (30, 24)], ring=(48, 58), lad=(46, 41), back_man=(17, 26), wall=2.4),
    False: dict(back=[(3, 45.6), (9, 45.2), (14, 43.6), (19, 40), (25, 35.6), (31, 32.6), (37, 31.4), (42, 32), (46, 34.8), (48.4, 38.6), (49, 41.8)], belly=[(3, 48), (9, 49), (15, 51), (21, 53), (27, 53.6), (32, 52.6)],
                mouth=[(33.5, 41.6), (36.5, 43.6), (40.5, 44.4), (45, 43.8), (49, 41.8)], jaw=[(48.8, 45), (46, 48), (41, 50.4), (33.5, 51.6)], eye=(42, 36), gill=(37, 31),
                fin=[(25, 37), (26.8, 32.4), (29.6, 29), (33, 27.2), (36, 27.2), (37.6, 28.8), (37.4, 32), (31, 34.6)], ring=(48, 59), lad=(52, 47), back_man=(19, 34), wall=2.2),
}
FLOOR = 55                                                                    # row where wall and floor meet
FEET = 62


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B, on=None):
    """Lay the painted pixels of B over T, keeping ramp and step."""
    m = B.step >= 0 if on is None else (B.step >= 0) & on
    for i, n in enumerate(B.names):
        k = m & (B.name == i)
        if k.any():
            T.put(k, n, B.step)


def along(a, b, r, tip=None):
    """The pixels within r of the line from a to b; tip: the radius at b, when it tapers."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= (r if tip is None else r + (tip - r) * t)


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def disc(x, y, a, b):
    return ((XX + .5 - x) / a) ** 2 + ((YY + .5 - y) / b) ** 2 <= 1


def turned(pts, about, angle):
    """Points turned about a hinge by an angle in degrees, clockwise on the panel."""
    c, s = np.cos(np.radians(angle)), np.sin(np.radians(angle))
    return [(about[0] + (x - about[0]) * c - (y - about[1]) * s, about[1] + (x - about[0]) * s + (y - about[1]) * c) for x, y in pts]


def smooth(pts, n=6):
    """More points on a soft curve through the given ones."""
    P = [pts[0], *pts, pts[-1]]
    out = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for t in np.arange(n) / n:
            out.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t ** 2 + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return out + [pts[-1]]


# ---- the shed
LAMPS = {True: [(9.5, 12), (54.5, 12)], False: [(4.5, 12), (59.5, 12)]}


def lamp(T, x, y, top):
    """A tin shade on a cord with the bulb's light under it."""
    c = int(x)
    T.put(box(c, top + 1, c, y - 3), 'ms_shedwall', .4)
    T.sprite(['..dd...', '.dDDd..', 'dDDDDd.'], c - 2, y - 1, dict(d=('ms_carngreen', 1.6), D=('ms_carngreen', 3.0)))
    T.sprite(['LwwwL.', '.LLL..'], c - 2, y + 1, dict(w=('ms_lamp', 10), L=('ms_lamp', 8.2)))


def shed(T, art):
    W = PLAN[art]['wall']
    T.put(YY < FLOOR, 'ms_shedwall', W)
    ribs = (XX % 4 == 1) & (YY < FLOOR) & ((YY > 27) | art)
    glow = np.zeros((N, N))
    for x, y in LAMPS[art]:
        d = np.hypot((XX + .5 - x) / 1.0, (YY - y) / 1.7)
        glow += np.where(YY >= y - 1, 3.4 * np.clip(1 - d / 17, 0, 1) ** 1.3, 1.2 * np.clip(1 - d / 8, 0, 1))
    if not art:
        glow *= np.maximum(np.clip((np.abs(XX - 31.5) - 24) / 5, 0, 1), np.clip((YY - 27) / 9, 0, 1))
    T.lift(YY < FLOOR, whole(glow, 4))
    T.lift(ribs, -.4)
    T.put((YY >= FLOOR), 'ms_shedfloor', whole(3.6 + 1.2 * np.clip(1 - np.abs(XX - 31.5) / 40, 0, 1) + .5 * (vn(XX / 5, YY / 1.3, 1.0, 4) - .5), 2))
    T.put(YY == FLOOR, 'ms_shedfloor', 1.6)
    if art:                                                                   # the roof: one truss of triangles, the same on both sides of the middle
        T.put(YY < 8, 'ms_shedwall', 1.0)
        for k in range(-4, 5):
            for a, b in (((32 + 14 * k, 7), (39 + 14 * k, 1)), ((39 + 14 * k, 1), (46 + 14 * k, 7))):
                T.put(along(a, b, .7), 'ms_shedwall', 3.0)
        T.put(box(0, 0, 63, 0), 'ms_shedwall', 3.4)
        T.put(box(0, 7, 63, 7), 'ms_shedwall', 4.0)
        T.put(box(0, 8, 63, 8), 'ms_shedwall', .8)
    else:
        T.put(box(0, 0, 63, 1), 'ms_shedwall', 1.0)
        T.put(box(0, 2, 63, 2), 'ms_shedwall', 3.6)
        T.put(box(0, 3, 63, 3), 'ms_shedwall', 1.2)
    for x, y in LAMPS[art]:
        lamp(T, x, y, 8 if art else 3)


# ---- the fish
PAINTS = ('ms_carnpurple', 'ms_carngreen', 'ms_carngold')
TONE = {'ms_carnpurple': 5.2, 'ms_carngreen': 5.0, 'ms_carngold': 5.2, 'ms_papier': 6.4}
OPEN = 42.0                                                                   # degrees the jaw swings


def mix(seed=0):
    """A paint for every scale, drawn from a fixed table so that no bands form; where it can, no scale matches the ones it touches."""
    out = {}
    for i in range(20):
        for j in range(-2, 24):
            near = [out.get(q) for q in ((i - 1, j), (i, j - 1), (i - 1, j + (1 if i % 2 else -1)))]
            few = min(near.count(c) for c in PAINTS)
            ways = [c for c in PAINTS if near.count(c) == few]
            out[i, j] = ways[int(_hash(i, j, seed) * len(ways))]
    return out


def alike(m):
    """How many scales in the part one sees touch one of their own colour, and how many stand two apart in a column or a slanting row in one colour."""
    see = [(i, j) for i in range(2, 11) for j in range(6, 17)]
    touch = sum(m[i, j] in (m[i, j - 1], m[i - 1, j], m[i - 1, j + (1 if i % 2 else -1)]) for i, j in see)
    return 3 * touch + sum((m[i, j] == m[i, j - 2]) + (m[i, j] == m[i - 2, j - 1]) + (m[i, j] == m[i - 2, j + 1]) for i, j in see)


MIX = min((mix(k) for k in range(200)), key=alike)
BARE = {True: {(4, 12), (4, 11), (5, 11)}, False: {(4, 14), (4, 13), (5, 13)}}                   # scales still bare paper, by (row of columns, scale)


def scales(T, art, body):
    """Overlapping scales, their free edge toward the tail: each a round plate with a light rim."""
    P = PLAN[art]
    top = np.interp(XX[0], *zip(*P['back']))[None, :]
    low = np.interp(XX[0], *zip(*P['belly']))[None, :]
    form = np.clip((YY - top) / np.maximum(low - top, 1), 0, 1)
    light = 1.5 - 3.0 * form ** 1.2
    for i in range(20):                                                       # from the tail to the head: each column lies over the one behind it
        cx = 3.5 + 3.5 * i
        for j in range(24):
            cy = 4 * j + (2 if i % 2 else 0) - 12
            if not (0 <= cy < N and cx < 42):
                continue
            on = body & disc(cx + 1.4, cy, 3.4, 2.5)
            if not on.any():
                continue
            c = 'ms_papier' if (i, j) in BARE[art] else MIX[i, j]
            T.put(on, c, whole(TONE[c] + light - .6, 2))
            rim = on & ~disc(cx + 2.3, cy, 3.4, 2.7)
            T.put(rim, c, whole(TONE[c] + light + 1.7, 2))


def tail(T, art):
    P = PLAN[art]
    r = P['back'][0][1] + 1.5
    up, dn = (10.5, 9.5) if art else (8.0, 6.6)
    fan = poly(smooth([(9, r - 1.6), (5, r - 4.5), (3, r - up * .8), (0, r - up), (-3, r - up), (-3, r + dn), (0, r + dn), (3, r + dn * .7), (5, r + 3.4), (9, r + 2)]))
    fan &= ~disc(-2.5, r, 3.2, 2.2)
    T.put(fan, 'ms_carngold', whole(5.4 - .16 * (YY - r + 6), 2))
    ang = np.arctan2(YY + .5 - r, 10 - XX)
    T.put(fan & (np.mod(ang * 4.2 + .3, 1) < .34), 'ms_carnpurple', 4.4)
    T.put(fan & ~shifted(fan, 0, 1), 'ms_carngold', 7.4)


def fish(T, art, jaw, cat):
    """The whole fish; jaw: 0 shut to 1 open; cat: None, or how the cat lies."""
    P = PLAN[art]
    H = P['mouth'][0]
    lips = smooth(P['mouth'])
    # dorsal fin, behind the back
    fin = poly(smooth(P['fin']) + [P['fin'][-1]])
    T.put(fin, 'ms_carngreen', whole(4.6 + .5 * ((XX + .5 * YY) % 4 < 1.4), 2))
    T.put(fin & (np.mod(XX + .45 * YY, 4) < 1), 'ms_carngold', 5.6)
    T.put(fin & ~shifted(fin, 0, 1), 'ms_carngold', 7.0)
    # the lower jaw swings on its hinge; between the lips the lined inside
    a = OPEN * jaw
    low_lip = turned([(x, y + 1.6 * np.sin(np.pi * (x - H[0]) / 15.5)) for x, y in lips], H, a)
    chin = turned([P['mouth'][-1], *P['jaw']], H, a)
    if jaw > .02:
        f, g = lips[-1], low_lip[-1]
        deep = ((f[0] + g[0]) / 2 - 2.0, (f[1] + g[1]) / 2)
        inside = poly(lips + smooth([f, deep, g])[1:] + low_lip[::-1])
        T.put(inside, 'ms_mouth', whole(np.clip(5.0 + .2 * (XX - H[0]), 5, 7), 2))
        if cat and jaw > .15:                                                 # through the last slit it would be a speck
            lay_cat(T, art, cat, low_lip)
    J = poly(low_lip + smooth(chin)[1:] + [H])
    T.put(J, 'ms_carngold', whole(np.clip(5.0 - .28 * (YY - np.interp(XX, *zip(*sorted(low_lip)))), 2.8, 6), 2))
    soft = np.zeros((N, N), bool)
    for u, v in zip(low_lip[1:], low_lip[2:]):
        soft |= along(u, v, .95)
    T.put(soft & ~(poly(lips + smooth([lips[-1], (lips[-1][0] - 1, 12), H])) if jaw > .02 else np.zeros((N, N), bool)), 'ms_coral', 4.4)
    # body
    body = poly(smooth(P['back']) + lips[::-1] + smooth(P['belly'])[::-1])
    T.put(body, 'ms_carngold', 4.6)
    scales(T, art, body)
    # the head: one gold mask from the gill cover to the nose
    top = np.interp(XX[0], *zip(*P['back']))[None, :]
    g0, g1 = P['gill']
    v = np.clip((YY - P['back'][6][1]) / (H[1] - P['back'][6][1]), 0, 1)
    head = body & (XX + .5 > np.where(YY > H[1] + 1, 33.0, g0 + (g1 - g0) * v ** 1.6))
    T.put(head, 'ms_carngold', whole(np.clip(7.0 - .17 * (YY - top) - .05 * np.abs(XX - 42), 4.4, 7.2), 2))
    T.put(head & ~shifted(head, 1, 0) & (YY > top + 1), 'ms_carngold', 2.8)
    T.put(body & ~shifted(body, 0, 1), 'ms_carngold', 8.0)
    # upper lip and the corner of the smile
    soft = np.zeros((N, N), bool)
    for u, v in zip(lips, lips[1:]):
        soft |= along(u, v, .95)
    T.put(soft & (jaw > .02 or YY < 99), 'ms_coral', 5.4)
    seen = np.zeros((N, N), bool)
    if jaw > .02:
        seen = inside & np.isin(T.name, [T.names.index(n) for n in ('ms_mouth', 'ms_barncat') if n in T.names])
    tall = seen.sum(0)[seen.any(0)]
    if jaw <= .02 or tall.size < 4:                                           # shut, or as good as shut: the line between closed lips
        T.put(seen, 'ms_coral', 4.4)
        for u, v in zip(lips[2:], lips[3:]):
            T.put(along((u[0], u[1] + .9), (v[0], v[1] + .9), .5), 'ms_coral', 2.0)
    elif np.median(tall) <= 1:                                                # a slit of one row: one even dark line, nothing of the lining or the cat
        T.put(seen, 'ms_coral', 4.4)
        cols = np.flatnonzero(seen.any(0))
        rows = np.interp(np.arange(cols[0], cols[-1] + 1), cols, [np.flatnonzero(seen[:, c])[-1] for c in cols])
        for c, r in zip(range(cols[0], cols[-1] + 1), rows):
            T.put(box(c, int(r + .5), c, int(r + .5)), 'ms_coral', 2.0)
    # a round cheek, the nostril, the eye
    T.put(disc(H[0] + 1.6, H[1] - 2.6, 2.4, 1.7), 'ms_coral', 5.8)
    ex, ey = P['eye']
    er = 4.2 if art else 3.3
    T.put(disc(ex, ey, er + .9, er + .9), 'ms_carnpurple', 3.4)
    T.put(disc(ex, ey, er, er), 'ms_cloth_white', 8.6)
    dn = 1 if jaw > .5 else 0                                                 # it looks down at what lies on its tongue
    T.sprite(['.kkk.', 'kwwkk', 'kwwkk', 'kkkkk', '.kkk.'] if art else ['.kk.', 'kwkk', 'kkkk', '.kk.'], int(ex) - (2 if art else 1) - (0 if art else 1) + 1 - dn, int(ey) + (2 if art else 2) + dn - (0 if art else 1), dict(k=('ms_hair', .3), w=('ms_cloth_white', 10)))
    # breast fin
    fx, fy = (30, 44.5) if art else (30, 47.4)
    F = poly(smooth([(fx + 1, fy - 1.6), (fx - 3, fy - 1.2), (fx - 7, fy + 1.2), (fx - 6.4, fy + 3), (fx - 4, fy + 3.8), (fx, fy + 2)]) + [(fx + 1, fy - 2)])
    T.put(shifted(F, 0, 1) & body, 'ms_carnpurple', 1.6)
    T.put(F, 'ms_carngold', whole(5.8 - .4 * (YY - fy), 2))
    T.put(F & (np.mod((YY + .5 - fy) * 9 / np.maximum(fx + 6 - XX, 3), 2.6) < 1), 'ms_carnpurple', 4.6)
    T.put(F & ~shifted(F, 0, 1), 'ms_carngold', 7.6)
    return low_lip[-1]


# ---- the shed cat: grey and cream, small. c coat, C lit coat, w cream, e ear and eye, p pink
CATS = {'sleep': ['.....c..c.',
                  '.CCCCcccc.',
                  'cCCCCkcckc',
                  'cccccccccc'],
        'wake': ['....c....c',
                 '....cccccc',
                 '.CCCcgccgc',
                 'cCCCccwwcc',
                 'cccccccccc'],
        'look': ['....c....c',
                 '....cccccc',
                 '....cgccgc',
                 '.CCCcccccc',
                 'cCCCCcwwc.',
                 'ccccccccc.']}
CAT = dict(c=('ms_barncat', 4.2), C=('ms_barncat', 5.6), k=('ms_barncat', 1.0), w=('ms_barncat', 7.0), g=('ms_carngreen', 8.4))


def lay_cat(T, art, how, low_lip):
    """The cat on the tongue near the hinge: it goes down with the jaw."""
    x = 34
    foot = np.interp(x + 4, *zip(*sorted(low_lip)))
    T.sprite(CATS[how], x, int(round(foot)) - 1, CAT)


def wagon(T, art):
    """The low trailer the fish stands on: a plain skirt, small wheels, and the drawbar with the ring the rope runs through."""
    rx, ry = PLAN[art]['ring']
    T.put(box(35, 57, rx, 57), 'ms_steel', 5.0)
    T.put(box(35, 58, rx - 1, 58), 'ms_steel', 2.0)
    T.put(box(44, 59, 44, 60), 'ms_steel', 3.0)
    T.put(disc(44.5, 61.4, 1.5, 1.5), 'ms_steel', 1.0)
    T.put(box(9, 60, 38, 61), 'ms_shedfloor', 1.4)
    for x in (16, 32):
        T.put(disc(x, 60, 2.9, 2.9), 'ms_hair', .8)
        T.put(disc(x, 60, 1.2, 1.2), 'ms_steel', 4.6)
    T.put(box(17, 51, 20, 54) | box(27, 51, 30, 54), 'ms_haywood', 3.4)
    T.put(box(9, 54, 37, 54), 'ms_carnpurple', 6.0)
    T.put(box(9, 55, 37, 58), 'ms_carnpurple', whole(3.0 - .4 * (YY - 55) + .5 * (XX % 4 == 0), 2))
    for x, c in ((23, 'ms_carngreen'), (27, 'ms_coral')):                       # two tins of paint on the floor
        T.put(box(x, 61, x + 2, 63), 'ms_steel', 5.6)
        T.put(box(x, 61, x + 2, 61), c, 6.0)



# ---- the people. Letters: h hair, H lit hair, s skin, n nose, m mouth, e eye
def ink(skin, hair):
    return dict(h=('ms_hair', hair), H=('ms_hair', hair + 1.2), s=('ms_skin', skin), n=('ms_skin', skin + .7), m=('ms_skin', skin - .9), e=('ms_hair', 0))


CURLS = ['.hhhh..',
         'hhHHhh.',
         'hhhhss.',
         'hhsses.',
         'hhssssn',
         '.hsmms.',
         '..ssss.']
TIED = ['..hhhh..',
        '.hhHHhh.',
        '.hhhhss.',
        'hhhsses.',
        'hhhssssn',
        'h..smms.',
        'h..ssss.']
GREY = ['..hhh..',
        '.hHHhh.',
        'hhhhss.',
        'hhsses.',
        '.hssssn',
        '..smms.',
        '..ssss.']
PAINTER, TESTER, ELDER = ink(3.5, .4), ink(5.6, .3), ink(6.0, 7.4)
BONE = 3.3
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def arm(T, who, a, c, side, cloth, skin, dim=0.0, long=False):
    """An arm of two bones of one length: a sleeve to the elbow or, when long, to the wrist, and a hand a pixel wider than the wrist."""
    e = elbow(a, c, BONE, side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    T.put(along(e, (e[0] + .8 * (c[0] - e[0]), e[1] + .8 * (c[1] - e[1])), .62), *((cloth[0], cloth[1] - .6 - dim) if long else ('ms_skin', skin - .1 - dim)))
    T.put(along(a, e, .85), cloth[0], cloth[1] - dim)
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    T.put(box(x, y, x + 1, y), 'ms_skin', skin + .5 - dim)
    return e


def hand(T, c, skin):
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    T.put(box(x, y, x + 1, y), 'ms_skin', skin + .5)


def torso(T, hip, neck, cloth, half=2.2):
    on = along(hip, neck, half - .3, half) & (YY + .5 >= neck[1] - .6) & (YY + .5 <= hip[1] + 1.2)
    T.put(on, cloth[0], cloth[1])
    T.put(on & ~shifted(on, 0, 1), cloth[0], cloth[1] + 1.2)
    return on


def leg(T, hip, knee, foot, tone, face):
    T.put(along(hip, knee, 1.0) | along(knee, (foot[0], foot[1] - 1.0), .85), 'ms_denim', tone)
    x, y = int(np.floor(foot[0])), int(np.floor(foot[1]))
    T.put(box(min(x, x + face), y, max(x, x + face), y), 'ms_hair', 1.2)


def brush(T, hand, tip, paint):
    """A short brush: pale handle, tin band, a wet tip in the colour in use."""
    T.put(along(hand, tip, .5), 'ms_haywood', 7.0)
    x, y = int(np.floor(tip[0])), int(np.floor(tip[1]))
    T.put(box(x, y, x + 1, y), paint, 6.6)


SHIRT, OVERALL = ('ms_paint_cream', 8.4), ('ms_denim', 4.2)


def ladder_painter(T, art, does):
    """The painter on the stepladder at the left: she stands on a tread and paints the last bare scales."""
    tread, top = PLAN[art]['lad']
    ax = 13.6                                                                 # the ladder's top cap
    slope = (ax - 3.5) / (FEET - top)
    T.put(along((ax, top), (18.6, FEET - .3), .55), 'ms_haywood', 4.4)
    T.put(along((ax - .4, top), (3.0, FEET - .3), .6), 'ms_haywood', 7.0)
    for y in range(tread, FEET - 1, 4):
        x = ax - .4 - slope * (y - top)
        T.put(box(round(x) - 1, y, round(x) + 2, y), 'ms_haywood', 8.4)
    T.put(box(12, top - 1, 15, top - 1), 'ms_haywood', 8.0)
    T.put(box(12, top - 4, 14, top - 2), 'ms_steel', 1.6)                     # her tin: dark, so that the arm over it stands out
    T.put(box(12, top - 4, 14, top - 4), 'ms_carngold', 5.0)
    hip, neck = (7.6, tread - 4.6), (8.0, tread - 9.4)
    s = (neck[0] - .2, neck[1] + 1.0)
    arm(T, 'painter', (s[0] + 1.0, s[1] + .4), (11.4, top + 2.2), -1, (SHIRT[0], SHIRT[1] - 4.6), PAINTER['s'][1], .8, True)
    leg(T, (hip[0] - .6, hip[1]), (hip[0] - .8, hip[1] + 2.2), (hip[0] - 1.2, tread - .5), 2.4, 1)
    leg(T, (hip[0] + .8, hip[1]), (hip[0] + 1.6, hip[1] + 2.2), (hip[0] + 1.0, tread - .5), 3.4, 1)
    torso(T, hip, neck, OVERALL)
    T.sprite(CURLS, round(neck[0]) - 4, int(neck[1]) - 1, PAINTER)
    hand = (s[0] + does['hand'][0], s[1] + does['hand'][1])
    e = arm(T, 'painter', s, hand, -1, SHIRT, PAINTER['s'][1], 0, True)
    on = along(s, e, .85) | along(e, hand, .62)
    T.put((shifted(on, 0, 1) | shifted(on, 1, 0)) & ~on & (XX > 9), 'ms_denim', 1.4)      # a dark edge under the pale sleeve parts it from the scales
    brush(T, hand, (hand[0] + does['tip'][0], hand[1] + does['tip'][1]), 'ms_carngold')
    x, y = int(np.floor(hand[0])), int(np.floor(hand[1]))
    T.put(box(x, y, x + 1, y + 1), 'ms_skin', PAINTER['s'][1] + .7)           # the hand, a row wider than the wrist


def back_painter(T, art):
    """The older painter on a ladder behind the fish: from the chest up he stands over its back and paints the back fin."""
    x, y = PLAN[art]['back_man']
    T.put(box(x - 5, y - 6, x - 5, y + 15), 'ms_haywood', 5.6)
    T.put(box(x - 5, y + 5, x - 2, y + 5), 'ms_haywood', 6.4)                 # a rung only below the shoulder: at his head it would be a handle on it
    neck = (x, y)
    T.put(along((x - .2, y + 5), (x - 1.4, y + 15), 1.9), 'ms_denim', 2.6)
    torso(T, (x - .2, y + 5), neck, ('ms_cloth_red', 5.0))
    T.sprite(GREY, x - 3, int(y) - 1, ELDER)
    arm(T, 'elder', (x - 1.4, y + 1.6), (x - 5.4, y + 1.6), -1, ('ms_cloth_red', 4.6), ELDER['s'][1], .4, True)


def over_the_back(T, art, does):
    """His near arm comes over the fish's back, brush in hand."""
    x, y = PLAN[art]['back_man']
    s = (x + .6, y + 1.2)
    hand = (s[0] + does['hand'][0], s[1] + does['hand'][1])
    brush(T, hand, (hand[0] + does['tip'][0], hand[1] + does['tip'][1]), 'ms_carngreen')
    arm(T, 'elder', s, hand, 1, ('ms_cloth_red', 6.2), ELDER['s'][1], 0, True)


COAT = ('ms_cloth_teal', 5.0)


def rope_tester(T, art, back, lip):
    """The one who tests the rope: with her weight she hauls it back through the ring; back: 0 at the start to 1 when the jaw is open."""
    hx = 55.8 + 2.4 * back
    hip = (hx, FEET - 5.4)
    neck = (hx - .8 + 2.6 * back, FEET - 10.0)
    rx, ry = PLAN[art]['ring']
    s = (neck[0] - .4, neck[1] + 1.2)
    fore = (np.floor(s[0] - 5.0 + .2 * back) + .5, np.floor(s[1] + 2.0) + .5)      # hands stand on whole pixels, so that they do not tremble
    rear = (np.floor(s[0] - 2.0) + .5, np.floor(s[1] + 1.0) + .5)
    # the rope: from the lip down to the ring, up to her hands, and its loose end on the floor
    R = along((lip[0] - .6, lip[1] + 1), (rx + .5, ry - .5), .55)
    T.put(R, 'ms_straw', 6.4)
    arm(T, 'tester', (s[0] + .4, s[1]), fore, -1, COAT, TESTER['s'][1], .8, True)
    leg(T, (hip[0] + .7, hip[1]), (hip[0] + 1.0, hip[1] + 2.2), (hip[0] + 2.0 - .8 * back, FEET - .5), 2.6, -1)
    leg(T, (hip[0] - .7, hip[1]), (hip[0] - 1.4 - .4 * back, hip[1] + 2.2), (hip[0] - 1.6 - 2.0 * back, FEET - .5), 3.6, -1)
    torso(T, hip, neck, COAT)
    T.sprite(TIED, round(neck[0]) - 4, int(neck[1]) - 1, TESTER, True)
    T.put(along((rx + .5, ry - .5), fore, .55), 'ms_straw', 7.4)
    T.put(along(fore, rear, .5), 'ms_straw', 7.0)
    T.put(box(rx - 1, ry - 2, rx + 1, ry), 'ms_steel', 6.4)
    T.dot(rx, ry - 1, 'ms_steel', 1.0)
    arm(T, 'tester', (s[0] + 1.0, s[1] + .2), rear, -1, (COAT[0], 6.4), TESTER['s'][1], 0, True)
    hand(T, fore, TESTER['s'][1])


# ---- the tale, by pose
JAW = {0: 1, 9: .92, 10: .82, 11: .7, 12: .58, 13: .46, 14: .34, 15: .22, 16: .1, 17: 0, 22: .1, 23: .25, 24: .42, 25: .6, 26: .78, 27: .92, 28: 1}
CAT_IS = {0: 'look', 5: 'wake', 6: 'sleep', 30: 'wake', 31: 'look'}
DAB = {'rest': dict(hand=(5.4, .2), tip=(2.4, -1.6)), 'dab': dict(hand=(6.0, -.4), tip=(3.0, -1.0)), 'stop': dict(hand=(5.2, 1.0), tip=(1.6, -2.8))}
SHE = {0: 'stop', 11: 'rest', 16: 'dab', 17: 'rest', 18: 'dab', 20: 'rest', 21: 'dab', 22: 'rest', 26: 'stop'}
FINS = {True: {'rest': dict(hand=(5.4, -1.6), tip=(2.0, -1.8)), 'dab': dict(hand=(5.8, -2.8), tip=(2.2, -1.6)), 'stop': dict(hand=(5.4, -.8), tip=(1.6, -2.2))},
        False: {'rest': dict(hand=(5.6, -1.2), tip=(2.4, -1.2)), 'dab': dict(hand=(5.9, -2.4), tip=(2.4, -1.4)), 'stop': dict(hand=(5.6, -.4), tip=(1.8, -2.0))}}
HE = {0: 'stop', 12: 'rest', 15: 'dab', 17: 'rest', 19: 'dab', 21: 'rest', 25: 'stop'}


def still(art):
    if art not in _STILL:
        T = Tones()
        shed(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art)
    jaw = at_pose(JAW, p)
    tail(T, art)
    back_painter(T, art)
    wagon(T, art)
    lip = fish(T, art, jaw, at_pose(CAT_IS, p))
    over_the_back(T, art, FINS[art][at_pose(HE, p)])
    ladder_painter(T, art, DAB[at_pose(SHE, p)])
    rope_tester(T, art, jaw, lip)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'float shed')


if __name__ == '__main__':
    walls = {'shed wall': [(0, pk.shade('ms_shedwall', PLAN[False]['wall'])), (25, pk.shade('ms_shedwall', PLAN[False]['wall']))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
