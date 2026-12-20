"""harvest-moon-combines: Night Harvest, the first day of the Saskatchewan series on a 64x64 LED panel.

Three combines work a wheat field by lamplight under a huge full moon rising out of the shelterbelts. They are seen side on, working
to the right: a tall body with the grain tank on top, the cab high at the front with a bar of work lamps on its roof, a large drive
wheel under the cab and a small steering wheel behind, the feeder sloping down to a wide header on the ground, the reel's ring over
it. The nearest is the subject; its unloading auger swings out from the tank at about 30 degrees and pours into a grain truck (a cab
and an open box) driving alongside on its far side. The other two work further off, one on each side. The machines and the truck are
invented shapes: no maker's lines, names, badges, liveries or grilles.

One camera sets every size: its eye 7 m above the field, the horizon at row 36 (art) or 40 (face), so a thing standing on row y is
64 * 7 / (y + 0.5 - horizon) metres away. Each drawing is that size there (art rows; the face's are 4 lower):

    machine     stands on   distance   px per m   drawing    in metres
    lead        58          19.9 m     3.21       32 x 22    10.0 x 6.8 (header to back, ground to lamp bar)
    truck       52          27.2 m     2.36       22 x 8      9.3 x 3.4
    second      46          42.7 m     1.50       15 x 10    10.0 x 6.7
    third       43          59.7 m     1.07       11 x 6     10.3 x 5.6

The lamps are soft cones in that same world: each throws light ahead and down over the header onto the wheat, lifting it toward gold,
and into the air, where it glows; the lead's beam carries specks of gold dust that drift and fade in and out. The reels turn a full
turn a loop, chaff drifts out behind each combine and settles, and the field slides under the machines by 6 m a loop on a pattern
that repeats every 6 m, so the loop closes. The story: grain pours from the auger into the truck at frame 0, stops at pose 12 (its
tail falling away over three poses) and starts again at pose 22.

The text sits on the night sky with the light pair (TEXT_LIGHT), so every pixel behind it is sk_night 5.7 or lower and the moon on
the face stays left of the text box.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'harvest-moon-combines'
FRAMES, SPEED = 48, 200
META = {"title": "Night Harvest", "category": "nature",
        "description": "Three combines work a Saskatchewan wheat field by headlamp under a huge rising full moon, gold dust in their beams, as a grain truck runs alongside. "
                       "#saskatchewan #harvest #pixelart"}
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


def sky(T, stops, glow=None, ramp='sk_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or the moon."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# This design's own ramps, for a harvest night.
pk.register_ramps({
    # the rising full moon: dusky rose (0-1), rose (2-3), apricot (4-5), gold (6-7), pale gold (8-9), cream (10)
    'sk_harvest_moon': pk.make_ramp(['#4A3A7A', '#9A6A8E', '#E0A088', '#FFC27A', '#FFE2A6', '#FFF6E0']),
    # wheat at night, lit by headlamps where it is lifted: ink blue (0-1), violet (2-3), plum rose (4), copper (5), amber (6-7), gold (8-9), cream straw (10)
    'sk_harvest_wheat': pk.make_ramp(['#0C1238', '#2A2456', '#5A3462', '#9A4E4E', '#D88A3E', '#F6C25A', '#FFE6A2', '#FFF6D6'], 11),
})
SAFE.update({'sk_harvest_moon': None, 'sk_harvest_wheat': None})
SAFE_LIGHT.update({'sk_harvest_moon': None, 'sk_harvest_wheat': None})
FINE = FINE + ('sk_harvest_wheat',)


# ---- one camera in metres for the whole field, so that combines, truck and wheat share one scale

class Camera:
    """A camera `eye` metres above level ground looking along +z: x right, y up. A point (x, y, z) lies at column cx + f x / z and row horizon + f (eye - y) / z, so a point on the ground d metres away
    lies f x eye / d rows below the horizon, and a thing there has (row - horizon) / eye px a metre."""

    def __init__(self, horizon, eye, f=64.0, cx=32.0):
        self.h, self.e, self.f, self.cx = horizon, eye, f, cx

    def at(self, col, row):
        """The ground point (x, z) under a panel place (row below the horizon)."""
        z = self.f * self.e / (row - self.h)
        return (col - self.cx) * z / self.f, z

    def ray(self, u, v):
        """The ray through a panel place (arrays u, v as continuous columns and rows): its direction with z = 1."""
        return (u - self.cx) / self.f, -(v - self.h) / self.f


# ---- light

def shine(X, lights, reach=11.0):
    """How strongly the lamps light points X (..., 3): a soft cone round each lamp's aim, falling with distance; no hard edge anywhere."""
    out = np.zeros(X.shape[:-1])
    for p, aim, half, k in lights:
        v = X - p
        d = np.linalg.norm(v, axis=-1) + 1e-6
        c = (v @ aim) / d
        cone = ease((c - np.cos(np.radians(half * 1.5))) / (np.cos(np.radians(half * 0.35)) - np.cos(np.radians(half * 1.5))))
        out += k * cone / (1 + (d / reach) ** 2)
    return out


def air(cam, lights, depth, step=0.5, far=70.0, seed=21):
    """The light the lamps throw into the dusty air along each pixel's sight line, up to what it meets: a soft wedge in front of each bank of lamps, thicker low down and in drifting clouds of dust."""
    v, u = np.mgrid[0:N, 0:N] + 0.5
    dx, dy = cam.ray(u, v)
    ground = np.where(dy < 0, cam.e / np.maximum(-dy, 1e-9), np.inf)
    stop = np.minimum(np.minimum(depth, ground), far)
    total = np.zeros((N, N))
    for t in np.arange(1.0, far, step):
        X = np.stack([dx * t, cam.e + dy * t, np.full_like(dx, t)], -1)
        dust = (0.45 + 0.55 * vn(X[..., 0] * 1.2, X[..., 2] * 1.2 + 3 * X[..., 1], 3.0, seed)) * np.exp(-np.clip(X[..., 1], 0, None) / 2.6)
        total += np.where(t < stop, shine(X, lights, reach=9.0) * dust, 0.0) * step
    return total


# ---- sky, moon and land

SEAS = ((-0.36, -0.30, 0.34, 0.21, 0.45), (0.22, 0.16, 0.22, 0.17, -0.3))


def moon_disc(T, x, y, r, horizon, ramp='sk_harvest_moon', halo=2.6):
    """The rising full moon at (x, y), radius r, cut off by the horizon: a gold disc, paler toward its upper left and warmer and darker along its lower limb (low in the air), with two broad soft seas, a large
    one up on the left and a smaller one in the middle, lower down (SEAS: centre, half width, half height as fractions of r, and a turn): never a pair side by side, a hook
    or a ring, so that it has no face or letter; a halo lifts the night sky round it."""
    d = np.hypot(XX + 0.5 - x, YY + 0.5 - y)
    sky_ = (T.name == T.index('sk_night'))
    T.step = np.where(sky_, np.clip(T.step + whole(halo * np.exp(-((d - r) / (1.1 * r)) ** 2) * (d >= r), 4), 0, 6.4), T.step)
    s = 7.8 - 1.0 * np.clip((YY + 0.5 - (y + 0.2 * r)) / r, 0, 1) - 0.8 * (d > r - 1.2) + 0.4 * (np.hypot(XX + 0.5 - x + 0.3 * r, YY + 0.5 - y + 0.3 * r) < 0.45 * r)
    rough = 0.25 * (vn(XX * 1.0, YY * 1.0, 1.6, 7) - 0.5)
    for cx, cy, a, b, turn in SEAS:
        c, si = np.cos(turn), np.sin(turn)
        u, v = XX + 0.5 - (x + cx * r), YY + 0.5 - (y + cy * r)
        uu, vv = u * c + v * si, -u * si + v * c
        e = (uu / (a * r)) ** 2 + (vv / (b * r)) ** 2 + rough
        s = np.where(e < 1.0, np.minimum(s, 7.8) - 1.5, np.where(e < 1.5, np.minimum(s, 7.8) - 0.75, s))
    T.put((d < r) & (YY < horizon), ramp, whole(s, 2))


def night_sky(T, stops, horizon):
    sky(T, stops, ramp='sk_night')
    T.put(YY >= horizon, 'sk_night', 1.0)


def belts(T, horizon, bumps, seed=4):
    """Far shelterbelts along the horizon as low dark bumps (column from, column to, height in rows), over the moon's foot."""
    for a, b, h in bumps:
        top = horizon - h * np.sin(np.clip((XX - a) / (b - a), 0, 1) * np.pi) ** 0.5 - 0.9 * (vn(XX, 0 * XX, 1.4, seed) - 0.5)
        T.put((XX >= a) & (XX <= b) & (YY >= np.round(top)) & (YY < horizon), 'sk_night', 0.9)


def wheat(T, cam, on, lift, cut, travel, moon_x, seed=6):
    """The field in world metres, so that it shares the machines' scale: standing wheat as ragged clumps of heads, stubble behind the combines as faint rows; dark blue-violet under the moon, lifted toward gold
    where the lamps fall, and with a faint sheen of moonlight on the far wheat under the moon. travel: metres the field has moved under the machines (it slides along the heading); every pattern repeats in WAVE metres along it, so the loop closes."""
    on = on & (YY > cam.h)
    x, z = cam.at(XX + 0.5, np.maximum(YY + 0.5, cam.h + 0.3))
    a = x * HEAD[0] + z * HEAD[2] + travel                        # metres along the heading
    b = -x * HEAD[2] + z * HEAD[0]                                # metres across it
    per = (YY + 0.5 - cam.h) / cam.e                               # px a metre here
    keep = np.clip((per - 0.9) / 2.0, 0, 1)                        # patterns finer than about a pixel blend away
    ph = 2 * np.pi * a / WAVE
    clumps = (np.sin(5 * ph + 6.3 * vn(b * 1.7, 0 * b, 1.0, seed)) + 0.7 * np.sin(8 * ph + 6.3 * vn(b * 2.3, 0 * b + 4, 1.0, seed + 1))) / 1.7
    heads = np.where(cut, 0.25 * np.cos(2 * np.pi * b / 1.6) - 0.3, 0.65 * clumps + 0.25)
    far = np.clip(1 - (YY + 0.5 - cam.h) / 12, 0, 1)
    sheen = 1.6 * far * np.exp(-((XX + 0.5 - moon_x) / 16.0) ** 2) + 0.5 * np.clip(1 - (YY + 0.5 - cam.h) / 20, 0, 1)
    s = 2.0 - 0.6 * far + sheen + keep * heads + lift
    T.put(on, 'sk_harvest_wheat', whole(np.clip(s, 0.4, 9.6), 2))




# ---- the machines, drawn by hand at the size the camera gives them (invented shapes: no maker's lines, names, badges, liveries or grilles)

# Seen side on, working toward the right: a tall body, the grain tank on top behind the cab, the cab high at the front with its lamp bar,
# the feeder sloping down to the header on the ground and the reel's ring over it, a large drive wheel under the cab and a small
# steering wheel behind. Letters: k dark joints, m side, n side in shade, p top, q moonlit rim, o front and feeder, z tyre, y tyre,
# Y its moonlit rim, x hub, R the reel, g lit cab glass, h the glass at its edge, l the bar of work lamps, r the header's trough, s its
# top edge, w the cutter bar in the lamplit wheat, j the crop divider, t and v the unloading auger lit and in shade. The truck: A B C
# its red cab lit, at the side and in shade, D E F its oxide box, G H the wheat heaped in it, I its near headlamp.
INK = dict(k=('sk_timber', 0.6), m=('sk_timber', 3.4), n=('sk_timber', 2.4), p=('sk_timber', 5.4), q=('sk_timber', 7.0), o=('sk_timber', 1.6),
           z=('sk_steel', 0.4), y=('sk_steel', 2.2), Y=('sk_steel', 4.4), x=('sk_steel', 5.0), R=('sk_steel', 5.6), g=('sk_lamp', 5.0), h=('sk_lamp', 3.6), l=('sk_lamp', 9.8),
           r=('sk_steel', 1.0), s=('sk_steel', 3.0), w=('sk_harvest_wheat', 7.4), j=('sk_steel', 1.8), t=('sk_timber', 6.2), v=('sk_timber', 3.2),
           A=('sk_red', 5.8), B=('sk_red', 3.8), C=('sk_red', 2.6), D=('sk_boxcar', 5.6), E=('sk_boxcar', 3.8), F=('sk_boxcar', 2.4), G=('sk_harvest_wheat', 6.4), H=('sk_harvest_wheat', 4.6),
           I=('sk_lamp', 8.6))
LEAD = [
    '.................pllllllp.......',
    '...kqqqqqqqqqqqqqkkkkkkkk.......',
    '...kpppppppppppppkhgggggk.......',
    '...kmmmmmmmmmmmmmkhgggggk.......',
    '...kmmmmmmmmmmmmmkhgggggk.......',
    '...kqqqqqqqqqqqqqkhgggggk.......',
    '..kmmmmmmnmmmmmmmkhgggggk.......',
    '.kmmmmmmmnmmmmmmmkhhhhhhk.......',
    '.ommmmmmmnmmmmmmmkkkkkkkk.......',
    '.ommmmmmmnmmmmmmmkkkkkkkk.RRR...',
    '.okkkkkkkkkkkkkkkmmoooo..RR.RR..',
    '.onnnnnnnnnnnnYYnnnoooo.R.....R.',
    '.onnnnnnnnnnYYyyYYnnooooR.....R.',
    '.knnnnnnnnnYyyyyyyznooooR.....R.',
    '.knnnnnnnnYyyyyyyyyz.oooR.....R.',
    '.knnnnYnnnYyyyyyyyyz.ooooRR.RR..',
    '.kkkYYyYzkYyyyxxyyyz..ooooRRR..j',
    '...YYyyyzzYyyyyyyyyz..ossssssssj',
    '...YyyxyyzYyyyyyyyyz...rrrrrrrrj',
    '...YYyyyzz.zyyyyyyz....rrrrrrrrj',
    '....zyyyz...zzyyzz.....wwwwwwwww',
    '.....zzz.....zzzz...............',
]
MID = [
    '.......kllk....',
    '..qqqqqkggk....',
    '.kmmmmmkggk....',
    'kqqqqqqkkkk.RR.',
    'kmmmmmmmmmoR..R',
    'kmmmmzzzzmoR..R',
    'knnnzYyyYzn.RR.',
    '.zzzYyxyYzoorrj',
    '.YxzzYyyYz.rrrj',
    '..z..zzzz..wwww',
]
FAR = [
    '.....kllk..',
    '.qqqqkggk..',
    'kmmmmkkkRR.',
    'kmmmmmmmR.R',
    'knnzYyznoRR',
    '.zYzzYxzwww',
]
TRUCK = [
    '..GGGHGGGGHGG.........',
    '.qDDDDDDDDDDDq..qAAA..',
    '.DEEEEEEEEEEED.kAhhgA.',
    '.DEEEEEEEEEEED.kAhhgAA',
    '.EEEEEEEEEEEEEkkBBBBBB',
    '.FFFFFFFFFFFFFkkBBBBBI',
    '.kkzYzkkkkzYzkkkkzYzkk',
    '...zzz....zzz....zzz..',
]
REEL = {'lead': (27.5, 13.0, 3.4), 'mid': (13.0, 5.0, 1.9)}      # each reel's middle (column, row in its drawing) and radius
AUGER = ((4.0, 1.0), (-11.0, -8.0), (-13.0, -6.0))                # the lead's unloading auger in its drawing: where it leaves the tank, its elbow, its spout
SHAPES = {'lead': LEAD, 'mid': MID, 'far': FAR, 'truck': TRUCK}
TALL = {'lead': 4.1, 'mid': 4.1, 'far': 4.1, 'truck': 1.3}      # metres above the ground of each machine's lamps


def auger(place):
    """The lead's unloading auger on the panel: (column, row) points every quarter pixel along its tube, from the tank up and back to
    the elbow (about 30 degrees) and on down to the spout, and the spout's pixel, where the grain leaves it."""
    _, x0, foot = place
    top = foot - len(LEAD) + 1
    (ax, ay), (bx, by), (cx, cy) = AUGER
    P = [(x0 + ax, top + ay), (x0 + ax + bx, top + ay + by), (x0 + ax + cx, top + ay + cy)]
    pts = []
    for (u0, v0), (u1, v1) in zip(P, P[1:]):
        n = int(4 * max(abs(u1 - u0), abs(v1 - v0))) + 1
        pts += [(u0 + (u1 - u0) * k / n, v0 + (v1 - v0) * k / n) for k in range(n + 1)]
    return pts, (int(P[2][0]), int(P[2][1]))


def lay_machines(T, cam, places):
    """Lay the machines far to near, the lead's auger with it. places: (shape, first column, the row its tyres stand on). Returns each
    pixel's distance in metres to what covers it (inf where nothing does) and the lamps by machine, {shape: (world place, aim, half-angle
    across, strength)}: one per bar of work lamps, at its middle, and one for the truck's near headlamp."""
    depth = np.full((N, N), np.inf)
    lights = {}
    down = np.array([0.0, -1.0, 0.0])
    way = np.array([np.cos(np.radians(AIM)), 0.0, np.sin(np.radians(AIM))])
    for place in sorted(places, key=lambda q: q[2]):
        shape, x0, foot = place
        rows = SHAPES[shape]
        z = cam.f * cam.e / (foot + 0.5 - cam.h)
        T.sprite(rows, x0, foot, INK)
        top = foot - len(rows) + 1
        lamp = []
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.' and 0 <= top + j < N and 0 <= x0 + i < N:
                    depth[top + j, x0 + i] = min(depth[top + j, x0 + i], z)
                if ch in 'lI':
                    lamp.append((x0 + i + 0.5, top + j + 0.5))
        if shape == 'lead':
            pts, _ = auger(place)
            for u, v in pts:
                for dv, ink in ((0, 't'), (1, 'v')):
                    x, y = int(u), int(v) + dv
                    if 0 <= x < N and 0 <= y < N and T.name[y, x] != T.index('sk_timber') or ink == 't':
                        T.dot(x, y, *INK[ink])
                        depth[y, x] = min(depth[y, x], z)
        if lamp:
            u, v = np.mean(lamp, axis=0)
            truck_ = shape == 'truck'
            tilt = np.radians(8 if truck_ else 24)
            at = np.array([(u - cam.cx) * z / cam.f, TALL[shape], z])
            lights[shape] = (at, way * np.cos(tilt) + down * np.sin(tilt), 18.0 if truck_ else 26.0, {'truck': 0.4, 'lead': 1.0, 'mid': 0.7, 'far': 0.0}[shape])
    return depth, lights


def reels(T, places, p):
    """The reels turning forward over the headers, a full turn a loop: two bright bats opposite each other going round each ring."""
    for shape, x0, foot in places:
        if shape in REEL:
            cx, cy, r = REEL[shape]
            top = foot - len(SHAPES[shape]) + 1
            for b in (0, 1):
                a = 2 * np.pi * (p / BEATS + b / 2)
                T.dot(int(x0 + cx + (r - 0.45) * np.cos(a)), int(top + cy + (r - 0.45) * np.sin(a)), 'sk_steel', 8.6)


def chaff(places, depth, p, seed=41):
    """Chaff thrown out of the back of each combine: pale specks drifting back and settling, each fading in and out over its own lap.
    Returns how strongly each pixel shows one (0..1)."""
    out = np.zeros((N, N))
    for shape, x0, foot in places:
        if shape == 'truck':
            continue
        rows = SHAPES[shape]
        big = len(rows) / len(LEAD)
        u0, v0 = x0 + 0.5, foot - len(rows) + 1 + 0.55 * len(rows)
        for i in range(int(14 * big) + 3):
            h = [float(_hash(float(i), float(k), seed + len(rows))) for k in range(4)]
            t = (p / BEATS + h[0]) % 1.0
            u = u0 - (2 + 13 * t + 3 * h[1]) * big
            v = v0 + (6 * t * t + 3 * (h[2] - 0.5)) * big
            k = 0.55 * np.sin(np.pi * t) ** 2 * (0.6 + 0.4 * h[3])
            xa, ya = int(np.floor(u)), int(np.floor(v))
            fx, fy = u - xa, v - ya
            for dx, dy, w in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
                x, y = xa + dx, ya + dy
                if 0 <= x < N and 0 <= y < N and np.isinf(depth[y, x]):
                    out[y, x] = max(out[y, x], k * w ** 0.7)
    return out


# ---- the picture

HEADING = 0.0                         # degrees on the ground: straight to the right
HEAD = np.array([np.cos(np.radians(HEADING)), 0.0, np.sin(np.radians(HEADING))])
AIM = -12.0                           # degrees on the ground the lamps point: ahead and a little toward us, so the light falls on the wheat in front of the header
LEFT = np.array([-HEAD[2], 0.0, HEAD[0]])
WAVE = 6.0                            # metres the field moves under the machines in a loop; its patterns repeat in it
LIFT = 6.2                            # steps the lamps add to the wheat at full strength
GLOW = 2.2                            # the air's light at which the glow is full

PLAN = {
    True: dict(horizon=36, eye=7.0, sky=[(0, 0.6), (12, 1.6), (26, 2.8), (36, 3.6)], moon=(19.5, 24.5, 13.4),
               belts=((-2, 9, 1.6), (26, 33, 1.2), (46, 60, 1.8)),
               places=(('far', 0, 43), ('mid', 48, 46), ('truck', -1, 52), ('lead', 20, 58))),
    False: dict(horizon=40, eye=7.0, sky=[(0, 0.6), (14, 1.6), (28, 2.6), (40, 3.4)], moon=(8.5, 31.5, 9.4),
                belts=((-2, 6, 1.2), (22, 30, 1.0), (46, 60, 1.4)),
                places=(('far', 0, 47), ('mid', 48, 50), ('truck', -1, 56), ('lead', 20, 62))),
}


_STILL = {}


def still(art):
    """What stays the same through the loop: the camera, where the machines cover the panel, their lamps, and the light those lamps throw into the air."""
    if art not in _STILL:
        P = PLAN[art]
        cam = Camera(P['horizon'], P['eye'])
        T = Tones()
        depth, lights = lay_machines(T, cam, P['places'])
        _STILL[art] = (cam, depth, lights, air(cam, list(lights.values()), depth))
    return _STILL[art]


def scene(art, p=0):
    P = PLAN[art]
    cam, depth, lights, glow = still(art)
    T = Tones()
    H = P['horizon']
    night_sky(T, P['sky'], H)
    mx, my, mr = P['moon']
    moon_disc(T, mx, my, mr, H)
    belts(T, H, P['belts'])
    x, z = cam.at(XX + 0.5, np.maximum(YY + 0.5, H + 0.3))
    G = np.stack([x, 0 * x, z], -1)
    lead = [q for q in P['places'] if q[0] == 'lead'][0]
    zl = cam.f * cam.e / (lead[2] + 0.5 - H)
    O = np.array([(lead[1] + 31 - cam.cx) * zl / cam.f, 0.0, zl])        # under the lead's cutter bar
    d = G - O
    cut = (d @ HEAD < 0) & (np.abs(d @ LEFT) < 4.5)                     # the swath the lead has cut behind its header
    lift = LIFT * np.clip(shine(G, list(lights.values())), 0, 1.0)
    wheat(T, cam, np.isinf(depth), lift, cut, WAVE * p / BEATS, mx)
    lay_machines(T, cam, P['places'])
    reels(T, P['places'], p)
    return T


def motes(cam, light, depth, p, count=22, seed=31):
    """Gold dust in the lead's beam: specks that rise and drift back slowly through the light, each lit by the beam where it is and fading in and out over its own lap, so that none pops. Returns how strongly
    each pixel shows one (0..1), shared between the pixels round each speck."""
    at, aim, _, _ = light
    out = np.zeros((N, N))
    rise = np.array([0.0, 1.0, 0.0])
    for i in range(count):
        h = [float(_hash(float(i), float(k), seed)) for k in range(5)]
        t = (p / BEATS + h[0]) % 1.0
        start = at + (2.5 + 9.0 * h[1]) * aim + (h[2] - 0.5) * 6.0 * LEFT + (h[3] - 0.3) * 2.0 * rise
        X = start + (t - 0.5) * (-1.8 * HEAD + 1.2 * rise)
        if X[1] < 0.2 or X[2] < 1:
            continue
        u = cam.cx + cam.f * X[0] / X[2] - 0.5
        v = cam.h + cam.f * (cam.e - X[1]) / X[2] - 0.5
        k = np.clip(shine(X[None], [light])[0] * 1.6, 0, 1) * np.sin(np.pi * t) ** 2 * (0.6 + 0.4 * h[4])
        x0, y0 = int(np.floor(u)), int(np.floor(v))
        fx, fy = u - x0, v - y0
        for dx, dy, w in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)):
            x, y = x0 + dx, y0 + dy
            if 0 <= x < N and 0 <= y < N and depth[y, x] > X[2]:
                out[y, x] = max(out[y, x], k * w ** 0.7)
    return out


POUR = (12, 22)                       # poses the grain stops and starts again
STREAM = 3                            # the stream's pattern repeats every 3 rows and moves a row a pose


def stream(T, art, p):
    """The grain falling from the auger's spout into the truck's box: a 1 px gold thread whose bright knots slide down a row a pose. It stops at POUR[0], its tail falling away over three poses, and
    starts at POUR[1], its head falling to the heap over three poses."""
    P = PLAN[art]
    lead = [q for q in P['places'] if q[0] == 'lead'][0]
    tr = [q for q in P['places'] if q[0] == 'truck'][0]
    x, top = auger(lead)[1]
    top += 1
    heap = tr[2] - len(TRUCK) + 2
    for y in range(top, heap):
        k = y - top
        if POUR[0] <= p < POUR[1] + 3:
            if p < POUR[1] and p - POUR[0] > k:
                continue                              # the tail has passed this row
            if p >= POUR[1] and k > p - POUR[1]:
                continue                              # the head has not reached it yet
            if POUR[0] + 3 <= p < POUR[1]:
                continue
        T.dot(x, y, 'sk_harvest_wheat', 7.6 if (y - p) % STREAM == 0 else 6.6)


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    stream(T, art, p)
    T.lay(im)
    cam, depth, lights, glow = still(art)
    g = np.clip(glow / GLOW, 0, 1)
    a = (np.clip(g * 1.4, 0, 0.7) * np.isinf(depth))[..., None]
    im = im * (1 - a) + colours('sk_harvest_wheat', 3.6 + 5.4 * g) * a
    c = np.clip(chaff(PLAN[art]['places'], depth, p), 0, 1)[..., None]
    im = im * (1 - c) + colours('sk_harvest_wheat', 4.8 + 0 * c[..., 0]) * c
    m = np.clip(motes(cam, lights['lead'], depth, p), 0, 1)[..., None]
    im = im * (1 - m) + colours('sk_harvest_wheat', 9.4 + 0 * m[..., 0]) * m
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'night harvest')


if __name__ == '__main__':
    for pair, steps in ((TEXT, {n: range(round(v * 10), 101) for n, v in SAFE.items() if v is not None}), (TEXT_LIGHT, {n: range(round(v * 10) + 1) for n, v in SAFE_LIGHT.items() if v is not None})):
        assert min(pk.contrast(rgb(t), rgb(pk.shade(n, i / 10))) for t in pair for n, r in steps.items() for i in r) >= 4.55
    skies = {'harvest night': [(y, pk.shade('sk_night', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
