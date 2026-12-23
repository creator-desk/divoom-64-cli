"""consuegra-mills: a windmill's sails pass before the rising moon, and a lamb jumps over their shadows until everybody does; Spain, for 18 February 2029, on a 64x64 LED panel.

The picture. White windmills with dark conical caps stand at unlike distances along a bare stony ridge that falls away to the left, over the wide plain of La Mancha with a few far lights. A very large, low full moon has just come up in a violet dusk behind them. On the slope below are a shepherd of today in a rust coat, a fleece collar and a green hat, a grey sheepdog, three sheep, a lamb, and two more sheep further up.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A gust turns the near mill. Its sails pass before the moon, and their shadows sweep down the hill from right to left. The lamb jumps over the first one; the sheep look up, and the shepherd, who has eyes for the moon only, sees nothing. At the second shadow the lamb jumps, then the sheep behind it, then the next and the next. The shepherd turns round, looks at the flock, looks up at the mill, and as the shadow arrives jumps over it too, plait flying. The dog looks at the shepherd.

How the loop closes. The gust is over: the sails have turned by half a turn and rest on the same slant as before, so the shadows lie where they lay. The lamb crouches for a third one, looks up at the mill, and lets it be; the sheep graze again, and the shepherd turns back to the moon. In ten seconds a moon does not climb by a pixel, so it stands still. Nothing leaves the picture.

The shadows are worked out, not drawn: each sheep jumps in the pose in which the shadow of a sail reaches it (`crossing`). A shadow of a wheel with a low moon behind it is drawn out toward the viewer; a sail that points up falls far down the hill and sweeps sideways.

The face. Clock and date stand on the plain violet sky, which never changes; plain, moon and mills are lower, and there are two sheep fewer. Nothing changes at x 10-54 above row 28. The tale is the same in both.

Facts, from written sources (the national tourist office's page on Cerro Calderico; the encyclopedia article on the mills of Consuegra; a booklet of Alcazar de San Juan on the mills of the region; a paper of the region of Murcia on sails of this kind). Twelve of thirteen mills are left on the ridge, most of them built in the first half of the 19th century. The wall of such a mill is about eight metres high without its wooden cap; the whole stands 10 to 12 m. Four lattice sails, given as six by two metres for one of this kind, are covered with canvas; the cap is turned into the wind by hand.

Where it departs from them. Five mills are shown, standing closer together. The castle on the same ridge is left out. The moon is drawn many times too large, as it seems to the eye when it is low. Shepherd and flock stand much nearer to us than the mill, at about 13 px to the metre, so the slope between is longer than it looks. The sails here are nearly as long as the wall is high. The resting mills have no canvas on. The sheep have dark heads and legs, which is a likeness of no breed; the sheep of La Mancha are mostly pale faced.

Sizes. The near wall is 17 rows in the art, 2 px to the metre; the shepherd is 23 rows, the ewe 14 px long, the lamb 9.

Set here: the ramps sp_violetdusk, sp_harvestmoon, sp_millwall, sp_millcap, sp_moonslope, sp_duskplain, sp_nightfleece, sp_darkface, sp_carea; `turned`, `lean`, `crossing`, `sky`, `plain`, `slope`, `mill`, `sails`, `sweep`, `animal`, `flock`, `dog`, `shepherd`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'consuegra-mills'
FRAMES, SPEED = 48, 200
META = {"title": "The Mills at Consuegra", "category": "nature",
        "description": "A full moon comes up behind the white windmills on the ridge at Consuegra. One mill turns, and the shadows of its sails sweep down the hill over a flock of sheep: a lamb jumps over them, and soon it is not the only one. "
                       "#consuegra #windmill #pixelart"}
# the series' light text pair, for a dark sky
TEXT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this design
    'sp_violetdusk': pk.make_ramp(['#1E1C4A', '#3A3274', '#66509A', '#A06E9E', '#D69A9A', '#F6C8A4']),      # the eastern sky after sunset: ink violet (0-1), violet (2-4), mauve rose (6), dusty rose (8), peach haze at the horizon (10)
    'sp_harvestmoon': pk.make_ramp(['#6A4668', '#A8685E', '#DE9A62', '#F6C878', '#FEE6A6', '#FFF8DC']),      # a low full moon: seas of dull copper (3-4), amber (5-6), pale gold (7-8), cream (10)
    'sp_millwall': pk.make_ramp(['#2C2858', '#4C4684', '#7670AC', '#A69CC4', '#E6CCB8', '#FFF0CC']),      # whitewash with the moon behind it: ink violet (0-1), violet (3-4), lilac (5-6), rim in the moonlight (8-10)
    'sp_millcap': pk.make_ramp(['#14101E', '#2A1E30', '#4A3240', '#7A5450', '#BA8868', '#F2CC98']),      # a dark plank cap: black plum (0-2), brown (4-5), moonlit edge (8-10)
    'sp_moonslope': pk.make_ramp(['#17143A', '#2C2450', '#473A66', '#6C5674', '#A08078', '#E4BE94']),      # a stony hillside under the moon: ink violet (0-1), plum (2-3), mauve brown (4-5), dry grass in the moonlight (7-8), glint (10)
    'sp_duskplain': pk.make_ramp(['#201C48', '#37295A', '#55406E', '#7A5C80', '#A87E92', '#D6A6A2']),      # a wide dry plain after sunset: ink violet (0-1), plum (2-4), mauve (6), haze (8-10)
    'sp_nightfleece': pk.make_ramp(['#3A3264', '#5A4E80', '#7E729C', '#AC9CB2', '#E6CEB6', '#FFF2D0']),      # fleece with the moon behind it: violet shade (0-3), lilac grey (4-5), moonlit edge (7-10)
    'sp_darkface': pk.make_ramp(['#120C1C', '#281A2C', '#44303E', '#6E5054', '#AA8272', '#E4C4A0']),      # the dark face and legs of a sheep: black plum (0-2), brown (4-5), moonlit (7-8)
    'sp_carea': pk.make_ramp(['#12121E', '#2A2C40', '#4A5068', '#747E94', '#B0B4BC', '#F0E8DC']),      # a grey merle sheepdog of La Mancha: ink (0-1), slate (3-4), blue grey (5-6), silver edge (8-10)
    # ---- the series' own, unchanged
    'sp_sheep': pk.make_ramp(['#54466C', '#8C7C9C', '#C0B0BA', '#E4D4C4', '#F8ECD2', '#FFFAE8']),
    'sp_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'sp_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'sp_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'sp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sp_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'sp_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'sp_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'sp_podenco': pk.make_ramp(['#35142A', '#6E2E30', '#B8562E', '#E08848', '#F6BE84', '#FFE8C8']),
})
# drawn in quarter steps
FINE = ('sp_violetdusk',)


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version
# horizon: the plain's far edge; moon: middle and radius; mill: the turning one (middle column, foot row, height of its wall, half width of its wall, length of a sail);
# hub: where the shadow of the axle lies on the slope; stretch: how far a shadow leans for each row further down; others: resting mills (middle, foot, wall, half width, sail, slant)
PLAN = {
    True: dict(horizon=34, moon=(31, 20, 10.6), mill=(45, 38, 17, 5.2, 14.4), hub=(47, 47), stretch=2.5, crest=[(0, 47), (6, 43), (11, 40), (17, 39), (24, 39.4), (32, 38.4), (40, 37), (50, 37), (57, 35.4), (64, 34)],
               others=[(19, 38, 8, 2.4, 7.4, 37), (13, 39, 5, 1.5, 4.4, 52), (59.6, 34, 6, 1.8, 5.8, 33)],
               sky=[(0, .6), (10, 2.0), (18, 3.6), (26, 5.8), (34, 8.6)],
               lamb=(52, 61), small=(43, 50), ewe=(35, 62), mid=(25, 56), dog=(13, 62), who=(2, 63), far=[(57, 42), (19, 46)]),
    False: dict(horizon=43, moon=(32, 37, 7.6), mill=(46, 47, 10, 3.6, 7.8), hub=(47, 51), stretch=3.4, crest=[(0, 54), (6, 51), (11, 49), (17, 48), (24, 48), (32, 47.4), (40, 46), (50, 46), (57, 45), (64, 44)],
                others=[(22, 47, 6, 1.8, 5.8, 37), (16, 48, 4, 1.3, 3.8, 52), (59.6, 44, 5, 1.6, 4.8, 33)],
                sky=[(0, .7), (12, 1.8), (25, 3.3), (32, 5.2), (43, 8.6)],
                lamb=(53, 62), ewe=(37, 62), mid=(25, 58), dog=(13, 62), who=(2, 63), far=[(55, 51)]),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the wind: how far the sails have turned at each pose; two gusts' worth, half a turn in all, so that they rest as they did before
START, STOP = 0.0, 25.0


def turned(p):
    """Degrees the sails have turned at pose p: they set off slowly, run evenly and slow down again."""
    t = np.clip((p - START) / (STOP - START), 0, 1)
    a, b = .1, .12
    e = np.where(t < a, t * t / (2 * a), np.where(t > 1 - b, 1 - a / 2 - b / 2 - (1 - t) ** 2 / (2 * b), t - a / 2))
    return 180.0 * float(e / (1 - a / 2 - b / 2))


REST = 31.0          # the first sail stands this far to the right of upright


def lean(plan, x, y):
    """The slant of the sail, in degrees from upright, whose shadow lies at a place on the slope."""
    hx, hy = plan['hub']
    return np.degrees(np.arctan2((x - hx) / (y - hy) - .3, plan['stretch']))


def crossing(plan, x, y, turn):
    """The pose at which the shadow of the first sail (turn 0) or of the next one (turn 1) passes a place."""
    want = REST + 90 * turn - lean(plan, x, y)
    ps = np.linspace(START, STOP, 961)
    return float(np.interp(want, [turned(q) for q in ps], ps))


# ---- sky, moon and plain
SEAS = [(-4.6, -3.0, 4.2, 2.5, .95), (-.6, -6.2, 2.8, 1.3, -.2), (.4, 3.4, 2.9, 1.2, .55)]


def sky(T, art):
    plan = PLAN[art]
    mx, my, r = plan['moon']
    s = sky_steps(plan['sky'], YY)
    d = np.hypot(XX - mx, (YY - my) * 1.15)
    s = s + (1.5 if art else .9) * np.exp(-np.maximum(d - r, 0) / (5.0 if art else 3.2)) * np.clip((YY - (0 if art else 27)) / 6.0, 0, 1)
    T.put(YY >= 0, 'sp_violetdusk', whole(s, 4))
    disc = np.hypot(XX - mx, YY - my) <= r
    v = 8.3 - .13 * (YY - my + r)                                             # redder toward the horizon
    k = r / 10.6
    sea = np.zeros((N, N), bool)
    for x, y, a, b, t in SEAS:
        u, w = (XX - mx) / k - x, (YY - my) / k - y
        u, w = u * np.cos(t) + w * np.sin(t), w * np.cos(t) - u * np.sin(t)
        n = 1.0 + .5 * (vn(XX / k, YY / k, 2.2, 17) - .5)
        sea |= np.hypot(u / a, w / b) < n
    v = v - 1.2 * sea
    T.put(disc, 'sp_harvestmoon', whole(v, 2))


LIGHTS = {True: [(1, 38), (8, 35), (28, 36), (36, 36), (54, 35)], False: [(1, 46), (12, 45), (27, 45), (37, 45), (53, 44)]}


def plain(T, art):
    h = PLAN[art]['horizon']
    on = YY >= h
    d = YY - h
    field = vn(XX / (3.0 + 1.6 * d) + .8 * d, np.floor(d / 1.5) * 3.7, 1.0, 23) - .5
    T.put(on, 'sp_duskplain', whole(np.maximum(7.2 - .8 * d, 3.4) + 3.4 * field * np.clip(d / 2.0, .2, 1), 2))
    hills = np.round(h - 1.6 * vn(XX, XX * 0, 7.0, 24) - .3)                      # low hills on the far side
    T.put((YY >= hills) & (YY < h) & (np.hypot(XX - PLAN[art]['moon'][0], YY - PLAN[art]['moon'][1]) > PLAN[art]['moon'][2]), 'sp_duskplain', 6.0)
    for x, y in LIGHTS[art]:
        T.dot(x, y, 'sp_harvestmoon', 6.6)


# ---- the ridge and its stony slope
TUFTS = {True: [(28, 45), (37, 47), (62, 51), (14, 49), (31, 63), (55, 41), (3, 53)], False: [(28, 51), (37, 50), (62, 55), (31, 63), (12, 54)]}
ROCKS = {True: [(29, 41, 5, 2), (52, 39, 6, 2), (9, 46, 5, 2), (60, 56, 4, 2), (35, 43, 3, 1), (19, 51, 3, 1), (63, 63, 5, 2), (57, 49, 3, 1)],
         False: [(29, 49.6, 4, 1), (53, 48, 5, 1), (9, 53, 4, 1), (60, 57, 3, 1), (63, 63, 5, 2)]}


def slope(T, art):
    plan = PLAN[art]
    top = np.round(curve(plan['crest'], XX) + 1.1 * (vn(XX, XX * 0, 2.6, 31) - .5))
    on = YY >= top
    d = YY - top
    beds = vn((XX + YY * 1.7) / 7.0, YY / 1.7, 1.0, 32) - .5
    grain = vn(XX / 1.8, YY, 1.0, 33) - .5
    T.put(on, 'sp_moonslope', whole(5.1 - .02 * d + .6 * beds + .5 * grain, 2))
    T.put(on & (d < 1), 'sp_moonslope', whole(6.8 + 1.4 * (vn(XX, XX * 0, 1.7, 34) - .5), 2))
    for x, y, w, h in ROCKS[art]:
        body = (np.hypot((XX - x) / w, (YY - y) / (h + .6)) + .5 * (vn(XX, YY, 1.6, 40 + x) - .5) < 1) & on
        T.put(body, 'sp_moonslope', 3.0)
        T.put(body & ~shifted(body, 0, 1), 'sp_moonslope', 7.4)
        T.lift(shifted(body, 0, 1) & ~body & on, -1.4)
    for x, y in TUFTS[art]:
        for dx, dy, v in ((0, 0, 3.4), (1, 0, 3.4), (2, 0, 3.8), (-1, -1, 6.6), (1, -1, 6.0), (2, -1, 6.4), (3, -2, 7.0)):
            T.dot(x + dx, y + dy, 'sp_moonslope', v)


# ---- the mills
def mill(T, x, foot, wall, half, long):
    """A round whitewashed tower with a dark cone: the moon is behind it, so only its edge toward the moon is bright."""
    top = foot - wall
    near = half > 3
    on = (np.abs(XX - x) <= half + .3 * (YY - top) / wall) & (YY > top) & (YY <= foot)
    u = (XX - x) / half
    T.put(on, 'sp_millwall', whole(np.interp(u, [-1, -.7, -.2, .5, 1], [7.0, 6.0, 5.2, 4.4, 3.8]), 2))
    if near:
        T.put(on & ~shifted(on, 1, 0), 'sp_millwall', 8.4)
    rows = [1, 3, 5, 7, 7, 9, 11, 13] if half > 5 else [1, 3, 5, 7, 9] if near else [1, 3, 5, 7] if half > 2 else [1, 3, 5]      # the cone, from its point down
    high, mid = len(rows), np.floor(x + .5)
    cone = np.zeros((N, N), bool)
    for i, w in enumerate(rows):
        cone |= box(mid - w // 2, top - high + 1 + i, mid + w // 2, top - high + 1 + i)
    T.put(cone, 'sp_millcap', 3.0 if near else 2.6)
    if near:
        T.lift(cone & (np.floor((XX - x) * 3.0 / np.maximum(1.0, (half + 1) * (1 - (top - YY) / (high + 1)))) % 2 == 0), -1.2)   # planks that run up to the point
        T.put(cone & ~shifted(cone, 1, 0), 'sp_millcap', 7.2)
        T.put((YY == top + 1) & on, 'sp_millwall', 2.6)                       # shade under the cap
        a = x + half * .42
        T.put(box(round(a) - (half > 4), foot - (4 if half > 4 else 2), round(a), foot), 'sp_millcap', 1.6)              # the door
        T.put(box(round(x - half * .5), foot - wall * .45, round(x - half * .5), foot - wall * .45 + .9), 'sp_millcap', 2.4)   # one small window
    else:
        T.put(cone & ~shifted(cone, 1, 0), 'sp_millcap', 5.0)


def sails(im, x, y, long, slant, near):
    """Four lattice sails round an axle at (x, y), laid over the picture in quarter shares of a pixel. The wheel is seen a little from the side and from below, so no two arms are square to each other."""
    k = 6
    g = (np.arange(N * k) + .5) / k - .5
    gx, gy = np.meshgrid(g, g)
    u = (gx - x) / .92
    v = gy - y + .28 * u
    spar, bars, cloth = (np.zeros((N, N)) for _ in range(3))
    half = (.19 if near else .17) * long
    n = 5 if long > 10 else 3
    for a in (slant, slant + 90, slant + 180, slant + 270):
        s, c = np.sin(np.radians(a)), np.cos(np.radians(a))
        r, w = u * s - v * c, u * c + v * s
        r = np.where(near | (r > .34 * long), r, -1)
        q = (r - .24 * long) / (.76 * long) * n
        sail = (q > 0) & (q < 1.02 * n) & (np.abs(w) < half)
        for out, m in ((spar, (r > 0) & (r < long) & (np.abs(w) < .5)), (bars, sail & (np.abs(q - np.round(q)) < .17) & near), (cloth, sail)):
            np.maximum(out, m.reshape(N, k, N, k).mean((1, 3)), out)
    lum = im @ np.array([.299, .587, .114])
    if near:                                                                  # canvas lets the moon through
        glow = np.clip((lum - 150) / 60, 0, 1)[..., None]
        canvas = rgb(pk.shade('sp_millwall', 6.4)) * (1 - glow) + rgb(pk.shade('sp_harvestmoon', 5.2)) * glow
        lay(im, .85 * cloth, canvas)
        lay(im, .7 * bars, rgb(pk.shade('sp_millcap', 3.4)))
    else:
        lay(im, .3 * cloth, rgb(pk.shade('sp_millwall', 2.6)))
    lay(im, .95 * spar, rgb(pk.shade('sp_millcap', 2.4) if near else pk.shade('sp_millwall', 2.6)))


def lay(im, share, colour):
    """Lay a colour over the picture in quarter shares."""
    a = (np.round(share * 8) / 8)[..., None]
    im[:] = im * (1 - a) + colour * a


def sweep(T, art, slant):
    """The shadow of tower and wheel on the slope, drawn out toward us: a sail that points up falls far down the hill and sweeps sideways over the flock."""
    plan = PLAN[art]
    x, foot, wall, half, long = plan['mill']
    hx, hy = plan['hub']
    down = YY - hy
    grow = 1 + np.clip(YY - foot, 0, 40) / (24.0 if art else 16.0)            # nearer to us, wider
    side = XX - hx - .3 * down
    high = plan['deep'] if 'deep' in plan else (64 - hy + 5)
    up = np.where(down > 0, down / high, down / (hy - foot) * .75)            # height in the wheel, -1 to 1
    across = side / (plan['stretch'] * high * np.where(down > 0, 1, .55))
    dark = np.zeros((N, N))
    for a in (slant, slant + 90, slant + 180, slant + 270):
        s, c = np.sin(np.radians(a)), np.cos(np.radians(a))
        r, w = across * s + up * c, across * c - up * s
        lim = .15 * (1 + .25 * np.clip(r, 0, 1))
        dark = np.maximum(dark, np.clip((lim - np.abs(w)) / .05, 0, 1) * ((r > .12) & (r < 1.45)))
    tower = np.clip((half * grow * .9 - np.abs(side)) / 1.2, 0, 1) * (YY > foot - 1) * (down < 1.5)
    dark = np.maximum(dark, tower)
    T.lift(T.isa('sp_moonslope') & (dark > 0), -whole(2.3 * dark, 2))


# ---- the flock, all looking to the right, where the shadows come from
EWE = {
    'graze': ['...wwwwwww.....',
              '.wwwwwwwwwww...',
              'wwwwwwwwwwwwe..',
              'wwwwwwwwwwwwrr.',
              'twwwwwwwwwwwrkr',
              't.wwwwwwwww.rrr',
              '..r.f...r.f..rn',
              '..r.f...r.f....',
              '..h.h...h.h....'],
    'look': ['...........rrr.',
             '..........eerkr',
             '...........rrrn',
             '...wwwwwwwwwr..',
             '.wwwwwwwwwwww..',
             'wwwwwwwwwwwww..',
             'wwwwwwwwwwww...',
             'twwwwwwwwwww...',
             't.wwwwwwwww....',
             '..r.f...r.f....',
             '..r.f...r.f....',
             '..h.h...h.h....'],
    'hop': ['............rrr.',
            '...........eerkr',
            '............rrrn',
            '....wwwwwwwwwr..',
            '..wwwwwwwwwwww..',
            '.wwwwwwwwwwwww..',
            'wwwwwwwwwwwww...',
            'twwwwwwwwwwwrr..',
            't.wwwwwwwww.ffh.',
            '.rrff........h..',
            'h.h.............'],
}
MID = {
    'graze': ['...wwwww....',
              '.wwwwwwwww..',
              'wwwwwwwwwe..',
              'twwwwwwwwrr.',
              't.wwwwwwrrkr',
              '..rf..rf.rrn',
              '..hh..hh....'],
    'look': ['.........rr.',
             '........erkr',
             '........wrrn',
             '..wwwwwwww..',
             'wwwwwwwwww..',
             'wwwwwwwwww..',
             'twwwwwwww...',
             '..rf..rf....',
             '..hh..hh....'],
    'hop': ['.........rr.',
            '........erkr',
            '........wrrn',
            '...wwwwwww..',
            '.wwwwwwwww..',
            'wwwwwwwwww..',
            'twwwwwwwrfh.',
            '.rf....h....',
            'h.h.........'],
}
LAMB = {
    'look': ['......rr..',
             '....eerkr.',
             '......rrrn',
             '.wwwwwww..',
             'wwwwwwww..',
             'twwwwwww..',
             '..r.f.rf..',
             '..r.f.rf..',
             '..h.h.hh..'],
    'up': ['.......rkn',
           '....eerrr.',
           '.....rrr..',
           '.wwwwwww..',
           'wwwwwwww..',
           'twwwwwww..',
           '..r.f.rf..',
           '..r.f.rf..',
           '..h.h.hh..'],
    'low': ['......rr..',
            '....eerkr.',
            '.wwwwwrrrn',
            'wwwwwwww..',
            'twwwwwwwr.',
            '.rr.f..f.h',
            'h..h...h..'],
    'hop': ['.......rr..',
            't....eerkr.',
            '.t.....rrrn',
            '.wwwwwwww..',
            '.wwwwwwwwrh',
            '..wwwwww.f.',
            '.rr.f.....h',
            'h..h.......'],
    'graze': ['..wwwww...',
              '.wwwwwww..',
              'wwwwwwwee.',
              'twwwwwwrr.',
              '..r.f.rrkr',
              '..r.f.rfrn',
              '..h.h.hh..'],
}
FAR = ['.www...', 'wwwwwe.', 'wwwwwrr', '.r..r.r']


def animal(S, rows, x, foot, base=3.4, dim=0.0):
    """A sheep from its letters; the moon behind it lights the upper edge, the side toward us lies in violet shade."""
    A = Tones()
    w = max(len(r) for r in rows)
    A.sprite([r.ljust(w, '.') for r in rows], x, foot, dict(w=('sp_nightfleece', base), t=('sp_nightfleece', base + .6), r=('sp_darkface', 4.0), f=('sp_darkface', 2.2), h=('sp_darkface', .8), e=('sp_darkface', 5.2), k=('sp_darkface', 8.6), n=('sp_darkface', .4)))
    wool = A.isa('sp_nightfleece')
    A.lift(wool, 1.0 * (vn((XX - x) / 1.7, (YY - foot) / 1.3, 1.0, 86) - .5))
    above = wool & ~shifted(wool, 0, 1)
    A.lift(above, 3.0)
    A.lift(wool & ~above & ~shifted(wool, 0, 2), 1.0)
    A.lift(wool & ~shifted(wool, 0, -1), -1.2)
    face = A.isa('sp_darkface') & (A.step > 3) & (YY < foot - 3)
    A.lift(face & ~shifted(A.step >= 0, 0, 1), 2.8)
    merge(S, A, dim)


def merge(S, A, dim=0.0):
    for i, name in enumerate(A.names):
        m = (A.step >= 0) & (A.name == i)
        if m.any():
            S.put(m, name, A.step - dim)


def middle(rows):
    return (max(len(r) for r in rows) - 3) / 2.0


def state(plan, who, p, turn):
    """How far a sheep is in its hop over the shadow of a turn: poses since it left the ground."""
    x, foot = plan[who]
    rows = {'lamb': LAMB['look'], 'small': MID['look'], 'mid': MID['look'], 'ewe': EWE['look']}[who]
    return p - int(np.floor(crossing(plan, x + middle(rows), foot - .5, turn)))


def flock(S, art, p):
    plan = PLAN[art]
    for i, (x, y) in enumerate(plan['far']):
        ground(S, x, y, 6)
        animal(S, FAR, x, y, 3.2, .3)
    for who, table in (('small', MID), ('mid', MID), ('ewe', EWE), ('lamb', LAMB)):
        if who not in plan:
            continue
        x, foot = plan[who]
        q0, q1 = state(plan, who, p, 0), state(plan, who, p, 1)
        lamb = who == 'lamb'
        up = 0
        if q1 in (0, 1) or (lamb and q0 in (0, 1)):
            kind, up = 'hop', 4 if lamb else {0: 2, 1: 4}[q1] if who == 'ewe' else 3
        elif lamb:
            kind = 'low' if q0 in (-1, 2) or q1 == -1 or p in (24, 25) else 'up' if 26 <= p <= 28 else 'graze' if p == 30 else 'look'
        elif q1 < 0:
            first = {'small': 5, 'ewe': 6, 'mid': 13}[who]                    # one after another they look up
            kind = 'look' if p >= first else 'graze'
        else:
            kind = 'look' if p < {'small': 27, 'ewe': 29, 'mid': 28}[who] else 'graze'
        ground(S, x, foot, middle(table['look']) * 2 + 1)
        animal(S, table[kind], x, foot - up, 3.4 if not lamb else 3.8, .2 if who == 'small' else 0)


def ground(S, x, foot, wide):
    """The dark place on the grass under an animal or a person."""
    S.under.append((x, foot, wide))


# ---- the dog, a grey shepherd's dog of the country
DOG = {
    'right': ['...gggg....',
              '..aggggg...',
              '.aaggkgwnn.',
              '.aagggwwwww',
              '.aaggwwwww.',
              '...gggww...',
              '..ggggww...',
              '..ggggww...',
              '.gggggww...',
              '.ggggdgw...',
              'dgggg.gw...',
              'dd.gg.ww...'],
    'left': ['....gggg...',
             '...ggggga..',
             '...ggkggaa.',
             '.nnwwgggaa.',
             '.wwwwwggaa.',
             '...gwwgg...',
             '..ggwwgg...',
             '..ggggww...',
             '.gggggww...',
             '.ggggdgw...',
             'dgggg.gw...',
             'dd.gg.ww...'],
    'tilt': ['..aggg.....',
             '.aagggg.a..',
             '.aaggkgga..',
             '..agggwwnn.',
             '...ggwwwwww',
             '...ggwwwww.',
             '..ggggww...',
             '..ggggww...',
             '.gggggww...',
             '.ggggdgw...',
             'dgggg.gw...',
             'dd.gg.ww...'],
}
DOG_AT = {0: 'right', 5: 'tilt', 7: 'right', 17: 'tilt', 19: 'right', 23: 'left', 29: 'right'}


def dog(S, art, p):
    x, foot = PLAN[art]['dog']
    ground(S, x, foot, 9)
    A = Tones()
    A.sprite(DOG[at_pose(DOG_AT, p)], x, foot, dict(g=('sp_carea', 5.0), a=('sp_carea', 2.2), d=('sp_carea', 3.0), t=('sp_podenco', 4.6), w=('sp_carea', 7.6), k=('sp_carea', 0), n=('sp_carea', 0)))
    on = A.step >= 0
    A.lift(on & ~shifted(on, 0, 1) & A.isa('sp_carea') & (A.step > 3) & (A.step < 7), 2.0)
    A.lift(A.isa('sp_carea') & ~shifted(on, 1, 0) & (A.step < 7), 1.0)
    merge(S, A)


# ---- the shepherd
INK = dict(g=('sp_cloth_green', 5.4), G=('sp_cloth_green', 3.4), k=('sp_hair', 1.2), K=('sp_hair', 2.8), s=('sp_skin', 4.6), l=('sp_skin', 5.8), S=('sp_skin', 3.6), n=('sp_skin', 6.2), m=('sp_skin', 2.2), e=('sp_hair', 0),
           c=('sp_sheep', 5.0), C=('sp_sheep', 7.0), o=('sp_cloth_rust', 5.0), O=('sp_cloth_rust', 3.4), q=('sp_cloth_rust', 6.6), p=('sp_cloth_rust', 2.4), j=('sp_denim', 3.4), J=('sp_denim', 2.0), b=('sp_darkwood', 2.6), y=('sp_paint_yellow', 5.0), h=('sp_skin', 5.0))
HEADS = {
    'back': ['...gggg....', '..gggggg...', '..gggggg...', '..GGGGGG...', '..kKkkKk...', '..kkkkkk...', '..skkkks...', '...sKks....', '...sKks....'],
    'side': ['...gggg....', '..gggggg...', '..gggggg...', '..GGGGGG...', '..kksssl...', '..kksses...', '..kkssssn..', '..kksssm...', '...kSss....'],
    'high': ['..gggg.....', '.gggggg....', '.gggggG....', '.GGGGssl...', '..kksses...', '..kksssln..', '..kkssss...', '..kksssm...', '...kSss....'],
    'glad': ['...gggg....', '..gggggg...', '..gggggg...', '..GGGGGG...', '..kksssl...', '..kksses...', '..kksssln..', '..kkssmm...', '...kSss....'],
}
BODY = {
    'back': ['..ccKkcc...', '.oooKkoo...', 'qooookKooO.', 'qooookkooO.', 'qooooKkoOO.', 'qOoooyyoOO.', 'qOooooooOO.', '.hooooooh..', '..OOOOOO...'],
    'side': ['..cccccC...', '.oooooooq..', '.oOqqoooq..', '.oOqqOooq..', '.oOqqOooq..', '.oOqqOooq..', '.ooOqqOoq..', '.oooChhpp..', '.OOOOOOOO..'],
    'hop': ['..cccccC...', '.oooooqqqCh', '.oooooqqqCh', '.ooooOOO...', '.oooooooq..', '.oooooooq..', '.ooooooop..', '.OOOOOOOO..'],
}
LEGS = {
    'stand': ['..jjj.jj...', '..jjj.jj...', '..jjj.jj...', '..jjj.jj...', '..bbb.bbb..'],
    'bend': ['..jjjjjj...', '..jjj.jjj..', '..jj..jj...', '..bbb.bbb..'],
    'hop': ['..jjjjjjj..', '..jjj.jjjb.', '.jjj...bb..', 'bbb........'],
}
# pose since the moment the shadow reaches the shepherd: head, body, legs, rows off the ground
WHO_AT = {-99: ('back', 'back', 'stand', 0), -7: ('side', 'side', 'stand', 0), -4: ('high', 'side', 'stand', 0), -1: ('side', 'side', 'bend', 0), 0: ('glad', 'hop', 'hop', 4), 2: ('glad', 'side', 'bend', 0), 3: ('glad', 'side', 'stand', 0),
          4: ('side', 'side', 'stand', 0), 6: ('back', 'back', 'stand', 0)}


def shepherd(S, art, p):
    plan = PLAN[art]
    x, foot = plan['who']
    q = p - int(np.floor(crossing(plan, x + 5, foot - .5, 1)))
    h, b, g, up = at_pose(WHO_AT, q)
    ground(S, x + 1, foot, 9)
    A = Tones()
    rows = HEADS[h] + BODY[b] + LEGS[g]
    A.sprite(rows, x, foot - up, INK)
    on = A.step >= 0
    if b != 'back':                                                           # the plait hangs down the back, and flies up in the jump
        top = foot - up - len(rows) + 1 + 9
        for dx, dy in (((1, 0), (0, 0), (0, -1), (-1, -1), (-1, -2)) if g == 'hop' else ((1, 1), (1, 2), (1, 3))):
            A.dot(x + dx, top + dy, 'sp_hair', 1.6)
        A.dot(x + (-1 if g == 'hop' else 1), top + (-3 if g == 'hop' else 4), 'sp_paint_yellow', 5.0)
    A.lift(on & ~shifted(on, 0, 1) & (A.isa('sp_cloth_green', 'sp_cloth_rust')), 1.4)
    merge(S, A)


_STILL = {}


def still(art):
    """All that never moves."""
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        plain(T, art)
        slope(T, art)
        for x, foot, wall, half, long, slant in PLAN[art]['others']:
            mill(T, x, foot, wall, half, long)
        mill(T, *PLAN[art]['mill'])
        _STILL[art] = T
    return _STILL[art]


def axle(m, near=True):
    x, foot, wall, half, long = m[:5]
    return x - .1 * half, foot - wall - (.2 if near else 0) * half


def scene(p, art):
    p %= BEATS
    plan = PLAN[art]
    T = still(art).copy()
    slant = REST - turned(p)
    sweep(T, art, slant)
    S = Tones()
    S.under = []
    flock(S, art, p)
    dog(S, art, p)
    shepherd(S, art, p)
    for x, foot, wide in S.under:
        T.lift((np.hypot((XX - x - wide / 2.0) / (wide / 2.0 + 1), (YY - foot - .3) / 1.3) < 1) & T.isa('sp_moonslope'), -1.2)
    im = np.zeros((N, N, 3))
    T.lay(im)
    for m in plan['others']:
        sails(im, *axle(m, False), m[4], m[5], False)
    sails(im, *axle(plan['mill']), plan['mill'][4], slant, True)
    S.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the mills')


if __name__ == '__main__':
    skies = {'violet dusk': [(y, pk.shade('sp_violetdusk', float(np.interp(y, *zip(*PLAN[False]['sky']))))) for y in (4, 24)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
