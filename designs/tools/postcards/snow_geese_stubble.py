"""snow-geese-stubble: a white cloud of snow geese lifts off a barley stubble field at sunrise, a red barn behind, one goose late; Saskatchewan series on a 64x64 LED panel.

The picture. A clear September sunrise over a harvested barley field in Saskatchewan, when the snow geese stop on the stubble on their way south. The stubble runs in pale gold rows to a level horizon, violet in
the long shadows at the left and lit gold toward the sun. A low bank of cloud lies along the horizon, violet-grey with its base lit rose and peach from below, under a sky that clears from peach to deep blue overhead.
Dark shelterbelts line the far field. Right of centre stands a plain red gambrel barn with white trim, symmetrical, its one door a plain dark opening. Left of the barn a soft white clump of
geese still sits on the far field, and from it the flock lifts in one plume of white geese with black wingtips, leaning up and to the right and opening out as it climbs: thick and small low down, looser
and larger higher up, the biggest nearest the eye at the top. The rest of the sky is clear. In front one late goose runs along a furrow, one wing raised, its neck stretched up.

The story, once a loop (48 frames at 200 ms). In the art the plume is a fan: each goose rises along a ray from a point under the field and to the left through its own start in the patch, the rays
turning a little to the right as they climb, and grows as it nears the eye; the rays never cross, so two geese never fly through each other. On the face the geese follow three hand-laid lanes from the patch, nested so they never cross,
that bend right under the clock and climb the right edge. Either way each goose moves three places a loop into the place of the goose three ahead, so the lift-off never ends and frame 48 is frame 0. The geese
move and beat their wings in three groups, each on one frame in three, so a third of the flock changes in any step; the wingbeat is five poses (wings up, up, level, down, level), each goose two poses on from
the one behind. Wings are shallow V shapes and flat bars, never a cross. Where a nearer goose passes a farther one it is drawn with a one-pixel ring of sky round it. The late goose runs on the shared
three-frame beat from the left edge, legs swapping, lifts off a third of the way through the loop, climbs after the others with its legs trailing for its first strokes, and leaves the panel.

The face. The barn stands at the far left; the patch sits right of centre and the plume rises from it under the clock and up the right edge; the sky behind the text is a plain lilac-blue (sk_geese_dawn 4.1 on rows 4-25). Nothing at x 10-54 above
row 28 changes.

Scale (a person is 1.7 m). The eye is 1.6 m above the field, about 61 px to a radian. The barn, about 14 m wide, stands some 50 m off (its foot 2 rows under the horizon): 15 px wide (13 on the face); a person beside it would be 2 px. The late goose
runs about 6 m away (its feet 17 rows under the horizon): 10 px from tail to bill, about 0.9 m, a little large for a snow goose so it reads; 13 px with the raised wing, 10 px tall. Flying geese are 11, 9, 7 and 6 px across with wings spread, and 2 px far off near the patch. Resting geese are 2 x 1 px white ovals packed in one clump.

Ramps: those of the series (prairie_grain_train.py) and two of this picture, each listed with its uses: sk_geese_dawn (the sunrise sky and the lit base of the cloud bank, deep blue to peach and pale gold) and
sk_geese_barley (the stubble, violet in shadow to pale gold in the sun). The sun is about to rise off the left edge, so the light comes low from the left."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402
SLUG = 'snow-geese-stubble'
FRAMES, SPEED = 48, 200
META = {"title": "Snow Geese", "category": "nature",
        "description": "A white cloud of snow geese lifts off a barley stubble field at sunrise in Saskatchewan, a red barn behind, while one late goose runs with its wings open and lifts after the others. "
                       "#saskatchewan #snowgeese #pixelart"}
# the series' dark pair, for pale skies: a clock in deep prairie blue and a date in saskatoon-berry wine
TEXT = ('#0A2252', '#5C1236')
# the series' light pair, for dusk and night: a clock in cream and a date in wheat gold
TEXT_LIGHT = ('#FFF6E0', '#FFD47A')
# the lowest step of each ramp safe behind TEXT, and the highest safe behind TEXT_LIGHT (4.55:1 or more); None: no step is
SAFE = {
    'sk_day': 4.9, 'sk_evening': 2.4, 'sk_dusk': 6.4, 'sk_blue': 7.1, 'sk_night': 7.6, 'sk_cumulus': 3.4, 'sk_wheat': 3.8, 'sk_grass': 4.5, 'sk_aspen': 3.8, 'sk_spruce': 7.4, 'sk_sand': 3.2, 'sk_clay': 4.1,
    'sk_lake': 5.3, 'sk_haze': 3.3, 'sk_gravel': 4.2, 'sk_steel': 7.5, 'sk_hopper': 4.4, 'sk_boxcar': 6.9, 'sk_red': 7.2, 'sk_white': 1.7, 'sk_timber': 5.6, 'sk_lamp': 5.3, 'sk_orange': 4.9, 'sk_yellow': 3.0,
    'sk_teal': 4.2, 'sk_denim': 5.7, 'sk_plum': 5.9, 'sk_skin': 5.5, 'sk_fur': 6.8, 'sk_geese_dawn': 4.0, 'sk_geese_barley': 4.2}
SAFE_LIGHT = {
    'sk_day': 1.2, 'sk_evening': None, 'sk_dusk': 3.5, 'sk_blue': 3.8, 'sk_night': 5.7, 'sk_cumulus': 0.6, 'sk_wheat': 1.4, 'sk_grass': 1.3, 'sk_aspen': 1.5, 'sk_spruce': 4.6, 'sk_sand': 0.9, 'sk_clay': 1.3,
    'sk_lake': 2.5, 'sk_haze': 0.0, 'sk_gravel': 1.6, 'sk_steel': 5.3, 'sk_hopper': 2.0, 'sk_boxcar': 4.2, 'sk_red': 3.8, 'sk_white': None, 'sk_timber': 2.9, 'sk_lamp': 3.3, 'sk_orange': 2.3, 'sk_yellow': 1.0,
    'sk_teal': 1.8, 'sk_denim': 3.1, 'sk_plum': 3.5, 'sk_skin': 3.2, 'sk_fur': 4.4, 'sk_geese_dawn': 0.5, 'sk_geese_barley': 1.4}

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

def sky(T, stops, glow=None, ramp='sk_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or the moon."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the land




def shadow(edge, top, deep=2.2, soft=3.0, seed=11):
    """A shadow lying over the near field: the steps it takes away from the ground's own ramps, from the row `top` down, its sunny edge a soft wandering line through (column, row) points, so the
    field darkens along its own ramp and never greys."""
    line_ = curve(edge, YY) + 3.0 * (vn(YY, 0 * YY, 4.0, seed) - 0.5)
    inside = np.clip((line_ - XX) / soft + 0.5, 0, 1) * np.clip((YY - top) / 2.0, 0, 1)
    return -deep * inside


# ---- this picture's own ramps
pk.register_ramps({
    # the sunrise sky over the stubble: morning blue (0-1), blue (2-3), periwinkle (4-5), lilac rose (6-7), peach (8-9), pale gold glow (10)
    'sk_geese_dawn': pk.make_ramp(['#2A50AE', '#4E78CA', '#8C94D6', '#CCA0C6', '#F8B49A', '#FFDCA6']),
    # barley stubble at sunrise: violet shade (0-1), mauve (2-3), rose tan (4-5), apricot gold (6-7), pale gold (8-9), pale straw (10)
    'sk_geese_barley': pk.make_ramp(['#46386A', '#80607E', '#BA8A7C', '#E6B07C', '#F6D49A', '#FFF0CC']),
})
FINE = FINE + ('sk_geese_dawn',)
GROUND = ('sk_geese_barley',)


def stubble(T, on, horizon, vx, light=0.0, eye=1.6, rows=1.2, ramp='sk_geese_barley', seed=6):
    """Barley stubble to the horizon: straw rows running toward the vanishing point at column vx, `rows` metres apart, laid out on the ground in metres (a point d metres away lies 61 x eye / d rows below the
    horizon), paler and finer far off; where a row's pixel spans more than half a row they merge into one even gold. Near rows show short bright stalks with shaded gaps between, on the field's own ramp."""
    q = np.maximum(YY - horizon, 0.35)
    lat = (XX - vx) * eye / q
    foot = eye / q
    phase = np.mod(lat / rows + 0.35 * (vn(XX, YY, 6.0, seed + 2) - 0.5), 1.0)
    fade = np.clip(1.5 - 2.0 * foot / rows, 0, 1)
    near = np.clip((YY - horizon - 6) / 14, 0, 1)
    grain = vn(XX * 1.0, YY * 2.4, 1.1, seed) - 0.5
    s = 6.2 - 1.2 * near + fade * (1.3 * (phase < 0.34) - 1.2 * (phase > 0.72)) + grain * (0.3 + 0.9 * near)
    T.put(on, ramp, whole(np.clip(s + light, 1.5, 8.6), 2))


# ---- the barn: a plain red gambrel barn, gable end on, white trim, plain board doors; no sign, no hex sign, no cross-braced doors. Letters: t trim in sun, y trim in shade, r red in sun, q red, m red in shade,
# o door trim, d door boards, g the stone footing.
BARN = {
    True: ["......ttt......",
           "....ttqqqyy....",
           "...tqqqqqqqy...",
           ".ttrqqqqqqqqyy.",
           ".trqqqqqqqqqqy.",
           ".trqqqqqqqqqqy.",
           "ttrqqqqqqqqqqyy",
           ".rrqqqqqqqqqqm.",
           ".rrqqoooooqqqm.",
           ".rrqqodddoqqqm.",
           ".rrqqodddoqqqm.",
           ".rrqqodddoqqqm.",
           ".rrqqodddoqqqm.",
           ".ggggggggggggg."],
    False: [".....ttt.....",
            "...ttqqqyy...",
            ".ttrqqqqqqyy.",
            ".trqqqqqqqqy.",
            "ttrqqqqqqqqyy",
            ".rqqqqqqqqqm.",
            ".rqqqoooqqqm.",
            ".rqqqodoqqqm.",
            ".rqqqodoqqqm.",
            ".rqqqodoqqqm.",
            ".ggggggggggg."],
}
BARN_INK = dict(t=('sk_white', 7.0), y=('sk_white', 4.6), r=('sk_red', 5.6), q=('sk_red', 4.8), m=('sk_red', 4.0), o=('sk_white', 6.0), d=('sk_red', 2.6), g=('sk_gravel', 2.6))


# ---- the geese. Snow geese: white, black wingtips, a pink bill. Seen from the side flying right (flip for left), each pose a hand-drawn sprite (rows, anchor column, anchor row), never turned by its path:
# the body a level line with a small head, a wing leaving the shoulders on a slant, up or down, so no pose makes a plus, a T or an X. Letters: w white in sun, v white in shade, x black wingtip, p pink bill.
FLY = {
    'l': {'up': (["xx.......xx",
                  "..vw...wv..",
                  "....wwww...",
                  ".....wwwp.."], 5, 3),
          'mid': (["...........",
                   ".vwww.wwwv.",
                   "xx..wwwwpxx"], 5, 2),
          'down': (["...........",
                    "....wwwwp..",
                    "..vww..wv..",
                    "xx.......xx"], 5, 1)},
    'm': {'up': (["xx.....xx",
                  "..vw.wv..",
                  "....wwp.."], 4, 2),
          'mid': ([".........",
                   ".vwwwwwv.",
                   "xx..wwpxx"], 4, 2),
          'down': ([".........",
                    "...wwwp..",
                    ".vw...wv.",
                    "xx.....xx"], 4, 1)},
    'n': {'up': (["x.....x",
                  ".vw.wv.",
                  "...wwp."], 3, 2),
          'mid': ([".......",
                   ".vwwwv.",
                   "x..wp.x"], 3, 2),
          'down': ([".......",
                    "...wwp.",
                    ".vw.wv.",
                    "x.....x"], 3, 1)},
    's': {'up': (["u...u.", ".w.ww.", "..ww.."], 2, 2),
          'mid': (["u...u.", ".w.ww.", "..ww.."], 2, 2),
          'down': ([".www..", "w...wu", "u....."], 2, 0)},
    '2': {k: (["ww"], 1, 0) for k in ('up', 'mid', 'down')},
}
FLY_INK = dict(w=('sk_white', 7.2), v=('sk_white', 2.6), x=('sk_steel', 1.4), p=('sk_red', 8.2), u=('sk_white', 1.4))
BEAT5 = ('up', 'up', 'mid', 'down', 'mid')                     # the flock's wingbeat, five moves


def draw(T, spr, x, y, ink, flip=False, light=0.0):
    """A sprite (rows, anchor column, anchor row) with its anchor on (x, y), rounded to whole pixels; flip faces it left. Once the flock has begun (T.under holds the picture without
    birds), a bird drawn over or beside one drawn before it first clears a one-pixel ring of the picture beneath round itself, so two geese that meet read as one in front of the other, not as one
    shape."""
    rows, ax, ay = spr
    x0, y0 = int(np.floor(x + 0.5)), int(np.floor(y + 0.5))
    cells = []
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink:
                c = (len(row) - 1 - i) if flip else i
                cells.append((x0 + c - ((len(row) - 1 - ax) if flip else ax), y0 + j - ay, ch))
    if getattr(T, 'under', None) is not None:
        mine = {(cx, cy) for cx, cy, _ in cells}
        for cx, cy, _ in cells:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    px, py = cx + dx, cy + dy
                    if (px, py) not in mine and 0 <= px < N and 0 <= py < N and T.birds[py, px]:
                        T.step[py, px], T.name[py, px] = T.under[0][py, px], T.under[1][py, px]
                        T.birds[py, px] = False
        for cx, cy, _ in cells:
            if 0 <= cx < N and 0 <= cy < N:
                T.birds[cy, cx] = True
    for cx, cy, ch in cells:
        T.dot(cx, cy, ink[ch][0], ink[ch][1] + light)


# the late goose on the ground, side on, running right with its near wing raised up and back (the far wing hidden behind the body), neck stretched up, the pink bill forward, legs swapping;
# 13 x 10 px, the anchor on its feet. Letters as FLY, and l for the pink legs.
GROUND_POSES = {
    'run1': (["x............",
              "xxv..........",
              ".xvw.......ww",
              "..vww......wp",
              "...vww....w..",
              "..vwwwwwwwww.",
              "..vvwwwwwwv..",
              "....vvvvv....",
              ".....l..l....",
              "....l....l..."], 6, 9),
    'run2': (["x............",
              "xxv..........",
              ".xvw.......ww",
              "..vww......wp",
              "...vww....w..",
              "..vwwwwwwwww.",
              "..vvwwwwwwv..",
              "....vvvvv....",
              "......ll.....",
              ".....l..l...."], 6, 9),
}
LATE_INK = dict(FLY_INK, l=('sk_red', 7.0))



def lane_places(pts, gap, sizes, jitter=0.0, seed=0):
    """Places every `gap` px along a hand-laid path of (column, row) points, each with the size its row gives: sizes is ((row, size), ...) from the top down, the first whose row the place lies above.
    jitter: a fixed sideways wander per place, so a lane loosens into a cloud."""
    P = np.array(pts, float)
    seg = np.hypot(*np.diff(P, axis=0).T)
    at = np.concatenate([[0], np.cumsum(seg)])
    out = []
    for i, d in enumerate(np.arange(0, at[-1] + 1e-6, gap)):
        x, y = np.interp(d, at, P[:, 0]), np.interp(d, at, P[:, 1])
        if jitter and i:
            x += jitter * (2 * float(_hash(float(i), 3.0, seed)) - 1)
            y += 0.6 * jitter * (2 * float(_hash(float(i), 5.0, seed)) - 1)
        size = next(z for r, z in sizes if y <= r)
        out.append((x, y, size))
    return out


def flock(T, lanes, k):
    """The lifting flock at frame k. Each lane is a list of places from a resting goose on the far field up into the sky, `per` = 3: every goose moves three places a loop into the place of one
    three ahead, so frame FRAMES is frame 0 again. The geese of a lane fall into three groups by their place, and each group moves and beats its wings on one frame in three, the groups on
    different frames: a third of the flock changes in any one step, and no pixel can change twice within three frames. Size: that of the place a goose is nearer to; wingbeat: five steps of
    its own, two steps on from the goose behind (16 steps a loop, so the loop closes). On the face no goose comes into the still box round the clock."""
    for n, (pts, gap, sizes, jitter, per, off) in enumerate(lanes):
        places = lane_places(pts, gap, sizes, jitter, seed=n + 1)
        last = len(places) - 1
        for j in range(-per, last + 1):
            u = (k - (j + n) % 3) // 3                                     # the moves this goose has made since frame 0
            f = j + per * u / (FRAMES // 3) + off
            if f < 0 or f >= last:
                continue
            i = int(np.floor(f))
            t = f - i
            a, b = places[i], places[i + 1]
            x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            size = a[2] if t < 0.5 else b[2]
            draw(T, FLY[size][BEAT5[(u + 2 * j + 3 * n) % 5]], x, y, FLY_INK)


def fan(T, F, k):
    """The lifting flock of the art at frame k, as a fan: each goose rises along a ray from a focus under the field through its own start on the far field, turned a little as it climbs, and
    grows as it nears the eye (its distance along the ray, m, is 1 on the field). Places along a ray are evenly spaced in log m, so geese spread apart as they grow; neighbouring rays are half a
    place apart. No two rays cross, so two geese never pass through each other. Each goose moves three places a loop into the place of one three ahead (frame FRAMES is frame 0), in three
    groups that move and beat their wings on one frame in three each; the wingbeat as flock(). The geese are drawn far ones first."""
    qx, qy = F['focus']
    birds = []
    for i, a in enumerate(F['starts']):
        ax, ay = a - qx, F['y0'] - qy
        for j in range(-F['per'], 60):
            moves = (k - (i + j) % 3) // 3
            s = (j + 0.5 * (i % 2) + F['per'] * moves / (FRAMES // 3)) * F['ds']
            if s < 0:
                continue
            m = np.exp(s)
            if m > F['mmax']:
                break
            c, sn = np.cos(F['turn'] * s), np.sin(F['turn'] * s)
            size = next(z for lim, z in F['sizes'] if m < lim)
            birds.append((m, qx + (c * ax - sn * ay) * m, qy + (sn * ax + c * ay) * m, size, BEAT5[(moves + 2 * j + 3 * i) % 5]))
    for m, x, y, size, pose in sorted(birds, key=lambda b: b[0]):
        draw(T, FLY[size][pose], x, y, FLY_INK)


def resting(T, band, seed=31):
    """The geese still on the far field, one soft clump like a drift of snow: band is (centre column, centre row, half width, half height). Inside a ragged oval the ground is
    pale grey-lilac (the shaded sides of packed birds), and on it white geese as short ovals in offset rows, packed tighter toward the middle; nothing dark inside, and no level edge."""
    cx, cy, rx, ry = band
    ang = np.arctan2((YY - cy) / ry, (XX - cx) / rx)
    edge = 1.0 + 0.22 * (vn(5 * np.cos(ang) + 9, 5 * np.sin(ang) + 9, 1.0, seed) - 0.5) + 0.12 * np.sin(3 * ang + 1.3)
    r = np.hypot((XX - cx) / rx, (YY - cy) / ry)
    inside = r < edge
    T.put(inside, 'sk_white', 5.6 - 0.8 * np.clip(r, 0, 1))
    for row in range(int(cy - ry) - 1, int(cy + ry) + 2):
        off = 1.25 * (row % 2) + 2.5 * float(_hash(float(row), 1.0, seed))
        for x in np.arange(cx - rx - 3 + off, cx + rx + 3, 2.5):
            xi = int(round(x + 0.8 * (float(_hash(x, float(row), seed + 1)) - 0.5)))
            if not (0 <= xi + 1 < N and 0 <= row < N) or not (inside[row, xi] and inside[row, xi + 1]):
                continue
            rr = r[row, xi]
            if float(_hash(x, float(row), seed + 2)) < 1.25 - 0.8 * rr:
                T.dot(xi, row, 'sk_white', 7.0 - 0.6 * rr)
                T.dot(xi + 1, row, 'sk_white', 7.6 - 0.6 * rr)


def late(T, keys, k, u0, group=1):
    """The late goose at frame k: keyframes of (fraction of the loop, column, feet row, kind); between two it moves evenly. On the ground it runs on the shared beat with its wings raised, its legs
    swapping every pose. Once in the air it moves and beats its wings on one frame in three, like a group of the flock, its legs trailing for the first strokes, so it never relights a pixel a
    goose of the flock has just left."""
    def at(t):
        u = (t + u0) % 1.0
        i = next(i for i in range(len(keys) - 1) if keys[i][0] <= u < keys[i + 1][0])
        a, b = keys[i], keys[i + 1]
        f = (u - a[0]) / (b[0] - a[0])
        return a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f, a[3], i
    p = beat(k)
    x, y, kind, i = at(p / BEATS)
    if kind == 'run':
        draw(T, GROUND_POSES['run1' if p % 2 == 0 else 'run2'], x, y, LATE_INK)
        return
    n = (k - group) // 3                                                  # its moves in the air since frame 0
    x, y, kind, i = at(3 * n / FRAMES + group / FRAMES)
    if kind in FLY:
        draw(T, FLY[kind][BEAT5[n % 5]], x, y, FLY_INK)
        if keys[i - 1][3] == 'run':
            T.dot(x - 2, y + 1, 'sk_red', 7.0)
            T.dot(x - 3, y + 1, 'sk_red', 6.0)


def bank(T, tops, base, ramp='sk_cumulus', sun_x=0, light=0.0, seed=21):
    """A low bank of cloud lit from below by the rising sun: its skyline a smooth line through hand-laid (column, row) heads, its base nearly level on the row `base` with a ragged end; violet-grey
    toned by depth below its own skyline, warming toward the base, which carries two rows of rose and peach, brighter on the sun's side."""
    top = curve(tops, np.clip(XX, tops[0][0], tops[-1][0])) + 0.8 * (vn(XX, 0 * XX, 1.7, seed) - 0.5)
    foot = base + np.round(0.9 * (vn(XX, 0 * XX, 3.1, seed + 1) - 0.4))
    on = (XX >= tops[0][0]) & (XX <= tops[-1][0]) & (YY >= np.round(top)) & (YY <= foot)
    depth = YY - top
    warm = np.clip(1 - (XX - sun_x) / 70, 0, 1)
    T.put(on, ramp, whole(np.clip(1.0 + 0.22 * depth + 0.6 * warm + light, 0.4, 3.2), 2))
    T.put(on & (YY >= foot - 1) & (YY < foot), 'sk_geese_dawn', whole(6.4 + 1.2 * warm, 2))
    T.put(on & (YY >= foot), 'sk_geese_dawn', whole(7.6 + 1.6 * warm, 2))


def belt(T, row, a, b, tall, step=1.8, ramp='sk_haze', seed=4):
    """A far shelterbelt standing on the horizon row: one rolling line of round crowns from column a to b, about `tall` rows high, tapering at its ends, its sunny left edges a step lighter."""
    span = np.clip((XX - a) / max(1, b - a), 0, 1)
    top = row - tall * np.sin(span * np.pi) ** 0.35 * (0.55 + 0.7 * vn(XX, 0 * XX, 1.6, seed)) + 0.6
    on = (XX >= a) & (XX <= b) & (YY >= np.round(top)) & (YY <= row)
    lit = on & ~np.roll(on, 1, axis=1)
    T.put(on, ramp, whole(step - 0.6 * (vn(XX, YY, 1.5, seed + 3) > 0.6), 2))
    T.put(lit, ramp, step + 1.0)


def barn(T, art, x0, foot):
    rows = BARN[art]
    T.sprite(rows, x0, foot, BARN_INK)


# ---- the picture

SIZES_FACE = ((26, 'm'), (40, 'n'), (45, 's'), (99, '2'))
PLAN = {
    True: dict(
        sky=[(0, 0.2), (12, 1.6), (24, 3.0), (33, 4.4), (39, 6.0), (43, 7.2)], glow=(-2, 43, 16, 2.0, 0.6),
        horizon=43, vx=22, belts=((36, 63, 4, 1.0), (-4, 10, 2, 2.0), (24, 31, 1, 2.2)), barn=(45, 45),
        clouds=(((-2, 31), (8, 28), (18, 30), (30, 27), (44, 29), (56, 26), (66, 28)), 36),
        band=(27, 47.0, 12.5, 2.7),
        shade=((44, 4), (54, 22), (64, 48)), deep=1.8, light=-1.4, bank=0.0,
        fan=dict(focus=(8, 90), y0=45, starts=(15, 19.5, 24, 28.5, 33, 37.5), ds=0.24, per=3, mmax=2.3, turn=0.25,
                 sizes=((1.1, '2'), (1.25, 's'), (1.45, 'n'), (1.7, 'm'), (99, 'l'))),
        late=((0.0, -9, 60, 'run'), (0.32, 17, 60, 'run'), (0.40, 22, 53, 'l'), (0.52, 29, 41, 'l'), (0.66, 37, 28, 'm'), (0.80, 46, 16, 'm'), (0.92, 55, 6, 'n'), (1.0, 62, -4, 'gone'), (1.01, 62, -4, 'gone')),
        late0=0.24,
    ),
}
PLAN[False] = dict(
    sky=[(0, 2.0), (4, 4.1), (25, 4.1), (29, 3.8), (34, 4.2), (42, 5.2), (47, 6.2)], glow=(-2, 47, 14, 1.6, 0.6),
    horizon=47, vx=22, belts=((-4, 22, 3, 1.0), (44, 66, 2, 2.0)), barn=(1, 49),
    clouds=(((-2, 31), (9, 28), (21, 30), (33, 28), (45, 29), (57, 27), (66, 29)), 43),
    band=(40, 50.6, 9.5, 2.9),
    shade=((48, 14), (56, 34), (64, 60)), deep=2.4, light=-2.8, bank=-1.2,
    lanes=(([(32, 50), (38, 44), (46, 38), (54, 34), (60, 30), (61, 18), (62, 6), (63, -8)], 11, SIZES_FACE, 0.0, 3, 0.0),
           ([(38, 51), (44, 47), (52, 42), (60, 38), (72, 35)], 11, SIZES_FACE, 0.0, 3, 0.5),
           ([(44, 52), (52, 49), (60, 46), (72, 44)], 11, SIZES_FACE, 0.0, 3, 0.25)),
    late=((0.0, -9, 61, 'run'), (0.32, 15, 61, 'run'), (0.40, 21, 53, 'm'), (0.55, 29, 43, 'm'), (0.72, 41, 35, 'n'), (0.88, 54, 31, 'n'), (1.0, 68, 28, 'gone'), (1.01, 68, 28, 'gone')),
    late0=0.24,
)


def scene(art, k=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], P['glow'], ramp='sk_geese_dawn')
    H = P['horizon']
    bank(T, *P['clouds'], light=P['bank'])
    T.put(YY == H, 'sk_haze', 3.4)
    for a, b, tall, step in P['belts']:
        belt(T, H, a, b, tall, step)
    stubble(T, YY >= H + 1, H, P['vx'], light=P['light'])
    barn(T, art, *P['barn'])
    resting(T, P['band'])
    uncross(T)
    T.under, T.birds = (T.step.copy(), T.name.copy()), np.zeros((N, N), bool)
    if 'fan' in P:
        fan(T, P['fan'], k)
    else:
        flock(T, P['lanes'], k)
    late(T, P['late'], k, P['late0'])
    T.lift = shadow(P['shade'], H + 2, deep=P['deep'])
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    T = scene(art, k)
    T.lay(im, lift=T.lift, only=GROUND)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'geese')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    skies = {'snow geese dawn': [(y, pk.shade('sk_geese_dawn', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
