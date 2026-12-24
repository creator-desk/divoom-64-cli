"""cultural-center-dome: daylight through a dome of blue and gold glass in a marble hall in Chicago, a child with a patch of gold on one sleeve and a grown-up who only looks up; Illinois, on a 64x64 LED panel.

The picture. We stand on the marble floor and look up into a wide shallow dome: rings of fish-scale panes, pale gold at the crown, then straw, sky blue and deep blue, with one ring of gold panes near the rim. The rim is a ring of pale marble over a row of round arches. Behind the first arch a wide stair goes up, with two small visitors and their bags; there are lamps over the piers and an oak bench. The dome's colours lie on the floor.

The story, once a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). A child finds gold on one sleeve and claps a hand over it to catch it: now it is on the hand. A cloud comes over from the left, the glass goes dull under it, and the gold goes out. The child hops ahead of the shade to the next gold pane, and to the next. The woman in the long blush coat, who has done nothing but look up, steps backward to see more and turns blue from her silver hair to her shoes. The child points and laughs. She looks down at her coat, but by then the cloud has reached her and the coat is as it always was.

How the loop closes. One cloud crosses the whole dome once, from left to right, at one speed (`cloud`), and is out of sight at both ends of the loop; the panes on the floor do not move, they go out and come back under it. The sun returns at the left first, so the child walks back that way to the gold it knows, and she steps forward again, still looking up. The two visitors on the stair are alike: each ends the loop where the other began it.

The dome. `dome` casts 36 rays a pixel at half an ellipsoid over a rim 11.6 m across, so rim and rings are true ellipses for one eye. `scales` lays staggered scales with round lower ends, fewer to a ring toward the crown, so that no upright line runs through the rings. The crown stands near the top edge and off the middle. `mosaic` lays panes of the same kind on the floor.

The face. A longer lens takes in less of the dome; clock and date stand on its pale middle rings with the dark text pair, and the panes there differ by about one step. Nothing changes at x 10-54 above row 28: there the cloud dims only the outer rings, below the date and at the sides. The hall stands two rows lower.

Facts, from written sources (Wikipedia's page on the Chicago Cultural Center, a self-study guide to the building, WTTW, the city's note on the restoration): the building opened in 1897 as the city's public library; its south hall, in white Carrara marble, has a glass dome 38 feet (11.6 m) across, of about 30,000 pieces in 243 sections by the guide (Wikipedia: over 60,000); a restoration finished in 2008 gave it a translucent outer shell, so that daylight comes through again; a marble stair leads up.

Where it departs from them. This glass is a plain pattern made for the panel; the signs, ornament and lettering of the real dome, and the hall's green mosaics, are left out. A ring here has 10 to 28 panes, up to 1.3 m wide at the rim. The wall between the dome and the floor is shortened by some twenty rows, so that both are in view; the real shell spreads the light, and colours this clear on the floor would need bare sun. The woman is 23 rows high, 13 or 14 to the metre, with a head about twice as large as life; the child is 16 rows, 1.15 m.

New here for the series: the ramps il_ringglass, il_goldlight, il_dommarble, il_cloth_blush and il_silver; the helpers `scales`, `dome`, `hall`, `mosaic`, `cloud`, `on_floor`, `tinted`, `child`, `tall`, `climbers`, `tale`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cultural-center-dome'
FRAMES, SPEED = 48, 200
META = {"title": "The Glass Dome", "category": "creative",
        "description": "Daylight falls through a dome of blue and gold glass onto a marble hall in Chicago, and a child finds a patch of gold on one sleeve while someone tall only looks up. "
                       "#chicago #stainedglass #pixelart"}
# the series' dark text pair, for pale skies and pale glass
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- from the opener, lakefront_sea_smoke.py
    'il_domegold': pk.make_ramp(['#4A2A10', '#8C5614', '#C88A20', '#EAB844', '#F8DC88', '#FFF6D4']),
    'il_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'il_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'il_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'il_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'il_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'il_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'il_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'il_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'il_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'il_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'il_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'il_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'il_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'il_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'il_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    # ---- new here
    # one glass ramp from the rim to the middle: ink blue, cobalt, sky, pale aqua, straw, pale gold
    'il_ringglass': pk.make_ramp(['#142A66', '#2458A4', '#4F97CE', '#A6D2DE', '#F3EBC4', '#FFE293']),
    # white marble indoors: violet-grey shade, mushroom, ivory
    'il_dommarble': pk.make_ramp(['#3A3A5C', '#605F7E', '#918D9C', '#C2BAB4', '#E6DECE', '#FFF6E4']),
    # a long blush coat
    'il_cloth_blush': pk.make_ramp(['#5A2C50', '#90506C', '#C47C88', '#E8A8A4', '#F8CFC0', '#FFEEE0']),
    # sun through gold glass, where it lands
    'il_goldlight': pk.make_ramp(['#5C3A2C', '#98642C', '#D09434', '#F2BC4A', '#FFDC7C', '#FFF2BE']),
    # silver hair
    'il_silver': pk.make_ramp(['#4A5068', '#747C92', '#A2AAB8', '#C8CED4', '#E6E8E6', '#FBFAF4']),
})
FINE = ('il_ringglass', 'il_dommarble')                      # quarter steps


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


# ---- the dome in metres, seen by a level camera on the floor: f pixels for a metre at one metre; hz the row of our eye; x0 the column straight ahead; high the rim above our eye; far to its middle; rise from rim to crown
ROUND = 5.8                                                # the rim's radius: 11.6 m across
# low: rows the hall stands lower
# glass: the tone of the glass from the rim (0) to the crown (1); own: how far one pane may differ from its neighbours, at the same places
PLAN = {True: dict(f=66.0, hz=57.0, x0=43, high=6.4, far=11.3, rise=2.6, low=0,
                   glass=[(0.0, 1.5), (0.12, 1.9), (0.27, 3.2), (0.42, 4.0), (0.55, 4.7), (0.68, 5.7), (0.8, 7.3), (0.9, 9.1), (1.0, 9.8)], own=[(0.0, 2.2), (0.5, 2.1), (0.8, 1.3), (1.0, 0.6)]),
        False: dict(f=85.0, hz=65.5, x0=40, high=6.4, far=11.3, rise=2.0, low=2,
                    glass=[(0.0, 1.4), (0.12, 2.0), (0.2, 3.4), (0.3, 4.8), (0.5, 5.2), (0.68, 5.6), (0.8, 6.3), (0.9, 8.3), (1.0, 9.6)], own=[(0.0, 2.2), (0.2, 1.7), (0.33, 0.9), (1.0, 0.7)])}
RINGS = 9                                                  # rings of scales from rim to crown
ROUNDS = np.array([28] * 4 + [20] * 2 + [14] * 2 + [10] * 4)   # scales in each ring, fewer toward the crown, where the way round is shorter
FLOOR, SPRING, ARCH = 47, 41, 6                            # rows: the foot of the far wall, where its arches begin; their radius
SUB = 6                                                    # rays a pixel, each way
GLASS, BAND, WALL, GOLD = range(4)
_DOME = {}


def scales(v, w):
    """Fish scales with round lower ends: ring v (whole numbers at the foot of each) and w, 0 to 1 round the ring. Returns the ring and place of the scale and how near the point is to its lower edge, and to its middle (1: the edge of a rounded pane set in it)."""
    k = np.clip(np.floor(v), 0, RINGS).astype(int)
    place = lambda k: w * ROUNDS[k] + 0.5 * (k % 2)  # noqa: E731
    a = place(k)
    b, c = v - k, a - np.floor(a) - 0.5
    low = np.where(k > 5, 1.1, 2.0) * c * c                                      # its round end; what lies below belongs to the ring under it
    under = (b < low) & (k > 0)
    k2 = np.where(under, k - 1, k)
    return k2, np.floor(np.where(under, place(k2), a)) % ROUNDS[k2], np.where(under, 1.0, b - low), np.hypot(c / 0.44, (b - 0.62) / 0.5)


def dome(art):
    """Cast SUB x SUB rays a pixel up into the dome: what each pixel shows (glass, the marble ring under it, or neither), its tone, and its height in the dome (0 rim to 1 crown)."""
    if art in _DOME:
        return _DOME[art]
    P = PLAN[art]
    o = (np.arange(N * SUB) + 0.5) / SUB
    px, py = np.meshgrid(o, o)
    dx, dy = (px - P['x0']) / P['f'], (P['hz'] - py) / P['f']
    kind, step, up = np.full(px.shape, WALL), np.zeros(px.shape), np.zeros(px.shape)
    # the bowl: half an ellipsoid over the rim; the far side of it is what we see
    a = (dx * dx + 1) / ROUND ** 2 + (dy / P['rise']) ** 2
    b = P['far'] / ROUND ** 2 + dy * P['high'] / P['rise'] ** 2
    c = (P['far'] / ROUND) ** 2 + (P['high'] / P['rise']) ** 2 - 1
    D = b * b - a * c
    t = (b + np.sqrt(np.maximum(D, 0))) / a
    y = dy * t - P['high']
    X, Z = dx * t, t - P['far']
    on = (D > 0) & (y > 0)
    rho = np.hypot(X, Z) / ROUND
    u = np.arctan2(y / P['rise'], rho) / (np.pi / 2)
    ang = np.arctan2(X, Z) / (2 * np.pi)
    k, place, edge, core = scales(u * RINGS, ang + 1.0)
    own = _hash(k, place, 5) - 0.5
    mid = (k + 0.5) / RINGS
    look = lambda name: np.interp(mid, *zip(*P[name]))  # noqa: E731
    s = look('glass') + look('own') * (own - 0.85 * (edge < 0.22))
    for ring in (3.95, 6.6):                                # two hoops of the frame, hardly darker than the glass
        s = s - (0.9 if art else 0.4) * (abs(u * RINGS - ring) < 0.12)
    gold = (k == 1) & (place % 2 == 0) & (core < 1)          # a ring of gold panes among the blue ones
    s = np.where(gold, 6.6 + 1.4 * own + 0.8 * (core < 0.5), s)
    s = np.where((u * RINGS > RINGS - 0.7), 9.5, s)       # the round pane at the crown
    kind[on], step[on], up[on] = np.where(gold, GOLD, GLASS)[on], s[on], np.clip(u, 0, 1)[on]
    # the marble ring it stands on: the inside of a short cylinder
    a = dx * dx + 1
    D = P['far'] ** 2 - a * (P['far'] ** 2 - ROUND ** 2)
    t = (P['far'] + np.sqrt(np.maximum(D, 0))) / a
    y = dy * t - P['high']
    on = (D > 0) & (y <= 0) & (y > -0.75)
    kind[on] = BAND
    step[on] = np.select([y > -0.2, y > -0.45], [7.4, 5.4], 3.4)[on]
    cut = lambda v: v.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, -1)  # noqa: E731
    K, S, U = cut(kind), cut(step), cut(up)
    win = np.stack([(K == i).sum(2) for i in range(4)], 2).argmax(2)
    same = K == win[..., None]
    _DOME[art] = win, (S * same).sum(2) / same.sum(2), (U * same).sum(2) / same.sum(2)
    return _DOME[art]


MIDDLES = (6, 23, 40, 57)                                  # the columns of the arches in the far wall


def hall(T, art):
    """The far wall with its round arches, the stair behind one of them, and the floor."""
    win, step, up = dome(art)
    q = PLAN[art]['low']
    spring, floor = SPRING + q, FLOOR + q
    T.put(win == WALL, 'il_dommarble', whole(3.4 - 0.025 * (YY - 24) + 0.5 * (vn(XX / 5.0 + 0.16 * YY, YY / 3.0, 1.0, 9) - 0.5), 4))
    for i, x in enumerate(MIDDLES):
        d = np.hypot(XX - x, YY - spring)
        hole = np.where(YY <= spring, d <= ARCH + 0.2, abs(XX - x) <= ARCH) & (YY < floor)
        rim = np.where(YY <= spring, d <= ARCH + 1.3, abs(XX - x) <= ARCH + 1) & (YY < floor) & ~hole
        T.put(rim & (win == WALL), 'il_dommarble', 6.0)
        T.put(hole, 'il_dommarble', whole(1.4 + 0.10 * (YY - q - 36), 2))
        if i == 0:                                         # a wide stair going up, narrower with every step, light from above on it
            for k in range(5):
                T.put(hole & (YY == floor - 1 - 2 * k), 'il_dommarble', 3.6 - 0.2 * k)
                T.put(hole & (YY == floor - 2 - 2 * k) & (abs(XX - x) <= 6 - 0.8 * k), 'il_dommarble', 5.4 - 0.25 * k)
        if i == 1:                                         # an oak bench
            T.put(box(x - 4, floor - 3, x + 4, floor - 3), 'il_timber', 6.4)
            T.put(box(x - 4, floor - 2, x + 4, floor - 2), 'il_timber', 4.4)
            for z in (-3, 3):
                T.put(box(x + z, floor - 1, x + z, floor - 1), 'il_timber', 3.4)
    for x in (14, 31, 48):                                 # a lamp over each pier: a globe of white glass on a small bracket
        T.put(box(x, spring - 6, x + 1, spring - 5), 'il_lamp', 7.6)
        T.put(box(x, spring - 4, x + 1, spring - 4), 'il_timber', 4.4)
    d = YY - floor
    T.put(d >= 0, 'il_dommarble', whole(np.interp(d, [0, 3, 16], [3.6, 3.1, 2.5]) + 0.5 * (vn(XX / 7.0, YY / 1.6, 1.0, 3) - 0.5), 4))
    T.put(d == 0, 'il_dommarble', 3.0)


def mosaic(art):
    """The dome's panes as the sun lays them on the floor: rows of scales, wider and deeper toward us, some of them clear. Returns the ramp's step (0: none), whether it is gold, and how strong it is."""
    floor = FLOOR + PLAN[art]['low']
    tone, gold, much = np.zeros((N, N)), np.zeros((N, N), bool), np.zeros((N, N))
    y, wide, i = floor + 2, 7.0, 0
    for deep in (2, 2, 3, 3, 4, 4):
        w = (XX + 0.5) / wide + 0.5 * (i % 2) + 0.21 * i
        n, c = np.floor(w), abs(w - np.floor(w) - 0.5)
        r = YY - y
        on = (r >= 0) & (r < deep) & (c < 0.47 - 0.17 * (r == deep - 1) - 0.09 * (r == 0))
        mid = (n + 0.5 - 0.5 * (i % 2) - 0.21 * i) * wide
        a, b = _hash(n, i, 23), _hash(n, i, 29)
        blue = mid > 46
        g = ~blue & (a < 0.42) | (blue & (a < 0.07))
        clear = np.where(blue, b < 0.10, b < 0.38) & ~g
        t = np.where(blue, 1.8 + 2.6 * b, 3.4 + 2.0 * b)
        tone[on], gold[on], much[on] = np.where(g, 5.3 + 1.5 * b, t)[on], g[on], np.where(clear, 0, 0.74)[on]
        y, wide, i = y + deep, wide + 0.9, i + 1
    return tone, gold, much
# ---- the visitors, drawn looking right. h H hair; s l S skin, lit and shaded; n the one pixel of nose; e eye; d a lowered lid; m M mouth
HEAD = {
    'side': ['..hhhh..',
             '.hhhhhh.',
             '.hhslll.',
             '.Hhsses.',
             '.HSssssn',
             '..Ssssm.',
             '..Sssss.'],
    'up': ['..hhh...',
           '.hhhlll.',
           '.hhsses.',
           '.HhSsssn',
           '.HSssss.',
           '..Ssssm.',
           '...ssss.'],
    'down': ['..hhhh..',
             '.hhhhhh.',
             '.hhhhll.',
             '.Hhssss.',
             '.HSssds.',
             '..Ssssn.',
             '..Sssm..'],
    'front': ['..hhhhh..',
              '.hhhhhhh.',
              '.hslllsh.',
              '.sesnses.',
              '.sssssss.',
              '.sssmsss.',
              '..sssss..'],
    'laugh': ['..hhhhh..',                                 # thrown back, so a row higher
              '.hhhhhhh.',
              '.hslllsh.',
              '.sdsnsds.',
              '.sssssss.',
              '.sMsssMs.',
              '.ssmmmss.',
              '..sssss..'],
}
CHILD = {'stand': ['..wwwww..', '.wwwwwwW.', '.wwwwwwW.', '.wwwwwwW.', '..rrrrR..', '..rrrrR..', '..rr.RR..', '..rr.RR..', '..kkkkkk.'],
         'hop': ['..wwwww..', '.wwwwwwW.', '.wwwwwwW.', '.wwwwwwW.', '..rrrrR..', '.rrrrRRR.', '.rr...RR.', '.kk...kk.', '.........'],
         'step': ['..wwwww..', '.wwwwwwW.', '.wwwwwwW.', '.wwwwwwW.', '..rrrrR..', '..rrrRR..', '..rr.RRR.', '.rr...RR.', '.kk...kkk']}
COAT = ['..ccccc..', '.cccccccC', '.cccccccC', '.cccccccC', '.cccccccC', '.cccccccC', '.cccccccC', '.cccccccC', '.cccccccC', '.cccccccC', 'ccccccccC', 'ccccccccC']
TALL = {'stand': COAT + ['..tt.TT..', '..tt.TT..', '..tt.TT..', '..kkkkkk.'],
        'back': COAT + ['..tt.TT..', '.tt...TT.', '.tt...TT.', '.kkk..kk.']}
SK = {'child': 4.4, 'tall': 5.2}


def skin(v):
    return dict(s=('il_skin', v), l=('il_skin', v + 0.8), S=('il_skin', v - 0.8), n=('il_skin', v + 1.1), m=('il_skin', v - 1.5), M=('il_skin', v - 0.8), d=('il_skin', v - 2.8), e=('il_hair', 0.0))


INK = {'child': dict(skin(SK['child']), h=('il_hair', 1.4), H=('il_hair', 1.0), w=('il_cloth_white', 7.4), W=('il_cloth_white', 5.4), r=('il_cloth_green', 5.2), R=('il_cloth_green', 4.0), k=('il_cloth_rust', 4.2)),
       'tall': dict(skin(SK['tall']), h=('il_silver', 7.6), H=('il_silver', 5.4), c=('il_cloth_blush', 6.2), C=('il_cloth_blush', 4.6), t=('il_cloth_plum', 3.4), T=('il_cloth_plum', 2.4), k=('il_shutter_black', 1.6))}


def child(T, x, foot, head, legs, arm, left=False):
    """The child, 16 rows high; x: the column of its middle, foot: the row of its shoes. Returns where the gold may lie: its middle column and row."""
    s = -1 if left else 1
    on = lambda q, r, name, v: T.dot(x + s * q, r, name, v)  # noqa: E731
    top = foot - 15
    T.sprite(CHILD[legs], x - 4, foot, INK['child'], flip=left)
    rows = HEAD[head]
    T.sprite(rows, x - (4 if len(rows[0]) == 9 else 3 + (left and 1)), top + 6, INK['child'], flip=left)
    r = top + 8                                            # the row of the sleeve
    hand = SK['child'] + 0.8
    if arm in ('out', 'catch', 'turn'):
        for q in range(2, 8):
            on(q, r, 'il_cloth_white', 8.2)
            on(q, r + 1, 'il_cloth_white', 5.8)
        for q in (8, 9):
            on(q, r, 'il_skin', hand)
            on(q, r + 1, 'il_skin', hand - 1.0)
        if arm == 'catch':                                 # the other hand claps down on it
            for q in (4, 5, 6):
                on(q, r - 1, 'il_skin', hand)
                on(q, r, 'il_skin', hand - 0.6)
    elif arm == 'point':
        for k, q in enumerate(range(2, 8)):
            on(q, r + 1 - (k + 1) // 2, 'il_cloth_white', 8.2)
            on(q, r + 2 - (k + 1) // 2, 'il_cloth_white', 5.8)
        on(8, r - 2, 'il_skin', hand)
        on(9, r - 2, 'il_skin', hand)
        on(8, r - 1, 'il_skin', hand - 1.0)
    elif arm == 'wide':
        for q in (4, 5, 6):
            for z in (-1, 1):
                T.dot(x + z * q, r + 1 - (q > 4), 'il_cloth_white', 7.4)
                T.dot(x + z * q, r + 2 - (q > 4), 'il_cloth_white', 5.4)
        for z in (-1, 1):
            T.dot(x + z * 7, r - 1, 'il_skin', hand)
            T.dot(x + z * 7, r, 'il_skin', hand - 0.8)
    elif arm == 'belly':
        for q in (-3, 3):
            T.dot(x + q, r + 1, 'il_cloth_white', 5.0)
        for q in (-1, 1):
            T.dot(x + q, r + 2, 'il_skin', hand)
            T.dot(x + 2 * q, r + 2, 'il_skin', hand - 0.6)
    else:                                                  # down: the near arm bent, a hand on the belly
        on(0, r, 'il_cloth_white', 5.6)
        on(0, r + 1, 'il_cloth_white', 5.6)
        on(1, r + 1, 'il_cloth_white', 5.6)
        on(2, r + 2, 'il_skin', hand)
        on(3, r + 2, 'il_skin', hand - 0.6)
    return x + s * 5, r


def tall(T, x, foot, head, legs):
    """The grown-up in the long blush coat, 23 rows high, looking left, hands clasped behind the back, a bag at the hip."""
    T.sprite(TALL[legs], x - 4, foot, INK['tall'], flip=True)
    T.sprite(HEAD[head], x - 4, foot - 16, INK['tall'], flip=True)
    top = foot - 15
    up = head == 'up'
    for q, r, v in ((3, 0, 5.0), (4, 0, 7.8), (3, 1, 4.6), (4, 1, 7.0), (3, 2, 4.2), (4, 2, 5.6)):     # her hair in a round knot at the back
        T.dot(x + q, top - 6 + r + up, 'il_silver', v)
    for k in range(7):                                     # the sleeve goes back to the hands
        for q in (0, 1):
            T.dot(x + min(k // 2, 2) + q, top + 2 + k, 'il_cloth_blush', 4.8 - 0.8 * q)
    for q in (3, 4):
        for k in (8, 9):
            T.dot(x + q, top + k, 'il_skin', SK['tall'] + 0.6 - 0.7 * (k - 8))
    for k in range(4):                                     # the bag
        for q in range(3):
            T.dot(x - 3 + q, top + 8 + k, 'il_cloth_teal', 4.4 - 0.8 * (q == 2) + 1.0 * (k == 0))
    for k in range(1, 8):                                  # its strap
        T.dot(x - 2, top + k, 'il_cloth_teal', 3.4)


def far(T, x, foot, name, v):
    """Somebody small on the stair, with a bag."""
    T.dot(x, foot - 4, 'il_hair', 2.0)
    T.dot(x + 1, foot - 4, 'il_skin', 5.0)
    for r in (3, 2):
        T.dot(x, foot - r, name, v)
        T.dot(x + 1, foot - r, name, v - 0.8)
    T.dot(x + 2, foot - 2, 'il_cloth_yellow', 5.0)
    T.dot(x, foot - 1, 'il_denim', 2.4)
    T.dot(x + 1, foot - 1, 'il_denim', 2.4)


def climbers(T, art, p):
    """Two alike on the stair: one goes up at the left while the other comes down at the right, so that each ends the loop where the other began it."""
    for k in (0, 1):
        a = np.pi * (p + 9 + 32 * k) / 32.0
        up = int(round(2.0 - 2.0 * np.cos(a)))             # which step: 0 to 4 and back
        x = MIDDLES[0] - 0.5 - 3.2 * np.sin(a)
        far(T, int(round(x)), FLOOR + PLAN[art]['low'] - 1 - 2 * up, 'il_cloth_rust', 5.4)
# ---- one cloud: its front edge enters at the left at pose CLOUD[0] and goes CLOUD[1] columns a pose; CLOUD[2]: columns from its front to its end; it dims the glass over us and puts out the colours on the floor under it
CLOUD = (5.0, 4.0, 34.0)


def cloud(x, p, ragged=0.0):
    """How much of the sun is gone at column x: 0 to 1, with soft edges."""
    front = (p - CLOUD[0]) * CLOUD[1] + ragged
    return ease((front - x) / 11.0 + 0.5) * (1 - ease((front - CLOUD[2] - x) / 11.0 + 0.5))


BLUE = 49.5                                                # from this column on whoever stands on the marble is in the blue


def on_floor(im, art, p):
    tone, gold, much = mosaic(art)
    new = np.where(gold[..., None], colours('il_goldlight', tone), colours('il_ringglass', tone))
    im += (new - im) * (much * (1 - cloud(XX, p)))[..., None]


def tinted(im, on, tone, much):
    """Coloured light on people and things under the mask `on`: their own light and shade, in the colour of the glass."""
    y = im @ np.array([0.299, 0.587, 0.114])
    glass = colours('il_goldlight' if tone > 8 else 'il_ringglass', np.full((N, N), tone - 3.4 * (tone > 8)))
    new = glass * np.minimum(0.34 + 0.86 * y / 200.0, 1.06)[..., None]
    k = (np.broadcast_to(much, (N, N)) * on)[..., None]
    im += (np.clip(new, 0, 255) - im) * k


def tale(p):
    """Pose by pose: the child (column, rows off the floor, head, legs, arm, looks left) and where the gold lies on it, and the grown-up (column, head, legs)."""
    c = dict(x=17, up=0, head='down', legs='stand', arm='out', left=False)
    g = dict(x=43, head='up', legs='stand')
    if p in (3, 4):
        c.update(arm='catch')
    if p in (6, 7):
        c.update(head='side', arm='turn')
    if p in (8, 9):
        c.update(x=20 if p == 8 else 24, up=2 if p == 8 else 0, head='side', legs='hop' if p == 8 else 'stand', arm='wide' if p == 8 else 'down')
    if p == 10:
        c.update(x=24, head='down', arm='down')
    if p == 11:
        c.update(x=27, up=2, head='side', legs='hop', arm='wide')
    if p in (12, 13):
        c.update(x=30, head='down' if p == 12 else 'side', arm='down')
    if 14 <= p <= 18:
        c.update(x=30, head='laugh', arm='point' if p < 16 else 'belly', up=int(p in (15, 17)))
    if 19 <= p <= 22:
        c.update(x=30, head='side', arm='point' if p < 21 else 'down')
    if p >= 23:
        i = p - 23
        x = [28, 25, 22, 19, 17, 17, 17, 17, 17][i]
        c.update(x=x, head='side', arm='down', left=i < 5, legs='step' if i in (0, 2) else 'stand', up=0)
        if i >= 5:
            c.update(head='side' if i == 5 else 'down', arm='down' if i == 5 else 'out')
    if 9 <= p <= 13:
        g.update(x=[45, 48, 50, 53, 55][p - 9], legs='back' if p % 2 else 'stand')
    if 14 <= p <= 24:
        g.update(x=55)
    if 19 <= p <= 22:
        g.update(head='down' if p > 19 else 'side')
    if p >= 25:
        g.update(x=[53, 50, 48, 46, 43, 43, 43][p - 25], legs='back' if p in (25, 27) else 'stand')
    return c, g


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        hall(T, art)
        win, step, up = dome(art)
        T.put(win == BAND, 'il_dommarble', step)
        T.put(win == GLASS, 'il_ringglass', step)
        T.put(win == GOLD, 'il_goldlight', step)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    T = still(art).copy()
    climbers(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    # the cloud behind the glass, and over the marble that the glass lights
    win = dome(art)[0]
    # on a face none of it lies behind the clock: it dims the outer rings only, higher at the sides
    seen = 1.0 if art else np.clip((YY - 27.0 + 20.0 * np.clip(np.maximum(9.0 - XX, XX - 54.0) / 9.0, 0, 1) ** 1.6) / 5.0, 0, 1)
    ragged = 9.0 * (vn(YY / 6.0, 0 * YY, 1.0, 61) - 0.5) + 0.35 * (YY - 16)
    dark = cloud(XX, p, ragged) * ((win == GLASS) | (win == GOLD)) * seen
    im += (im * 0.52 + np.array([22.0, 32.0, 52.0]) - im) * dark[..., None]
    im *= 1 - (0.10 * cloud(XX, p) * (YY > 33))[..., None]
    on_floor(im, art, p)
    c, g = tale(p)
    foot = 61 + (not art)
    for x, w in ((c['x'], 5 - c['up']), (g['x'], 5)):                    # what they shade on the floor
        k = np.clip(1.3 - np.hypot((XX - x) / w, (YY - foot - 0.4 + (x == g['x'])) / 1.2), 0, 1) * 0.45
        im *= 1 - k[..., None]
    A = Tones()
    tall(A, g['x'], foot - 1, g['head'], g['legs'])
    A.lay(im)
    lit = 1 - cloud(XX, p)
    edge = BLUE + 1.5 * np.sin(YY / 2.7)
    tinted(im, A.name >= 0, 3.6, 0.72 * lit * np.clip(XX - edge + 0.5, 0, 1))
    C = Tones()
    gx, gy = child(C, c['x'], foot - c['up'], c['head'], c['legs'], c['arm'], c['left'])
    C.lay(im)
    me = C.name >= 0
    if c['arm'] in ('out', 'catch', 'turn'):
        spot = np.hypot((XX - gx) / 2.0, (YY - gy + 0.4 * (c['arm'] == 'catch')) / 1.7) <= 1
        tinted(im, me & spot, 9.8, 0.9 * lit)
    elif c['arm'] in ('down', 'belly', 'wide', 'point') and 23 <= c['x'] <= 31:
        spot = np.hypot((XX - c['x'] - 1) / 2.6, (YY - (foot - c['up'] - 6)) / 1.7) <= 1
        tinted(im, me & spot, 9.8, 0.85 * lit)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'glass dome')


if __name__ == '__main__':
    skies = {'glass': [(4, pk.shade('il_ringglass', 8.0)), (25, pk.shade('il_ringglass', 4.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
