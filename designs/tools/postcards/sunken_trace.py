"""sunken-trace: a walker and a dog on the old footpath near Port Gibson, a rustle in the leaves, a leaf on a nose and one shaft of sun; Mississippi, for 26 February 2028, on a 64x64 LED panel.

The picture. A broad path of pale trodden earth lies deep between two tall soft banks of tan and violet-brown earth. Bare trees lean over both rims, their roots hang free down the sides, ferns and fallen leaves lie along the feet, and the far end stands open to a hazy warm sky. One slanting shaft of sun lies on the left bank and the leaves. The walker, dark curls tied up, wears a blue jacket, a yellow daypack and walking shoes; the dog is black and cream with a coral harness, on a lead.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A squirrel digs in the leaves at the foot of a long root. The two are nearly past when the dog hears it, turns round and trots back, and the walker is walked back after it. The squirrel is up on the root before they come, and a leaf comes down on the dog's nose. The dog shakes it off, the walker pats a thigh, and they set off again.

How the loop closes. As soon as the dog has turned away the squirrel runs down and digs again; they walk on over the same few steps, and it rustles again. Nobody leaves the picture. The shaft wanders with the gap in the boughs: over to the root while the dog is there, and back again.

The face. The same path, people and size under lower banks: clock and date stand on the plain sky between the rims with the dark text pair, and nothing changes above row 28.

Facts, each from a page that was read. National Park Service, Sunken Trace at milepost 41.5: American Indian tribes first used the animal trails that became the route, and later thousands of walkers, riders and wagons wore the soft loess down. National Park Service, audio description of the parkway's wayside exhibits: the banks are taller than an adult, trees and shrubs cling to the sides, the sunken path is strewn with leaves. National Park Plan on this stop: up to fifteen feet deep in places. National Park Service, pets on the parkway: dogs may use the trails on a leash of at most 6 feet. The health statistics centre of the CDC: women 63.5 inches tall on average. Border Collie Society of America: 18 to 22 inches at the withers. Animal Diversity Web: a grey squirrel is 380 to 525 mm long with its tail. North Carolina Extension: the Christmas fern keeps green fronds in winter and grows on slopes.

Sizes. The walker is 19 px tall; at 1.61 m that is 11.8 px to the metre. The banks at the sides stand 47 to 55 px or 4.0 to 4.7 m high on the art version, 42 to 45 px or 3.6 to 3.8 m on the face. The path is about 35 px or 3 m wide at the walker's feet; no page read gives its width. The dog is 6 px or 0.51 m at the shoulder; the lead is 12 px or 1.0 m at its longest.

Where it departs from them. Heads are larger than life. The squirrel is about 9 px long, near twice its size. A real gap in the boughs would not wander so far in ten seconds. The real banks slope more and are greener for most of the year; this is late February.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sunken-trace'
FRAMES, SPEED = 48, 200
META = {"title": "The Sunken Trace", "category": "nature",
        "description": "Late February near Port Gibson, Mississippi: an old footpath worn deep between high earth banks, roots hanging free, one shaft of sun wandering over the leaves. A walker and a dog are nearly past when something rustles behind them. The dog has to go and see, and a leaf comes down on its nose. Up on the root, a squirrel knows nothing about it. "
                       "#natcheztrace #mississippi #pixelart"}
# the series' dark text pair, for the hazy sky between the rims
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'ms_carngold': pk.make_ramp(['#3C1C30', '#80481E', '#C8861C', '#F2B830', '#FFE07C', '#FFF8D0']),
    'ms_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ms_cobaltglass': pk.make_ramp(['#0C1050', '#1A2C9A', '#2E58D2', '#5E92EC', '#A8CCF8', '#F0F8F8']),
    'ms_husk': pk.make_ramp(['#402A30', '#78583C', '#B28E54', '#DCBE7C', '#F4E2AE', '#FFFAE0']),
    'ms_bank': pk.make_ramp(['#241A2C', '#4C3838', '#7E6248', '#B49266', '#E0C48E', '#FCEEC4']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_softmorning': pk.make_ramp(['#4A66A4', '#7CA2CA', '#AECCCC', '#DCDEBE', '#F6E9C2', '#FFF8E2']),
    'ms_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'ms_beech': pk.make_ramp(['#142A34', '#2A5040', '#548044', '#8EAE4C', '#C8D06C', '#F4F0B0']),
    'ms_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'ms_corkbark': pk.make_ramp(['#2A1626', '#562C2E', '#8A4A38', '#B87454', '#D8A684', '#F2DAC0']),
    'ms_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ms_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'ms_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ms_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ms_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ms_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ms_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'ms_oakbark': pk.make_ramp(['#1C1826', '#38303A', '#5C4E50', '#867668', '#B6A488', '#E8D8B4']),
    'ms_barncat': pk.make_ramp(['#0A0A16', '#1C1A2A', '#38324A', '#6A6072', '#AEA09A', '#F2E6D0']),
})
# drawn in quarter steps
FINE = ('ms_softmorning',)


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

# left, right: the outline of each bank along its rim, from the side of the panel down to the gap at the far end; lfoot, rfoot: where the bank meets the leaves, from the gap back to the side of the panel
PLAN = {
    True: dict(left=[(-2, 10), (6, 9.4), (14, 10.4), (21, 13), (27, 19), (31.6, 28), (34.6, 37), (37, 44)], lfoot=[(37, 45), (28, 47.6), (17, 51), (7, 55.4), (-2, 58)],
               right=[(66, 4), (60, 5), (54.6, 8.6), (50.4, 15), (47.4, 25), (45, 35), (43.4, 44)], rfoot=[(43.4, 45), (48, 47.6), (54, 52.6), (59, 59), (62, 66)],
               sky=[(0, 1.8), (10, 2.4), (22, 4.2), (32, 6.6), (45, 8.4)]),
    False: dict(left=[(-2, 14.6), (3, 16.6), (6.4, 22), (9, 27.4), (15, 28.8), (23, 29.6), (29, 32), (33.6, 37), (37, 44)], lfoot=[(37, 45), (28, 47.6), (17, 51), (7, 55.4), (-2, 58)],
                right=[(66, 14), (60, 17.6), (55.6, 25), (52.4, 28.8), (48.6, 31.4), (45.6, 37), (43.4, 44)], rfoot=[(43.4, 45), (48, 47.6), (54, 52.6), (59, 59), (62, 66)],
                sky=[(0, 1.7), (12, 2.0), (25, 3.0), (31, 4.6), (37, 6.4), (45, 8.4)]),
}
WALK, TROT = 58, 60                                                           # the rows their feet stand on


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B):
    """Lay the painted pixels of B over T, keeping ramp and step."""
    for i, n in enumerate(B.names):
        T.put((B.step >= 0) & (B.name == i), n, B.step)


def along(a, b, r, tip=None):
    """The pixels within r of the line from a to b; tip: the radius at b, when it tapers."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= (r if tip is None else r + (tip - r) * t)


def elbow(a, b, bone, side=1):
    """The elbow or knee between two equal bones; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def smooth(pts, n=6):
    """More points on a soft curve through the given ones."""
    P = [pts[0], *pts, pts[-1]]
    out = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for t in np.arange(n) / n:
            out.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t ** 2 + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return out + [pts[-1]]


def limb(T, pts, r, tip, name, step, shade=0.0):
    """A trunk, branch or root along a soft curve, tapering from r to tip, its right side lit."""
    P = smooth(pts, 5)
    on, lit = np.zeros((N, N), bool), np.zeros((N, N), bool)
    for i, (a, b) in enumerate(zip(P, P[1:])):
        u, v = r + (tip - r) * i / len(P), r + (tip - r) * (i + 1) / len(P)
        on |= along(a, b, u, v)
        if u > .9:
            lit |= along((a[0] + u * .6, a[1]), (b[0] + v * .6, b[1]), u * .5, v * .5)
    if shade:                                                                 # a free root throws its shadow on the bank beside it
        T.lift(shifted(on, -2, 1) & ~on & T.isa('ms_bank'), -shade)
    T.put(on, name, step)
    T.put(on & lit, name, step + 1.6)


# ---- the hollow way
def fern(T, x, y, s, flip=1, step=4.6):
    """A tuft of evergreen fern: arching fronds from one root."""
    for dx, dy, d in ((-4, -1, 0), (-3, -3, 1), (0, -4, 1.4), (3, -3, 1.8), (4, 0, .8)):
        e = (x + flip * dx * s, y + dy * s)
        m = (x + flip * dx * s * .5, y + dy * s * .5 - 1.1 * s)
        for a, b in (((x, y), m), (m, e)):
            T.put(along(a, b, .55), 'ms_beech', step - 1.4 + d)


LEAVES = ('ms_cloth_rust', 'ms_corkbark', 'ms_dog', 'ms_dog', 'ms_husk', 'ms_husk')
TINT = {'ms_cloth_rust': 3.6, 'ms_corkbark': 3.8, 'ms_dog': 4.0, 'ms_husk': 4.0}


def litter(T, on, seed, much, dim=0.0):
    """Fallen leaves: short dashes in five browns, thicker where `much` (0 to 1) is high."""
    for y in range(N):
        for x in range(-1, N, 2):
            u = x + y % 2
            h = _hash(u, y, seed)
            if 0 <= u < N - 1 and on[y, u] and h < much[y, u]:
                c = LEAVES[int(_hash(u, y, seed + 3) * len(LEAVES))]
                w = 1 + (_hash(u, y, seed + 5) > .45 and y > 48)
                T.put(box(u, y, u + w - 1, y) & on, c, TINT[c] - dim + 1.0 * (_hash(u, y, seed + 7) - .5))


def bank(T, rim, foot, seed, base, turn):
    """One bank of soft earth: rounded flutes washed out by rain, light at the rim, dark in the hollows at its foot; turn: which way it faces the sun."""
    P = smooth(rim) + smooth(foot)
    on = poly(P + [(P[-1][0], P[0][1])]) if turn > 0 else poly(P + [(66, 66)])
    xs, ys = zip(*sorted(smooth(rim)))
    top = np.interp(XX, xs, ys)
    deep = np.clip(YY - top, 0, 60)
    wave = vn(XX + .5 * turn * YY, YY / 2.2, 7.0, seed) - .5
    fine = vn(XX, YY / .8, 3.0, seed + 1) - .5
    s = base + 2.2 * np.exp(-deep / 3.0) - .03 * deep + 1.9 * wave + 1.1 * fine
    T.put(on, 'ms_bank', whole(s, 2))
    T.put(on & ~shifted(on, 0, 1), 'ms_bank', 8.2)
    return on


ROOTS = {True: [[(9, 10), (10.4, 17), (8.6, 26), (10.6, 36), (9.4, 46), (7, 55)], [(17.6, 11.4), (19.4, 17), (17.6, 24), (19.4, 32)], [(18.8, 17), (22.6, 22), (22.8, 28)], [(3, 10), (2.0, 19), (3.8, 28), (2.6, 34)],
                [(26.6, 19), (27.6, 25), (26.6, 32), (28, 37)], [(56, 8), (54.4, 16), (56, 25), (53.6, 34)], [(53, 10.6), (47.4, 15), (46.4, 22), (47.4, 28), (46, 33)], [(61.6, 5), (62, 16), (60, 26), (61.4, 39)]],
         False: [[(7, 26), (9, 31), (8, 38), (10, 46), (7, 55)], [(16, 29), (18, 34), (16.4, 40), (18, 45)], [(17.4, 33), (21.4, 36), (21.4, 41)], [(2, 17), (1.4, 26), (3, 34), (2, 40)],
                 [(27, 31), (27.8, 35), (26.8, 40)], [(54, 27), (49, 30), (47.6, 34), (48.4, 39)], [(57, 24), (55.6, 32), (57, 38), (55.6, 44)], [(61.4, 17), (62, 27), (60, 36), (61.4, 45)]]}


def still(art):
    if art in _STILL:
        return _STILL[art].copy()
    P = PLAN[art]
    T = Tones()
    T.put(YY < 48, 'ms_softmorning', sky_steps(P['sky'], YY))
    # woods beyond the far end, faint
    for limbs in (((38, 46), (39.4, 37), (38.2, 29)), ((41.4, 46), (42.4, 38), (45, 27)), ((41.8, 42), (40.6, 36)))[:3 if art else 2]:
        for a, b in zip(limbs, limbs[1:]):
            T.put(along(a, b, .5) & (YY > (20 if art else 33)), 'ms_haywood', 7.8)
    # the floor: pale trodden earth, leaves toward both feet
    T.put(YY >= 44, 'ms_bank', 6.4)
    mid = np.interp(YY, [44, 50, 57, 64], [40.4, 39, 36, 34])
    half = np.interp(YY, [44, 50, 57, 64], [2.6, 7.5, 16, 24])
    off = np.abs(XX - mid) / half
    T.put((YY >= 44) & (YY < 48), 'ms_bank', whole(np.clip(8.6 - 2.4 * np.clip(off - .8, 0, 1), 6, 9), 2))
    T.put(YY >= 48, 'ms_bank', whole(6.4 - .06 * (YY - 48) - .9 * np.clip(off - .7, 0, 1) + .8 * (vn(XX / 4, YY, 2.0, 11) - .5), 2))
    floor = YY >= 45
    T.put(floor & ~((XX > 18 + 2 * vn(0 * XX, YY, 2.0, 9)) & (XX < 43) & (YY < 57)) & (YY > 47) & (off > 1.0 + .3 * (vn(XX, YY, 4.0, 12) - .5)), 'ms_dog', 2.8)
    calm = (XX > 18 + 2 * vn(0 * XX, YY, 2.0, 9)) & (XX < 43) & (YY < 57)                 # nothing busy behind the walker
    litter(T, floor & ~calm, 21, np.clip(.09 + .75 * (off - .75) / .4, .07, .72))
    # the banks
    L = bank(T, P['left'], P['lfoot'], 3, 4.6, 1)
    R = bank(T, P['right'], P['rfoot'], 8, 3.7, -1)
    low = np.interp(XX, *zip(*sorted(smooth(P['lfoot']))))
    litter(T, L & (XX < 19) & (low - YY < 6 * vn(XX, 0 * XX, 5.0, 31)), 22, np.full((N, N), .8), .6)
    # moss on the shaded bank
    T.put(R & (vn(XX - .5 * YY, YY / 2, 4.0, 41) > .68) & (YY > 30), 'ms_beech', whole(2.6 + 1.6 * (vn(XX, YY, 2.0, 42)), 2))
    trees(T, art)
    for i, r in enumerate(ROOTS[art]):
        limb(T, r, 1.35 if i in (0, 5) else .95, .45, 'ms_bark', 6.2 if r[0][0] < 32 else 5.4, 1.6)
    x = 10 if art else 8                                                      # the stub of root the squirrel sits on
    limb(T, [(x, 38.6), (x + 4, 39.4), (x + 7, 39.6), (x + 8.6, 42)], .9, .5, 'ms_bark', 6.2, 1.6)
    for x, y, s, f in ((1, 59, 1.0, 1), (24, 48, .7, 1), (57, 55, 1.0, -1), (49.6, 47.4, .5, -1), (53, 42, .6, 1), (17.6, 51.6, .7, -1)) + (((22, 38, .7, 1), (13, 30, .7, 1), (58, 31, .8, -1)) if art else ((23, 45, .0, 1), (58, 40, .7, -1))):
        if s:
            fern(T, x, y, s, f)
    _STILL[art] = T
    return T.copy()


_STILL = {}


def trees(T, art):
    """Bare trees on both rims, all at a slant, their roots washed out of the edge."""
    if art:
        limb(T, [(6, 11), (9, 5), (15, -3)], 2.6, 2.0, 'ms_oakbark', 3.4)
        limb(T, [(10, 4), (6, 1), (4, -3)], 1.0, .7, 'ms_oakbark', 3.4)
        limb(T, [(19, 13), (23, 7), (30, 2), (33, -3)], 1.7, 1.0, 'ms_oakbark', 3.0)
        limb(T, [(25, 5.6), (24.4, 1), (26, -3)], .8, .5, 'ms_oakbark', 3.0)
        limb(T, [(58, 7), (54, 1), (50, -4)], 2.8, 2.2, 'ms_oakbark', 3.0)
        limb(T, [(53, 0), (46, 3), (41, 3), (37, 6)], .9, .4, 'ms_oakbark', 3.0)
        limb(T, [(49, 2), (46, 6), (45.4, 10)], .8, .5, 'ms_oakbark', 3.4)
    else:
        limb(T, [(2.6, 19), (4.6, 12), (2, 4), (3.4, -3)], 2.4, 1.6, 'ms_oakbark', 3.4)
        limb(T, [(4.4, 13), (7, 8), (7.4, 3)], .8, .4, 'ms_oakbark', 3.4)
        limb(T, [(60, 19), (58.6, 10), (61, 0), (61, -3)], 2.4, 1.7, 'ms_oakbark', 3.0)
        limb(T, [(59, 10), (57, 5), (57, 0)], .8, .4, 'ms_oakbark', 3.2)


# ---- the shaft of sun
def shaft(T, x, art):
    """Light added to what is there: a slanting band in the air before the banks and a pool on the leaves round x, both with soft edges."""
    tx, ty = 43, -2
    foot = 58
    t = np.clip((YY + .5 - ty) / (foot - ty), 0, 1)
    c = tx + (x - tx) * t
    w = 2.6 + 4.4 * t
    air = np.clip(1.25 - np.abs(XX + .5 - c) / w, 0, 1)
    air = air * air * (3 - 2 * air)
    leaf = np.where(T.isa('ms_corkbark', 'ms_cloth_rust'), .25, np.where(T.isa('ms_dog'), .55, 1))      # red leaves would glow like embers
    solid = T.step >= 0
    T.lift(solid & (YY >= (0 if art else 28)) & (YY < foot) & ~T.isa('ms_softmorning'), 2.9 * leaf * air)
    pool = np.clip(1.3 - np.hypot((XX + .5 - x) / 11, (YY + .5 - foot) / 4.6), 0, 1)
    T.lift(solid & (YY > 45), 2.4 * leaf * pool * pool * (3 - 2 * pool))


# ---- the walker. Letters: h hair, H lit hair, s skin, n nose, m mouth, e eye
SKIN = 3.8
HEAD = ['...hh...',
        'hh.hhhh.',
        'hhhhHhs.',
        'hhhhsss.',
        '.hhsses.',
        '..hssssn',
        '...smms.',
        '...ssss.']
INK = dict(h=('ms_hair', .5), H=('ms_hair', 1.8), s=('ms_skin', SKIN), n=('ms_skin', SKIN + .7), m=('ms_skin', SKIN - .9), e=('ms_hair', 0))
BONE = 3.3
SLEEVE = 6.0
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand
JACKET, TROUSERS = ('ms_cobaltglass', 3.0), ('ms_steel', 2.4)
DAYPACK = ['.ll',
           'lll',
           'ddd',
           'pbp',
           'ppp',
           '.pp']                                                             # l flap, d its edge, b buckle
CANVAS = dict(l=('ms_carngold', 6.8), p=('ms_carngold', 5.6), d=('ms_carngold', 3.0), b=('ms_cloth_white', 8.0))
# feet as (forward, up) of the near and the far foot
GAIT = {'stand': ((-.6, 0), (1.0, 0)), 0: ((2.4, 0), (-2.4, 0)), 1: ((.6, 0), (-.8, 1.2)), 2: ((-2.4, 0), (2.4, 0)), 3: ((-.8, 1.2), (.6, 0))}


def arm(T, who, a, c, side, dim=0.0):
    """An arm of two bones of one length in a long sleeve, and a hand a pixel wider than the wrist."""
    e = elbow(a, c, BONE, side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    T.put(along(e, (e[0] + .8 * (c[0] - e[0]), e[1] + .8 * (c[1] - e[1])), .62), JACKET[0], SLEEVE - dim)
    T.put(along(a, e, .85), JACKET[0], SLEEVE - dim)
    grip(T, c, dim)


def grip(T, c, dim=0.0):
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    T.put(box(x, y, x + 1, y), 'ms_skin', SKIN + .9 if y > WALK - 7 and dim == 0 else SKIN - .8 - .5 * dim)     # light on the trousers, dark on the pale ground


def walker(T, x, face, looks, gait, near, far):
    """The walker at x, facing right (1) or left (-1); looks: which way the head is turned; near, far: the hands, forward and down from the shoulder. Returns the hand that holds the lead."""
    F = WALK + 1
    dip = .0
    hip, neck = (x, F - 6.2 + dip), (x + .3 * face, F - 11.0)
    s = (neck[0] - .2 * face, neck[1] + 1.1)
    g = GAIT[gait]
    f = (s[0] + .8 * face, s[1])
    fh = (f[0] + face * far[0], f[1] + far[1])
    arm(T, 'far', f, fh, face, 1.6)
    for k, tone in ((1, -.9), (0, 0)):
        foot = (x + face * g[k][0], F - .9 - g[k][1])
        h = (hip[0] + face * (.5 if k else -.3), hip[1])
        kn = elbow(h, foot, 3.0, -face)
        T.put(along(h, kn, 1.05) | along(kn, foot, .8), TROUSERS[0], TROUSERS[1] + tone)
        u = int(np.floor(foot[0]))
        T.put(box(min(u, u + face), int(foot[1]), max(u, u + face), int(foot[1])), 'ms_hair', 1.0 if k else 2.6)
    on = along(hip, neck, 1.9, 2.2) & (YY + .5 >= neck[1] - .6) & (YY + .5 <= hip[1] + 1.0)
    T.put(on, *JACKET)
    bx = int(np.floor(neck[0] - 2.4 * face))
    T.sprite(DAYPACK, min(bx, bx - 2 * face), int(neck[1]) + 6, CANVAS, face < 0)
    T.put(box(bx + 4 * face, neck[1], bx + 4 * face, neck[1] + 3), *CANVAS['d'])          # the strap over the shoulder
    nh = (s[0] + face * near[0], s[1] + near[1])
    hx = int(np.floor(neck[0])) - (4 if looks > 0 else 3)
    T.sprite(HEAD, hx, int(neck[1]) - 1, INK, looks < 0)
    if face < 0:
        grip(T, fh, 1.2)
    arm(T, 'near', s, nh, face)
    return nh if face > 0 else fh


# ---- the dog: black and cream, ears folded, a coral harness
COAT, CREAM = ('ms_barncat', 2.4), ('ms_cloth_white', 7.6)
FUR = dict(k=COAT, K=('ms_barncat', 4.2), c=CREAM, e=('ms_carngold', 5.0), n=('ms_hair', 0), o=('ms_coral', 5.4), l=('ms_carngold', 5.6), E=('ms_barncat', 1.2))
NOSE = {'level': ['.kkkk..',
                  'EkkKkk.',
                  'EEkekkc',
                  '.Ekcccn',
                  '..ccc..'],
        'down': ['.kkkk.',
                 'EkkKkk',
                 'EEkekk',
                 '.Ekccc',
                 '..cccn'],
        'leaf': ['.kkkk..',
                 'EkkKkk.',
                 'EEkekll',
                 '.Ekclln',
                 '..ccc..'],
        'shake': ['E.kkk.E',
                  'EkkckkE',
                  '.ekcke.',
                  '.kcnck.',
                  '..ccc..'],
        'shook': ['..kkk..',
                  '.kkckk.',
                  'EekckeE',
                  'EkcnckE',
                  '..ccc..']}
# each foot forward of its shoulder or hip, and up: near front, far front, near hind, far hind
STEPS = {'stand': ((0, 0), (1, 0), (0, 0), (1, 0)), 0: ((2, 0), (-1.4, 0), (-1.4, 0), (2, 0)), 1: ((0, 0), (0, 1), (0, 1), (0, 0)), 2: ((-1.4, 0), (2, 0), (2, 0), (-1.4, 0)), 3: ((0, 1), (0, 0), (0, 0), (0, 1))}


def dog(T, x, face, gait, head, tail, hand):
    """The dog, its middle at column x; the lead lies over its back and under its head."""
    G = TROT
    X = lambda u: x + face * u + .5                                           # noqa: E731
    S = STEPS[gait]
    for (u, k, tone) in ((2.4, 1, 1.0), (-2.6, 3, 1.0), (1.6, 0, COAT[1]), (-3.4, 2, COAT[1])):
        d, up = S[k]
        T.put(along((X(u), G - 2.6), (X(u + d), G - up + .5), .55), COAT[0], tone)
        T.dot(x + face * int(np.round(u + d)), G - up, CREAM[0], CREAM[1] - (2.4 if k % 2 else 0))
    for t0, t1 in zip(tail, tail[1:]):
        T.put(along((X(t0[0]), G + t0[1] + .5), (X(t1[0]), G + t1[1] + .5), .6), *COAT)
    T.dot(x + face * tail[-1][0], G + tail[-1][1], *CREAM)
    rows = ['.kKKKKoK.', 'kkkkkkokc', '.kkkkkocc']
    T.sprite(rows, x - (4 if face > 0 else 4), G - 3, FUR, face < 0)
    lead(T, hand, (x + face, G - 5))
    h = NOSE[head]
    dx, dy = {'level': (2, -5), 'leaf': (2, -5), 'down': (3, -1), 'shake': (1, -5), 'shook': (1, -5)}[head]
    w = len(h[0])
    T.sprite(h, x + dx if face > 0 else x - dx - w + 1, G + dy, FUR, face < 0)


TAILS = [[(-4, -4), (-6, -3), (-7, -4)], [(-4, -4), (-6, -3), (-7, -3)]]             # carried low, clear of the lead


def lead(T, hand, b):
    """The lead, tight from beside the hand to the harness's top at pixel b."""
    x, y = int(np.floor(hand[0])), int(np.floor(hand[1]))
    away = abs(b[0] - x - .5) > 2
    a = (x + 2 if b[0] > x else x - 1, y) if away else (b[0], y + 1)
    n = max(abs(a[0] - b[0]), abs(a[1] - b[1]), 1)
    for t in np.arange(n + 1) / n:
        T.dot(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 'ms_coral', 4.6)


# ---- the squirrel
SQUIRREL = {'dig': ['.GG.....',
                    'GggG....',
                    'Gg.g.g..',
                    'Gg..gggg',
                    '.Gggggeg',
                    '..ggwww.'],
            'up': ['.GG..g...',
                   'GGGG.ggg.',
                   'G.GG.gegg',
                   '..GG.ggg.',
                   '.GGggg...',
                   '.GGgggwg.',
                   '..GGggww.',
                   '...Gggggg'],
            'climb': ['.eg',
                      'ggg',
                      '.gg',
                      '.gg',
                      'GGg',
                      'GGG',
                      '.GG']}
GREYFUR = dict(g=('ms_greystone', 2.4), G=('ms_greystone', 6.4), e=('ms_hair', 0), w=('ms_cloth_white', 7.6))


def squirrel(T, art, p):
    """It digs in the leaves at the foot of the long root, runs up it before the dog comes and lets a leaf go; later it runs down again."""
    xs, ys = zip(*ROOTS[art][0])
    on_root = lambda y: int(round(np.interp(y, ys, xs)))                      # noqa: E731
    y = at_pose(CLIMB, p)
    if y >= 57:
        up = (p + 1) // 2 % 2
        T.sprite(SQUIRREL['dig'], 5, 57 - up, GREYFUR)
        T.put(box(13 + up, 56 - 2 * (up), 14 + up, 56 - 2 * (up)), 'ms_husk', 7.0)
    elif y == 38:
        T.sprite(SQUIRREL['up'], on_root(38), 38, GREYFUR)
    else:
        T.sprite(SQUIRREL['climb'][::-1 if p > 20 else 1], on_root(y) - 1, y, GREYFUR)
    if p in LEAF:
        x, y = LEAF[p]
        T.dot(x, y, 'ms_carngold', 5.6)
        T.dot(x + 1, y - p % 2, 'ms_carngold', 5.6)


CLIMB = {0: 57, 9: 52, 10: 45, 11: 38, 26: 45, 27: 52, 28: 57}
LEAF = {13: (13, 41), 14: (11, 45), 15: (12, 49), 16: (9, 52), 17: (9, 55), 20: (5, 53), 21: (3, 56)}
# ---- the tale, by pose
WX = {0: 32, 1: 34, 2: 36, 3: 38, 14: 36, 15: 34, 16: 32, 17: 30}
DX = {0: 46, 1: 48, 2: 50, 3: 52, 6: 48, 7: 44, 8: 40, 9: 36, 10: 33, 11: 30, 12: 27, 13: 24, 14: 21, 15: 18, 16: 16, 24: 18, 25: 21, 26: 24, 27: 28, 28: 32, 29: 37, 30: 41, 31: 44}


def scene(p, art):
    p %= BEATS
    T = still(art)
    wx, dx = at_pose(WX, p), at_pose(DX, p)
    walking = wx != at_pose(WX, (p - 1) % BEATS) or wx != at_pose(WX, (p + 1) % BEATS)
    trotting = dx != at_pose(DX, (p - 1) % BEATS)
    face = -1 if 11 <= p < 28 else 1
    looks = -1 if 5 <= p < 29 else 1
    dface = -1 if 5 <= p < 23 else 1
    sun = 18 + 7 * np.cos(2 * np.pi * (p + 1) / BEATS)
    shaft(T, sun, art)
    pat = p in (19, 21, 23)
    holds, swing = (5.2, 2.2), (2.4, 5.8) if p % 4 in (0, 1) else (-2.8, 5.4)
    if face > 0:
        near, far = holds, (swing if walking else (.4, 5.8))
    else:
        far = (5.4, 2.6) if 14 <= p < 16 else (4.4, 3.2)
        near = (.9, 5.4) if pat else (-.6, 6.2) if p < 18 or p > 25 else (2.2, 3.4)
    squirrel(T, art, p)
    W, D = Tones(), Tones()
    hand = walker(W, wx, face, looks, p % 4 if walking else 'stand', near, far)
    head = 'level' if p < 16 or p > 22 else 'down' if p < 18 else 'leaf' if p < 20 else ('shake', 'shook')[p % 2]
    dog(D, dx, dface, p % 4 if trotting else 'stand', head, TAILS[(p + (dface < 0)) % 2 if trotting else 0], hand)
    for B, x in ((W, wx), (D, dx)):                                           # whoever stands in the sun is lit by it, all over by the same step
        B.lift(B.step > 1, .9 * np.clip(1.5 - abs(x - sun) / 8, 0, 1))
        stack(T, B)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the sunken trace')


if __name__ == '__main__':
    skies = {'hazy sky': [(r, pk.shade('ms_softmorning', s)) for r, s in PLAN[False]['sky'] if r < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
