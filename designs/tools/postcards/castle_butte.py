"""castle-butte: Castle Butte, a broad, flat-topped clay butte, stands alone on the flat floor of the Big Muddy valley in late sun, a hawk circling and a small pickup on the track; Saskatchewan's place
of the week on a 64x64 LED panel.

The picture. A clear September evening in the Big Muddy badlands of southern Saskatchewan, an hour or two before sunset. Castle Butte rises alone from the valley's flat floor: a broad mass of pale clay with
a long, slightly uneven top that is higher at its left end, steep rough sides cut by three or four unlike gullies, thin wavy beds of pale and buff clay across its face, and a broad talus apron of fallen clay
fanning out onto the grass. The light comes low from the left, so its lit face is warm cream and its right end lies in violet shade. Low eroded valley walls stand far behind it in haze on both sides. The floor runs flat toward us in tawny September grass with clumps of silver
sagebrush, each with a short shadow; a dirt track crosses it, and a cloud's shadow lies over the near grass. The sky is very large, periwinkle above and peach at the horizon, with a few level drifts of cloud lit rose from below.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A small red pickup drives along the track from left to right, leaving puffs of gold dust that swell, rise a little and fade where they
were raised; it leaves the picture and comes back in from the left, one lap of 96 columns a loop, so the loop has no seam. A hawk circles over the valley floor, once a loop.

The face. The butte lies low on the right, under the clock, and the hawk circles low on the left; a cloud's shadow lies over most of the floor. The clock has plain sky. Nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m; the butte is about 60 m high, and we see it nearly end on, about 115 m across). We stand on a low rise 4 m above the floor, so a point on the floor lies 4 x (its px a metre) rows below
the horizon. Art: horizon 45; the butte is 0.33 px a metre, about 7.5 times as far as the track: 60 m is 20 rows (top on row 25, foot on row 45), its walls 38 px (115 m) across and its talus wider; a person beside it
would be under one pixel. The track is 10 rows down, 2.5 px a metre, so the pickup (5.4 m long, 1.9 m to its roof) is 13 x 5 px; sage clumps between the track and us are 1 to 1.5 m across (the far ones are drawn 1.7 m).
The hawk (1.3 m across) is 11 px, 8.5 px a metre, about 3.4 times nearer than the pickup and 7 m over the floor. The face keeps the sprites with the eye at 4 m: horizon 44, the butte 0.23 px a metre (14 rows),
the track 9 rows down (2.25 px a metre: the pickup would be 12 px; it is 13), the hawk 5 m over the floor.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'castle-butte'
FRAMES, SPEED = 48, 200
META = {"title": "Castle Butte", "category": "nature",
        "description": "Castle Butte, a broad, flat-topped clay butte, stands alone on the floor of the Big Muddy valley in Saskatchewan in late sun, while a hawk circles and a small pickup raises dust on "
                       "the track. #saskatchewan #badlands #pixelart"}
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

# The series' ramps (the opener's), shadow .. full light, 11 steps (0-10), then this design's own.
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
    # ---- this design's own
    # Castle Butte's pale clay in late sun: violet shade (0-1), mauve grey (2-3), lilac taupe (4-5), grey buff (6-7), warm buff (8-9), cream (10); grey, never rose, so it is clay and not flesh
    'sk_castle_clay': pk.make_ramp(['#3E3862', '#6A6084', '#988C98', '#C6B29E', '#E8D0AA', '#FFF0CC']),
    # the darker beds of its cap: plum brown (0-1), umber (2-3), brown (4-5), tan (6-7), pale tan (8-9), cream (10)
    'sk_castle_band': pk.make_ramp(['#3A2A48', '#624450', '#8C6254', '#B48866', '#D8AE84', '#F2D6AC']),
    # silver sagebrush: blue teal shade (0-1), grey green (2-3), sage (4-5), silver sage (6-7), pale silver (8-9), white (10)
    'sk_castle_sage': pk.make_ramp(['#22405A', '#486872', '#7A9488', '#A8BC9E', '#D2DCBC', '#F4F4DE']),
    # the valley floor's native grass in September: teal shade (0-1), olive (2-3), khaki (4-5), tawny (6-7), straw gold (8-9), pale straw (10)
    'sk_castle_grass': pk.make_ramp(['#2A4A5A', '#56704E', '#8C8A52', '#BCA05A', '#E2C27A', '#FFE8B0']),
})
SAFE.update({'sk_castle_clay': None, 'sk_castle_band': None, 'sk_castle_sage': None, 'sk_castle_grass': None})            # not behind the text in this design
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


# ---- sky and clouds

def sky(T, stops, ramp='sk_evening'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def drifts(T, puffs, ramp='sk_cumulus', on=None):
    """Level drifts of fair-weather cloud in the evening: each puff (column, row of its flat base, half length, height, step) a low soft dome on a level base, lit rose and cream from below and on its sunny left
    end, its top in lilac shade; puffs overlap into a few long drifts. on: where they may lie."""
    for x, base, a, b, step in puffs:
        u = (XX - x) / a
        top = base - b * np.sqrt(np.clip(1 - u * u, 0, 1)) - 0.6 * (vn(XX, 0 * XX + base, 2.0, int(x)) - 0.5)
        here = (np.abs(u) < 1) & (YY >= np.round(top)) & (YY <= base)
        if on is not None:
            here &= on
        depth = (YY - top) / max(b, 1)
        s = step - 1.6 + 2.2 * depth + 0.8 * (u < -0.3)
        T.put(here, ramp, whole(np.clip(s, 1.0, 9.0), 2))


# ---- the land

def valley_walls(T, skyline, horizon, spurs, ramp='sk_haze'):
    """The Big Muddy's far valley walls: low eroded slopes in haze from a hand-laid skyline down to the floor's horizon, running off both edges, with lit faces leaning toward the sun and a few shaded draws
    (spurs: (column at the skyline, column at the foot, width), a draw in shade on the right of each lit face)."""
    top = curve(skyline, XX)
    on = (YY >= np.round(top)) & (YY < horizon)
    s = 4.4 - 0.25 * (YY - top)
    for x0, x1, w in spurs:
        t = np.clip((YY - top) / np.maximum(horizon - top, 1), 0, 1)
        mid = x0 + (x1 - x0) * t
        s = s - 1.2 * ((XX - mid > 0) & (XX - mid < w))
    T.put(on, ramp, whole(s, 2))


def floor(T, horizon, P):
    """The valley floor from the horizon to us: the far floor one hazy olive band, darker and greener toward the track; past the track tawny native grass in short leaning streaks, gold in the sun and copper
    where a cloud's shadow lies."""
    y = P['track'][1]
    q = np.clip((YY - horizon) / max(y - horizon, 1), 0, 1)
    s = 5.0 - 1.0 * q + 0.5 * (vn(XX, YY * 3, 3.0, 22) > 0.7)
    T.put((YY >= horizon) & (YY < y), 'sk_castle_grass', whole(s, 2))
    n = vn((XX + 0.5 * YY) / 1.4, YY * 1.6, 1.0, 21)
    near = np.clip((YY - y) / 8.0, 0, 1)
    T.put(YY >= y, 'sk_castle_grass', whole(5.4 - 0.6 * near + near * (1.4 * (n > 0.64) - 1.0 * (n < 0.30)), 2))


def shadow(P, deep=2.2, soft=3.0, seed=11):
    """A cloud's shadow lying over the near grass: the steps it takes away from the ground's own ramps below the track, its sunny edge a soft wandering line through (row, column) points, so the grass darkens
    along its own ramp to copper and never greys."""
    line_ = curve(P['shade'], YY) + 3.0 * (vn(YY, 0 * YY, 4.0, seed) - 0.5)
    inside = np.clip((line_ - XX) / soft + 0.5, 0, 1) * np.clip((YY - P['shade_top']) / 2.0, 0, 1)
    return -deep * inside


def apron(T, B):
    """The grass under the butte: a low rise of green-gold grass round it, lit on its left; the talus is laid over it."""
    top = curve(B['apron'], np.clip(XX, B['apron'][0][0], B['apron'][-1][0]))
    on = (YY >= np.round(top)) & (YY <= B['foot_']) & (XX >= B['apron'][0][0]) & (XX <= B['apron'][-1][0])
    mid = 0.5 * (B['apron'][0][0] + B['apron'][-1][0])
    s = 6.0 - 1.6 * np.clip((XX - mid) / 20, 0, 1) - 0.4 * (vn(XX, YY * 2, 2.0, 31) > 0.66)
    T.put(on, 'sk_castle_grass', whole(s, 2))


def butte(T, B, light=0.0):
    """Castle Butte, drawn column by column: one natural outline, never tiers. A long top that is a little uneven and higher at its left end, notched where each gully heads, so the ribs between the gullies
    are rounded at the top; steep rough flanks with eroded notches; and a broad talus apron of fallen clay fanning out onto the grass, wider than the walls, with soft ragged edges. Three or four gullies of unlike
    width, depth and length cut down the walls, each jogging sideways once or twice, dark inside with a lit right lip, and each long one spreads a pale fan over the talus. Thin, slightly wavy beds of pale and
    buff clay run across the whole face, cut by the gullies and continuous in the shade. The late sun comes from the left: the lit face is warm cream and the right end lies in violet shade. No regular columns
    (a temple), no level steps (a ziggurat), no dark bands on the top (a roof), and no two dark marks side by side at one height (eyes)."""
    top0, tilt = B['top']
    a, b = B['span']
    base, foot = B['base'], B['foot']
    x = np.arange(N, dtype=float)
    k = np.clip((x - a) / (b - a), 0, 1)
    top = top0 + tilt * k ** 1.6 + np.round(1.3 * (vn(x, 0 * x, 7.0, 71) - 0.5))           # the long top, uneven, its right end lower
    lsl, rsl = B['slopes']
    rough = 2.8 * (vn(x, 0 * x + 5, 2.5, 72) - 0.5)                                   # eroded notches down the flanks
    top = np.where(x < a, top0 + (a - x) * lsl + rough, top)
    top = np.where(x > b, top0 + tilt + (x - b) * rsl + rough, top)
    for g in B['gullies']:                                                         # each gully heads in a notch of the top
        top = top + g['notch'] * (0.5 + 0.5 * np.cos(np.pi * np.clip(np.abs(x - g['x']) / g['half'], 0, 1)))
    top = np.round(top)
    for _ in range(2):                                                             # no lone one-column spire on the skyline (a turret)
        lone = (top < np.roll(top, 1)) & (top < np.roll(top, -1))
        top = np.where(lone, np.minimum(np.roll(top, 1), np.roll(top, -1)), top)
    low = base + np.round(1.6 * vn(x, 0 * x + 9, 3.0, 73) - 0.4)                          # the walls' foot, uneven
    wall = (YY >= top[None, :]) & (YY <= low[None, :])
    cols = np.where(wall.any(0))[0]
    L, R = cols.min(), cols.max()
    u = (XX - L) / max(R - L, 1)
    dark = u > B['terminator'] + 0.08 * (vn(0 * XX, YY, 3.0, 74) - 0.5)
    # the talus apron: a low mound of fallen clay, wider than the walls, its top edge soft and ragged
    tl, tr = B['talus']
    rise = np.clip(np.minimum(XX - tl, tr - XX) / B['talus_soft'], 0, 1) ** 0.8
    t_top = foot - (foot - base + 2) * rise + 1.6 * (vn(XX, 0 * XX + 3, 2.0, 75) - 0.5)
    talus = (YY >= np.round(t_top)) & (YY <= foot) & (XX >= tl) & (XX <= tr) & (rise > 0)
    ts = 6.4 - 0.4 * (vn(XX * 1.5, YY * 3, 2.0, 76) > 0.6) + 0.3 * (YY - foot)
    # the walls as relief: a height field of broad spurs and bays with the gullies cut in as troughs that wander, widen downward
    # and fade out where they end, lit by its own slope from the left: the side of a trough facing the sun is cream, the side turned
    # away is shaded. Nothing is evenly spaced, so nothing reads as columns.
    xf = np.arange(-1, N + 1, dtype=float)
    Xf, Yf = np.meshgrid(xf, np.arange(N, dtype=float))
    d = 1.6 * vn(Xf, Yf * 0.5, 7.0, 81) + 0.5 * vn(Xf, Yf * 0.25, 2.0, 82)
    for n, g in enumerate(B['gullies']):
        start = top[np.clip(int(round(g['x'])), 0, N - 1)]
        t = np.clip((Yf - start) / max(g['end'] - start, 1), 0, 1)
        c = g['x'] + 1.6 * (vn(Yf, 0 * Yf + n, 4.0, 80 + n) - 0.5)
        for jr, dx in g['jogs']:
            c = c + dx * (Yf >= jr)
        wid = 0.7 + g['widen'] * t
        fade = np.clip((g['end'] + 1 - Yf) / 2.0, 0, 1) * (Yf >= start - 1)
        d = d - g['depth'] * fade * np.exp(-((Xf - c) / wid) ** 2)
    slope = (d[:, 2:] - d[:, :-2]) / 2                                             # > 0: the face turns toward the sun
    depth = d[:, 1:-1]
    s = 6.6 - 0.6 * u + 1.6 * np.clip(slope, -1.5, 1.0) + 0.5 * np.clip(depth, -2.5, 0.6)
    s = np.where(XX < a, s + 0.4, s)
    s = np.where(YY == top[None, :], np.maximum(s, 8.2 - 0.8 * u), s)                   # the top edge catching the sun
    # the beds: thin, slightly wavy lines across the whole face, pale or buff by turns, carried through the shade; the troughs cut them
    bed = np.zeros((N, N), bool)
    for i, r in enumerate(B['beds']):
        row = r + np.round(0.45 * np.sin(XX * 0.13 + 1.7 * i) + 0.4 * (vn(XX, 0 * XX + i, 9.0, 78) - 0.5))
        on = wall & (YY == row) & (YY > top[None, :]) & (depth > -0.9)
        if i % 2 == 0:
            bed |= on
        else:
            s = np.where(on, s + 0.7, s)
    for g in B['gullies']:                                                         # each long gully spreads a pale fan over the talus
        if g['end'] >= base - 1:
            m = g['x'] + sum(dx for _, dx in g['jogs'])
            fan = talus & (YY > g['end']) & (np.abs(XX - m) <= 0.7 * (YY - g['end']) + 0.5)
            ts = np.where(fan, 7.4 - 0.3 * (YY - g['end']) / 3, ts)
    # violet shade on the right end, each material down its own ramp, keeping the relief
    s = np.where(dark, np.clip(s - 3.6, 1.0, 4.4), s)
    ts = np.where(dark, np.clip(ts - 3.2, 1.0, 4.0), ts)
    T.put(talus & ~wall, 'sk_castle_clay', whole(ts + light, 2))
    T.put(wall & ~bed, 'sk_castle_clay', whole(s + light, 2))
    T.put(wall & bed, 'sk_castle_band', whole(np.where(dark, np.clip(s + 0.9, 1.0, 4.6), 9.0 - 0.6 * u + 0.6 * np.clip(slope, -1, 0.5)) + light, 2))
    # grass tufts reaching up into the talus edge, so it meets the grass softly
    edge = talus & ~wall & (YY <= np.round(t_top) + 1) & (vn(XX * 2, YY * 2, 1.5, 79) > 0.55)
    T.put(edge, 'sk_castle_grass', whole(np.where(dark, 3.6, 5.4) + light, 2))


SAGE = [['.aa..', 'abbbc', 'bbccc'],
        ['aa.', 'bbc'],
        ['..aab.', '.abbbc', 'abbbcc']]


def sage(T, clumps, shade=None):
    """Silver sagebrush: hand-placed low clumps (column, foot row, shape) with a ragged top, lit on the upper left, each with a short shadow to its right on the ground. shade: the cloud shadow's steps; a clump
    in it is laid half a shadow brighter, so that it stays silver over the darker grass and never turns into a dark hole."""
    ground = [T.index('sk_castle_grass')]
    for x, foot, k in clumps:
        rows = SAGE[k]
        w = len(rows[0])
        for i in range(1, 3):
            c = x + w - 1 + i
            if 0 <= c < N and T.name[foot, c] in ground:
                T.dot(c, foot, T.names[T.name[foot, c]], max(0.5, T.step[foot, c] - 1.5))
        light = 0.0 if shade is None else -0.5 * shade[foot, min(N - 1, x + 1)]
        T.sprite(rows, x, foot, dict(a=('sk_castle_sage', 6.6 + light), b=('sk_castle_sage', 4.6 + light), c=('sk_castle_sage', 2.8 + light)))


def track(T, P, light=0.0):
    """A dirt track across the floor, level: a far rut, a grassy crown and a near rut, in pale gravel lit by the low sun, broken here and there by grass so it is never one even bar."""
    y, x0 = P['track'][1], P['track'][0]
    n = vn(XX * 1.2, YY, 2.0, 51)
    T.put((YY == y - 2) & (XX >= x0) & (n < 0.82), 'sk_gravel', whole(5.2 + light, 2))
    T.put((YY == y - 1) & (XX >= x0), 'sk_castle_grass', whole(4.6 + light, 2))
    T.put((YY == y) & (XX >= x0) & (n > 0.12), 'sk_gravel', whole(4.4 + light, 2))


# ---- the pickup and its dust

# a plain small pickup, side on, driving right: bed on the left, lower than the cab, one wide side window, a sloping nose with a headlamp pixel, dark tyres with a hub; no badge or name.
# letters: r lit body, d body, k shade, g glass, w tyre, h hub, l lamp
PICKUP = ['......rrr....',
          '......rggr...',
          'rrrrrrrrrrrr.',
          'dwwdddddddwwl',
          '.wh......wh..']
PICKUP_INK = dict(r=('sk_red', 6.4), d=('sk_red', 4.6), k=('sk_red', 2.6), g=('sk_lake', 7.4), w=('sk_steel', 1.0), h=('sk_steel', 5.0), l=('sk_lamp', 8.6))
LAP, STEP = 96, 3                     # columns a loop, columns a pose
LIFE = 8                              # poses a puff of dust lives


def pickup_x(P, p):
    """The pickup's left column at pose p: LAP columns a loop from P['enter'], wrapping so it leaves on the right and comes back in from the left."""
    return (P['enter'] + STEP * p + 16) % LAP - 16


def dust(P, p, still=None):
    """Gold dust behind the pickup: a puff is raised at the rear wheel every second pose and stays where it was raised, swelling, rising a little and thinning over LIFE poses; returned as the steps it lifts the
    ground along its own ramps (so it never greys), most where it is thickest. Puffs raised in the last lap are counted too, so the loop has no seam."""
    lift = np.zeros((N, N))
    foot = P['track'][1]
    for born in range(0, BEATS, 2):
        age = (p - born) % BEATS
        if age >= LIFE:
            continue
        x = pickup_x(P, born) + 1
        if not -6 <= x < N + 4:
            continue
        y, r = foot - 2.0 - 0.45 * age, 1.0 + 0.30 * age
        lift += 3.0 * (1 - age / LIFE) ** 0.9 * np.exp(-((XX - x + 0.4 * age) / (1.4 * r)) ** 2 - ((YY - y) / r) ** 2)
    lift = whole(np.minimum(lift, 3.0), 2)
    lift[(lift < 0.5) | (YY > foot)] = 0
    if still is not None:
        lift[still] = 0
    return lift


# ---- the hawk

# a hawk circling, seen from below and a little to the side, flying right: the far wing short and raised behind the shoulder, the near wing broad, bent at the wrist and trailing back to dark tips; a pale breast,
# a dark head with a pale cere pixel, a rufous tail. letters: k dark wing and tips, m wing, b breast, e head, y cere, t tail
HAWK = {'bank': ['..........k',
                 '.........mk',
                 'kkmmm..mmm.',
                 '..mmmmbbey.',
                 '...ttb.....'],
        'level': ['kk.......kk',
                  '.mmm...mmm.',
                  '...mmbbmm..',
                  '....tbey...',
                  '....t......']}
HAWK_INK = dict(k=('sk_fur', 1.2), m=('sk_fur', 3.0), b=('sk_fur', 7.6), e=('sk_fur', 2.0), y=('sk_yellow', 6.4), t=('sk_fur', 5.6))


def hawk_at(P, p):
    """Where the hawk is at pose p: once round an ellipse a loop, flying left on its near (lower) half and right on its far half, head first; it banks on the long straights and glides level at the ends."""
    cx, cy, rx, ry = P['hawk']
    a = 2 * np.pi * p / BEATS
    x, y = cx + rx * np.cos(a), cy + ry * np.sin(a)
    right = np.sin(a) < 0                                                # x falls while sin(a) > 0
    pose = 'level' if abs(np.cos(a)) > 0.8 else 'bank'
    return int(np.floor(x + 0.5)), int(np.floor(y + 0.5)), pose, not right


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.0), (16, 1.0), (28, 2.0), (37, 3.25), (45, 5.0)],
        clouds=((43, 11, 7, 2.2, 6.4), (51, 10, 8, 2.6, 6.8), (60, 11, 6, 2.0, 6.0), (36, 16, 5, 1.6, 5.8), (46, 17, 6, 1.8, 6.2)),
        horizon=45,
        skyline=[(-2, 37.5), (4, 36.5), (9, 38.0), (13, 39.0), (18, 40.0), (40, 41.0), (52, 40.5), (58, 39.0), (62, 38.0), (66, 37.5)],
        spurs=((5, 3, 2), (11, 13, 2), (60, 58, 2)),
        butte=dict(top=(25, 2), span=(25, 54), slopes=(3.2, 2.2), base=41, foot=46, terminator=0.66,
                   talus=(12, 66), talus_soft=10,
                   beds=(31, 34, 38),
                   gullies=(dict(x=27, notch=2, half=3, widen=1.4, end=41, depth=3.2, jogs=((30, 1), (36, -1))),
                            dict(x=35, notch=1, half=2, widen=0.0, end=33, depth=2.2, jogs=((29, 1),)),
                            dict(x=42, notch=3, half=4, widen=2.2, end=42, depth=3.7, jogs=((31, -1), (38, 1))),
                            dict(x=51, notch=2, half=3, widen=1.0, end=41, depth=3.0, jogs=((33, 1),))),
                   apron=[(10, 45), (17, 43.5), (24, 42.5), (40, 42.8), (56, 42.5), (62, 43.5), (66, 44.5)], foot_=46),
        track=(0, 55), enter=4, shade=((56, 62), (60, 56), (64, 50)), shade_top=56, deep=2.8,
        sage=((4, 59, 0), (16, 60, 2), (29, 58, 1), (40, 62, 0), (49, 58, 2), (58, 61, 1), (10, 52, 1), (25, 51, 1), (56, 52, 1)),
        hawk=(15, 16, 8, 2.5),
    ),
}
PLAN[False] = dict(
    sky=[(0, 1.0), (4, 2.5), (34, 2.5), (40, 2.75), (44, 3.5)],
    clouds=((60, 24, 5, 1.6, 6.0), (2, 27, 5, 1.4, 5.6)),
    horizon=44,
    skyline=[(-2, 38.5), (4, 37.5), (9, 39.0), (14, 40.0), (20, 40.5), (40, 41.0), (54, 40.0), (60, 39.0), (66, 38.5)],
    spurs=((5, 3, 2), (11, 13, 2), (61, 59, 2)),
    butte=dict(top=(31, 1), span=(29, 53), slopes=(3.0, 2.0), base=41, foot=45, terminator=0.66,
               talus=(19, 64), talus_soft=8,
               beds=(34, 37, 40),
               gullies=(dict(x=31, notch=1, half=2, widen=0.8, end=41, depth=3.2, jogs=((36, 1),)),
                        dict(x=40, notch=2, half=3, widen=1.6, end=42, depth=3.7, jogs=((34, -1),)),
                        dict(x=48, notch=1, half=2, widen=0.0, end=37, depth=2.7, jogs=((35, 1),))),
               apron=[(16, 44), (22, 42.5), (28, 41.8), (42, 42), (56, 41.8), (62, 42.5), (66, 43.5)], foot_=45),
    track=(0, 53), enter=4, shade=((44, 14), (50, 30), (54, 62), (58, 56), (64, 50)), shade_top=45, deep=4.2,
    sage=((4, 57, 0), (18, 59, 2), (30, 56, 1), (42, 59, 0), (51, 56, 2), (59, 59, 1), (12, 50, 1), (40, 49, 1), (8, 62, 2), (26, 62, 0), (48, 62, 1)),
    hawk=(10, 33, 6, 2.0),
)

GROUND = ('sk_castle_grass', 'sk_gravel', 'sk_castle_sage')


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    clear = None if art else ~((XX >= 10) & (XX <= 54) & (YY <= 28))
    drifts(T, P['clouds'], on=clear)
    H = P['horizon']
    valley_walls(T, P['skyline'], H, P['spurs'])
    floor(T, H, P)
    B = P['butte']
    apron(T, B)
    butte(T, B, light=-0.8)
    track(T, P)
    cloud_shadow = shadow(P, deep=P['deep'])
    sage(T, P['sage'], cloud_shadow)
    uncross(T)                                                          # the land and the butte stand still, so this is safe here
    T.sprite(PICKUP, pickup_x(P, p), P['track'][1] + 1, PICKUP_INK)
    hx, hy, pose, flip = hawk_at(P, p)
    T.sprite(HAWK[pose], hx - 5, hy + 2, HAWK_INK, flip=flip)
    T.lift = dust(P, p) + cloud_shadow
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    T.lay(im, lift=T.lift, only=GROUND)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'butte evening')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    skies = {'late sun': [(y, pk.shade('sk_evening', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
