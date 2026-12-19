"""straits-bridge-dusk: a great suspension bridge lit across the Straits of Mackinac at dusk, for the Michigan series on a 64x64 LED panel.

The picture. The whole bridge square on, from low over the water: two tall ivory towers, each of two slim legs joined by plain struts, stand on pale piers; one long cable dips between them and rises again beyond; thin dim hangers carry a
level green truss. Small warm lamps follow the cables and the deck, and their light lies in long broken pieces on strong blue water. Behind, the sky goes from deep blue through violet to a band of coral and amber over low dark shores.

The geometry. Everything about the bridge is worked out for the right half and mirrored, so both halves are the same pixels. The main cable is one parabola between equal tower tops, lowest midway; each side cable is the same parabola turned
round its tower. Hangers stand every fifth column from edge to edge, and the towers stand where two of them would be. The deck keeps its rows for its whole width in every pose. The towers are drawn taller for their distance apart than they are.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A long low lake freighter, plain and unnamed, with a lit wheelhouse at the bow and the engine house aft, is under the main span. It slides on behind the right
tower and the near point and off the panel, and later comes in at the left, back to its first place. Its wake rocks the lamps' reflections in turn. The lamps brighten a little once and settle (on the face only those on the deck); headlights crawl along the deck; gulls glide.

The face. The same bridge lower and a little smaller, the clock in the plain sky between the towers. Nothing at x 10-54 above row 28 changes. Text: the series' light pair (TEXT_LIGHT in the opener).

From the opener, sleeping_dunes_overlook.py: the mi_* ramps used here and Tones, uncross, inks, vn, ease, whole, colours, beat. New: mi_straits_sky, mi_straits_water (blue water and all the light in it), mi_straits_ivory (the towers),
mi_straits_green (the truss); span, cable, lamps, bridge, gleams, freighter, wake, gulls."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'straits-bridge-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "The Big Bridge", "category": "nature",
        "description": "The long suspension bridge across the Straits of Mackinac lit at dusk, as a lake freighter passes beneath and gulls glide over the water. #michigan #bridge #pixelart"}
# the series' light pair: a clock in pale turquoise and a date in honey
TEXT = ('#DCFCFF', '#FFD690')
TEXT_LIGHT_MAX_LUMA = 0.116
SAFE_LIGHT = {'mi_straits_sky': 4.6, 'mi_straits_water': 4.2, 'mi_straits_ivory': 1.7, 'mi_straits_green': 4.0}          # the highest step of each new ramp that is safe behind it

# The series' ramps used here, as the opener set them: shadow .. full light, 11 steps (0-10); then this picture's own.
pk.register_ramps({
    # its manganese streaks, roofs, glass, dark hair, crows and tyres: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'mi_ink': pk.make_ramp(['#080A24', '#161A46', '#2C366E', '#566AA4', '#98A8D6', '#E2E8F6']),
    # deep broadleaf forest: blue shade (0-1), forest green (2-4), leaf (5-7), sunlit (8-10)
    'mi_forest': pk.make_ramp(['#0A2A4A', '#0E5050', '#1E7C4C', '#52AA4C', '#A0D25C', '#EAF49C']),
    # white paint, sails, foam and cranes' light: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'mi_white': pk.make_ramp(['#4474BE', '#78A2DC', '#B0CEEE', '#DCEAF6', '#FFF8E8', '#FFFFFA']),
    # red paint of a lighthouse or a barn: plum (0-1), deep red (2-3), red (4-5), coral red (6-7), sunlit (8-10)
    'mi_red': pk.make_ramp(['#3A1044', '#7C1C48', '#BE2C3A', '#EA5440', '#FF9A72', '#FFDCBA']),
    # warm lamps and lit windows, and what stands in their light: night violet (0-1), plum (2-3), brick rose (4), orange (5-6), honey (7-8), cream (9-10)
    'mi_lamp': pk.make_ramp(['#1E1C5C', '#622A6C', '#C2504E', '#FF963A', '#FFD06A', '#FFF8D4']),
    # dusk over the Straits: deep blue (0-2), blue violet (3-4), orchid (5-6), coral (7-8), amber (9-10)
    'mi_straits_sky': pk.make_ramp(['#0C1650', '#1C2E88', '#4A48B4', '#A45CB4', '#F67C7E', '#FFC274']),
    # the water and all the light in it: navy (0-1), strong blue (2-4), blue violet (5), rose (6-7), amber (8), cream (9-10)
    'mi_straits_water': pk.make_ramp(['#081C58', '#0E3C92', '#1C5CB8', '#7C66BC', '#F49470', '#FFEBB6']),
    # ivory steel of the towers and stone of the piers at dusk: violet (0-2), mauve (3-4), rose ivory (5-6), ivory (7-10)
    'mi_straits_ivory': pk.make_ramp(['#2E2A72', '#6E5AA4', '#B88CB0', '#EEC4B0', '#FFE8C8', '#FFFAEA']),
    # green steel of the truss at dusk: ink blue (0-1), deep green (2-4), green (5-7), pale green (8-10)
    'mi_straits_green': pk.make_ramp(['#0A1A46', '#0C3C54', '#146A62', '#3C9C7C', '#94D0A4', '#E0F2CC']),
})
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


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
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


FINE = ('mi_straits_sky',)            # laid in quarter steps; the others in half steps

# ---- where everything stands
MID = 31.5                            # the middle of the panel and of the bridge
BAY = 5                               # hangers stand every fifth column: 34, 39, 44, 49, [54: a tower], 59 and the same turned over
TOWER = 54                            # the middle column of the right tower; the left one stands on 9
LEG = 3                               # the outside of a leg, in columns from the tower's middle
# sky: (row, step); top, cable: the tower's first row and the row where the cable leaves it; low: the cable's lowest row, midway; deck: the road's row; truss: its rows below the road;
# horizon: the first row of water; line: the freighter's waterline; foot: the last row of the piers; struts: the first rows of the towers' struts
PLAN = {
    True: dict(sky=[(0, 0.5), (10, 1.5), (20, 3.25), (27, 5.0), (34, 7.0), (39, 9.0), (42, 9.75)], top=2, cable=4, low=31, deck=33, truss=4, horizon=43, line=49, foot=51, struts=(3, 12, 22, 40)),
    False: dict(sky=[(0, 0.75), (12, 2.0), (24, 3.75), (32, 5.5), (38, 7.25), (43, 9.0), (46, 9.75)], top=10, cable=12, low=36, deck=38, truss=4, horizon=47, line=53, foot=55, struts=(11, 19, 28, 44)),
}


def span(P, x):
    """The cable's row at a column: one parabola from tower to tower, and the same turned round the tower for the side span."""
    half = TOWER - LEG - 0.5 - MID                                      # it leaves the tower at the outside of each leg
    u = max(0.0, half - (abs(abs(x - MID) - (TOWER - MID)) - LEG - 0.5))
    return P['low'] - (P['low'] - P['cable']) * (u / half) ** 2


def cable(P):
    """The pixels of the right half of the cable, an unbroken line: {column: (first row, last row)}."""
    out = {}
    for x in [c for c in range(32, N) if abs(c - TOWER) > LEG]:
        a, b = span(P, max(MID, x - 0.5)), span(P, x + 0.5)
        if x < TOWER:
            hi, lo = b, a
        else:
            hi, lo = a, b
        hi, lo = math.floor(hi + 0.5), math.floor(lo + 0.5)
        out[x] = (hi if hi == lo else hi + 1, lo)
    return out


def twice(T):
    """Copy the right half of a painting to the left half, turned over."""
    T.step[:, :32] = T.step[:, 63:31:-1]
    T.name[:, :32] = T.name[:, 63:31:-1]


def lamps(P):
    """Where the lamps of the right half hang: on the cable at even steps along its length, and on the deck over every hanger."""
    rows = cable(P)
    way = [(x, y) for x in range(32, TOWER - LEG) for y in range(rows[x][1], rows[x][0] - 1, -1)]
    up = way[2::6]
    side = [(2 * TOWER - x, y) for x, y in up if 2 * TOWER - x < N]
    return up + side, [(x, P['deck']) for x in range(34, N, BAY) if x != TOWER]


def bridge(P, shine=0.0):
    """The bridge alone. shine: steps added to the lamps (and half of it to the ivory near them)."""
    B = Tones()
    deck, under, rows = P['deck'], P['deck'] + P['truss'], cable(P)
    sky = lambda y: float(np.interp(y, *zip(*P['sky'])))
    for x in range(34, N, BAY):                                         # hangers: the sky's own ramp, a step off it
        if x != TOWER:
            for y in range(rows[x][1] + 1, deck):
                B.dot(x, y, 'mi_straits_sky', max(0.0, sky(y) - 1.7))
    for x, (a, b) in rows.items():
        for y in range(a, b + 1):
            B.dot(x, y, 'mi_straits_ivory', whole(np.interp(sky(y), [2, 6], [5.0, 6.0]), 2))
    for x in range(32, N):                                              # the deck: a pale road edge, a dark chord, posts and braces, a dark chord
        at = (x - 34) % BAY
        B.dot(x, deck, 'mi_straits_green', 7.0)
        for y in range(deck + 1, under):
            chord = y in (deck + 1, under - 1)
            B.dot(x, y, 'mi_straits_green', 2.0 if chord else 1.0 if at == 0 else 4.5)
    # the tower: two legs of two columns, three columns of sky between; the side toward the middle catches the afterglow
    for y in range(P['top'], P['foot'] - 2):
        near = 1.2 * math.exp(-((y - deck) / 7.0) ** 2) if y < deck else -1.4
        for x, s in ((TOWER - 3, 8.2), (TOWER - 2, 5.4), (TOWER + 2, 7.2), (TOWER + 3, 4.4)):
            B.dot(x, y, 'mi_straits_ivory', whole(s - 0.9 + near + 0.4 * shine, 2))
    for y in P['struts']:
        for x in (TOWER - 1, TOWER, TOWER + 1):
            B.dot(x, y, 'mi_straits_ivory', 5.8 if y < deck else 4.0)
            B.dot(x, y + 1, 'mi_straits_ivory', 3.6 if y < deck else 2.6)
    for j, (wide, s) in enumerate(((4, 5.4), (5, 4.2), (5, 1.4))):      # the pier in the water
        for x in range(TOWER - wide, TOWER + wide + 1):
            B.dot(x, P['foot'] - 2 + j, 'mi_straits_ivory', s + (0.8 if x < TOWER - 1 and j < 2 else 0))
    up, along_ = lamps(P)
    for x, y in up:
        B.dot(x, y, 'mi_lamp', 8.2 + shine)
    for x, y in along_:
        B.dot(x, y, 'mi_lamp', 8.6 + shine)
    twice(B)
    return B


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


# ---- sky, shores and water

def backdrop(P):
    T = Tones()
    H = P['horizon']
    s = np.interp(YY, *zip(*P['sky']))
    s = s + 0.7 * np.exp(-((XX - MID) / 15.0) ** 2 - ((YY - H) / 7.0) ** 2) - 0.5 * np.clip((np.abs(XX - MID) - 16) / 16, 0, 1) * (YY > H - 14)
    T.put(YY < H, 'mi_straits_sky', whole(np.clip(s, 0, 10), 4))
    q = YY - H                                                          # the water: the sky's last light far out, then strong blue
    w = np.interp(q, [0, 1, 2, 4, 9, 20], [6.4, 5.6, 4.6, 3.6, 2.8, 1.4])
    w = w + 0.7 * (vn(XX / 7.0, YY * 1.0, 1.0, 5) > 0.70) - 0.6 * (vn(XX / 8.0, YY * 1.0, 1.0, 9) > 0.74)
    T.put(q >= 0, 'mi_straits_water', whole(w, 2))
    for x in range(N):                                                  # low wooded shores
        for a, far, tall, seed in ((21 - x, 21, 2.6, 3), (x - 45, 18, 2.2, 8)):
            if a > 0:
                h = int(round(0.6 + tall * (a / far) ** 0.7 + 0.8 * (float(vn(x, 0, 4.0, seed)) - 0.5)))
                for j in range(h):
                    T.dot(x, H - 1 - j, 'mi_forest', 0.4 + 0.6 * (j == h - 1))
    return T


# ---- the freighter: h hull, H its lit upper edge, r red bottom paint, W house in the light, w house in shade, g lit window, d dark roof, f funnel, c hatch
SHIP = {
    True: ['..ff..........................',
           '.dffd....................dddd.',
           '.WWWWw...................gggw.',
           '.WgggW...................WWWw.',
           'HHHHHHHH................HHHHHH',
           'hhhhhhhhHHHHHHHHHHHHHHHHhhhhhh',
           'hhhhhhhhhhhhhhhhhhhhhhhhhhhhh.',
           '.rrrrrrrrrrrrrrrrrrrrrrrrrrr..'],
    False: ['.ff.......................',
            'dffd.................dddd.',
            'WWWWw................gggw.',
            'WgggW................WWWw.',
            'HHHHHHHHHHHHHHHHHHHHHHHHHH',
            'hhhhhhhhhhhhhhhhhhhhhhhhh.',
            '.rrrrrrrrrrrrrrrrrrrrrrr..'],
}
LAP, GO = 96, 3                       # the freighter's round in columns, and its step a pose: 32 poses of 3 close the loop


def ship_at(art, p):
    """The column of the freighter's stern at pose p; at pose 0 it lies midway between the towers."""
    long = len(SHIP[art][0])
    start = 32 - long // 2
    return (start + GO * p + long + 1) % LAP - long - 1


def freighter(T, P, art, p):
    if not 3 - len(SHIP[art][0]) <= ship_at(art, p) <= N - 3:
        return
    T.sprite(SHIP[art], ship_at(art, p), P['line'] - 1, dict(h=('mi_red', 2.4), H=('mi_red', 4.6), r=('mi_ink', 0.6), W=('mi_white', 7.4), w=('mi_white', 2.0), g=('mi_lamp', 8.6), d=('mi_ink', 2.6), f=('mi_ink', 3.6), c=('mi_red', 3.4)))


def wake(T, P, art, p):
    """Foam where the stern has just been, fading as it ages, and a dark broken image of the hull."""
    at, long, y = ship_at(art, p), len(SHIP[art][0]), P['line']
    for x in range(max(0, at + 1), min(N, at + long - 1)):
        if (x * 7) % 5 != 0:
            T.dot(x, y, 'mi_straits_water', 0.4)
    for i in range(0, 15):
        for x, row, s in ((at - i, y - 1, 7.0 - 0.30 * i), (at - i - 3, y, 5.8 - 0.22 * i)):
            if 0 <= x < N and (x + row) % 4 != 0 and s > T.step[row, x]:
                T.dot(x, row, 'mi_straits_water', whole(s, 2))


def since(art, p, x):
    """Poses since the freighter's stern passed column x."""
    return ((ship_at(art, p) - x) % LAP) / GO


# ---- light on the water

# the deck lamps' light, hand-laid and unlike, by the lamp's column, a letter for each row below the pier's foot: B bright, M middling, d dim, . dark water; l and r a bright one with a dim fleck to its left or right
GLEAM = {19: '.MdM.d.d', 24: 'BrMlB.lMrd.Md', 29: '.dM.Md.d', 34: 'M.Md.dM.d', 39: 'lBMrM.rBMl.dM', 44: 'MdM.M.d'}
LIT = {'B': (0, 8.8, 0), 'M': (0, 7.4, 0), 'd': (0, 6.2, 0), 'l': (1, 8.6, 0), 'r': (0, 8.6, 1)}
TALL = [(0, -3, 7, 6.6), (1, -2, 5, 5.8), (2, -3, 7, 6.8), (3, -2, 5, 5.6), (4, -3, 6, 6.6), (5, -1, 4, 5.4), (6, -2, 5, 6.4), (8, -3, 6, 6.2), (9, -1, 3, 5.2), (10, -2, 5, 5.8)]          # a tower's pale image


def gleams(T, P, art, p, shine):
    """Long broken pieces of light under the lamps and the towers, in level dashes. They sway a pixel once a loop, pairs of rows together, and a pixel more just after the freighter's stern has gone by."""
    def way(col, j):
        """How many columns the light of a lamp has swung, j rows below the pier's foot."""
        rock = math.exp(-((since(art, p, col) - 5.5) / 3.0) ** 2)
        return int(round((0.55 + rock) * math.sin(2 * math.pi * p / BEATS + 0.5 * (j // 2) + 0.1 * col) * min(1.0, 0.5 + j / 8)))

    def dash(x0, y, long, s):
        for i in range(long):
            if 0 <= x0 + i < N and y < N:
                T.dot(x0 + i, y, 'mi_straits_water', whole(s - (1.0 if long > 2 and i in (0, long - 1) else 0) + 0.6 * shine, 2))

    for j, dx, long, s in TALL:
        dash(TOWER + dx + way(TOWER, j), P['foot'] + 1 + j, long, s)
        dash(63 - TOWER - dx - long + 1 + way(63 - TOWER, j), P['foot'] + 1 + j, long, s)
    for col, rows in sorted(GLEAM.items()):
        for j, ch in enumerate(rows):
            if ch != '.':
                left, s, right = LIT[ch]
                x, y, s = col + way(col, j), P['foot'] + 1 + j, s - 0.10 * j
                dash(x, y, 1, s)
                if left:
                    dash(x - 1, y, 1, 6.4)
                if right:
                    dash(x + 1, y, 1, 6.4)


# ---- gulls: W white, w white in shade, g grey wing, k dark tip, y bill
GULLS = {
    'up': ['.......gk..', '..k...ggg..', '..gg.ggg...', '...gWgg....', 'yWWWWWWW...', '....wwwwWW.'],
    'glide': ['...........', '........ggk', '.kgg..ggg..', '...gWWgg...', 'yWWWWWWW...', '....wwwwWW.'],
    'small': ['g.....g', '.gg.gg.', '...WW..', '....Ww.'],
    'smalldip': ['.......', 'gg...gg', '..gWg..', '...Ww..'],
}


def gull(T, x, y, pose, flip=False):
    T.sprite(GULLS[pose], x, y, dict(W=('mi_white', 8.8), w=('mi_white', 5.0), g=('mi_white', 4.6), k=('mi_ink', 1.0), y=('mi_lamp', 6.6)), flip=flip)


FLAP = (3, 4, 7, 8, 18, 19, 22, 23)         # the poses in which the near gull's wings are up


def gulls(T, art, p):
    x = 26 - 3 * p                                                      # one crosses low over the near water, against the freighter
    x = (x + 12) % LAP - 12
    y = {True: 60, False: 61}[art] - int(round(1.5 * math.sin(2 * math.pi * p / BEATS)))
    if -7 <= x <= N - 4:                                                # nothing until four columns of it show
        gull(T, x, y, 'up' if p in FLAP else 'glide')
    if art:
        t = 2 * math.pi * p / BEATS
        gull(T, 20 + int(round(3.0 * math.sin(t))), 13 + int(round(1.4 * math.cos(t))), 'small' if p % 16 < 11 else 'smalldip')
        gull(T, 35 + int(round(2.6 * math.sin(t + 2.1))), 8 + int(round(1.2 * math.cos(t + 2.1))), 'smalldip' if (p + 5) % 16 < 11 else 'small', flip=True)


def cars(T, P, p):
    """Headlights crawl along the road's edge to the right, tail lights to the left; each has the road to itself."""
    for x, s in (((5 + 2 * p) % N, 7.2), ((50 - 2 * p) % N, 4.4)):
        if T.names[T.name[P['deck'], x]] == 'mi_straits_green':
            T.dot(x, P['deck'], 'mi_lamp', s)


def scene(art, p=0, only=None):
    P = PLAN[art]
    shine = whole(1.3 * (0.5 - 0.5 * math.cos(2 * math.pi * (p - 4) / BEATS)), 4)
    T = backdrop(P)
    if only is None:
        wake(T, P, art, p)
        freighter(T, P, art, p)
    over(T, bridge(P, 0.0))
    up = bridge(P, shine)
    over(T, up, np.ones((N, N), bool) if art else YY >= P['deck'])
    gleams(T, P, art, p, shine)
    if only is None:
        cars(T, P, p)
        gulls(T, art, p)
    return T


def frame_at(p, art, only=None):
    im = np.zeros((N, N, 3))
    scene(art, p, only).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'straits')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT for n, v in SAFE_LIGHT.items() for i in range(round(v * 10) + 1)) >= 4.55
    skies = {'dusk': [(y, pk.shade('mi_straits_sky', np.interp(y, *zip(*PLAN[False]['sky'])))) for y in (4, 12, 24)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
