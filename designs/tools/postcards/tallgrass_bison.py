"""tallgrass-bison: the tallgrass prairie of Oklahoma at sunrise, the opener of the Oklahoma series.

The picture. Late May in the Flint Hills, just after sunrise. One big bison stands side-on on a long green swell, her head down in the grass: a shaggy brown hump with a rim of gold
against the glowing sky, small dark hindquarters, a thin tail. Her calf, rust-orange, stands behind her. Four more graze or stand on the next rise, a calf among them. Beyond lie open
hills without trees but for one dark line in a draw, with a little lilac mist below it. The grass runs down to us in combed streaks, with drifts of pale violet coneflower, orange butterfly weed
and cream wild indigo. The sun is low on the left under long slate-blue bars of cloud with peach undersides.

Something alive. An eastern meadowlark sits on a stem at the right, yellow with a black band.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: all graze. One slow breath of wind runs through grass and flowers from left to right. The calf takes four
steps to its mother, nudges her twice, turns, walks back and turns again; she lifts her head, chews and lowers it. Then the meadowlark throws its head back and sings once. Eight drops of dew swell and fade, each once.

The face. Plain sunrise sky lies behind the clock and the date; the hills and the bison, drawn again at a smaller size, lie below. Nothing at x 10-54 above row 28 changes.

For the rest of the series.

Text. Day and sunset: TEXT, a prairie-green clock and an oxblood date, dark on pale; every pixel behind it has relative luminance TEXT_MIN_LUMA or more, and SAFE gives each ramp's lowest
safe step. Dusk and night: TEXT_DARK, an ice-blue clock and a wild-rose date, light on dark; TEXT_DARK_MAX_LUMA or less, and SAFE_DARK gives the highest step. Both tables are checked in __main__.

Ramps: listed with their uses below, shadow (0) to full light (10). Light comes from low on the left (SUN).

Helpers to copy:
- Tones: a painting kept as ramp and step, so that light is laid on later in steps (put, dot, sprite, lay); poly (a mask); along (a path); inks (a sprite's legend);
- sky, cloud_bars (long level bars), thunderhead with inner_glow (one towering cloud and the slow light inside it), mist (a bank on its own ramp);
- swell (an open rise of combed grass or wheat), combed (near tufts), wheat_heads, drift (far flowers), bloom with FLOWERS (near ones), stem;
- bluffs (red mesas), boulders, water (with what stands above mirrored in it), far_trees, tree (one near tree);
- bison with BISON, HEADS and the small set, CALF, HERD, LARK; figure with PEOPLE, PICKUP and their inks;
- fence, brick_wall (with lit windows), lamp (the steps a lamp adds);
- uncross (breaks small plus shapes), curve, vn, ease, whole, colours, beat, gust.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tallgrass-bison'
FRAMES, SPEED = 48, 200
META = {"title": "Tallgrass Prairie", "category": "nature",
        "description": "A bison and her rust-red calf graze the flowering tallgrass prairie of Oklahoma at sunrise, dew shining, a meadowlark "
                       "singing on a stem. #oklahoma #bison #pixelart"}
# the series' day and sunset pair, dark on pale: a prairie-green clock and an oxblood date
TEXT = ('#0B3A22', '#6A0E1C')
# the series' dusk and night pair, light on dark: an ice-blue clock and a wild-rose date
TEXT_DARK = ('#D4ECFF', '#FFBCCE')
TEXT_MIN_LUMA, TEXT_DARK_MAX_LUMA = 0.35, 0.085
SAFE = {'ok_sky': 1.7, 'ok_sunset': 1.8, 'ok_dusk': 8.0, 'ok_storm': 6.2, 'ok_mist': 3.0, 'ok_haze': 3.6, 'ok_prairie': 6.2, 'ok_wheat': 5.0,
        'ok_earth': 7.3, 'ok_salt': 3.1, 'ok_pool': 5.7, 'ok_river': 5.8, 'ok_granite': 6.4, 'ok_travertine': 5.2, 'ok_moss': 7.0, 'ok_leaf': 6.9,
        'ok_white': 3.2, 'ok_brick': 7.4, 'ok_wood': 7.2, 'ok_steel': 6.2, 'ok_lamp': 5.7, 'ok_lamplit': 7.1, 'ok_umber': 8.0, 'ok_rust': 6.3,
        'ok_violet': 4.9, 'ok_orange': 5.3, 'ok_gold': 3.9, 'ok_cream': 2.6}
SAFE_DARK = {'ok_sky': None, 'ok_sunset': None, 'ok_dusk': 4.1, 'ok_storm': 2.1, 'ok_mist': None, 'ok_haze': None, 'ok_prairie': 1.9, 'ok_wheat': 1.2,
             'ok_earth': 3.2, 'ok_salt': None, 'ok_pool': 2.2, 'ok_river': 2.0, 'ok_granite': 2.2, 'ok_travertine': 1.4, 'ok_moss': 2.9, 'ok_leaf':
             3.0, 'ok_white': None, 'ok_brick': 3.3, 'ok_wood': 3.6, 'ok_steel': 2.8, 'ok_lamp': 2.6, 'ok_lamplit': 3.5, 'ok_umber': 5.4, 'ok_rust':
             2.3, 'ok_violet': 1.3, 'ok_orange': 0.9, 'ok_gold': 0.5, 'ok_cream': None}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and day sky: slate blue (0-1), soft blue (2-3), lilac (4), peach (5-6), soft gold (7-8), pale gold (9-10)
    'ok_sky': pk.make_ramp(['#587CB2', '#8CAACE', '#C6C0D4', '#F6C0A6', '#FFD090', '#FFEEB8']),
    # sunset sky: soft violet (0-1), lilac (2-3), rose-mauve (4-5), peach (6-7), gold (8), pale gold (9-10)
    'ok_sunset': pk.make_ramp(['#867EC2', '#B09ACE', '#D8A4C2', '#F6AE9C', '#FFCA8C', '#FFEAB2']),
    # dusk and night sky: night blue (0-2), slate indigo (3-4), violet (5-6), rose (7), peach ember (8-10)
    'ok_dusk': pk.make_ramp(['#0B1030', '#19244E', '#33407A', '#625896', '#A66C98', '#E6947A', '#FFCE8C']),
    # storm cloud: ink-slate shade (0-2), slate blue (3-4), lilac-grey (5), mauve (6), rose-peach (7-8), peach-lit top (9-10)
    'ok_storm': pk.make_ramp(['#1C2A4C', '#34486E', '#566C98', '#8C88B0', '#C69CAC', '#F6B898', '#FFE0B4']),
    # mist and far hills: slate (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'ok_mist': pk.make_ramp(['#5670A0', '#7E90BE', '#AAB0D4', '#D2C8DE', '#F2DAD2', '#FFF0D8']),
    # far prairie and fields in morning or evening haze: slate-teal (0-2), sage (3-5), pale sage (6-7), straw light (8-10)
    'ok_haze': pk.make_ramp(['#3E6E84', '#5E9090', '#8AB096', '#BACA9C', '#E6DEAA', '#FFF0C0']),
    # prairie and field green: blue-green shade (0-2), grass (3-5), fresh green (6-7), sun through it (8-10)
    'ok_prairie': pk.make_ramp(['#123A48', '#1B5E48', '#348444', '#70AC42', '#BCCE58', '#F6E896']),
    # ripe wheat and dry grass: plum shade (0-2), bronze (3-4), gold (5-6), pale gold (7-8), cream (9-10)
    'ok_wheat': pk.make_ramp(['#52305A', '#8A5048', '#BE803A', '#E4AC46', '#F8D272', '#FFF2B8']),
    # red earth and red rock: wine shade (0-2), brick red (3-4), red-orange (5-6), apricot (7-8), pale sand (9-10)
    'ok_earth': pk.make_ramp(['#34123C', '#6A2040', '#A63C36', '#D06840', '#EE9E60', '#FFDCA4']),
    # salt flat and shallow water over it: slate-violet (0-2), lilac-blue (3-5), pearl (6), rose cream (7-8), white (9-10)
    'ok_salt': pk.make_ramp(['#4C5A92', '#7A8ABA', '#A8B4D4', '#D6D0DE', '#F6E0D2', '#FFF8E6']),
    # blue-green pool: deep teal (0-2), teal (3-4), clear blue-green (5-6), pale jade (7-8), foam (9-10)
    'ok_pool': pk.make_ramp(['#0A2C44', '#0E5466', '#1C8888', '#52B8A4', '#A6DEC0', '#F2FADC']),
    # river and puddle water: slate ink (0-2), slate blue (3-5), lilac (6), peach shine (7-8), gold (9-10)
    'ok_river': pk.make_ramp(['#1C2850', '#3A5080', '#6A80AC', '#A8A0BE', '#ECBCA4', '#FFE6B4']),
    # granite: violet shade (0-2), mauve-grey (3-4), pink-brown (5-6), warm stone (7-8), cream (9-10)
    'ok_granite': pk.make_ramp(['#2C2648', '#564868', '#866C7C', '#B89086', '#E0BA98', '#FCE8C0']),
    # travertine: slate shade (0-2), grey-brown (3-4), buff (5-6), cream stone (7-8), white water edge (9-10)
    'ok_travertine': pk.make_ramp(['#363450', '#625A6A', '#948678', '#C0AE8C', '#E2D2A6', '#FCF4D0']),
    # moss and mossy rock: blue-black (0-1), dark moss (2-3), moss (4-5), gold-green (6-8), light through it (9-10)
    'ok_moss': pk.make_ramp(['#14263E', '#234A40', '#466E36', '#7E943A', '#BEBC54', '#F2EA94']),
    # woodland leaf and fern: blue shade (0-2), deep leaf (3-4), leaf (5-6), new leaf (7-8), lit edge (9-10)
    'ok_leaf': pk.make_ramp(['#0A263C', '#0F483C', '#1E7040', '#4C9C42', '#9EC850', '#ECEE98']),
    # white-painted concrete, boards and paint: slate-blue shade (0-2), blue-grey (3-5), lilac-white (6), cream (7-10)
    'ok_white': pk.make_ramp(['#44548A', '#7486B4', '#A6B2D0', '#D6D4DE', '#F8E6CE', '#FFF8E4']),
    # terracotta and brick: plum shade (0-2), brick (3-4), terracotta (5-6), warm buff (7-8), cream (9-10)
    'ok_brick': pk.make_ramp(['#2C183C', '#5E2C42', '#944440', '#BE6C50', '#E2A276', '#FEDEAE']),
    # weathered wood, posts, bark: violet-brown (0-2), brown (3-4), grey-tan (5-6), silver board (7-8), cream (9-10)
    'ok_wood': pk.make_ramp(['#22183C', '#46304C', '#70504E', '#9C7A66', '#CEB08E', '#F8E6C0']),
    # painted steel, trucks, boats, grain bins: navy (0-2), slate paint (3-5), pale blue-green (6-7), warm edge (8-10)
    'ok_steel': pk.make_ramp(['#151E40', '#2A4266', '#4A6E8E', '#82A2B0', '#C6D0C4', '#FFF2CC']),
    # lamps, floodlights, lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ok_lamp': pk.make_ramp(['#2C1842', '#6C2E4E', '#B8543E', '#F0923A', '#FFCE64', '#FFF6CC']),
    # ground and grass under a lamp at night: blue dark (0-2), dusky olive (3-4), old gold (5-7), warm light (8-10)
    'ok_lamplit': pk.make_ramp(['#101E40', '#263C50', '#5A5A46', '#A27E42', '#E6B25C', '#FFEAB0']),
    # dark umber coats: near black (0-1), dark umber (2-3), umber (4-5), brown (6), gold rim (7-8), bright rim (9-10)
    'ok_umber': pk.make_ramp(['#140C26', '#2E1C34', '#52302E', '#82502F', '#D8923E', '#FFD88C']),
    # rust coats: wine shade (0-2), rust (3-4), rust-orange (5-6), orange (7-8), pale edge (9-10)
    'ok_rust': pk.make_ramp(['#48183A', '#842C2C', '#C05222', '#EA8034', '#FCB05C', '#FFE0A4']),
    # violet flowers (coneflower, thistle, verbena): plum (0-2), violet (3-5), pale violet (6-7), blush (8-10)
    'ok_violet': pk.make_ramp(['#46286A', '#7C489C', '#B07AC4', '#DAAADC', '#F4D2EA', '#FFF2F2']),
    # orange flowers (butterfly weed, paintbrush): rust (0-2), red-orange (3-4), orange (5-6), amber (7-8), pale (9-10)
    'ok_orange': pk.make_ramp(['#74242C', '#B83C1E', '#EE6418', '#FF9026', '#FFBE4A', '#FFE898']),
    # yellow flowers and a meadowlark's breast: bronze (0-1), ochre (2-3), gold (4-5), yellow (6-8), pale (9-10)
    'ok_gold': pk.make_ramp(['#6A3A28', '#A8641E', '#DC9614', '#FAC820', '#FFE45C', '#FFF6BC']),
    # cream flowers (wild indigo, yucca): olive shade (0-2), straw (3-5), cream (6-8), white (9-10)
    'ok_cream': pk.make_ramp(['#5C6450', '#989468', '#CCC08C', '#F0E2AC', '#FCF2CC', '#FFFCEC']),
    # a drop of dew in the grass: leaf green (0-3), mint (4-6), cool white (7-10)
    'ok_dew': pk.make_ramp(['#348444', '#5CA470', '#90CCA8', '#C4EADC', '#E6FAF8', '#FFFFFF']),
})
FINE = ('ok_sky', 'ok_sunset', 'ok_dusk')          # ramps laid in quarter steps; the others in half steps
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
SUN = (-0.90, -0.44)                  # toward the sun: low on the left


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def along(path):
    """For every pixel: how far along a hand-laid path of (x, row, width) its nearest point lies, how far off it is (minus on the
    left of the way), and the path's width there."""
    P = np.array(path, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.arange(0, at[-1], 0.2)
    x, y, w = (curve(list(zip(at, P[:, i])), s) for i in range(3))
    far = np.hypot(XX[..., None] - x, YY[..., None] - y)
    i = far.argmin(2)
    dx, dy = np.gradient(x), np.gradient(y)
    side = np.sign((XX - x[i]) * -dy[i] + (YY - y[i]) * dx[i])
    return s[i], side * np.take_along_axis(far, i[..., None], 2)[..., 0], w[i], (s, x, y, w)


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




# ---- what is alive. In every sprite the letters j k l m n o p q r s are steps 0 .. 9 of the sprite's own ramp.

def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# the big bison facing left, by hand, without her head: the shaggy cape of the forequarters is the lighter part, the hindquarters small and dark
BISON = ['.........qrrq...............',
         '.......rqpppoq..............',
         '......qppoooooq.............',
         '.....qpoooooonmpq...........',
         '.....qooooooonmmmpqqq.......',
         '....qoooooponnmmmmmmmpqq....',
         '....qoopoooonnmmmmmmmmmmp...',
         '....pooooooonnmlmmmmmmmmmp..',
         '....nooonooonmmlmmmmmmmmmmo.',
         '.....noooonnnmmllmmmmmmmmmo.',
         '.....nonoonnnmlllmmmmmmlmmo.',
         '......nnnnnnmmllllmmmllllmn.',
         '......mnnnnmmllllllllllllln.',
         '.......mnmnmmllllll.lllllllm',
         '........mmmmlkll....kl.lll.m',
         '........lmnmlkk.....kk.lll.l',
         '.........lmlkkk.....kk..ll..',
         '.........lml.kk.....kk..ll..',
         '.........llk.k......k...lk..',
         '.........llk.k......k...lk..']
# her head in four poses, each with the place of its first column and its first row on the body. H horn
HEADS = {
    'graze': (1, 7, ['...nn....',
                     '..pmmnn..',
                     '.pnmHmnn.',
                     '.omlHlmn.',
                     'qnlllHlm.',
                     'onlllklm.',
                     'nmllkkll.',
                     'mmllkkk..',
                     '.mlkkkk..',
                     '.llkkk...',
                     '..kkkk...',
                     '...kk....']),
    'half': (-2, 5, ['......nn...',
                     '....pnmmH..',
                     '...pnmmHmn.',
                     '..pnmllHmm.',
                     '.qnmlllllm.',
                     '.omlllklll.',
                     'qnlllkkkll.',
                     'onllkkkkl..',
                     'mmlkkkkkk..',
                     '.lkk.kkkk..',
                     '......kkk..',
                     '......kk...']),
    'up': (-4, 2, ['......H.....',
                   '.....pH.....',
                   '...qpmnHnn..',
                   '..qnmmmHmmn.',
                   '..pnmllllmm.',
                   '.qnmlklllll.',
                   '.onllllklll.',
                   'qnllllkkkll.',
                   'nmmllkkkkll.',
                   'mllkkkkkkl..',
                   '.lll.kkkkk..',
                   '.....kkkkk..',
                   '......kkk...',
                   '......kk....']),
}
HEADS['chew'] = (-4, 2, HEADS['up'][2][:9] + ['mmllkkkkkl..', 'lll.kkkkkk..', '.l...kkkkk..', '......kkk...', '......kk....'])

# the same bison at the size of the face
BISON_SMALL = ['.......qrrq.............',
               '.....rqppooq............',
               '....qpooooonp...........',
               '...qpoooooonmpqq........',
               '...qooooponnmmmmpqq.....',
               '...pooooonnmmmmmmmmp....',
               '...nooonoonmmlmmmmmmp...',
               '....noooonnmllmmmmmmmo..',
               '....nonnonnmllmmmmmllmo.',
               '.....nnnnnmmlllmmllllmn.',
               '.....mnnnmmllllllllllln.',
               '......mnmmllkk...kllllm.',
               '......lmmmkkk....kl.ll.l',
               '.......lmlkkk....kl.ll..',
               '.......ll.kk.....k..ll..',
               '.......lk.k......k..lk..',
               '.......lk.k......k..lk..']
HEADS_SMALL = {
    'graze': (1, 6, ['..nnn...', '.pmmmmn.', 'pnmHlmn.', 'omlHllm.', 'nmllkll.', 'mmllkkl.', '.mlkkkk.', '.llkkk..', '..kkk...', '...k....']),
    'half': (-2, 4, ['.....nn..', '...pnmmH.', '..pnmmHm.', '.qnmlllm.', '.omllkll.', 'qnllkkkl.', 'onlkkkkl.', 'mlkk.kkk.', '......kk.', '......k..']),
    'up': (-3, 1, ['.....H....', '...qpnHn..', '..qnmmHmn.', '..nmllllm.', '.qnmlkllm.', '.onlllkkl.', 'qnmllkkkl.', 'mmlkkkkkl.', '.ll.kkkk..', '....kkkk..', '....kkk...',
                   '.....k....']),
}
HEADS_SMALL['chew'] = (-3, 1, HEADS_SMALL['up'][2][:7] + ['mllkkkkkl.', 'll..kkkk..', '.l..kkkk..', '....kkk...', '.....k....'])

# the calf facing left: a short deep head, a level back, long pale legs
CALF = {
    'stand': ['..o.........',
              '.qqnq.......',
              'pqjqrqrrqq..',
              'mpqqqqqqqqq.',
              '.l.pqqqqpqqm',
              '....ooooooo.',
              '....po..on..',
              '....o.m.on..',
              '....o.m.o.l.',
              '....o.m.o.l.',
              '....n.l.n.l.'],
    'walk': ['..o.........',
             '.qqnq.......',
             'pqjqrqrrqq..',
             'mpqqqqqqqqq.',
             '.l.pqqqqpqqm',
             '....ooooooo.',
             '....pom.oon.',
             '....o.m.on..',
             '...o..m.o.l.',
             '...o..m.o..l',
             '..n...l.n..l'],
    'nudge': ['...o........',
              '.qqqn.......',
              'pqjqqrqrqq..',
              'mpqqqqqqqqq.',
              '...pqqqqpqqn',
              '....ooooooo.',
              '....po..on..',
              '....o.m.on..',
              '....o.m.on..',
              '....o.m.o.l.',
              '....n.l.n.l.'],
}
CALF_SMALL = {
    'stand': ['..o.......', '.qqnqq....', 'pqjqqrrqq.', 'mpqqqqqqqm', '.l.ppqpppo', '...ooooooo', '...po..on.', '...o.m.ol.', '...o.m.o.l', '...n.l.n.l'],
    'walk': ['..o.......', '.qqnqq....', 'pqjqqrrqq.', 'mpqqqqqqqm', '.l.ppqpppo', '...ooooooo', '...pom.on.', '..o..m.ol.', '..o..m.o.l', '.n..l.n..l'],
    'nudge': ['...o......', '.qqqnq....', 'pqjqqrqqq.', 'mpqqqqqqqn', '...ppqpppo', '...ooooooo', '...po..on.', '...o.m.ol.', '...o.m.o.l', '...n.l.n.l'],
}
# on its way back the calf faces right. These are drawn facing left like the others and laid down turned over: 'lift' and 'swap' are the passing poses (one
# diagonal pair of legs in the air), 'wide' the step between them, 'home' all four down. A hoof on the ground moves one column back in the drawing from pose
# to pose, as the body goes one forward, so it keeps its pixel. 'turn': half way round, its
# face to us and its body cut short
CALF_BACK = {
    'lift': ['....om..nol.', '...o.m...o.l', '...o..m..o.l', '....n.m...ol', '......l...n.'],
    'wide': ['....om..nol.', '...o.m...ol.', '..o...m..lo.', '..o...m..l.o', '.n.....l.l.n'],
    'swap': ['....om..nol.', '...o.m...ol.', '...o.m...ol.', '..o...l..nl.', '..n.......l.'],
    'home': ['....om..nol.', '...o.m...o.l', '...o.m...o.l', '...o.m...o.l', '...n.l...n.l'],
}
CALF_BACK_SMALL = {
    'lift': ['...om..nol.', '..o.m...o.l', '...n.m...ol', '.....l...n.'],
    'wide': ['...om..nol.', '..o..m..lo.', '.o...m..l.o', 'n.....l.l.n'],
    'swap': ['...om..nol.', '..o.m...ol.', '.o...l..nl.', '.n.......l.'],
    'home': ['...om..nol.', '..o.m...o.l', '..o.m...o.l', '..n.l...n.l'],
}
for poses, legs in ((CALF, CALF_BACK), (CALF_SMALL, CALF_BACK_SMALL)):
    wide = len(legs['home'][0])
    poses.update({name: [row.ljust(wide, '.') for row in poses['stand'][:-len(rows)]] + rows for name, rows in legs.items()})
CALF['turn'] = ['n..n....', 'oqrqo...', '.jqqjqq.', '.qrqqpqq', '.qqqqpqq', '.pmmpppm', '..oooooo', '..o.moon', '..o.mo.l', '..o.mo.l', '..n.ln.l']
CALF_SMALL['turn'] = ['n..n...', 'qrqq...', 'jqqjqp.', 'qqqqppp', 'qmmqppm', '.oooooo', '.o.moon', '.o.mo.l', '.o.mo.l', '.n.ln.l']
# the herd on the next rise, in unlike poses: grazing, walking with its head up, seen from behind a little, lying down
HERD = {
    'graze': ['..pp.....',
              '.ponop...',
              'nnonnnpp.',
              'mmmnnnnnm',
              'mm.mnmmnn',
              'mm.m...m.',
              'm..m...m.'],
    'walk': ['...pp....',
             '.onnoop..',
             'onmnnnnp.',
             'nmmnnnnnm',
             '.mmnnmmnn',
             '..mm..m.n',
             '..m...m..'],
    'small': ['..pp...',
              '.onnop.',
              'nmnnnnp',
              'mmmnmnn',
              'm.m..m.',
              '..m..m.'],
    'tiny': ['.op..', 'onnop', 'mmnmn', 'm.m.m', '..m.m'],
    'calf': ['.p...', 'qqqpp', '.pppo', '.n..n'],
}
# the meadowlark facing left on its stem: y yellow, Y yellow in shade, K the black band that runs from its shoulder down across the breast, g bill, w pale brow
LARK = {
    'rest': ['...lkl..',
             'ggykwo..',
             '..yyppo.',
             '..ryKpo.',
             '..KKynpo',
             '..yyyonp',
             '...Yyomn',
             '....l.wm',
             '.......w'],
    'up': ['.g......',
           '..glkl..',
           '..ykwpo.',
           '..ryKpo.',
           '..KKynpo',
           '..yyyonp',
           '...Yyomn',
           '....l.wm',
           '.......w'],
    'sing': ['..g.....',
             'gg.lkl..',
             '..ykwpo.',
             '..ryKpo.',
             '..KKynpo',
             '..yyyonp',
             '...Yyomn',
             '....l.wm',
             '.......w'],
}
LARK_INKS = inks('ok_wood', g=('ok_wood', 4), w=('ok_cream', 8), y=('ok_gold', 7), Y=('ok_gold', 5), r=('ok_gold', 8.4), K=('ok_umber', 0.6), s=('ok_cream', 8))


# ---- the sky

def sky(T, stops, glow=None, ramp='ok_sky'):
    """The sky: stops of (row, step of the ramp); glow: (x, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def cloud_bars(T, bars, ramp='ok_storm', seed=0, sun_x=None):
    """Long clean bars of cloud, far (low) ones first: (from column, to column, row of the flat underside, depth, step of the body). The underside is level, the top swells in
    two or three broad steps, and both ends taper. The row under the sun side is lit: more the nearer it lies to column sun_x."""
    sun_x = (0 if SUN[0] < 0 else N) if sun_x is None else sun_x
    for i, (a, b, row, deep, step) in enumerate(bars):
        u = (XX - a) / (b - a)
        rise = np.clip(np.sin(math.pi * np.clip(u, 0, 1)) * 1.5, 0, 1) * (0.55 + 0.75 * vn(XX, 0 * XX, 9.0, seed + i))
        tall = np.maximum(1, np.round(deep * rise))
        on = (u >= 0) & (u <= 1) & (YY <= row) & (YY > row - tall)
        near = np.exp(-((XX - sun_x) / 34.0) ** 2)
        under = YY > row - np.maximum(1, np.round(tall * 0.34))
        s = step + np.where(under, 0.8 + 3.4 * near, np.where(YY <= row - tall + 1, -0.2, -0.8 + 0.6 * near))
        T.put(on, ramp, whole(np.clip(s, 0, 10), 2))


def thunderhead(T, lobes, base, ramp='ok_storm', sun=SUN, anvil=None, lit=8.6, shade=2.4):
    """One towering cloud in lit and shaded planes. lobes: (x, row, radius) by hand, far and high ones first; base: the row of its flat dark foot. anvil: (from column, to column, top
    row, depth), the flat top that spreads downwind. Each lobe is a ball cut into four flat tones by its angle to the sun, and the whole tower is shaded once more lobe by lobe
    from its sunny flank to its far one, so the lit side stays one plane. Returns the lobe each pixel belongs to (-1 none), for `inner_glow`."""
    owner = np.full((N, N), -1)
    xs = [q[0] for q in lobes]
    mid, half = (min(xs) + max(xs)) / 2, max(4, (max(xs) - min(xs)) / 2 + 4)
    if anvil:
        a, b, top, deep = anvil
        u = (XX - a) / (b - a)
        low = top + deep * np.clip(np.sin(math.pi * np.clip(u, 0, 1)), 0, 1) ** 0.6
        on = (u > 0) & (u < 1) & (YY >= top) & (YY <= np.round(low))
        s = lit - 1.0 + np.where(sun[0] < 0, -1, 1) * (u - 0.5) * 3.2 - 1.6 * (YY - top) / max(1, deep)
        T.put(on, ramp, whole(np.clip(s, 1, 9.6)))
        owner[on] = len(lobes)
    for i, (cx, cy, r) in enumerate(lobes):
        wob = 1 + 0.22 * (vn(XX, YY, 2.4, 60 + i) - 0.5)
        x, y = (XX - cx) / (r * wob), (YY - cy) / (r * 0.9 * wob)
        on = (x * x + y * y <= 1) & (YY <= base)
        side = float(np.clip((cx - mid) / half * np.sign(sun[0]), -1, 1))       # the whole lobe's place: 1 on the sunny flank, -1 on the far one
        top = lit - 3.2 * (1 - side) / 2 - 1.2 * np.clip((cy - base + 8) / 8, 0, 1)
        v = 0.8 * (x * sun[0] + y * (sun[1] - 0.35)) + 0.7 * np.sqrt(np.clip(1 - x * x - y * y, 0, 1)) - 0.38
        s = np.where(v > 0.46, top + 0.6, np.where(v > 0.10, top - 0.8, np.where(v > -0.34, top - 2.4, np.maximum(shade, top - 4.0))))
        T.put(on, ramp, whole(np.clip(s, 0.5, 9.6), 2))
        owner[on] = i
    left, right = min(q[0] - q[2] for q in lobes), max(q[0] + q[2] for q in lobes)
    u = (XX - (left + right) / 2) / ((right - left) / 2 + 3)     # the flat base, a little wider than the tower
    foot = (np.abs(u) < 1) & (YY <= base) & (YY > base - np.round(3.2 * np.clip(1.15 - u ** 2, 0, 1)))
    T.put(foot, ramp, whole(np.clip(shade - 0.4 + 1.8 * np.clip(u * np.sign(sun[0]) - 0.2, 0, 1) + 0.6 * (YY < base - 1.5), 0.5, 9), 2))
    owner[foot] = -1
    return owner


def inner_glow(owner, at, reach, up):
    """The steps a slow light inside a cloud adds, for Tones.lay(lift=, only=('ok_storm',)): whole lobes glow by how near their middle lies to `at`. up: 0 .. 4; change it by 0.8 at
    most from one pose to the next, so the light swells and never flashes."""
    out = np.zeros((N, N))
    for i in range(owner.max() + 1):
        on = owner == i
        if on.any():
            d = math.hypot(XX[on].mean() - at[0], YY[on].mean() - at[1])
            own = np.hypot(XX - at[0], YY - at[1])
            out[on] = (0.7 * math.exp(-(d / reach) ** 2) + 0.3 * np.exp(-(own / reach) ** 2))[on]
    return whole(up * out, 2)


def mist(T, puffs, ramp='ok_mist', lit=7.6, seed=0, share=0.9):
    """A low bank of mist laid as steps of its own ramp (never blended, so it cannot go grey): puffs (x, row, half width, half height), far ones first, pale on
    the crest and lilac below, with a ragged edge where every second pair of pixels lets the ground through."""
    for i, (cx, cy, rx, ry) in enumerate(puffs):
        wob = 1 + 0.5 * (vn(XX, 0 * XX, 5.0, seed + i) - 0.5)
        x, y = (XX - cx) / rx, (YY - cy) / (ry * wob)
        r = x * x + y * y
        ragged = vn(XX * 0.35, YY, 1.0, seed + 9 + i)
        on = (r <= 0.62) | ((r <= 1) & (ragged < share * (1.6 - r)))
        T.put(on, ramp, whole(np.clip(lit - 2.2 * ease((y + 0.7) / 1.3), 0, 10), 2))


# ---- the prairie

def swell(T, line, foot, crest=7.4, low=3.4, ramp='ok_prairie', seed=0, deep=14, comb=1.6, folds=1.5, slope=0.36, long=9.0, thick=1.5):
    """One long open rise under a hand-laid crest (column, row), down to row `foot` (or a line of its own). Sunlit at the crest, it sinks to cool shade `deep` rows below; broad folds run
    down its flank, and the wind combs the grass on it into long bowed streaks. slope: rows a streak falls for each column (minus the other way); long, thick: the size of
    a streak in pixels, larger toward us. Returns the depth of each pixel below the crest."""
    d = YY - np.round(curve(line, XX))
    last = np.round(curve(foot, XX)) if isinstance(foot, (list, tuple)) else foot
    on = (d >= 0) & (YY <= last)
    fold = vn(XX - 1.2 * d * np.sign(slope), d * 0.30, 13.0, seed) - 0.5
    bow = YY - slope * XX + 1.5 * np.sin(XX / 8.0 + seed)
    streak = vn(XX / long, bow / thick, 1.0, seed + 5) - 0.5
    v = np.clip(d / deep, 0, 1) ** 0.8
    s = crest + (low - crest) * v + 2 * folds * fold * np.clip(d / 3, 0.3, 1) + 0.5 * (d < 1)
    T.put(on, ramp, whole(np.clip(whole(s, 1) + whole(comb * streak * np.clip(d / 3, 0.3, 1), 1), 0.6, 9.4), 2))
    return d


def combed(T, tufts, ramp='ok_prairie', light=6.5, dark=2.0, seed=0):
    """Knee-high grass near us, in tufts laid by hand, far ones first: (x, foot row, rows tall, columns its tips bow, blades). Every blade of a tuft leaves one root and bows the same way; the front ones
    are lit, the back ones darker, all of them dark at the root. For ripe wheat use ramp='ok_wheat' and put heads on them with wheat_heads."""
    rnd = np.random.RandomState(seed)
    for x, foot, tall, bow, blades in tufts:
        for b in range(blades):
            u0 = (b + 0.5) / blades
            h = tall * (1 - 0.45 * abs(2 * u0 - 0.9)) * rnd.uniform(0.85, 1.1)
            reach = bow * (0.25 + 1.1 * u0) + (u0 - 0.5) * 2.0
            tone = light - 1.6 * (b % 2) + rnd.uniform(-0.4, 0.4)
            for j in range(int(round(h)) + 1):
                u = j / max(1, h)
                T.dot(x + (u0 - 0.5) * blades * 0.7 + reach * u * u, foot - j, ramp, whole(dark + (tone - dark) * min(1, 1.25 * u)))


def drift(T, ramp, path, half, share, step=6.5, size=1, seed=0, only=('ok_prairie',), tilt=0.10):
    """A drift of far or middle-distance flowers along a hand-laid path of (x, row): many single blooms on a jittered lattice, thick along the path and thinning out to `half`
    rows from it, so it has no edge. size 0: one pixel each; 1: a light pixel over a darker one; 2: three or four pixels."""
    rnd = np.random.RandomState(seed)
    a, b = path[0][0], path[-1][0]
    q = a
    while q < b:
        mid = float(curve(path, q))
        y = -half
        while y <= half:
            px, py = q + rnd.uniform(-0.8, 0.8), mid + y + rnd.uniform(-0.5, 0.5) - tilt * 0
            thick = (1 - (y / half) ** 2) * (0.4 + 1.1 * float(vn(px * 0.6, py * 1.4, 2.0, seed + 3))) * min(1, (q - a) / 4 + 0.3, (b - q) / 4 + 0.3)
            if rnd.uniform() < share * thick:
                ix, iy = int(round(px)), int(round(py))
                if 0 <= ix < N and 0 <= iy < N and T.step[iy, ix] >= 0 and T.names[T.name[iy, ix]] in only + (ramp,):
                    s = step + rnd.choice([-1, 0, 1])
                    T.dot(ix, iy, ramp, s)
                    if size:
                        T.dot(ix, iy + 1, ramp, s - 2.5)
                    if size > 1:
                        T.dot(ix + 1, iy, ramp, s - 1)
                        if rnd.uniform() < 0.5:
                            T.dot(ix + 1, iy - 1, ramp, s + 1)
            y += 1.0 + 0.35 * size
        q += 1.1 + 0.5 * size


# near flowers of the tallgrass prairie, by hand; the letters j .. s are steps 0 .. 9 of the flower's ramp, g G stem and leaf, c C its dark copper heart
FLOWERS = {
    # pale purple coneflower: a copper cone over long drooping petals of unlike length
    'cone': ('ok_violet', ['...Cc...',
                           '..Cccc..',
                           '.qrccqp.',
                           'qqpqppop',
                           'q.qp.p.o',
                           'p.p..o.o',
                           'p..o.o.n',
                           '...g....']),
    'cone_side': ('ok_violet', ['..Cc...',
                                '.rCccp.',
                                'qqpqppo',
                                'q.p.o.o',
                                'p.p..o.',
                                '...g...']),
    'cone_small': ('ok_violet', ['.Cc.', 'qccp', 'qpqo', 'p.o.', '.g..']),
    # butterfly weed: a flat-topped cluster of small stars over narrow leaves
    'weed': ('ok_orange', ['...qr....',
                           '.qrpnqrq.',
                           'qpnqpmpqp',
                           'monpomnom',
                           '..ng.Gn..',
                           '.GG..g.G.']),
    'weed_small': ('ok_orange', ['.qr..', 'qpnqp', 'nopmn', '.Gg..', '..g.G']),
    # cream wild indigo: a leaning raceme, its bells hanging on alternate sides of the stem and larger lower down
    'indigo': ('ok_cream', ['......r.',
                            '.....rg.',
                            '.....grq',
                            '...rqg.p',
                            '..sqgsr.',
                            '..p.grqp',
                            '.srg..o.',
                            '.qpgG...',
                            '..g..G..']),
    'indigo_short': ('ok_cream', ['....r', '...rg', '.rqgr', '.pgsq', 'srg.o', 'qpg..', '.gG..']),
}


def bloom(T, kind, x, foot, flip=False, light=0.0, nod=0, rim=('ok_prairie', 2.4)):
    """One near flower with its last row at `foot`, a soft dark rim round it where it lies on grass or other flowers. nod: pixels the wind leans its upper half."""
    ramp, rows = FLOWERS[kind]
    px = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch != '.':
                px[x + i + (nod if j < 0.6 * len(rows) else 0), foot - len(rows) + 1 + j] = ch
    for a, b in px:
        for q in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
            if q not in px and 0 <= q[0] < N and 0 <= q[1] < N and T.step[q[1], q[0]] >= 0 and px[a, b] not in 'gG':
                T.dot(*q, *rim)
    key = inks(ramp, g=('ok_prairie', 5.4), G=('ok_prairie', 6.6), c=('ok_rust', 3.0), C=('ok_rust', 6.0))
    for (a, b), ch in px.items():
        T.dot(a, b, key[ch][0], key[ch][1] + (light if ch not in 'gGcC' else 0))


def stem(T, pts, ramp='ok_prairie', step=5.5):
    """A thin stem through (x, row) points from its top down, one pixel to a row."""
    for y in range(int(round(pts[0][1])), int(round(pts[-1][1])) + 1):
        T.dot(float(np.interp(y, [p[1] for p in pts], [p[0] for p in pts])), y, ramp, step)


def bison(T, pose, x, foot, body=BISON, heads=HEADS, light=0.0):
    """The big bison with its last row at `foot`; pose: graze, half, up or chew."""
    key = inks('ok_umber', light, H=('ok_wood', 6.2))
    T.sprite(body, x, foot, key)
    hx, hy, rows = heads[pose]
    T.sprite(rows, x + hx, foot - len(body) + hy + len(rows), key)


# ---- for the rest of the series

def wheat_heads(T, line, rows, seed=0, ramp='ok_wheat', light=7.6, lean=1):
    """Ripe wheat near us, rank on rank from far to near below a hand-laid line (column, row): each ear is two or three bright pixels bowed the same way on a dark gap, growing from 1 px far
    off to 3 px near. The ground under it is a swell in ok_wheat."""
    rnd = np.random.RandomState(seed)
    r = 0.0
    while r <= rows:
        t = r / max(1, rows)
        q = -1 + rnd.uniform(0, 2)
        while q < N:
            y = float(curve(line, min(max(q, 0), N - 1))) + r + rnd.uniform(-0.7, 0.7)
            s = light + rnd.choice([-1.4, -0.5, 0.4, 1.2])
            long = 1 + int(round(2 * t))
            for j in range(long):
                T.dot(q + lean * (1 if j == 0 and long > 1 else 0), y + j, ramp, s - 0.7 * j)
            T.dot(q, y + long, ramp, 2.6 - 0.6 * t)
            q += rnd.uniform(1.5, 2.4) + 0.9 * t
        r += 1.5 + 1.8 * t


def bluffs(T, line, foot, beds, ramp='ok_earth', sunny=7.4, shade=3.0, seed=0, buttress=((0, 8), (14, 7), (30, 10), (46, 6))):
    """Red bluffs or mesas: one wall with a flat broken top. line: its skyline (column, row) by hand; foot: the last row (a number or a line); beds: (share of the height 0 .. 1, kind), from the top down,
    kind 'cap' for a pale hard ledge, 'wall' for a sheer band, 'slope' for a talus skirt that fans out, each ending at that share. buttress: (middle column, half width) of the ribs that stand
    forward, unlike in width: each is lit toward the sun and shaded behind. A bed keeps one level across them all."""
    top = np.round(np.interp(XX, *zip(*line)) + 0.8 * (vn(XX, 0 * XX, 3.0, seed) - 0.5))
    low = curve(foot, XX) if isinstance(foot, (list, tuple)) else np.full((N, N), float(foot))
    high = min(r for _, r in line)
    on = (YY >= top) & (YY <= low)
    level = np.clip((YY - high) / np.maximum(1, low - high), 0, 1) + 0.03 * (vn(XX, YY, 6.0, seed + 1) - 0.5)
    side = np.full((N, N), 0.9)
    near = np.full((N, N), 99.0)
    for x, half in buttress:
        u = (XX - x) / (half * (0.7 + 0.8 * level))
        take = np.abs(u) < near
        near, side = np.where(take, np.abs(u), near), np.where(take, u, side)
    face = side * np.sign(SUN[0])                              # plus on the sunny side of a rib
    lit = np.where(face > 0.25, sunny, np.where(face > -0.15, (sunny + shade) / 2, shade))
    last = 0.0
    for share, kind in beds:
        band = on & (level >= last) & (level <= share)
        if kind == 'cap':
            s = lit + 0.5 + 0.6 * (vn(XX, 0 * XX, 3.0, seed + 9) > 0.5)
        elif kind == 'wall':
            s = lit + 1.0 * (_hash(np.floor(XX / 2.2 + 0.2 * YY), 0, seed + 3) - 0.5) - 0.4
        else:
            s = (lit + shade + 1.2) / 2 + 1.0 * np.clip(face * 1.4, -1, 1) - 0.6 + 1.6 * (vn(XX - 0.8 * np.sign(side) * (YY - high), YY * 0.4, 2.4, seed + 5) - 0.5) + 0.8 * (level - last)
        T.put(band, ramp, whole(np.clip(s, 0.8, 9.6), 1))
        last = share


def water(T, top, foot, src, ramp='ok_river', squash=1.0, dim=0.8, base=4.6, seed=3, broken=True):
    """Still or slow water between two rows or lines (column, row), with the picture above mirrored in it along the water's own ramp, so that green and gold never turn khaki. src: the image
    above, already painted; dim: how much of the mirrored light is kept; base: the step of plain water. Rows slip in pairs, more toward us, where broken is True."""
    a = np.round(curve(top, XX)) if isinstance(top, (list, tuple)) else np.full((N, N), float(top))
    b = np.round(curve(foot, XX)) if isinstance(foot, (list, tuple)) else np.full((N, N), float(foot))
    on = (YY >= a) & (YY <= b)
    d = YY - a
    up = np.clip(a - 1 - d * squash, 0, N - 1).astype(int)
    slip = np.round(1.6 * np.clip(d / 12, 0, 1) * np.sin(np.floor(YY / 2) * 2.4 + seed)) if broken else 0
    col = np.clip(XX + slip, 0, N - 1).astype(int)
    g = (src @ np.array([0.299, 0.587, 0.114]))[up, col] / 255
    s = base + dim * 10 * (g - 0.5) + 0.7 * (vn(XX * 0.22, YY, 1.1, seed) - 0.5)
    T.put(on, ramp, whole(np.clip(s, 0.4, 9.6), 2))
    T.put(on & (d < 1), ramp, whole(np.clip(s - 1.4, 0.4, 9), 2))


def far_trees(T, line, tall, step=2.6, seed=0, gap=3.4, ramp='ok_leaf'):
    """A dark line of rounded far trees along a ground line (column, row): one joined mass, its humps unlike in height and width, lit a little on the sun's side."""
    rnd = np.random.RandomState(seed)
    x = line[0][0]
    while x <= line[-1][0]:
        h, w = tall * rnd.uniform(0.6, 1.1), gap * rnd.uniform(0.7, 1.2)
        f = float(np.interp(x, *zip(*line)))
        on = (np.hypot((XX - x) / w, (YY - f) / h) <= 1) & (YY <= np.round(np.interp(XX, *zip(*line)))) & (XX >= line[0][0] - 1) & (XX <= line[-1][0] + 1)
        T.put(on, ramp, whole(np.clip(step + 0.8 * np.sign(SUN[0]) * (XX - x) / w + 0.7 * (YY < f - 0.6 * h), 0.4, 8), 2))
        x += gap * rnd.uniform(0.6, 1.3)


def tree(T, x, foot, limbs, crowns, ramp='ok_leaf', step=4.6, seed=0):
    """One near cottonwood or oak. limbs: lines of (x, row, width) points, the trunk first; crowns: (x, row, half width, half height), far ones first, laid by hand at unlike heights with sky between. Every crown is
    a ragged mass of 2 px leaf clumps, lit toward the sun; the whole tree is then shaded as one round form."""
    for path in limbs:
        _, d, w, _ = along([(x + a, foot + b, c) for a, b, c in path])
        T.put(np.abs(d) <= w / 2, 'ok_wood', whole(np.clip(3.4 - 1.6 * np.sign(d) * np.sign(SUN[0]) * (np.abs(d) > 0.2 * w), 1, 8)))
    left, right = min(c[0] - c[2] for c in crowns), max(c[0] + c[2] for c in crowns)
    for i, (a, b, rx, ry) in enumerate(crowns):
        ux, uy = (XX - x - a) / rx, (YY - foot - b) / ry
        on = np.hypot(ux, uy) < 0.82 + 0.7 * (vn(XX, YY, 1.7, seed + i) - 0.5)
        form = (XX - x - (left + right) / 2) / max(1, (right - left) / 2)
        s = step + 1.7 * (ux * SUN[0] + uy * SUN[1]) + 0.9 * form * SUN[0] + 2.2 * (vn(XX, YY, 1.5, seed + 40 + i) - 0.5)
        T.put(on, ramp, whole(np.clip(s, 0.8, 9)))


def boulders(T, rocks, ramp='ok_granite', light=0.0):
    """Worn boulders, far ones first: (x, row of the middle, half width, half height, lean, step). Squarish rounded solids lit from the sun's side, one tone to a plane, with a slanting crack in
    the larger ones."""
    for i, (cx, cy, rx, ry, lean, step) in enumerate(rocks):
        x, y = (XX - cx - lean * (YY - cy)) / rx, (YY - cy) / ry
        r = np.abs(x) ** 2.8 + np.abs(y) ** 2.6
        on = r <= 0.94 + 0.14 * vn(XX, YY, 2.0, i)
        s = step + light + np.where(x * SUN[0] + y * SUN[1] * 1.6 > 0.42, 2.0, np.where(x * SUN[0] + y * SUN[1] > -0.12, 0.4, -1.8)) + 0.8 * (vn(XX, YY, 2.4, 40 + i) > 0.62)
        T.put(on, ramp, whole(np.clip(s, 0.4, 9.6)))
        if rx > 5:
            T.put(on & (np.abs(x - 0.2 - 0.4 * y) < 0.5 / rx) & (y > -0.75) & (y < 0.4), ramp, whole(np.clip(s - 2.2, 0.4, 9)))


def lamp(x, y, reach, up, flat=0.5):
    """The steps one lamp or floodlight adds round (x, y), for Tones.lay(lift=): bright for a fifth of its reach, then fading; flat: the pool's height over its width (1 on a wall, 0.4 on the ground).
    Lay it on ok_lamplit, ok_earth, ok_wood, ok_brick, ok_granite, ok_travertine or ok_white, never on the sky or on ok_prairie and ok_leaf, which turn lime."""
    r = np.hypot((XX - x) / reach, (YY - y) / (reach * flat))
    return whole(up * (1 - ease((r - 0.2) / 0.8)), 2)


def fence(T, line, posts, high=5, wires=(1, 3), ramp='ok_wood', step=3.4):
    """A ranch fence along a ground line (column, row): posts at hand-set columns, leaning by turns, each topped by the upper wire so that nothing crosses; the second wire stops one pixel
    short of every post. Give posts unlike gaps that close up into the distance."""
    ground = {x: float(np.interp(x, *zip(*line))) for x in range(N)}
    for i, x in enumerate(posts):
        for j in range(high):
            T.dot(x + (0.6 if i % 2 else 0) * (j > high / 2), ground[min(N - 1, max(0, x))] - j, ramp, step + 2.0 * (j == high - 1))
    for x in range(posts[0], posts[-1] + 1):
        if 0 <= x < N:
            T.dot(x, ground[x] - high + wires[0], ramp, step + 1.2)
            if min(abs(x - q) for q in posts) > 1:
                T.dot(x, ground[x] - high + wires[1], ramp, step + 0.4)


def brick_wall(T, x0, x1, top, foot, windows=(), ramp='ok_brick', step=4.0, seed=0, lit='ok_lamp'):
    """A brick front: a tone to each 4 x 2 px brick, courses shifted, no joints drawn; a stone course on top and a shaded foot. windows: (column, row, wide, tall, step of the light or None for a dark
    one); every one gets a pale sill, a shaded head and one slanting tone, never a cross of bars. Give them unlike sizes, heights and gaps, so that no two make eyes."""
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot)
    row = np.floor((YY - top) / 2)
    b = np.floor((XX + 2 * (row % 2)) / 4)
    T.put(on, ramp, whole(step + 1.5 * (_hash(b, row, seed) - 0.5) - 0.8 * np.clip((YY - foot + 5) / 5, 0, 1), 2))
    T.put(on & (YY < top + 1), 'ok_travertine', step + 1.6)
    for x, y, w, h, s in windows:
        hole = (XX >= x) & (XX < x + w) & (YY >= y) & (YY < y + h)
        if s is None:
            T.put(hole, 'ok_river', whole(1.6 + 1.4 * (XX - x + YY - y < 0.5 * (w + h) - 1)))
        else:
            T.put(hole, lit, whole(s - 1.2 * (YY == y) - 0.8 * (XX - x + y - YY > 0.4 * w)))
        T.put((XX >= x - 1) & (XX <= x + w) & (YY == y + h), 'ok_travertine', step + 1.2)


# small plain people of today: h hair, s skin, c coat, d the coat's shade, t near leg, q far leg. Standing, walking, seen from behind, pointing
PEOPLE = {'stand': ['.hh', '.sh', '.cd', '.cd', '.cs', '.tq', '.tq', '.tq'],
          'walk': ['.hh.', '.sh.', '.cd.', 'scd.', '.cd.', '.tq.', '.t.q', 't..q'],
          'behind': ['hh', 'hh', 'dc', 'dc', 'dc', 'tq', 'tq', 'tq'],
          'far': ['h.', 's.', 'cd', 'cd', 'tq', 'tq']}
PEOPLE_INK = [dict(h='#3C2430', s='#D8946C', c='#3C88A0', d='#28587C', t='#2C3458', q='#444C70'), dict(h='#7C4630', s='#F0B48C', c='#D86848', d='#98404C', t='#3C4468', q='#54587C'),
              dict(h='#241C30', s='#8C5440', c='#E8C478', d='#B48454', t='#40344C', q='#5C4C60')]
# a plain pickup of no make, side on, facing left, and a small far one: b body, l lit edge, d body in shade, g glass, v its pale edge, k tyres, x hub, o lamp
PICKUP = {'near': ['....lllll.......',
                   '...lvgglgb......',
                   '...vgggbgbb.....',
                   'lllllllblbllllll',
                   'obbbbbbbbdbbbbbb',
                   'bbkkbbbbddbkkbbd',
                   'ddkxkddddddkxkd.',
                   '..kkk.....kkk...'],
          'far': ['..lll...', '.lvgb...', 'llbbblll', 'obbbbbbd', '.kk..kk.']}
PICKUP_INK = dict(b='#4C88A0', l='#B4D4CC', d='#2C5474', g='#24385C', v='#7CA0B8', k='#1C1830', x='#8890A4', o='#FFE4A0')


def figure(im, rows, x, foot, ink, flip=False):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.0), (8, 2.4), (15, 4.4), (21, 6.2), (27, 8.0)], glow=(2, 27, 30, 2.0, 0.42), sun=(3.5, 27, 4.3),
        bars=[(26, 66, 20, 2, 5.4), (-8, 30, 15, 3, 5.0), (20, 70, 12, 4, 4.4), (-6, 40, 6, 4, 3.8), (34, 70, 4, 3, 3.6)],
        far=dict(line=[(0, 29), (14, 27.4), (30, 28.6), (40, 30), (52, 28.4), (64, 27)], foot=44, crest=6.4, low=4.0, deep=8, seed=2, slope=0.3, long=8, thick=1.0, ramp='ok_haze', comb=1.0, folds=0.8),
        trees=[(32, 31.0, 1.5), (34.5, 31.8, 2.0), (37, 32.8, 2.6), (39.6, 33.8, 2.6)],
        mid=dict(line=[(0, 35), (24, 36), (36, 36), (44, 33.6), (54, 31), (64, 29.6)], foot=52, seed=3, slope=0.5, long=7, thick=1.2, crest=7.6, low=3.0, deep=8),
        mist=[(29, 34.6, 5, 2.0), (36, 35.6, 5, 1.7), (33, 36.4, 8, 1.4)],
        herd=[('graze', 40, 34, False), ('calf', 51, 36, False), ('small', 51, 32, True), ('tiny', 59, 30, False)],
        near=dict(line=[(0, 34.6), (12, 34), (26, 35), (40, 39), (52, 43.4), (64, 46.4)], foot=64, seed=7, deep=22, slope=0.34, long=11, thick=1.9, crest=7.2, low=1.8),
        shade=[(21, 43, 16, 1.6), (27, 44, 12, 1.5)],
        drifts=[dict(ramp='ok_violet', path=[(26, 45), (38, 49), (52, 51), (64, 53)], half=2.4, share=0.62, size=0, seed=2, step=6),
                dict(ramp='ok_orange', path=[(-2, 45), (12, 46.4), (24, 48.5), (33, 51)], half=2.2, share=0.6, size=1, seed=4),
                dict(ramp='ok_cream', path=[(40, 54), (50, 55), (64, 57)], half=2, share=0.5, size=1, seed=5),
                dict(ramp='ok_violet', path=[(-2, 50), (10, 51), (24, 54)], half=2, share=0.5, size=1, seed=8, step=6)],
        tufts=[(-1, 62, 9, 4, 4), (19, 60, 8, 5, 4), (26, 64, 9, 4, 4), (37, 62, 8, 4, 4), (50, 63, 9, 4, 4), (8, 66, 8, 4, 4), (44, 66, 8, 4, 4), (59, 66, 9, 3, 4), (32, 67, 8, 3, 4), (17, 67, 8, 3, 4)],
        blooms=[('cone_small', 0, 55, 0), ('cone_small', 15, 56, 1), ('cone', 3, 61, 0), ('cone_side', 11, 64, 1), ('indigo_short', 22, 58, 0), ('indigo', 26, 64, 0),
                ('weed_small', 36, 58, 0), ('weed', 42, 63, 0), ('weed_small', 51, 60, 1)],
        cow=(5, 42), calf=(36, 45), lark=(54, 45), stem=[(57, 46), (59, 64)],
        dew=[(8, 57, 3), (20, 62, 12), (33, 59, 20), (40, 60, 7), (48, 57, 26), (24, 50, 16), (61, 58, 1), (12, 49, 24)]),
    False: dict(
        sky=[(0, 1.75), (12, 2.0), (20, 2.75), (25, 4.2), (29, 6.0), (34, 8.0)], glow=(2, 33, 26, 1.8, 0.36), sun=(3.5, 33, 4.1),
        bars=[(44, 70, 27, 2, 5.6), (-8, 12, 24, 2, 5.4)],
        far=dict(line=[(0, 35), (14, 33.4), (30, 34.4), (40, 35.6), (52, 34.2), (64, 33)], foot=48, crest=6.4, low=4.0, deep=7, seed=2, slope=0.3, long=8, thick=1.0, ramp='ok_haze', comb=1.0, folds=0.8),
        trees=[(29, 36.2, 1.4), (31.4, 37, 2.0), (33.8, 37.8, 2.4), (36.2, 38.6, 2.4)],
        mid=dict(line=[(0, 40), (24, 41), (34, 41), (42, 38), (54, 35.6), (64, 35)], foot=56, seed=3, slope=0.5, long=7, thick=1.2, crest=7.6, low=3.0, deep=8),
        mist=[(28, 39.8, 4, 1.8), (34, 40.8, 5, 1.6), (31, 41.4, 7, 1.2)],
        herd=[('graze', 40, 39, False), ('calf', 49, 42, True), ('small', 50, 37, True), ('tiny', 59, 35, False)],
        near=dict(line=[(0, 39.6), (12, 39), (26, 40), (40, 43.4), (52, 47), (64, 50)], foot=64, seed=7, deep=19, slope=0.34, long=11, thick=1.9, crest=7.2, low=1.8),
        shade=[(20, 48, 13, 1.5), (26, 49, 10, 1.4)],
        drifts=[dict(ramp='ok_violet', path=[(28, 50), (38, 53), (52, 55), (64, 57)], half=2.2, share=0.62, size=0, seed=2, step=6),
                dict(ramp='ok_orange', path=[(-2, 49), (12, 50), (24, 52), (31, 54)], half=2.0, share=0.6, size=1, seed=4),
                dict(ramp='ok_violet', path=[(-2, 54), (10, 55), (24, 57)], half=1.8, share=0.5, size=1, seed=8, step=6)],
        tufts=[(-1, 64, 8, 4, 4), (19, 63, 7, 4, 4), (26, 66, 8, 4, 4), (37, 64, 7, 4, 4), (50, 65, 8, 4, 4), (8, 67, 7, 4, 4), (44, 67, 7, 4, 4), (59, 67, 8, 3, 4)],
        blooms=[('cone_small', 14, 59, 1), ('cone', 2, 63, 0), ('cone_side', 12, 66, 1), ('indigo', 25, 65, 0), ('weed_small', 36, 60, 0), ('weed', 43, 64, 0)],
        cow=(7, 47), calf=(35, 48), lark=(55, 45), stem=[(58, 46), (60, 64)],
        dew=[(9, 59, 3), (20, 62, 12), (34, 61, 20), (40, 61, 7), (53, 58, 26), (22, 54, 16), (62, 60, 1), (12, 53, 24)]),
}
_STILL = {}


def gust(p, x):
    """How strong the one breath of wind is at column x at pose p, 0 .. 1: a soft swell that runs through the grass from left to right once a loop."""
    return np.cos(np.clip((x + 24 - 5.6 * (p - 2)) / 22, -1, 1) * math.pi / 2) ** 2


# the calf at each pose: (columns toward its mother, its drawing): four steps to her, two nudges, a turn, back in two long steps, and a turn
CALF_WAY = {5: (1, 'walk'), 6: (2, 'stand'), 7: (3, 'walk'), 8: (4, 'stand'), 9: (4, 'nudge'), 10: (5, 'nudge'), 11: (4, 'nudge'), 12: (4, 'stand'), 13: (5, 'nudge'), 14: (5, 'nudge'),
            15: (4, 'stand'), 16: (4, 'stand'), 17: (4, 'turn'), 18: (3, 'lift'), 19: (2, 'wide'), 20: (1, 'swap'), 21: (0, 'home'), 22: (0, 'home'), 23: (0, 'turn back')}
COW_WAY = {12: 'half', 13: 'up', 14: 'up', 15: 'chew', 16: 'up', 17: 'chew', 18: 'up', 19: 'chew', 20: 'up', 21: 'up', 22: 'half'}
LARK_WAY = {23: 'up', 24: 'sing', 25: 'sing', 26: 'sing', 27: 'sing', 28: 'up'}


def still(art):
    """The parts that never move: the land behind the animals, the swell they stand on, and the grass that stands in front of their feet."""
    if art in _STILL:
        return _STILL[art]
    P, A, B = PLAN[art], Tones(), Tones()
    sky(A, P['sky'], P['glow'])
    cloud_bars(A, P['bars'])
    x, y, r = P['sun']
    A.put(np.hypot(XX - x, YY - y) <= r, 'ok_sky', 10)
    swell(A, **P['far'])
    for x, f, h in P['trees']:
        A.put((np.hypot((XX - x) / 2.2, (YY - f) / h) <= 1) & (YY <= f), 'ok_leaf', whole(3.4 - 0.8 * (XX > x) + 0.8 * (YY < f - h + 1.2), 2))
    swell(A, **P['mid'])
    for kind, x, f, flip in P['herd']:
        A.sprite(HERD[kind], x, f, inks('ok_rust' if kind == 'calf' else 'ok_umber', 0.0 if kind == 'calf' else 0.4), flip=flip)
    mist(A, P['mist'])
    swell(B, **P['near'])
    for x, y, rx, ry in P['shade']:                         # the long shadow of the big bison, away from the sun
        B.put(np.hypot((XX - x) / rx, (YY - y) / ry) < 0.75 + 0.5 * vn(XX, YY, 2.4, 9), 'ok_prairie', 3)
    for d in P['drifts']:
        drift(B, **d)
    uncross(B, 9)
    front = (vn(XX, 0 * XX, 1.2, 5) * 2.2)                  # how many rows of grass stand before a foot, by panel column
    _STILL[art] = A, B, front
    return _STILL[art]


_NEAR = {}


def flowers(art, nod):
    """The near grass and flowers, each bloom leaning as `nod` says."""
    if (art, nod) not in _NEAR:
        P, F = PLAN[art], Tones()
        F.step, F.name, F.names = still(art)[1].step.copy(), still(art)[1].name.copy(), list(still(art)[1].names)
        own = F.step.copy(), F.name.copy()
        combed(F, P['tufts'], seed=3)
        for (kind, x, foot, flip), lean in zip(P['blooms'], nod):
            bloom(F, kind, x, foot, flip, nod=lean)
        uncross(F, 9)
        F.step[(F.step == own[0]) & (F.name == own[1])] = -1  # only what stands in front
        F.name[F.step < 0] = -1
        _NEAR[art, nod] = F
    return _NEAR[art, nod]


def frame_at(p, art):
    P = PLAN[art]
    A, B, front = still(art)
    body, heads, calf = (BISON, HEADS, CALF) if art else (BISON_SMALL, HEADS_SMALL, CALF_SMALL)
    im = np.zeros((N, N, 3))
    breeze = gust(p, XX)
    A.lay(im, 0.9 * gust(p, XX - 8), ('ok_prairie',))
    B.lay(im, 1.2 * breeze)
    C = Tones()
    go, pose = CALF_WAY.get(p, (0, 'stand'))
    x, f = P['calf']
    C.put(np.hypot((XX - x - 7 + go) / 7, (YY - f - 0.6) / 1.2) < 1, 'ok_prairie', 3)
    aside = 0 if pose in ('stand', 'walk', 'nudge') else 3 if art else 1       # so that it turns over its own hooves
    C.sprite(calf[pose.split()[0]], x - go + aside, f, inks('ok_rust', -0.8), flip=pose in CALF_BACK or pose == 'turn back')
    bison(C, COW_WAY.get(p, 'graze'), *P['cow'], body, heads)
    for foot, coat in ((P['cow'][1], 'ok_umber'), (f, 'ok_rust')):   # blades in front of the hooves
        own = (C.name == C.index(coat)) & (YY > foot - (np.round(front) if coat == 'ok_umber' else np.minimum(1, np.round(front)))) & (YY <= foot)
        C.step[own], C.name[own] = 5.5, C.index('ok_prairie')
    C.lay(im)
    stem_ = Tones()
    stem(stem_, P['stem'])
    stem_.sprite(LARK[LARK_WAY.get(p, 'rest')], *P['lark'], LARK_INKS)
    stem_.lay(im)
    nod = tuple(1 if gust(p, q[1] + 2.0) > 0.5 else 0 for q in P['blooms'])
    flowers(art, nod).lay(im, 1.0 * breeze, ('ok_prairie',))
    for x, y, at in P['dew']:                               # each drop swells and fades once a loop
        u = ((p - at + BEATS / 2) % BEATS) - BEATS / 2
        a = math.cos(min(1, abs(u) / 7.0) * math.pi / 2) ** 2
        if a > 0.05:
            im[y, x] = colours('ok_dew', np.array(2 + 7.5 * round(a * 5) / 5))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'prairie')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}),
                        (TEXT_DARK, {n: range(round(v * 10) + 1) for n, v in SAFE_DARK.items() if v is not None})):
        assert min([pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r] or [9]) >= 4.6
    skies = {'sunrise': [(y, pk.shade('ok_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
