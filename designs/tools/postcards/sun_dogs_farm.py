"""sun-dogs-farm: a ring of light and two mock suns stand round a low sun over a snowy farmyard; a farmer comes back for a forgotten pail, and the dog knows where to look; North Dakota, for 9 January 2029, on a 64x64 LED panel.

The picture. A hazy morning at twenty below. The low sun stands over the level horizon, and round it the ring of 22 degrees fills the panel from side to side: thin, uneven, red on its inner side, the sky a little darker inside it, its lower part behind the ground. On the ring at either side, level with the sun, stands a mock sun, red toward the sun, with a short white tail that points away from it. Under it lie a windbreak white with frost, a red barn with snow on its roof, and the yard; ice crystals swell and fade in the air.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The farmer has two pails and the dog sits beside one of them. The farmer looks at the ring, the other pail held up before the sun, so that only its glow stands round the pail. The haze thins and the ring fades; the farmer lowers the pail, puts the chin into the scarf and sets off for the barn, seeing nothing but the snow. The dog looks after them, looks at the pail that was left behind, and looks up again, for the ring is coming back.
Halfway to the barn the farmer finds one mitten empty, turns, comes back, reaches for the pail, and follows the dog's nose upward instead. Dazzled: eyes shut, a mitten against the light. Then up goes the pail, the eyes open, and the ring and both mock suns are at their brightest.

How the loop closes. Nothing and nobody leaves the picture. The wonder makes the farmer forget the pail, and the forgotten pail brings the farmer back to the wonder. The ring fades and returns with the haze, by small steps over seconds.

The face. The same tale. The clock and the date stand inside the ring on plain haze, with the dark text pair; the top of the ring passes behind the clock's outer digits and stands still there, and only its lower sides, below and outside the text's space, brighten and fade. In the art version the whole arc does, and the sky is deeper.

Facts, from written sources (the encyclopedia articles on the 22-degree halo and on sun dogs; the Atmospheric Optics site; the American breed standard for border collies). No light is bent by less than 22 degrees, so the sky inside the ring is darker and its inner edge is sharp and red. Mock suns stand level with the sun, on the ring while the sun is low and farther out as it climbs, and are red on the side toward it. Crystals of ice near the ground, diamond dust, make them on very cold mornings. Observers are told to hide the sun behind something before they look for a halo: here it is a pail.

Sizes. 22 degrees are 26.8 px, 1.22 px to the degree, so the sun stands about 6 degrees high. The farmer is 25 px from boots to bobble, about 13 px to the metre; the dog sits 14 px high.

Where it departs from them. The sun's disc is 5 px across, about eight times its true half degree, as glare makes it look. The dog is about a third too large and the pails are 7 px, half a metre, instead of 28 cm, so that they can act; the one held up is drawn two rows taller again, tipped, so that it hides the whole disc. The farmer and the dog are drawn from the side although the sun stands behind them. A haze can thicken and thin within minutes; here it takes seconds.

Drawn here: `sky`, `halo` (ring and mock suns laid over the sky, with one number for their strength), `far`, `ground`, `pail`, `farmer`, `dog`, `breath`, `crystals`, and the tables of the tale.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sun-dogs-farm'
FRAMES, SPEED = 48, 200
META = {"title": "Sun Dogs", "category": "nature",
        "description": "Twenty below on the northern plains: a ring of light and two bright mock suns stand round the low sun over a farmyard. A farmer comes back for a forgotten pail, and the dog knows where to look. "
                       "#sundogs #halo #pixelart"}
# the series' text pairs: light for apricot dawn, blue and pink dusk, night and lamplit walls; dark for pale winter days
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'nd_halo': pk.make_ramp(['#54709A', '#8098BA', '#B4B8C4', '#E4CDA8', '#FBE4B0', '#FFFAE0']),
    'nd_barnred': pk.make_ramp(['#2C1A36', '#54283C', '#86383C', '#B45C4E', '#DA9A7C', '#FFE2B8']),
    'nd_berry': pk.make_ramp(['#3C1034', '#7C1E4C', '#C23A68', '#EA7490', '#F8B2B4', '#FFE4DA']),
    'nd_collie': pk.make_ramp(['#0E0E1E', '#20223A', '#474C6C', '#9AA0B8', '#DEDDE0', '#FFFBF0']),
    'nd_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
    'nd_yardsnow': pk.make_ramp(['#3E4C80', '#6476AC', '#90A0CA', '#C2C4D8', '#F2DCCA', '#FFF2DC']),
    'nd_moss': pk.make_ramp(['#182830', '#2E4C3C', '#567A42', '#8AA652', '#C4D08A', '#F0F2CC']),
    # ---- from Illinois and Pennsylvania through France (fr_*), unchanged
    'nd_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'nd_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nd_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'nd_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'nd_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nd_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nd_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'nd_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'nd_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    # ---- France's own (fr_*), unchanged
    'nd_frostshade': pk.make_ramp(['#2E3452', '#4A5474', '#6E7EA0', '#9AAEC6', '#C6D4E0', '#EEF2EE']),
    # ---- New Hampshire's own (nh_*), unchanged
})
# drawn in quarter steps
FINE = ('nd_halo', 'nd_drift', 'nd_yardsnow')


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))


# ---- the plan of each version

# sun: column and row of the sun, the middle of the ring; r: the ring's radius; hor: the row of the horizon; foot: the row the farmer and the dog stand on; sky: (row, step) stops on nd_halo; dark: how much darker the sky is inside the ring
PLAN = {
    True: dict(sun=(32.0, 30.0), r=26.8, hor=37, foot=62, sky=[(0, 0.9), (11, 1.25), (23, 1.9), (31, 2.7), (37, 3.9)], dark=0.5),
    False: dict(sun=(32.0, 30.0), r=26.8, hor=37, foot=62, sky=[(0, 1.85), (24, 1.95), (30, 2.4), (37, 3.6)], dark=0.3),
}
SNOW = 'nd_yardsnow'


def oval(cx, cy, a, b):
    return ((XX - cx) / a) ** 2 + ((YY - cy) / b) ** 2 <= 1


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def cloth(T, on, name, v, lit=0.9, dark=0.8):
    """A piece of clothing: light from above, shade along its lower edge."""
    T.put(on, name, v)
    T.lift(on & ~shifted(on, 0, 1), lit)
    T.lift(on & ~shifted(on, 0, -1), -dark)


# ---- the sky: the ring, the sun, the mock suns

def sky(T, art):
    P = PLAN[art]
    cx, cy = P['sun']
    v = sky_steps(P['sky'], YY)
    d = np.hypot(XX - cx, YY - cy)
    v = v - P['dark'] * (d < P['r'])
    v = v + 6.5 * np.exp(-(d / 5.4) ** 1.2)
    T.put(YY < P['hor'], 'nd_halo', v)
    T.put((d <= 2.6) & (YY < P['hor']), 'nd_halo', 10)


# the ring: red on its inner side, pale gold, then white that thins out
RED, GOLD, WHITE = '#F8986C', '#FFF2C4', '#F2F4F0'


def over(im, on, colour, a):
    """Mix a colour over the picture where `on`, by a (an array or a number), in steps of a twentieth."""
    a = np.round(np.clip(np.broadcast_to(a, (N, N)), 0, 1) * 20)[..., None] / 20
    m = (im * (1 - a) + np.array(rgb(colour), float) * a)
    im[on] = m[on]


def halo(im, T, art, q):
    """The ring and the two mock suns, laid over sky and nothing else; q: how bright (0 to 1)."""
    P = PLAN[art]
    cx, cy = P['sun']
    air = T.isa('nd_halo')
    d = np.hypot(XX - cx, YY - cy) - P['r']
    turn = np.arctan2(YY - cy, XX - cx)
    un = 0.62 + 0.46 * vn(turn * 5 + 20, 0 * XX, 1.0, 3)                      # unevenly bright along its way
    # beside and above the clock nothing changes: there it stands still, and the change sets in over the outermost columns
    k = np.full((N, N), float(q))
    if not art:
        w = np.where(YY >= 28, 1.0, np.clip((np.abs(XX - 32) - 22.5) / 5, 0, 1))
        k = 0.72 * (1 - w) + q * w
    a = un * (0.34 + 0.66 * k)
    over(im, air, WHITE, 0.42 * a * np.where(d > 0, np.exp(-(d / 2.4) ** 2), 0))
    over(im, air, RED, 0.74 * a * np.exp(-((d + 1.25) / 0.75) ** 2))
    over(im, air, GOLD, a * np.exp(-(d / 0.85) ** 2))
    for s, big in ((-1, 1.0), (1, 0.8)):
        x0 = cx + s * (P['r'] + 0.6)
        dx, dy = (XX - x0) * s, YY - cy
        body = np.exp(-((dx - 0.4) / 1.5) ** 2 - (dy / (2.7 * big)) ** 2)
        tail = np.where(dx > 0, np.exp(-dx / 5.0) * np.exp(-(dy / 1.1) ** 2), 0)
        f = 0.45 + 0.55 * q
        over(im, air & (dx < 0.2) & (dx > -3), '#F48E66', 0.9 * f * np.exp(-((dx + 1.2) / 1.1) ** 2 - (dy / (2.6 * big)) ** 2))
        over(im, air & (dx >= -0.8), '#FFF8DC', f * np.clip(1.25 * body, 0, 1))
        over(im, air & (dx > 0.5), WHITE, 0.75 * f * tail)


# ---- the farmyard

BARN = {True: (41, 37), False: (41, 37)}                                                # its left column and the row of its foot


def far(T, art):
    """The level horizon, a windbreak at the left, the barn at the right."""
    P = PLAN[art]
    h = P['hor']
    # far woods, one row, broken
    m = vn(XX / 6.0, 0 * XX, 1.0, 9)
    T.put((YY == h - 1) & (m > .45), 'nd_frostshade', 3.4)
    # a windbreak planted in one row: bare crowns of unlike height that touch, white with frost toward the sun, their trunks only at the foot
    tops = curve([(-2, 7.4), (1, 8.2), (3, 5.6), (6, 6.8), (8, 4.2), (10, 5.4), (12.5, 5.8), (14.5, 3.4), (17, 4.4), (19.5, 3.6), (21.5, 1.6), (23, 0)], XX) + 1.2 * (vn(XX, 0 * XX, 1.3, 12) - .5)
    crown = (YY < h) & (YY >= h - tops) & (XX < 23)
    n = vn(XX + 3, YY * 1.0, 1.7, 31)
    T.put(crown, 'nd_frostshade', whole(2.6 + 1.4 * n + 1.3 * (h - YY) / 8, 2))
    T.put(crown & ~shifted(crown, 0, 1), 'nd_frostshade', 6.4)
    for x in (1, 6, 12, 17):
        T.put(box(x, h - 2 + (x % 4 > 1), x, h - 1), 'nd_frostshade', 1.4)
    x, f = BARN[art]
    # the long side with its snowy roof, then the gable end toward us
    T.put(box(x + 8, f - 4, x + 15, f), 'nd_barnred', 2.6)
    T.put(box(x + 8, f - 4, x + 15, f - 4), 'nd_barnred', 1.4)
    T.put(box(x + 11, f - 2, x + 12, f - 2), 'nd_barnred', 0.8)
    roof = poly([(x + 4.5, f - 9.4), (x + 14, f - 9.4), (x + 16.4, f - 7), (x + 17.4, f - 4), (x + 8, f - 4)])
    T.put(roof, 'nd_drift', 4.6)
    T.put(roof & (YY >= f - 6.5), 'nd_drift', 3.6)
    T.put(roof & ~shifted(roof, 0, 1), 'nd_drift', 8.6)
    gable = poly([(x, f + 1), (x, f - 4), (x + 1.6, f - 7), (x + 4.5, f - 9.4), (x + 7.4, f - 7), (x + 9, f - 4), (x + 9, f + 1)])
    T.put(gable, 'nd_barnred', 3.8)
    edge = gable & ~shifted(gable, 0, 1)
    T.put(edge, 'nd_drift', 8.4)
    T.put(edge & (XX < x + 4), SNOW, 8.0)                                              # the side toward the sun
    T.lift(gable & ~edge & ((XX - x) % 3 == 1), -.5)
    T.put(box(x + 3, f - 3, x + 6, f), 'nd_barnred', 1.2)
    T.put(box(x + 4, f - 6, x + 4, f - 6), 'nd_barnred', 1.2)


def ground(T, art):
    P = PLAN[art]
    h = P['hor']
    cx = P['sun'][0]
    d = (YY - h) / (63 - h)
    v = 3.2 - 0.75 * d + 0.5 * (vn(XX * .5 + 7, YY * 1.4, 9.0, 21) - .5)
    lane = np.exp(-((XX - cx + 1.5 * (vn(YY, 0 * XX, 3.0, 4) - .5)) / np.maximum(3.0 + 7.5 * d, 1)) ** 2)
    v = v + lane * (3.2 - 1.9 * d)
    T.put(YY >= h, SNOW, v)
    # two long drifts: each a lit back that fades into a shaded foot
    for x0, x1, y, high in ((-14, 25, h + 10, 4.0), (49, 86, h + 11, 3.4)):
        u = np.clip((XX - x0) / (x1 - x0), 0, 1)
        crest = y - high * np.sin(u * np.pi) ** 1.3 - .8 * (vn(XX, 0 * XX, 7.0, 8) - .5)
        on = (XX > x0) & (XX < x1) & (YY >= crest)
        k = np.sin(u * np.pi) ** .8
        T.lift(on & (YY - crest < 3), whole(np.clip(1.7 - .55 * (YY - crest), 0, 2) * k, 4))
        T.lift(on & (YY - crest >= 3) & (YY - crest < 6), -.45 * k)
    # the trodden way to the barn: prints with a hard edge
    for x, y in ((49, 63), (53, 62), (57, 63), (61, 62), (47, 62), (41, 63)):
        T.put(box(x, y, x + 1, y), SNOW, 1.7)
    x, f = BARN[art]
    T.lift((YY > f) & (YY <= f + 6) & (XX > x + (YY - f) * .9) & (XX < x + 17 + (YY - f) * 1.4) & T.isa(SNOW), -1.1)


# ---- the pails
PAILS = {'stand': ['.www...', 'w...w..', 'cCCCCCc', '.bbBbd.', '.bbBbd.', '.bbBbd.', '..bbd..'],
         'hang': ['...w...', '..w.w..', '.w...w.', 'cCCCCCc', '.bbBbd.', '.bbBbd.', '.bbBbd.', '..bbd..'],
         'up': ['..CCCCCc', 'cCbbBBd.', 'wbbbBBd.', 'wbbbBBd.', 'w.bbBBd.', '.wbbBBd.', '..bbbd..']}         # held up: tipped, its handle hanging
PINK = dict(w=('nd_steel', 7.0), c=('nd_paint_blue', 8.0), C=('nd_paint_blue', 7.0), b=('nd_paint_blue', 3.6), B=('nd_paint_blue', 5.2), d=('nd_paint_blue', 2.2))


def pail(T, x, y, kind, flip=False):
    """A blue pail, its left column x, its foot on row y."""
    T.sprite(PAILS[kind], x, y, PINK, flip=flip)


# ---- the farmer. Heads look left; p bobble, r R hat, b band, h hair, s skin, l lit skin, n nose, m mouth, e eye, d shut eye, k K scarf
HEADS = {
    'level': ['...pp....',
              '..rRrr...',
              '.rRrrrr..',
              '.bbbbbbb.',
              '.lsshhh..',
              '.lesshh..',
              'nlsssSh..',
              '.mssss...',
              '.kKkkkk..'],
    'tuck': ['.........',
             '...pp....',
             '..rRrr...',
             '.rRrrrr..',
             '.bbbbbbb.',
             '.lsshhh..',
             '.lesshh..',
             'nKkkkkkk.',
             '.kkkkkkk.'],
    'up': ['...rRr.pp',
           '..rRrrrpp',
           '.bbbrrrr.',
           '.lesbbbb.',
           'nlssshh..',
           '.lSsshh..',
           '..sssS...',
           '...sSS...',
           '.kKkkkk..'],
}
SKIN = 3.4


def ink(v, shut=False):
    e = ('nd_skin', max(v - 2.6, 0.4)) if shut else ('nd_hair', 0.0)
    return dict(s=('nd_skin', v), l=('nd_skin', v + 0.7), S=('nd_skin', v - 0.6), n=('nd_skin', v + 1.0), m=('nd_skin', v - 1.6), e=e, h=('nd_hair', 0.8), p=('nd_wool', 8.4), r=('nd_berry', 4.0), R=('nd_berry', 5.4), b=('nd_berry', 2.4),
                k=('nd_cloth_yellow', 5.4), K=('nd_cloth_yellow', 6.8))


# feet: columns ahead of the figure's own place and rows off the ground, far foot first; hand: near hand; back: far hand
def farmer(T, art, x, f, head='level', feet=((-2.4, 0), (2.4, 0)), near=(1.0, 8.0), far=(1.0, 8.0), bow=0.0, held='near', carry=None, shut=False, light=0.0, dip=0):
    """The farmer: x the column of their place, f 1 looking right or -1 left; bow: how many columns the shoulders lean ahead; held: the hand that has the pail; carry: how the pail is held."""
    g = PLAN[art]['foot']

    def at(q):
        return x + f * q[0], g - q[1]
    hip, sho = at((0, 9.5)), at((bow, 15.5 - dip))
    C = 'nd_moss'
    T.lift((YY == g + 1) & (np.abs(XX - x) < 6) & T.isa(SNOW), -1.0)

    def arm(q, v, low=0.0):
        h = at(q)
        sho = at((bow, 15.5 - low - dip))
        dx, dy = h[0] - sho[0], h[1] - sho[1]
        L = max(np.hypot(dx, dy), 1e-3)
        out = np.sqrt(max(4.8 ** 2 - (L / 2) ** 2, 0))                              # the elbow hangs below the line from shoulder to hand, or behind it
        el = ((sho[0] + h[0]) / 2 - f * dy / L * out, (sho[1] + h[1]) / 2 + abs(dx) / L * out)
        if q[1] > 18:                                                             # held high: the shoulder goes up and ahead with it, the forearm stands upright, clear of the face
            sho, el = at((3.2, 16.0)), at((6.6, 18.6) if q[1] > 22 else (7.4, 15.2))
        back = min(1.4 / max(np.hypot(h[0] - el[0], h[1] - el[1]), 1.4), .5)
        wr = (h[0] - (h[0] - el[0]) * back, h[1] - (h[1] - el[1]) * back)
        limb = thick(sho, el, 1.2 if q[1] > 18 else 1.7, 1.2 if q[1] > 18 else 1.5) | thick(el, wr, 1.5, 1.2)
        if low:                                                                   # the near sleeve lies on the coat: a dark line along it from shoulder to cuff
            rim = (shifted(limb, 1, 0) | shifted(limb, -1, 0) | shifted(limb, 0, 1)) & ~limb & (YY > sho[1] - 1) & T.isa(C)
            T.put(rim, C, 2.8)
        cloth(T, limb, C, v, .6, .8)
        hx, hy = int(round(h[0])), int(round(h[1]))
        T.put(box(hx - (f < 0), hy - 1 - (q[1] > 18), hx + (f > 0), hy), 'nd_berry', 5.0)

    def bring(q):
        hx, hy = (int(round(c)) for c in at(q))
        if carry == 'hang':
            pail(T, hx - 3, hy + 7, 'hang', f > 0)
        elif carry == 'up':
            pail(T, hx - 5, hy - 3, 'up', f > 0)
    if held == 'far' and carry:
        bring(far)
    arm(far, 3.4)
    for q, v in ((feet[0], 3.2), (feet[1], 4.4)):
        a = at(q)
        knee = ((hip[0] + a[0]) / 2 + f * .8, (hip[1] + a[1]) / 2)
        cloth(T, thick(hip, knee, 2.2, 1.8) | thick(knee, (a[0], a[1] - 1.5), 1.8, 1.5), C, v, 0, 0)
        b = int(round(a[0])) - (1 if f > 0 else 2)
        y = int(round(a[1]))
        T.put(box(b, y - 1, b + 3, y), 'nd_shutter_black', 1.6)
        T.put(box(b + (f > 0) * 0, y - 1, b + 2, y - 1), 'nd_shutter_black', 3.4)
    cloth(T, thick(hip, sho, 3.0, 3.1), C, 4.8)
    if held == 'near' and carry:
        bring(near)
    rows = HEADS[head]
    w = len(rows[0])
    hx = x + f * bow
    left = int(round(hx)) - (5 - 2 * (head == 'up')) if f < 0 else int(round(hx)) - (w - 1 - (5 - 2 * (head == 'up')))
    T.sprite(rows, left, g - 15 + dip, ink(SKIN + light, shut), flip=f > 0)
    arm(near, 5.4, 2.6 if head == 'up' and near == FREE else 1.6)


# ---- the dog, a black and white collie, looks right; k black, K sheen, w white, W shaded white, c collar, e eye, n nose
SIT = ['....kccww..',
       '...kkkkww..',
       '..kKkkkwww.',
       '.kKkkkkwww.',
       '.kkkkkkkww.',
       'kkkkkkk.ww.',
       'kkkkkkk.wW.',
       'kkkkkwwwwww']
DOGHEAD = {'up': (['......n.',
                   'k...www.',
                   'kkkkwwW.',
                   '.kkekw..',
                   '.kkkkk..',
                   '..kkkk..'], 2, 6),
           'level': (['.kk.kk...',
                      '.kkkkkw..',
                      '.kkkekwwn',
                      '.kkkkwwW.',
                      '..kkkk...'], 2, 5),
           'down': (['.kk.k....',
                     '.kkkkk...',
                     '.kkkkkw..',
                     '.kkkekww.',
                     '..kkkkwww',
                     '..kkk.Wwn'], 2, 5)}
TAIL = {0: [(-1, 0), (-2, 0), (-3, 0), (-4, -1)], 1: [(-1, 0), (-2, -1), (-3, -2), (-3, -3)]}


def dog(T, art, x, look='up', wag=0):
    """x: the column of the dog's tail end of the body; it sits on the farmer's row."""
    g = PLAN[art]['foot']
    D = 'nd_collie'
    leg = dict(k=(D, 1.6), K=(D, 3.0), w=(D, 8.0), W=(D, 6.0), c=('nd_cloth_rust', 6.0), e=('nd_dog', 5.0), n=(D, 0.0))
    T.lift((YY == g + 1) & (XX > x - 2) & (XX < x + 11) & T.isa(SNOW), -1.0)
    for i, (dx, dy) in enumerate(TAIL[wag]):
        T.dot(x + dx, g + dy, D, 8.0 if i > 2 else 1.6)
        T.dot(x + dx, g + dy - 1, D, 8.0 if i > 2 else 1.6)
    T.sprite(SIT, x, g, leg)
    rows, dx, up = DOGHEAD[look]
    T.sprite(rows, x + dx, g - 8, leg)


# ---- the tale, pose by pose (32 poses)
STAND, A1, A2 = ((-2.4, 0), (2.4, 0)), ((3.0, 0), (-3.0, 1)), ((-3.0, 1), (3.0, 0))
UPARM = (8.0, 25.0)                                                            # the pail stands before the sun


def at_pose(table, p):
    return table[max(k for k in table if k <= p)]


FREE = (1, 7)
FARMER = {
    0: dict(x=41, f=-1, head='up', far=UPARM, near=FREE, held='far', carry='up'),
    5: dict(x=41, f=-1, head='up', far=(8.5, 19), near=FREE, held='far', carry='up'),
    6: dict(x=41, f=-1, head='level', far=(8, 14), near=FREE, held='far', carry='hang'),
    7: dict(x=41, f=-1, head='level', far=(4, 9.5), near=FREE, held='far', carry='hang'),
    9: dict(x=43, f=1, head='tuck', near=(3, 9), far=(2, 7), carry='hang'),
    10: dict(x=45, f=1, head='tuck', near=(3, 9), far=(3, 7), carry='hang', feet=A1, bow=1),
    11: dict(x=47, f=1, head='tuck', near=(3, 9), far=(1, 7), carry='hang', bow=1),
    12: dict(x=50, f=1, head='tuck', near=(3, 9), far=(3, 7), carry='hang', feet=A2, bow=1),
    13: dict(x=52, f=1, head='tuck', near=(3, 9), far=(1, 7), carry='hang', bow=1),
    14: dict(x=54, f=1, head='tuck', near=(2, 9), far=(1, 7), carry='hang'),
    15: dict(x=54, f=1, head='level', near=(1, 9), far=(8, 13), carry='hang'),
    18: dict(x=54, f=-1, head='level', far=(5, 9), near=(1, 7), held='far', carry='hang'),
    20: dict(x=51, f=-1, head='level', far=(5, 9), near=(-1, 7), held='far', carry='hang', feet=A1, bow=1),
    21: dict(x=48, f=-1, head='level', far=(5, 9), near=(1, 7), held='far', carry='hang', bow=1),
    22: dict(x=45, f=-1, head='level', far=(5, 9), near=(3, 7), held='far', carry='hang', feet=A2, bow=1),
    23: dict(x=43, f=-1, head='level', far=(5, 9), near=(4, 8), held='far', carry='hang', bow=1),
    24: dict(x=42, f=-1, head='level', far=(-5, 9), near=(9, 8), held='far', carry='hang', bow=3, dip=2),
    26: dict(x=41, f=-1, head='up', far=(-4, 9), near=(8, 9), held='far', carry='hang', bow=1, dip=1, shut=True, light=.6),
    27: dict(x=41, f=-1, head='up', far=(3, 9), near=(8, 17), held='far', carry='hang', shut=True, light=.6),
    29: dict(x=41, f=-1, head='up', far=(8, 16.5), near=FREE, held='far', carry='hang', shut=True, light=.6),
    30: dict(x=41, f=-1, head='up', far=(8.5, 19), near=FREE, held='far', carry='up', shut=True, light=.6),
    31: dict(x=41, f=-1, head='up', far=UPARM, near=FREE, held='far', carry='up'),
}
DOG = {0: ('up', 0), 5: ('level', 0), 12: ('down', 0), 15: ('up', 0), 19: ('level', 0), 20: ('level', 1), 22: ('level', 0), 24: ('level', 1), 25: ('up', 0)}
# how bright the ring is
GLOW = [1, 1, 1, 1, .92, .8, .66, .5, .36, .24, .14, .06, 0, 0, 0, .04, .1, .16, .24, .32, .4, .48, .55, .62, .68, .74, .8, .85, .9, .94, .97, 1]
assert len(GLOW) == BEATS


# breath: the pose it starts, column, rows over the figures' ground, which way it drifts, how many poses it lasts; then its shapes
BREATH = [(0, 20, 15, 1, 6), (15, 20, 15, 1, 6), (26, 20, 15, 1, 6), (17, 44, 16, -1, 4)]
PUFFS = ['o', '.o|oo', '.oo|ooo|.o.', '..oo|.oo.|oo..', '...o|.oo.|o...', '...o|.o..']


def breath(im, T, art, p):
    """A wisp of breath before a mouth: it swells, drifts up and thins out."""
    g = PLAN[art]['foot']
    for p0, x, up, s, last in BREATH:
        q = (p - p0) % BEATS
        if q < last:
            rows = PUFFS[q].split('|')
            on = np.zeros((N, N), bool)
            for j, row in enumerate(rows):
                for i, c in enumerate(row):
                    if c == 'o':
                        on[g - up - q // 2 - len(rows) + 1 + j, x + s * (q // 2 + i)] = True
            over(im, on & T.isa(SNOW), '#F4F2F0', (0.3, 0.45, 0.5, 0.4, 0.3, 0.2)[q])


_BUSY = {}


def busy(art):
    """Where a figure ever stands, and three pixels round it: no crystal there."""
    if art not in _BUSY:
        m = np.zeros((N, N), bool)
        for p in range(BEATS):
            m |= actors(Tones(), art, p).step >= 0
        for _ in range(3):
            m = m | shifted(m, 1, 0) | shifted(m, -1, 0) | shifted(m, 0, 1) | shifted(m, 0, -1)
        _BUSY[art] = m
    return _BUSY[art]


def actors(T, art, p):
    look, wag = at_pose(DOG, p)
    dog(T, art, 9, look, wag)
    pail(T, 26, PLAN[art]['foot'], 'stand')
    farmer(T, art, **at_pose(FARMER, p))
    return T


def crystals(im, T, art, p):
    """Ice crystals in the air: single pixels, each swelling and fading slowly once a loop."""
    P = PLAN[art]
    d = np.hypot(XX - P['sun'][0], YY - P['sun'][1])
    air = T.isa('nd_halo', SNOW) & ~busy(art) & (d > 7) & ((np.abs(d - P['r']) > 3) | (YY >= P['hor']))       # none on the sun's edge or on the ring, where a dot is a dent
    for i in range(96):
        u = 2 * _hash(i, 3, 5) - 1
        x = int(round(P['sun'][0] + 31.5 * np.sign(u) * abs(u) ** 1.35))            # denser toward the sun
        y = int(P['hor'] - 22 + _hash(i, 9, 6) * (62 - P['hor'] + 20))
        if not art and y < 29 and 9 <= x <= 55:
            continue
        ph = _hash(i, 1, 2) * BEATS
        q = (p - ph) % BEATS
        a = np.sin(np.pi * q / 9) ** 2 if q < 9 else 0
        a = round(float(a) * (.6 + .3 * GLOW[p]) * 10) / 10
        if a and air[y, x]:
            im[y, x] = im[y, x] * (1 - a) + np.array(rgb('#FFFCEC' if i % 3 else '#FFEAB0'), float) * a


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    ground(T, art)
    far(T, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    halo(im, T, art, GLOW[p])
    crystals(im, T, art, p)
    F = Tones()
    F.step, F.name, F.names = T.step.copy(), T.name.copy(), list(T.names)
    breath(im, T, art, p)
    actors(F, art, p)
    m = (F.step != T.step) | (F.name != T.name)
    im2 = np.zeros((N, N, 3))
    F.lay(im2)
    im[m] = im2[m]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sun dogs')


if __name__ == '__main__':
    skies = {'ice haze': [(y, pk.shade('nd_halo', s - PLAN[False]['dark'])) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
