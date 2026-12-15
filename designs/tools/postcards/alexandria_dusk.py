"""alexandria-dusk: Old Town Alexandria, in the Virginia series.

The picture. Dusk on a cobbled street of old brick row houses in Old Town Alexandria, seen from the kerb: one unbroken
row stepping away down the left side, narrow fronts of unlike height, width and colour. The nearest, in wine-red brick,
has a blue door under an old wisteria, and a grey and white cat sits on its stone step. Then a low slate-blue painted
one with a dormer, a tall red brick one, a cream one, and more brick down to the trees by the river. Four gas lamps
stand along the kerb and lay gold on the walls, the brick pavement and the stones of the street.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: every lamp lit. The flames ease down to small embers and the
street turns violet; then they warm up one after another away down the hill, each spreading its light on the stones. The
cat turns her head to watch them go, a breath of air passes through the wisteria and two petals fall. The lamps fade and
never flash.

How it is drawn. `Street` is the perspective: rows follow from heights in metres and the column, and every line along the
street runs to one point at the row of our eyes. `house` builds each front from its columns, its eaves and its ridge;
windows are two-tone panes with no bars. `cobbles` lays rounded stones in rows that deepen toward us. `light_of` gives
the ramp steps each lamp adds, so brick goes from plum to orange and stone from violet to gold and neither turns grey.

The face. The same street from further off, with every roof in the middle below the date and open sky behind the text;
nothing at x 10-54 above row 28 changes. The text pair is dark, so the sky stays at step 2.0 or above behind it.

The va_* ramps, the text pair and the small helpers (ramp, beat, vn, colours, whole, Tones, poly) are the series' own,
from Bluebells by the River, and the evening sky is Tangier Island's.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'alexandria-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Old Town Alexandria", "category": "creative",
        "description": "Gas lamps warm a cobbled street of old brick row houses in Old Town Alexandria at dusk, with "
                       "wisteria over a door and a cat on the step. #virginia #alexandria #pixelart"}
# the series' pair: a deep leaf-green clock and a dark redbud date, dark on the pale evening sky
TEXT = ('#083624', '#600840')

# The series' ramps: shadow .. full light, 11 steps (0-10). "Safe": the lowest step allowed behind the text.
pk.register_ramps({
    # sky (safe from 2.4): dusk and dawn blue (0-1), morning blue (2-4), lilac mist (5-6), rose (7), peach evening (8-10)
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    # mist and water (safe from 4.0): deep channel (0-2), river blue (3-5), silver (6-8), mist and foam (9-10)
    'va_mist': pk.make_ramp(['#1C3A66', '#386A98', '#6A9EC4', '#A2C8DE', '#D0E4EC', '#F8F7EE']),
    # ridge haze (safe from 4.3): near ridge (0-2), middle ridges (3-5), far lilac ones (6-8), sunrise on haze (9-10)
    'va_ridge': pk.make_ramp(['#22306E', '#3C5298', '#6480BE', '#94ACDA', '#C2CCEA', '#EADCE8', '#FFE6D2']),
    # bluebells, wisteria, blue paint (safe from 6.0): violet shade (0-3), violet-blue (4-5), sky blue (6-8), lip (9-10)
    'va_bluebell': pk.make_ramp(['#262066', '#4540A8', '#5A68DC', '#6E96F2', '#98C0FC', '#D8EAFF']),
    # redbud, rhododendron buds, dawn on water (safe from 5.6): plum shade (0-2), magenta (3-5), clear pink (6-8)
    'va_redbud': pk.make_ramp(['#4E1650', '#8C2A78', '#C84A9C', '#EC7CB8', '#FAB2D2', '#FFE2EC']),
    # new green: grass, first leaves, vines in bud (safe from 5.1): blue-green shade (0-2), grass (3-5), sunlit leaf (6-8)
    'va_green': pk.make_ramp(['#0E3A3C', '#1E6044', '#46903F', '#86BE48', '#C0E066', '#F0F8B0']),
    # deep woodland: pines, cypress, swamp shade (safe from 8.4, so keep it off the text): blue-black to grey-green
    'va_wood': pk.make_ramp(['#0A1C30', '#12343E', '#1E4E4A', '#3A6E54', '#6E9866', '#B6C890']),
    # bark and stone (safe from 5.1): plum-black rock (0-1), brown bark (2-4), lichen grey-green (5-6), cream (8-10)
    'va_bark': pk.make_ramp(['#30243A', '#5E4848', '#8A7E5C', '#A9B08A', '#DCDABE', '#FCF7E4']),
    # brick, tin roofs, red hulls and coats (safe from 6.9): plum dusk (0-2), brick (3-5), lit brick (6-8), glow (9-10)
    'va_brick': pk.make_ramp(['#34163A', '#6A2840', '#A2443E', '#CE6A4A', '#EE9C6C', '#FFD4A4']),
    # marsh grass, sand, dunes, dry timber (safe from 4.8): mud (0-2), olive-gold grass (3-5), sand (6-8), sun (9-10)
    'va_marsh': pk.make_ramp(['#2E3450', '#5C5A4E', '#968650', '#CDB468', '#EED69C', '#FFF2D2']),
    # white paint and feathers (safe from 2.6): blue-violet shade (0-3), pale lilac (4-6), cream sun (8-10)
    'va_white': pk.make_ramp(['#4C5284', '#7E88B8', '#B0BADC', '#DCE0EE', '#F8F0E6', '#FFFCF2']),
    # lamplight, lit windows, embers (safe from 4.6): plum and rust (0-3), orange (4-5), amber (6-7), cream bulb (9-10)
    'va_lamp': pk.make_ramp(['#46204E', '#96384A', '#DE6C34', '#FCA63E', '#FFD67C', '#FFF6D4']),
    # the evening sky of Tangier Island (safe behind the text from 2.0): violet-blue (0-2), lilac (3-5), rose (6-7),
    # peach to pale gold (8-10)
    'va_tangier_sky': pk.make_ramp(['#6C7CC4', '#8C98D4', '#A8A8DC', '#C4B0DC', '#E0B4CC', '#F6BCB4', '#FFCC9C', '#FFE4AC']),
    # this design's own. Old white paint, trim and stone steps: violet (0-3), mauve (4-5), peach to cream by lamplight
    'va_alexandria_trim': pk.make_ramp(['#3C3C74', '#6C6AA2', '#A294BE', '#DCBCBE', '#F8DEBC', '#FFF4DA']),
    # red brick: plum dusk (0-2), wine to brick (3-5), lamplit brick (6-8), orange glow (9-10)
    'va_alexandria_brick': pk.make_ramp(['#32183E', '#642A48', '#963C46', '#C2564A', '#E88656', '#FFC682']),
    # blue-grey painted brick: violet shade (0-3), slate blue (4-5), sand to gold by lamplight (7-10)
    'va_alexandria_slate': pk.make_ramp(['#2A2C5E', '#46508A', '#6A7AA8', '#A896A4', '#E8B888', '#FFE0A8']),
    # slate and tin roofs: plum-violet shade (0-3), lilac-grey (4-6), rose light (8-10)
    'va_alexandria_roof': pk.make_ramp(['#33305E', '#504A80', '#746C9C', '#A490B4', '#DCB8BC', '#FFE0C4']),
    # cobbles: blue-violet (0-2), mauve (3-5), rose-tan (6-7), gold under a lamp (8-10)
    'va_alexandria_cobble': pk.make_ramp(['#2C2A5C', '#4C4680', '#73639A', '#A8809E', '#DE9E88', '#FFC67C', '#FFE9AE']),
    # wisteria: violet shade (0-3), lilac (4-7), pale petals (8-10)
    'va_alexandria_wisteria': pk.make_ramp(['#3A2470', '#6644AC', '#9470DA', '#BE9CF0', '#E4CCFA', '#FFF0F6']),
    # shutters, doors, iron: blue-black (0-2), dark green (3-6), lamplit (8-10)
    'va_alexandria_green': pk.make_ramp(['#16203C', '#1C3A48', '#2A5A54', '#5C8258', '#C4AC68']),
})


def ramp(name, step):
    return pk.shade(name, step)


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a breath of air, a lamp, a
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

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 2))[on]




def poly(pts):
    """The pixels whose centres lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if y0 != y1:
            on ^= ((y0 > YY) != (y1 > YY)) & (XX < (x1 - x0) * (YY - y0) / (y1 - y0) + x0)
    return on


def steps(name, s):
    return colours(name, np.zeros((N, N)) + s)


# ---- the street's perspective: every line along it runs to one point, at the row of our eyes

class Street:
    """eye: the row of our eyes; vanish: the column every line along the street runs to; near: pixels to a metre on the
    house fronts at column 0; kerb: how many rows the kerb drops for each column away from the vanishing point."""

    def __init__(self, eye, vanish, near, kerb):
        self.eye, self.vanish, self.near, self.kerb = eye, vanish, near, kerb

    def scale(self, x):
        return self.near * (self.vanish - x) / self.vanish

    def row(self, x, h):
        """The row of a point h metres up the house fronts at column x."""
        return self.eye - self.scale(x) * (h - 1.6)

    def foot(self, x):
        return self.row(x, 0.0)

    def edge(self, x):
        return self.eye + self.kerb * (self.vanish - x)


def wall(S, x0, x1, h0, h1):
    """The pixels of the fronts between two columns (x1 left out) and two heights."""
    top, low = np.round(S.row(XX, h1)), np.round(S.row(XX, h0))
    return (XX >= x0) & (XX < x1) & (YY >= top) & (YY < low)


# ---- houses

def brick(step, seed):
    """Brick in courses: soft patches, and a few single bricks a shade darker or lighter. No joints."""
    course = np.floor(YY / 2)
    b = _hash(np.floor((XX + 2 * np.mod(course, 2)) / 4), course, seed)
    return step + 0.9 * (b > 0.80) - 0.9 * (b < 0.2) + 0.8 * (vn(XX, YY, 7.0, seed) - 0.5)


def house(T, S, q):
    """One house front with its cornice, roof, chimneys, windows and door, farthest things first."""
    x0, x1, eave, name, tone = q['x'][0], q['x'][1], q['eave'], q['paint'], q['tone']
    ridge = q.get('ridge')
    if ridge:                                                 # the roof slopes away from us behind the cornice
        for x, w, h in q.get('stacks', ()):
            top = int(round(S.row(x, ridge + h)))
            base = int(round(S.row(x, ridge))) + 2
            T.put(box(x, top, w, base - top), 'va_alexandria_brick', 3.4)
            T.put(box(x, top, 1, base - top), 'va_alexandria_brick', 2.0)
            T.put(box(x, top, w, 1), 'va_alexandria_brick', 5.4)
        back = q.get('back', 2)
        if q.get('gable'):                                    # the end wall that shows over a lower neighbour
            g = q['gable']
            T.put(poly([(x0, S.row(x0, eave)), (x0 - g, S.row(x0 - g, ridge)), (x0 - g, S.row(x0, 3)),
                        (x0, S.row(x0, 3))]), name, tone - 1.4)
        a0 = x0 - (q['gable'] if q.get('gable') else 0)
        top = np.round(S.row(XX, ridge))
        on = (XX >= a0) & (XX < x1 - back + 1) & (YY >= top) & (YY < np.round(S.row(XX, eave)))
        if q.get('gable'):
            on &= (XX >= x0 - (S.row(x0, eave) - YY) * g / max(1.0, S.row(x0, eave) - S.row(x0 - g, ridge)))
        T.put(on, 'va_alexandria_roof', q.get('slates', 3.0) + 0.8 * (_hash(np.floor(XX / 3), YY, 4) > 0.65))
        T.put(on & (YY == top), 'va_alexandria_roof', 6.0)
    T.put(wall(S, x0, x1, 0, eave), name, brick(tone, q.get('seed', 1)))
    T.put((XX == x0) & wall(S, x0, x1, 0, eave), name, tone - 1.5)
    T.put(wall(S, x0, x1, 0, 0.35), name, tone - 1.2)
    top = np.round(S.row(XX, eave))
    on = (XX >= x0) & (XX < x1)
    T.put(on & (YY == top), 'va_alexandria_trim', q.get('cornice', 6.4))
    if q.get('deep'):
        T.put(on & (YY == top + 1), 'va_alexandria_trim', 3.4)
    for x, w, h0, h1, lit, blind in q.get('panes', ()):
        pane(T, S, name, tone, x, w, h0, h1, lit, blind)
    for d in q.get('doors', ()):
        door(T, S, *d)
    for x, w, h in q.get('dormers', ()):
        r = int(round(S.row(x, ridge)))
        T.put(box(x, r + 1, w, h), 'va_alexandria_trim', 4.6)
        T.put(box(x + 1, r + 2, w - 2, h - 1), 'va_lamp', 6.6)
        T.put(box(x, r, w - 1, 1), 'va_alexandria_roof', 6.4)


def pane(T, S, name, tone, x, w, h0, h1, lit, blind):
    """A sash window: one plain glass in two shades with its sill, and shutters `blind` pixels wide on both sides."""
    mid = x + w // 2
    top, low = int(round(S.row(mid, h1))), int(round(S.row(mid, h0)))
    if blind:
        T.put(box(x - blind, top, blind, low - top), 'va_alexandria_green', 3.6)
        T.put(box(x + w, top, blind, low - top), 'va_alexandria_green', 2.6)
    half = top + (low - top) // 2
    g = YY >= half
    if lit:
        T.put(box(x, top, w, low - top), 'va_lamp', np.where(g, lit, lit + 1.0))
    else:
        T.put(box(x, top, w, low - top), 'va_ridge', np.where(g, 1.6, 3.4))
    if low - top >= 5:
        T.put(box(x, low, w, 1), 'va_alexandria_trim', 5.4)
        T.put(box(x, top - 1, w, 1), 'va_alexandria_trim', 4.4)


def door(T, S, x, w, h1, name, tone, light):
    """A panelled door, pale jambs, and a lit glass over it."""
    top, low = int(round(S.row(x + w // 2, h1))), int(round(S.row(x + w // 2, 0.3)))
    if w > 3:
        T.put(box(x - 1, top - 1, w + 2, low - top + 1), 'va_alexandria_trim', 5.0)
        T.put(box(x + w, top - 1, 1, low - top + 1), 'va_alexandria_trim', 3.6)
    T.put(box(x, top, w, low - top), name, tone)
    if light:
        T.put(box(x, top, w, light), 'va_lamp', 7.6)
    if w > 3:
        T.put(box(x + w - 1, top + light, 1, low - top - light), name, tone - 1.2)


def box(x, y, w, h):
    return (XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h)


# ---- the street

def cobbles(T, S, P):
    """Rounded stones in rows that deepen toward us: each has a lit top and a dark foot, and no drawn joint."""
    edge = np.round(S.edge(XX))
    road = (YY >= edge + P['stone']) & (YY > S.eye)
    y = P['rows'][0]
    for i, deep in enumerate(P['rows'][1]):
        w = {1: 3.0, 2: 3.6, 3: 4.6, 4: 6.0}[deep]
        u = XX / w + 0.5 * (i % 2) + 0.35 * _hash(i, 0, 5) + 0.7 * (vn(XX, 0 * XX, 6.0, i) - 0.5)
        n = np.floor(u)
        at = (u - n) * w                                       # columns into the stone
        tone = 3.7 + 2.2 * (_hash(n, 0 * XX + i, 7) - 0.5)
        if deep == 1:
            s = 3.7 + 0.5 * (tone - 3.7)
        else:
            first, last = YY == y, YY == y + deep - 1
            s = tone + (0.7 if deep > 2 else 0.4) * first - 0.9 * last
            s = np.where(at < 1, tone - 1.5 if deep > 2 else tone - 0.8, s)  # the gap beside it, and its rounded foot
            s = np.where(last & (at >= w - 1) & (deep > 2), tone - 1.6, s)
            s = np.where(first & (at >= w - 1) & (deep > 2), tone - 0.8, s)
        T.put(road & (YY >= y) & (YY < y + deep), 'va_alexandria_cobble', s)
        y += deep
    walk = (YY >= np.round(S.foot(XX))) & (YY < edge)
    T.put(walk, 'va_alexandria_brick', 3.0 + 0.9 * (_hash(np.floor((XX + 2 * np.mod(YY, 2)) / 4), YY, 2) - 0.5))
    T.put((YY >= edge) & (YY < edge + P['stone']) & (YY > S.eye), 'va_alexandria_trim', np.where(YY == edge, 5.6, 2.6))


def far_end(im, S, P):
    """Trees in first leaf where the street runs down to the river."""
    for x, y, rx, ry, tone in P['trees']:
        d = ((XX - x) / rx) ** 2 + ((YY - y) / ry) ** 2 + 0.7 * (vn(XX, YY, 2.6, 3) - 0.5)
        on = (d < 1) & (YY < S.eye + 3)
        im[on] = colours('va_green', whole(tone + 1.6 * (YY < y - 0.2 * ry) - 0.9 * (YY > y + 0.4 * ry), 1))[on]


# ---- lamps

LANTERN = {
    'near': ['..k..',
             '.kkk.',
             'kwwwk',
             'whhhw',
             'whhhw',
             '.www.',
             '.kkk.'],
    'mid': ['.k..',
            'kkkk',
            'whhw',
            'whhw',
            '.ww.',
            '.kk.'],
    'far': ['kk',
            'hh',
            'ww'],
    'tiny': ['h',
             'w']}


def lamp_light(p, i):
    """How brightly lamp i burns at pose p: full, eased down to a small flame, and up again in turn."""
    down, up = 2.0 + 0.6 * i, 10.5 + 3.4 * i
    return float(np.interp(p, [down, down + 5, up, up + 5], [1.0, 0.0, 0.0, 1.0]))


def soft(g):
    return g * g * (3 - 2 * g)


def lamp(im, q, g):
    """One lamp: its post, its lantern frame and its gas light at strength g."""
    rows = LANTERN[q['kind']]
    x0, top, foot = q['x'], q['top'], q['foot']
    w = len(rows[0])
    iron = colours('va_alexandria_green', 0.4)
    if q['kind'] != 'tiny':
        px = x0 + (w - 1) // 2
        im[top + len(rows):foot + 1, px] = iron
        if q['kind'] == 'near':
            im[foot - 1:foot + 1, px - 1:px + 2] = iron
    tone = {'k': iron, 'h': colours('va_lamp', 4.2 + 5.6 * g), 'w': colours('va_lamp', 2.6 + 5.0 * g)}
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in tone and 0 <= x0 + i < N:
                im[top + j, x0 + i] = tone[ch]


def light_of(q, S, g):
    """The steps one lamp adds at each pixel: round its lantern on the walls, and in a flat pool on the ground."""
    cx = q['x'] + (len(LANTERN[q['kind']][0]) - 1) / 2
    cy = q['top'] + len(LANTERN[q['kind']]) / 2
    r = q['reach']
    d = np.hypot(XX - cx, (YY - cy) * 0.9) / r
    up = 4.2 * np.exp(-d * d * 1.3)
    e = np.hypot((XX - cx - q.get('lean', 0)) / (1.5 * r), (YY - q['foot'] - q.get('drop', 1)) / (0.62 * r))
    pool = 5.4 * np.exp(-e * e * 1.2)
    return g * up, g * pool


# ---- the wisteria and the cat

def wisteria(T, P):
    """An old vine over the door: a ragged bank of leaves, then hanging flower clusters with dark gaps between, each wide
    at its top and one pixel at its tip."""
    for x, y, v in P['stem']:
        T.dot(x, y, 'va_bark', v)
        T.dot(x, y + 1, 'va_bark', v - 1.8)
    for x, y, rx, ry, v in P['leaves']:
        d = ((XX - x) / rx) ** 2 + ((YY - y) / ry) ** 2 + 1.1 * (_hash(np.floor(XX / 2), YY, 8) - 0.5)
        T.put(d < 1, 'va_green', v + 1.5 * (YY < y - 0.3 * ry) - 1.5 * (YY > y + 0.2 * ry) + 1.2 * (_hash(XX, YY, 9) - 0.5))
    for x, y, rows, v in P['clusters']:
        for j, (a, w) in enumerate(rows):
            for i in range(-1, w + 1):                         # shade round the cluster, so that each one stands apart
                if 0 <= x + a + i < N and T.name[y + j, x + a + i] != T.index('va_alexandria_wisteria'):
                    T.dot(x + a + i, y + j, 'va_alexandria_wisteria', 1.0)
            for i in range(w):
                s = v - 0.9 - 2.4 * (i == 0 and w > 1) - 2.6 * j / len(rows) + 1.6 * ((i + j) % 3 == 1)
                T.dot(x + a + i, y + j, 'va_alexandria_wisteria', s)


def cat(im, P, look, g):
    """The cat, her fur a little warmer the more the near lamp lights her."""
    x0, foot = P['cat']
    rows = CAT_POSES[P['size']][look]
    tones = {'k': colours('va_alexandria_trim', 0.2), 'g': colours('va_alexandria_trim', 5.0 + 0.8 * g),
             'w': colours('va_alexandria_trim', 8.0 + 1.6 * g), 'd': colours('va_alexandria_trim', 3.0 + 0.6 * g)}
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in tones:
                im[foot - len(rows) + 1 + j, x0 + i] = tones[ch]


# a grey and white cat sitting on the step: she looks at us, or away down the street
CAT_POSES = {
    'big': {
        'ahead': ['...d...d.',
                  '...gd.dg.',
                  '...ggdgg.',
                  '...gkgkg.',
                  '...gwdwg.',
                  '....gww..',
                  '..dgggww.',
                  '.dggggww.',
                  '.dggggww.',
                  '.dgggdgw.',
                  'd.dggdgw.',
                  'ddddgwww.'],
        'right': ['....d..d.',
                  '....gd.g.',
                  '...dgggg.',
                  '...gggkg.',
                  '...dggww.',
                  '....gww..',
                  '..dgggww.',
                  '.dggggww.',
                  '.dggggww.',
                  '.dgggdgw.',
                  'd.dggdgw.',
                  'ddddgwww.']},
    'small': {
        'ahead': ['.d...d',
                  '.gd.dg',
                  '.gkgkg',
                  '.ggwgg',
                  '.dgww.',
                  '.dgggw',
                  'dggggw',
                  'dddgww'],
        'right': ['..d.d.',
                  '.gggg.',
                  '.dggkg',
                  '.dggww',
                  '.dgww.',
                  '.dgggw',
                  'dggggw',
                  'dddgww']}}


def stoop(T, steps_):
    """Stone steps before the door: each a pale tread over a violet riser."""
    for x0, x1, y, deep in steps_:
        T.put(box(x0, y, x1 - x0 + 1, deep), 'va_alexandria_trim', 2.2)
        T.put(box(x0, y, x1 - x0 + 1, 1), 'va_alexandria_trim', 5.8)


# ---- the whole picture

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        S = Street(*P['street'])
        s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
        s = s + 1.2 * np.exp(-((XX - 62) / 22) ** 2 - ((YY - S.eye) / 12) ** 2)
        im = colours('va_tangier_sky', whole(s, 3))
        for x, y, half, deep in P['clouds']:
            u = (XX - x) / half
            top = np.round(y - deep * np.clip(1 - u * u, 0, 1) * (0.6 + 0.7 * vn(XX, 0 * XX, 6.0, int(y))))
            on = (np.abs(u) < 1) & (YY >= top) & (YY <= y)
            im[on] = steps('va_tangier_sky', 5.8)[on]
            im[on & (YY == y) & (np.abs(u) < 0.86)] = rgb(ramp('va_tangier_sky', 7.6))
        far_end(im, S, P)
        walls, ground = Tones(), Tones()
        cobbles(ground, S, P)
        for q in P['houses']:
            house(walls, S, q)
        stoop(walls, P['stoop'])
        W = Tones()
        wisteria(W, P)
        _STILL[art] = im, S, walls, ground, W
    return _STILL[art]


LIT = ('va_alexandria_brick', 'va_alexandria_trim', 'va_alexandria_slate', 'va_alexandria_green', 'va_brick', 'va_marsh',
       'va_bluebell')


def frame_at(p, art):
    P = PLAN[art]
    back, S, walls, ground, W = still(art)
    im = back.copy()
    up, pool = np.zeros((N, N)), np.zeros((N, N))
    for i, q in enumerate(P['lamps']):
        a, b = light_of(q, S, soft(lamp_light(p, i)))
        up, pool = np.maximum(up, a) + 0.25 * np.minimum(up, a), np.maximum(pool, b) + 0.3 * np.minimum(pool, b)
    ground.lay(im, whole(pool, 2))
    walls.lay(im, whole(up * 0.8, 2), only=LIT)
    # a breath of air goes once through the flowers, and two petals come down
    air = np.exp(-((XX + 0.4 * YY - (p - 13) * 2.4 - 8) / 7.0) ** 2)
    W.lay(im, whole(up * 0.35 + 1.4 * air, 2))
    for x, y, start, way in P['petals']:
        j = p - start
        if 0 <= j < P['fall']:
            im[y + 2 * j, x + way * ((j + 1) // 2)] = colours('va_alexandria_wisteria', 8.6)
    g = soft(lamp_light(p, 0))
    cat(im, P, 'ahead' if p < 13 or p > 29 else 'right', g)
    for i, q in sorted(enumerate(P['lamps']), key=lambda t: t[1]['foot']):
        lamp(im, q, soft(lamp_light(p, i)))
    return im


# ---- the plan: the art version and the face are drawn from their own numbers

def bunch(n, w=3, way=0):
    """The rows of one flower cluster: (offset, width), full at the top and tapering to one pixel."""
    return [((1 + way if f > 0.55 else 0) if w == 3 else (way if f > 0.5 else 0), w if f <= 0.55 else 2 if f <= 0.8 and w == 3 else 1)
            for f in (j / max(1, n - 1) for j in range(n))]


PLAN = {
    True: dict(
        street=(39, 72, 8.5, 0.25), sky=[(0, 1.6), (12, 2.8), (24, 4.8), (33, 7.0), (41, 9.0)],
        clouds=[(52, 9, 14, 2.6), (60, 15, 9, 2.0)],
        trees=[(61, 40, 2.6, 3.4, 2.6), (64, 37, 2.8, 4.6, 2.2)], stone=2, rows=(41, [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4]),
        houses=[
            dict(x=(58, 62), eave=5.8, ridge=7.4, paint='va_alexandria_trim', tone=4.4, back=1, panes=[(60, 1, 1.4, 3.2, 6.6, 0)]),
            dict(x=(52, 58), eave=8.4, ridge=10.2, gable=1, paint='va_alexandria_brick', tone=4.6, seed=4, back=1,
                 stacks=[(55, 2, 1.6)], panes=[(54, 1, 4.2, 5.8, 7.0, 0), (56, 1, 1.2, 2.9, 7.0, 0)]),
            dict(x=(45, 52), eave=5.6, ridge=7.4, paint='va_alexandria_trim', tone=5.0, seed=3, back=1, slates=2.2,
                 panes=[(47, 2, 3.7, 5.0, 7.0, 0), (50, 1, 0.9, 2.6, 0, 0)], doors=[(46, 2, 2.4, 'va_brick', 2.4, 0)]),
            dict(x=(33, 45), eave=8.4, ridge=10.0, gable=3, paint='va_alexandria_brick', tone=4.2, seed=2, deep=1,
                 stacks=[(40, 3, 1.1)], slates=3.4,
                 panes=[(35, 2, 6.2, 7.6, 0, 1), (40, 2, 6.2, 7.6, 7.0, 1), (35, 2, 3.7, 5.4, 7.4, 1), (40, 2, 3.7, 5.4, 0, 1),
                        (40, 2, 1.0, 2.7, 7.4, 1)], doors=[(35, 3, 2.6, 'va_alexandria_green', 2.0, 1)]),
            dict(x=(19, 33), eave=5.8, ridge=7.5, paint='va_alexandria_slate', tone=3.6, seed=5, deep=1, slates=2.2,
                 dormers=[(24, 5, 5)],
                 panes=[(22, 3, 3.7, 5.2, 0, 1), (28, 3, 3.7, 5.2, 7.6, 1), (21, 3, 0.9, 2.7, 0, 1)],
                 doors=[(29, 3, 2.6, 'va_brick', 3.6, 1)]),
            dict(x=(-4, 19), eave=10.6, paint='va_alexandria_brick', tone=3.4, seed=6,
                 panes=[(8, 4, 4.5, 6.3, 7.6, 2)],
                 doors=[(2, 6, 2.5, 'va_bluebell', 2.4, 2)]),
        ],
        stoop=[(0, 10, 49, 2), (0, 17, 51, 2), (0, 15, 53, 4)],
        stem=[(0, 25, 4), (1, 24, 4), (2, 23, 4), (3, 23, 4.4), (4, 24, 4), (5, 24, 4.4), (6, 23, 4), (7, 22, 4.4), (8, 22, 4),
              (9, 23, 4.4), (10, 24, 4), (11, 24, 4), (12, 23, 4.4), (13, 23, 4), (14, 24, 4), (15, 25, 3.6), (16, 26, 3.6)],
        leaves=[(0, 23, 2.6, 2.4, 4.0), (5, 23, 2.2, 1.8, 3.6), (9, 21, 2.6, 2.0, 4.4), (14, 23, 2.6, 2.2, 3.8),
                (17, 27, 1.8, 1.8, 3.4), (3, 26, 1.6, 1.4, 3.0), (11, 26, 1.8, 1.6, 3.2)],
        clusters=[(-1, 25, bunch(11), 7.4), (4, 25, bunch(6), 8.0), (8, 24, bunch(8), 7.6), (12, 26, bunch(12), 8.0),
                  (17, 28, bunch(6, 2), 6.6)],
        petals=[(17, 37, 12, 1), (4, 34, 18, 1)], fall=7,
        cat=(9, 50), size='big',
        lamps=[dict(kind='near', x=24, top=26, foot=51, reach=12, drop=2), dict(kind='mid', x=42, top=30, foot=46, reach=8),
               dict(kind='far', x=52, top=33, foot=43, reach=5), dict(kind='tiny', x=59, top=36, foot=41, reach=3)]),
    False: dict(
        street=(47, 68, 5.0, 0.21), sky=[(0, 2.0), (9, 2.8), (18, 3.8), (28, 5.4), (38, 7.4), (48, 9.0)],
        clouds=[], trees=[(60, 47, 2.2, 3.0, 2.8), (63, 45, 2.6, 4.4, 2.2)], stone=2, rows=(48, [1, 1, 1, 2, 2, 2, 3, 3, 3]),
        houses=[
            dict(x=(54, 59), eave=5.8, ridge=7.6, paint='va_alexandria_trim', tone=4.4, back=1, panes=[(56, 1, 1.4, 3.2, 6.6, 0)]),
            dict(x=(47, 54), eave=8.2, ridge=10.2, gable=1, paint='va_alexandria_brick', tone=4.6, seed=4, back=1,
                 stacks=[(51, 2, 1.6)], panes=[(49, 1, 4.2, 5.8, 7.0, 0), (51, 1, 1.2, 2.9, 7.0, 0)]),
            dict(x=(38, 47), eave=5.6, ridge=7.4, paint='va_alexandria_trim', tone=5.0, seed=3, back=1, slates=2.2,
                 panes=[(40, 2, 3.7, 5.0, 7.0, 0), (44, 1, 0.9, 2.6, 0, 0)], doors=[(40, 2, 2.4, 'va_brick', 2.4, 0)]),
            dict(x=(25, 38), eave=7.2, ridge=8.1, gable=2, paint='va_alexandria_brick', tone=4.2, seed=2,
                 stacks=[(34, 3, 1.0)], slates=3.4,
                 panes=[(28, 2, 4.2, 6.0, 7.4, 1), (33, 2, 4.2, 6.0, 0, 1),
                        (33, 2, 1.0, 2.8, 7.4, 1)], doors=[(28, 2, 2.6, 'va_alexandria_green', 2.0, 1)]),
            dict(x=(12, 25), eave=5.2, ridge=6.6, paint='va_alexandria_slate', tone=3.6, seed=5, slates=2.2,
                 panes=[(14, 2, 3.5, 4.7, 0, 1), (20, 2, 3.5, 4.7, 7.6, 1), (14, 2, 1.0, 2.6, 0, 1)],
                 doors=[(21, 3, 2.5, 'va_brick', 3.6, 1)]),
            dict(x=(-4, 12), eave=8.4, ridge=10.2, paint='va_alexandria_brick', tone=3.4, seed=6, deep=1, slates=3.2,
                 stacks=[(2, 3, 0.8)], panes=[(4, 3, 5.0, 6.8, 7.6, 1)],
                 doors=[(1, 4, 2.4, 'va_bluebell', 2.4, 1)]),
        ],
        stoop=[(0, 6, 54, 1), (0, 13, 55, 2), (0, 9, 57, 2)],
        stem=[(0, 38, 4), (1, 37, 4), (2, 37, 4.4), (3, 38, 4), (4, 38, 4.4), (5, 37, 4), (6, 37, 4.4), (7, 38, 4), (8, 39, 3.6)],
        leaves=[(0, 37, 2.0, 1.6, 4.0), (5, 37, 2.0, 1.5, 4.2), (8, 38, 1.6, 1.4, 3.6)],
        clusters=[(-1, 39, bunch(7, 2), 7.4), (2, 39, bunch(3, 2), 8.0), (5, 39, bunch(5, 2), 7.6), (8, 40, bunch(6, 2), 7.8)],
        petals=[(13, 43, 12, 0), (2, 45, 18, 1)], fall=4,
        cat=(6, 54), size='small',
        lamps=[dict(kind='near', x=15, top=36, foot=58, reach=9, drop=1), dict(kind='mid', x=33, top=40, foot=54, reach=6),
               dict(kind='far', x=46, top=43, foot=51, reach=4), dict(kind='tiny', x=54, top=45, foot=49, reach=2.5)]),
}


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'lamplight')


if __name__ == '__main__':
    skies = {'evening': [(y, ramp('va_tangier_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in still(False)[0][0:26, 30]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
