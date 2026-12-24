"""sealift-day: a cargo barge lies on a gravel beach in Nunavut with its ramp down while two yellow loaders bring crates ashore below a bright little town, for the Nunavut series on a 64x64 LED panel.

The picture. An August morning, the sun low and far out on the left. A flat rust-red steel barge lies with its nose on the gravel, its deck level and its ramp down on the stones, carrying plain containers and a long crate in green, orange, blue and wood. A big-wheeled yellow
loader with forks stands on the ramp with a cream crate. By the ramp is a small pile of unlike crates; two more stand near us on the left. Two children on a flat rock, one pointing and one waving, and a grown-up beside them watch from a safe distance. Behind, five boxy houses
stand on a low bare brown shore, and a cargo ship with two slanting deck cranes lies at anchor. The place, the boats and the machines are invented; nothing carries a sign, and there is no tree.

Scale. At the barge a pixel is about 28 cm (3.6 px a metre): the loader is 11 px high (3 m) on wheels of 1.4 m, a crate 1.6 m, a container 2.5 m high, the side of the barge 1.4 m. At the pile it would be 4.2 px a metre, at the watchers about 5.4: a grown-up is 11 px with the hair,
a child of 1.4 m 8 px.

The story, once a loop (48 frames at 200 ms). The loader backs down the ramp with its crate, swings on to the lane nearer us, rolls up to the pile and sets the crate on it. It backs away, climbs the empty ramp and drives along the deck until its forks are behind the orange container.
Meanwhile a second loader comes in from the left, takes the crate off the pile and backs away up the beach, out of the picture. The first comes back from behind the container with another crate and stops on the ramp, where the loop began. So the pile, the barge and the
picture hold the same crates at the end as at the start. The first loader moves on even frames and the second on odd ones. The watchers' heads follow the first loader; small waves lap at the gravel twice a loop.

The face. The horizon is lower and the ship smaller and farther off, clear of the date. Nothing at x 10-54 above row 28 changes.

Helpers others may want: loader (a machine on any two wheel rows, its load always level), crate, box (a container), SHIP and SHIP_FAR, KID, GROWN and figure (watchers with a raised arm), shade (long shadows and wheel tracks on gravel), rock."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sealift-day'
FRAMES, SPEED = 48, 200
META = {"title": "Sealift Day", "category": "creative",
        "description": "Sealift day in Nunavut: a cargo barge lies with its ramp on a gravel beach below a bright little town, yellow loaders carry the crates ashore, children watch and wave, and the ship waits at anchor. #nunavut #sealift #pixelart"}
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
    # banded cliff rock: violet (0-1), maroon grey (2-3), russet (4-5), ochre (6-7), buff (8-10)
    'nu_cliff': pk.make_ramp(['#231F4C', '#4A3C62', '#7E5A66', '#B48464', '#E4B884', '#FFE8BE']),
    # gravel beach and pitch: violet grey (0-2), mauve (3-4), stone (5-6), sand (7-8), cream (9-10)
    'nu_gravel': pk.make_ramp(['#33365F', '#5E5A7E', '#8E8292', '#BCA69C', '#E6CDA8', '#FFF0CE']),
    # tundra in rust, lichen, iron stone: plum (0-1), brown red (2-3), rust (4-5), orange (6-7), peach (8-10)
    'nu_rust': pk.make_ramp(['#30183E', '#6A3042', '#A85038', '#DA8044', '#F8B880', '#FFE6C2']),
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
    # canvas tent, sailcloth: violet shade (0-1), mauve (2-3), tan (4-5), canvas (6-7), cream (8-10)
    'nu_canvas': pk.make_ramp(['#4A4678', '#867A9A', '#C0A69C', '#EAD0A6', '#FFECC6', '#FFFBEC']),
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
})
FINE = ('nu_day',)          # ramps laid in quarter steps; the others in half steps


# ---- the opener's helpers, and Iqaluit's house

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


# ---- the loader, seen from the side and going to the right: a big-wheeled machine with forks. Y sunny yellow, y yellow, o shade, r roof, W dark glass, w its glint, s and h the driver's face and cap, g the slots of the engine's cover, K tyre, k its lit edge, H hub

BODY = ['......rrrrrrr......',
        '......yWWWWwy......',
        '......yWWhhWy......',
        '.YYYYYyWWssWy......',
        'YygygyyWWWWWy......',
        'YygygyyyyyyyyY.....',
        'oyyyyyyyyyyyyy.....',
        'ooo...ooooooo......']
WHEEL = ['.kkK.', 'kKKKK', 'KKHHK', 'KKHHK', '.KKK.']
REAR, FRONT = 1, 12                   # the first columns of its wheels
LOAD = 19                             # the column at which what it carries begins

BIG = ['LLLLLLLLLl', 'CCCCCCCCCc', 'SSSSSSSSSs', 'CCCCCCCCCc', 'CCCCCCCCCc', 'SSSSSSSSSs', 'CCCCCCCCCc', 'CCCCCCCCCc', 'kk..kkk.kk']
CRATE = ['LLLLLl', 'CCCCCc', 'SSSSSs', 'CCCCCc', 'SSSSSs', 'k.kk.k']


def crate(T, x, foot, ramp='nu_canvas', light=0.0, rows=CRATE):
    """A plain crate with level slats on two bearers, its lowest row on `foot`."""
    T.sprite(rows, x, foot, dict(L=(ramp, 8.6), l=(ramp, 6.4), C=(ramp, 7.2), S=(ramp, 4.4), s=(ramp, 2.4), c=(ramp, 4.8), k=('nu_steel', 1.2)), light=light)


def loader(T, x, rear, front, lift, load=False):
    """One loader: x its left column; rear and front the rows its two pairs of wheels stand on; lift the rows its forks are above the front wheels' ground; load: a crate on the forks, always level."""
    ink = dict(Y=('nu_house_yellow', 7.4), y=('nu_house_yellow', 6.0), o=('nu_house_yellow', 3.4), r=('nu_house_yellow', 8.2), W=('nu_steel', 1.6), w=('nu_steel', 5.4), s=('nu_skin', 5.6), h=('nu_white', 6.6), g=('nu_house_yellow', 3.2),
               K=('nu_steel', 1.0), k=('nu_steel', 3.0), H=('nu_house_yellow', 5.4))
    up = lambda c: int(math.floor(rear + (front - rear) * (min(max(c, 3), 14) - 3) / 11 + 0.5))
    for c0, g in ((REAR + 1, rear), (FRONT + 1, front)):                  # the far wheels, a sliver behind the near ones
        for j in range(4):
            T.dot(x + c0 + 4, g - j - (j == 0), 'nu_steel', 0.6)
    for c in range(len(BODY[0])):
        for j, row in enumerate(BODY):
            if row[c] in ink:                                             # engine, cab and front each move as one block, so the cab stays whole on the ramp
                T.dot(x + c, up(3 if c < 6 else 8 if c < 13 else 14) - 10 + j, *ink[row[c]])
    fork = front - lift
    top = up(13) - 6                                                      # the arm turns about its pin in front of the cab
    for i in range(6):
        y = top + (fork - 3 - top) * i / 5
        for j in (0, 1):
            T.dot(x + 13 + i, math.floor(y + 0.5) + j, 'nu_house_yellow', 7.0 - 3.4 * j)
    for j in range(5):
        T.dot(x + LOAD - 1, fork - j, 'nu_steel', 2.0)
    for c0, g in ((REAR, rear), (FRONT, front)):
        T.sprite(WHEEL, x + c0, g, ink)
    for i in range(5):
        T.dot(x + LOAD + i, fork, 'nu_steel', 2.4)
    if load:
        crate(T, x + LOAD, fork)
        for i in range(5):
            T.dot(x + LOAD + i, fork, 'nu_steel', 1.4)


# ---- the ship at anchor: c slanting cranes, W deckhouse, n its windows, g cargo on deck, H hull, R its red foot

SHIP = ['......c......c.....w..',
        '......c......c....ww..',
        '.....c......c....WWWW.',
        '.....c......c....WnnW.',
        '....cc.....cc....WWWW.',
        '....cc.gGg.cc.gg.WWWWW',
        'HHHHHHHHHHHHHHHHHHHHHH',
        '.HHHHHHHHHHHHHHHHHHHHH',
        '.RRRRRRRRRRRRRRRRRRRR.']


# the same ship a little farther off, for the face, where it stays clear of the date
SHIP_FAR = ['...c....c...w...',
            '...c....c..WWW..',
            '..c....c...WnW..',
            '.cc.Gg.cc.gWWWW.',
            'HHHHHHHHHHHHHHHH',
            '.HHHHHHHHHHHHHHH',
            '.RRRRRRRRRRRRRR.']


def ship(T, x, foot, rows):
    T.sprite(rows, x, foot, dict(c=('nu_orange', 3.6), W=('nu_white', 7.4), w=('nu_white', 5.0), n=('nu_steel', 2.4), g=('nu_house_green', 3.6), G=('nu_house_red', 4.0), H=('nu_steel', 2.2), R=('nu_house_red', 2.8)))


# ---- boxes: a freight container or a large crate from the side, and the barge that carries them

def box(T, x, top, wide, tall, ramp, light=0.0, end=0, ribs=True):
    """A plain steel container: a lit top edge, upright ribs, a dark foot; end: columns of its shaded end on the right."""
    for c in range(wide + end):
        for j in range(tall):
            s = 5.2 - 0.9 * (ribs and c % 3 == 2) + 1.8 * (j == 0) - 1.2 * (j == tall - 1) if c < wide else 2.8
            T.dot(x + c, top + j, ramp, s + light)


# ---- the watchers, seen from behind and to the side. M hat, h hair, s skin, c jacket in the sun, d its shade, t trousers, q their shade, u boots; a and b: the two places of a raised arm

KID = {'left': ['.MMM.', '.shh.', '.ssh.', '.ccd.', 'cccdd', 'c.cdd', 'st.qs', '.u.u.'],
       'away': ['.MMM.', '.hhh.', '.hhh.', '.ccd.', 'cccdd', 'c.cdd', 'st.qs', '.u.u.']}
# The left arm in other places: a child's arm is three pixels from the shoulder in each of them, the hand the last, and where it hung is bare.
DOWN = ((0, 4, '.'), (0, 5, '.'), (0, 6, '.'))
ARMS = {'point': ((-2, 2, 's'), (-1, 2, 'c'), (0, 3, 'c')) + DOWN, 'up': ((-1, 1, 's'), (-1, 2, 'c'), (0, 3, 'c')) + DOWN, 'out': ((-2, 2, 's'), (-1, 3, 'c'), (0, 3, 'c')) + DOWN}
GROWN = {'left': ['..hhh.', '.shhh.', '.sshh.', '..ss..', '.cccd.', 'cccccd', 'cccccd', 'c.ccdd', 's.ttqs', '..t.q.', '..u.u.'],
         'away': ['..hh..', '.hhhh.', '.hhhh.', '..ss..', '.cccd.', 'cccccd', 'cccccd', 'c.ccdd', 's.ttqs', '..t.q.', '..u.u.']}


def figure(T, rows, x, foot, ink, arm=None):
    rows = [list(r) for r in rows]
    for c, j, ch in ARMS.get(arm, ()):
        if ch == '.' and 0 <= c:
            rows[j][c] = '.'
    T.sprite([''.join(r) for r in rows], x, foot, ink)
    for c, j, ch in ARMS.get(arm, ()):
        if ch in ink:
            T.dot(x + c, foot - len(rows) + 1 + j, *ink[ch])


def wear(hat, coat, hair=0.8, skin=5.8, legs=('nu_denim', 3.4)):
    """A watcher's colours."""
    return dict(M=hat, h=('nu_hair', hair), s=('nu_skin', skin), c=coat, d=(coat[0], coat[1] - 2.0), t=legs, q=(legs[0], legs[1] - 1.2), u=('nu_steel', 1.4))


WATCH = [(KID, 46, 55, wear(('nu_teal', 5.4), ('nu_house_yellow', 6.6), legs=('nu_steel', 3.0)), 'point'),
         (KID, 53, 55, wear(('nu_house_green', 6.4), ('nu_house_red', 5.4)), 'wave'),
         (GROWN, 58, 60, wear(('nu_plum', 5.4), ('nu_plum', 6.2), skin=5.4), None)]


def shade(T, a, b, y, much):
    """One broken row of long shadow on the gravel."""
    for c in range(max(0, a), min(N, b)):
        if 0 <= y < N and T.names[T.name[y, c]] == 'nu_gravel' and float(_hash(float(c // 2), float(y), 5)) > 0.14:
            T.step[y, c] = max(1.6, T.step[y, c] - much)


def rock(T, x0, x1, top, foot):
    """The low flat-topped boulder the children stand on."""
    for x in range(x0, x1 + 1):
        for y in range(top + (x < x0 + 2) + (x > x1 - 2) + (x == x1), foot + 1 - (x in (x0, x1))):
            u = (x - x0) / (x1 - x0)
            T.dot(x, y, 'nu_granite', 8.0 if y - top < 1 + (u < 0.5) else 6.6 if u < 0.58 + 0.06 * (y % 2) else 4.4)


PLAN = {
    True: dict(sky=[(0, 0.25), (6, 1.0), (11, 2.25), (16, 5.0), (20, 8.0)], glow=(-4, 18, 22, 1.2, 0.4), sea=20, down=0, tall=9, cloud=((4, 15, 4, 7.4), (1, 21, 5, 6.2), (6, 24, 6, 3.8), (44, 56, 8, 7.0), (41, 60, 9, 4.2)), ship=(32, 21, SHIP),
               crest=[(0, 16.6), (5, 17), (11, 18.4), (17, 20), (23, 23), (27, 27), (30, 32)],
               houses=[dict(x=7, foot=21, sun=5, shade=2, tall=3, paint='nu_house_green', panes=((1, 1, 2, 1),)), dict(x=22, foot=24, sun=4, shade=2, tall=3, paint='nu_white', roof=('nu_steel', 4.0), panes=((1, 1, 1, 1),)),
                       dict(x=-3, foot=30, sun=8, shade=3, tall=5, paint='nu_house_red', panes=((3, 1, 2, 2),), door=(6, 2, 4)), dict(x=11, foot=31, sun=5, shade=4, tall=5, paint='nu_house_blue', kind='gable', panes=((1, 1, 2, 2),)), dict(x=24, foot=31, sun=4, shade=2, tall=3, paint='nu_orange', panes=((1, 1, 1, 1),))]),
    False: dict(sky=[(0, 0.5), (5, 1.0), (14, 1.25), (22, 2.25), (27, 5.0), (31, 8.0)], glow=(-4, 29, 20, 0.8, 0.4), sea=30, down=6, tall=7, cloud=(), ship=(37, 31, SHIP_FAR),
                crest=[(0, 25), (5, 25.6), (11, 27), (17, 28.4), (23, 31), (27, 35), (30, 40)],
                houses=[dict(x=1, foot=28, sun=5, shade=2, tall=3, paint='nu_house_green', panes=((1, 1, 2, 1),)), dict(x=22, foot=32, sun=4, shade=2, tall=3, paint='nu_white', roof=('nu_steel', 4.0), panes=((1, 1, 1, 1),)),
                        dict(x=-3, foot=38, sun=8, shade=3, tall=5, paint='nu_house_red', panes=((3, 1, 2, 2),), door=(6, 2, 4)), dict(x=11, foot=38, sun=5, shade=4, tall=5, paint='nu_house_blue', kind='gable', panes=((1, 1, 2, 2),)), dict(x=24, foot=38, sun=4, shade=2, tall=3, paint='nu_orange', panes=((1, 1, 1, 1),))]),
}
GROUND, DECK, HINGE, TOE, STERN = 44, 40, 34, 19, 60          # the rows wheels stand on, on the beach and on the deck, and the columns where the ramp begins and ends and the barge ends
NEAR = 5                                           # rows nearer us: the lane in front of the pile

# the first loader, by step of two frames: (column, rows nearer us, forks up, loaded)
FIRST = [(13, 0, 2, 1), (13, 0, 2, 1), (9, 0, 2, 1), (4, 0, 2, 1), (0, 1, 2, 1), (-2, 3, 3, 1), (1, 5, 4, 1), (5, 5, 5, 1), (8, 5, 5, 1), (8, 5, 4, 0), (4, 5, 4, 0), (0, 3, 3, 0), (2, 1, 1, 0), (7, 0, 1, 0), (12, 0, 1, 0), (17, 0, 1, 0), (22, 0, 1, 0),
         (27, 0, 1, 0), (32, 0, 1, 0), (33, 0, 2, 1), (33, 0, 2, 1), (28, 0, 2, 1), (23, 0, 2, 1), (18, 0, 2, 1)]
# the second, half a step later: in from the left, a crate off the pile and away up the beach
SECOND = {12: (-22, 4, 0), 13: (-16, 4, 0), 14: (-10, 4, 0), 15: (-4, 4, 0), 16: (2, 4, 0), 17: (8, 4, 0), 18: (8, 5, 1), 19: (3, 5, 1), 20: (-4, 4, 1), 21: (-12, 3, 1), 22: (-20, 3, 1), 23: (-28, 3, 1)}


def stand(c):
    """The row a wheel stands on when its middle is in the column c of the far lane: gravel, ramp or deck."""
    return int(math.floor(np.interp(c, [TOE, HINGE], [GROUND, DECK]) + 0.5))


def scene(art, k=0):
    P = PLAN[art]
    T = Tones()
    d = P['down']
    sky(T, P['sky'], P['glow'])
    w = P['sea']
    for a, b, y, v in P['cloud']:
        T.put((YY == y) & (XX >= a) & (XX <= b), 'nu_cloud', v)
    T.put(YY >= w, 'nu_sound', whole(np.interp(YY, [w, w + 4, w + 20, w + 40], [5.4, 4.4, 3.2, 2.6]) + 0.6 * (vn(XX / 7.0, YY * 1.2, 1.0, 3) > 0.72) - 0.5 * (vn(XX / 7.0, YY * 1.1, 1.0, 8) > 0.76), 2))
    ship(T, *P['ship'])
    # the low bare shore behind, with the town
    crest = curve(P['crest'], np.clip(XX, 0, 30))
    T.put((YY >= crest) & (XX <= 30) & (YY < w + 16), 'nu_cliff', whole(5.4 - 0.10 * (YY - crest) + 1.4 * (YY - crest < 1) - 1.0 * (vn(XX / 2.0, YY * 1.3, 2.0, 5) > 0.70) + 0.9 * (vn(XX / 2.0, YY * 1.3, 2.0, 9) > 0.72), 1))
    t = beat(k) / (beat(FRAMES - 1) + 1)
    rest = np.interp(XX, [0, 20, 25, 29, 33, 35, 40, 49, 63], np.array([31, 31, 32.6, 35, 40, 46, 49.5, 52, 55]) + d)
    lap = np.sin(2 * math.pi * (2 * t - XX / 40.0))
    edge = np.floor(rest - 0.9 * lap + 0.8 * (vn(XX, 0 * XX, 3.0, 4) - 0.5) + 0.5)
    T.put(YY >= edge, 'nu_gravel', whole(4.7 - 0.05 * np.clip(YY - 44 - d, 0, 20) - 0.9 * (vn(XX / 1.5, YY * 1.2, 1.3, 9) > 0.80) + 1.1 * (vn(XX / 1.5, YY * 1.2, 1.3, 12) > 0.80), 1))
    sea_edge = XX > 27
    T.put(sea_edge & (YY >= edge) & (YY < rest + 1.8), 'nu_gravel', 3.2)
    T.put(sea_edge & (YY == edge - 1) & (vn(XX, 0 * XX, 2.6, 7) > 0.2), 'nu_mist', 5.0)
    for a, b, y in ((0, 21, GROUND + 1), (0, 12, GROUND + NEAR + 1), (14, 27, GROUND + NEAR + 1), (3, 10, GROUND + 3), (0, 9, GROUND - 2)):      # wheel tracks
        shade(T, a, b, y + d, 0.8)
    for h in P['houses']:
        house(T, **h)
    # the barge
    deck = DECK + 1 + d
    T.put((YY >= deck) & (YY <= deck + 5) & (XX >= HINGE + np.maximum(0, YY - deck - 1) * 0.8) & (XX <= STERN), 'nu_rust', whole(3.6 + 2.6 * (YY == deck) - 2.8 * (YY == deck + 5), 1))
    for c in range(HINGE + 6, STERN + 2):                                   # its dark broken image in the water
        for j in (0, 1):
            if T.names[T.name[deck + 6 + j, c]] == 'nu_sound' and float(_hash(float(c // 3), float(j), 2)) > 0.25 + 0.4 * j:
                T.dot(c, deck + 6 + j, 'nu_sound', 1.2)
    for c in (40, 46, 55):
        for j in range(3):
            T.dot(c, deck + 1 + j, 'nu_steel', 1.4 + (j == 0))
    box(T, 42, deck - 9, 12, 9, 'nu_house_green')
    box(T, 44, deck - 14, 8, 5, 'nu_wood', 1.0)
    s = k // 2 % 24
    x, near, lift, load = FIRST[s]
    if near == 0:
        loader(T, x, stand(x + 3) + d, stand(x + 14) + d, lift, load)
    box(T, 52, deck - 9, 6, 9, 'nu_orange', end=2)
    box(T, 52, deck - 9 - P['tall'], 6, P['tall'], 'nu_house_blue', end=2)
    for c in range(TOE - 1, HINGE + 1):
        for j in range(3 if c > TOE + 6 else 2):
            T.dot(c, stand(c) + 1 + d + j, 'nu_rust', (7.4, 3.4, 1.4)[j])
    for a, b, r, much in ((x + 4, x + 24, 1, 1.4), (x + 12, x + 28, 2, 0.9)):                 # the first loader's shadow on the gravel
        shade(T, a, b, GROUND + near + d + r, much)
    # the pile
    g = GROUND + NEAR + d
    crate(T, 26, g, 'nu_wood', -0.6, ('LLLLLLLl', 'CCCCCCCc', 'SSSSSSSs', 'k.k..k.k'))
    crate(T, 35, g, 'nu_teal', -2.2)
    if 9 <= s <= 18 and not (s == 18 and k % 2):
        crate(T, 27, g - 4)
    if near:
        loader(T, x, GROUND + near + d, GROUND + near + d, lift, load)
    s2 = (k - 1) // 2 % 24
    if s2 in SECOND:
        c, lift, load = SECOND[s2]
        shade(T, c + 4, c + 24, g + 1, 1.4)
        loader(T, c, g, g, lift, load)
    for a, b, y in ((46, 63, 60), (53, 64, 61)):
        shade(T, a, b, y + d // 2, 1.4)
    rock(T, 44, 57, 56 + d // 2, 60 + d // 2)
    # the goods already ashore, nearest us
    e = d // 2
    for a, b, y in ((8, 20, 60), (8, 24, 61), (8, 22, 62)):
        shade(T, a, b, y + e, 1.4)
    crate(T, -2, 62 + e, 'nu_house_blue', -0.6, BIG)
    if art:
        crate(T, 10, 63, 'nu_orange', -1.0)
    far = x < 15                                                           # every head follows the first loader: along the beach to the left, or up and away on the barge
    for i, (rows, c, foot, ink, does) in enumerate(WATCH):
        arm = 'point' if does == 'point' else ('up', 'out')[k // 3 % 2] if does == 'wave' and 12 <= k < 36 else None
        figure(T, rows['left' if far else 'away'], c, foot + d // 2, ink, arm)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'landing')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('nu_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
