"""Inuvik: a street of brightly painted terraces on piles at a long violet dusk, the town's raised pipes running past, someone walking a dog.

The picture: early September above the Arctic Circle, the sun just gone behind the houses: indigo above, rose and peach along the horizon. The houses are modern two-storey terraces under one long low roof, each home painted from edge to edge in its own colour, standing on short piles because the ground below is frozen. In front of them runs the insulated silver duct that carries water and heat, about a metre above the ground on short even supports, with a branch to every house; where a path goes through between two terraces it steps up, across and down again in one square arch.

Scale, measured on the drawing. The walker and the duct: 7.5 px to the metre, so a grown person is 13 px, the dog 5 px at the shoulder (0.65 m) and the duct 4 px thick with 5 px of air below it, its top 1.2 m up. The houses stand further back: 4.4 px to the metre in the art (door 9 px, piles 4 px), 3.6 on the face.

The story, one a loop: someone in a yellow jacket walks past with the dog; the dog stops to smell the grass, looks up and runs to catch up; both leave on the right, the street is empty for a moment, and they come in again on the left. A window goes on and later off, and one star after another comes out and eases back.

The face: plain sky for the clock and date; the roofs begin below them, and nothing changes at columns 10 to 54 above row 28.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'inuvik-long-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Inuvik", "category": "creative",
        "description": "Brightly painted houses stand on piles along a street in Inuvik at a long violet dusk, raised pipes running past, as someone walks a dog under the first stars. #inuvik #northwestterritories #pixelart"}
# the series' light pair, for dusk and night: a clock in green-white and a date in birch gold
TEXT_LIGHT = ('#F4FFEE', '#FFD98A')

# The series' ramps that this picture uses, then its own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # long violet dusk: deep indigo (0-1), violet (2-3), mauve (4-5), rose (6-7), apricot (8-9), pale gold (10)
    'nt_dusk': pk.make_ramp(['#1C2260', '#473F92', '#8260B2', '#CC84B0', '#FFAE92', '#FFE2AC']),
    # deep indigo night: ink (0-1), indigo (2-3), blue violet (4-5), slate blue (6-7), star white (9-10)
    'nt_night': pk.make_ramp(['#070826', '#10144A', '#1F2C72', '#42589C', '#9CB0DC', '#FBFCEC']),
    # birch and aspen leaf in September, lit: plum brown (0-1), russet (2-3), amber (4-5), gold (6-7), yellow (8), pale (9-10)
    'nt_gold_leaf': pk.make_ramp(['#40284C', '#8C4C34', '#D28A22', '#F9BE2C', '#FFE064', '#FFF6BC']),
    # spruce, dark and lit: ink blue (0-1), spruce (2-3), green (4-5), sunlit olive (6-7), gold green (8-10)
    'nt_spruce': pk.make_ramp(['#0A1C3C', '#113A48', '#23583E', '#567C3C', '#A4AC4C', '#ECDC8A']),
    # birch bark: slate marks (0-1), blue shade (2-4), pearl (5-6), birch white (7-8), sunlit (9-10)
    'nt_birch': pk.make_ramp(['#2A2E54', '#667AA4', '#A4B4D0', '#DCDEE0', '#FFF4DC', '#FFFFF2']),
    # red paint: violet shade (0-1), wine (2-3), red (4-5), warm red (6-7), in lamplight (8-10)
    'nt_red_paint': pk.make_ramp(['#30184C', '#782448', '#C83A3E', '#EE6A48', '#FFAC6C', '#FFE6AE']),
    # yellow paint: violet shade (0-1), ochre plum (2-3), mustard (4-5), yellow (6-7), in lamplight (8-10)
    'nt_yellow_paint': pk.make_ramp(['#3E2E5C', '#8C6048', '#D89C38', '#F8CA4A', '#FFE488', '#FFF8CC']),
    # teal paint: indigo shade (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), in lamplight (8-10)
    'nt_teal_paint': pk.make_ramp(['#162452', '#17566E', '#22948E', '#5CC6A8', '#B8E6B0', '#FAFAD0']),
    # blue paint: indigo shade (0-1), deep blue (2-3), blue (4-5), sky blue (6-7), in lamplight (8-10)
    'nt_blue_paint': pk.make_ramp(['#161C54', '#26468C', '#3C78C8', '#78AAE2', '#C4D8E4', '#FFF6DA']),
    # violet paint: indigo shade (0-1), plum (2-3), violet (4-5), lilac (6-7), in lamplight (8-10)
    'nt_violet_paint': pk.make_ramp(['#221A54', '#4C3688', '#805ABA', '#B090DA', '#E6C8DC', '#FFF2DC']),
    # white paint, snow on far peaks: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nt_white': pk.make_ramp(['#4660A2', '#849CCC', '#C0CCE2', '#EEE8E2', '#FFF6E2', '#FFFFF8']),
    # boardwalk and dock, silvered: violet (0-1), brown grey (2-3), driftwood (4-5), warm silver (6-7), pale (8-10)
    'nt_board': pk.make_ramp(['#2C2648', '#5A4C5E', '#8E7A74', '#BEA68E', '#E6D0AC', '#FFF4D6']),
    # roofs, iron, boots, dark glass: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'nt_iron': pk.make_ramp(['#080A28', '#1C2446', '#3A466A', '#6E7E9A', '#B0BAC8', '#F2EEE0']),
    # lamp and lit window: indigo (0-1), plum (2-3), russet (4-5), amber (6-7), honey (8), cream (9-10)
    'nt_lamp': pk.make_ramp(['#1A1C58', '#583060', '#B85A48', '#FAA63E', '#FFDA78', '#FFFADC']),
    # Dall sheep, swan, eagle's head: blue violet (0-1), lilac (2-3), pearl (4-5), warm white (6-8), white (9-10)
    'nt_fleece': pk.make_ramp(['#50609A', '#8E9CC8', '#C6CCDE', '#F0E8DC', '#FFF8E6', '#FFFFFA']),
    # goose's head, raven, loon: blue black (0-2), slate (3-5), silver (6-7), white (9-10)
    'nt_goose': pk.make_ramp(['#06081E', '#1A203E', '#464E6C', '#8C92A4', '#D4D4D4', '#FFFCF0']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nt_skin': pk.make_ramp(['#341A30', '#6C3C36', '#A66A48', '#D69A6C', '#F4C69C', '#FFEAD4']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'nt_hair': pk.make_ramp(['#0A0A22', '#241A30', '#4C303A', '#805644', '#B88860', '#EAC496']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'nt_blue_cloth': pk.make_ramp(['#121A4C', '#244480', '#4476B4', '#7CA8D8', '#BCD6EC', '#F8F8F0']),
    # yellow cloth and rubber: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nt_yellow_cloth': pk.make_ramp(['#4C2C50', '#9C5E3C', '#E0A034', '#FED04E', '#FFEA98', '#FFFCE0']),
    # the ground at dusk: ink violet (0-1), plum (2-3), mauve (4-5), dusty rose (6), then lamplight: amber (7-8), honey (9-10)
    'nt_inuvik_ground': pk.make_ramp(['#1E1A4C', '#46346C', '#75558A', '#B07C8E', '#F2AE6C', '#FFE0A0']),
    # the duct's silver under this sky: indigo (0-1), slate violet (2-3), blue steel (4-5), silver (6-7), rose white (8-10)
    'nt_inuvik_pipe': pk.make_ramp(['#1C2050', '#464E86', '#8088B4', '#BCC4DC', '#F2E4EC', '#FFF8F0']),
})
FINE = ('nt_dusk',)          # ramps laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- the street

def box(T, x0, y0, x1, y1, ramp, step):
    """A filled rectangle, both corners included."""
    T.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), ramp, step)


def sky(T, stops):
    """The dusk: stops of (row, step of nt_dusk), laid in quarter steps."""
    T.put(YY < N, 'nt_dusk', whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4))


def pane(T, x, y, w, h, lit):
    """A window in a pale frame: lit, 0 dark glass with the dusk in its top row .. 1 a warm room. Wide ones have one upright bar, off the middle."""
    box(T, x - 1, y - 1, x + w, y + h, 'nt_white', 3.4)
    for r in range(h):
        for c in range(w):
            if lit > 0:
                T.dot(x + c, y + r, 'nt_lamp', 1.2 + lit * (7.6 - 0.5 * r - 1.2 * (c == w - 1)))
            else:
                T.dot(x + c, y + r, 'nt_lamp', 2.6 if r == 0 else 1.2 if c else 1.8)
    if w >= 5:
        box(T, x + 2, y, x + 2, y + h - 1, 'nt_white', 3.0)


def home(T, P, x, wide, ramp, up, low, door, doorlamp):
    """One home of a terrace: boards from edge to edge in its own colour. up, low: windows as (offset, width, lit), low may be None; door: its offset."""
    top, floor, foot = P['top'], P['floor'], P['foot']
    high = floor - top + 1
    box(T, x, top, x + wide - 1, floor, ramp, np.where(YY % 2 == 0, 5.2, 4.7) - 0.5 * (YY > floor - 3) + 0.4 * (YY < top + high * 0.4) + P['light'])
    box(T, x, top, x + wide - 1, top, ramp, 2.6)
    box(T, x, top, x, floor, 'nt_white', 4.2)
    pane(T, x + up[0], top + 3, up[1], P['pane'], up[2])
    tall = P['door']
    if low:
        pane(T, x + low[0], floor - tall + 2, low[1], P['pane'], low[2])
    d = x + door
    box(T, d - 1, floor - tall, d + 3, floor, 'nt_white', 3.4)
    box(T, d, floor - tall + 1, d + 2, floor, 'nt_iron', 2.8)
    T.dot(d + 2, floor - tall // 2 + 1, 'nt_lamp', 5.6)
    if doorlamp:
        box(T, d, floor - tall + 1, d + 2, floor - tall + 2, 'nt_lamp', 8.0)
    for i, y in enumerate(range(floor + 1, foot + 1)):          # the steps up to it, seen from the front
        box(T, d, y, d + 2, y, 'nt_board', 3.0 if i % 2 else 7.4)


def terrace(T, P, homes, end):
    """Homes side by side under one long low roof, on evenly spaced piles; end: (first, last) column of the shaded end wall, or None."""
    x0, x1 = homes[0][0], homes[-1][0] + homes[-1][1] - 1
    top, floor, foot = P['top'], P['floor'], P['foot']
    r1 = end[1] if end else x1
    box(T, x0, floor + 1, r1, foot, 'nt_inuvik_ground', 0.8)
    for x in range(x0 + 1, r1 + 1, P['bay']):
        box(T, x, floor + 1, x, foot, 'nt_board', 6.6)
    for h in homes:
        home(T, P, *h)
    if end:
        box(T, end[0], top, end[1], floor, homes[-1][2], np.where(YY % 2 == 0, 2.9, 2.5))
    for r, step in enumerate((6.0, 4.4, 2.4)):
        box(T, x0 - 1, top - 3 + r, r1 + (1 if r else 0), top - 3 + r, 'nt_iron', step)


def duct_h(T, x0, x1, y):
    """A level run of the round, clad duct, four rows deep: the sky along its top, a bright line, dark below; a band at every eighth column."""
    for r, step in enumerate(DUCT):
        for x in range(x0, x1 + 1):
            T.dot(x, y + r, 'nt_inuvik_pipe', step - 1.3 * (x % 8 == 3))


def duct_v(T, x, y0, y1):
    """An upright run: light on its left side."""
    for c, step in enumerate((6.4, 8.2, 5.2, 2.8)):
        box(T, x + c, y0, x + c, y1, 'nt_inuvik_pipe', step)

DUCT = (6.4, 8.4, 5.2, 2.8)


def pipes(T, P):
    """The raised duct along the street: level, on even supports, a branch to every home, and one square arch over the path."""
    y, g, (a, b), top = P['duct'], P['duct_foot'], P['arch'], P['arch_top']
    # its shadow on the ground
    T.step = np.where((YY >= g) & (YY <= g + 1) & ((XX < a) | (XX > b)), T.step - 1.2, T.step)
    for x in P['branches']:                      # from the duct back to the floor of the house
        for r in range(P['floor'] + 1, y):       # it fades into the shade under the floor
            T.dot(x, r, 'nt_inuvik_pipe', 6.8 - 1.2 * max(0, P['foot'] - r))
            T.dot(x + 1, r, 'nt_inuvik_pipe', 4.0 - 0.7 * max(0, P['foot'] - r))
    for x in range(P['leg'], N, 8):
        if x + 1 < a or x > b:
            box(T, x, y + 4, x, g, 'nt_board', 5.4)
            box(T, x + 1, y + 4, x + 1, g, 'nt_board', 2.4)
    duct_h(T, 0, a + 3, y)
    duct_h(T, b - 3, N - 1, y)
    duct_v(T, a, top, y + 1)
    duct_v(T, b - 3, top, y + 1)
    duct_h(T, a, b, top)
    for x, right in ((a, 0), (b - 3, 1)):        # the four elbows, their outer corners cut
        T.dot(x + 3 * right, top, 'nt_inuvik_ground', 3.0)
        duct_corner(T, x, y, right)


def duct_corner(T, x, y, right):
    """A lower elbow: the light of the upright turns into the light of the level run."""
    for r, step in enumerate(DUCT):
        for c in range(4):
            at = min(c if not right else 3 - c, 3 - r)
            T.dot(x + c, y + r, 'nt_inuvik_pipe', step if (c >= 2) == bool(right) or r > 1 else (8.2 if at else 6.4))


WILLOW = (['..p..q.', 'q.pq.p.', 'mpnqpmo', '.lmmlm.'], ['.q..', 'p.pq', 'lmpm'], ['..q..p.', '.p.qp.q', 'npmqnpm', 'lmlmlml'])
BIRCH = ['....pq...', '..pqpo...', '.pqqopo..', '..ompqpo.', '.pqpoqom.', 'pqpomopqo', '.onpqponm', '..qpomlo.', '.pomopnm.', '..nlpoml.', '....mln..']


def birch(T, x, top, foot):
    """A small gold birch: a white stem one column wide that runs up into a ragged crown."""
    for y in range(top + 5, foot + 1):
        T.dot(x, y, 'nt_birch', 2.0 if y in (top + 12, top + 17, top + 21) else 6.6)
    T.sprite(BIRCH, x - 4, top + 10, inks('nt_gold_leaf', -0.8))


def far(T, P):
    """What shows through the gap: the delta's spruces along the horizon, flat ground, and one more painted terrace far off."""
    h = P['horizon']
    box(T, 0, h, N - 1, N - 1, 'nt_inuvik_ground', 3.0)
    a, b = P['gap']
    for x in range(a - 3, b + 4):
        tall = 1 + int(3.2 * float(_hash(float(x), 1.0, 5)))
        box(T, x, h - tall, x, h, 'nt_spruce', 1.6)
    for x, w, ramp in P['far_homes']:
        box(T, x, h - 3, x + w - 1, h, ramp, 3.6)
        box(T, x, h - 4, x + w - 1, h - 4, 'nt_iron', 3.6)
        box(T, x, h + 1, x + w - 1, h + 1, 'nt_inuvik_ground', 1.4)
        T.dot(x + 1, h - 2, 'nt_lamp', 7.0)


def ground(T, P):
    """Gravel and thin grass: plum by the houses, a paler worn way where people walk, dark again at our feet; the path through the gap."""
    f, w = P['foot'], P['way']
    n, m = vn(XX / 2.4, YY, 2.0, 4), vn(XX / 4.0, YY, 2.0, 9)
    s = np.interp(YY, [f, w - 6, w - 3, w, N + 2], [2.8, 3.2, 4.6, 5.0, 3.6])
    T.put(YY > P['foot'], 'nt_inuvik_ground', whole(s + 0.5 * (n > 0.68) - 0.5 * (m < 0.3), 2))
    a, b = P['gap']
    mid = (P['arch'][0] + P['arch'][1]) / 2
    half = np.interp(YY, [P['horizon'] + 3, w - 3], [1.0, 5.4])
    T.put((np.abs(XX - mid) < half) & (YY >= P['horizon'] + 3) & (YY <= w - 3), 'nt_inuvik_ground', whole(4.8 + 0.5 * (n > 0.6), 2))


def glow(x, y, reach, steps, flat=1.0):
    """The steps that a lit window or lamp at (x, y) adds around it."""
    d = np.hypot((XX - x) / reach, (YY - y) / (reach * flat))
    return steps * np.exp(-(d * 1.35) ** 2)


# ---- who goes by

WALKER = ['..hh...', '..hhh..', '..jses.', '..jsss.', '.cccdd.', '.ccccd.', '.ccccd.', '.ccccd.', '.ccccd.']
# the near arm and the legs of each pose: the arm as (column, row) points down to the hand, the legs drawn one column wider on each side
ARM = (((2, 5), (1, 6), (0, 7), (0, 8)), ((2, 5), (2, 6), (2, 7), (2, 8)), ((3, 5), (4, 6), (5, 7), (6, 7)), ((2, 5), (2, 6), (3, 7), (3, 8)))
LEGS = (['...fnn...', '..ff.nn..', '.ff...nn.', 'uu....uuu'], ['...nnf...', '...nnf...', '.ufnn....', '...uuu...'],
        ['...nff...', '..nn.ff..', '.nn...ff.', 'uu....uuu'], ['...ffn...', '...ffn...', '.unff....', '...uuu...'])
WALKER_INK = dict(h=('nt_teal_paint', 6.0), j=('nt_hair', 1.6), s=('nt_skin', 5.8), e=('nt_skin', 2.8), c=('nt_yellow_cloth', 6.4), d=('nt_yellow_cloth', 4.2), a=('nt_yellow_cloth', 3.8),
                  n=('nt_blue_cloth', 3.4), f=('nt_blue_cloth', 2.0), u=('nt_iron', 1.0))


def walker(T, x, foot, p):
    """A grown person, 13 px, walking 3 px a pose. Each planted foot keeps its own pixels of ground: it lands 3 px ahead of the hip, passes under it and leaves 3 px behind."""
    T.sprite(LEGS[p % 4], x - 1, foot, WALKER_INK)
    T.sprite(WALKER, x, foot - 4, WALKER_INK)
    arm = ARM[p % 4]
    for i, (c, r) in enumerate(arm):
        T.dot(x + c, foot - 12 + r, *WALKER_INK['s' if i == len(arm) - 1 else 'a'])

DOG_INK = dict(b=('nt_goose', 2.2), d=('nt_goose', 4.2), w=('nt_fleece', 7.6), g=('nt_fleece', 5.4), n=('nt_hair', 0.0), e=('nt_fleece', 9.0))
DOG = {
    'walk': ['........b.b.', '.bb.....bbb.', 'bdb....bbbwn', 'b..bbbbbbww.', '..bddddbww..', '..gbbbbgw...'],
    'sniff': ['............', '.bb.........', 'bdb.........', 'b..bbbbbb.b.', '..bddddbbbb.', '..gbbbbwbbbb', '........wwww', '..........wn'],
    'look': ['.......b.bwn', '.bb....bbbw.', 'bdb....bbww.', 'b..bbbbbbw..', '..bddddbww..', '..gbbbbgw...'],
    'run': ['.........b.b.', '.........bbb.', 'bb......bbbwn', '.bdbbbbbbbww.', '...bddddbww..', '...gbbbbgw...'],
}


def leg(T, hip, foot, out, lift, ink):
    """One short leg, two rows, from the column `hip`: its paw `out` columns along, lifted or on the ground."""
    T.dot(hip + (0 if abs(out) < 2 else out // 2 if out > 0 else -(-out // 2)), foot - 1, *ink)
    T.dot(hip + out, foot - lift, *ink)


def dog(T, x, foot, pose, p):
    """A thick-coated northern dog, 12 px with its curled tail, dark above and cream below: 5 px at the shoulder beside a person of 13."""
    near, dark = ('nt_fleece', 6.6), ('nt_fleece', 2.6)
    if pose == 'run':
        for hip, out in (((4, -3), (5, -2), (8, 2), (9, 3)) if p % 2 else ((4, 2), (5, 2), (8, -1), (9, -2))):
            leg(T, x + hip, foot, out, 0, near if hip in (5, 9) else dark)
    elif pose == 'walk':
        for hip, k, ink in ((3, 0, dark), (7, 2, dark), (3, 2, near), (7, 0, near)):
            leg(T, x + hip, foot, *((2, 0), (-1, 0), (-2, 1), (1, 1))[(p + k) % 4], ink)
    else:
        for hip, ink in ((4, dark), (7, dark), (3, near), (8, near)):
            leg(T, x + hip, foot, 0, 0, ink)
    T.sprite(DOG[pose], x, foot - 2 + len(DOG[pose]) - 6, DOG_INK)


LAP = 96


def walker_at(p):
    return (WALK + 3 * p + 16) % LAP - 16


def dog_at(p):
    """The dog's column and what it is doing: a step, a long smell of the grass, a look up, a run after its person, and then at heel again."""
    at, pose = HEEL, 'walk'
    for k in range(p):
        at, pose = at + PACE[k][0], PACE[k + 1][1]
    return (at + 16) % LAP - 16, pose

WALK, HEEL = 43, 24
PACE = [(3, 'walk')] + [(0, 'sniff')] * 5 + [(0, 'look'), (6, 'look')] + [(6, 'run')] * 6 + [(3, 'walk')] * 17 + [(0, 'walk')]


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.5), (8, 1.75), (14, 3.25), (19, 5.0), (25, 7.0), (31, 8.75)],
        top=21, floor=43, foot=47, door=9, pane=4, horizon=35, way=60, bay=5, light=-0.5,
        left=((-9, 15, 'nt_red_paint', (9, 5, 0), (10, 4, 0), 3, 0), (6, 15, 'nt_yellow_paint', (4, 5, 1), (9, 4, 0), 3, 0), (21, 15, 'nt_teal_paint', (5, 5, 0), (3, 4, 2), 9, 1)), left_end=(36, 38),
        right=((50, 15, 'nt_blue_paint', (5, 5, 1), None, 4, 0),), gap=(39, 49), far_homes=((40, 3, 'nt_red_paint'), (45, 4, 'nt_violet_paint')),
        duct=50, duct_foot=58, arch=(38, 52), arch_top=40, branches=(4, 19, 24, 58), leg=6,
        birch=(62, 28, 49), vents=(9, 24, 55), tufts=((39, 61, 1), (0, 60, 0), (58, 63, 2), (12, 63, 1)),
        stars=((6, 4, 8.8), (17, 9, 7.6), (29, 3, 8.4), (41, 8, 8.8), (55, 4, 8.0), (60, 13, 7.0)), more=((12, 14, 4), (23, 6, 8), (35, 12, 12), (48, 13, 6), (50, 5, 16)),
    ),
    False: dict(
        sky=[(0, 0.5), (14, 1.75), (23, 3.0), (27, 5.0), (32, 8.0), (35, 9.0)],
        top=29, floor=44, foot=47, door=7, pane=3, horizon=37, way=60, bay=6, light=0.0,
        left=((-2, 12, 'nt_red_paint', (4, 5, 0), (7, 3, 0), 2, 0), (10, 12, 'nt_yellow_paint', (4, 5, 1), (7, 3, 0), 2, 0), (22, 12, 'nt_teal_paint', (4, 5, 0), (2, 3, 2), 7, 1)), left_end=(34, 36),
        right=((48, 12, 'nt_blue_paint', (4, 5, 0), (8, 3, 1), 4, 0), (60, 12, 'nt_violet_paint', (3, 5, 0), (2, 3, 1), 7, 0)), gap=(37, 47), far_homes=((38, 3, 'nt_red_paint'), (43, 4, 'nt_violet_paint')),
        duct=50, duct_foot=58, arch=(36, 50), arch_top=41, branches=(7, 19, 25, 57), leg=6,
        birch=(62, 34, 49), vents=(), tufts=((39, 61, 1), (0, 60, 0), (58, 63, 2), (12, 63, 1)),
        stars=((6, 4, 8.8), (14, 14, 7.2), (50, 3, 8.4), (52, 15, 7.6), (60, 8, 8.0)), more=((3, 13, 4), (8, 21, 12), (57, 18, 8), (62, 2, 16)),
    ),
}


def glows(p):
    """How far the window that changes is lit at pose p, 0 to 1."""
    return float(np.interp(p, [9, 13, 24, 28], [0, 1, 1, 0]))


def scene(art, p=0):
    """One pose as a picture."""
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    for x, y, step in P['stars']:
        T.dot(x, y, 'nt_night', step)
    S = np.zeros((N, N))
    for x, y, start in P['more']:
        S[y, x] = whole(float(np.interp(p, [start, start + 5, start + 9, start + 14], [0, 1, 1, 0])), 6)
    far(T, P)
    ground(T, P)
    on = whole(glows(p), 8)
    fix = [tuple(h[:4]) + tuple((o, w, on if lit == 2 else lit) for o, w, lit in h[4:5]) + h[5:] for h in P['left']]
    terrace(T, P, fix, P['left_end'])
    terrace(T, P, P['right'], None)
    for x in P['vents']:
        box(T, x, P['top'] - 5, x + 1, P['top'] - 4, 'nt_iron', 4.4)
    birch(T, *P['birch'])
    pipes(T, P)
    for x, y, k in P['tufts']:
        T.sprite(WILLOW[k], x, y, inks('nt_gold_leaf', -1.6))
    lift = np.zeros((N, N))
    f = P['foot'] + 2
    for h in P['left'] + P['right']:
        o, w, lit = h[4] or h[3]
        lift = lift + glow(h[0] + o + w / 2, f, 11, 2.6, 1.0) * (on if lit == 2 else lit)
        lift = lift + glow(h[0] + h[5] + 1, f, 10, 2.6, 1.0) * h[6]
    dog_x, pose = dog_at(p)
    im = np.zeros((N, N, 3))
    T.lay(im, lift=whole(lift, 2), only=('nt_inuvik_ground',))
    for x, y, _ in P['more']:
        if S[y, x] > 0:
            im[y, x] = im[y, x] * (1 - S[y, x]) + np.array((238, 236, 236)) * S[y, x] * 0.9 + im[y, x] * S[y, x] * 0.1
    A = Tones()
    w = P['way']
    if -9 <= dog_x <= N - 4:                     # never a scrap of either at the panel's edge
        dog(A, dog_x, w + 2, pose, p)
    if -5 <= walker_at(p) <= N - 3:
        walker(A, walker_at(p), w + 1, p)
    A.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        pose = {p: np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([pose[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'inuvik')

if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('nt_dusk', s)) for y, s in PLAN[False]['sky'][:3]] + [(25, pk.shade('nt_dusk', 3.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
