"""lantern-maker: an old metalworker taps the last hole into a brass lamp, lets his bulb down into it, and small golden lights turn slowly over the walls, the ceiling and a sleeping cat; Morocco series, held for 8 May 2029, on a 64x64 LED panel.

The picture. A dark workshop in Marrakech with one lamp. A man of about 75 with white hair, in a dark green jumper and blue work trousers, sits on a low stool at a low bench. On the bench stands a round brass lamp with an open neck and a small foot, pierced with rows of holes; over it one bulb hangs on a cord. In front, on a red cushion, a grey tabby is curled up asleep, its tail round to its chin. A shelf with a dull tin and a pair of shears on a nail keep it a room.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; the loop opens in the middle, at pose 16). By the light of the bare bulb he taps the punch three times, looks at the hole and lays the tools down. He leans over and lets the bulb down through the neck of the lamp. The plain light on the wall goes, and small lights come out of the lamp, the near ones first. He pushes the lamp round with a finger and looks up. The lights wander over the walls; one crosses the cat's flank and reaches its nose. The eyes stay shut, a paw comes up and lies down over the nose, and now the light sits on the paw.

How the loop closes. The turning lamp brings round a place without a light: a hole is still missing. He stops the lamp with a finger on that very spot, which now stands where the punch stood before. The bulb comes up again, the lights go back into the lamp, the cat's paw slips down, and he takes punch and mallet. The last hole is always one more.

The lights. The wall behind the lamp and the front of the lamp move opposite ways, as they must: the holes and the lights on the floor and the cat go to the right, the lights on the back wall to the left. A light is a soft spot of 2 by 1 to 3 by 2 pixels, small and bright near the lamp, larger and paler farther off, narrower and taller on the left wall, a short dash on the ceiling and the floor. It glides in quarter pixels, never more than one a pose, and its middle keeps its brightness.

The face. The light text pair stands on the bare wall. No light crosses columns 10 to 54 above row 28; they fade out over two and a half rows below it and go on at both sides. The cord runs over a nail to the left wall, below the date. The art version stands five rows higher and has the ceiling with its beams, from which the cord comes straight down.

Facts. Sellers of Marrakech brasswork, known here only from search excerpts because the pages could not be opened: the small openings of pierced brass lamps are made one by one by hand. Ganoksin, a trade site for metalsmiths: a hollow vessel is filled up with pitch when it is worked from outside with punch and hammer; the eye stays on the working end of the punch, not on the hammer. California State University Long Beach, an optics handout: light through small gaps lands as round or oval spots, whatever the shape of the gap, round when the surface faces the light and drawn out when it is tilted. Wikipedia on the pinhole camera: a smaller hole gives a sharper and dimmer image. Wikipedia on the cat: about 46 cm from head to rump, tail about 30 cm.

Sizes, at 24 px to the metre. The man is 27 px from the hair to the sole on his stool, 1.1 m, with a head somewhat too large, as everywhere at this size. The lamp is 13 px across and 16 high with neck and foot, 0.54 by 0.67 m, a large one. The cat is 16 px long, 0.67 m; in life a curled cat is about 0.4 m by our estimate: it lies nearer to us and is enlarged about one and a half times. A hole in the lamp is one pixel, 4 cm, instead of a few millimetres.

Where it departs from them. The pitch in the lamp is left out: a filled lamp could not be lit the next moment. A bulb would throw paler and far more lights.

New here: `strew` and `spot`, lights that glide without a blink; `lit`, light that comes out from a lamp outward and goes back the same way; `turn`, one angle for the holes, the wall, the floor and the cat; `bulb`, one bulb that is work light and lamp light in turn.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lantern-maker'
FRAMES, SPEED = 48, 200
META = {"title": "The Lantern Maker", "category": "creative",
        "description": "A dark workshop in Marrakech. An old metalworker taps one more hole into a brass lamp, lays the mallet down and lets his only bulb into it on its cord. A push with a finger, and small golden lights wander slowly over the walls, the ceiling and the sleeping cat. One of them ends up on the cat's nose, and a paw deals with it. Then he finds the place where a hole is still missing. "
                       "#morocco #lantern #cat #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ma_workshopdim': pk.make_ramp(['#14141E', '#2C2830', '#504644', '#84745E', '#C6B08A', '#F8ECD0']),
    'ma_brassnight': pk.make_ramp(['#0E1022', '#221E32', '#48343A', '#8A5E3A', '#D8A048', '#FFE8A4']),
    'ma_lampbrass': pk.make_ramp(['#2E1A12', '#6A4418', '#AE7A20', '#E4B040', '#FEE084', '#FFFCDC']),
    'ma_clayback': pk.make_ramp(['#4C2A2A', '#85504A', '#BC8068', '#DEAE90', '#F4D8BE', '#FFF6EA']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_castiron': pk.make_ramp(['#0E1016', '#22262C', '#42464A', '#72746E', '#ACA898', '#ECE6D2']),
    'ma_blackiron': pk.make_ramp(['#0C0A14', '#221C24', '#40363A', '#6E5E58', '#AE9884', '#F0DEC2']),
    'ma_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ma_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ma_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'ma_tabby': pk.make_ramp(['#1C1A28', '#3C3A48', '#66626C', '#96908E', '#C8C0B2', '#F4ECDC']),
})
# drawn in quarter steps
FINE = ('ma_workshopdim', 'ma_brassnight',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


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


# ---- the plan, in the rows of the face version; the art version stands LIFT rows higher, with the ceiling above and more floor in front
LIFT = {False: 0, True: 5}
CORNER, FLOOR = 8, 55                                                         # the column where the left wall ends, the last row of the back wall
LX, LY, R = 26, 48, 6.4                                                       # the middle of the lamp and its radius


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r, r2=None):
    """The pixels within r of the line from a to b (r2: at its far end)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r + ((r if r2 is None else r2) - r) * t


# ---- what happens, pose by pose
#       the mallet: rows above the punch; None when it lies on the bench
MALLET = {0: 3, 1: 0, 2: 3, 3: 0, 4: 3, 5: 0, 6: None, 31: 1}
#       how many rows the bulb has been let down
BULB = {0: 0, 9: 3, 10: 6, 11: 9, 27: 6, 28: 3, 29: 0}
#       how strong the bare bulb lights the wall, and how strong the lamp does
BARE = {0: 1, 9: .8, 10: .5, 11: .2, 12: 0, 27: .3, 28: .7, 29: 1}
#       first pose: shoulder's column and row, head, near hand, far hand
MAN = {0: (48.4, 46.4, 'down', 'mallet', 'punch'), 6: (45, 47, 'down', 'bench', 'punch'), 7: (46.5, 46.5, 'down', 'bench', 'rest'), 8: (41.6, 43, 'level', 'bench', 'cord'),
       12: (45, 46, 'down', 'push', 'rest'), 14: (46.5, 46, 'level', 'bench', 'rest'), 15: (47.5, 46, 'up', 'bench', 'rest'), 20: (47, 46, 'smile', 'bench', 'rest'),
       24: (46, 46.5, 'down', 'bench', 'rest'), 25: (45, 46, 'down', 'point', 'rest'), 26: (41.6, 43, 'level', 'bench', 'cord'), 30: (46.5, 46.5, 'down', 'bench', 'rest'), 31: (48.4, 46.4, 'down', 'mallet', 'punch')}
CAT = {0: 0, 4: 1, 8: 0, 12: 1, 16: 0, 19: 1, 20: 'ear', 21: 0, 22: 'lift', 23: 'paw', 28: 'lift', 29: 0}
LAG = 16


def turn(q):
    """How far the lamp has been turned by pose q, in poses at full speed: pushed at pose 13, held by a finger at 25."""
    return float(np.clip(q - 12.5, 0, 12))


def lit(q, r):
    """How strong a light r pixels from the lamp is: they come out from the lamp outward and go back the same way."""
    return float(np.clip((q - 10.6 - r / 13) / 3, 0, 1) * np.clip((29.4 - r / 22 - q) / 3, 0, 1))


# ---- the room
WALL = 'ma_brassnight'
WOOD = 'ma_darkwood'
TONE = {False: ((0, 12, 25, 33, 46, 55), (3.4, 3.8, 4.2, 4.9, 5.4, 5.0)), True: ((8, 20, 34, 46, 55), (4.2, 4.6, 5.2, 5.6, 5.0))}


def room(T, art, u, q):
    y = YY + u
    base = np.interp(y, *TONE[art])
    calm = np.clip((y - 28) / 5, 0, 1) if not art else 1
    bare = at_pose(BARE, q)
    base = base + 1.5 * bare * np.clip(1 - np.hypot(XX - LX, (y - 36) * 1.1) / 22, 0, 1) * calm
    base = base + 1.3 * lit(q, 6) * np.clip(1 - np.hypot(XX - LX, y - LY) / 17, 0, 1) * calm
    T.put(YY >= 0, WALL, whole(base, 4))
    side = XX < CORNER
    T.put(side, WALL, whole(base - .8 + .05 * XX, 4))
    floor = y > np.where(side, FLOOR + (CORNER - XX) * .8, FLOOR)
    T.put(floor, 'ma_workshopdim', whole(4.4 + .5 * bare * np.clip(1 - np.abs(XX - LX) / 26, 0, 1) - .06 * (y - FLOOR) + .5 * (vn(XX / 6.0, y / 1.4, 1.0, 5) - .5), 4))
    if art:
        top = 13 - u
        ceiling = YY < np.where(side, top - (CORNER - XX) * .8, top)
        T.put(ceiling, WALL, whole(3.4 + .05 * YY, 4))
        for a, b in ((14, 10), (31, 29), (49, 52)):                               # beams that run toward us
            T.put(ceiling & (np.abs(XX - (a + (b - a) * (top - 1 - YY) / 8)) < 1.6), WOOD, 1.8)
        T.put((YY == top) & ~side, WOOD, 2.2)
    # a rail with tools on the right wall end, a shelf with a tin
    r = 32 - u
    T.put(box(57, r, 63, r), WOOD, 3.6)
    T.put(box(57, r + 1, 63, r + 1), WOOD, 1.8)
    T.sprite(['..a..', 'aaaaa', 'bbbbc', 'bbbbc', 'bbbbc'], 58, r - 1, dict(a=('ma_castiron', 5.8), b=('ma_castiron', 4.4), c=('ma_castiron', 3.2)))    # a tin with a lid
    # shears on a nail on the left wall
    T.sprite(['.n.', '.i.', '.i.', 'i.i', 'i.i', '.i.'], 2, 38 - u, dict(n=(WOOD, 5), i=('ma_castiron', 5.4)))


# ---- the lights: where each one is, how large and how bright
def strew():
    """The lights of the back wall as (way along the wall from the lamp, height over it, wide, tall, strength): dense near the lamp, larger and paler farther away."""
    out = []
    for i in range(1600):
        s, h = -46 + 112 * _hash(i, 3, 1), -7 + 52 * _hash(i, 7, 2)
        r = np.hypot(40 * np.sinh(s / 44.0), h)
        gap = 3.4 + .09 * r
        if r < 9.5 or any(np.hypot(s - a, (h - b)) < gap for a, b, *_ in out):
            continue
        far = r + 7 * (_hash(i, 5, 3) - .5)
        w, t = (2, 1) if far < 15 else (2, 2) if far < 30 else (3, 2)
        out.append((s, h, w, t, round(1.5 * (_hash(i, 9, 4) - .5) * 2) / 2, 1.0 if far < 15 else .85 if far < 30 else .66))
    for i, up in ((63, 3.5), (73, -3.5)):                                        # two that made a slanting row with their neighbours
        out[i] = (out[i][0], out[i][1] + up, *out[i][2:])
    return out


LIGHTS = strew()
GOLD = np.array([255, 204, 108.0])


def spot(a, x, y, w, t, k, tilt=0.0):
    """Add a soft light w by t pixels at column x (in quarters, so that it glides) and whole row y to the sheet a; its rows are set off by tilt.
    The lower rows are weaker."""
    x = np.floor(x * 4) / 4
    y = int(np.floor(y + .5))
    for j in range(t):
        at = x + tilt * j
        c = np.clip(np.minimum(XX + 1, at + w) - np.maximum(XX, at), 0, 1) * (YY == y + j)
        np.maximum(a, c * k * (1 - .25 * (j > 0)), out=a)


def cast(im, a):
    """Lay a sheet of light over the picture."""
    on = a > 0
    im[on] = (im + (np.maximum(im, GOLD) - im) * (.92 * a)[..., None])[on]


def lights(im, art, u, q):
    a = np.zeros((N, N))
    n = turn(q)
    for s, h, w, t, tilt, k in LIGHTS:
        d = s - .8 * n
        x = 40 * np.sinh(d / 44.0)
        y = LY - h * np.sqrt(1 + (x / 34) ** 2)
        r = np.hypot(x, y - LY)
        x += LX
        if x < CORNER:                                                        # round the corner the wall comes toward us: narrower and taller
            x, w, t, tilt = CORNER - (CORNER - x) * .7, max(1, w - 1), t + (t < 3), 0
        if y > (45.5 if x < CORNER + 11 else FLOOR - 1.5) or x > 66 or x < -4:
            continue
        k = k * lit(q, r) * np.clip(max(35.5 - x, x - 45, y - 47, 30 - y) / 2, 0, 1)        # none close before his face
        k = k * np.clip(max(54 - x, y - 32, 20 - y) / 2, 0, 1)                    # and none on the tin
        if not art:
            up = 28.6 - y
            k *= np.clip(np.maximum(-up, np.maximum(x - 55, 8 - x)) / 2.4, 0, 1)
        elif y - u < 13 - u:
            w, t = w + 1, 1                                                   # on the ceiling they are drawn out
        if k > 0:
            spot(a, x, y - u, w, t, k, tilt)
    for s, y0, k in ((-20, 61, .7), (-9, 63, .6), (4, 62, .75), (15, 64, .6), (-2, 66, .6), (24, 67, .6), (-26, 66, .6), (33, 62, .6), (10, 68, .6)):
        spot(a, LX + s + .7 * n, y0 - u, 3, 1, k * lit(q, abs(s)))                    # on the floor before the lamp they go the other way
    if not art:
        a[:28, 10:55] = 0
    cast(im, a)


# ---- the lamp on its bench, the bulb on its cord
BRASS = 'ma_lampbrass'


def bench(T, u, tools):
    T.put(box(16, 56 - u, 41, 56 - u), WOOD, 5.2)
    T.put(box(16, 57 - u, 41, 57 - u), WOOD, 3.2)
    for x in (18, 38):
        T.put(box(x, 58 - u, x + 1, 61 - u), WOOD, 2.6)
    if tools:
        T.sprite(['kk....', 'kkwwww'], 31, 55 - u, TOOL)
        T.put(box(32, 56 - u, 35, 56 - u), *TOOL['P'])


TOOL = dict(k=(WOOD, 1.8), K=(WOOD, 3.0), w=(WOOD, 8.6), P=('ma_steel', 5.4))


def lamp(T, u, q):
    glow = lit(q, 0)
    on = np.hypot(XX - LX, YY - LY + u) <= R
    d = np.hypot(XX - LX + 2, YY - LY + u + 2.6)
    T.put(on, BRASS, whole(4.6 - .34 * d + .5 * glow + .9 * (d < 2.2), 2))
    T.put(box(LX - 2, LY - 8 - u, LX + 2, LY - 7 - u), BRASS, 3.6)              # its open neck
    T.put(box(LX - 2, LY - 8 - u, LX + 2, LY - 8 - u), BRASS, 5.6 + glow)
    T.put(box(LX - 3, LY + 7 - u, LX + 3, LY + 7 - u), BRASS, 3.0)              # and its foot
    n = turn(q)
    for lat, step, first in ((-48, 30, 4), (-22, 24, 0), (4, 24, 12), (30, 24, 3)):
        for j in range(-7, 9):
            az = j * step + first + 4.0 * n
            if abs(az) > 72:
                continue
            x = LX + (R - .3) * np.cos(np.radians(lat)) * np.sin(np.radians(az))
            y = LY + (R - .3) * np.sin(np.radians(lat))
            if lat in (-22, 4) and gap_at(q, az):
                continue
            T.dot(np.floor(x + .5), np.floor(y + .5) - u, BRASS, .8 + 8.6 * glow)


def gap_at(q, az):
    """Whether the hole at this place of the upper row is the one still missing: it comes round from the front to the punch, 48 degrees further on."""
    mark = 48 if q < 5 or q >= 25 else 4.0 * turn(q)
    return abs(az - mark) < 11


def bulb(T, art, u, q):
    d = at_pose(BULB, q)
    top = 14 if art else 29
    if d < 9:
        T.put(box(LX, top - u, LX, 33 + d - u), 'ma_blackiron', 2.0)
        T.sprite(['.k.', 'wwv', 'www', 'vww'], LX - 1, 37 + d - u, dict(k=('ma_blackiron', 1.4), w=(WALL, 10), v=(WALL, 8.6)))
    else:
        T.put(box(LX, top - u, LX, 40 - u), 'ma_blackiron', 2.0)
    if not art:
        T.dot(LX, 29, WOOD, 6)
        for x in range(0, LX):                                                # the rest of the cord hangs in a bow to the left wall
            f = x / LX
            T.dot(x, 31 - 2 * f + (6 - .45 * d) * 4 * f * (1 - f), 'ma_blackiron', 3.6)


# ---- the man, drawn turned to the left
SKIN = 'ma_skinchestnut'
CLOTH = 'ma_steel'                                                            # his work trousers
C = dict(s=(SKIN, 5.4), t=(SKIN, 4.6), m=(SKIN, 4.6), e=('ma_hair', 0), H=('ma_hair', 9.4), h=('ma_hair', 8.2), c=('ma_cloth_green', 2.6), l=('ma_cloth_green', 3.8), d=('ma_cloth_green', 1.4), f=('ma_cloth_green', 2.2), a=(CLOTH, 4.0), b=(CLOTH, 3.0), o=(CLOTH, 2.0))
LIT = dict(s=(SKIN, 6.4))                                                       # a hand close to the light
BONE = 6.2
HEAD = {'level': ['..HHHHH..', '.HHHHHHH.', '.ssHHHHHh', '.sssshHHh', '.sesshhhh', 'sssssshh.', '.mmssst..', '.sssst...'],
        'down': ['...HHHHH.', '..HHHHHHH', '.sHHHHHHh', '.ssssHHHh', '.ssssshhh', '.sessshh.', 'sssssst..', '.mmsst...', '.ssss....'],
        'up': ['.sHHHHH..', '.sssHHHH.', '.sessHHHh', 'sssssHHhh', '.sssshhhh', '.mmssshh.', '.sssst...'],
        'smile': ['..HHHHH..', '.HHHHHHH.', '.ssHHHHHh', '.sssshHHh', '.sesshhhh', 'ssstsshh.', '.mmsst...', '.sssst...']}
HAND = {'mallet': (37.6, 42), 'cord': None, 'bench': (40.5, 53.4), 'push': (35, 48), 'point': (35, 46.5), 'punch': (34.4, 44.2), 'rest': (37.4, 53.6)}
ARMS = []


def arm(T, a, c, far):
    """A sleeve from shoulder a over the elbow, below and behind, to the wrist c: two bones of one length."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE:
        raise ValueError(f'the wrist at {c} is out of reach of {a}: {d:.2f} px for two bones of {BONE}')
    h = -float(np.sqrt(max(0, BONE ** 2 - d * d / 4)))
    b = (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h
    ARMS.append(('far' if far else 'near', a, b, c))
    n, s = C['f' if far else 'l']
    on = along(a, b, 1.7, 1.4) | along(b, c, 1.4, 1.1)
    if not far:
        T.put((shifted(on, 0, 1) | shifted(on, 1, 0)) & ~on & (T.name == T.index(n)), *C['d'])
    T.put(on, n, s)


def man(T, u, q):
    sx, sy, look, near, far = at_pose(MAN, q)
    M = Tones()
    d = at_pose(BULB, q)
    place = lambda h: (LX + 5, 34.8 + min(d, 5)) if h == 'cord' else HAND[h]
    M.put(box(46, 58, 55, 59), WOOD, 3.0)                                       # the stool
    M.put(box(47, 60, 48, 61) | box(53, 60, 54, 61), WOOD, 2.2)
    fx, fy = place(far)
    hx = 50 - max(0, 45 - sx) * .5
    arm(M, (sx - 2.6, sy + .6), (fx, fy), True)
    M.put(along((hx, 54), (sx + .6, sy), 4.6, 3.8) & (YY < 57), *C['c'])
    M.put(along((hx + 1.6, 54), (sx + 2.6, sy + .4), 2.6, 1.6) & (YY < 57) & (M.step >= 0), *C['d'])
    for x, c, bend in ((45.6, 'o', 'o'), (42, 'a', 'b')):                       # the far leg, then the near one: thigh, bend, shin, shoe
        M.put(along((hx, 55.3), (x, 55.3), 2.1, 1.8), *C[c])
        M.put(along((x, 57), (x - .2, 60), 1.3), *C[c])
        M.put(box(round(x) - 1, 57, round(x) + 1, 57), *C[bend])
        M.put(box(round(x) - 2 + (c == 'o'), 61, round(x) + 1, 61), 'ma_hair', 1.6)
    rows = HEAD[look]
    M.put(box(round(sx) - 2, round(sy) - 4, round(sx) + 1, round(sy) - 3), *C['c'])   # the collar
    M.sprite(rows, int(round(sx)) - 5 - (look == 'down'), int(round(sy)) - 4 + (look == 'down'), C)
    nx, ny = place(near)
    m = at_pose(MALLET, q)
    if far == 'punch':
        M.put(box(31, 41, 31, 45), 'ma_steel', 7.4)
        M.sprite(['ss.', 'sss'], 32, 44, LIT)
    elif far == 'cord':
        M.sprite(['ssss', '.sss'], int(round(fx)) - 3, int(round(fy)), LIT)
    else:
        M.sprite(['sss', '.ss'], int(fx) - 2, 55, dict(s=C['t']))
    if m is not None:
        ny -= m > 1                                                           # a tap from the wrist: the head of the mallet rises three rows, the hand one
        M.put(along((31, 39 - m), (37, ny), .6), *TOOL['w'])
        M.sprite(['kkk', 'KKK', 'kkk'], 30, 40 - m, TOOL)
    arm(M, (sx + .6, sy + .4), (nx + 1, ny), False)
    M.sprite(['sss', 'sss'] if near != 'point' else ['.ss', 'sss'], int(round(nx)) - 2, int(round(ny)) + (near != 'mallet'), C if near == 'bench' else LIT)
    a = np.zeros((N, N))
    n = turn(q)
    for x, y, k in ((56.5, 50, .6), (52.5, 57.5, .5), (50.5, 46.5, .5)):          # the lights that fall on his back and lap
        spot(a, x - .35 * n, y - u, 2, 2, k * lit(q, 26), .5)
    a[~shifted(M.isa('ma_cloth_green', CLOTH), 0, -u)] = 0
    ys, xs = np.nonzero(M.step >= 0)
    for y, x in zip(ys, xs):
        T.dot(x, y - u, M.names[M.name[y, x]], M.step[y, x])
    return a


# ---- the cat on its cushion
FUR = 'ma_tabby'
CATS = dict(b=(FUR, 5.2), s=(FUR, 3.4), d=(FUR, 4.0), h=(FUR, 6.0), e=(FUR, 2.4), q=(FUR, 4.0), i=('ma_clayback', 3.4), m=(FUR, 6.6), n=('ma_clayback', 3.6), t=(FUR, 5.8), T=(FUR, 3.6), P=(FUR, 7.0))
SLEEP = ['...bbsbb........',
         '..bsbsbbsb......',
         '.bsbbsbbsh....h.',
         '.bsbbbbdhihd.hih',
         'bbbbbbbdhhhhhhhh',
         'bbbbbbbdhqehheqh',
         'ttddddddhqhmnmq.',
         '.tTttttTttttt...']
PAW = {'lift': ((8, 7, 'PPPPP'), (10, 6, 'PP')), 'paw': ((8, 7, 'PPPP'), (10, 6, 'PPPP'), (11, 5, 'PP'))}
#      the lights on the cat: column and row they start from, columns and rows they go per pose, strength, poses until they hardly move
ON_CAT = ((4, 54.5, 1.0, .4, 1.0, 9.0), (4.0, 52.6, .25, .1, .4, 12.0), (-7.0, 57.0, .95, .08, .55, 12.0))


def cat(T, u, q):
    how = at_pose(CAT, q)
    rows = [list(r) for r in SLEEP]
    if how == 1:                                                              # breathing in: the back is a row higher, the head stays
        back = [r[:9 if j < 3 else 8] for j, r in enumerate(rows[:5])]
        rows = [['.'] * 16] + rows
        for j, r in enumerate(back):
            rows[j][:len(r)] = r
    if how == 'ear':
        rows[2][14] = '.'
    for x, y, r in PAW.get(how, ()):
        for i, ch in enumerate(r):
            rows[y][x + i] = ch
    T.sprite(['.rrrrrrrrrrrrrrr..', 'rrrrrrrrrrrrrrrrr.', '.qqqqqqqqqqqqqqq..'], 1, 62 - u, dict(r=('ma_cloth_rust', 3.4), q=('ma_cloth_rust', 2.2)))
    on = T.sprite([''.join(r) for r in rows], 2, 60 - u, CATS)
    a = np.zeros((N, N))
    n = turn(q)
    for x, y, dx, dy, k, end in ON_CAT:
        m = min(n, end) + .1 * max(0, n - end)
        spot(a, x + dx * m, y + dy * m - u, 3, 2, k * lit(q, 20))
    return a * on


def scene(p, art):
    q = (p + LAG) % BEATS
    u = LIFT[art]
    T = Tones()
    room(T, art, u, q)
    im = np.zeros((N, N, 3))
    T.lay(im)
    lights(im, art, u, q)
    A = Tones()
    bulb(A, art, u, q)
    bench(A, u, 7 <= q <= 30)
    lamp(A, u, q)
    b = man(A, u, q)
    a = np.maximum(cat(A, u, q), b * ~A.isa(FUR))
    A.lay(im)
    cast(im, a)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the lantern maker')


if __name__ == '__main__':
    skies = {'the workshop wall': [(y, pk.shade('ma_brassnight', s)) for y, s in ((0, 3.4), (12, 3.8), (25, 4.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
