"""On a Stick: a bright food stall at a fair on a late-summer night, for the Minnesota series on a 64x64 LED panel.

The picture: a stall under a pink and cream awning with a tube of teal neon along its hem. Six foods on sticks stand in a row at the front of the counter: a corn dog with a wavy line of mustard, a pickle, a cob of corn in its pulled-back husk, a frozen banana dipped in chocolate with sprinkles, a candy apple with its stick up, and a skewer of strawberries. Behind them the cook works at a steel fryer and a pot of mustard; at the end of the counter stand a woman, a child with spun sugar and an older man, with a lit big wheel behind them. Nothing is lettered: the menu board shows two foods, the sign is a plain arrow.

Scale: people are drawn at 16 to 17 px to the metre (the grown-ups 28 px, the child 19 px). The food on the rack is nearest to us and is drawn far larger than life, 12 to 15 px with its stick, because it is the subject; the corn dogs in people's hands are 8 px.

The story, once a loop: the cook lifts a corn dog out of the oil in a puff of steam, lets it drip, dips it in the mustard and hands it over; the woman bites and smiles; he lowers the next one into the oil, and it comes up as the loop closes. She has finished hers by then. The wheel turns three cabins on, and the cabins repeat their three colours, so every light ends where one like it began. Its lights never blink.

The face: the same stall, people and food under a plain night sky, the wheel smaller in the right-hand column; nothing changes at columns 10 to 54 above row 28.

The ramps mn_* without `fair` and the helpers down to `inks` are the series opener's (boundary_waters_portage.py); the mn_fair_* ramps are this design's own."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fair-food-on-a-stick'
FRAMES, SPEED = 48, 200
META = {"title": "On a Stick", "category": "creative",
        "description": "A bright stall at a fair on a late-summer night sells everything on a stick: a cook lifts a corn dog from the fryer and hands it over while a lit wheel turns behind. #minnesota #fairfood #pixelart"}
# the series' light pair, for dusk and night: a clock in birch white and a date in fair-light pink
TEXT = ('#FFFAEC', '#FFC2DC')

pk.register_ramps({
    # ---- the series' (boundary_waters_portage.py)
    # corn on the cob: brown (0-1), amber (2-3), corn yellow (4-6), butter (7-8), shine (9-10)
    'mn_corn': pk.make_ramp(['#6A3640', '#C07A2C', '#F4B42C', '#FFD54E', '#FFEC96', '#FFFCE0']),
    # corn husk and silk: deep green (0-1), green (2-3), husk green (4-5), pale green (6-7), silk cream (8-10)
    'mn_husk': pk.make_ramp(['#1E4C44', '#48803E', '#86B04C', '#BED47A', '#E8EAB0', '#FFFCE0']),
    # bridge steel, silver grey: ink blue (0-1), blue slate (2-3), steel (4-5), silver (6-7), pale (8-10)
    'mn_steel': pk.make_ramp(['#142040', '#304468', '#5C7494', '#94A8BC', '#CCD6DC', '#FAF6EA']),
    # porch boards, docks, logs: plum (0-1), brown (2-3), pine wood (4-5), honey (6-7), pale (8-10)
    'mn_wood': pk.make_ramp(['#2A1C3C', '#5C3C46', '#966648', '#CC9658', '#F2C884', '#FFEEC6']),
    # canvas packs, tents, hats of straw: violet brown (0-1), brown (2-3), tan (4-5), canvas (6-7), cream (8-10)
    'mn_canvas': pk.make_ramp(['#46345A', '#7E5E60', '#B8906A', '#E4C084', '#FBE4B0', '#FFFAE0']),
    # white paint, boats, aprons: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mn_white': pk.make_ramp(['#4C68A4', '#8AA2CC', '#C4D0E2', '#EEEAE2', '#FFF8E8', '#FFFFFA']),
    # roofs, iron, boots, tyres: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'mn_iron': pk.make_ramp(['#0A0E28', '#1E2A46', '#3C4C68', '#70829A', '#B2BEC8', '#F2EEE0']),
    # fair-light pink: plum violet (0-2), magenta (3-5), pink (6-7), pale pink (8), white pink (9-10)
    'mn_pink': pk.make_ramp(['#301450', '#7A1E78', '#DC3A98', '#FF74B4', '#FFB4D4', '#FFF0F6']),
    # fair-light teal: ink blue (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), pale (8-10)
    'mn_teal': pk.make_ramp(['#101C50', '#14587C', '#1CA0A4', '#4CDCC8', '#AAF6E0', '#F4FFF8']),
    # fair-light yellow: plum (0-1), bronze (2-3), amber (4-5), lemon (6-7), pale (8-10)
    'mn_yellow': pk.make_ramp(['#3A1C50', '#8C4A48', '#DC9030', '#FFCC3C', '#FFE98A', '#FFFCDC']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'mn_skin': pk.make_ramp(['#381A2E', '#6E3C34', '#A66A46', '#D69A6A', '#F4C69C', '#FFEAD6']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'mn_hair': pk.make_ramp(['#0C0A20', '#26182E', '#4E3038', '#805444', '#B8865E', '#E8C294']),
    # grey hair: slate (0-2), grey (3-5), silver (6-8), white (9-10)
    'mn_grey_hair': pk.make_ramp(['#3C4058', '#686C82', '#989CAC', '#C4C8D0', '#E6E8E8', '#FFFEF8']),
    # the green canoe, green paint and green cloth: ink green (0-1), deep green (2-3), green (4-5), leaf green (6-7), sunlit (8-10)
    'mn_canoe': pk.make_ramp(['#0A2A34', '#0F5440', '#1E8A48', '#58BC54', '#B2E278', '#F4FCC8']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'mn_red_cloth': pk.make_ramp(['#3C1240', '#8A1E40', '#D03C3C', '#F46A4E', '#FFA884', '#FFE2CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'mn_blue_cloth': pk.make_ramp(['#121C4C', '#25447E', '#4474AE', '#7CA8D4', '#BAD6EC', '#F8F8F2']),
    # orange life jackets and cloth: wine (0-1), red orange (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'mn_orange_cloth': pk.make_ramp(['#481840', '#A4382E', '#F06A28', '#FF9E48', '#FFCC90', '#FFF2DA']),
    # violet cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'mn_violet_cloth': pk.make_ramp(['#241A56', '#4E3484', '#8258B0', '#B692D4', '#E2CAEC', '#FFF6FA']),
    # ---- this stall's own
    # late-summer night over a lit fairground: ink violet (0-1), blue violet (2-4), violet (5-6), lilac rose (7-8), peach (9-10)
    'mn_fair_sky': pk.make_ramp(['#141448', '#262678', '#4640A0', '#7A58BC', '#C088C8', '#FFC8B8']),
    # trodden fairground in lamp light: night violet (0-1), plum (2-3), rose brown (4-5), amber (6-7), cream (8-10)
    'mn_fair_ground': pk.make_ramp(['#1C1A50', '#3C2C70', '#74487C', '#B86C68', '#F0A85C', '#FFE0A0']),
    # fried batter: plum brown (0-1), rust (2-3), golden brown (4-5), gold (6-7), pale crumb (8-10)
    'mn_fair_crust': pk.make_ramp(['#4E2034', '#8C3C2C', '#BE6424', '#E8923A', '#FFD27C', '#FFF2C4']),
    # chocolate: ink plum (0-1), dark (2-3), milk (4-5), shine (6-10)
    'mn_fair_choc': pk.make_ramp(['#1C0C28', '#40202E', '#6C3832', '#9C6048', '#D4A480', '#FFE8D0']),
    # pickle: blue green (0-1), deep green (2-3), green (4-5), yellow green (6-7), pale (8-10)
    'mn_fair_pickle': pk.make_ramp(['#0A2C34', '#145434', '#2E8236', '#70B03C', '#BCDC68', '#F4FCC0']),
    # candy glaze and strawberries: wine (0-1), crimson (2-3), red (4-5), bright red (6-7), shine (8-10)
    'mn_fair_candy': pk.make_ramp(['#440A34', '#94103C', '#DC2038', '#FF5048', '#FFA494', '#FFF4EC']),
    # steam before the teal wall: the wall's teal (0), pale teal (3-5), pearl (6-8), warm white (9-10)
    'mn_fair_steam': pk.make_ramp(['#1CA0A4', '#4EB8B6', '#86D0C8', '#B8E4DA', '#E6F4EA', '#FFFDF4']),
})
FINE = ('mn_fair_sky',)          # laid in quarter steps; the others in half steps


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


# ---- the sky, the ride and the ground

def sky(T, stops, ramp='mn_fair_sky'):
    """The night sky: stops of (row, step of the ramp), laid in quarter steps."""
    T.put(YY < N, ramp, whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4))


CABINS = (('mn_pink', 6.4), ('mn_teal', 6.0), ('mn_yellow', 6.4))     # the lights of three neighbouring cabins; the cabins repeat them round the wheel


def wheel(im, hub, reach, p, legs, small=False):
    """The big wheel, lit: a double rim, twelve slanted spokes (nine on the small one), a cabin at the end of each. It turns three cabins on in a loop, so that every cabin ends in the place of one of its own colour."""
    cx, cy = hub
    count = 9 if small else 12
    off = 2 * math.pi * (p / BEATS * 3 + 0.37) / count
    m = 5
    yy, xx = np.mgrid[0:N * m, 0:N * m]
    xx, yy = (xx + 0.5) / m - 0.5 - cx, (yy + 0.5) / m - 0.5 - cy
    r, a = np.hypot(xx, yy), np.arctan2(yy, xx)
    near = np.abs((a - off + math.pi / count) % (2 * math.pi / count) - math.pi / count) * r
    parts = ((np.abs(r - reach) < 0.55, 'mn_pink', 6.6, 1.0), ((np.abs(r - 0.70 * reach) < 0.42) & (not small), 'mn_pink', 5.4, 0.8), ((near < 0.40) & (r < reach) & (r > 1.6), 'mn_fair_sky', 8.4, 0.9))
    for x0, y0, x1, y1 in legs:
        t = np.clip(((xx + cx - x0) * (x1 - x0) + (yy + cy - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        on = np.hypot(xx + cx - x0 - t * (x1 - x0), yy + cy - y0 - t * (y1 - y0)) < 0.5
        parts = ((on, 'mn_fair_sky', 6.4, 1.0),) + parts
    for on, ramp, step, most in parts:
        c = np.round(most * on.reshape(N, m, N, m).mean((1, 3)) * 8) / 8
        im[:] = im * (1 - c[..., None]) + np.array(rgb(pk.shade(ramp, step))) * c[..., None]
    T = Tones()
    T.put(np.hypot(XX - cx, YY - cy) < 1.7, 'mn_yellow', 7.0)
    for k in range(count):
        b = off + 2 * math.pi * k / count
        x, y = math.floor(cx + reach * math.cos(b) + 0.5), math.floor(cy + reach * math.sin(b) + 0.5)
        ramp, step = CABINS[k % 3]
        T.sprite(['AA', 'wB'] if small else ['AAA', 'wwA', 'BBB'], x if small else x - 1, y + 1, dict(A=(ramp, step), B=(ramp, step - 2.4), w=('mn_yellow', 8.4)))
    T.lay(im)


def ground(T, top, pools):
    """Trodden fairground by night, violet far off, with soft pools of warm light: (column, row, half width, half height, steps)."""
    s = 2.2 + 0.5 * (YY > top + 5) + 0.7 * (vn(XX * 0.5, YY * 1.6, 2.2, 5) - 0.5)
    for x, y, a, b, up in pools:
        s = s + up * np.exp(-((XX - x) / a) ** 2 - ((YY - y) / b) ** 2)
    T.put(YY >= top, 'mn_fair_ground', whole(np.clip(s, 0.5, 8), 2))


# ---- the food, near us: letters j .. s are steps 0 .. 9 of each piece's own ramp

STICK = {'T': ('mn_canvas', 7.6), 't': ('mn_canvas', 5.0)}
FOOD = {
    # corn dog: golden batter with a crisp uneven foot and one wavy line of mustard
    'corndog': (['..qq..', '.qqpo.', 'qqpoYn', 'qppYom', 'qpYonm', 'qYpoom', 'qYpoom', 'qpYonm', 'qppYom', 'qqpoYm', 'qppoYm', '.noYm.', '..Tt..', '..Tt..', '..Tt..'],
                inks('mn_fair_crust', Y=('mn_yellow', 8.4), **STICK)),
    # corn on the cob: rows of kernels out of step, the husk pulled back below
    'corn': (['..qp...', '.prqo..', '.qorpn.', 'prqoqn.', 'qorqpm.', 'prqorn.', 'qorqom.', 'prqopnH', 'GorqogH', 'gGporGh', '.gGgGh.', '..hgh..', '...Tt..', '...Tt..', '...Tt..'],
             inks('mn_corn', G=('mn_husk', 6.4), g=('mn_husk', 4.2), H=('mn_husk', 3.2), h=('mn_husk', 2.0), **STICK)),
    # pickle: a plump green gherkin, a little bent, with warts on its outline and pale broken streaks
    'pickle': (['..opo.', '.oqqon', '.prpon', 'pqrpom', 'oqrqon', 'pqrponm', 'oqqpom', 'opqqon', '.opqpnm', '.noppom', '..nonm', '...ml.', '...Tt.', '...Tt.', '...Tt.'],
               inks('mn_fair_pickle', **STICK)),
    # frozen banana dipped in chocolate: sprinkles, and the bare fruit showing below an uneven edge
    'banana': (['...pn.', '..pnnl', '.qPnml', '.pnmCl', 'qnYnml', 'pnnmPl', 'pCnnml', 'pnnYml', 'pnBmml', 'BBBBbm', '.BBBba', '..BBba', '...Tt.', '...Tt.', '...Tt.'],
               inks('mn_fair_choc', P=('mn_pink', 8.0), Y=('mn_yellow', 7.4), C=('mn_teal', 7.4), B=('mn_corn', 9.0), b=('mn_corn', 7.4), a=('mn_corn', 4.6), **STICK)),
    # candy apple: it stands on its own pool of red sugar with the stick up
    'apple': (['...Tt...', '...Tt...', '...Tt...', '...Tt...', '.oo..on.', 'oqqonool', 'qsrppoon', 'qrpppoom', 'pqpppoom', 'opppoonm', '.oooonl.', 'lmmmmmlk'],
              inks('mn_fair_candy', **STICK)),
    # three strawberries on a skewer, points down
    'berries': (['..Tt..', 'GGggGh', 'oqpoon', 'pporom', '.poom.', 'GGggGh', 'oqpoon', 'pporom', '.poom.', 'GGggGh', 'oqpoon', 'pporom', '.poom.', '..Tt..', '..Tt..'],
                inks('mn_fair_candy', G=('mn_husk', 6.0), g=('mn_husk', 4.4), h=('mn_husk', 2.4), **STICK)),
}
# a cloud of spun sugar on its paper stick
FLOSS = ['..rrq.', '.rsrqq', 'rsrqrq', 'rrqqqp', '.qqpqo', '..qpo.', '...T..', '...T..', '...T..']


# ---- the people

HEADS = {
    # the cook: brown skin, a folded white paper cap; looking at the fryer, at the customer, smiling
    'cook': ['.wWWWW.', '.vwwwww', '.hssss.', '.hsesex', '.zssssS', '.sssmm.', '..zss..'],
    'cook glad': ['.wWWWW.', '.vwwwww', '.hssss.', '.hsesex', '.zssssS', '.ssmrm.', '..zss..'],
    # a woman with dark hair in a tail, turned to the stall on the left
    'woman': ['..hhhh..', '.hhhhhh.', '.Sssshhh', '.esesshh', '.sssszhh', '.smmsz.h', '..sszz..'],
    'woman bite': ['..hhhh..', '.hhhhhh.', '.Sssshhh', '.lslsshh', '.sssszhh', '.mmssz.h', '..sszz..'],
    'woman glad': ['..hhhh..', '.hhhhhh.', '.Sssshhh', '.esesshh', '.sssszhh', '.smrsz.h', '..sszz..'],
    'child': ['..hhhh.', '.hhhhhh', 'hSssshh', '.esessh', '.SsSszh', '.mssmz.', '..mmz..'],
    'man': ['..ggg..', '.SSSggg', '.sssSgg', '.esessg', '.sssszz', '.smmsz.', '..szz..'],
}
WEAR = {
    'cook': dict(w=('mn_white', 6.4), W=('mn_white', 8.0), v=('mn_white', 3.4), h=('mn_hair', 1.0), s=('mn_skin', 4.6), S=('mn_skin', 5.6), x=('mn_skin', 4.6), z=('mn_skin', 3.0), e=('mn_hair', 0.4), m=('mn_skin', 3.7), r=('mn_skin', 3.0)),
    'woman': dict(h=('mn_hair', 2.0), s=('mn_skin', 7.4), S=('mn_skin', 8.4), z=('mn_skin', 6.0), e=('mn_hair', 1.8), l=('mn_skin', 5.0), m=('mn_skin', 5.4), r=('mn_red_cloth', 7.0)),
    'child': dict(h=('mn_hair', 0.8), s=('mn_skin', 3.2), S=('mn_skin', 4.2), z=('mn_skin', 2.0), e=('mn_hair', 0.0), m=('mn_skin', 2.2)),
    'man': dict(g=('mn_grey_hair', 7.4), s=('mn_skin', 6.4), S=('mn_skin', 7.4), z=('mn_skin', 5.0), e=('mn_hair', 2.0), m=('mn_skin', 4.4)),
}


def limb(T, pts, wide, ramp, step, shade=1.4):
    """A sleeve, forearm or leg: an even band along hand-set joints, its upper left side lit."""
    best, side = np.full((N, N), 99.0), np.zeros((N, N))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = (x1 - x0) ** 2 + (y1 - y0) ** 2 or 1
        t = np.clip(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / n, 0, 1)
        dx, dy = XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0)
        d = np.hypot(dx, dy)
        side = np.where(d < best, dx + dy, side)
        best = np.minimum(best, d)
    T.put(best < wide / 2, ramp, np.where(side > 0.3, step - shade, step))


def hot_dog(T, x, y, up, look='plain', left=6, low=N):
    """The corn dog in someone's hand at (x, y), three pixels thick: hanging from its stick (up=False) or held upright; look: raw, plain or dressed with mustard; left: how many of its six rows are not eaten yet; low: nothing shows from this row down (the oil)."""
    d = -1 if up else 1
    light = 2.6 if look == 'raw' else 0.0
    for j in range(1, 3):
        if y + d * j < low:
            T.dot(x, y + d * j, 'mn_canvas', 7.6)
    for j in range(left):
        at = y + d * (3 + j)
        for i, step in ((-1, 7.2), (0, 5.8), (1, 4.0)):
            if at < low and not (j == 5 and i and left == 6):
                T.dot(x + i, at, 'mn_fair_crust', step + light)
        if look == 'dressed' and 0 < j < 5:
            T.dot(x + (0, 1, 0, -1)[j % 4], at, 'mn_yellow', 8.4)
    if up and 0 < left < 6:
        for i, step in ((-1, 8.6), (0, 7.0), (1, 8.6)):
            T.dot(x + i, y - 2 - left, *(('mn_fair_crust', step) if i else ('mn_red_cloth', step)))


# what the cook does in each of the 32 poses: the hand from his place (column, row above the counter), how far he has stepped to the right, the corn dog (plain, raw, dressed; hanging or up; in: left in the oil; None: gone), his head
COOK = {0: (19, -13, 0, 'plain', 'cook glad'), 6: (15, -12, 0, 'plain', 'cook'), 7: (11, -12, 0, 'plain', 'cook'), 8: (11, -9, 0, 'plain', 'cook'), 10: (11, -12, 0, 'dressed', 'cook'), 11: (16, -8, 2, 'up', 'cook'), 12: (21, -6, 5, 'up', 'cook glad'),
        13: (27, -4, 8, 'up', 'cook glad'), 15: (24, -5, 8, None, 'cook glad'), 17: (17, -5, 4, None, 'cook glad'), 18: (13, -2, 0, None, 'cook'), 19: (14, -12, 0, 'raw', 'cook'), 20: (19, -13, 0, 'raw', 'cook'), 21: (19, -9, 0, 'raw', 'cook'),
        22: (19, -5, 0, 'raw', 'cook'), 23: (13, -5, 0, 'in', 'cook glad'), 29: (19, -5, 0, 'in', 'cook'), 30: (19, -8, 0, 'plain', 'cook'), 31: (19, -11, 0, 'plain', 'cook')}
# what the customer does: rows of the corn dog left (None: no corn dog), the hand from her place (None: at the counter, where the cook hands it over), the head
GUEST = {0: (None, (0, -12), 'woman'), 12: (None, (-2, -17), 'woman'), 13: (None, None, 'woman glad'), 15: (6, None, 'woman glad'), 16: (6, (1, -15), 'woman glad'), 17: (6, (2, -14), 'woman bite'), 19: (5, (3, -12), 'woman glad'), 22: (5, (2, -15), 'woman bite'),
         23: (3, (3, -12), 'woman glad'), 26: (3, (2, -17), 'woman bite'), 27: (0, (3, -12), 'woman glad'), 30: (None, (0, -12), 'woman glad'), 31: (None, (0, -12), 'woman')}


def now(table, p):
    return table[max(k for k in table if k <= p)]


def cook(T, x, row, sink, p):
    """The cook behind the counter whose top is `row`, seen to the waist, `sink` rows lower where there is less room."""
    _, _, lean, _, head = now(COOK, p)
    b, low = x + lean, row + sink
    blue, pale = 'mn_blue_cloth', 'mn_white'
    T.put((YY >= low - 9) & (YY <= row) & (XX >= b) & (XX <= b + 9) & ~((YY == low - 9) & ((XX < b + 2) | (XX > b + 7))), blue, np.where(XX > b + 7, 3.0, 4.6))
    T.put((YY >= low - 6) & (YY <= row) & (XX >= b + 2) & (XX <= b + 7), pale, np.where(XX > b + 6, 4.0, 6.6))
    for y in (low - 8, low - 7):
        T.dot(b + 3, y, pale, 6.4)
        T.dot(b + 6, y, pale, 5.0)
    T.sprite(HEADS[head], b + 1, low - 9, WEAR['cook'])
    limb(T, ((b + 1, low - 7), (b - 0.4, low - 4), (b + 1.5, low - 1)), 2.6, blue, 4.2)


def arm(T, x, row, sink, p):
    """The arm he works with, over everything on the counter."""
    hx, hy, lean, _, _ = now(COOK, p)
    sx, sy, hx, hy = x + lean + 8, row + sink - 7.4, x + hx, row + hy
    ex, ey = (sx + hx) / 2, max((sy + hy) / 2 + 1.6, sy)
    limb(T, ((ex - 0.5, ey), (hx, hy)), 2.2, 'mn_skin', 5.0)
    limb(T, ((sx, sy), (ex, ey)), 3.2, 'mn_blue_cloth', 5.4)


def steam(T, x, row, hem, p):
    """Steam off the oil: round puffs that start as the corn dog comes up, swell, climb to the right and thin out; laid in a ramp that begins at the wall's own teal."""
    thick = np.zeros((N, N))
    for k, (born, dx, r) in enumerate(((-4, 1.0, 2.6), (-2, 3.4, 3.2), (0, 0.6, 2.8), (2, 3.0, 3.4), (4, 1.4, 2.6), (6, 3.4, 2.4))):
        age = (p - born) % BEATS
        if age > 12:
            continue
        cx, cy = x + 21.5 + dx + 0.32 * age, row - 3 - 1.25 * age
        rr = r * (0.55 + 0.06 * age)
        d = np.hypot((XX - cx) / (1.1 * rr), (YY - cy) / rr) + 0.5 * (vn(XX, YY + age, 1.8, 11 + k) - 0.5)
        thick = np.maximum(thick, np.clip(1.5 - d, 0, 1) * min(1, (age + 1) / 3) * min(1, (13 - age) / 7))
    T.put((thick > 0.12) & (XX <= EDGE) & (YY > hem + 1), 'mn_fair_steam', whole(1 + 6.5 * thick, 1))


def station(T, x, row, p):
    """The steel fryer and the mustard pot on the counter."""
    steel = 'mn_steel'
    T.put((XX >= x + 15) & (XX <= x + 24) & (YY >= row - 3) & (YY <= row), steel, np.where(XX < x + 17, 7.4, np.where(XX > x + 22, 3.6, 5.4)))
    T.put((XX >= x + 15) & (XX <= x + 24) & (YY == row - 3), 'mn_fair_crust', np.where((XX + p // 4) % 4 < 2, 6.6, 5.6))
    for a in (x + 14, x + 25):
        T.put((XX == a) & (YY >= row - 4) & (YY <= row - 2), steel, 8.0)
    T.put((XX >= x + 10) & (XX <= x + 12) & (YY >= row - 2) & (YY <= row), 'mn_white', np.where(XX > x + 11, 4.0, 7.4))
    T.put((XX >= x + 10) & (XX <= x + 12) & (YY == row - 3), 'mn_yellow', 6.8)


def person(T, kind, x, foot, tall, top, legs, hold=None, flip=False):
    """Someone standing on the row `foot`, head and all `tall` rows high: top and legs are (ramp, step); x: the head's first column."""
    crown = foot - tall + 1
    chest = crown + 7
    hip = foot - int(0.44 * tall)
    T.put((XX >= x) & (XX <= x + 6) & (YY >= chest) & (YY <= hip) & ~((YY == chest) & ((XX == x) | (XX == x + 6))), top[0], np.where(XX < x + 2, top[1] + 1, np.where(XX > x + 4, top[1] - 1.4, top[1])))
    T.put((XX >= x + 1) & (XX <= x + 2) & (YY > hip) & (YY < foot), legs[0], legs[1] + 0.8)
    T.put((XX >= x + 4) & (XX <= x + 5) & (YY > hip) & (YY < foot), legs[0], legs[1] - 0.8)
    T.put((XX >= x + 1) & (XX <= x + 5) & (YY == hip + 1), legs[0], legs[1])
    for a in (x, x + 1, x + 3, x + 4):
        T.dot(a + (a > x + 2), foot, 'mn_white', 6.0)
    T.sprite(HEADS[kind], x, chest - 1, WEAR[kind.split()[0]], flip)


# ---- the picture

PLAN = {
    True: dict(stars=((51, 1, 7.0), (61, 14, 6.0)), sky=((0, 1.0), (14, 2.4), (28, 4.2), (40, 6.4)), hub=(57, 20), reach=17, small=False, land=41, awning=(2, 11), waist=34, sink=0, shelf=51, foot=59, cook=14),
    False: dict(stars=((5, 5, 7.0), (11, 17, 6.0), (2, 14, 5.6), (52, 3, 6.0), (60, 8, 7.4)), sky=((0, 0.6), (14, 1.6), (24, 2.8), (34, 4.6), (42, 6.4)), hub=(63.5, 26.5), reach=8.5, small=True, land=44, awning=(25, 29), waist=44, sink=2, shelf=58, foot=60, cook=14),
}
RACK = (('corndog', 1), ('pickle', 7), ('corn', 14), ('banana', 21), ('apple', 29), ('berries', 38))
EDGE = 45             # the stall's last column


def stall(T, P, art):
    """The lit inside of the stall: a teal wall, the steel counter the cook works at, and the dark front of it behind the food."""
    hem, shelf, row = P['awning'][1], P['shelf'], P['waist']
    T.put((XX <= EDGE) & (YY >= hem) & (YY <= row), 'mn_teal', whole(4.1 - 0.04 * np.abs(XX - 24) - 0.08 * (YY - hem), 2))
    T.put((XX <= EDGE) & (YY > row) & (YY <= shelf), 'mn_teal', 2.2)
    if art:
        T.put((XX >= 2) & (XX <= 11) & (YY >= 17) & (YY <= 29), 'mn_iron', 2.0)
        T.put((XX >= 2) & (XX <= 11) & ((YY == 17) | (YY == 29)), 'mn_wood', 6.0)
        T.sprite(['.q...G.', 'pqp.yGy', 'pqp.yyy', 'pqp.yyy', 'pqp.yyy', '.t...t.', '.t...t.'], 3, 26, inks('mn_fair_crust', G=('mn_husk', 5), y=('mn_corn', 6.4), t=('mn_canvas', 7)))


def front(T, P, art):
    """The steel edge of the counter, the rack that holds the sticks and the painted front of the stall with a plain neon arrow."""
    shelf = P['shelf']
    T.put((XX <= EDGE + 1) & (YY == shelf), 'mn_white', 8.0)
    T.put((XX <= EDGE + 1) & (YY == shelf + 1), 'mn_white', 4.6)
    T.put((XX <= EDGE) & (YY > shelf + 1) & (YY <= 61), 'mn_pink', 2.6)
    T.put((XX <= EDGE) & (YY == shelf + 2), 'mn_pink', 1.2)
    if art:
        mid = shelf + 6
        for x in range(8, 36):
            for y in (mid - 1, mid + 1):
                if x < 31:
                    T.dot(x, y, 'mn_yellow', 7.0)
            T.dot(x, mid, 'mn_yellow', 1.6)
        T.sprite(['YY.....', 'YyYY...', 'YyyyYY.', 'yyyyyyY', 'YyyyYY.', 'YyYY...', 'YY.....'], 30, mid + 3, dict(Y=('mn_yellow', 7.0), y=('mn_yellow', 1.6)))
        T.dot(7, mid, 'mn_yellow', 7.0)


def awning(T, P, art):
    top, hem = P['awning']
    for y in range(top, hem + 3):
        t = (y - top) / (hem - top)
        a, b = 2.0 - 3 * t, EDGE - 2 + 4 * t
        for x in range(max(0, math.floor(a + 0.5)), math.floor(b + 0.5) + 1):
            u = (x - a) / (b - a) * 9
            k = int(min(8, u))
            if y == hem + 2 and not 0.25 < u - k < 0.8:
                continue
            s = 7.4 if y <= top else 6.4 if y < hem else 5.0
            T.dot(x, y, *(('mn_pink', s - 0.4) if k % 2 == 0 else ('mn_white', s)))
    T.put((XX <= EDGE + 2) & (YY == hem), 'mn_teal', 7.6)
    for x in range(4, EDGE, 10):
        for a in (x, x + 1):
            T.dot(a, hem + 3, 'mn_yellow', 9.0)
        T.dot(x + (x > 20), hem + 4, 'mn_yellow', 7.0)


def food(T, P):
    for name, x in RACK:
        rows, legend = FOOD[name]
        T.sprite(rows, x, P['shelf'] - 1, legend)


def scene(art, p=0):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = Tones()
    sky(T, P['sky'])
    for x, y, step in P['stars']:
        T.dot(x, y, 'mn_fair_sky', step)
    T.lay(im)
    hx, hy = P['hub']
    wheel(im, P['hub'], P['reach'], p, ((hx, hy, hx - 0.5 * P['reach'], P['land']), (hx, hy, hx + 0.5 * P['reach'], P['land'])), P['small'])
    T = Tones()
    ground(T, P['land'], ((46, 61, 18, 6, 4.6), (60, P['land'] + 5, 9, 4, 2.4)))
    stall(T, P, art)
    x, row, sink = P['cook'], P['waist'], P['sink']
    steam(T, x, row, P['awning'][1], p)
    cook(T, x, row, sink, p)
    station(T, x, row, p)
    ax, ay, _, dog, _ = now(COOK, p)
    if dog == 'in':
        T.dot(x + 19, row - 5, 'mn_canvas', 7.6)
        T.dot(x + 19, row - 4, 'mn_canvas', 7.6)
    elif dog:
        hot_dog(T, x + ax, row + ay, dog == 'up', 'dressed' if dog == 'up' else dog, low=row - 3)
    arm(T, x, row, sink, p)
    T.put((XX <= EDGE) & (YY == row + 1), 'mn_steel', 8.0)
    T.put((XX <= EDGE) & (YY == row + 2), 'mn_steel', 4.0)
    food(T, P)
    front(T, P, art)
    awning(T, P, art)
    left, hand, head = now(GUEST, p)
    foot = P['foot']
    gx, gy = (x + 27, row - 3) if hand is None else (46 + hand[0], foot + hand[1])
    person(T, 'man', 57, foot - 2, 28, ('mn_violet_cloth', 4.6), ('mn_canvas', 3.0))
    person(T, head, 47, foot, 28, ('mn_canoe', 5.6), ('mn_blue_cloth', 3.4))
    sx, sy = 48, foot - 18.5
    ex, ey = (sx + gx) / 2 + (1.0 if gy > sy else 0), max((sy + gy) / 2 + 2.4, sy + 1.5)
    limb(T, ((sx, sy), (ex, ey)), 3.0, 'mn_canoe', 6.6)
    if left is not None:
        hot_dog(T, gx, gy, True, 'dressed', left)
    limb(T, ((ex, ey), (gx, gy)), 2.2, 'mn_skin', 7.4)
    person(T, 'child', 51, foot + 2, 19, ('mn_orange_cloth', 5.0), ('mn_teal', 3.0))
    T.sprite(FLOSS, 58, foot - 6, inks('mn_pink', T=('mn_canvas', 8.0)))
    limb(T, ((56.6, foot - 8), (58.4, foot - 6), (60.6, foot - 7)), 2.0, 'mn_skin', 3.6)
    T.lay(im)
    return im


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(beat(k), art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'stall')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('mn_fair_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
