"""saskatoon-bridges: arched concrete bridges cross the river at Saskatoon at blue hour, a castle-like hotel behind gold trees, rowers below; Saskatchewan on a 64x64 LED panel.

The picture. A still evening in the middle of September on the South Saskatchewan River at Saskatoon, at blue hour: the sun is down, the sky blue overhead and lilac to peach low in the west on the right. We stand at the
water's edge downstream of a long concrete bridge and look across and along it. Its open-spandrel arches are lit warm from below: the near arch springs from just off the left edge and sweeps over half the picture, and
the others follow it away to the right, each smaller, under a level deck that falls away in one straight line. Lamps stand on the parapet at even spacing. Through the near arch lies the far bank: a low rise of trees
turned gold, and above them a castle-like hotel seen small (a long block of warm brick under a steep dark roof with dormers, a pointed turret at each end and a tower off the middle), no name and no sign, its windows
lit. Through the second arch a second, lower arched bridge crosses far off at the foot of the far bank. The river is calm and mirrors it all in broken level bands, with the lamps' light laid on it in short dashes.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A double scull rows across the near water from right to left: two rowers in plain sports clothes swing through their strokes together, the
near blades dipping and feathering, the slim pale shell leaving a fading wake and a few blade puddles that stay where they were made. It enters from the right, crosses under the bridge's reflection and leaves on the
left; the river is quiet for about three seconds, and the shell enters again as the loop closes. Frame 0 shows it in the middle of the picture.

The face. The bridge sits lower and flatter, seen more from the side, below the date, with the hotel under its near arch; the sky behind the clock and the date is a deeper blue, dark enough for the series' light pair.
Nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). The eye is 2.2 m above the water (we stand on the bank) with a lens of 80 px a radian (face: 64); a point d metres off and h metres above the water lies 80 x (2.2 - h) / d rows below the
horizon. The bridge is drawn from its measurements in metres: the deck's top 16.6 m above the water and the parapet 1.2 m more, spans of 45 m, arches springing at 3 m with their crowns at 14 m, spandrel columns every
5 m, piers 5.2 m long, 12 m from face to face; the lamps stand 5 m above the parapet. Art: the near pier is 42 m off and the bridge runs away at 45 degrees, so the deck runs off the top left of the picture. The shell
passes 16 m off (5 px a metre): the 9.8 m double scull is 49 px long and a seated rower 1.25 m to the top of the head is 6 px. The far bank is about 380 m off: its gold trees, 15 m above the bank, are 2 to 5 px, and
the hotel, about 110 m long and 60 m to the top of its tower above the river, is 24 px wide and 13 px tall. Face: the near pier 54 m off, the bridge at 25 degrees; the shell 13 m off (5 px a metre), 48 px long, the
rowers 6 px; the hotel 19 x 10 px.

Colour: the series' ramps from the opener (prairie_grain_train.py on saskatchewan-g), with this design's own: sk_saskatoon_concrete (lamplit concrete at blue hour, blue-violet shade through mauve and rose to apricot and
honey), sk_saskatoon_brick (warm brick at dusk), sk_saskatoon_roof (a dark copper-green roof), sk_saskatoon_leaf (gold leaves under evening light, plum shade to amber and gold) and sk_saskatoon_river (the blue-hour sky
in still water, a little deeper). Text: the series' light pair, TEXT_LIGHT, behind which the face's sky stays at sk_blue 3.5 or lower from row 4 to row 25."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'saskatoon-bridges'
FRAMES, SPEED = 48, 200
META = {"title": "City of Bridges", "category": "creative",
        "description": "Arched concrete bridges glow over the South Saskatchewan River at Saskatoon at blue hour, a castle-like hotel among gold trees on the far bank, as a double scull rows by below. "
                       "#saskatchewan #saskatoon #pixelart"}
# the series' dark pair, for pale skies, and its light pair, for dusk and night (from the opener)
TEXT = ('#0A2252', '#5C1236')
TEXT_LIGHT = ('#FFF6E0', '#FFD47A')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # ---- skies and clouds
    # clear prairie day: deep blue (0-1), blue (2-3), azure (4-5), pale blue (6-7), pearl (8), warm haze at the horizon (9-10)
    'sk_day': pk.make_ramp(['#1A46A8', '#2A66C6', '#4A8ADC', '#82B2EA', '#C4DAEE', '#FFE8C8']),
    # golden evening: blue (0-1), periwinkle (2-3), rose (4-5), peach (6-7), gold (8-9), pale gold (10)
    'sk_evening': pk.make_ramp(['#4A70C8', '#8C8ED6', '#D898BE', '#FFB080', '#FFCC64', '#FFF0B0']),
    # peach-to-violet dusk: indigo (0-1), violet (2-3), mauve (4-5), rose (6-7), peach (8-9), pale peach (10)
    'sk_dusk': pk.make_ramp(['#1E1E5C', '#4C3488', '#8E4E9C', '#D86E94', '#FFA486', '#FFDCB4']),
    # blue hour: night blue (0-1), royal blue (2-3), violet blue (4-5), lilac (6-7), lilac rose (8-9), peach (10)
    'sk_blue': pk.make_ramp(['#0C1A4E', '#183C90', '#3E5CB8', '#7C80CC', '#C49ACA', '#FFC6A6']),
    # night with a full moon: ink (0-1), deep blue (2-3), moonlit blue (4-5), blue (6-7), silver blue (8-9), moon cream (10)
    'sk_night': pk.make_ramp(['#060C2C', '#0E2052', '#1E3C7C', '#3C64A8', '#8CA8D4', '#FFF6DC']),
    # towering cumulus: blue violet shade (0-1), lilac (2-3), pale lilac (4-5), rose pearl (6-7), cream (8-9), white gold (10)
    'sk_cumulus': pk.make_ramp(['#464C8E', '#7676A8', '#A8A4C4', '#D8C8D0', '#FFE4CC', '#FFF8EA']),
    # ---- land
    # ripe wheat and stubble gold: plum (0-1), copper (2-3), amber (4-5), gold (6-7), straw (8-9), pale straw (10)
    'sk_wheat': pk.make_ramp(['#5A2E50', '#9C5844', '#D48E40', '#F2BC52', '#FCDC8C', '#FFF4CE']),
    # prairie grass, ditches and verges: teal shade (0-1), green (2-3), sage (4-5), olive straw (6-7), straw (8-9), pale (10)
    'sk_grass': pk.make_ramp(['#1E4E5A', '#3E7650', '#7E9A5A', '#BCB46A', '#E6D490', '#FFF2C4']),
    # aspen gold: plum brown shade (0-1), olive (2-3), amber (4-5), gold (6-7), lemon (8-9), pale (10)
    'sk_aspen': pk.make_ramp(['#463650', '#6E6A3C', '#C49A2E', '#F2C830', '#FFE66A', '#FFF8C4']),
    # spruce: ink (0-1), blue green (2-3), spruce (4-5), green (6-7), pale needles (8-9), sunlit (10)
    'sk_spruce': pk.make_ramp(['#081A36', '#0E3A4A', '#1C5E52', '#3A8664', '#80B484', '#CCE6AA']),
    # dune sand: violet shade (0-1), rose (2-3), tan rose (4-5), gold sand (6-7), pale (8-9), cream (10)
    'sk_sand': pk.make_ramp(['#4A3C74', '#9C6E8E', '#D49E92', '#F2C894', '#FFE6BE', '#FFF8E4']),
    # pale badlands clay: violet (0-1), mauve (2-3), rose tan (4-5), buff (6-7), cream (8-9), pale (10)
    'sk_clay': pk.make_ramp(['#463C6C', '#7E6488', '#B48E92', '#DEBC9E', '#F6DEBE', '#FFF6E2']),
    # prairie lake blue: deep blue (0-1), blue (2-3), lake blue (4-5), sky blue (6-7), silver (8-9), shine (10)
    'sk_lake': pk.make_ramp(['#0E2E6A', '#1C5498', '#3C80C0', '#78AED8', '#BCD6E8', '#FFF6E4']),
    # far land and shelterbelts in haze: blue (0-1), hazy blue (2-3), lilac (4-5), lilac rose (6-7), peach (8-9), pale (10)
    'sk_haze': pk.make_ramp(['#3E5C9A', '#6C84B8', '#9EA2C8', '#C8B4C6', '#EEC8B8', '#FFE4CC']),
    # gravel roads and ballast: violet shade (0-1), mauve grey (2-3), taupe (4-5), sand grey (6-7), pale (8-9), sunlit (10)
    'sk_gravel': pk.make_ramp(['#3C3460', '#6C6282', '#A0928E', '#C8B8A2', '#E8D8BC', '#FFF2D8']),
    # ---- what people build
    # steel, rails, wheels, tyres: ink (0-1), blue black (2-3), slate (4-5), blue grey (6-7), sheen (8-9), pale (10)
    'sk_steel': pk.make_ramp(['#0A0C22', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # silver grain car, steel bins: indigo (0-1), slate violet (2-3), grey blue (4-5), silver (6-7), pale silver (8-9), bright (10)
    'sk_hopper': pk.make_ramp(['#2C2E5A', '#545A86', '#8890AE', '#B8BCC8', '#DEDCD8', '#FFF8EC']),
    # oxide freight car: ink plum (0-1), brown (2-3), oxide (4-5), dusty oxide (6-7), peach (8-9), pale (10)
    'sk_boxcar': pk.make_ramp(['#2A1436', '#5A2A3A', '#8E4436', '#BA6E50', '#E4A684', '#FFDCC0']),
    # red: barn paint, a lamp's lens, red cloth: plum (0-1), deep red (2-3), red (4-5), bright red (6-7), coral (8-9), pale (10)
    'sk_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    # white paint: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-7), warm white (8-9), white (10)
    'sk_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    # weathered wood, posts, crossing planks: ink violet (0-1), slate (2-3), mauve silver (4-5), warm silver (6-7), silver straw (8-9), sunlit (10)
    'sk_timber': pk.make_ramp(['#24204A', '#4C4470', '#7E7090', '#B09C9C', '#DCC6AE', '#FFF0D4']),
    # lamps, headlamps, lit windows: night violet (0-1), plum (2-3), brick rose (4-5), orange (6-7), honey (8-9), cream (10)
    'sk_lamp': pk.make_ramp(['#1A1E58', '#5A2A66', '#B84E50', '#FF963E', '#FFD06C', '#FFF8D8']),
    # ---- cloth, people and animals
    # orange cloth: wine (0-1), red (2-3), orange (4-5), apricot (6-7), pale apricot (8-9), pale (10)
    'sk_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    # yellow cloth and paint: plum brown (0-1), amber (2-3), yellow (4-5), sun (6-7), butter (8-9), pale (10)
    'sk_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    # aqua cloth: navy teal (0-1), teal (2-3), aqua (4-5), pale aqua (6-7), mint (8-9), shine (10)
    'sk_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky (6-7), pale (8-9), white (10)
    'sk_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    # plum and lilac cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-9), white (10)
    'sk_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'sk_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # fur, hair, bark, dark animals: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'sk_fur': pk.make_ramp(['#1C1030', '#4A2636', '#804438', '#B87048', '#EAAE78', '#FFEACC']),
})


# ---- this design's own ramps
pk.register_ramps({
    # lamplit concrete at blue hour: blue violet shade (0-1), violet (2-3), mauve rose (4-5), apricot (6-7), honey (8-9), cream (10)
    'sk_saskatoon_concrete': pk.make_ramp(['#22245E', '#4A3C82', '#8A5C92', '#D88E8E', '#FCC488', '#FFF0CC']),
    # warm brick at dusk: ink violet (0-1), plum (2-3), brick rose (4-5), warm brick (6-7), apricot (8-9), pale (10)
    'sk_saskatoon_brick': pk.make_ramp(['#1E1A4C', '#46285A', '#7A3E5E', '#AE5E62', '#DA9278', '#FFD2AC']),
    # a steep copper roof gone dark: night (0-1), slate teal (2-3), copper green (4-5), verdigris (6-7), pale (8-9), sky (10)
    'sk_saskatoon_roof': pk.make_ramp(['#0C1636', '#183050', '#245060', '#3E7472', '#7EA698', '#CCE0CE']),
    # gold leaves in the evening: plum shade (0-1), brown plum (2-3), amber (4-5), gold (6-7), lemon gold (8-9), pale (10)
    'sk_saskatoon_leaf': pk.make_ramp(['#24204C', '#563A54', '#9A6040', '#DC9A34', '#F8CC58', '#FFF0B4']),
    # the blue-hour sky in still water, a little deeper: night blue (0-1), royal (2-3), blue violet (4-5), lilac (6-7), rose lilac (8-9), peach (10)
    'sk_saskatoon_river': pk.make_ramp(['#0A1644', '#16357E', '#3452A8', '#6C72BC', '#B08CBE', '#F0B4A0']),
})
FINE = ('sk_day', 'sk_evening', 'sk_dusk', 'sk_blue', 'sk_night', 'sk_saskatoon_river')   # ramps laid in quarter steps; the others in half steps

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
SUN = (-0.80, -0.60)                  # toward the sun on the panel (right, down): on the left and a little high, off the panel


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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])




# ---- the sky

def sky(T, stops, glow=None, ramp='sk_blue'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round the last light of the sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))
    return s


def stars(T, rows, count, ramp='sk_blue', seed=9, keep=None):
    """A few first stars high in the sky, at least 3 px apart, two strengths; keep: where they may stand (a mask)."""
    put = []
    for i in range(count * 6):
        x, y = int(64 * _hash(float(i), 1.0, seed)), int(rows * _hash(float(i), 2.0, seed))
        if (keep is None or keep[y, x]) and all(abs(x - a) > 3 or abs(y - b) > 3 for a, b in put):
            put.append((x, y))
            T.dot(x, y, ramp, T.step[y, x] + (1.6 if i % 3 else 2.4))
        if len(put) >= count:
            break


# ---- the bridge, measured in metres and seen through one small camera

DECK_UNDER, DECK_TOP, PARAPET = 15.4, 16.6, 17.8      # the deck slab's underside and top, the parapet's top (m above the water)
SPRING, CROWN, RIB = 3.0, 14.0, 1.2                    # the arches spring from the pier caps and rise to the crown; the rib's depth at the crown
PIER, BENT, WIDE = 2.6, 1.3, 12.0                      # half the pier's length along the bridge, half the pier column's, the bridge from face to face
POST = 0.45                                            # half a spandrel column
LAMP_UP = 5.0                                          # the lamps' height above the parapet


class Camera:
    """A level camera: eye `eye` metres above the water, `f` px a radian, the horizon on row `h`, looking along z; a point (x, height, z) lies on column 32 + f x / z and row h + f (eye - height) / z."""

    def __init__(self, f, h, eye=2.2):
        self.f, self.h, self.eye = f, h, eye

    def at(self, x, y, z):
        return 32 + self.f * x / z, self.h + self.f * (self.eye - y) / z


class Bridge:
    """The bridge's near face runs from (x0, z0) along the direction phi (degrees from the picture's plane), the bridge's body behind it; piers every `span` metres from the near one."""

    def __init__(self, cam, col0, z0, phi, span, spans=9):
        self.cam = cam
        self.z0 = z0
        self.x0 = (col0 - 32) / cam.f * z0
        a = np.radians(phi)
        self.u = np.array([np.cos(a), np.sin(a)])
        self.n = np.array([-np.sin(a), np.cos(a)])          # across the bridge, away from the camera
        self.span, self.spans = span, spans

    def point(self, s, w=0.0):
        return self.x0 + s * self.u[0] + w * self.n[0], self.z0 + s * self.u[1] + w * self.n[1]

    def intrados(self, s):
        """The arch's underside at s along the bridge (inside a span), and the rib's depth there; -1 over a pier."""
        k = np.floor(s / self.span)
        q = (s - k * self.span - PIER) / (self.span - 2 * PIER)
        inside = (q > 0) & (q < 1) & (k >= 0) & (k < self.spans)
        v = np.clip(2 * q - 1, -1, 1)
        top = SPRING + (CROWN - SPRING) * np.clip(1 - v * v, 0, 1) ** 0.62
        return np.where(inside, top, -1.0), RIB + 1.6 * v ** 4, q, k

    def solid(self, s, w, y):
        """What stands at (s along, w across, y up): 0 nothing, 1 deck, 2 parapet, 3 pier, 4 pier column, 5 arch rib, 6 spandrel column."""
        out = np.zeros(np.shape(s), int)
        L = self.span * self.spans
        on = (s > -3 * PIER) & (s < L + PIER)
        face = (w < 0.5) | (w > WIDE - 0.5)
        out = np.where(on & (y >= DECK_UNDER) & (y < DECK_TOP), 1, out)
        out = np.where(on & face & (y >= DECK_TOP) & (y < PARAPET), 2, out)
        ds = s - np.round(s / self.span) * self.span
        k = np.round(s / self.span)
        pier = on & (np.abs(ds) < PIER) & (k >= 0) & (k <= self.spans)
        out = np.where(pier & (y < SPRING + 0.8), 3, out)
        bent = (w < 1.1) | (np.abs(w - WIDE / 2) < 0.7) | (w > WIDE - 1.1)
        out = np.where(on & (np.abs(ds) < BENT) & bent & (y >= SPRING + 0.8) & (y < DECK_UNDER) & (k >= 0) & (k <= self.spans), 4, out)
        top, rib, q, _ = self.intrados(s)
        arch = (top >= 0) & (y >= top) & (y < top + rib)
        out = np.where(on & arch & (out == 0), 5, out)
        cols = (self.span - 2 * PIER) / 8
        dq = (s - np.floor(s / self.span) * self.span - PIER) / cols
        post = (np.abs(dq - np.round(dq)) * cols < POST) & (np.round(dq) >= 1) & (np.round(dq) <= 7)
        spandrel = (top >= 0) & (y >= top + rib) & (y < DECK_UNDER) & bent & post
        out = np.where(on & spandrel & (out == 0), 6, out)
        return out

    def cast(self, col, row, mirror=False, marches=28):
        """Follow one ray per sample (arrays of panel columns and rows, sub-pixel) into the bridge; mirror: the ray off still water, from an eye as far below the surface. Returns what it meets first (as solid()),
        whether that lies on the near face, its height and its distance along the bridge."""
        cam = self.cam
        dx = (col - 32) / cam.f
        dy = (cam.h - row) / cam.f
        ey = cam.eye
        if mirror:
            dy, ey = -dy, -cam.eye
        nx, nz = self.n
        denom = dx * nx + nz
        c = self.x0 * nx + self.z0 * nz
        t0 = c / denom
        t1 = (c + WIDE) / denom
        hit = np.zeros(col.shape, int)
        near = np.zeros(col.shape, bool)
        hy = np.zeros(col.shape)
        hs = np.zeros(col.shape)
        for i in range(marches + 1):
            t = t0 + (t1 - t0) * i / marches
            px, pz = t * dx, t
            y = ey + t * dy
            s = (px - self.x0) * self.u[0] + (pz - self.z0) * self.u[1]
            w = (px - self.x0) * nx + (pz - self.z0) * nz
            what = self.solid(s, np.clip(w, 0, WIDE), y)
            new = (hit == 0) & (what > 0) & (t > 0) & (y >= 0)
            hit = np.where(new, what, hit)
            near = np.where(new, i == 0, near)
            hy = np.where(new, y, hy)
            hs = np.where(new, s, hs)
        return hit, near, hy, hs


SUB = 4                                                # samples a pixel, each way


def tone_of(hit, near, y, s, br):
    """The step on sk_saskatoon_concrete of what a ray met: the near face lit warm from below, brighter low and toward the near end; what lies inside, seen through the openings, in shade."""
    far = np.clip(s / (br.span * 3), 0, 1)
    low = np.clip(1 - y / DECK_TOP, 0, 1)
    face = np.select([hit == 1, hit == 2, hit == 3, hit == 4, hit == 5, hit == 6],
                     [6.0, 7.0, 7.0 + 1.4 * low, 6.6 + 1.0 * low, 6.4 + 1.8 * low, 5.8], 0)
    inner = np.select([hit == 1, hit == 3, hit == 4, hit == 5, hit == 6],
                      [1.6, 3.0, 2.6, 3.0 + 1.6 * low, 2.2], 2.4)
    return np.where(near, face - 0.9 * far, inner - 0.5 * far)


def bridge_layer(br, mirror=False):
    """The bridge as a whole-pixel painting: each pixel takes the one part it shows most of (sky counts as a part), at the mean step of that part's samples. Returns (mask, step) arrays."""
    o = (np.arange(SUB) + 0.5) / SUB
    cols = (XX[..., None, None] + o[None, None, :, None] * 0 + o[None, None, None, :]).reshape(N, N, -1)
    rows = (YY[..., None, None] + o[None, None, :, None] + 0 * o[None, None, None, :]).reshape(N, N, -1)
    hit, near, y, s = br.cast(cols, rows, mirror)
    step = tone_of(hit, near, y, s, br)
    cover = (hit > 0).mean(-1)
    on = cover >= 0.5
    mean = np.where(hit > 0, step, 0).sum(-1) / np.maximum((hit > 0).sum(-1), 1)
    return on, mean


def lamps(br, art):
    """The lamps on the near parapet: every half span, (column of the post, its foot's row, its head's row, distance)."""
    out = []
    for j in range(1, 2 * br.spans):
        s = j * br.span / 2
        x, z = br.point(s)
        c, foot = br.cam.at(x, PARAPET, z)
        _, head = br.cam.at(x, PARAPET + LAMP_UP, z)
        out.append((int(np.floor(c + 0.5)), int(np.floor(foot + 0.5)), int(np.floor(head + 0.5)), z))
    return out


# ---- the far bank: gold trees, the hotel, a second bridge far off

# the castle-like hotel seen small: a long block of warm brick, lit from below, under a steep dark roof with a row of lit dormers, a round turret with a pointed cap at each end and a taller tower off the middle;
# plain and generic, no sign. Letters: t roof, u roof's lit edge, d dormer lit, e dormer dark, b brick, c brick in shade, w lit window, v dim window, k dark window, p stone trim
HOTEL = ['...........u............',
         '..........utt...........',
         '..........uttt..........',
         '.u........pppp........u.',
         'utt.......bwbc.......utt',
         'utt..uuuuubbbcuuuuu..utt',
         'bwcuuttettttttdtttttbwcc',
         'bbcuttttdtttetttttdtbbcc',
         'bvcbbbbbbbbbbbbbbbbbbbvc',
         'bbbwbvbbwbkbbbbvbbwbkbbc',
         'bkbbbbbbbbbbwbbbbbbbbbbc',
         'bbbvbbbkbbwbvbbbbbkbwbbc',
         'bbbbbbbbbbbbbbbbbbbbbbbc']
HOTEL_SMALL = ['.........u.........',
               '........utt........',
               '.u......pppp.....u.',
               'utt.....bwbc....utt',
               'utt.uuuubbbcuuu.utt',
               'bwcuttdtttettdttbwc',
               'bbcbbbbbbbbbbbbbbbc',
               'bvbwbbkbwbbbbvbwkbc',
               'bbbbbbbbbbbbbbbbbbc',
               'bkbbvbbwbbkbbwbbvbc']
HOTEL_INK = dict(t=('sk_saskatoon_roof', 2.4), u=('sk_saskatoon_roof', 4.8), d=('sk_lamp', 7.8), e=('sk_saskatoon_roof', 1.0), b=('sk_saskatoon_brick', 6.2),
                 c=('sk_saskatoon_brick', 4.2), w=('sk_lamp', 8.8), v=('sk_lamp', 7.2), k=('sk_saskatoon_brick', 3.0), p=('sk_saskatoon_concrete', 7.6))


def far_bank(T, P, seed=21):
    """The far bank on the horizon: a low rise of earth, then a wood of rounded gold crowns lit by the town's lights from below, darker at their feet, and the hotel among them."""
    H = P['horizon']
    a, b = P['bank']
    top = H - 2 - np.round(1.2 * vn(XX, 0 * XX, 7.0, seed))
    T.put((YY >= top) & (YY < H) & (XX >= a) & (XX <= b), 'sk_saskatoon_leaf', 1.4)
    x, foot = P['hotel']
    T.sprite(HOTEL if P['f'] > 70 else HOTEL_SMALL, x, foot, HOTEL_INK)
    for i, (cx, r, h) in enumerate(P['crowns']):
        d = np.hypot((XX - cx) / r, (YY - (H - 2 - h + r * 0.6)) / (r * 0.75))
        lumpy = d - 0.18 * (vn(XX, YY, 1.4, seed + i) - 0.5)
        on = (lumpy < 1) & (YY < H - 1)
        lit = 6.6 - 2.6 * np.clip((YY - (H - 2 - h)) / max(h, 1), 0, 1) + 1.0 * (vn(XX + 1, YY, 1.2, seed + 3 * i) > 0.62)
        T.put(on, 'sk_saskatoon_leaf', whole(np.clip(lit, 2.0, 8.0), 1))
    T.put((YY == H - 1) & (XX >= a) & (XX <= b), 'sk_saskatoon_leaf', whole(1.0 + 0.6 * (vn(XX, YY, 1.3, seed) > 0.6), 2))


def far_bridge(T, P):
    """A second, lower arched bridge far off along the river: a pale deck row with lamps along it, small dark arch openings between short piers, set on the far waterline."""
    if not P.get('far_bridge'):
        return
    x0, x1, deck, arch = P['far_bridge']
    H = P['horizon']
    for x in range(x0, x1 + 1):
        T.dot(x, deck, 'sk_saskatoon_concrete', 6.4)
        q = (x - x0) % arch
        for y in range(deck + 1, H):
            open_ = 0 < q < arch - 1 and y >= deck + 1 + (1 if q in (1, arch - 2) else 0)
            T.dot(x, y, 'sk_saskatoon_concrete', 2.2 if open_ else 4.6)
        if (x - x0) % 4 == 2:
            T.dot(x, deck - 1, 'sk_lamp', 8.2)


# ---- the rowers

# a double scull side on, rowing to the left: the rowers face the stern (right). Poses of one rower, 7 x 6, the row above the shell at the foot: c catch (leaning toward the stern, arms out, knees up), d drive,
# f finish (leaning back, hands at the chest), r recovery. Letters: a hair, s skin, z skin in shade, o top, q top in shade, t shorts
ROWER = {
    'c': ['.....a.',
          '....aas',
          '...ooz.',
          '..oqzss',
          '.oqtt..',
          '.oo....'],
    'd': ['...aa..',
          '...as..',
          '...oo..',
          '...oqzs',
          '..oq...',
          '..ottt.'],
    'f': ['.aa....',
          '.as....',
          '.ooz...',
          '.oqzs..',
          '.oq....',
          '.ot....'],
    'r': ['..aa...',
          '..as...',
          '..oo...',
          '..oqzs.',
          '..oq...',
          '..ot...'],
}
# the near oar, from the rigger beside the rower out toward us: nearly level on the panel, since its blade is only 2 m nearer than the shell. By pose: (column of the rower's sprite, rows below the shell's deck) where
# the shaft leaves the side and where the blade's inner pixel lies; the blade runs on one more pixel outward. c: forward at the catch, d: square in the drive, f: back at the finish, r: feathered just above the water
OAR = {'c': ((2, 1), (-4, 3)), 'd': ((4, 1), (0, 3)), 'f': ((4, 1), (9, 3)), 'r': ((2, 1), (-3, 2))}
STROKE = ['c', 'd', 'd', 'f', 'r', 'r', 'r', 'r']       # poses of one stroke: 8 poses (2.4 s), four strokes a loop
CREW = [dict(a=('sk_fur', 0.8), s=('sk_skin', 3.4), z=('sk_skin', 2.2), o=('sk_teal', 6.0), q=('sk_teal', 4.0), t=('sk_steel', 2.2)),
        dict(a=('sk_fur', 4.8), s=('sk_skin', 7.6), z=('sk_skin', 6.0), o=('sk_yellow', 5.8), q=('sk_yellow', 3.8), t=('sk_steel', 2.4))]


def at_pose(P, p):
    """The shell's bow column at pose p: 5 px a pose to the left round a lap of LAP columns, so the loop closes."""
    return (P['start'] - P['step'] * p + 96) % LAP - 96


def scull(T, x, top, p, length, seats):
    """The double scull with its bow at column x: a slim pale shell, its deck on row `top` and its side on the row below, tapering to a point at both ends, a dark waterline under it, two rowers in step,
    each with a near oar reaching down to the water."""
    pose = STROKE[p % len(STROKE)]
    for i in range(length):
        c = x + i
        end = min(i, length - 1 - i)
        if end >= 3:
            T.dot(c, top, 'sk_white', 6.0 if end > 6 else 5.0)
        if end >= 0:
            T.dot(c, top + 1, 'sk_white', 3.4 if end > 3 else 2.6)
        if end >= 1:
            T.dot(c, top + 2, 'sk_saskatoon_river', 0.4)
        if end >= 2 and (c + 2 * (i // 5)) % 4 != 0 and 0 <= c < N and top + 3 < N:
            T.dot(c, top + 3, 'sk_saskatoon_river', T.step[top + 3, c] + 1.4)
    for k, seat in enumerate(seats):
        rx = x + seat
        T.sprite(ROWER[pose], rx, top - 1, CREW[k])
        (ax, ay), (bx, by) = OAR[pose]
        n = max(abs(bx - ax), abs(by - ay))
        for j in range(n):
            T.dot(rx + ax + (bx - ax) * j / n, top + ay + (by - ay) * j / n, 'sk_white', 7.2)
        out = 1 if bx >= ax else -1
        T.dot(rx + bx, top + by, 'sk_red', 6.4)
        T.dot(rx + bx + out, top + by, 'sk_red', 4.8)


def wake(T, x, top, length, p, P):
    """Behind the stern, two thin pale lines parting and fading; where the near blades came out at each finish, a small puddle that stays in its place in the water and fades over the next few poses."""
    stern = x + length
    for d in range(2, 24):
        fade = 1 - d / 24
        for rate, row0 in ((0.16, top + 3), (0.0, top + 2)):
            yy = row0 + int(rate * d)
            xx = stern + d - 1
            if 0 <= xx < N and 0 <= yy < N and (d % 3) != 0:
                T.dot(xx, yy, 'sk_saskatoon_river', T.step[yy, xx] + 1.8 * fade)
    length_, seats = P['shell']
    for back in range(1, 7):
        q = p - back
        if STROKE[q % len(STROKE)] != 'f':
            continue
        bx = at_pose(P, q % BEATS)
        fade = 1 - back / 7
        for seat in seats:
            for dx in (8, 9, 10):
                cx, cy = bx + seat + dx, top + 3 + (dx == 10)
                if 0 <= cx < N and 0 <= cy < N and not (dx == 10 and back < 3):
                    T.dot(cx, cy, 'sk_saskatoon_river', T.step[cy, cx] + 2.4 * fade)


# ---- the picture

PLAN = {
    True: dict(
        f=80, horizon=40, sky=[(0, 2.0), (12, 3.5), (24, 5.0), (32, 6.25), (38, 7.75), (40, 8.25)], glow=(62, 39, 18, 1.0, 0.45),
        bridge=(-10, 42, 45, 45), bank=(0, 63), hotel=(10, 37),
        crowns=((1, 3.0, 5), (5, 2.6, 4), (9, 2.2, 3), (13, 1.8, 2), (17, 2.0, 2), (22, 1.8, 2), (27, 2.0, 2), (31, 2.2, 2), (35, 3.0, 5), (40, 2.6, 3), (45, 3.0, 4), (50, 3.4, 5), (55, 2.8, 3), (59, 3.2, 4), (63, 2.6, 3)),
        far_bridge=(45, 63, 36, 5), stars=(14, 7), shell=(49, (12, 32)), top=49, start=8,
    ),
}
PLAN[False] = dict(
    f=64, horizon=47, sky=[(0, 1.5), (4, 2.0), (25, 3.5), (32, 5.0), (40, 6.5), (47, 7.75)], glow=(62, 46, 16, 1.0, 0.45),
    bridge=(-6, 54, 25, 45), bank=(0, 63), hotel=(11, 44),
    crowns=((1, 2.6, 4), (5, 2.2, 3), (9, 1.8, 2), (13, 1.6, 1), (18, 1.6, 1), (23, 1.6, 1), (28, 1.8, 2), (32, 2.4, 3), (36, 2.6, 4), (41, 2.4, 3), (46, 2.6, 3), (51, 3.0, 4), (55, 2.6, 3), (59, 3.0, 4), (63, 2.6, 3)),
    far_bridge=(43, 63, 43, 6), stars=(12, 5), shell=(48, (12, 31)), top=56, start=8,
)
for _p in PLAN.values():
    _p['step'] = 5
LAP = 160                                               # the shell's lap in columns: it rows 5 px a pose, 32 poses a loop


def still(art):
    """Everything that does not move, as Tones: the sky, the far bank, the water's mirror and the bridge with its reflection and its lamps."""
    P = PLAN[art]
    cam = Camera(P['f'], P['horizon'])
    br = Bridge(cam, *P['bridge'])
    T = Tones()
    H = P['horizon']
    sky(T, P['sky'], P['glow'])
    stars(T, *P['stars'], keep=(XX > 30) if art else ~((XX >= 8) & (XX <= 56)))
    far_bank(T, P)
    far_bridge(T, P)
    # the river: the sky and the far bank turned over about the far waterline, on deeper ramps, in level bands with ragged breaks
    back_step, back_name = T.step.copy(), T.name.copy()
    for y in range(H, N):
        m = H - 1 - int((y - H) / 0.55)
        if m < 0:
            m = 0
        depth = (y - H) / (N - H)
        for x in range(N):
            nm = T.names[back_name[m, x]]
            st = back_step[m, x]
            jag = vn(x * 0.35, y * 1.0, 1.0, 31) - 0.5
            if nm == 'sk_lamp':
                nm, st = 'sk_saskatoon_brick', 5.0
            if nm == 'sk_blue':
                T.dot(x, y, 'sk_saskatoon_river', whole(st - 0.6 - 1.4 * depth + 0.9 * jag * (y % 2), 4))
            else:
                T.dot(x, y, nm, whole(st * 0.5 - 0.3 * depth * 4 + 0.5 * jag, 2))
    # the bridge, then its reflection where the river shows it
    on, st = bridge_layer(br)
    T.put(on & (YY < H + 12), 'sk_saskatoon_concrete', whole(st, 2))
    on_m, st_m = bridge_layer(br, mirror=True)
    rip = (vn(XX * 0.4, YY, 1.0, 41) - 0.5) * (YY % 2)
    T.put(on_m & ~on & (YY >= H) & (vn(XX * 0.5, YY * 0.9, 1.0, 43) > 0.22 + 0.25 * ((YY - H) % 2)), 'sk_saskatoon_concrete', whole(np.clip(st_m * 0.55 - 0.6 + 0.8 * rip, 0.5, 5), 2))
    # the lamps: a dark post, a cream head over an amber pixel, a faint glow on the sky; their light on the water in short dashes on every second row
    for c, foot, head, z in lamps(br, art):
        if not (0 <= c < N) or head >= foot:
            continue
        for y in range(max(head + 1, 0), foot):
            if 0 <= y < N:
                T.dot(c, y, 'sk_steel', 2.6)
        if 0 <= head < N:
            T.dot(c, head, 'sk_lamp', 9.6)
            if head + 1 < foot:
                T.dot(c, head + 1, 'sk_lamp', 7.2)
        reach = int(np.clip(260 / z, 3, 12))
        for y in range(H + 2, min(N, H + 2 + reach * 2), 2):
            T.dot(c, y, 'sk_lamp', 7.0 - 2.4 * (y - H) / (reach * 2))
    uncross(T)
    return T


_STILL = {}


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    T = Tones()
    S = _STILL[art]
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    length, seats = P['shell']
    x = at_pose(P, p)
    if -length < x < N:
        wake(T, x, P['top'], length, p, P)
        scull(T, x, P['top'], p, length, seats)
    elif -length - 30 < x < N:
        wake(T, x, P['top'], length, p, P)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'double scull')


if __name__ == '__main__':
    stops = PLAN[False]['sky']
    skies = {'blue hour': [(y, hexc(colours('sk_blue', whole(np.interp(y, [r for r, _ in stops], [v for _, v in stops]), 4)))) for y in range(0, 30)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
