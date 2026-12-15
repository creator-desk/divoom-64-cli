"""taco-truck: a painted taco truck glows on a Los Angeles corner at night, in the California series.

The picture. A boxy old step van, painted turquoise with a coral band, a cream line and half a marigold sun, stands at the kerb on
a warm May night. Its wide hatch is open under a raised striped flap and light pours out of it: over the counter, down the truck's side, across
the pavement in one gold pool, and onto the people waiting. Inside, the cook works a glowing plancha beside a turning spit of meat with a piece
of pineapple on top; limes and two salsa bottles stand on the counter. A slack string of warm bulbs runs from palm to palm over the roof
(on the face from the roof to a palm), and a few plain lights are all there is of the city. There is no name, number or writing anywhere: the menu is plain coloured blocks.

Something alive. The cook, three parties waiting (a woman in a marigold jacket, a tall man in a pale shirt, a grey-haired woman with her
grandchild) and one moth at the largest bulb.

The story (48 frames at 200 ms, on the shared three-frame beat). Frame 0: a customer has just turned from the hatch with a plate of tacos, the next
two parties wait. The cook flips something on the plancha, steam rolls up and drifts off, the customer walks away with the plate, the line moves
up one place and somebody joins its end, and a new plate comes over the counter. A line of unlike people can only close a loop when it has moved
on by as many places as there are looks, so this happens three times a loop, once for each party. The moth circles and the bulbs sway a pixel.

The face. The truck stands lower and a little smaller, under plain dark sky: at x 10-54 above row 28 nothing but sky is drawn, and nothing changes.

Light. Every material has a ramp of its own from violet night through its own colour to warm light, and the light is added as steps, so nothing
greys. One function says how much of the hatch's light reaches a place on the pavement; each figure takes it away from a strip that runs
from its feet straight away from the hatch, and that is its shadow.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'taco-truck'
FRAMES, SPEED = 48, 200
META = {"title": "Taco Truck", "category": "creative",
        "description": "A painted taco truck glows on a Los Angeles corner at night: steam off the grill, a string of lights, a short queue and a "
                       "moth at the bulb. #tacos #losangeles #pixelart"}
# the series' dusk and night pair, light on dark: a pale gold clock and a lilac date
TEXT_DARK = ('#FFE9B0', '#D2BEFF')
SKY_SAFE = 3.5                        # the highest step of ca_dusk behind them

pk.register_ramps({
    # dusk and night sky: night blue (0-2), Pacific blue (3-4), jacaranda violet (5), rose (6-7), coral (8), apricot (9-10)
    'ca_dusk': pk.make_ramp(['#0C1230', '#1A2A5E', '#34488C', '#6A5CA8', '#B86CA0', '#F48A70', '#FFC878']),
    # pines, cedars and redwood leaf: blue shade (0-2), deep green (3-5), lit needles (6-8), low sun on them (9-10)
    'ca_pine': pk.make_ramp(['#0C1A3C', '#10324A', '#1A5048', '#3E7446', '#8EA048', '#F0D47C']),
    # cinnamon bark and wood: wine shade (0-2), cinnamon (3-5), lit bark (6-7), planed wood (8-10)
    'ca_bark': pk.make_ramp(['#2A1238', '#5A2438', '#93402E', '#C46C3C', '#EAA468', '#FFE0A8']),
    # mist, spray, foam, fog: blue-violet shade (0-2), silver blue (3-5), silver (6), cream (7-10)
    'ca_mist': pk.make_ramp(['#5468A0', '#8498C4', '#B4C4DC', '#DCE2EA', '#F8ECDC', '#FFFAEA']),
    # painted walls and warm lamp light: plum (0-1), brick rose (2-4), amber (5-6), gold (7-8), cream (9-10)
    'ca_lamp': pk.make_ramp(['#34183F', '#74304E', '#BC5448', '#F09048', '#FFCC74', '#FFF4CC']),
    # this picture's own: violet night (0-2), the material's own colour (4-6), warm light on it (8-10)
    'ca_taco_teal': pk.make_ramp(['#151A4A', '#17406E', '#14808C', '#2FB8A8', '#8CE0B4', '#FFF2B8']),
    'ca_taco_coral': pk.make_ramp(['#2C1648', '#6A2454', '#B83C54', '#EC6450', '#FF9A64', '#FFE0A0']),
    'ca_taco_gold': pk.make_ramp(['#33204E', '#74425A', '#BC7040', '#F0A038', '#FFC858', '#FFF0B0']),
    'ca_taco_cream': pk.make_ramp(['#2C2858', '#5A4E84', '#9C84A0', '#DCBCA8', '#FFE4B4', '#FFF8DC']),
    'ca_taco_ground': pk.make_ramp(['#17163C', '#2C2658', '#54386E', '#945464', '#D88C54', '#FFCC78']),
    'ca_taco_dark': pk.make_ramp(['#0E0E2A', '#1C1A40', '#302A58', '#54406A', '#8C6468', '#D8A070']),
    'ca_taco_denim': pk.make_ramp(['#12143C', '#1E2C62', '#34508C', '#5C7CA8', '#A8A8A4', '#F0D8A0']),
    'ca_taco_plum': pk.make_ramp(['#22143E', '#4E2460', '#8A3C7C', '#C46488', '#F09C8C', '#FFDCA8']),
    'ca_taco_green': pk.make_ramp(['#12243C', '#1C4C44', '#347C40', '#6CB03C', '#B4D850', '#F4F4A0']),
    'ca_taco_skin_a': pk.make_ramp(['#2A163C', '#5C2C48', '#945044', '#C87C50', '#F0AC70', '#FFE0A8']),
    'ca_taco_skin_b': pk.make_ramp(['#1C1030', '#3C1E38', '#643634', '#905438', '#C88450', '#F8C480']),
    'ca_taco_skin_c': pk.make_ramp(['#3A2448', '#744458', '#B4746A', '#E4A47C', '#FFCC98', '#FFECC4']),
    'ca_taco_silver': pk.make_ramp(['#2A2850', '#504C7C', '#8884A4', '#B8B0B8', '#E8D8C4', '#FFF4D8']),
})
FINE = ('ca_dusk',)                   # ramps laid in quarter steps; the others in half steps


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


# ---- the night: plans of the art version and the face, rows and columns by hand

PLAN = {
    True: dict(
        sky=[(0, 2.0), (14, 3.0), (28, 4.2), (40, 5.4), (50, 6.2)],
        nose=3, corner=9, tail=49, roof=17, flap=(20, 26), hatch=(19, 41, 27, 40), counter=41, hem=52, kerb=55, feet=61,
        palms=[dict(foot=(4, 52), top=(5, 10), wide=2, crown='small'), dict(foot=(61, 58), top=(58, 9), wide=3, crown='large')],
        strings=[((5, 11), (57, 10), 2.9, 11)], big=7, moth=3.4, stars=[(22, 2), (34, 5), (45, 2), (13, 5)]),
    False: dict(
        sky=[(0, 1.6), (12, 2.4), (26, 3.4), (34, 3.9), (44, 5.2), (54, 5.8)],
        nose=3, corner=8, tail=47, roof=29, flap=(31, 35), hatch=(17, 39, 36, 47), counter=48, hem=56, kerb=58, feet=62,
        palms=[dict(foot=(3, 56), top=(4, 19), wide=1, crown='small'), dict(foot=(63, 62), top=(61, 9), wide=2, crown='small')],
        strings=[((46, 29), (61, 12), 2.6, 4)], big=3, moth=3.2, stars=[(3, 4), (50, 3), (12, 12), (49, 17), (9, 7)]),
}


def glow_at(P, x, y):
    """How much of the hatch's light reaches a place on the pavement, 0..1."""
    h = P['hatch']
    cx = (h[0] + h[1]) / 2
    far = np.maximum(np.abs(x - cx) - 7, 0)
    return 1 / (1 + (far / 13) ** 2 + (np.maximum(y - P['kerb'] - 1, 0) / 9.5) ** 2)


# crowns of fan palms, drawn by hand: f frond, l a paler tip, k the dark heart, d the dry skirt
CROWNS = {
    'small': ['....l..l...',
              '.l..ff.f.l.',
              '..ffffff.f.',
              'lf.fkkfff.l',
              '..ffkkkff..',
              'lff.kkk.ffl',
              'f..f.dkf..f',
              '..f..dd.f..',
              '..l..d..l..'],
    'large': ['......l...l....',
              '..l...ff.ff..l.',
              '...ff.ffff.ff..',
              'l...fffffffff.l',
              '.fffffkkkffffff',
              'l..ffkkkkkff..l',
              '.ffffkkkkkffff.',
              'ff..f.kkkk.f.ff',
              'l.ff..kkdk..f.l',
              '..f..f.ddd.ff..',
              '..l..f.dd...f..',
              '.....l.dd...l..'],
}
CROWN_INK = dict(f=('ca_pine', 1.8), l=('ca_pine', 3.2), k=('ca_pine', 0.4), d=('ca_taco_dark', 2.6))


def palm(T, foot, top, wide, crown):
    """A tall fan palm: a slim curving trunk and a ragged round crown over its dry skirt."""
    (fx, fy), (tx, ty) = foot, top
    for y in range(int(ty), int(fy) + 1):
        x = int(round(tx + (fx - tx) * ((y - ty) / (fy - ty)) ** 1.5 - (wide - 1) / 2))
        for i in range(wide):
            T.dot(x + i, y, 'ca_taco_dark', 2.4 if i == 0 and wide > 1 else 1.2)
    rows = CROWNS[crown]
    T.sprite(rows, tx - len(rows[0]) // 2, ty + len(rows) // 2 - 1, CROWN_INK)


def string_of(S, p, art):
    """The bulbs of one slack string at pose p: [(x, row)], swaying a pixel once a loop, and the wire's points."""
    (x0, y0), (x1, y1), sag, n = S
    out, wire = [], []
    push = 0.9 * math.sin(2 * math.pi * p / BEATS)
    for i in range(0, 8 * (n + 1) + 1):
        t = i / (8 * (n + 1))
        b = 4 * t * (1 - t)
        q = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * b
        if art or q[0] >= 56.5:                           # on the face nothing sways beside the clock
            q = q[0], q[1] + push * b
        wire.append(q)
        if i % 8 == 0 and 0 < i < 8 * (n + 1):
            out.append((int(round(q[0])), int(round(q[1]))))
    thin = []
    for q in [(int(round(x)), int(round(y))) for x, y in wire]:
        if thin and q == thin[-1]:
            continue
        if len(thin) > 1 and max(abs(q[0] - thin[-2][0]), abs(q[1] - thin[-2][1])) == 1:
            thin.pop()                                    # no corners in a line one pixel wide
        thin.append(q)
    return out, thin


def truck(T, P):
    """The truck without what moves in it: the turned-away front, the painted side, the hatch with its lit room, flap and counter."""
    x0, x1, nose, roof, hem = P['corner'], P['tail'], P['nose'], P['roof'], P['hem']
    hx0, hx1, hy0, hy1 = P['hatch']
    c = P['counter']
    side = (XX >= x0) & (XX <= x1) & (YY >= roof) & (YY <= hem) & ~((YY == roof) & (XX == x1))
    reach = np.hypot(np.maximum(np.maximum(hx0 - XX, XX - hx1), 0), np.maximum(np.maximum(hy0 - YY, YY - hy1 - 1), 0))
    lit = 2.6 * np.exp(-reach / 4.5) + 0.8 * np.clip((XX - x0) / (x1 - x0), 0, 1)
    T.put(side, 'ca_taco_teal', whole(4.2 + lit, 2))
    # the front, turned away from the light
    slope = np.round((x0 - XX) * 0.5)
    front = (XX >= nose) & (XX < x0) & (YY >= roof + 1 + slope) & (YY <= hem - np.round((x0 - XX) * 0.3))
    T.put(front, 'ca_taco_teal', 2.6)
    T.put(front & (YY <= roof + 2 + slope), 'ca_taco_cream', 3.6)
    glass = front & (XX > nose) & (XX < x0 - 1) & (YY >= roof + 5 + slope) & (YY <= roof + 13 + slope)
    T.put(glass, 'ca_dusk', 1.0)
    T.put(glass & (XX + YY - roof >= 13) & (XX + YY - roof <= 15), 'ca_dusk', 4.0)
    T.put(side & (YY == roof), 'ca_taco_cream', whole(6.0 + 0.6 * lit, 2))
    # the bands: coral, a cream line, then turquoise again down to a dark hem
    for on in (side, front):
        dim = 0 if on is side else 3.0
        down = slope * 0 if on is side else -np.round((x0 - XX) * 0.2)
        T.put(on & (YY >= c + 2 + down) & (YY <= c + 3 + down), 'ca_taco_coral', whole(4.6 + 0.8 * lit - 0.6 * dim, 2))
        T.put(on & (YY == c + 4 + down), 'ca_taco_cream', whole(5.6 + 0.8 * lit - 0.8 * dim, 2))
    T.put(side & (YY == hem), 'ca_taco_dark', 2)
    T.put(front & (YY >= c + 6) & (YY <= c + 7) & (XX == x0 - 2), 'ca_taco_cream', 7)          # the near lamp, unlit
    T.put((XX >= nose - 1) & (XX < x0) & (YY == hem - 1), 'ca_taco_silver', 4)                  # bumper
    # the driver's side window
    dx0, dx1 = x0 + 2, hx0 - 5
    T.put((XX >= dx0) & (XX <= dx1) & (YY >= roof + 3) & (YY <= roof + 9), 'ca_dusk', 1.4)
    T.put((XX >= dx0) & (XX <= dx1) & (YY >= roof + 3) & (YY <= roof + 9) & (XX - dx0 + YY - roof == 8), 'ca_dusk', 4.4)
    # painted by hand: half a marigold sun with its rays by the hatch
    sx, sy = (x0 + hx0 - 1) // 2, c + 1
    T.sprite(['...l...', '.l...l.', '.......', 'l.lyy.l', '.lyyyy.', '.yyyyy.'], sx - 3, sy, dict(l=('ca_taco_gold', 7.6), y=('ca_taco_gold', 6.2)))
    # wheels in their arches
    for wx in P.get('wheels', (x0 + 7, x1 - 8)):
        r = np.hypot(XX - wx, YY - hem)
        T.put(side & (r <= 4.6), 'ca_taco_dark', 0.6)
        T.put((r <= 3.5), 'ca_taco_dark', 1.6)
        for dx, dy, st in ((0, -1, 4.2), (1, -1, 3.4), (0, 0, 3.4), (1, 0, 2.8)):
            T.dot(wx + dx, hem + dy, 'ca_taco_silver', st)
    # the hatch: its frame, the lit wall, a shelf
    T.put((XX >= hx0 - 1) & (XX <= hx1 + 1) & (YY >= hy0 - 1) & (YY <= hy1), 'ca_taco_cream', 7.0)
    room = (XX >= hx0) & (XX <= hx1) & (YY >= hy0) & (YY <= hy1)
    T.put(room, 'ca_lamp', whole(9.2 - 1.8 * (YY - hy0) / (hy1 - hy0) - 0.5 * np.abs(XX - 30) / 11, 2))
    T.put(room & (YY == hy0), 'ca_lamp', 6.4)
    # the flap, seen from below: stripes that widen toward its outer edge
    f0, f1 = P['flap']
    for y in range(f0, f1 + 1):
        t = (f1 - y) / (f1 - f0)
        a, b = hx0 - 1 - 2.4 * t, hx1 + 1 + 2.4 * t
        for x in range(int(round(a)), int(round(b)) + 1):
            k = int((x - a) / (b - a + 1) * 9)
            s = 8.6 - 2.2 * t
            T.dot(x, y, 'ca_taco_cream' if k % 2 else 'ca_taco_coral', s + (0.4 if k % 2 else -1.6))
    for x in range(int(round(hx0 - 3.4)), int(round(hx1 + 3.4)) + 1):
        T.dot(x, f0, 'ca_taco_gold', 5.0)
    # the counter
    T.put((XX >= hx0 - 2) & (XX <= hx1 + 2) & (YY == c), 'ca_taco_cream', 9.4)
    T.put((XX >= hx0 - 2) & (XX <= hx1 + 2) & (YY == c + 1), 'ca_taco_silver', 3.4)
    # the menu: a dark board with plain coloured blocks
    mx = hx1 + 4
    T.put((XX >= mx - 1) & (XX <= mx + 3) & (YY >= hy0) & (YY <= hy0 + 8), 'ca_taco_dark', 1.6)
    T.sprite(['rry', 'rry', 'wgg', 'wgg', 'ypp', 'ypp', 'rrw'], mx, hy0 + 7, dict(
        r=('ca_taco_coral', 6), y=('ca_taco_gold', 6.6), w=('ca_taco_cream', 7.4), g=('ca_taco_green', 5), p=('ca_taco_plum', 5.4)))


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    s = np.interp(YY, *zip(*P['sky']))
    near = np.full((N, N), 99.0)
    for S in P['strings']:
        for x, y in string_of(S, 0, art)[1]:
            near = np.minimum(near, np.hypot(XX - x, YY - y))
    halo = 1.5 * np.exp(-(near / 3.4) ** 2)
    if not art:
        halo = halo * np.clip((XX - 54) / 4, 0, 1)
    T.put(YY < N, 'ca_dusk', whole(np.clip(s + halo, 0, 9), 4))
    for x, y in P['stars']:
        T.dot(x, y, 'ca_dusk', 4.6)
    # what is left of the city: dark round trees, a low roof, a few plain lights
    far = P['kerb'] - 9
    skyline = far + 3.2 * (vn(XX, 0 * XX, 5.0, 8) - 0.5) + 3 * (XX > 54)
    T.put(YY >= np.round(skyline), 'ca_taco_dark', whole(1.6 + 0.8 * (YY < skyline + 2), 2))
    for x, y in ((54, far + 2), (58, far + 3), (1, far + 4)):
        T.dot(x, y, 'ca_taco_gold', 5.4)
    for q in P['palms'][:1]:
        palm(T, **q)
    # the street, then the pavement with its kerb
    k = P['kerb']
    T.put(YY >= P['hem'] - 1, 'ca_taco_dark', 1.2)
    truck(T, P)
    T.put(YY >= k, 'ca_taco_ground', 0)
    _STILL[art] = T, s
    return _STILL[art]


# ---- people, drawn by hand: h hair, H its lit edge, s skin, t top, T the sleeve, j trousers, b shoes, m a second colour

PEOPLE = {
    'a': dict(ink=dict(h=('ca_taco_dark', 1.6), s=('ca_taco_skin_a', 5), t=('ca_taco_gold', 5), T=('ca_taco_gold', 3.6), j=('ca_taco_denim', 3.6), b=('ca_taco_cream', 5)),
              side=['..hhh..', '.shhhh.', '.sshhh.', '..shhhh', '..tthhh', '.tttthh', '.ttTtt.', '.ttTtt.', '.tTTtt.', '..sjjj.'],
              back=['..hhh..', '.hhhhh.', '.hhhhh.', '..hhh..', '.thhht.', 'tthhhtt', 'TtthttT', 'TtttttT', '.ttttt.', '.jjjjj.'],
              hold=['..hhh..', '.shhhh.', '.sshhh.', '..shhhh', '..tthhh', '.tttthh', '.tTTtt.', 'sTTttt.', '..tttt.', '..jjjj.']),
    'b': dict(ink=dict(h=('ca_taco_dark', 0.8), s=('ca_taco_skin_b', 5), t=('ca_taco_cream', 4.9), T=('ca_taco_cream', 3.4), j=('ca_taco_dark', 4.2), b=('ca_taco_dark', 2.4)),
              side=['..hhh..', '.shhhh.', '.sshhs.', '.sssss.', '..sss..', '.ttttt.', '.tttttt', '.tTTttt', '.ttTttt', '.tsTtt.', '.sjjjj.'],
              back=['..hhh..', '.hhhhh.', '.hhhhh.', '.shhhs.', '..sss..', '.ttttt.', 'ttttttt', 'TtttttT', 'sttttts', 'sttttts', '.jjjjj.'],
              hold=['..hhh..', '.shhhh.', '.sshhs.', '.sssss.', '..sss..', '.ttttt.', '.tttttt', '.TTTttt', 'sssttt.', '..tttt.', '..jjjj.']),
    'c': dict(ink=dict(h=('ca_taco_silver', 5.6), s=('ca_taco_skin_c', 5), t=('ca_taco_plum', 4.6), T=('ca_taco_plum', 3.2), j=('ca_taco_dark', 2.8), b=('ca_taco_coral', 4)),
              side=['..hhh..', '.shhhh.', '.sshhh.', '..shh..', '.ttttt.', '.tttttt', '.ttTttt', '.ttTttt', '.jjsjj.'],
              back=['..hhh..', '.hhhhh.', '.hhhhh.', '..hhh..', '.ttttt.', 'ttttttt', 'TtttttT', 'sttttts', '.jjjjj.'],
              hold=['..hhh..', '.shhhh.', '.sshhh.', '..shh..', '.ttttt.', '.tTTttt', 'sTTttt.', '.ttttt.', '.jjjjj.']),
    'd': dict(ink=dict(h=('ca_bark', 4.4), s=('ca_taco_skin_c', 4.6), t=('ca_taco_green', 5), T=('ca_taco_green', 4), j=('ca_taco_denim', 4), b=('ca_taco_cream', 5)),
              side=['.hhh.', 'shhhh', 'sshh.', '.ttt.', 'tttt.', 'ttTt.'],
              back=['.hhh.', 'hhhhh', '.hhh.', '.ttt.', 'ttttt', 'ttttt'],
              hold=['.hhh.', 'shhhh', 'sshh.', '.ttt.', 'tttt.', 'ttTt.']),
}
LEGS = {
    'side': ['..jjj..', '..jjj..', '..j.jj.', '..b.bb.'],
    'back': ['.jj.jj.', '.jj.jj.', '.jj.jj.', '.bb.bb.'],
    'stride': ['..jjj..', '.jjjjj.', '.jj..jj', '.b...b.'],
    'pass': ['..jjj..', '..jjj..', '...jj..', '...bb..'],
}
SMALL = {'side': ['.jjj.', '.j.j.', '.b.b.'], 'back': ['.jjj.', '.j.j.', '.b.b.'], 'stride': ['.jjj.', 'jj.jj', 'b...b'], 'pass': ['.jjj.', '..jj.', '..bb.']}
PARTIES = [[('a', 0)], [('b', 0)], [('c', 0), ('d', 6)]]         # who waits together, and how far behind
TACOS = ['..gr..wg.', '.wYYgrYYg', 'gYyyoYyyr', 'YyyooyyyY', 'ccccccccc', '.qqqqqqq.']
TACO_INK = dict(g=('ca_taco_green', 6.6), w=('ca_taco_cream', 9.8), r=('ca_taco_coral', 5.4), y=('ca_taco_gold', 6.4), Y=('ca_taco_gold', 8), o=('ca_taco_dark', 2.4),
                c=('ca_taco_silver', 7.4), q=('ca_taco_denim', 4.6))


def figure(T, P, who, x, foot, body, legs):
    """One person, lit from the hatch: the edge that looks at it is warm, the side that looks at us stays in soft shade."""
    W = PEOPLE[who]
    rows = W[body] + (SMALL if who == 'd' else LEGS)[legs]
    h = P['hatch']
    cx = (h[0] + h[1]) / 2
    for j, row in enumerate(rows):
        y = foot - len(rows) + 1 + j
        cells = [i for i, ch in enumerate(row) if ch != '.']
        mid = x + (cells[0] + cells[-1]) / 2
        e = 1 / (1 + ((mid - cx) / 17) ** 2)
        for i in cells:
            ramp, s = W['ink'][row[i]]
            s += 1.3 * e - 0.8
            edge = (i == cells[0] and mid > cx - 2) or (i == cells[-1] and mid < cx + 2)
            if edge:
                s += 2.0 * e + 0.5
            elif (i == cells[-1] and mid > cx + 4) or (i == cells[0] and mid < cx - 4):
                s -= 0.9
            if j > len(rows) - 4:
                s -= 0.5
            T.dot(x + i, y, ramp, s)


# ---- what happens when: three servings a loop

STARTS = (0, 11, 22, BEATS)
# the poses of a serving on which each of these begins, spread so that not everybody steps at once
LEAVES, FIRST, SECOND, JOINS, SERVED = 2, 3, 4, 6, 8


def moment(p):
    """Which serving pose p is in, and how far: the last one is a pose shorter and starts a pose late."""
    n = max(i for i in range(3) if STARTS[i] <= p)
    q = p - STARTS[n]
    return n, q + (n == 2)


def line(P, p):
    """Everybody at pose p: (party, x of its left edge, row of its feet, body, legs, has a plate), far ones first."""
    n, q = moment(p)
    f, s0 = P['feet'], P['hatch'][0] + 4
    s1, s2 = s0 + 12, s0 + 24
    out = []
    walk = ('stride', 'pass')

    def go(a, b, begin, step, q, every=1):
        """Where somebody is who walks from a to b, `step` pixels every `every` poses from pose `begin` on, and his legs."""
        n = max(0, (q - begin) // every + 1)
        d = min(n * step, abs(b - a))
        return a + d * (1 if b > a else -1), ('side' if d in (0, abs(b - a)) else walk[n % 2])
    # the one who joins the end; the two in the line step by turns, so that never all of them move at once
    x, legs = go(s2 + 18, s2, JOINS, 3, q)
    out.append((n, x, f, 'side', legs, False))
    x, legs = go(s2, s1, SECOND, 3, q, 2)
    out.append(((n + 2) % 3, x, f, 'side', legs, False))
    x, legs = go(s1, s0, FIRST, 3, q, 2)
    out.append(((n + 1) % 3, x, f, 'back' if x == s0 else 'side', 'back' if x == s0 else legs, False))
    # the one who has just been served walks off with the plate
    for n2, q2 in ((n, q), ((n + 2) % 3, q + 11)):
        x, legs = go(s0 - 1, -26, LEAVES, 3, q2)
        if x > -24:
            out.append((n2, x, f + 1, 'hold', legs, True))
    return out


def kitchen(T, P, p):
    """What moves inside: the cook, the plancha, the turning spit; and what stands on the counter."""
    n, q = moment(p)
    hx0, hx1, hy0, hy1 = P['hatch']
    low = P['counter'] - 1                                # the last row above the counter
    # the plancha: steel with its glowing edge, and what is on it
    T.put((XX >= hx0) & (XX <= hx0 + 8) & (YY >= low - 2) & (YY <= low), 'ca_taco_dark', 2.4)
    T.put((XX >= hx0) & (XX <= hx0 + 8) & (YY == low - 2), 'ca_taco_dark', 4.2)
    T.put((XX >= hx0) & (XX <= hx0 + 8) & (YY == low), 'ca_taco_coral', 6.0)
    for x, w in ((1, 2), (6, 2)):
        T.put((XX >= hx0 + x) & (XX < hx0 + x + w) & (YY == low - 3), 'ca_bark', 4.0)
    # the cook, facing the plancha
    x, y = hx0 + 10, low - 9
    rows = ['.kkkk', '.kkkk', 'sshhh', 'sssh.', '.ttt.', 'tttttt', 'Taattt', 'aaaaat', 'aaaaat', 'aaaaat']
    ink = dict(k=('ca_taco_denim', 2.4), h=('ca_taco_dark', 1.0), s=('ca_taco_skin_a', 5.6), t=('ca_taco_dark', 2.6), T=('ca_taco_dark', 3.6), a=('ca_taco_cream', 8.4))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink:
                T.dot(x + i, y + j, *ink[ch])
    lift = {3: 1, 4: 2, 5: 1}.get(q, 0)
    if q < SERVED:                                             # the arm with the spatula, and the piece that flips
        for i in range(3):
            T.dot(x - 1 - i, y + 6 - (lift * i) // 2, 'ca_taco_skin_a', 5.2)
        T.dot(x - 4, y + 7 - lift, 'ca_taco_dark', 3)
        T.dot(x - 5, y + 7 - lift, 'ca_taco_dark', 3)
        if lift:
            T.put((XX >= hx0 + 3) & (XX <= hx0 + 4) & (YY == low - 4 - 2 * lift), 'ca_bark', 4.6)
        else:
            T.put((XX >= hx0 + 3) & (XX <= hx0 + 4) & (YY == low - 3), 'ca_bark', 4.0)
    else:
        T.put((XX >= hx0 + 3) & (XX <= hx0 + 4) & (YY == low - 3), 'ca_bark', 4.0)
    # the spit: pineapple, the cone of meat, the heater's glow
    sx = hx1 - 4
    top = hy0 + 2
    T.put((XX >= hx1) & (XX <= hx1) & (YY >= top + 1) & (YY <= low - 1), 'ca_taco_coral', 6.4)
    T.dot(sx, top - 1, 'ca_taco_green', 4.6)
    for x in (-1, 0, 1):
        T.dot(sx + x, top, 'ca_taco_gold', 7.6)
    for j in range(low - top - 1):
        half = 2.4 - 1.9 * j / (low - top - 2)
        for x in range(-2, 3):
            if abs(x) <= half + 0.25:
                spin = (x + p + j) % 4 == 0
                T.dot(sx + x, top + 1 + j, 'ca_taco_coral', 4.6 + 1.0 * (x > 0) - 1.6 * (x == -2) - 1.3 * spin)
    T.dot(sx, low, 'ca_taco_silver', 4)
    # limes and two salsa bottles
    for x, ramp in ((hx0 + 16, 'ca_taco_coral'), (hx0 + 14, 'ca_taco_green')):
        T.dot(x, low - 2, 'ca_taco_cream', 8)
        T.dot(x, low - 1, ramp, 5.4)
        T.dot(x, low, ramp, 4.8)
    return q


def plate(T, x, y, light=0.0, full=True):
    """A plate of tacos, or an empty one, its bottom row on y."""
    T.sprite(TACOS if full else TACOS[4:], x, y, TACO_INK, light=light)


def steam(P, p, art):
    """The steam off the plancha: three rolls a loop, each rising under the flap, over its edge and off into the dark."""
    amount = np.zeros((N, N))
    hx0, _, hy0, hy1 = P['hatch']
    path = [(hx0 + 4, hy1 - 4), (hx0 + 3, hy0 + 3), (hx0 + 1, P['flap'][0] + 1), (hx0 + 3, P['roof'] - 5), (hx0 + 8, P['roof'] - 12), (hx0 + 14, P['roof'] - 17)]
    for n in range(3):
        for i, lag in enumerate((0, 1.6, 3.4)):
            t = ((p - STARTS[n] - 3 - lag) % BEATS) / 19
            if t >= 1:
                continue
            u = t * 5
            x = np.interp(u, range(6), [a for a, _ in path]) + (0, 1.4, -1.2)[i]
            y = np.interp(u, range(6), [b for _, b in path])
            r = 1.3 + 3.6 * t
            wob = 1 + 0.8 * (vn(XX - x + 30, YY - y + 30, 2.6, 5 + i) - 0.5)
            d = np.hypot((XX - x) / (1.15 * r * wob), (YY - y) / (r * wob))
            amount = np.maximum(amount, np.clip(1.5 * (1 - d), 0, 1) * min(1, 5 * t) * (1 - t) ** 0.7)
    if not art:
        amount = amount * np.clip((YY - 28) / 4, 0, 1)
    return whole(np.clip(0.85 * amount, 0, 0.8), 10)


def moth(S, P, p, art):
    """Where the moth is: round the largest bulb, once every half loop."""
    bulbs = string_of(S, p, art)[0]
    x, y = bulbs[P['big']]
    a = 2 * math.pi * (2 * p / BEATS) + 0.6
    return int(round(x + 0.5 + P['moth'] * math.cos(a))), int(round(y + 0.5 + 0.9 * P['moth'] * math.sin(a)))


def frame_at(p, art):
    P = PLAN[art]
    B, _ = still(art)
    T = Tones()
    T.step, T.name, T.names = B.step.copy(), B.name.copy(), list(B.names)
    q = kitchen(T, P, p)
    people = line(P, p)
    # the pavement: the hatch's pool, less the shadows
    k = P['kerb']
    e = glow_at(P, XX, YY)
    cx = (P['hatch'][0] + P['hatch'][1]) / 2
    shade = np.zeros((N, N))
    for party, x, foot, *_ in people:
        for who, dx in PARTIES[party]:
            fx = x + dx + (2 if who == 'd' else 3)
            t = (YY - foot) / 11
            on = (t >= 0) & (np.abs(XX - fx - (fx - cx) * t) <= (1.6 if who == 'd' else 2.4) + 0.8 * t)
            shade = np.where(on, np.maximum(shade, 0.6 - 0.2 * t), shade)
    s = 1.4 + 7.4 * e * (1 - shade) + 0.5 * (vn(XX * 0.5, YY, 1.6, 4) - 0.5)
    joint = (np.abs(XX - cx - (XX * 0 + 24) * (1 + (YY - k) / 14)) < 0.5) | (np.abs(XX - cx + 17 * (1 + (YY - k) / 14)) < 0.5)
    s = s - 0.9 * joint + 1.2 * (YY == k)
    T.put(YY >= k, 'ca_taco_ground', whole(np.clip(s, 0, 9.6), 2))
    if q >= SERVED - 1:                                   # an empty plate first, then the tacos on it
        plate(T, P['hatch'][0] + 1, P['counter'] - 1, full=q >= SERVED)
    for q2 in P['palms'][1:]:
        palm(T, **q2)
    im = np.zeros((N, N, 3))
    T.lay(im)
    a = steam(P, p, art)[..., None]
    warm = colours('ca_mist', np.clip(3.6 + 5.0 * (YY - P['roof'] + 6) / 14, 3.6, 8.6))
    im = im * (1 - a) + warm * a
    F = Tones()
    for party, x, foot, body, legs, has in people:
        for who, dx in PARTIES[party][::-1]:
            if (-2 if who == 'd' else -4) < x + dx < 61:                          # nothing once most of somebody is off the panel
                figure(F, P, who, x + dx, foot, body, legs)
        if has:
            plate(F, x - 8, foot - (6 if party != 2 else 5), light=-0.6)
    x, foot, body = people[2][1], people[2][2], people[2][3]
    if body == 'back' and q >= 9:                       # reaching up for the plate
        W = PEOPLE[PARTIES[people[2][0]][0][0]]
        top = foot - len(W['back']) - 3
        for dx, dy, ch in ((0, 4, 't'), (-1, 3, 't'), (-1, 2, 's'), (-2, 1, 's')):
            F.dot(x + dx, top + dy, W['ink'][ch][0], W['ink'][ch][1] + 1.6)
    F.lay(im)
    for S in P['strings']:
        bulbs, wire = string_of(S, p, art)
        for x, y in wire:
            if 0 <= x < N and 0 <= y < N:
                im[y, x] = colours('ca_taco_dark', np.array(1.4))
        for i, (x, y) in enumerate(bulbs):
            for dx, dy, st in ((0, 0, 7.4), (0, 1, 9.6)) + (((1, 0, 7.4), (1, 1, 9.8), (0, 2, 8.4), (1, 2, 8.4)) if S is P['strings'][0] and i == P['big'] else ()):
                if 0 <= x + dx < N and 0 <= y + dy < N:
                    im[y + dy, x + dx] = colours('ca_lamp', np.array(st))
    x, y = moth(P['strings'][0], P, p, art)
    for dx, dy, c in (((0, 0, '#F4E8E0'), (1, 0, '#B8A4C8')), ((0, 0, '#F4E8E0'), (1, -1, '#D8C8D8')))[p % 2]:
        if 0 <= x + dx < N and 0 <= y + dy < N:
            im[y + dy, x + dx] = rgb(c)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'evening')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ca_dusk', i / 10))) for t in TEXT_DARK for i in range(round(SKY_SAFE * 10) + 1)) >= 4.6
    skies = {'night': [(y, pk.shade('ca_dusk', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
