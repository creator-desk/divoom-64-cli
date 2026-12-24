"""small-town-rink: an old small-town indoor rink at dawn, three children in helmets chasing one puck across fresh ice, a parent with a thermos on the bench; Saskatchewan on a 64x64 LED panel.

The picture. Early morning in an old small-town rink in Saskatchewan, before anyone else has come. We stand in the gallery over the near end and look straight down the middle of the hall, so its
arched trusses show as nested, symmetrical arches, evenly spaced and narrowing toward the far end. The arched ceiling is whitewashed, pale at the crown where the lamps light it and a deeper blue grey down toward the walls;
under the second truss a level row of warm enamel bell shades hangs on short pale cords, each with a soft glow round it. At the far end a row of four high plain windows, with no bars across them, glows rose
and gold with the dawn, on a pale end wall. The fresh ice is pearl white with a faint cool blue, a little deeper at our feet, and mirrors the windows and the lamps as soft upright streaks. Low white boards
with one dark top rail run along both sides from the panel's edges to the far end, converging, and meet the far end boards under the windows; behind them stand darker blue-grey walls. At the near left a parent in a warm red
coat and a blue toque sits on the gallery's long wooden bench with a cup and a thermos. On the ice three children of different skin tones, in plain coloured jerseys (teal, orange, lilac) and rounded helmets
with a cage suggested by one darker row, chase one puck round a little loop near a plain red practice net. No team marks, crests, letters, numbers, ads or logos anywhere.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The children glide round their loop once, the leader's stick just behind the puck; the leader shoots it on a little way and they chase it,
and later it slides back between the leader and the second child before the leader takes it again, so the loop joins. The third child stumbles, goes down on both knees, gets up and skates a little faster to catch up.
The parent pours from the thermos once, sips once, and steam rises slowly from the cup in single wisps. Each child faces the way the loop carries it, and their sticks always slant.

The face. The same hall from the same place, the horizon 1 row lower, so the far boards' dark rail stays below the date, and the ice 0.6 of a step deeper. The dark text pair (TEXT) stands on the whitewash,
which the lamps light in a soft pale pool round the clock and the date; only the lamps outside the text's box are drawn, and nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). The eye is 5.5 m above the ice, 4 m behind the near end on the hall's middle line, with 50 px a radian; a point d metres away and y metres high lies (5.5 - y) x 50 / d rows below the
vanishing point. The children skate 7 to 8 m away (6 to 7 px a metre): a child of 1.3 m with the helmet is 8 to 9 px, drawn 10 rows. The parent sits on the bench 4.4 m away (11 px a metre), drawn 13 rows
a little small so the ice keeps the room. The net, 13 m away at 3.8 px a metre, is 1.2 m by 1.8 m: 5 by 7 px (drawn 5 by 9). The ice is 22 m wide and 42 m long; the ceiling springs from the walls at 3 m and
rises to 10.5 m, a truss every 4.2 m; the lamps hang 8 m up under the truss 9.4 m away; the windows are 3.8 to 7.6 m up in the end wall 47 m away (1.05 px a metre): 4 rows.

Ramps and helpers are the series' own, copied from prairie_grain_train.py (saskatchewan-g); this design adds sk_rink_ice (fresh ice, slate shade to pearl), sk_rink_vault (the whitewashed vault and the walls behind the boards), sk_rink_wood (the lower walls, gallery and bench) and
sk_rink_dawn (dawn through the end windows). The hall is laid out in metres and seen through one small camera (`Camera`, `cast`, `hall`): each pixel takes the material most of its 16 rays meet."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'small-town-rink'
FRAMES, SPEED = 48, 200
META = {"title": "Morning Practice", "category": "creative",
        "description": "Dawn in a small-town indoor rink in Saskatchewan: three children in helmets chase one puck across fresh ice under the whitewashed arched roof, "
                       "while a parent on the bench pours a cup from a thermos. #saskatchewan #rink #pixelart"}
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



# ---- this design's own ramps
pk.register_ramps({
    # fresh ice: slate shade (0-1), cool grey (2-3), pearl grey (4-5), pearl with a faint cool blue (6-7), pearl peach where dawn and lamps shine on it (8-9), pale (10)
    'sk_rink_ice': pk.make_ramp(['#3A3E6C', '#6E7898', '#A4ACC2', '#D0D6E2', '#F0E8E4', '#FFF8F0']),
    # the old wood of the lower walls, the gallery and its bench: ink plum (0-1), umber (2-3), brown (4-5), honey (6-7), pale honey (8-9), sunlit (10)
    'sk_rink_wood': pk.make_ramp(['#1C1232', '#3A2236', '#6A3C3A', '#A6683E', '#D8A060', '#FCDCA4']),
    # dawn through the end windows: violet (0-1), rose (2-3), coral (4-5), apricot (6-7), gold (8-9), pale gold (10)
    'sk_rink_dawn': pk.make_ramp(['#4C3A7C', '#A65A8C', '#EE8478', '#FFB476', '#FFDA96', '#FFF6D4']),
    # the whitewashed vault and the walls behind the boards: slate ink (0-1), blue grey (2-3), dove grey (4-5), pale grey (6-7), whitewash (8-9), lamplit cream (10)
    'sk_rink_vault': pk.make_ramp(['#262A50', '#46507E', '#727EA6', '#A6AEC8', '#DADCE6', '#FFF8EC']),
})
SAFE.update({'sk_rink_ice': 3.3, 'sk_rink_wood': 7.3, 'sk_rink_dawn': 3.6, 'sk_rink_vault': 5.1})
SAFE_LIGHT.update({'sk_rink_ice': 1.0, 'sk_rink_wood': 4.9, 'sk_rink_dawn': 1.1, 'sk_rink_vault': 2.5})


# ---- the hall, laid out in metres: x across the ice (0 its middle, left negative), y up from the ice, z along it from our end

ICE = 11.0              # half the ice's width: 22 m, an old small-town sheet
END = 42.0              # the far end boards
BACK = 43.4             # the far end wall, under the last truss
WALL = 12.2             # the side walls, with a narrow walkway between them and the boards
SPRING, CROWN = 3.0, 10.5   # the roof's arch springs from the walls at 3 m and rises to 10.5 m over the middle
RADIUS = (WALL ** 2 + (CROWN - SPRING) ** 2) / (2 * (CROWN - SPRING))
CY = CROWN - RADIUS     # the arch's centre, below the ice: a segmental arch
BOARD, RAIL = 1.07, 0.95     # the boards' top, and the foot of the dark top rail
TRUSSES = tuple(5.2 + 4.2 * k for k in range(10))    # evenly spaced arched trusses, the last against the end wall
DEEP, THICK = 0.7, 0.3    # a truss: its depth under the roof, its thickness along the hall
GALLERY = (0.8, 1.5)               # the gallery over our end of the ice: its front edge (z) and its floor's height
BENCH = (-4.6, -0.6, 0.0, 0.55, GALLERY[1] + 0.46)    # the bench along its front: from x, to x, from z, to z, the seat's height
PANES = (-5.4, -1.8, 1.8, 5.4)    # the high windows in the end wall: a row of plain panes 2.4 m wide, 3.8 m to 7.6 m up
PANE_W, PANE_Y = 2.4, (3.8, 7.6)

ICE_, WALK, BOARDS, RAILS, SEAT, GALLERY_, WALLS, END_WALL, PANE, ROOF, TRUSS, TRUSS_UNDER = range(12)


class Camera:
    """A pinhole camera at (x, h, z) looking straight down the hall: f pixels a radian, the vanishing point at (vx, hor)."""

    def __init__(self, f, x, h, z, vx, hor):
        self.f, self.x, self.h, self.z, self.vx, self.hor = f, x, h, z, vx, hor

    def at(self, X, Y, Z):
        d = Z - self.z
        return self.vx + (X - self.x) * self.f / d, self.hor - (Y - self.h) * self.f / d

    def scale(self, Z):
        return self.f / (Z - self.z)


def _roof_t(ox, oy, dx, dy, r):
    """How far along each ray it meets the arch of radius r from inside."""
    a = dx * dx + dy * dy
    b = 2 * (ox * dx + (oy - CY) * dy)
    c = ox * ox + (oy - CY) ** 2 - r * r
    return (-b + np.sqrt(np.maximum(b * b - 4 * a * c, 0))) / (2 * a)


def cast(cam, ss=4):
    """One ray for each of ss x ss points in every pixel: what each meets first (a material number) and where (x, y, z in metres)."""
    j, i = np.mgrid[0:N * ss, 0:N * ss].astype(float)
    dx, dy = ((i + 0.5) / ss - cam.vx) / cam.f, -((j + 0.5) / ss - cam.hor) / cam.f
    ox, oy, oz = cam.x, cam.h, cam.z
    best = np.full(dx.shape, np.inf)
    mat = np.full(dx.shape, -1)

    def take(t, ok, m):
        nonlocal best
        ok = ok & (t > 0.05) & (t < best)
        best = np.where(ok, t, best)
        mat[ok] = m if np.ndim(m) == 0 else m[ok]

    with np.errstate(divide='ignore', invalid='ignore'):
        t = -oy / dy                                                         # the ice and the walkway
        X, Z = ox + t * dx, oz + t
        take(t, (dy < 0) & (np.abs(X) <= WALL) & (Z >= -1) & (Z <= BACK), np.where((np.abs(X) < ICE) & (Z >= 0) & (Z < END), ICE_, WALK))
        t = (GALLERY[1] - oy) / dy                                           # the gallery's floor at our end, below and in front of us
        X, Z = ox + t * dx, oz + t
        take(t, (dy < 0) & (np.abs(X) <= WALL) & (Z <= GALLERY[0]), GALLERY_)
        for side in (-1, 1):                                                 # the side boards' faces toward the ice, rail on top
            t = (side * ICE - ox) / dx
            Y, Z = oy + t * dy, oz + t
            take(t, (np.sign(dx) == side) & (Y >= 0) & (Y <= BOARD) & (Z >= 0) & (Z <= END), np.where(Y >= RAIL, RAILS, BOARDS))
            t = (side * WALL - ox) / dx                                      # the side walls under the arch
            Y, Z = oy + t * dy, oz + t
            take(t, (np.sign(dx) == side) & (Y >= 0) & (Y <= SPRING) & (Z >= -1) & (Z <= BACK), WALLS)
        t = END - oz                                                         # the far boards
        X, Y = ox + t * dx, oy + t * dy
        take(t, (np.abs(X) <= ICE) & (Y >= 0) & (Y <= BOARD), np.where(Y >= RAIL, RAILS, BOARDS))
        t = BACK - oz                                                        # the end wall and its windows
        X, Y = ox + t * dx, oy + t * dy
        pane = (Y >= PANE_Y[0]) & (Y <= PANE_Y[1]) & np.any([np.abs(X - c) <= PANE_W / 2 for c in PANES], axis=0)
        take(t, (np.abs(X) <= WALL) & (Y >= 0) & (np.hypot(X, Y - CY) <= RADIUS), np.where(pane, PANE, END_WALL))
        x0, x1, z0, z1, seat = BENCH                                         # the bench in the gallery
        t = (seat - oy) / dy
        X, Z = ox + t * dx, oz + t
        take(t, (dy < 0) & (X >= x0) & (X <= x1) & (Z >= z0) & (Z <= z1), SEAT)
        t = _roof_t(ox, oy, dx, dy, RADIUS)                                  # the roof
        Y = oy + t * dy
        take(t, Y >= SPRING, ROOF)
        t = _roof_t(ox, oy, dx, dy, RADIUS - DEEP)                           # the trusses: their undersides, then the faces toward us
        Y, Z = oy + t * dy, oz + t
        under = np.any([np.abs(Z - z) <= THICK / 2 for z in TRUSSES], axis=0)
        take(t, under & (Y >= SPRING), TRUSS_UNDER)
        for z in TRUSSES:
            t = z - THICK / 2 - oz
            X, Y = ox + t * dx, oy + t * dy
            r = np.hypot(X, Y - CY)
            take(t, (r >= RADIUS - DEEP) & (r <= RADIUS) & (Y >= SPRING - 0.2), TRUSS)
    t = np.where(np.isfinite(best), best, 0)
    return mat, ox + t * dx, oy + t * dy, oz + t


def hall(T, cam, ice=0.0, ss=4):
    """The still hall, each pixel the material most of its rays meet, toned by where they meet it (ice: steps added to the ice): a whitewashed arched ceiling on paler
    trusses, both pale at the crown and deeper blue grey toward the walls; blue-grey walls, white boards, pearl ice, the dark gallery floor at our end."""
    mat, X, Y, Z = cast(cam, ss)
    tone = np.zeros(mat.shape)
    ramp = np.empty(mat.shape, object)
    toward_end = np.clip(Z / BACK, 0, 1)
    high = np.clip((Y - SPRING) / (CROWN - SPRING), 0, 1)                    # how far up the arch: the crown is lit by the lamps
    rules = {
        ICE_: ('sk_rink_ice', 3.4 + ice + 2.2 * ease((Z - 2) / 20)),
        WALK: ('sk_rink_vault', 1.4 + 0 * X),
        BOARDS: ('sk_white', 7.2 - 0.6 * toward_end),
        RAILS: ('sk_steel', 1.4 + 0 * X),
        SEAT: ('sk_rink_wood', 4.4 + 0 * X),
        GALLERY_: ('sk_rink_wood', np.where(Z > GALLERY[0] - 0.25, 3.6, 1.8)),
        WALLS: ('sk_rink_vault', 1.2 + 0.6 * toward_end),
        END_WALL: ('sk_rink_vault', 5.2 + 0 * X),
        PANE: ('sk_rink_dawn', 9.4 - 3.4 * (Y - PANE_Y[0]) / (PANE_Y[1] - PANE_Y[0])),
        ROOF: ('sk_rink_vault', 0.6 + 6.6 * high ** 7 - 0.6 * toward_end * (1 - high)),
        TRUSS: ('sk_rink_vault', 2.4 + 6.2 * high ** 7),
        TRUSS_UNDER: ('sk_rink_vault', 1.8 + 5.8 * high ** 7),
    }
    for m, (name, s) in rules.items():
        on = mat == m
        tone[on] = np.broadcast_to(s, mat.shape)[on]
        ramp[on] = name
    # the ceiling and its trusses are one whitewashed surface, so a far truss thinner than a pixel shows as a softer line, never as dashes
    mat = np.where((mat == TRUSS) | (mat == TRUSS_UNDER), ROOF, mat)
    # each pixel: the material most of its rays meet, and their mean tone
    k = mat.reshape(N, ss, N, ss).transpose(0, 2, 1, 3).reshape(N, N, ss * ss)
    tn = tone.reshape(N, ss, N, ss).transpose(0, 2, 1, 3).reshape(N, N, ss * ss)
    counts = np.stack([(k == m).sum(-1) for m in range(12)])
    top = counts.argmax(0)
    mean = np.stack([np.where(k == m, tn, 0).sum(-1) for m in range(12)]) / np.maximum(counts, 1)
    for m, (name, _) in rules.items():
        on = top == m
        T.put(on, name, np.take_along_axis(mean, top[None], 0)[0])
    zmin = Z.reshape(N, ss, N, ss).transpose(0, 2, 1, 3).reshape(N, N, ss * ss).min(-1)

    def depth_at(x, y):
        return zmin[y, x]
    for x0, z0, x1, z1 in ((-ICE, 0.0, -ICE, END), (-ICE, END, ICE, END), (ICE, END, ICE, 0.0)):           # the dark top rail, one unbroken line along the boards
        for q in np.linspace(0, 1, 400):
            X_, Z_ = x0 + (x1 - x0) * q, z0 + (z1 - z0) * q
            if Z_ - cam.z < 0.5:
                continue
            x, y = cam.at(X_, BOARD, Z_)
            xi, yi = int(np.floor(x + 0.5)), int(np.floor(y + 0.5))
            if 0 <= xi < N and 0 <= yi < N and top[yi, xi] in (BOARDS, RAILS, ICE_, WALK) and depth_at(xi, yi) > Z_ - 0.6:
                T.dot(xi, yi, 'sk_steel', 1.4)
    depth = Z.reshape(N, ss, N, ss).transpose(0, 2, 1, 3).reshape(N, N, ss * ss).min(-1)
    return top, depth


# ---- the lamps, the ice's sheen, the net

LAMP_Y = 8.0                          # the lamps hang 8 m over the ice, in one level row across the hall under the second truss
LAMP_ROWS = (TRUSSES[1],)
LAMP_XS = ((-9.0, -4.5, 0.0, 4.5, 9.0),)     # each row's lamps
LAMP_NEAR = ['.ll.', 'llll', '.bb.']  # a bell shade over its bulb; the short cord meets the shade off its middle, so no small plus
LAMP_FAR = ['ll', 'bb']
LAMP_INK = dict(l=('sk_lamp', 5.8), b=('sk_lamp', 9.8))


def lamps(T, cam, depth, keep=None):
    """Each row of lamps: a warm enamel bell shade over a cream bulb, on a short pale cord up to its truss, with a soft gold glow on the white
    ceiling round it; hidden where something nearer stands in front. keep: where a lamp may go (a mask)."""
    for z, xs in zip(LAMP_ROWS, LAMP_XS):
        s = cam.scale(z)
        top = CY + np.sqrt((RADIUS - DEEP) ** 2 - np.array(xs) ** 2)
        rows = LAMP_NEAR if s > 2.2 else LAMP_FAR
        w = len(rows[0])
        for X, ty in zip(xs, top):
            x, y = cam.at(X, LAMP_Y, z)
            x0, y0 = int(np.floor(x - w / 2 + 0.5)), int(round(y))
            if not (0 <= x0 and x0 + w <= N and 3 <= y0 < N) or depth[y0, x0 + w // 2] < z or (keep is not None and not keep[y0, x0 + w // 2]):
                continue
            cx, cy = x0 + (w - 1) / 2, y0 + 1
            d = np.hypot(XX - cx, (YY - cy) / 0.85)
            glow = (T.name == T.index('sk_rink_vault')) & (depth > z) & (d < 0.8 * w + 0.6)
            T.put(glow, 'sk_lamp', whole(8.4 - 0.8 * d / w, 2))
            _, cy_ = cam.at(X, ty, z)
            for yy in range(max(int(round(cy_)), y0 - 3), y0 - len(rows) + 2):          # a short cord, no darker than the wood
                T.dot(x0 + (1 if w > 2 else 0), yy, 'sk_timber', 6.4)
            T.sprite(rows, x0, y0 + 1, LAMP_INK)


def sheen(cam, mat):
    """The fresh ice: one ramp from a pearl grey at our feet to a pale pearl near the far end, where the dawn windows and the lamps
    lie mirrored in it as soft upright streaks (glossy, never sharp), in steps added to the ice's own ramp."""
    lift = np.zeros((N, N))
    for z, xs in zip(LAMP_ROWS, LAMP_XS):
        s = cam.scale(z)
        for X in xs:
            x, y = cam.at(X, -LAMP_Y, z)
            lift += 1.1 * np.exp(-((XX - x) / (0.5 + 0.35 * s)) ** 2 - ((YY - y) / (1.4 + 1.6 * s)) ** 2)
    for c in PANES:
        x, y = cam.at(c, -sum(PANE_Y) / 2, BACK)
        lift += 1.8 * np.exp(-((XX - x) / 1.6) ** 2 - ((YY - y) / 3.0) ** 2)
    return np.where(mat == ICE_, lift, 0)


NET_ROWS = ['.rrrrrrr.',
            'Rmwmmwmmr',
            'Rn.....nr',
            'Rn.....nr',
            'Rk.....kr']
NET_INK = dict(r=('sk_red', 6.0), R=('sk_red', 3.6), n=('sk_white', 6.4), m=('sk_white', 7.6), w=('sk_white', 5.6), k=('sk_red', 2.6))


def net(T, cam, X, Z):
    """A plain practice net facing us: a red frame, white mesh suggested by its top and sides in two tones, the ice seen through its mouth. No marks."""
    x, y = cam.at(X, 0, Z)
    T.sprite(NET_ROWS, int(round(x)) - 4, int(round(y)), NET_INK)


# ---- the people: three children in helmets and a parent on the bench, each a hand-drawn sprite

KID = {
    'glideA': ['....hh......', '...hhsg.....', '..kjjjj.....', '.kjjjjq.....', '..kjj..q....', '..pppp..t...', '.pp..p...t..', 'o....o....t.', 'o.....o...t.', 'bl....bl..uu'],
    'glideB': ['....hh......', '...hhsg.....', '..kjjjj.....', '.kjjjjq.....', '..kjj..q....', '..pppp..t...', '..p..pp..t..', '..o....o..t.', '.o.....o..t.', '.bl....bl.uu'],
    'stumble': ['......hh....', '.....hhsg...', '..kjjjjj....', '.kjjjjjq....', '.ppp....q...', 'pp..pp...tt.', 'o.....o....tt', 'bl.....bl....uu'],
    'down': ['....hh......', '...hhsg.....', '..kjjjj.....', '..kjjjq.....', '.pppp..q....', 'op..pp..tt..', 'bl...pb...ttuu'],
    'rise': ['...hh.......', '..hhsg......', '.kjjjj......', '.kjjjq......', '..kjj.q.....', '..ppp..t....', '.pp.pp..t...', '.o...o...t..', 'bl...bl..uu.'],
}
KID_FOOT_COL = 4                      # the sprite's column over the skater's place on the ice
_SHARED = dict(q=('sk_steel', 1.2), p=('sk_steel', 1.8), b=('sk_steel', 0.8), l=('sk_steel', 7.6), t=('sk_rink_wood', 6.4), u=('sk_rink_wood', 4.6))
KID_INK = [dict(_SHARED, h=('sk_white', 7.0), g=('sk_steel', 3.0), s=('sk_skin', 2.6), j=('sk_teal', 5.0), k=('sk_teal', 2.8), o=('sk_teal', 4.0)),
           dict(_SHARED, h=('sk_steel', 2.4), g=('sk_steel', 4.6), s=('sk_skin', 8.4), j=('sk_orange', 5.6), k=('sk_orange', 3.4), o=('sk_orange', 4.4)),
           dict(_SHARED, h=('sk_denim', 3.6), g=('sk_steel', 2.6), s=('sk_skin', 5.4), j=('sk_plum', 6.0), k=('sk_plum', 3.8), o=('sk_plum', 4.6))]

PARENT = {
    'hold': ['....ccc.....', '...cccccC...', '...aassse...', '...aasss....', '....Rrs.....', '..RrrLrr....', '..RrrLrr....', '..RrrLrhhu..', '..RrrLrr.u..',
             '..RrrrDDdd..', '........dd..', '........dd..', '........bbb.'],
    'pour': ['....ccc.....', '...cccccC.nm', '...aassse.mM', '...aasss.hm.', '....Rrs.rr.w', '..RrrLrr....', '..RrrLrr....', '..RrrLrhhu..', '..RrrLrr.u..',
             '..RrrrDDdd..', '........dd..', '........dd..', '........bbb.'],
    'sip': ['....ccc.....', '...cccccC...', '...aassuu...', '...aassh....', '....Rrsrr...', '..RrrLrrr...', '..RrrLrr....', '..RrrLrr....', '..RrrLrr....',
            '..RrrrDDdd..', '........dd..', '........dd..', '........bbb.'],
}
PARENT_INK = dict(c=('sk_denim', 3.6), C=('sk_denim', 2.0), a=('sk_fur', 2.2), s=('sk_skin', 4.6), e=('sk_skin', 3.0), r=('sk_red', 5.0), R=('sk_red', 3.0), L=('sk_red', 6.6),
                  h=('sk_skin', 4.2), u=('sk_white', 7.6), d=('sk_denim', 3.0), D=('sk_denim', 1.8), b=('sk_fur', 1.6), m=('sk_steel', 6.8), M=('sk_steel', 4.4), n=('sk_red', 6.0),
                  w=('sk_fur', 5.0))


def bump(p, a, b):
    """0 outside poses a..b, rising and falling smoothly to 1 in the middle."""
    return float(np.sin(np.pi * np.clip((p - a) / (b - a), 0, 1)) ** 2)


PHASE0 = 5.72                         # where the leader is at pose 0, on the near run heading right
LAG = (0.0, 1.5, 3.0)                # how far each child is behind the leader, in radians round the loop
STUMBLE = (11, 18)                    # the third child stumbles, goes down on the knees and gets up in these poses, then catches up


def phase(k, p):
    lag = LAG[k]
    if k == 2:
        lag += 0.9 * ease((p - STUMBLE[0]) / 6) - 0.9 * ease((p - STUMBLE[1]) / 12)
    return PHASE0 - lag + 2 * np.pi * p / BEATS


def kid_pose(k, p):
    if k == 2 and STUMBLE[0] <= p < STUMBLE[1]:
        return ('stumble', 'stumble', 'down', 'down', 'down', 'rise', 'rise')[p - STUMBLE[0]]
    return 'glideA' if (p // 2 + k) % 2 == 0 else 'glideB'


def on_oval(ph, oval):
    x0, z0, ax, az = oval
    return x0 + ax * np.cos(ph), z0 + az * np.sin(ph)


def puck(cam, p, oval):
    """Where the puck lies on the panel: just ahead of the leader's stick blade; shot on round the loop for a while, and later sliding back
    between the leader and the second child before the leader takes it again, so the loop joins."""
    def foot(k):
        X, Z = on_oval(phase(k, p), oval)
        return np.array(cam.at(X, 0, Z)), -np.sin(phase(k, p)) < 0
    (a, left), (b, _) = foot(0), foot(1)
    carried = a + np.array([-8.0 if left else 8.0, 0.0])
    X, Z = on_oval(phase(0, p) + 1.3, oval)
    shot = np.array(cam.at(X, 0, Z))
    between = (a + b) / 2 + np.array([0.0, 1.0])
    w1, w2 = bump(p, 4, 14), bump(p, 19, 29)
    return carried * (1 - w1 - w2) + shot * w1 + between * w2


def skaters(T, cam, p, oval):
    """The children and the puck, far ones first; each child faces the way the loop carries it."""
    who = []
    for k in range(3):
        ph = phase(k, p)
        X, Z = on_oval(ph, oval)
        who.append((Z, k, X, -np.sin(ph) < 0))
    x, y = puck(cam, p, oval)
    T.dot(int(round(x)), int(round(y)), 'sk_steel', 0.2)
    T.dot(int(round(x)) + 1, int(round(y)), 'sk_steel', 0.2)
    for Z, k, X, left in sorted(who, reverse=True):
        x, y = cam.at(X, 0, Z)
        rows = KID[kid_pose(k, p)]
        w = max(len(r) for r in rows)
        x0 = int(round(x)) - (w - 1 - KID_FOOT_COL if left else KID_FOOT_COL)
        T.sprite(rows, x0, int(round(y)), KID_INK[k], flip=left)


def parent_pose(p):
    if 7 <= p < 11:
        return 'pour'
    if 17 <= p < 21:
        return 'sip'
    return 'hold'


STEAM = ((12, 0), (15, 1), (23, 0), (26, 1), (29, 0), (2, 1), (5, 0))     # wisps: the pose each leaves the cup, and its drift


THERMOS = ['nN', 'mM', 'mM', 'mM', 'mM']     # standing on the bench: a red cup for a lid on a bright steel flask, shaded on one side
THERMOS_INK = dict(n=('sk_red', 5.4), N=('sk_red', 3.4), m=('sk_steel', 8.6), M=('sk_steel', 6.2))


def steam(T, x, y, p):
    """Steam from the cup: single pale wisps that leave the cup after the pour, rise a row every two poses and drift aside as they thin."""
    for born, drift in STEAM:
        age = (p - born) % BEATS
        if age >= 9:
            continue
        T.dot(x + drift * (age // 4), y - 1 - age // 2, 'sk_white', 8.6 - 0.3 * age)


def parent(T, cam, p, at):
    """The parent on the gallery's bench at the near left, facing the children: holding the cup, pouring once, sipping once."""
    X, Z = at
    x, y = cam.at(X, GALLERY[1], Z)
    x0, foot = int(round(x)) - 5, int(round(y))
    pose = parent_pose(p)
    T.sprite(PARENT[pose], x0, foot, PARENT_INK)
    if pose == 'hold':
        steam(T, x0 + 9, foot - 6, p)
    x, y = cam.at(X + 1.0, BENCH[4], Z)                     # the thermos stands on the bench beside them until it is poured
    if pose != 'pour':
        T.sprite(THERMOS, int(round(x)) + 1, int(round(y)), THERMOS_INK)


# ---- the picture

PLAN = {
    True: dict(cam=Camera(50, 0.0, 5.5, -4.0, 32, 18), net=(3.2, 9.0), parent=(-2.3, 0.4), lamps=None, ice=0.0,
               oval=(1.0, 3.6, 2.0, 0.55)),     # the children's loop on the ice: centre x, z, half length, half depth (m)
}
PLAN[False] = dict(PLAN[True], cam=Camera(50, 0.0, 5.5, -4.0, 32, 19), ice=-0.6, lamps=~((XX >= 17) & (XX <= 45) & (YY <= 25)))


def scene(art, p=0):
    P = PLAN[art]
    cam = P['cam']
    T = Tones()
    mat, depth = hall(T, cam, P['ice'])
    if not art:                       # behind the clock and date the lamps light a soft pale pool on the whitewash, so the dark pair keeps 4.5:1
        vault = T.name == T.index('sk_rink_vault')
        r = ((np.abs(XX - 31) / 14.0) ** 6 + (np.abs(YY - 14) / 10.2) ** 6) ** (1 / 6)    # a soft-cornered pool over x 18-44, rows 5-23
        pool = 1 - ease((r - 1.0) / 0.5)
        T.step = np.where(vault, T.step + whole(np.maximum(SAFE['sk_rink_vault'] + 0.5 - T.step, 0) * pool, 2), T.step)
    T.step = np.where(mat == ICE_, T.step + whole(sheen(cam, mat), 2), T.step)
    net(T, cam, *P['net'])
    lamps(T, cam, depth, keep=P['lamps'])
    uncross(T)                        # the hall stands still, so this is safe here
    skaters(T, cam, p, P['oval'])
    parent(T, cam, p, P['parent'])
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'practice')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    assert set(SAFE) == set(SAFE_LIGHT) == {n for n in pk.paint_kit.RAMPS if n.startswith('sk_')}
    im = film(False)[0]
    under = [(y, hexc(im[y, 18:45][np.argmin(im[y, 18:45] @ np.array([0.2126, 0.7152, 0.0722]))])) for y in range(4, 24)]     # the darkest pixel behind the text on each row
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'rink ceiling': under})
    pk.finish(problems, code)
