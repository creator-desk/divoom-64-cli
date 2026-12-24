"""strawberry-social: a strawberry shortcake on a long table under two old maples at dusk, Prince Edward Island, for a 64x64 LED panel.

The picture. One shortcake, 18 px wide, stands near the front of a long table with a pale cloth: two golden biscuit layers, whipped cream and cut berries between them, whole berries with their green caps on top. A bowl of
berries and three small plates stand round it. The table runs away under two old maples; a grandmother, a man, a woman, a child and an old man sit and stand along it in plain summer clothes, and a fiddler plays on the grass
beside them. Five paper lanterns of unlike size and colour hang from one string between the trees, over a hedge and the last rose light of a blue dusk.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The man takes a berry from the cake and eats it with his eyes shut; the child throws up an arm and laughs; the grandmother takes another berry from
the bowl and sets it in the gap, so that the cake ends as it began; the old man at the far end lifts his glass. The fiddler bows all the while, the lanterns sway a pixel with their light on the cloth, and four fireflies low
over the grass come up and fade, one after another.

The face. The horizon lies eight rows lower and the string sags under the date; plain dusk sky stands behind the light pair. Nothing at x 10-54 above row 28 changes.

To reuse: CAKE, BERRY, BOWL and PLATE; the people (GRAN, MAN, WOMAN, CHILD, ELDER); fiddler; arm; lantern (four sizes); table (a long table in perspective); the ramps pe_social_cloth, _cream, _fly and _lawn."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'strawberry-social'
FRAMES, SPEED = 48, 200
META = {"title": "Strawberry Social", "category": "creative",
        "description": "A strawberry shortcake waits on a long table under old maples on Prince Edward Island. Paper lanterns sway, a fiddler plays, and one berry does not stay on the cake for long. "
                       "#pei #strawberry #pixelart"}
# the series' light pair, for dusk and night: a clock in pale mint and a date in dusty clay rose
TEXT_LIGHT = ('#E4FFEA', '#FFC6A4')
# the highest step of each ramp that may stand behind the light pair
SAFE_LIGHT = {'pe_dusk': 3.5, 'pe_bay': 4.9, 'pe_grass': 1.2, 'pe_maple': 1.6, 'pe_hay': 1.1, 'pe_blossom': 0.4, 'pe_berry': 3.0, 'pe_blue': 2.7, 'pe_butter': 0.8, 'pe_wood': 2.1, 'pe_mussel': 5.3, 'pe_lamp': 3.0, 'pe_fox': 3.2, 'pe_skin': 2.9}

# The series' ramps, as its opener red_cliffs_cavendish.py sets them: shadow .. full light, 11 steps (0-10); then this picture's own.
pk.register_ramps({
    # strawberries, red paint and red cloth: wine (0-1), dark red (2-3), berry red (4-5), coral (6-7), pale (8-10)
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    # potato blossom, white and mauve: violet (0-2), mauve (3-5), pale mauve (6-7), white (8-10)
    'pe_blossom': pk.make_ramp(['#4E468C', '#8470BC', '#B8A0DE', '#DEC8F2', '#F8ECF6', '#FFFFFA']),
    # blue-dusk sky: night blue (0-1), dusk blue (2-4), periwinkle (5-6), mallow pink (7-8), rose clay (9-10)
    'pe_dusk': pk.make_ramp(['#121C54', '#223888', '#3E5CB4', '#7680CC', '#CC92C0', '#FFB49E']),
    # dark calm bay and the light stirred up in it: ink (0-2), blue black (3-4), deep teal (5), glowing blue-green (6-8), mint white (9-10)
    'pe_bay': pk.make_ramp(['#040C24', '#081E42', '#0C3C62', '#108A98', '#38D8C4', '#D8FFE8']),
    # mint grass: blue shade (0-1), deep mint (2-3), green mint (4-5), mint (6-7), sunlit mint (8-10)
    'pe_grass': pk.make_ramp(['#0E4658', '#147660', '#36AA6E', '#76D28A', '#B8ECA4', '#F2FCC8']),
    # maple leaf and fern: blue shade (0-1), forest green (2-3), maple green (4-5), fern green (6-7), sunlit (8-10)
    'pe_maple': pk.make_ramp(['#103E52', '#1C6C56', '#42A04C', '#88CE54', '#CEEC78', '#FAFCC4']),
    # shorn gold field, hay and biscuit: plum (0-1), russet (2-3), honey (4-5), gold (6-7), pale straw (8-10)
    'pe_hay': pk.make_ramp(['#5A3058', '#A05A50', '#DC984C', '#FAC65A', '#FFE28A', '#FFF6CC']),
    # blue paint, boats and denim: navy (0-1), royal (2-3), clear blue (4-5), sky blue (6-7), pale (8-10)
    'pe_blue': pk.make_ramp(['#14225C', '#20488E', '#3078BE', '#60A8DE', '#A4D4F2', '#F0F8F4']),
    # yellow paint, boats and cloth: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # weathered wood and shingle, boardwalks, posts: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver (6-7), sunlit (8-10)
    'pe_wood': pk.make_ramp(['#2A2452', '#56507C', '#8E74A4', '#CAA4B0', '#E6CEB8', '#FFF0D8']),
    # mussel shells, cormorants, roofs and anything blue-black: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    # lanterns and lit windows, and whatever stands in their light: night blue (0-1), plum (2-3), brick rose (4), orange (5-6), butter (7-8), cream (9-10)
    'pe_lamp': pk.make_ramp(['#1C1E5A', '#5C2C68', '#BC5450', '#FF983E', '#FFD270', '#FFF6D2']),
    # fox, fur and hair: ink plum (0-1), dark brown (2-3), russet (4-5), orange (6), apricot (7-8), white fur (9-10)
    'pe_fox': pk.make_ramp(['#2C1234', '#6A2834', '#B24A2C', '#EA7A34', '#FFB87A', '#FFF0DE']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'pe_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # a white cloth at dusk: blue shade (0-2), lilac (3-4), rose (5-6), lantern cream (7-10)
    'pe_social_cloth': pk.make_ramp(['#34408C', '#6672BE', '#A49CD2', '#DEB8CC', '#FFDFC4', '#FFF6E2']),
    # whipped cream by lantern light: lilac hollows (0-3), rose pearl (4-6), cream (7-10)
    'pe_social_cream': pk.make_ramp(['#8A78B8', '#BCA2CC', '#E8C8D0', '#FFE6D2', '#FFF6E4', '#FFFFF8']),
    # hair: near black (0-1), dark brown (2-4), brown (5-6), dark blonde (7-10)
    'pe_social_hair': pk.make_ramp(['#17131F', '#2B2226', '#57422F', '#93713F', '#C9A665', '#EBD59E']),
    # a firefly over the dark grass: grass (0-1), green (2-4), yellow-green (5-7), pale gold (8-10); and the lawn under it
    # a lawn at dusk: ink blue (0-1), blue-green (2-4), green (5-6), leaf green in lantern light (7-10)
    'pe_social_fly': pk.make_ramp(['#10364E', '#2E6A50', '#86A848', '#DCDC5C', '#FFF49A', '#FFFFDC']),
    'pe_social_lawn': pk.make_ramp(['#0C1C44', '#10364E', '#185452', '#2E7A50', '#6CA450', '#C0D070']),
})
FINE = ('pe_dusk',)          # ramps laid in quarter steps; the others in half steps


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


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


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


def sky(T, stops, glow=None, ramp='pe_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def line(T, x0, y0, x1, y1, name, step):
    """A 1 px line, one pixel to a row or a column, whichever is longer: a rope, a string of lamps, an oar."""
    n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        T.dot(math.floor(x0 + (x1 - x0) * i / n + 0.5), math.floor(y0 + (y1 - y0) * i / n + 0.5), name, step)


def maple(T, clumps, trunk, ramp='pe_maple', light=0.0, bark=('pe_wood', 4.4, 1.6), seed=2):
    """A broad maple: clumps of leaf (column, row, radius across, radius up) laid by hand, few, large and unlike, far ones first; each has a pale lobed crown toward the sun and a dark foot. trunk: (column, row, width)
    from the foot up, bark as (ramp, sunny step, shaded step); its top ends inside the leaves."""
    for x, y, w in trunk:
        for i in range(w):
            T.dot(x + i, y, bark[0], (bark[1] if i == w - 1 else bark[2]) + light)
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        r = np.hypot(u, v) + 0.34 * (vn(XX, YY, 1.7, seed + k) - 0.5)
        own = 0.6 * u - 0.85 * v + 0.5 * (vn(XX, YY, 2.2, seed + 20 + k) - 0.5)
        T.put(r < 1, ramp, whole(4.0 + light + np.select([own > 0.5, own > 0.0, own > -0.5], [3.0, 1.4, -0.4], -2.0), 1))


# ---- the cake, the bowl, the plates

# R berry, P its light, r its shade, G cap, g cap in shade, W cream, w cream in shade, v its hollows, B biscuit, b its side, k its shade. The berry at the left is a sprite of its own: it comes and goes
CAKE = [
    '.......gGG........',
    '......GGRRG.......',
    '.......RPRRr......',
    '.......RRRRr.GGg..',
    '....wWWrRRrrGRRGG.',
    '..WWWWwWrWWRRPRRr.',
    '.WWWWWWWWWWRRRRRr.',
    '.WWWWWwWWWwrRRRrw.',
    '.WWWWWWWWWWWrRrwwv',
    'WWWWWWWWWwWWWWWwwv',
    'WWwWWWBWWwwBWWWwvk',
    'bBBwWBBBwBBBBwwbbk',
    'bBBBBBBBbBBBBbbbkk',
    '.WkbbbbbkbbbkkkWw.',
    'WWWRRWWWWRRWWWRRww',
    'WWWRPRWWRPRRWWRRrv',
    'wWWWRrWWWRrWWWWrwv',
    'bwWWWWwBWWWWwBwwvk',
    'BBBwwBBBBwwBBBbbbk',
    'bBBBBBBBBBBBBbbbkk',
    '.bbBBbbBBbbbbbkkk.',
]
BERRY = ['..gGG.', '.GRRGG', 'RPRRRr', 'RRRRRr', '.RRRr.', '..Rr..']
CAKE_INK = dict(R=('pe_berry', 4.8), P=('pe_berry', 7.4), r=('pe_berry', 2.8), G=('pe_grass', 5.4), g=('pe_grass', 3.4), W=('pe_social_cream', 8.4), w=('pe_social_cream', 5.4), v=('pe_social_cream', 2.6),
                B=('pe_hay', 6.4), b=('pe_hay', 4.8), k=('pe_hay', 3.0))
BOWL = [
    '...gG..GG...',
    '..RRRgRRRG..',
    '.RPRRRRPRRr.',
    'RRRrRPRrRRRr',
    'CCCCCCCCCCCC',
    'cCCCCCCCCccd',
    '.cCCCCCCccd.',
    '..ccccccdd..',
]
BOWL_INK = dict(CAKE_INK, C=('pe_blue', 7.0), c=('pe_blue', 5.4), d=('pe_blue', 3.6))
# helpings on small plates, near and far: o the plate's shadow on the cloth
PLATE = {9: ['...RG....', '..RRWW...', 'WWBBBkWWW', '.WWWWWWWo', '..ooooooo'], 6: ['..RW..', 'WWBkWW', '.WWWWo'], 5: ['.RW..', 'WBkWW', '.oooo']}
PLATE_INK = dict(CAKE_INK, o=('pe_social_cloth', 2.0))


def disc(T, x, y, a, b, name, step):
    T.put(((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 < 1, name, step)


# ---- people

# h hair, i its light, g its shaded edge, s skin, z skin in shade, e eye, m a small smile, c top, d its shade, w collar
GRAN = [
    '..hhh.hh...',
    '.hiihhihh..',
    'hhihhhihhh.',
    'ghhhhshhsh.',
    'hhhsesses..',
    'ghhssssss..',
    '.hhsssmss..',
    '.gzsssss...',
    '...wwsww...',
    '.cccwwwccc.',
    'cccccwccccc',
    'dccccccccccc',
    'dccccccccccc',
    'ddcccccccccc',
    'ddccccccccc.',
    'dddcccccccc.',
    'dddcccccccc.',
    'dddcccccccc.',
    'dddccccccc..',
    'dddccccccc..',
]
MAN = [
    '..hhhhh.',
    '.hhhhhhh',
    '.hssssh.',
    '.sesses.',
    '.ssssss.',
    '.ssssss.',
    '..zzzz..',
    '.ccwwcc.',
    'dccccccc',
    'dccccccc',
    'dccccccc',
    'ddcccccc',
    'ddcccccc',
    'ddcccccc',
]
WOMAN = [
    '..hiih..',
    '.hhiihh.',
    'hhhhsshh',
    'hsessesh',
    'hssssssh',
    'gssssssg',
    '..zzzz..',
    '.ccwwcc.',
    'dccccccc',
    'dccccccc',
    'ddcccccc',
    'ddcccccc',
]
ELDER = [
    '.hhhh.',
    'hsssss',
    'sesses',
    'ssssss',
    '.zsss.',
    '.cwwc.',
    'dccccc',
    'dccccc',
    'dccccc',
    'ddcccc',
]
CHILD = [
    '.hhhh.',
    'hhhhhh',
    'hssssh',
    'sesses',
    'ssssss',
    '.ssss.',
    '.cwwc.',
    'cccccd',
    'cccccd',
    'cccccd',
]
LOOK = dict(e=('pe_fox', 1.0))


def looks(hair, skin, top, collar=None, **more):
    return dict(LOOK, h=hair, i=(hair[0], hair[1] + 1.4), g=(hair[0], hair[1] - 1.8), s=('pe_skin', skin), z=('pe_skin', skin - 1.6), m=('pe_berry', 8.4), c=top, d=(top[0], top[1] - 1.6), w=collar or top, **more)


GRAN_INK = looks(('pe_mussel', 8.4), 8.0, ('pe_bay', 5.8), ('pe_social_cream', 8.0))
MAN_INK = looks(('pe_mussel', 0.8), 4.6, ('pe_grass', 6.0), ('pe_grass', 8.0))
WOMAN_INK = looks(('pe_social_hair', 6.6), 8.2, ('pe_blossom', 2.8), ('pe_skin', 7.0))
ELDER_INK = looks(('pe_mussel', 8.4), 7.2, ('pe_blue', 3.4), ('pe_blue', 5.0))
CHILD_INK = looks(('pe_social_hair', 1.4), 5.6, ('pe_butter', 7.0), ('pe_butter', 8.0))

# the fiddler, 15 px, his head tilted to the fiddle: t, q trousers, u shoes, V the fiddle's body, v its waist, n the neck; fiddler() adds the bow arm and the bow
FIDDLER = [
    '...hhhh......',
    '..hhhhhh.....',
    '..hhssss.....',
    '..sesses....n',
    '..ssssss.VVnn',
    '..ssssVVvVVss',
    '..cccdVVvV..s',
    '.cccccdVd..cc',
    '.ccccccd.ccd.',
    '..cccccdccd..',
    '..ccccc......',
    '..tttqq......',
    '..tt.qq......',
    '..tt.qq......',
    '.uuu.uu......',
]
FIDDLER_INK = looks(('pe_social_hair', 3.0), 8.0, ('pe_blue', 4.4), None, V=('pe_lamp', 6.0), v=('pe_fox', 4.6), n=('pe_hay', 2.6), t=('pe_wood', 3.6), q=('pe_wood', 2.6), u=('pe_wood', 6.4))
BOW = (0, 1, 2, 3, 3, 2, 1, 0)        # how far the bow arm is drawn out, pose by pose


def fiddler(T, x, foot, p):
    """He bows: the bow lies on the strings at one place and slides along itself, its hand and his elbow with it."""
    T.sprite(FIDDLER, x, foot, FIDDLER_INK)
    d = BOW[p % len(BOW)]
    hx, hy = x + 5 - d, foot - 5 + (0, 0, 1, 1)[d]
    line(T, hx + 1, hy - 1, hx + 7, hy - 6, 'pe_hay', 9.4)
    ex, ey = x + 1 - (d + 1) // 2, foot - 4
    for q in range(2):
        line(T, x + 1 + q, foot - 7, ex + q, ey, 'pe_blue', 3.0)
        line(T, ex, ey - 1 + q, hx, hy - 1 + q, 'pe_blue', 3.0 - 0.6 * q)
    for a, b, q in ((0, 0, 8.4), (1, 0, 8.0)):
        T.dot(hx + a, hy + b, 'pe_skin', q)


def arm(T, a, b, sleeve, skin, thick=1.35, sag=2.0, cuff=0.86, elbow=None):
    """A sleeve from the shoulder a to the hand b, light above and shaded below, and the hand: 3 px, its thumb on top. It hangs a little between the two, or bends at an elbow."""
    (ax, ay), (bx, by) = a, b
    path = [(ax + (bx - ax) * t, ay + (by - ay) * t + sag * math.sin(math.pi * t)) for t in np.linspace(0, cuff, 40)]
    if elbow:
        path = [(u + (n - u) * t, v + (m - v) * t) for (u, v), (n, m), end in ((a, elbow, 1), (elbow, b, cuff)) for t in np.linspace(0, end, 30)]
    for down, tone in ((1.0, sleeve[1] - 1.4), (0.0, sleeve[1] + 0.5)):
        for x, y in path:
            T.put(np.hypot(XX - x, YY - y - down) < thick, sleeve[0], tone)
    T.sprite(['.ss', 'sss', 'zs.'], int(bx) - 1, int(by) + 1, dict(s=('pe_skin', skin), z=('pe_skin', skin - 1.6)))


# ---- lanterns

PAPER = {
    7: ['..ttt..', '.mmmmm.', 'mmllmmm', 'mlLLlmm', 'mlLLlmd', 'mmllmmd', '.mmmdd.', '..ttt..'],
    6: ['..tt..', '.mmmm.', 'mllmmm', 'mLLlmd', 'mllmmd', '.mmdd.', '..tt..'],
    5: ['..t..', '.mmm.', 'mLLmm', 'mLLmd', 'mmmdd', '.ddd.'],
    4: ['.tt.', 'mmmm', 'mLlm', 'mlmd', '.dd.'],
}


def lantern(T, x, y, wide, ramp, up=0.0):
    """A paper lantern lit from inside, its cap on row y, its middle at column x."""
    T.sprite(PAPER[wide], x - wide // 2, y + len(PAPER[wide]) - 1, dict(t=('pe_mussel', 2.6), L=('pe_lamp', 9.6), l=(ramp, 8.0 + up), m=(ramp, 6.2 + up), d=(ramp, 4.8 + up)))


# ---- the picture

PLAN = {
    True: dict(H=30, sky=[(0, 0.5), (8, 2.0), (15, 4.0), (21, 6.5), (27, 9.5)], rope=[(8, 8), (30, 14), (57, 7)],
               lamps=[(14, 7, 'pe_berry', 0.2), (23, 5, 'pe_butter', 1.4), (32, 6, 'pe_grass', 0.6), (41, 4, 'pe_berry', 1.8), (49, 7, 'pe_lamp', 0.2)],
               man=(13, 42), woman=(23, 41), elder=(41, 37), gran=(0, 43), child=(32, 39), fiddler=(50, 44), cake=(19, 59), bowl=(2, 57), plates=((6, 13, 48), (9, 37, 49), (5, 37, 42)), far=36.5, left=(-8, 47), flies=((60, 49, 3), (54, 57, 12), (61, 55, 21), (52, 49, 27))),
    False: dict(H=38, sky=[(0, 0.5), (8, 1.5), (24, 3.25), (30, 6.5), (36, 9.5)], rope=[(4, 18), (17, 26), (31, 29), (45, 26.4), (61, 17)],
                lamps=[(6, 5, 'pe_berry', 0.2), (21, 5, 'pe_butter', 1.4), (34, 4, 'pe_grass', 0.6), (43, 4, 'pe_berry', 1.4), (59, 6, 'pe_lamp', 0.2)],
                man=(13, 47), woman=(23, 45), elder=(41, 43), gran=(0, 49), child=(32, 45), fiddler=(50, 50), cake=(19, 61), bowl=(2, 59), plates=((6, 13, 53), (9, 37, 54), (5, 37, 48)), far=42.5, left=(-8, 52), flies=((60, 54, 3), (53, 58, 12), (59, 60, 21), (51, 55, 27))),
}


def table(T, P, p=0):
    """The long table: a pale cloth with two woven bands that run with it to its far end, warm where the lanterns stand over it, and the cloth's fall along the near side in shade."""
    f, (lx, ly) = P['far'], P['left']
    T.put(poly([(44, f), (46, f + 3), (49, 66), (40, 66)]), 'pe_social_cloth', whole(1.6 + 1.2 * (np.sin((XX - YY * 0.30) * 1.6) > 0.1), 1))
    warm = 3.4 * np.exp(-((XX - 29 - 0.8 * math.sin(2 * math.pi * p / BEATS)) / 19) ** 2 - ((YY - f - 18) / 12) ** 2)
    T.put(poly([(38, f), (44, f), (46, 64.5), (-8, 64.5), (lx, ly)]), 'pe_social_cloth', whole(3.8 + warm, 1))
    m, n = (44 - 46) / (f - 64.5), (38 - lx) / (f - ly)                                    # the slants of its two long edges, and where they meet
    v = f - 6 / (m - n)
    u = (XX - (44 + m * (v - f))) / np.maximum(YY - v, 0.5)
    on = (T.name == T.index('pe_social_cloth')) & (YY > f)
    band = on & (((u > n * 0.90) & (u < n * 0.78)) | ((u > -0.04) & (u < 0.03)))
    T.put(band, 'pe_blue', whole(5.6 + 0.4 * warm, 1))


def sway(p, i):
    """Where lantern i hangs at pose p: a soft breeze carries each a pixel to one side and back, one after another."""
    return int(math.floor(1.0 * math.sin(2 * math.pi * (p - 2.6 * i) / BEATS) ** 2 + 0.5)) * (1 if i % 2 else -1)


def rows_of(rows, **swap):
    """A sprite with some of its rows changed: swap: r4='...' for row 4."""
    return [swap.get(f'r{i}', row) for i, row in enumerate(rows)]


TASTE = (6, 16)                       # poses between which the berry at the left of the cake is gone
SMALL_BERRY = ['.G.', 'RRG', 'Rr.']


def story_far(T, P, p):
    """Those beyond the table. The man behind the cake takes a berry and eats it with his eyes shut, and the child beside the woman throws up an arm and laughs; the old man at the far end lifts his glass."""
    glad = 8 <= p <= 11
    x, y = P['man']
    T.sprite(rows_of(MAN, r3='.zzsszz.', r4='.ssssss.') if glad else MAN, x, y, MAN_INK)
    T.sprite(WOMAN, *P['woman'], WOMAN_INK)
    x, y = P['child']
    T.sprite(CHILD, x, y, CHILD_INK)
    x, y = P['elder']
    T.sprite(ELDER, x, y, ELDER_INK)
    if 9 <= p <= 15:
        x, y = P['child']
        line(T, x + 5, y - 1, x + 6, y - (9 if 10 <= p <= 14 else 6), 'pe_butter', 5.0)
        line(T, x + 6, y - 1, x + 7, y - (9 if 10 <= p <= 14 else 6), 'pe_butter', 7.0)
        T.sprite(['.s', 'ss', 'ss'], x + 6, y - (10 if 10 <= p <= 14 else 7), CHILD_INK)
    x, y = P['elder']
    up = {22: 1, 23: 2, 24: 2, 25: 2, 26: 2, 27: 1}.get(p, 0)
    if up:
        line(T, x + 6, y - 4, x + 7, y - 5 - up, 'pe_blue', 3.4)
        T.sprite(['Ww', 'Rr', 'RR', 's.'], x + 7, y - 5 - up, dict(W=('pe_social_cream', 9.0), w=('pe_social_cream', 7.0), R=('pe_berry', 7.4), r=('pe_berry', 6.4), s=('pe_skin', 7.2)))


# how the grandmother leans, pose by pose: her shoulders down, her head forward, and her shoulders forward
LEAN = {10: (1, 0, 0), 11: (1, 1, 0), 12: (2, 2, 0), 13: (2, 2, 0), 14: (1, 1, 0), 15: (1, 1, 0), 16: (1, 2, 1), 17: (1, 2, 2), 18: (1, 2, 2), 19: (1, 1, 1)}
BONE = 5.6                            # her upper arm, and her forearm to the wrist


def elbow_of(a, b, side=1):
    """The grandmother's elbow: her two bones never change length, and it is on the side of her body, or with side -1 on the other."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = math.hypot(dx, dy)
    if far > 2 * BONE:
        raise ValueError(f'the hand at {b} is {far:.1f} from the shoulder at {a}, the arm is {2 * BONE}')
    bend = math.sqrt(BONE ** 2 - far ** 2 / 4) / far * side
    return a[0] + dx / 2 - dy * bend, a[1] + dy / 2 + dx * bend


def story_near(T, P, p):
    """What passes in front of the cake, and the grandmother at the near end: the berry goes, and she sets another in its place."""
    cx, cy = P['cake']
    bx, by = P['bowl']
    home = (cx + 1, cy - 12)
    if not TASTE[0] <= p <= TASTE[1]:
        T.sprite(BERRY, *home, CAKE_INK)
    x, y = P['man']
    reach = {4: (cx - 1, cy - 18), 5: (cx, cy - 16), 6: (cx - 2, y - 4), 7: (x + 5, y - 6), 8: (x + 5, y - 6), 9: (x + 5, y - 4)}.get(p)
    if reach:
        arm(T, (x + 7, y - 2), reach, ('pe_grass', 6.0), 4.6, thick=1.1, sag=0.6, cuff=0.7)
        if p == 6:
            T.sprite(BERRY, reach[0] - 1, reach[1] + 2, CAKE_INK)
        elif p in (7, 8):
            T.sprite(SMALL_BERRY, reach[0] - 1, reach[1], CAKE_INK)
    x, y = P['gran']
    low, on, over = LEAN.get(p, (0, 0, 0))                                                # she leans: her shoulders come down, her head down and forward
    for shift in range(over + 1):
        T.sprite(GRAN[8:len(GRAN) - low], x + shift, y, GRAN_INK)
    T.sprite(GRAN[:8], x + on, y - 12 + low + (low > 1), GRAN_INK)
    rest = (x + 13, y - 1)
    set_ = (cx + 1, cy - 18)
    dip = min(by - 8, y + 5)                                                              # her hand at the bowl's berries
    at, held = {11: ((11, dip - 2), 0), 12: ((8, dip), 0), 13: ((8, dip), 1), 14: ((10, by - 12), 1), 15: ((cx - 5, cy - 20), 1), 16: ((cx - 3, cy - 19), 1), 17: (set_, 0), 18: (set_, 0), 19: ((cx - 3, cy - 18), 0), 20: ((cx - 5, cy - 17), 0)}.get(p, (rest, 0))
    if held:
        T.sprite(BERRY, at[0], at[1] + 6, CAKE_INK)
    a = (x + 8 + (over or on // 2), y - 8 + low)
    arm(T, a, at, ('pe_bay', 5.8), 8.0, elbow=elbow_of(a, at, -1 if 11 <= p <= 14 else 1))         # out over the table while she is at the bowl


# low over the grass: column, row, the pose each is brightest at
def fireflies(T, P, p):
    for x, y, peak in P['flies']:
        q = (p - peak + BEATS / 2) % BEATS - BEATS / 2
        s = math.exp(-(q / 4.0) ** 2)
        if s > 0.05 and T.names[T.name[y, x]] in ('pe_social_lawn', 'pe_maple'):
            for a, b, k in ((0, 0, 1.0), (1, 0, 0.5), (0, 1, 0.45), (1, 1, 0.3)):
                T.dot(x + a, y + b, 'pe_social_fly', whole(1.0 + 8.6 * s * k, 2)) if 0 <= x + a < N and T.names[T.name[y + b, x + a]] in ('pe_social_lawn', 'pe_social_fly', 'pe_maple') else None


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    H = P['H']
    sky(T, P['sky'], ramp='pe_dusk')
    low = H - 3 - np.round(2.4 * vn(XX, 0 * XX, 6.0, 4))
    T.put(YY >= low, 'pe_maple', whole(1.0 + 1.2 * (vn(XX, YY, 3.0, 7) > 0.5), 1))
    n = vn(XX, YY * 2.2, 6.0, 3)
    T.put(YY >= H, 'pe_social_lawn', whole(3.0 + 2.0 * (n - 0.5) + 2.6 * np.exp(-((XX - 53) / 13) ** 2 - ((YY - H - 16) / 7) ** 2), 2))
    if art:
        maple(T, [(-1, 14, 9, 6), (3, 3, 12, 8), (12, 1, 7, 5)], [(2, y, 4) for y in range(34, 9, -1)], light=-2.6)
        maple(T, [(65, 16, 8, 6), (61, 4, 12, 9), (51, 1, 7, 4)], [(62, y, 4) for y in range(34, 9, -1)], light=-2.6, seed=5)
    else:
        maple(T, [(0, 14, 6, 6), (2, 4, 9, 7), (10, 0, 5, 4)], [(1, y, 4) for y in range(42, 9, -1)], light=-2.6)
        maple(T, [(65, 15, 8, 6), (62, 5, 10, 8), (53, 0, 6, 4)], [(62, y, 4) for y in range(42, 9, -1)], light=-2.6, seed=5)
    for x, w, _, _ in P['lamps']:                                                     # soft light on the sky and the leaves round each lantern
        y = float(curve(P['rope'], x)) + w / 2 + 1
        T.step += whole(1.4 * np.exp(-(np.hypot(XX - x, YY - y) / (w * 0.9)) ** 2), 4) * (YY < low)
    for x in range(P['rope'][0][0], P['rope'][-1][0] + 1):
        T.dot(x, float(curve(P['rope'], x)), 'pe_mussel', 2.0)
    for i, (x, w, ramp, up) in enumerate(P['lamps']):
        lantern(T, x + sway(p, i), int(round(float(curve(P['rope'], x)))) + 1, w, ramp, up)
    fiddler(T, *P['fiddler'], p)
    story_far(T, P, p)
    table(T, P, p)
    x, y = P['bowl']
    T.sprite(['.oooooooooo..', '..ooooooo....'], x + 1, y + 1, PLATE_INK)
    for w, x, y in P['plates']:
        T.sprite(PLATE[w], x, y, PLATE_INK)
    x, y = P['cake']
    disc(T, x + 9, y + 1, 13, 3.2, 'pe_social_cloth', 2.0)
    disc(T, x + 9, y, 12.6, 2.8, 'pe_blue', 7.8)
    T.sprite(CAKE, x, y, CAKE_INK)
    T.sprite(BOWL, *P['bowl'], BOWL_INK)
    story_near(T, P, p)
    fireflies(T, P, p)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'supper')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in TEXT_LIGHT for n, s in SAFE_LIGHT.items() if s is not None for i in range(round(s * 10) + 1)) >= 4.55
    skies = {'dusk': [(y, pk.shade('pe_dusk', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
