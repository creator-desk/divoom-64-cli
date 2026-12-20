"""saskatoon-berry-pie: Berry Pie, a saskatoon berry pie cooling on a farm kitchen sill, a slice gone, a combine working far off through the window, a cat pretending; Saskatchewan on a 64x64 LED panel.

The picture. A September afternoon in a farm kitchen in Saskatchewan. We sit at the kitchen table and look along the window's wall, which runs away from us to the right, so the deep painted sill runs up the panel to
the right in perspective. Through one big sash with no bars (a white stile at the left and a bottom rail above the sill, never a cross) lies the farm: a big blue sky with fair-weather cumulus, stubble running to the
horizon in pale gold rows, the farmyard's shelterbelt of spruce and poplars turning gold at the right, and the yard's lawn under the window. A plain red curtain hangs at the left. On the near end of the sill sits the
pie in a green stoneware dish: a golden crimped crust, one slice gone at the front right, so the deep purple-blue saskatoon filling shows in the gap. At the far end of the sill a grey tabby sits side-on facing the
far end of the window, its tail curled round its feet, watching the combine. No dark vents in the crust: two dark spots over the purple gap make a face.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The combine (an invented machine with no maker's lines, names or marks) works to the right along the far edge of the stubble, 2 px a
pose, raising a trail of dust that stays where it was raised and thins; it goes out of sight behind the shelterbelt and comes back from behind the curtain, so the loop has no seam. Steam rises from the pie in three
soft wisps, a puff every fourth pose from each, climbing half a pixel a pose and wearing away from the top. The cat pretends: it watches the combine, its eye slides back toward the pie, it turns its head and looks
straight at the pie for six poses while the tail tip twitches, its eye slides back, and it looks away as if nothing happened. Frame 0 shows the pie steaming and the cat looking away.

The face. The window's sky fills the middle with plain sk_day 5.0 behind the dark pair; the horizon lies at row 34, so the combine, its dust, the steam and the cat all move below row 28, and the curtain, the
stile and a corner of the window's head stand still at the sides.

Scale (a person is 1.7 m; a 9-inch pie 24 cm across in its dish; a cat sitting about 25 cm tall; a combine about 10 m long and 6 m tall). The wall is seen in perspective toward a vanishing point at column 110 on
the eye's row, so a thing on the wall at column x is k(x) = k0 (110 - x) / (110 - 22) px a centimetre; the eye is 45 cm above the sill (30 on the face). Art: k0 = 0.90 at the pie, so the pie is 22 px across and the
sill 30 cm deep; the cat sits at column 52, where k is 0.59, so it is 15 px tall with its ears and 14 px long with its tail. The face: k0 = 0.75, a pie of 18 px and a cat at column 54 of 11 px. Outside, the eye is
1.35 m above the yard: the combine, one row under the horizon, is about 80 m off and 11 x 6 px; the shelterbelt about 60 m off.

Ramps and helpers are the series' own, copied from prairie_grain_train.py (saskatchewan-g); this design adds sk_pie_filling (the saskatoon filling, ink plum to orchid gloss), sk_pie_crust (baked crust), sk_pie_wall
(the kitchen's wall in shade) and sk_pie_cat (a grey tabby against the light). The pie is a small solid in centimetres, rendered one ray per sample (`solid`, `pie`)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'saskatoon-berry-pie'
FRAMES, SPEED = 48, 200
META = {"title": "Berry Pie", "category": "nature",
        "description": "A saskatoon berry pie cools on a Saskatchewan farm kitchen sill with one slice gone, steam rising, while a combine works the field far off through the window "
                       "and the cat on the sill pretends not to look. #saskatchewan #pie #pixelart"}
# the series' dark pair, for pale skies: a clock in deep prairie blue and a date in saskatoon-berry wine
TEXT = ('#0A2252', '#5C1236')
# the series' light pair, for dusk and night: a clock in cream and a date in wheat gold
TEXT_LIGHT = ('#FFF6E0', '#FFD47A')
# the lowest step of each ramp safe behind TEXT, and the highest safe behind TEXT_LIGHT (4.55:1 or more); None: no step is
SAFE = {
    'sk_day': 4.9, 'sk_evening': 2.4, 'sk_dusk': 6.4, 'sk_blue': 7.1, 'sk_night': 7.6, 'sk_cumulus': 3.4, 'sk_wheat': 3.8, 'sk_grass': 4.5, 'sk_aspen': 3.8, 'sk_spruce': 7.4, 'sk_sand': 3.2, 'sk_clay': 4.1,
    'sk_lake': 5.3, 'sk_haze': 3.3, 'sk_gravel': 4.2, 'sk_steel': 7.5, 'sk_hopper': 4.4, 'sk_boxcar': 6.9, 'sk_red': 7.2, 'sk_white': 1.7, 'sk_timber': 5.6, 'sk_lamp': 5.3, 'sk_orange': 4.9, 'sk_yellow': 3.0,
    'sk_teal': 4.2, 'sk_denim': 5.7, 'sk_plum': 5.9, 'sk_skin': 5.5, 'sk_fur': 6.8}
SAFE_LIGHT = {
    'sk_day': 1.2, 'sk_evening': None, 'sk_dusk': 3.5, 'sk_blue': 3.8, 'sk_night': 5.7, 'sk_cumulus': 0.6, 'sk_wheat': 1.4, 'sk_grass': 1.3, 'sk_aspen': 1.5, 'sk_spruce': 4.6, 'sk_sand': 0.9, 'sk_clay': 1.3,
    'sk_lake': 2.5, 'sk_haze': 0.0, 'sk_gravel': 1.6, 'sk_steel': 5.3, 'sk_hopper': 2.0, 'sk_boxcar': 4.2, 'sk_red': 3.8, 'sk_white': None, 'sk_timber': 2.9, 'sk_lamp': 3.3, 'sk_orange': 2.3, 'sk_yellow': 1.0,
    'sk_teal': 1.8, 'sk_denim': 3.1, 'sk_plum': 3.5, 'sk_skin': 3.2, 'sk_fur': 4.4}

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
# This design's own ramps, shadow (0) to full light (10).
pk.register_ramps({
    # saskatoon berry filling: ink plum (0-1), deep indigo purple (2-3), purple (4-5), violet (6-7), orchid gloss (8-9), pale gloss (10)
    'sk_pie_filling': pk.make_ramp(['#1C1034', '#3A1A5E', '#5C2A86', '#8240A2', '#B86CBC', '#ECC2E2']),
    # baked crust: plum brown (0-1), toasted brown (2-3), golden brown (4-5), gold (6-7), pale pastry (8-9), cream (10)
    'sk_pie_crust': pk.make_ramp(['#4A2234', '#8C4A34', '#C47C3C', '#E6AA58', '#F8D490', '#FFF2D0']),
    # the kitchen's painted wall in shade: plum (0-1), mauve brown (2-3), warm taupe (4-5), butter (6-7), pale butter (8-9), cream (10)
    'sk_pie_wall': pk.make_ramp(['#2E2240', '#5E4658', '#94786E', '#C8A884', '#EAD0A2', '#FFF0D2']),
    # a grey tabby against the light: ink (0-1), charcoal (2-3), grey brown (4-5), warm grey (6-7), fawn (8-9), cream (10)
    'sk_pie_cat': pk.make_ramp(['#120E1E', '#2C2434', '#54484E', '#7E7066', '#B8A48C', '#F6E4C6']),
    # the sash's paint: sage green, blue shade (0-1), slate sage (2-3), sage (4-5), pale sage (6-7), cream (8-10)
    'sk_pie_frame': pk.make_ramp(['#263248', '#4C6070', '#76907E', '#A8BC9C', '#DCE4C8', '#F8F6EA']),
})
FINE = ('sk_day', 'sk_evening', 'sk_dusk', 'sk_blue', 'sk_night')                    # ramps laid in quarter steps; the others in half steps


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


# ---- sky and clouds

def sky(T, stops, glow=None, ramp='sk_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or the moon."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cumulus(T, lobes, base, light=0.0, ramp='sk_cumulus', on=None, seed=3):
    """A towering cumulus. lobes: hand-laid (column, row, radius across, radius up, step), few, large and unlike, painted far to near; each is its own ball shaded in five flat tones round its brow at the upper left,
    with a slightly knobbed edge, and `step` lowers the lobes away from the sun. No deep clefts on the sunny side: short dark ones make a brain. The last rows above `base` fall into a flat violet shade with a ragged
    end, cut level on `base`. on: where it may lie (a mask), so that it never covers the clock on a face."""
    k = T.index(ramp)
    cloud = np.zeros((N, N), bool)
    for i, (x, y, a, b, step) in enumerate(lobes):
        u, v = (XX - x) / a, (YY - y) / b
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.07 * np.sin(5 * turn + 1.7 * i + seed) - 0.05 * np.sin(9 * turn + 2.9 * i)
        face = np.hypot(u + 0.42, v + 0.60)
        tone = np.select([face < 0.48, face < 0.82, face < 1.12, face < 1.42], [2.0, 1.0, -0.5, -2.0], -2.5)
        here = (d < 1) & (YY <= base)
        if on is not None:
            here &= on
        T.put(here, ramp, whole(np.clip(step + tone + light, 0.5, 9.6), 2))
        cloud |= here
    first = base - 2 - np.round(1.6 * vn(XX, 0 * XX, 6.0, seed + 12))
    shade_ = cloud & (YY >= first)
    T.step = np.where(shade_, np.where(YY == first, 3.0, 2.0) + light, T.step)
    T.name = np.where(shade_, k, T.name)


# ---- the land

def haze_line(T, row, bumps, ramp='sk_haze', step=4.0, seed=4):
    """The far horizon: a level hazy line on `row`, with far shelterbelts as low soft bumps (column from, column to, height)."""
    T.put((YY >= row) & (YY <= row + 1), ramp, step + 0.5 * (YY - row))
    for a, b, h in bumps:
        top = row - h * np.sin(np.clip((XX - a) / (b - a), 0, 1) * np.pi) ** 0.6 - 0.8 * (vn(XX, 0 * XX, 1.6, seed) - 0.5)
        T.put((XX >= a) & (XX <= b) & (YY >= np.round(top)) & (YY < row), ramp, step - 1.0 + 0.5 * (YY - row + h))


def stubble(T, on, horizon, vx, light=0.0, eye=2.2, rows=1.4, ramp='sk_wheat', seed=6):
    """Cut wheat to the horizon: straw rows running toward the vanishing point at column vx, `rows` metres apart, laid out on the ground in metres (a point d metres away lies 64 x eye / d rows below the horizon), paler
    and finer far off; where a row's pixel spans more than half a row they merge into one even gold. Near rows show short bright stalks with shaded gaps between, on the same gold ramp."""
    q = np.maximum(YY - horizon, 0.35)
    lat = (XX - vx) * eye / q                                       # metres to the side of the vanishing line
    foot = eye / q                                                  # metres a pixel covers across
    phase = np.mod(lat / rows + 0.35 * (vn(XX, YY, 6.0, seed + 2) - 0.5), 1.0)
    fade = np.clip(1.5 - 2.0 * foot / rows, 0, 1)                   # rows finer than a pixel blend away
    near = np.clip((YY - horizon - 8) / 16, 0, 1)
    grain = vn(XX * 1.0, YY * 2.4, 1.1, seed) - 0.5
    s = 5.6 - 1.0 * near + fade * (1.3 * (phase < 0.34) - 1.1 * (phase > 0.72)) + grain * (0.3 + 0.9 * near)
    T.put(on, ramp, whole(np.clip(s + light, 2.0, 8.2), 2))


def grass(T, on, base=5.0, ramp='sk_grass', seed=2):
    """Verge or ditch grass on the mask `on`: short leaning streaks in three tones."""
    n = vn((XX + 0.6 * YY) / 1.6, YY * 1.4, 1.0, seed)
    T.put(on, ramp, whole(base + 1.2 * (n > 0.62) - 1.2 * (n < 0.30), 1))



# ---- the kitchen: one view in perspective

SE, CE = 0.50, 0.866                  # the sine and cosine of the angle we look down at the sill (30 degrees)

PLAN = {
    True: dict(
        H=20, vp=110, ref=22, k0=0.90, eye=45.0, deep=30.0, head=99.0,
        sky=[(0, 1.0), (8, 2.25), (16, 3.5), (20, 4.75)],
        clouds=(((36, 6, 7, 4, 6.8), (44, 4, 6, 4, 7.2), (50, 8, 6, 3.5, 5.6), (30, 9, 5, 3, 5.8)), 11,
                ((15, 13, 4, 2.5, 6.2), (20, 14, 4, 2, 5.4)), 15),
        belts=((-4, 14, 1.6), (26, 38, 1.2)), lawn=11, curtain=10, stile=(11, 12),
        trees=((44, 3.2, 2.2, 'sk_spruce'), (47.5, 4.6, 2.8, 'sk_spruce'), (51, 5.8, 3.0, 'sk_aspen'), (54.5, 4.4, 2.6, 'sk_spruce'), (57.5, 6.6, 3.2, 'sk_aspen'), (61, 5.2, 2.8, 'sk_spruce'), (64, 6.0, 3.0, 'sk_aspen')),
        pie=22, cat=40, combine=1, jamb=57, glints=((20, 2.0, 2, 15), (25, 1.0, 4, 13)),
    ),
    False: dict(
        H=34, vp=110, ref=22, k0=0.75, eye=30.0, deep=30.0, head=95.0,
        sky=[(0, 3.0), (4, 5.0), (25, 5.0), (30, 4.5), (34, 5.25)],
        clouds=(((61, 14, 5, 4, 7.0), (64, 19, 5, 4, 5.8), (59, 20, 4, 3, 6.4)), 23, (), 0),
        belts=((-4, 14, 1.4), (24, 34, 1.0)), lawn=9, curtain=10, stile=(11, 12),
        trees=((44, 2.8, 2.0, 'sk_spruce'), (47.5, 4.0, 2.5, 'sk_spruce'), (51, 5.0, 2.7, 'sk_aspen'), (54.5, 3.8, 2.3, 'sk_spruce'), (57.5, 5.6, 2.8, 'sk_aspen'), (61, 4.4, 2.5, 'sk_spruce'), (64, 5.2, 2.7, 'sk_aspen')),
        pie=22, cat=40, combine=1, jamb=57, glints=((20, 1.6, 26, 33), (24, 1.0, 27, 32)),
    ),
}


def k_at(P, x):
    """Pixels a centimetre on the window's wall at column x: the wall runs away from us to the right, toward a vanishing point at column vp on the eye's row."""
    return P['k0'] * (P['vp'] - np.asarray(x, float)) / (P['vp'] - P['ref'])


def lines(P, x):
    """Rows of the sill's edges at column x: its front top edge, its back edge against the sash, the top of the sash's bottom rail, the foot of the sill's nose."""
    k = k_at(P, x)
    front = P['H'] + P['eye'] * k
    back = front - P['deep'] * k * SE
    return front, back, back - 9.0 * k * CE, front + 3.5 * k * CE


# ---- the pie: a small solid in centimetres, rendered one ray per sample

R_LIP = (11.3, 12.2)                  # the stoneware dish's lip
R_RIM, R_CRUST = 9.3, 11.6            # the crimped crust's rim runs from R_RIM out to R_CRUST
GAP = (0.36, 0.48)                    # the missing slice: its middle (radians from straight toward us, to the right) and half its width
VENTS = (-2.3, -1.05)                 # where steam leaves through the crust (no dark vents: two dark spots over the gap make a face)
LIGHT = np.array([-0.55, 0.55, 0.65]) / np.linalg.norm([-0.55, 0.55, 0.65])   # from the window (far side) and the left, high


def _wrap(a):
    return (a + np.pi) % (2 * np.pi) - np.pi


def solid(u, v):
    """Height (cm) and what lies on top at (u, v): u to the right, v away from us; -inf off the dish."""
    r, a = np.hypot(u, v), np.arctan2(u, -v)
    gap = np.abs(_wrap(a - GAP[0])) < GAP[1]
    h = np.full(np.shape(u), -np.inf)
    m = np.zeros(np.shape(u), int)
    lip = (r >= R_LIP[0]) & (r < R_LIP[1])
    h, m = np.where(lip, 1.8, h), np.where(lip, 1, m)
    crimp = 0.5 + 0.5 * np.cos(a * 22)
    rim = (r >= R_RIM) & (r < R_CRUST) & ~gap
    hr = 4.1 + 0.8 * crimp * np.sin(np.pi * np.clip((r - R_RIM) / (R_CRUST - R_RIM), 0, 1)) ** 0.5
    h, m = np.where(rim, hr, h), np.where(rim, 2, m)
    top = (r < R_RIM) & ~gap
    h, m = np.where(top, 4.0 + 0.9 * (1 - (r / R_RIM) ** 2), h), np.where(top, 3, m)
    inner = gap & (r < R_LIP[0])
    h, m = np.where(inner, 0.35 + np.clip((r - 9.8) / 1.5, 0, 1) * 1.4, h), np.where(inner, 5, m)
    return h, m


def pie(T, cx, cy, k, seed=31):
    """The pie on the sill, its base's middle at (cx, cy) on the panel: a golden crimped crust with steam vents bubbling purple, one slice gone at the front right so the deep purple filling shows in its two
    cut faces over a pale bottom crust, in a green stoneware dish. Each pixel takes the material that covers most of its 4 x 4 samples, shaded by the light from the window. Returns the mask it covers."""
    x0, x1 = int(np.floor(cx - 12.6 * k)), int(np.ceil(cx + 12.6 * k))
    y0, y1 = int(np.floor(cy - (12.6 * SE + 4.4 * CE) * k)), int(np.ceil(cy + 12.6 * SE * k)) + 1
    sub = (np.arange(4) + 0.5) / 4
    px, py = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
    shape = px.shape + (4, 4)
    sx = np.broadcast_to(px[..., None, None] + sub[None, None, None, :], shape).reshape(-1)
    sy = np.broadcast_to(py[..., None, None] + sub[None, None, :, None], shape).reshape(-1)
    u, s = (sx - cx) / k, (cy - sy) / k
    t = np.arange(-30.0, 30.0, 0.05)
    v = s[:, None] * SE + t[None, :] * CE
    z = s[:, None] * CE - t[None, :] * SE
    uu = np.broadcast_to(u[:, None], v.shape)
    h, _ = solid(uu, v)
    inside = (z <= h) | (z < 0)                                       # a ray that reaches the sill first misses the pie
    i = np.argmax(inside, 1)
    n = np.arange(len(u))
    hv, hz = v[n, i], z[n, i]
    hit = inside.any(1) & (hz >= 0)
    pv = v[n, np.maximum(i - 1, 0)]
    hh, hm = solid(u, hv)
    side = (hh - hz) > 0.12
    pr, pa = np.hypot(u, pv), np.arctan2(u, -pv)
    was_gap = (np.abs(_wrap(pa - GAP[0])) < GAP[1]) & (pr < R_LIP[0])
    e = 0.15                                                         # the top's normal, for its light
    with np.errstate(invalid='ignore'):
        gx = (solid(u + e, hv)[0] - solid(u - e, hv)[0]) / (2 * e)
        gy = (solid(u, hv + e)[0] - solid(u, hv - e)[0]) / (2 * e)
    gx, gy = np.nan_to_num(np.clip(gx, -4, 4)), np.nan_to_num(np.clip(gy, -4, 4))
    nrm = np.stack([-gx, -gy, np.ones_like(gx)], 1)
    lit = (nrm / np.linalg.norm(nrm, axis=1, keepdims=True)) @ LIGHT
    grain = vn(u * 2.2, hv * 2.2, 1.0, seed)
    berry = vn(u * 1.6 + hz * 2.0, hz * 2.6 + u, 1.0, seed + 3)
    r = np.hypot(u, hv)
    # materials: 0 nothing, 1 lip, 2 rim, 3 top crust, 4 juice in a vent, 5 dish inside the gap, 6 dish outside, 7 crust's side, 8 bottom crust, 9 filling, 10 cut top crust
    mat = np.where(hit, hm, 0)
    mat = np.where(hit & side & was_gap, np.select([hz < 0.75, hz > hh - 0.75], [8, 10], 9), mat)
    mat = np.where(hit & side & ~was_gap, np.where(hz < 1.8, 6, 7), mat)
    mat = np.where((mat == 5) & (r < 9.6), 11, mat)
    step = np.select(
        [mat == 1, mat == 2, mat == 3, mat == 4, mat == 5, mat == 6, mat == 7, mat == 8, mat == 9, mat == 10, mat == 11],
        [5.4 + 1.0 * (hv > 0), 3.6 + 4.0 * lit + 0.8 * (grain - 0.5), 4.4 + 3.0 * lit + 1.0 * (grain > 0.68) - 1.2 * (grain < 0.22), 3.0 + 1.6 * (grain > 0.6),
         5.0, 2.8 + 1.2 * (u < -6), 3.4 + 1.6 * (u < -5), 6.6, 3.6 + 1.8 * (berry > 0.66) - 1.4 * (berry < 0.3), 5.0, 4.4 + 1.6 * (grain > 0.62) - 1.0 * (grain < 0.25)], 0.0)
    ramp = {1: 'sk_teal', 2: 'sk_pie_crust', 3: 'sk_pie_crust', 4: 'sk_pie_filling', 5: 'sk_teal', 6: 'sk_teal', 7: 'sk_pie_crust', 8: 'sk_pie_crust', 9: 'sk_pie_filling', 10: 'sk_pie_crust', 11: 'sk_pie_filling'}
    W, Hh = x1 - x0 + 1, y1 - y0 + 1
    mat = mat.reshape(Hh, W, 16)
    step = step.reshape(Hh, W, 16)
    cover = np.zeros((N, N), bool)
    for j in range(Hh):
        for i_ in range(W):
            x, y = x0 + i_, y0 + j
            if not (0 <= x < N and 0 <= y < N):
                continue
            counts = np.bincount(mat[j, i_], minlength=12)
            best = int(np.argmax(counts))
            if best == 0 or counts[best] < 6:
                continue
            T.dot(x, y, ramp[best], float(np.mean(step[j, i_][mat[j, i_] == best])))
            cover[y, x] = True
    fill, crust = T.index('sk_pie_filling'), T.index('sk_pie_crust')      # lone crumbs of crust inside the purple read as eyes: fold them into the filling
    for y, x in zip(*np.where(cover & (T.name == crust))):
        near = [T.name[y + dy, x + dx] == fill for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < N and 0 <= y + dy < N]
        if sum(near) >= 3:
            T.name[y, x], T.step[y, x] = fill, 3.6
    return cover


# ---- the cat: a grey tabby sitting side-on on the sill, facing the window's far end, pretending

CAT_HEADS = {
    'away': ['.........b..m.',
             '........bb.bm.',
             '........bbbbb.',
             '.......dbbbEbm',
             '.......bbbbbbn',
             '........dbbw..'],
    'slide': ['.........b..m.',
              '........bb.bm.',
              '........bbbbb.',
              '.......dbbEbbm',
              '.......bbbbbbn',
              '........dbbw..'],
    'look': ['.......m..b...',
             '.......mb.bb..',
             '......bbbbb...',
             '.....lbEbbbd..',
             '....nbbbbbb...',
             '......wbbd....'],
}
CAT_BODY = ['.......lbbbw..',
            '.....llbbbbw..',
            '....lbdbbbbw..',
            '...lbdbbbbmw..',
            '..lbdbbbbbmb..',
            '..lbdbbbbbmb..',
            '..bbbdbbbbmw..',
            '.o.ddddddmmww.']
CAT_SMALL = {
    'away': ['.......b.m..',
             '......bbbbm.',
             '......bbbEbn',
             '.......dbw..'],
    'slide': ['.......b.m..',
              '......bbbbm.',
              '......bbEbbn',
              '.......dbw..'],
    'look': ['....m.b.....',
             '....mbbbb...',
             '...nbEbbbd..',
             '.....wbbd...'],
}
CAT_SMALL_BODY = ['.....lbbbw..',
                  '...lbdbbbw..',
                  '..lbdbbbmw..',
                  '..lbdbbbmb..',
                  '..bbbdbbmw..',
                  '.o.dddddmmw.']
CAT_SMALL_TAILS = {'rest': '..odddddo...', 'flick': '..oddddddo..'}
CAT_TAILS = {'rest': '..oddddddo....', 'flick': '..odddddddo...'}
CAT_INK = dict(l=('sk_pie_cat', 7.0), m=('sk_pie_cat', 6.0), b=('sk_pie_cat', 4.6), d=('sk_pie_cat', 2.6), w=('sk_pie_cat', 7.4), o=('sk_pie_cat', 1.2),
               E=('sk_aspen', 7.4), n=('sk_skin', 7.6))


def cat_pose(p):
    """The story: the cat watches the combine away to the right; its eye slides back toward the pie, it turns its head and looks straight at the pie for a moment, the tail tip twitches, then it looks away
    again as if nothing happened. Frame 0 shows it pretending."""
    if 18 <= p < 20 or 26 <= p < 28:
        return 'slide', 'rest'
    if 20 <= p < 26:
        return 'look', 'flick' if 21 <= p < 25 else 'rest'
    return 'away', 'rest'


def cat(T, x, foot, p, small=False, light=0.0):
    """The cat, 14 x 15 px with its tail (11 x 11 on the face), its tail curled forward along the sill on the row `foot`."""
    head, tail = cat_pose(p)
    if small:
        T.sprite(CAT_SMALL[head] + CAT_SMALL_BODY + [CAT_SMALL_TAILS[tail]], x, foot, CAT_INK, light=light)
    else:
        T.sprite(CAT_HEADS[head] + CAT_BODY + [CAT_TAILS[tail]], x, foot, CAT_INK, light=light)


# ---- the combine far off: an invented machine side-on working to the right, no maker's lines or marks

COMBINE = ['.....kqqk..',
           '.qqqqkggk..',
           'kmmmmkkkRR.',
           'kmmmmmmmR.R',
           'knnzYyznoRR',
           '.zYzzYxzwww']
COMBINE_INK = dict(k=('sk_timber', 2.4), q=('sk_timber', 7.4), m=('sk_timber', 5.6), n=('sk_timber', 4.2), g=('sk_steel', 4.0), R=('sk_steel', 4.6), o=('sk_timber', 3.2),
                   z=('sk_steel', 1.4), Y=('sk_steel', 3.4), y=('sk_steel', 2.4), x=('sk_steel', 5.0), w=('sk_wheat', 7.0))
LAP = 64


def combine_x(P, p):
    """The combine's first column: it works to the right 2 px a pose, 64 px a loop, leaving the window at the right edge and coming back from behind the curtain."""
    return (P['combine'] + 2 * p) % LAP


# ---- the picture

def window_view(T, P, art):
    """The farm outside: a big September sky with fair-weather cumulus, far shelterbelts in haze, stubble to the horizon and the yard's lawn under the window."""
    H = P['H']
    sky(T, P['sky'], ramp='sk_day')
    keep = None if art else ~((XX >= 10) & (XX <= 54) & (YY <= 28))
    a, ab, b, bb = P['clouds']
    cumulus(T, a, ab, light=-1.8 if art else -2.0, on=keep, seed=3)
    if b:
        cumulus(T, b, bb, light=-1.6, on=keep, seed=7)
    haze_line(T, H, P['belts'])
    stubble(T, (YY > H + 1) & (YY <= H + P['lawn']), H, 30, light=-1.2)
    lawn = YY > H + P['lawn']
    n = vn((XX + 0.6 * YY) / 2.4, YY * 1.1, 1.0, 2)
    T.put(lawn, 'sk_grass', whole(4.4 - 1.4 * np.clip((YY - H - P['lawn']) / 14, 0, 1) + 0.8 * (n > 0.72) - 0.6 * (n < 0.22), 2))
    T.put(lawn & (YY == H + P['lawn'] + 1), 'sk_grass', 6.6)


def shelterbelt(T, P, seed=13):
    """The farmyard's shelterbelt at the right, nearer than the field: one rolling line of round crowns (spruce and poplars turning gold), each lit at its upper left, with a ragged edge; the combine works
    behind it, so it goes out of sight there."""
    H = P['H']
    for i, (x, tall, r, ramp) in enumerate(P['trees']):
        cy = H + 1 - tall + r
        d = np.hypot((XX - x) / r, (YY - cy) / (r * 1.1)) + 0.35 * (vn(XX, YY, 1.1, seed + i) - 0.5)
        crown = (d < 1) | ((YY > cy) & (YY <= H + 1) & (np.abs(XX - x) < r * 0.9))
        face = np.hypot((XX - x) / r + 0.45, (YY - cy) / r + 0.5)
        base = 3.8 if ramp == 'sk_spruce' else 3.6
        T.put(crown, ramp, whole(base + np.select([face < 0.6, face < 1.0], [1.4, 0.4], -0.8) - 0.8 * (YY > H - 1), 2))


def glints(T, P):
    """One or two faint slanting gleams on the pane: the sky behind lifted a little along its own ramp in two parallel bands, so the glass reads as glass. They stay still and off the text."""
    sky_ = np.isin(T.name, [T.index('sk_day'), T.index('sk_cumulus')])
    for c, up, top, bottom in P['glints']:
        band = (np.abs(XX + 0.9 * YY - c - top * 0.9) < 1.0 + 0.5 * (up > 1.5)) & (YY >= top) & (YY <= bottom)
        T.step = np.where(sky_ & band, T.step + up * 0.5, T.step)


def room(T, P, art):
    """The window's frame, the sill and the walls, painted over the view: the sash's stiles and its bottom rail in sage paint, the wide sill lit by the window, its nose in shade, the wall below, a plain
    red curtain gathered at the left, and the far stile, casing and wall at the right, so the glass is closed on every side."""
    front, back, rail, nose = lines(P, XX)
    sill = (YY >= np.round(back)) & (YY < np.round(front))
    T.put(sill, 'sk_white', whole(6.4 - 1.2 * np.clip((YY - back) / np.maximum(front - back, 1), 0, 1), 2))
    T.put((YY >= np.round(rail)) & (YY < np.round(back)), 'sk_pie_frame', 4.4)          # the sash's bottom rail, painted sage, across the whole sill in the wall's perspective
    T.put(YY == np.round(rail), 'sk_pie_frame', 6.8)                                    # its lit top edge
    T.put(YY == np.round(rail) - 1, 'sk_pie_frame', 1.6)                                # the putty line where the glass meets it
    T.put(YY == np.round(back), 'sk_pie_frame', 1.8)                                    # the shadow joint where it meets the sill
    T.put((YY >= np.round(front)) & (YY < np.round(nose)), 'sk_white', 4.2)
    T.put(YY == np.round(nose), 'sk_pie_wall', 1.6)
    below = YY > np.round(nose)
    T.put(below, 'sk_pie_wall', whole(3.8 - 1.4 * np.clip((YY - nose) / 16, 0, 1), 2))
    head = P['H'] - P['head'] * k_at(P, XX)
    T.put(YY <= np.round(head) - 2, 'sk_pie_wall', 4.6)
    T.put((YY > np.round(head) - 2) & (YY <= np.round(head)), 'sk_white', 6.4)
    a, b = P['stile']
    T.put((XX >= a) & (XX <= b) & (YY < np.round(rail)), 'sk_pie_frame', np.where(XX == b, 6.8, 4.4))
    j = P['jamb']                                                                     # the far side: the sash's right stile, then the casing and the wall
    T.put((XX >= j) & (XX <= j + 1) & (YY < np.round(rail)), 'sk_pie_frame', np.where(XX == j, 1.6, 4.4))
    T.put((XX >= j + 2) & (YY < np.round(back)), 'sk_white', np.where(XX == j + 2, 6.6, 5.0))
    T.put((XX >= j + 4) & (YY < np.round(back)), 'sk_pie_wall', 4.2)
    c = P['curtain']
    edge = c + 0.8 * np.sin(YY / 5.0) - 0.5
    fold = np.sin((XX + 0.12 * YY) * 2 * np.pi / 5.0)
    T.put((XX <= edge) & (YY < np.round(front) + 1), 'sk_red', whole(3.4 + 0.9 * fold - 0.6 * (XX > edge - 1.2), 2))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    window_view(T, P, art)
    H = P['H']
    x = combine_x(P, p)
    T.sprite(COMBINE, x, H + 1, COMBINE_INK)
    shelterbelt(T, P)
    glints(T, P)
    room(T, P, art)
    front, back, rail, nose = lines(P, P['pie'])
    k = float(k_at(P, P['pie']))
    cy = (front + back) / 2
    sill = T.name == T.index('sk_white')
    under = np.hypot((XX + 0.5 - P['pie']) / k - 2.5, (cy - YY - 0.5) / (k * SE) + 3.0) < 12.8
    T.step = np.where(sill & under & (YY > np.round(back)) & (YY < np.round(front)), T.step - 1.4, T.step)
    pie(T, P['pie'], cy, k)
    uncross(T)                        # a crimp of crust hanging into the dish's rim can make a small plus; the combine stands clear of anything that could
    f, b, _, _ = lines(P, P['cat'] + 6)
    cat(T, P['cat'], int(round(0.4 * b + 0.6 * f)), p, small=not art)
    return T


def veil(im, alpha, colour, on=None):
    """Mix toward a colour by an alpha laid in fourteenths, so the soft edge steps finely and never shows boxes."""
    a = np.round(np.clip(alpha, 0, 1) * 14) / 14
    if on is not None:
        a = a * on
    im[:] = im * (1 - a[..., None]) + np.array(rgb(colour), float) * a[..., None]


def puff(x, y, sx, sy):
    return np.exp(-((XX - x) / sx) ** 2 - ((YY - y) / sy) ** 2)


DUST = '#E8C896'
STEAM = '#FFF4E6'


def dust(P, p):
    """Dust raised behind the combine: a soft ball every second pose at its back, staying where it was raised, swelling and thinning over ten poses."""
    a = np.zeros((N, N))
    for age in range(1, 11):
        b = (p - 2 * age) % BEATS
        x = combine_x(P, b) + 1.0
        a += 0.42 * (1 - age / 11) * puff(x, P['H'] - 1.0 - 0.15 * age, 1.4 + 0.25 * age, 1.0 + 0.12 * age)
    return np.clip(a, 0, 0.5)


def steam_sources(P):
    """Where the wisps leave the pie: two vents and the cut, on the panel."""
    k = float(k_at(P, P['pie']))
    front, back, _, _ = lines(P, P['pie'])
    cy = (front + back) / 2
    out = []
    for a, r in ((VENTS[0], 4.4), (VENTS[1], 4.4), (GAP[0], 2.0)):
        u, v = r * np.sin(a), -r * np.cos(a)
        out.append((P['pie'] + u * k, cy - (v * SE + 4.6 * CE) * k))
    return out


def steam(P, p):
    """A few soft wisps of steam: from each source a puff every fourth pose climbs about half a pixel a pose, sways and widens, and wears away from the top; each wisp keeps its own phase."""
    a = np.zeros((N, N))
    for w, (x0, y0) in enumerate(steam_sources(P)):
        for i in range(BEATS // 4):
            age = (p + 3 * w + 4 * i) % BEATS
            if age > 22:
                continue
            x = x0 + 1.2 * np.sin(age * 0.28 + 1.9 * w) + 0.08 * age
            y = y0 - 1.5 - 0.55 * age
            a += 0.5 * min(1.0, max(0.0, age - 1) / 4) * (1 - age / 23) * puff(x, y, 0.8 + 0.04 * age, 1.5 + 0.05 * age)
    return np.clip(a, 0, 0.7)


OUTSIDE = ('sk_day', 'sk_cumulus', 'sk_haze', 'sk_wheat', 'sk_grass')          # what the combine's dust may lie over: not the shelterbelt in front of it


def frame_at(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    T.lay(im)
    out = np.isin(T.name, [T.index(n) for n in OUTSIDE])
    veil(im, dust(P, p), DUST, on=out)
    veil(im, steam(P, p), STEAM)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'kitchen sill')


if __name__ == '__main__':
    skies = {'september day': [(y, pk.shade('sk_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
