"""wadden-walk: three walkers at a channel on the bare floor of the Wadden Sea, and a child who cannot leave the soft mud alone; the Netherlands, for 28 April 2028, on a 64x64 LED panel.

The picture. Low tide under a huge silver sky with soft clouds. The same clouds lie upside down in the wet sand, in the same columns, duller and drawn out toward us, so that people stand on a mirror of the sky; a few sand ripples only in front and along the water. One channel of smooth water comes in from the right and runs out on the flat. The guide stands knee-deep in it and sounds it with a pole, held upright, its wet end down. A grown-up in a yellow jacket waits at the edge, a child in a red one comes last. Two more of the line are far ahead with wide gaps, and on the horizon lies a low green island with a line of pale dunes.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The child looks at the soft patch in front of its boots, looks at the grown-up's back, and jumps. The boots sink in and stay. The child pulls, and one foot comes out in a pink sock. It hops about on the other leg with its arms out. The grown-up turns, laughs, walks back and holds out an arm. The foot goes back into the boot, both pull, and the boots come out. The guide beckons: it is shallow, come on. The grown-up goes ahead again. The child looks at that back, and at the mud. The two far ahead walk on step by step, turn when the child is stuck, come back a little to look, and go on.

How the loop closes. In view, by what people do. The boot that is left behind is stepped into again, the grown-up and the two far ahead walk back the way they came, and the child ends where it began, on the same spot, for the same reason. The camera stands still. In the art version every cloud drifts to the place of the next and takes its shape, and its reflection goes with it. Frame 0 shows the child on one leg.

The face. The same picture six rows lower. The clock and the date stand on open silver sky with the dark text pair, and nothing changes at columns 10-54 above row 28: there the clouds stand still.

Facts, each from a page or paper that was read. The Wadloopverordening permits of the provinces, Provinciaal blad 2019 no. 8334: guides must carry a sounding pole, a line, a compass and a whistle. BNNVARA's 3 op Reis on crossing to the islands: no long trousers, laces drawn tight or the mud keeps the shoe, several channels, some up to the waist. A travel magazine's account of a crossing to Ameland, read on Yahoo Life: raincoats and shorts, five guides for 54 people, depths tested with the pole, mud from ankle to nearly knee. NOS: more silt means deeper sinking and a greater chance of getting stuck. Wikipedia on mudflat hiking: in the Netherlands only with a licence or a licensed guide. Wikipedia on Schiermonnikoog: about 16 km long and 4 km wide. The Key Biodiversity Areas factsheet on its dunes: 0 to 15 m high. The US Department of Defense's anthropometric guidelines: stature 1.75 and 1.62 m, top of the shin 0.45 and 0.42 m, for men and women at the median.

Sizes. The eye is 1.94 m above the sand, so every head and the pole stay under the horizon. The child, at 16 px to the metre: 21 px, 1.3 m. The grown-up, at 13.9: 25 px, 1.8 m with the hair. The guide, at 12.4: 18 px above the water and 5 px, 0.42 m, below it, which is knee height; 1.87 m with the cap. The pole: 19 px above the water and 5 below, 1.95 m. The two far ones, at 4.4 and 3.4: 7 px and 6 px, 1.6 and 1.8 m. The channel is 2.9 m wide where the guide stands.

Where it departs from them. No page with the length of a guide's pole was found; it is drawn at a little over head height. A real channel is often hip-deep; this one is not. The heads are about twice life, or no face could be read. The island is some thirty times too high for its distance, or it would be a tenth of a pixel. People walk farther apart than this, in larger groups. A child's boots would be laced shoes on a long crossing; on a short walk near the edge children do wear boots.

Set here for the series: the dark pair on nl_wadsilver; `floor` (a wet flat that mirrors a painted sky), `cloud` (works on the sky's steps, so that one field serves sky and sand), `mirror` (people in the wet floor, mixed into its own colour), `drops`, `mud`, a guide in water to the knee, walking legs with shorts.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wadden-walk'
FRAMES, SPEED = 48, 200
META = {"title": "Walking to the Island", "category": "nature",
        "description": "Low tide on the Wadden Sea: a few walkers in bright jackets cross the bare sea floor to a low green island, with the whole sky under their feet. The guide sounds a knee-deep channel. A child jumps in the softest mud there is, comes out in one sock, is pulled free, and waits until nobody is looking. "
                       "#waddensea #lowtide #pixelart"}
# the series' text pair for this light
TEXT = ('#0A1844', '#4A0C28')

# the ramps this picture uses
pk.register_ramps({
    'nl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'nl_nightblue': pk.make_ramp(['#0A1028', '#162650', '#28467E', '#4C76AE', '#96B4D2', '#E6EEF0']),
    'nl_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'nl_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'nl_tulipred': pk.make_ramp(['#42081E', '#8E1228', '#D8242C', '#F85A44', '#FFA48C', '#FFE2D4']),
    'nl_tulipyellow': pk.make_ramp(['#4A3A12', '#947214', '#E0B41A', '#FFDC38', '#FFEE92', '#FFFBE0']),
    'nl_tulippink': pk.make_ramp(['#34104A', '#7A2470', '#C44494', '#F07EB4', '#FCB8D2', '#FFECEE']),
    'nl_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'nl_wetsand': pk.make_ramp(['#2C2C40', '#54525E', '#827C7C', '#B0A89C', '#D8D2C0', '#F8F4E4']),
    'nl_punshade': pk.make_ramp(['#0A2226', '#18443A', '#3A6E46', '#74A05C', '#BCD086', '#F4F6CC']),
    'nl_slatewater': pk.make_ramp(['#101C36', '#24405E', '#466C88', '#7C9CAE', '#BCCED2', '#F2F6EE']),
    'nl_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'nl_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('nl_wadsilver',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(k for k in table if k <= p)]


def stack(T, B, dx=0, dy=0, only=None):
    """Lay the painted pixels of B over T, moved by whole pixels, keeping ramp and step; only: a mask outside which nothing is laid."""
    on = B.step >= 0
    step = np.roll(B.step, (dy, dx), (0, 1))
    for i, n in enumerate(B.names):
        k = shifted(on & (B.name == i), dx, dy)
        if only is not None:
            k &= only
        if k.any():
            T.put(k, n, np.where(k, step, 0))


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- the lie of the land. hy: the horizon's row; all people stand on one level floor seen from EYE metres up
F, EYE = 60.0, 1.94
PLAN = {True: dict(hy=24, sky=[(0, 1.1), (10, 1.6), (18, 2.8), (24, 3.9)]), False: dict(hy=30, sky=[(0, 2.8), (12, 3.1), (24, 4.0), (30, 5.0)])}
FACE = 30                                                                     # people are written in the rows of the face and move up with the horizon


# ---- the sky: silver, with broad soft clouds
CLOUDS = [[(-38, 9, 9, 4), (-29, 6, 9, 5), (-20, 10, 8, 3), (-46, 11, 7, 2.4)],
          [(-3, 9, 9, 4), (6, 5, 9, 6), (15, 9, 9, 4), (-10, 11, 7, 2.4)],
          [(44, 8, 8, 4), (52, 5, 9, 5), (61, 9, 8, 4), (36, 11, 6, 2.2)],
          [(84, 9, 9, 4), (93, 6, 9, 5), (102, 10, 8, 3), (76, 11, 7, 2.4)]]
LOW = [[(-30, 19, 10, 2.2), (-22, 18, 8, 2.6)], [(16, 19, 11, 2.2), (25, 18, 8, 2.4)], [(56, 19, 11, 2), (64, 17.6, 8, 2.6)], [(92, 19, 10, 2.2), (100, 18, 8, 2.6)]]


def cloud(S, puffs, base, up):
    """Raise the sky's step where a cloud is: a soft rim in two thin tones, the top lit, the foot dull."""
    best = np.full((N, N), 9.0)
    lit = np.zeros((N, N))
    for x, y, a, b in puffs:
        d = np.hypot((XX + .5 - x) / a, (YY + .5 - y) / b)
        near = d < best
        best = np.where(near, d, best)
        lit = np.where(near, (y - YY - .5) / b, lit)
    foot = np.clip((base - YY) / 3, 0, 1)
    on = (best < 1) & (YY < base)
    full = np.clip(up + 1.0 * lit, 5.0, 8.0)
    S[on] = np.maximum(S, S + (full - S) * whole(np.clip((1 - best) * 2.6 + .25, 0, 1), 4) * (.45 + .55 * foot))[on]


def sky_of(art, p):
    """The step of the whole sky at every pixel; what lies under the horizon is not used."""
    P = PLAN[art]
    S = sky_steps(P['sky'], YY).copy()
    if art:                                                                   # in one loop every cloud drifts to the place of the next and takes its shape
        f = p / BEATS
        for row, base, up in ((LOW, 21, 6.6), (CLOUDS, 13, 7.4)):
            for A, B in zip(row, row[1:]):
                cloud(S, [tuple(u + (v - u) * f for u, v in zip(a, b)) for a, b in zip(A, B)], base, up)
    else:                                                                     # beside the text they stand still
        cloud(S, [(63, 9, 8, 6), (68, 5, 9, 6), (58, 12, 5, 3)], 15, 7.2)
        cloud(S, [(-2, 14, 9, 5), (3, 17, 7, 3)], 19, 7.0)
        cloud(S, [(8, 27, 16, 2.4), (22, 26.5, 10, 2)], 29, 7.0)
        cloud(S, [(58, 26, 12, 2.6)], 29, 7.0)
    return S


def island(T, art):
    """A low green island with a line of pale dunes; it thins out to a sandy point at the left."""
    hy = PLAN[art]['hy']
    x = XX[0]
    h = np.where(x > 23, 1, 0) + (x > 29) + (x > 36) * 1 + ((x > 40) & (x < 47)) + ((x > 54) & (x < 62))
    on = (YY >= hy - h) & (YY < hy)
    T.put(on, 'nl_punshade', 4.4)
    T.put(on & (YY == hy - h) & (h > 2), 'nl_driftsand', 5.4)
    T.put(on & (YY == hy - 2) & (h > 2) & (vn(XX, 0 * XX, 3.0, 9) > .5), 'nl_punshade', 5.0)
    T.put(on & (YY == hy - 1) & ((x < 31) | ((x > 47) & (x < 53))), 'nl_driftsand', 4.8)


# ---- the sea floor
def bank(z):
    """How far right (metres) the near bank of the channel lies at a depth of z metres; it winds a little."""
    return .75 - .42 * (z - 4.2) + .45 * np.sin(.95 * z - 4.0)


WIDE = 2.9                                                                    # metres across


def floor(T, art, p, S):
    """The wet flat as a mirror: the sky's own clouds upside down in the same columns, duller; a few sand ripples in front; one channel of smooth water. Returns the channel."""
    hy = PLAN[art]['hy']
    d = YY - hy
    below = d >= 0
    z = F * EYE / (d + .5).clip(.5)
    u = (XX + .5 - 32) * z / F
    fy = YY + (FACE - hy)                                                     # the texture belongs to the ground: the same on both versions
    src = np.clip(hy - 1 - np.round(d * (.62 if art else .84)), 0, 63).astype(int)                 # drawn out toward us, as wet sand does
    shake = np.round((.5 + .07 * np.clip(d, 0, 40)) * 2 * (vn(0 * XX + 3, fy, 1.6, 51) - .5))
    seen = S[src, np.clip(XX + shake, 0, 63).astype(int)]
    sheet = .5 * (vn(XX / 16, fy * .7, 1.0, 33) > .56)                        # long level sheets of wet shine
    T.put(below, 'nl_wadsilver', whole(np.clip(.64 * seen - .6 + sheet, .8, 5.4), 4))
    left = u - bank(z)
    wide = WIDE * np.clip((7.7 - z) / 2.0, 0, 1)
    on = below & (left > 0) & (left < wide) & (wide > 1.4)  # a creek of the flat: it runs out to nothing farther up
    T.put(on, 'nl_slatewater', whole(np.clip(.5 * seen + 1.6, 2.4, 5.0), 2))
    edge = shifted(on, 0, 1) & ~on | (shifted(on, -1, 0) & ~on)
    beside = on.copy()
    for k in range(1, 6):
        beside |= shifted(on, -k, 0)
    n = vn(XX / 6.0, fy, 1.0, 14)
    dash = below & ~on & (((fy > 57) & (fy % 2 == 0) & (n > .68)) | (beside & (XX > 34) & (fy > 49) & (fy % 3 == 0) & (n > .5)))
    core = dash & shifted(dash, 1, 0) & shifted(dash, -1, 0)
    dash = core | shifted(core, 1, 0) | shifted(core, -1, 0)
    T.put(dash | (edge & below & (fy > 48)), 'nl_wetsand', 2.4)
    return on


BONE = {'child': 3.4, 'mother': 5.0, 'guide': 3.9}
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def arm(T, who, a, c, side, cloth, skin, dim=0.0, wide=0.0):
    """An arm of two bones of one length: a sleeve to the wrist and a hand of its own shape, wider than the wrist."""
    e = elbow(a, c, BONE[who], side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    near = max(np.hypot(c[0] - e[0], c[1] - e[1]), .1)
    w = (.95 if who == 'mother' else .8) + wide
    wrist = (c[0] - 1.0 * (c[0] - e[0]) / near, c[1] - 1.0 * (c[1] - e[1]) / near)
    on = along(a, e, w) | along(e, wrist, w - .1)
    edge = shifted(on, 0, 1)
    if who == 'mother':
        edge |= shifted(on, 1, 0) | shifted(on, -1, 0)
    fold = edge & ~on & T.isa(cloth[0]) & (dim == 0)                          # the shade round a sleeve parts it from the jacket
    T.lift(fold, -1.4)
    T.put(on, cloth[0], cloth[1] - dim)
    x, y = int(np.floor(c[0] - .5)), int(np.floor(c[1] - .5))
    T.put(box(x, y, x + 1, y + 1), skin[0], skin[1] + .3 - dim)
    return e


# ---- people. Letters: h hair, H lit hair, s skin, n nose, m mouth, e eye, o cap, O its lit top, d its peak
def ink(skin, hair, **more):
    r, s = skin
    return dict(h=('nl_hair', hair), H=('nl_hair', hair + 1.3), s=(r, s), n=(r, s + .7), m=(r, s - .9), e=('nl_hair', 0), **more)


KID = ['.hhhh..',
       'hhHHhh.',
       'hhhhss.',
       'hhsses.',
       'hhssssn',
       '.hsmms.',
       '..ssss.']
KIDDOWN = ['..hhhh..',
           '.hhHHhh.',
           '.hhhhhh.',
           '.hhhsss.',
           '.hhsses.',
           '..hsssn.',
           '..ssmm..']
KIDFRONT = ['.hhhhhh.',
            'hhHHhhhh',
            'hssssssh',
            'hsessesh',
            '.ssnsss.',
            '.ssmmss.',
            '..ssss..']
MUM = ['...hhhh..',
       '..hHHhhh.',
       '..hhhhss.',
       '.hhhsses.',
       'hhhhssssn',
       'hh.hsmms.',
       'h...ssss.']
CAP = ['..oooo..',
       '.oOOooo.',
       '.oooodddd'[:8],
       '.hhsses.',
       '..hssssn',
       '...smms.',
       '...sss..']
SKIN = dict(child=('nl_skindeep', 5.4), mother=('nl_skindeep', 6.8), guide=('nl_skinrose', 6.4))
COAT = dict(child=('nl_tulipred', 5.2), mother=('nl_tulipyellow', 5.0), guide=('nl_tangerine', 5.0))


def shoe(T, x, y, name, step, way=1):
    """A low shoe, its heel at column x, its sole on row y."""
    T.put(box(min(x, x + way), y - 1, max(x, x + way), y), name, step)
    T.put(box(min(x, x + 2 * way), y, max(x, x + 2 * way), y), name, step - .8)


def leg(T, hip, knee, foot, skin, trousers, dim=0.0, w=1.05):
    """Shorts to the knee, a bare calf."""
    T.put(along(knee, foot, w), skin[0], skin[1] - dim)
    T.put(along(hip, (hip[0] + .8 * (knee[0] - hip[0]), hip[1] + .8 * (knee[1] - hip[1])), w + .3), trousers[0], trousers[1] - dim)


def boot(T, x, y, tall=4, way=1):
    """A rubber boot, its shaft from column x two wide, its sole on row y."""
    T.put(box(x, y - tall + 1, x + 1, y), 'nl_cloth_teal', 5.0)
    T.put(box(x, y - tall + 1, x + 1, y - tall + 1), 'nl_cloth_teal', 7.0)
    T.put(box(x + (2 if way > 0 else -1), y - 1, x + (2 if way > 0 else -1), y), 'nl_cloth_teal', 5.6)
    T.put(box(x - (way < 0), y, x + 1 + (way > 0), y), 'nl_cloth_teal', 3.0)


# ---- the child. Its feet stand at columns 11 and 16, soles on row 60
CX0, CF = 13, 60


def child(t):
    skin, coat = SKIN['child'], COAT['child']
    how, y0, lean = at_pose(CHILD, t)                                         # what it does, how many rows lower (sunk) or higher (in the air), sideways lean of the upper body
    B = Tones()
    f = CF
    shorts = ('nl_denim', 2.6)
    x = CX0
    if how == 'air':                                                          # knees drawn up
        for s, k in ((-3, 1.2), (3, 0)):
            leg(B, (x + 1 + s * .5, f - 7), (x + 1 + s, f - 5), (x + 1 + s, f - 4), skin, shorts, k * .5)
            boot(B, x + (-3 if s < 0 else 3), f - 1, 4)
        top = f - 9
    else:
        crouch = 2 if how == 'crouch' else 0
        if how != 'sock' and how != 'into':
            leg(B, (x + 2.6, f - 7 + crouch), (x + 3.6, f - 5 + crouch * .5), (x + 3.5, f - 3), skin, shorts, .8)
            boot(B, x + 3, f)
        leg(B, (x - .2, f - 7 + crouch), (x - 1.0, f - 5 + crouch * .5), (x - 1.0, f - 3), skin, shorts)
        boot(B, x - 2, f)
        if how in ('sock', 'into'):                                           # the boot stays, the foot is out in its sock
            boot(B, x + 3, f)
            out = how == 'sock'
            hip, knee, ankle = ((x + 2.6, f - 7.4), (x + 6.6, f - 8.6), (x + 6.9, f - 6.4)) if out else ((x + 2.6, f - 7), (x + 5.2, f - 6.8), (x + 4.6, f - 5.0))
            leg(B, hip, knee, ankle, skin, shorts)
            if out:                                                           # heel under the shin, toes forward and a little down
                B.put(box(x + 6, f - 6, x + 7, f - 6), 'nl_tulippink', 7.4)
                B.put(box(x + 6, f - 5, x + 8, f - 5), 'nl_tulippink', 6.4)
                B.put(box(x + 7, f - 4, x + 9, f - 4), 'nl_tulippink', 5.8)
            else:
                B.put(box(x + 4, f - 5, x + 5, f - 4), 'nl_tulippink', 6.6)
        top = f - 8 + crouch
    # jacket and head lean together
    b = x + lean
    on = box(b - 2, top - 5, b + 4, top) & ~((YY == top - 5) & ((XX == b - 2) | (XX == b + 4)))
    far, near, sides = {'stand': ((b + 5.2, top - .5), (b - 1.6, top + .6), (1, 1)), 'crouch': ((b + 8.6, top - 3.5), (b - 5.6, top + 1.0), (1, 1)),
                        'air': ((b + 7.6, top - 8), (b - 5.2, top - 8), (1, -1)), 'land': ((b + 8.8, top - 7.0), (b - 6.4, top - 6.8), (1, -1)),
                        'tug': ((b + 5.6, top + 0.2), (b + 2.6, top + 1.2), (1, 1)), 'sock': ((b + 9.3, top - 5.9), (b - 6.9, top - 5.2), (1, -1)),
                        'into': ((b + 8.8, top - 5.4), (b - 5.8, top - 3.0), (1, -1)), 'held': ((b + 8.8, top - 5.4), (b - 3.0, top + .6), (1, 1))}[how]
    arm(B, 'child', (b + 3.2, top - 3.6), far, sides[0], coat, skin, 1.0)
    B.put(on, *coat)
    B.put(on & (YY == top - 5), coat[0], coat[1] + 1.0)
    B.put(on & (XX == b + 4), coat[0], coat[1] - .9)
    rows, dx, dy = at_pose(LOOKS, t)
    B.sprite(rows, b - 2 + dx, top - 6 + dy, ink(skin, .5))
    arm(B, 'child', (b - .8, top - 3.6), near, sides[1], (coat[0], coat[1] + .8), skin)
    floor_row = YY <= f                                                       # what is sunk is hidden by the mud
    return B, y0, floor_row


# ---- the grown-up next in line
AF = 56


def mother(T, t):
    skin, coat = SKIN['mother'], COAT['mother']
    x, way, step, how, bend = at_pose(MOTHER, t)
    f = AF
    shorts = ('nl_denim', 3.6)
    shoes = ('nl_nightblue', 3.0)
    w = way
    hipy = f - 8
    # legs: the far one first
    feet = {0: ((x + 2.0 * w, 0), (x - 1.6 * w, 0)), 1: ((x + 4.0 * w, 0), (x - 3.6 * w, 0)), 2: ((x + .8 * w, 0), (x - .6 * w, 2))}[step]
    for (fx, up), dim, h in ((feet[0], .9, .9), (feet[1], 0, -.9)):
        knee = ((x + fx) / 2 + .7 * w, f - 4.6 - up * .4)
        leg(T, (x + h * w, hipy), knee, (fx, f - 1.6 - up), skin, shorts, dim, 1.0)
        shoe(T, int(np.floor(fx - .5 * w)), f - up, *(shoes[0], shoes[1] - dim), way=w)
    top = f - 17
    sx = x + bend * w                                                         # the shoulders lean over
    body = np.zeros((N, N), bool)
    for r in range(top, f - 7):
        m = x + (sx - x) * (f - 8 - r) / 9
        body |= (YY == r) & (np.abs(XX + .5 - m) <= (3.0 if r > top else 2.0))
    far, near, sides = {'walk': ((sx + 4.4 * w, top + 10.6), (sx - 2.8 * w, top + 11.2), (w, w)), 'back': ((sx - 2.6 * w, top + 10.0), (sx + 2.6 * w, top + 9.8), (w, w)),
                        'hold': ((sx - .5 * w, top + 11), (HAND[0], HAND[1]), (w, w)), 'laugh': ((sx - 1.6 * w, top + 10.8), (sx + 2.2 * w, top + 10.2), (w, w))}[how]
    arm(T, 'mother', (sx + 1.4 * w, top + 2.2), far, sides[0], coat, skin, 1.1)
    T.put(body, *coat)
    T.put(body & (YY == top), coat[0], coat[1] + 1.4)
    T.put(body & shifted(~body, w, 0), coat[0], coat[1] - .8)
    rows = MUM
    k = ink(skin, .6)
    if at_pose(MIRTH, t):
        k['e'] = (skin[0], skin[1] - 3.4)
    T.sprite(rows, int(round(sx)) - (5 if w > 0 else 3), top - 1, k, w < 0)
    arm(T, 'mother', (sx - .8 * w, top + 2.4), near, sides[1], (coat[0], coat[1] + 1.0), skin)


# ---- the guide in the channel
GX, GW = 50, 54                                                               # column, and the row of the water's surface


def guide(T, t):
    skin, coat = SKIN['guide'], COAT['guide']
    x = GX
    top = GW - 11
    up = at_pose(POLE, t)
    look = at_pose(ROUND, t)
    # legs, knee-deep
    for dx in (-1.6, 1.6):
        T.put(along((x + dx, GW - 3), (x + dx, GW + 1), 1.05) & (YY < GW), skin[0], skin[1] - (.7 if dx > 0 else 0))
        T.put(along((x + dx * .8, GW - 4.4), (x + dx, GW - 2.6), 1.3) & (YY < GW - 1), 'nl_nightblue', 3.6)
    body = box(x - 3, top, x + 2, GW - 5) & ~((YY == top) & ((XX == x - 3) | (XX == x + 2)))
    px = x + 6                                                                # the pole's column
    wave = at_pose(WAVE, t)
    pole = box(px, top - 8 - up, px, GW - 1)
    arm(T, 'guide', (x + 1.4, top + 2.0), (px + .5, top + 6.4 - up), 1, coat, skin, 1.0)
    T.put(pole, 'nl_haywood', 7.6)
    T.put(box(px, top + 5 - up, px, top + 6 - up), skin[0], skin[1] - .4)      # the far hand closes round it
    T.put(body, *coat)
    T.put(body & (YY == top), coat[0], coat[1] + 1.2)
    T.sprite(CAP, x - 4 - (look < 0), top - 1, ink(skin, 7.6, o=('nl_nightblue', 4.0), O=('nl_nightblue', 5.4), d=('nl_nightblue', 2.8)), look < 0)
    hand = (x - 8.1, top - 1.8) if wave else (px + .2, top + 2.6 - up)
    arm(T, 'guide', (x - 1.4, top + 2.0), hand, -1 if wave else 1, (coat[0], coat[1] + 1.0), skin)


def mud(T, up):
    """The soft patch the child stands in, and what flies when it lands."""
    x, y = CX0 + 1.5, CF + up + .4
    d = np.hypot((XX + .5 - x) / 9.5, (YY + .5 - y) / 2.6) + .3 * (vn(XX, YY * 2, 3.0, 61) - .5)
    on = (d < 1) & (YY > y - 3)
    T.put(on, 'nl_wetsand', 3.0)
    T.put(on & (d < .8), 'nl_wetsand', 2.0)
    T.put(on & (d > .72) & (YY < y) & (vn(XX, YY, 2.5, 62) > .45), 'nl_wadsilver', 1.8)


def drops(T, t, up):
    """Wet sand and water thrown up in two ragged arcs, down again within three poses."""
    x, y, q = CX0 + 1, CF + up, t - 3
    if q not in (0, 1, 2):
        return
    for i, (vx, vy) in enumerate(((-3.0, 4.4), (-4.4, 3.0), (-2.2, 2.2), (3.0, 5.0), (4.6, 3.4), (2.6, 1.8), (6.0, 2.0), (-6.0, 1.6))):
        g = q + .9
        h = vy * g - 1.15 * g * g
        if h > -.4:
            a, b = x + (3 if vx > 0 else -2) + vx * (.4 + .5 * q), y - 1 - h
            T.dot(a, b, 'nl_wadsilver', 7.0 if i % 2 else 5.4)
            T.dot(a + (1 if vx > 0 else -1), b, 'nl_wadsilver', 5.0)
            if q < 2:
                T.dot(a, b + 1, 'nl_wetsand', 1.4)


def mirror(im, B, w, deep, seed, where):
    """What stands above, in the wet floor: its colours less than half mixed into the floor's, in broken level strokes that fade downward."""
    d = YY - w
    src = np.clip(w - 1 - np.round(d * 1.4), 0, 63).astype(int)
    cols = np.clip(XX + np.round(4 * (vn(0 * XX + 3, YY * 1.9, 1.0, seed) - .5)), 0, 63).astype(int)
    own = np.zeros((N, N, 3))
    B.lay(own)
    on = (d >= 0) & (d < deep) & (B.step[src, cols] >= 0) & where
    core = on & shifted(on, 1, 0) & shifted(on, -1, 0)
    on = core | shifted(core, 1, 0) | shifted(core, -1, 0)
    a = (np.select([core & shifted(core, 1, 0) & shifted(core, -1, 0), core], [.46, .3], .14) * np.where(d % 3 == 1, 0, 1) * (1 - .5 * d / deep) * on)[..., None]
    im[:] = im * (1 - a) + own[src, cols] * a


LINE = ((38, 7, 'nl_cloth_teal', 'nl_skindeep', 0), (36, 6, 'nl_tulippink', 'nl_skinrose', 1))      # row of the feet, height, jacket, skin, path


def far_ones(T, t):
    """Two more of the line, far ahead with wide gaps: they walk on, stop when the child is stuck, come back a little to look, and go on."""
    for y, tall, c, skin, path in LINE:
        x, way, stride = at_pose(WAY[path], t)
        skin = (skin, 5.0 + (path == 1))
        T.put(box(x - 1, y - 1, x + 1, y) & (XX != x) if stride else box(min(x, x - way), y - 1, max(x, x - way), y), *skin)
        T.put(box(x - 1, y - 2, x + 1, y - 2), 'nl_denim', 2.6)
        T.put(box(x - 1, y - tall + 3, x + 1, y - 3), c, 5.2)
        T.put(box(x, y - tall + 2, x + 0, y - tall + 2), 'nl_hair', .8)
        T.dot(x + way, y - tall + 2, *skin)
        T.put(box(min(x, x + way), y - tall + 1, max(x, x + way), y - tall + 1), 'nl_hair', .8)


# ---- the tale, by pose
HAND = (21.6, 45.6)                                                           # where the two hands meet
CHILD = {0: ('stand', 0, 0), 1: ('crouch', 0, 0), 2: ('air', -4, 0), 3: ('land', 2, 0), 5: ('stand', 2, 0), 6: ('tug', 2, 0), 7: ('tug', 2, 1), 8: ('sock', 2, 0), 9: ('sock', 2, -1), 10: ('sock', 2, 0), 11: ('sock', 2, 1), 12: ('sock', 2, 0),
         14: ('sock', 2, 0), 16: ('into', 2, 0), 17: ('held', 2, 0), 19: ('held', 1, 0), 20: ('held', 0, 0), 22: ('stand', 0, 0)}
LOOKS = {0: (KIDFRONT, 0, 0), 1: (KIDDOWN, 0, 0), 2: (KIDFRONT, 0, 0), 5: (KIDDOWN, 0, 1), 8: (KID, 0, 0), 20: (KID, 0, 0), 26: (KIDDOWN, 0, 1), 28: (KIDFRONT, 0, 0)}
MOTHER = {0: (35, 1, 0, 'walk', 0), 9: (35, -1, 0, 'laugh', 0), 12: (32, -1, 1, 'back', 0), 13: (29, -1, 2, 'back', 0), 14: (29, -1, 0, 'hold', 1), 18: (29, -1, 0, 'hold', 0), 22: (29, -1, 0, 'laugh', 0), 23: (30, 1, 2, 'walk', 0), 24: (32, 1, 1, 'walk', 0), 25: (35, 1, 0, 'walk', 0)}
MIRTH = {0: 0, 9: 1, 12: 0, 20: 1, 23: 0}
POLE = {0: 0, 4: 2, 6: 0, 18: 2, 20: 0}
ROUND = {0: 1, 9: -1, 16: 1, 21: -1, 26: 1}
WAVE = {0: 0, 22: 1, 25: 0}
WAY = ({0: (2, 1, 0), 4: (3, 1, 1), 5: (3, 1, 0), 7: (4, 1, 1), 8: (4, 1, 0), 10: (4, -1, 0), 12: (3, -1, 1), 13: (3, -1, 0), 15: (2, -1, 1), 16: (2, -1, 0), 18: (1, -1, 1), 19: (1, -1, 0), 24: (1, 1, 0), 28: (2, 1, 1), 29: (2, 1, 0)},
       {0: (26, 1, 1), 1: (26, 1, 0), 4: (26, -1, 0), 5: (25, -1, 1), 6: (25, -1, 0), 7: (24, -1, 1), 8: (24, -1, 0), 9: (23, -1, 1), 10: (23, -1, 0), 11: (22, -1, 1), 12: (22, -1, 0), 13: (21, -1, 1), 14: (21, -1, 0), 22: (21, 1, 0), 24: (22, 1, 1), 25: (22, 1, 0), 26: (23, 1, 1), 27: (23, 1, 0), 28: (24, 1, 1), 29: (24, 1, 0), 30: (25, 1, 1), 31: (25, 1, 0)})      # the far ones, clear of the child's hands and the grown-up's hair: column, which way they face, legs apart
START = 10                                                                    # frame 0 shows the child on one leg


def scene(p, art):
    p %= BEATS
    t = (p + START) % BEATS
    T = Tones()
    S = sky_of(art, p)
    T.put(YY >= 0, 'nl_wadsilver', whole(S, 4))
    island(T, art)
    water = floor(T, art, p, S)
    up = PLAN[art]['hy'] - FACE
    E, G, M, C = Tones(), Tones(), Tones(), Tones()
    for A, paint in ((E, far_ones), (G, guide), (M, mother)):
        B = Tones()
        paint(B, t)
        stack(A, B, 0, up)
    B, low, on = child(t)
    stack(C, B, 0, up + low, shifted(on, 0, up) if low > 0 else None)
    mud(T, up)
    im = np.zeros((N, N, 3))
    T.lay(im)
    for A, w, deep, seed, where in ((G, GW, 9, 71, water), (M, AF + 1, 13, 73, ~water), (C, CF + 3, 7, 75, ~water)):
        mirror(im, A, w + up, deep, seed, where)
    T = Tones()
    T.put(box(45, GW + up, 53, GW + up) & (vn(XX, 0 * XX, 2.0, 81) > .3), 'nl_slatewater', 6.4)             # a ring round the legs
    for A in (E, G, M, C):
        stack(T, A)
    drops(T, t, up)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'wadden walk')


if __name__ == '__main__':
    skies = {'silver': [(y, pk.shade('nl_wadsilver', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
