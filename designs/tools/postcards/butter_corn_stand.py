"""Sweet Corn: cobs of corn roast over low flames beside a tall cornfield on a late-summer afternoon, for the Minnesota series on a 64x64 LED panel.

The picture: a long open grill stands level in a trodden yard, five cobs on its bars, three of them with the husk pulled back over the rail like a handle. Behind it the cook, in a straw hat and a cream apron, paints on melted butter with a broad brush; a tin of butter is in her other hand. A heap of husks lies at the grill's left end. At its right end a small child beams with a cob in each hand, and a wasp hovers near the butter. The stand has no roof and nothing is lettered. The sun is low on the left, so left sides are gold and shadows fall to the right.

Scale: about 24 px to the metre. The cook is 41 px from crown to the hidden feet (1.7 m), the child 26 px (1.1 m), the grill 43 px long and its rail 16 px high. Larger than life, so that they read: the cobs on the grill are 11 px, about two and a half times a real 20 cm cob, the child's are 7 px, one and a half times; the brush and the tin are 5 px wide, twice life; the wasp is 7 px, where a real one would be less than a pixel.

The story, once a loop: the cook brushes the fourth cob; a drop falls between two cobs and the flame under it rises; she brushes the fifth, stands the brush in the tin and turns the browned middle cob over. The child bites one cob, then the other. Each bitten cob is turned in the hand to a side that is still whole. The wasp flies a small loop toward the child, who leans away and laughs. The cook turns the middle cob back, takes up the brush and returns to the fourth cob. Fresh butter shines, then soaks in.

The face: the same sprites lower on the panel, under a plain sky; the cook's hat and shoulders stay in one place there, and nothing changes at columns 10 to 54 above row 28.

The ramps mn_* without `stand` and the helpers down to `inks` are the series opener's (boundary_waters_portage.py); the mn_stand_* ramps are this design's own."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'butter-corn-stand'
FRAMES, SPEED = 48, 200
META = {"title": "Sweet Corn", "category": "creative",
        "description": "Cobs of sweet corn roast over low flames beside a tall cornfield in Minnesota's late sun. The cook brushes on melted butter, a wasp comes to look, and a small child beams with a cob in each hand. #minnesota #sweetcorn #pixelart"}
# the series' dark pair, for pale skies: a clock in pine green and a date in red pine bark
TEXT = ('#083426', '#6A1E0C')

pk.register_ramps({
    # ---- the series' (boundary_waters_portage.py)
    # clear late-summer day: strong blue (0-1), clear blue (2-3), pale blue (4-5), haze (6-7), warm cream over the trees (8-10)
    'mn_day': pk.make_ramp(['#4A94E2', '#74B4EE', '#A4D2F6', '#CFE8F4', '#F6F0DA', '#FFF8E4']),
    # late gold sun: soft blue (0-1), grey lilac (2-3), apricot (4-5), gold (6-8), pale gold (9-10)
    'mn_gold': pk.make_ramp(['#6C9CD6', '#A8B2D2', '#F0C0A0', '#FFC672', '#FFDC88', '#FFF2C0']),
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
    # flame and coals: dark red (0-1), red (2-3), orange (4-6), gold (7-8), white gold (9-10)
    'mn_flame': pk.make_ramp(['#48143C', '#A42A34', '#F05A28', '#FF9A30', '#FFD65C', '#FFFACC']),
    # fair-light teal: ink blue (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), pale (8-10)
    'mn_teal': pk.make_ramp(['#101C50', '#14587C', '#1CA0A4', '#4CDCC8', '#AAF6E0', '#F4FFF8']),
    # fair-light yellow: plum (0-1), bronze (2-3), amber (4-5), lemon (6-7), pale (8-10)
    'mn_yellow': pk.make_ramp(['#3A1C50', '#8C4A48', '#DC9030', '#FFCC3C', '#FFE98A', '#FFFCDC']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'mn_skin': pk.make_ramp(['#381A2E', '#6E3C34', '#A66A46', '#D69A6A', '#F4C69C', '#FFEAD6']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'mn_hair': pk.make_ramp(['#0C0A20', '#26182E', '#4E3038', '#805444', '#B8865E', '#E8C294']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'mn_red_cloth': pk.make_ramp(['#3C1240', '#8A1E40', '#D03C3C', '#F46A4E', '#FFA884', '#FFE2CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'mn_blue_cloth': pk.make_ramp(['#121C4C', '#25447E', '#4474AE', '#7CA8D4', '#BAD6EC', '#F8F8F2']),
    # ---- this stand's own
    # a field of tall corn in late sun: blue green shade (0-1), deep green (2-3), leaf (4-5), gold green (6-7), tassel gold (8-10)
    'mn_stand_field': pk.make_ramp(['#123C4A', '#1C5A48', '#3C7E3E', '#86A53E', '#E0C058', '#FFEDA6']),
    # trodden grass and earth in late sun: violet shade (0-1), plum brown (2-3), warm earth (4-5), gold (6-7), pale (8-10)
    'mn_stand_ground': pk.make_ramp(['#3A3468', '#64506C', '#96704E', '#C69A4C', '#EEC876', '#FFEDB8']),
})
FINE = ('mn_day', 'mn_gold')          # laid in quarter steps; the others in half steps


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on along each
    material's own ramp and never turns grey. A step of -1: nothing."""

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
        x, y = int(np.floor(x + 0.5)), int(np.floor(y + 0.5))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, top, legend, flip=False):
        """A hand-drawn sprite of letters, its first row on row `top`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, top + j, *legend[ch])

    def lay(self, im):
        for i, name in enumerate(self.names):
            im[self.name == i] = colours(name, whole(self.step, 4 if name in FINE else 2))[self.name == i]


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def limb(T, pts, wide, ramp, step, shade=1.4):
    """A sleeve or forearm: an even band along hand-set joints, its upper left side lit."""
    best, side = np.full((N, N), 99.0), np.zeros((N, N))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = (x1 - x0) ** 2 + (y1 - y0) ** 2 or 1
        t = np.clip(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / n, 0, 1)
        dx, dy = XX - x0 - t * (x1 - x0), YY - y0 - t * (y1 - y0)
        d = np.hypot(dx, dy)
        side = np.where(d < best, dx + dy, side)
        best = np.minimum(best, d)
    T.put(best < wide / 2, ramp, np.where(side > 0.3, step - shade, step))


# ---- behind the stand

def sky(T, stops, gold):
    """Clear late sky: the day's blue, as stops of (row, step), paling to cream, then gold from the first row of `gold` down to the crop."""
    T.put(YY < N, 'mn_day', whole(np.interp(YY, [r for r, _ in stops], [v for _, v in stops]), 4))
    T.put(YY >= gold[0][0], 'mn_gold', whole(np.interp(YY, [r for r, _ in gold], [v for _, v in gold]), 4))


# the near stalks: column, rows the tassel stands above the crop's top, side of the highest leaf
STALKS = ((2, 2, 1), (8, 3, -1), (14, 2, 1), (32, 3, 1), (38, 3, -1), (45, 2, 1), (51, 3, -1), (58, 3, 1), (63, 3, -1))
LEAF = ((1, 0), (2, -1), (3, -2), (4, -2), (5, -1), (6, 1), (6, 2))          # an arching leaf from its stalk: columns out, rows down


def field(T, top, foot, rise=0):
    """Tall corn behind the stand: dark in its depth, with arching leaves that catch the sun and feathery tassels on top; rise: how many rows taller it stands behind the cook's hat."""
    mass = top + np.floor(2.6 * vn(np.arange(N) * 1.0, 3.0, 2.6, 4)) - np.round(rise * np.clip((14 - abs(np.arange(N) - 21)) / 4, 0, 1))
    deep = np.clip((YY - top) / 13, 0, 1)
    T.put((YY >= mass[None, :]) & (YY <= foot), 'mn_stand_field', whole(3.0 - 1.8 * deep + 1.1 * (vn(XX * 1.3, YY * 0.45, 2.0, 8) - 0.5), 2))
    for n, (x, up, side) in enumerate(STALKS):
        t = top - up + 3
        for y in range(t, foot - 4):
            T.dot(x, y, 'mn_stand_field', max(2.6, 5.6 - 0.22 * (y - t)))
        for m, (dy, tone) in enumerate(((2, 6.6), (6, 5.6), (11, 4.2))):
            s = side if m % 2 == 0 else -side
            for i, d in LEAF:
                T.dot(x + s * i, t + dy + d, 'mn_stand_field', tone - 0.9 * (i > 4) - 0.8 * (s > 0))
        for i, d, tone in ((0, 0, 7.4), (0, -1, 8.4), (-1, -2, 8.8), (-2, -3, 8.4), (0, -2, 7.6), (0, -3, 8.4), (1, -2, 7.4), (2, -3, 7.0)):
            T.dot(x + i, t + d, 'mn_stand_field', tone)


def ground(T, top, shade):
    """The trodden yard: gold where the sun reaches, violet in the long shadows that fall to the right; shade: (first column, top row, bottom row, rows it drops a column)."""
    s = 4.8 + 1.4 * (vn(XX * 0.4, YY * 1.5, 2.2, 5) - 0.5)
    for x, a, b in shade:
        s = np.where((XX >= x + (YY - a)) & (YY >= a) & (YY <= b), s - 2.6, s)
    T.put(YY >= top, 'mn_stand_ground', whole(np.clip(s, 2.0, 8), 1))


# ---- the corn: letters j .. s are steps 0 .. 9 of mn_corn

HUSK = dict(G=('mn_husk', 6.6), g=('mn_husk', 4.6), h=('mn_husk', 3.0), H=('mn_husk', 1.4), b=('mn_wood', 2.6), B=('mn_wood', 4.6))
# cobs on the grill, leaning a little, tip away from us: rows of kernels out of step, browned spots; 'a' to 'c' three cobs, 'over' the other, darker side
COBS = {
    'a': ['...rq..', '..rprn.', '..prnpm', '.rprpom', '.prnrnl', '.rprpom', 'rprnpm.', 'pllrom.', 'rlrnpm.', 'prprol.', '.pppm..'],
    'b': ['...rq..', '..prnm.', '..rprom', '.rprlpl', '.prplom', '.rprnpm', 'prprom.', 'rprnpl.', 'plrpom.', 'rlpnpl.', '.ppom..'],
    'over': ['...qp..', '..pllm.', '..lrnpl', '.rplkol', '.plrnlk', '.llprom', 'rpknpl.', 'plrlom.', 'rprnkl.', 'plplol.', '.pomm..'],
    'half': ['...rq..', '..rplm.', '..prlpl', '.rprnkl', '.prplnl', '.rprnlm', 'prplpl.', 'rprnkl.', 'prplom.', 'rprnpl.', '.ppom..'],
}
# the husk pulled back over the rail like a handle, its tips scorched
PEEL = ['G.....g', 'Ggh.ghH', 'bGghghb', '.BGgh..', '..Ggh..', '..bgH..']


def cob(T, x, rail, look='a', husk=False, gleam=0.0):
    """One cob on the grill, its near end at the rail's row; gleam: how much fresh butter shines on it, 0 to 1."""
    top = rail - (12 if husk else 11)
    T.sprite(COBS[look], x, top, inks('mn_corn'))
    if gleam > 0:
        for i, j, most in ((3, 1, 10.0), (3, 2, 10.0), (2, 3, 10.0), (2, 4, 10.0), (2, 5, 9.0), (1, 7, 9.0), (1, 8, 9.0)):
            T.dot(x + i, top + j, 'mn_corn', 7.0 + (most - 7.0) * gleam)
    if husk:
        T.sprite(PEEL, x - 1, rail - 3, HUSK)


# ---- the fire

# low flames, six tongues of unlike height and lean, each in three shapes it sways through; y white gold, Y gold, o orange, r red
FLAMES = (
    (['..o...', '..oo..', '.oYo..', '.oYYo.', 'oYyYo.', 'oyyYYo'], ['......', '.o....', '.oo...', '.oYYo.', 'oYyYo.', 'oyyYYo'], ['...o..', '..oo..', '..oYo.', '.oYYo.', 'oYyYo.', 'oyyYYo']),
    (['......', '......', '...o..', '..oYo.', '.oYYo.', 'oYyyYo'], ['......', '......', '..o...', '..oo..', '.oYYo.', 'oYyyYo'], ['......', '...o..', '...oo.', '..oYo.', '.oYYo.', 'oYyyYo']),
    (['...o..', '...oo.', '..oYo.', '.oYYo.', '.oyYYo', 'oYyyYo'], ['....o.', '...oo.', '..oYo.', '.oYYo.', '.oyYYo', 'oYyyYo'], ['......', '...o..', '..ooo.', '.oYYo.', '.oyYYo', 'oYyyYo']),
    (['......', '.o....', '.oo...', 'oYYo..', 'oYyYo.', 'YyyYYo'], ['......', '......', '.oo...', 'oYYo..', 'oYyYo.', 'YyyYYo'], ['.o....', '.o....', '.ooo..', 'oYYo..', 'oYyYo.', 'YyyYYo']),
)
SWAY = (0, 0, 1, 1, 0, 0, 2, 2)          # which shape a tongue shows through eight poses
FIRE = dict(r=('mn_flame', 3.0), o=('mn_flame', 5.0), Y=('mn_flame', 7.0), y=('mn_flame', 9.0))
LIFT = {5: 1, 6: 2, 7: 3, 8: 2, 9: 1}          # rows the flame under the drip stands higher, by pose
TALL = ['..o...', '..o...', '.oo...', '.ooo..', '.oYo..', 'oYYoo.', 'oYYYo.', 'oYyYo.', 'YyyYYo']          # that flame at its highest; lower, it loses rows from its middle
TONGUES = ((0, 0), (5, 1), (11, 2), (17, 3), (22, 1), (27, 0), (32, 3), (36, 2))          # column in the fire, which tongue


def grill(T, x0, x1, rail, foot, p):
    """The long open grill, every edge level: the bars of the grate with the glow between them, the open front with low flames over a bed of coals, the steel tray and its legs."""
    inside = (XX > x0) & (XX < x1)
    T.put(inside & (YY >= rail - 9) & (YY < rail), 'mn_flame', np.where((rail - YY) % 3 == 1, 1.2 + 0.2 * (YY - rail + 9), 0.4))
    T.put(inside & ((rail - YY) % 3 == 0) & (YY >= rail - 9) & (YY < rail), 'mn_iron', 2.6)
    T.put(inside & (YY == rail - 9), 'mn_iron', 4.4)
    T.put((XX >= x0) & (XX <= x1) & (YY > rail) & (YY <= rail + 9), 'mn_flame', np.where(YY > rail + 4, 0.8, 0.0))
    bed = rail + 8
    T.put(inside & (YY >= bed - 1) & (YY <= bed), 'mn_flame', whole(2.0 + 4.6 * _hash(np.floor((XX + 2 * (YY % 2)) / 3), YY, 3), 1))
    high = LIFT.get(p, 0)
    for n, (at, kind) in enumerate(TONGUES):
        up = high if n == 6 else 0
        rows = FLAMES[kind][SWAY[(p + 3 * n) % 8]]
        T.sprite(TALL[:3] + TALL[6 - up:] if up else rows, x0 + at, bed - 6 - up, FIRE)
    T.put((XX >= x0) & (XX <= x1) & (YY == rail + 9), 'mn_iron', 4.4)
    T.put((XX >= x0) & (XX <= x1) & (YY == rail + 10), 'mn_iron', 2.4)
    for a in (x0 + 2, x1 - 3):
        T.put((XX >= a) & (XX <= a + 1) & (YY > rail + 10) & (YY <= foot), 'mn_iron', np.where(XX == a, 4.0, 2.0))
    for a in (x0, x1):
        T.put((XX == a) & (YY >= rail) & (YY <= rail + 10), 'mn_iron', 4.4)


# ---- the people

HEADS = {
    # the cook from the side, under a straw hat, looking down at the corn on the right
    'cook': ['...wWWWw....', '...WWWWWv...', '...nnnnnn...', 'wWWWWWWWWWWv', '..hhvvvvvv..', '..hhsssssS..', '..hhssesSS..', '..hhsssssS..', '..hhzsrmms..', '...hzssss...', '....zsss....'],
    'child': ['..hhhhhh.', '.hHHhhhhh', 'hHhssshhh', '.hSSsssh.', '.SeSsesz.', '.SssssszS', '.SmwwmsZ.', '..SmmsZ..', '...SsZ...', '....z....'],
    'child laugh': ['..hhhhhh.', '.hHHhhhhh', 'hHhssshhh', '.hSSsssh.', '.SlSslsz.', '.SssssszS', '.SmwwwmZ.', '..SmmmZ..', '...SsZ...', '....z....'],
}
WEAR = {
    'cook': dict(w=('mn_canvas', 6.0), W=('mn_canvas', 8.0), v=('mn_canvas', 3.0), n=('mn_red_cloth', 2.6), h=('mn_hair', 0.8), s=('mn_skin', 3.8), S=('mn_skin', 5.0), z=('mn_skin', 2.6), e=('mn_hair', 0.2), m=('mn_skin', 2.4), r=('mn_skin', 5.4)),
    'child': dict(h=('mn_hair', 3.0), H=('mn_hair', 5.0), s=('mn_skin', 7.2), S=('mn_skin', 8.2), z=('mn_skin', 5.8), e=('mn_hair', 1.4), l=('mn_skin', 1.6), Z=('mn_skin', 6.6), m=('mn_skin', 5.0), w=('mn_white', 8.0)),
}
# a cob in the child's hand: whole, with a bite out of the side toward the mouth, and held level across the mouth
HELD = {
    'whole': ['.rp.', 'rprm', 'prpn', 'rprm', 'prpn', 'rprm', 'prom'],
    'bitten': ['.rp.', 'rprm', 'prm.', 'rpl.', 'prm.', 'rprm', 'prom'],
    'eating': ['.prprpr.', 'rprprprm', 'prprprpm', '.pomomo.'],
}


def now(table, p):
    return table[max(k for k in table if k <= p)]


# what the cook does, by pose: the hand she works with from the grill's left end and the rail (columns, rows; at the tin and on her hip it goes from her body), how far she has stepped to the right, the brush (in her hand, or standing in the tin)
COOK = {0: (28, -17, 2, 'hand'), 2: (28, -16, 2, 'hand'), 4: (28, -15, 2, 'hand'), 6: (28, -16, 2, 'hand'), 7: (36, -17, 5, 'hand'), 9: (36, -16, 5, 'hand'), 11: (36, -15, 5, 'hand'), 13: (27, -16, 2, 'hand'), 14: (5, -19, 0, 'tin'),
        15: (21, -12, 0, 'turn'), 18: (8, -11, 0, 'hip'), 24: (21, -12, 0, 'turn'), 27: (5, -19, 0, 'tin'), 28: (27, -17, 1, 'hand'), 29: (28, -17, 2, 'hand')}
STILL = 4                    # her step to the right on the face, the same in every pose but the far reach, when her body alone goes one further
BONE, SMALL = 6.95, 3.4      # the cook's upper arm, and her elbow to her hand; the child's: the same in every pose
# fresh butter on the two cobs she brushes, and the side of the middle cob that is up; by pose
BUTTER = {26: {0: 1.0, 12: 0.8, 15: 0.6, 18: 0.4, 21: 0.2, 29: 0.4, 30: 0.7, 31: 0.9}, 34: {0: 0.0, 8: 0.3, 9: 0.6, 10: 0.8, 12: 1.0, 18: 0.8, 21: 0.6, 23: 0.4, 26: 0.2, 29: 0.0}}
TURN = {0: 'over', 16: 'half', 17: 'a', 25: 'half', 26: 'over'}
DRIP = {0: -8, 2: -7, 3: -3, 4: 2, 5: None, 30: -8}          # the drop's row from the rail
# what the child does: the head, how far it leans, each hand's way from its place at the child's side (columns toward the mouth, rows up), each cob
CHILD = {0: ('child', 0, (0, 2), (0, 2), 'whole', 'whole'), 8: ('child', 0, (1, 3), (0, 2), 'whole', 'whole'), 9: ('child', 0, (0, 2), (0, 2), 'eating', 'whole'), 11: ('child', 0, (1, 3), (0, 2), 'bitten', 'whole'), 12: ('child', 0, (0, 2), (0, 2), 'bitten', 'whole'), 14: ('child', 0, (0, 2), (1, 2), 'whole', 'whole'),
         15: ('child', 0, (0, 2), (0, 2), 'whole', 'eating'), 17: ('child', 0, (0, 2), (1, 2), 'whole', 'bitten'), 18: ('child', 0, (0, 2), (0, 2), 'whole', 'bitten'), 21: ('child laugh', 1, (0, 2), (0, 2), 'whole', 'whole'), 22: ('child laugh', 2, (0, 1), (0, 1), 'whole', 'whole'), 25: ('child laugh', 1, (0, 2), (0, 2), 'whole', 'whole'), 27: ('child', 0, (0, 2), (0, 2), 'whole', 'whole')}
WASP_AT = {0: (37, -25), 20: (45, -22), 22: (43, -18), 24: (34, -22), 25: (37, -25)}


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; side 1 bends it below the line of a reach to the right."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def cook(T, x, rail, p, still):
    """The cook behind the grill, seen to the waist: straw hat, coral shirt, cream apron; still: her hat keeps its place, because on the face it reaches the clock's rows."""
    lean = now(COOK, p)[2]
    h, b, low = x + (STILL if still else lean), x + (max(STILL, lean) if still else lean), rail - 19
    T.put((XX >= b) & (XX <= b + 9) & (YY >= low) & (YY <= rail - 4) & ~((YY == low) & ((XX < b + 2) | (XX > b + 7))), 'mn_red_cloth', np.where(XX < b + 2, 6.6, np.where(XX > b + 7, 3.6, 5.2)))
    T.put((XX >= b + 2) & (XX <= b + 7) & (YY >= low + 3) & (YY <= rail - 4), 'mn_white', np.where(XX > b + 6, 4.4, 7.0))
    for y in (low + 1, low + 2):
        T.dot(b + 3, y, 'mn_white', 6.6)
        T.dot(b + 6, y, 'mn_white', 5.4)
    T.sprite(HEADS['cook'], h - 1, low - 11, WEAR['cook'])


def brush(T, x, y):
    """The broad brush, upright, its handle's top at (x, y): blue handle, steel band, brown bristles wet with butter at the end."""
    T.sprite(['.ee..', '.eE..', '.ee..', 'tTTTt', 'bBbBb', 'bBbBb', 'YyYYy'], x - 2, y, dict(e=('mn_blue_cloth', 4.0), E=('mn_blue_cloth', 6.0), t=('mn_steel', 5.0), T=('mn_steel', 8.0), b=('mn_wood', 2.6), B=('mn_wood', 4.0), y=('mn_corn', 7.0), Y=('mn_corn', 9.4)))


def arm_points(x, x0, rail, p, still):
    """Shoulder, elbow and hand of both arms at pose p: the one with the tin (its elbow at her side), then the one she works with."""
    hx, hy, lean, held = now(COOK, p)
    b, low = x + (max(STILL, lean) if still else lean), rail - 19
    tin = (b + 1, low + 2), (b - 3.6, rail - 14)
    a, w = (b + 8, low + 2), (b + 1 - hx, rail + hy) if held == 'tin' else (b + hx, rail + hy) if held == 'hip' else (x0 + hx, rail + hy)
    if held == 'hand':
        w = w[0] - 1.6, w[1] + 1.5
    return (tin[0], elbow(*tin, BONE, -1), tin[1]), (a, elbow(a, w, BONE, 1 if held == 'hand' or w[0] > a[0] + 3 else -1), w), held


def arms(T, x, x0, rail, p, still):
    """Both her arms, behind the grill and the corn: sleeves to the elbow, then bare."""
    (a, e, w), (a2, e2, w2), held = arm_points(x, x0, rail, p, still)
    limb(T, (a, e), 3.0, 'mn_red_cloth', 7.4)
    limb(T, (e, w), 2.2, 'mn_skin', 4.4)
    limb(T, (a2, e2), 3.0, 'mn_red_cloth', 4.6)
    limb(T, (e2, w2), 2.2, 'mn_skin', 4.4)
    if held == 'hip':
        T.sprite(['SS.', 'SSz', '.z.'], int(w2[0]), int(w2[1]), WEAR['cook'])


def hands(T, x, x0, rail, p, still):
    """Her hands with the tin of melted butter and the brush, over the corn."""
    (_, _, w), (_, _, w2), held = arm_points(x, x0, rail, p, still)
    tx, ty = int(w[0]) - 5, rail - 17
    if held != 'hand':
        brush(T, tx + 2, ty - 3)
    T.sprite(['yYYYy', 'tTTts', 'tTtts', 'tTtts', 'tTtts'], tx, ty, dict(y=('mn_corn', 6.0), Y=('mn_corn', 8.0), t=('mn_steel', 6.4), T=('mn_steel', 8.4), s=('mn_steel', 4.4)))
    T.sprite(['.S.', 'SSS', '.sz'], tx + 4, ty + 1, WEAR['cook'])
    if held == 'hand':
        hx, hy, _, _ = now(COOK, p)
        brush(T, x0 + hx, rail + hy)
        T.sprite(['SSS', 'ssz', '.z.'], x0 + hx - 2, rail + hy + 1, WEAR['cook'])
    elif held != 'hip':
        T.sprite(['SS.', 'SSs', '.sz'], int(w2[0]) - 1, int(w2[1]) - 1, WEAR['cook'])


def child(T, x, foot, p):
    """The child beside the grill, 26 px high, facing us, a cob in each hand."""
    head, lean, near, far, left, right = now(CHILD, p)
    crown = foot - 25
    c = x + 4
    T.put((XX >= c - 3) & (XX <= c + 3) & (YY >= crown + 9) & (YY <= crown + 16) & ~((YY == crown + 9) & (np.abs(XX - c) > 2)), 'mn_teal', np.where(XX < c - 1, 5.4, np.where(XX > c + 1, 3.0, 4.2)))
    T.put((XX >= c - 3) & (XX <= c + 3) & (YY >= crown + 16) & (YY <= crown + 19), 'mn_blue_cloth', np.where(XX < c - 1, 4.0, np.where(XX > c + 1, 2.0, 3.0)))
    for a, tone in ((c - 2, 7.6), (c + 2, 6.2)):
        T.put((XX >= a - 0.5) & (XX <= a + 1) & (YY > crown + 19) & (YY < foot), 'mn_skin', tone)
        T.put((XX >= a - 0.5) & (XX <= a + 1) & (YY == foot), 'mn_white', 6.0)
    T.sprite(HEADS[head], x + lean, crown, WEAR['child'])
    for s, (dx, up), look in ((-1, near, left), (1, far, right)):
        hx, hy = c + s * (6 - dx) - 0.5 * (s > 0), crown + 14 - up
        a, w = (c + s * 3.5, crown + 10.5), (c + s * 5, crown + 9.6) if look == 'eating' else (hx, hy)
        e = elbow(a, w, SMALL, s)
        cuff = a[0] + (e[0] - a[0]) * .55, a[1] + (e[1] - a[1]) * .55
        limb(T, (a, cuff), 2.4, 'mn_teal', 6.6 if s < 0 else 2.6)
        if look == 'eating':
            T.sprite(HELD[look], c - 7 if s < 0 else c, crown + 5, inks('mn_corn'), flip=s > 0)
            for i, j, tone in ((8, 0, 6.6), (8, 1, 4.6), (8, 2, 3.0), (9, 0, 4.6), (9, 2, 1.4)):
                T.dot(c + s * i + (s > 0), crown + 6 + j, 'mn_husk', tone)
            limb(T, (cuff, e, w), 2.0, 'mn_skin', 7.8 if s < 0 else 6.6)
            continue
        T.sprite(HELD[look], int(hx) - 1, int(hy) - 8, inks('mn_corn'), flip=s > 0 and look == 'bitten')
        T.sprite(['G.gh', 'GghH', '.gh.'], int(hx) - 1, int(hy) - 2, HUSK)
        limb(T, (cuff, e, w), 2.0, 'mn_skin', 7.8 if s < 0 else 6.6)


# a wasp: thin pale wings, a dark chest, a 1 px waist and a striped tail hanging back on a slant
WASP = {'up': ['ww.....', '.www...', '..wwkky', '..ykykk', 'ykyk.l.', 'yky....'], 'down': ['.......', '.ww....', 'wwwwkky', '..ykykk', 'ykyk.l.', 'yky....']}


def wasp(T, x, y, pose, flip=False):
    T.sprite(WASP[pose], x, y, dict(y=('mn_yellow', 6.6), k=('mn_iron', 0.4), l=('mn_yellow', 3.0), w=('mn_white', 6.6)), flip)


def husks(T, leaves, x0, foot):
    """Pulled-off husks in a heap: long pointed leaves, green and straw, bent each its own way, the far ones first."""
    for (ax, ay), (bx, by), (cx, cy), wide, ramp, tone in leaves:
        best, side = np.full((N, N), 99.0), np.zeros((N, N))
        for t in np.linspace(0, 1, 40):
            x, y = (1 - t) ** 2 * ax + 2 * t * (1 - t) * bx + t * t * cx, (1 - t) ** 2 * ay + 2 * t * (1 - t) * by + t * t * cy
            w = max(0.5, wide * (1 - t ** 2.2) / 2)
            d = np.hypot(XX - x0 - x, YY - foot + y) / w
            side = np.where(d < best, (XX - x0 - x) * 0.5 + (YY - foot + y), side)
            best = np.minimum(best, d)
        T.put(best <= 1.0, ramp, np.where(side < -0.5, tone + 1.4, np.where(side > 0.5, tone - 2.8, tone)))


# the heap, hand laid: root, bend and tip of each leaf (columns, rows above the ground), width, ramp, tone
HEAP = (((2, 3), (8, 9), (3, 14), 5, 'mn_husk', 3.4), ((11, 2), (4, 9), (9, 13), 5, 'mn_husk', 4.4), ((6, 6), (12, 12), (15, 7), 4, 'mn_canvas', 5.4), ((9, 6), (3, 12), (-1, 7), 4, 'mn_husk', 5.4),
        ((5, 4), (12, 8), (18, 4), 4.6, 'mn_husk', 4.4), ((8, 4), (3, 8), (-3, 4), 4.4, 'mn_canvas', 6.4), ((12, 2), (8, 8), (2, 7), 4.4, 'mn_husk', 6.2), ((3, 1), (9, 6), (16, 0), 4.6, 'mn_husk', 5.4), ((11, 0), (5, 5), (-1, 0), 4.4, 'mn_canvas', 6.8), ((6, -1), (12, 4), (15, -1), 4, 'mn_husk', 6.4))


PLAN = {
    True: dict(sky=((0, 0.5), (6, 3.5), (9, 7.5)), gold=((9, 8.75), (18, 5.75)), top=19, yard=47, rail=44, foot=61, rise=0, grill=(6, 48), cook=14, child=52, heap=62),
    False: dict(sky=((0, 0.25), (3, 1.25), (18, 2.25), (22, 3.5), (25, 7.5)), gold=((25, 8.0), (29, 5.5)), top=28, yard=57, rail=55, foot=72, rise=3, grill=(6, 48), cook=14, child=52, heap=66),
}
# the cobs on the grill: columns from its left end, look, husk
ROW = ((2, 'a', True), (10, 'b', False), (18, 'over', True), (26, 'a', False), (34, 'b', True))


def scene(art, p=0):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = Tones()
    rail, foot = P['rail'], P['foot']
    x0, x1 = P['grill']
    sky(T, P['sky'], P['gold'])
    field(T, P['top'], P['yard'], P['rise'])
    ground(T, P['yard'], ((x0 + 8, foot - 5, foot - 2), (P['child'] + 5, foot, foot + 1)))
    cook(T, P['cook'], rail, p, not art)
    arms(T, P['cook'], x0, rail, p, not art)
    grill(T, x0, x1, rail, foot - 1, p)
    T.put((XX >= x0) & (XX <= x1) & (YY == rail), 'mn_steel', 7.0)
    for dx, look, husk in ROW:
        cob(T, x0 + dx, rail, now(TURN, p) if dx == 18 else look, husk, now(BUTTER[dx], p) if dx in BUTTER else 0.0)
    hands(T, P['cook'], x0, rail, p, not art)
    drop = now(DRIP, p)
    if drop is not None:
        T.dot(x0 + 33, rail + drop, 'mn_corn', 9.6)
        T.dot(x0 + 33, rail + drop - 1, 'mn_corn', 8.0)
    husks(T, HEAP, 0, P['heap'])
    child(T, P['child'], foot, p)
    wx, wy = now(WASP_AT, p)
    wasp(T, x0 + wx, rail + wy, 'up' if p % 8 < 4 else 'down', flip=p == 24)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'roasting')


if __name__ == '__main__':
    skies = {'late sky': [(y, pk.shade('mn_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
