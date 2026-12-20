"""aspen-parkland-elk: a bull elk bugles at the edge of a gold aspen wood in Prince Albert National Park, breath smoking, cows grazing in frosty grass; Saskatchewan on a 64x64 LED panel.

The picture. A clear, frosty September morning in the aspen parkland. The sun is low on the left, off the panel. On the left a wood of aspens: white trunks with dark knots, spaced unevenly, under ragged crowns of gold leaves lit on
their sunny side, with a dim violet floor between the trunks and fallen leaves on it; the wood's edge runs back toward the horizon and ends just behind the bull. Beyond it a frosty meadow runs to a low hazy line of spruce and
far aspen bluffs under a very large blue sky. The wood's long shadow lies over the near meadow, where the frost stays lilac blue, with narrow fingers of sun through the gaps; out in the sun the frost is pale straw. At the end
of the wood a bull elk stands side on, facing right: head raised, mouth open, antlers swept back with their tines, a dark neck and mane, a tan coat and a pale rump. His breath leaves his mouth as soft puffs that drift up and
away against the blue and fade. Two cows graze: one beyond him on the right, one far off at the foot of the wood. Each elk throws a long, broken morning shadow to the right.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Round the loop's join the bull calls: he lifts his head, opens his mouth and his breath smokes; frame 0 shows the call with its first plume. Then
he lowers his head and stands while the plume drifts off and thins away. The near cow lifts her head to listen, then grazes again; the far cow grazes on. Three leaves let go of the crowns one after another and drift down,
swaying, to land on the leaves already lying under the wood.

The face. Aspens stand on both sides, their crowns clear of the clock and date, which sit on plain blue sky; the bull, the cows and the breath stay below row 28, so nothing at x 10-54 above it changes.

Scale (a person is 1.7 m; a bull elk 1.5 m at the shoulder, a cow 1.3 m). The eye is 1.6 m above the meadow; a point lies 1.6 x (its px a metre) rows below the horizon. Art: horizon at row 40. The bull's hooves stand 11 rows
down, 6.9 px a metre: 10 px to the shoulder (1.45 m), 16 px long, his antler tips 21 px up (3.0 m with the head raised). The near cow, 8 rows down at 5 px a metre, is 7 px to the shoulder (1.4 m); the far cow, 5 rows down at
3.1 px a metre, is 4 px (1.3 m). The edge aspen stands 3 rows down (1.9 px a metre), 23 px to its crown's top (12 m); the near trunks, 13 to 21 rows down, run off the top of the panel. A person at the bull's distance would
be 12 px. Face: horizon at row 44, everything a little farther: the bull 10 rows down (6.25 px a metre) is 9 px to the shoulder (1.45 m), the near cow 9 rows down 7 px (1.25 m), the far cow 5 rows down 4 px (1.3 m).

Ramps and helpers are the series' own, copied from prairie_grain_train.py (saskatchewan-g); this design adds sk_parkland_frost (frosty meadow), sk_parkland_elk (the elk) and sk_parkland_far (the far wood in haze)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402


SLUG = 'aspen-parkland-elk'
FRAMES, SPEED = 48, 200
META = {"title": "Elk in the Aspens", "category": "nature",
        "description": "A bull elk bugles at the edge of a gold aspen wood in Prince Albert National Park on a frosty September morning, his breath smoking, while the cows graze. "
                       "#saskatchewan #elk #pixelart"}
TEXT = ('#0A2252', '#5C1236')
# the series' light pair, for dusk and night: a clock in cream and a date in wheat gold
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
SUN = (-0.80, -0.60)                  # toward the sun on the panel (right, down): on the left and a little high, off the panel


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


# ---- sky and clouds

def sky(T, stops, glow=None, ramp='sk_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or the moon."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))




# ---- this design's own ramps
pk.register_ramps({
    # frosty meadow: violet blue shade (0-1), lilac blue frost in shade (2-3), silver frost (4-5), straw frost (6-7), sunlit frost gold (8-9), pale (10)
    'sk_parkland_frost': pk.make_ramp(['#34306C', '#5A62A2', '#9098C4', '#D2C8B4', '#F0D89C', '#FFF2D4']),
    # the far wood in haze: blue (0-1), blue violet spruce (2-3), mauve (4-5), dusty gold aspen (6-7), pale gold (8-9), cream (10)
    'sk_parkland_far': pk.make_ramp(['#3C4E8E', '#5C66A6', '#8E82AE', '#C4A49C', '#E6CA9E', '#FFEED0']),
    # elk (0-1), dark chocolate neck and mane (2-3), chestnut (4), tan coat (5-6), buff (7-8), pale rump (9-10)
    'sk_parkland_elk': pk.make_ramp(['#1A1028', '#432634', '#74443A', '#A66E4E', '#D2A276', '#F8E4C4']),
})

# ---- the aspen wood

def crown(T, blobs, light=0.0, seed=1, on=None):
    """One aspen's crown: hand-laid blobs (column, row, radius across, radius up) make its outline, ragged at the edge; inside, a dark amber body, then many small overlapping billows in an order of their own,
    each lit on its upper left, brighter on the crown's sunny side; a few ragged gaps show what lies behind (sky, or the white stem). Returns its mask."""
    mask = np.zeros((N, N), bool)
    side = np.full((N, N), -9.0)
    for i, (x, y, a, b) in enumerate(blobs):
        u, v = (XX - x) / a, (YY - y) / b
        d = np.hypot(u, v) + 0.30 * (vn(XX, YY, 1.3, seed + i) - 0.5)
        mask |= d < 1
        side = np.maximum(side, np.where(d < 1, -u - 0.6 * v, -9))
    if on is not None:
        mask &= on
    gaps = mask & (vn(XX * 1.1, YY * 0.8, 1.5, seed + 9) < 0.20)
    was = T.step.copy(), T.name.copy()
    T.put(mask, 'sk_aspen', whole(3.0 + 0.6 * np.clip(side, -1, 1) + light, 1))
    ys, xs = np.where(mask)
    if len(xs) == 0:
        return mask
    pts = []
    for gy in np.arange(ys.min() - 1, ys.max() + 2, 2.6):
        for gx in np.arange(xs.min() - 1, xs.max() + 2, 2.8):
            k = float(gx * 7.3 + gy * 3.1)
            cx, cy = gx + 1.6 * (float(_hash(k, 1.0, seed)) - 0.5), gy + 1.4 * (float(_hash(k, 2.0, seed)) - 0.5)
            if 0 <= cx < N and 0 <= cy < N and mask[int(cy), int(cx)]:
                pts.append((float(_hash(k, 3.0, seed)), cx, cy, 1.7 + 0.9 * float(_hash(k, 4.0, seed))))
    for _, cx, cy, r in sorted(pts):
        u, v = (XX - cx) / r, (YY - cy) / r
        here = mask & (np.hypot(u, v) < 1)
        face = np.hypot(u + 0.45, v + 0.55)
        tone = np.select([face < 0.55, face < 0.95, face < 1.25], [6.8, 5.6, 4.6], 3.8)
        lean = 0.8 * np.clip(side[int(cy), int(cx)], -1, 1)
        T.put(here, 'sk_aspen', whole(np.clip(tone + lean + light, 2.0, 7.6), 1))
    T.step[gaps], T.name[gaps] = was[0][gaps], was[1][gaps]
    return mask & ~gaps


def trunk(T, x, top, foot, wide=2, light=0.0, knots=(), twig=None):
    """An aspen's white trunk from row `top` to its foot: lit on its left column, cool lilac on its right, dark knots as short marks on one side at a time (knots: (row, side)), and at most one twig leaving on
    one side, slanting up, never level, so trunk and twig make no cross."""
    for y in range(top, foot + 1):
        for i in range(wide):
            s = (7.2 if i == 0 else 3.6 if i == wide - 1 else 5.8) if wide > 1 else 5.6
            T.dot(x + i, y, 'sk_white', s + light - (2.4 if y > foot - 2 else 1.2 if y > foot - 4 else 0))   # aspens darken at the foot
    for y, side in knots:
        T.dot(x + (wide - 1 if side else 0), y, 'sk_fur', 1.6 + light)
        if wide > 2:
            T.dot(x + (wide - 1 if side else 0) + (-1 if side else 1), y + 1, 'sk_white', 2.6 + light)
    if twig:
        y0, side, n = twig
        for j in range(1, n + 1):
            T.dot(x + (wide - 1 + j if side else -j), y0 - j, 'sk_white', 3.0 + light)


# ---- elk

# Letters: v antler, V its lit side, w a pale tine tip; N the dark neck and mane, n its lit edge; H the head, h its shade, m the muzzle, o the open mouth, e an ear; T the lit back, t the coat, d its shade, b the belly;
# R and r the pale rump patch; L a near leg, l a far leg (paler, set in). Each faces right; its last row stands on the ground.
ELK_INK = {k: ('sk_parkland_elk', s) for k, s in dict(v=3.0, V=4.6, w=7.4, N=1.6, n=2.8, H=4.6, h=3.4, m=1.2, o=0.4, e=3.8, T=6.8, t=5.8, d=4.6, b=3.2, R=9.0, r=7.8, L=1.4, l=2.6).items()}

BULL = {
    'bugle': ['.w....w.............',
              '..v....v............',
              '..v.w..v..w.........',
              '...v.v.v.v..........',
              '....vvvVvv..w.......',
              '.......vVvv.v.......',
              '.........vVVv..m....',
              '...........vVHHo....',
              '..........NHHHH.....',
              '.........NNHHh......',
              '........NNNNh.......',
              '.TTTTTTTNNNn........',
              'RtttttttdNNn........',
              'RRtttttttdN.........',
              'rRdtttttddN.........',
              '.rdbbbbbbd..........',
              '..LL....lL..........',
              '..LL....lL..........',
              '..L.L...l.L.........',
              '..L.L...l.L.........',
              '..L.L...l.L.........'],
    'rise': ['..w....w............',
             '...v....v...........',
             '...v.w..v..w........',
             '....v.v.v.v.........',
             '.....vvVvVv..w......',
             '.......vVVv.v.......',
             '.........vVVvv......',
             '..........vVHe......',
             '.........NNHHHm.....',
             '........NNNHHhm.....',
             '........NNNNh.......',
             '.TTTTTTTNNNn........',
             'RtttttttdNNn........',
             'RRtttttttdN.........',
             'rRdtttttddN.........',
             '.rdbbbbbbd..........',
             '..LL....lL..........',
             '..LL....lL..........',
             '..L.L...l.L.........',
             '..L.L...l.L.........',
             '..L.L...l.L.........'],
    'stand': ['.w......w...........',
              '..v....v............',
              '...v..v....w........',
              '....vvv...v.........',
              '......vV.v..........',
              '.......vVv...w......',
              '........vV..v.......',
              '.........vVv........',
              '..........vVe.......',
              '.........NNHHH......',
              '........NNNNHHH.....',
              '.TTTTTTTNNNnhHHm....',
              'RtttttttdNNn........',
              'RRtttttttdN.........',
              'rRdtttttddN.........',
              '.rdbbbbbbd..........',
              '..LL....lL..........',
              '..LL....lL..........',
              '..L.L...l.L.........',
              '..L.L...l.L.........',
              '..L.L...l.L.........'],
}
# the same bull drawn smaller for the face, where he stands farther off
BULL_FAR = {
    'bugle': ['.w...w..........',
              '..v...v.w.......',
              '..v.w.v.v.......',
              '...vvvVvv.......',
              '.....vVVv..m....',
              '.......vVHHo....',
              '.......NHHH.....',
              '......NNNh......',
              '.TTTTTNNNn......',
              'RttttttdNn......',
              'RRtttttdN.......',
              'rRdttttdN.......',
              '.rdbbbbd........',
              '..LL..lL........',
              '..L.L.l.L.......',
              '..L.L.l.L.......',
              '..L.L.l.L.......'],
    'rise': ['..w...w.........',
             '...v...v.w......',
             '...v.w.v.v......',
             '....vvvVv.......',
             '......vVVv......',
             '........vVHe....',
             '.......NNHHHm...',
             '......NNNHhm....',
             '.TTTTTNNNn......',
             'RttttttdNn......',
             'RRtttttdN.......',
             'rRdttttdN.......',
             '.rdbbbbd........',
             '..LL..lL........',
             '..L.L.l.L.......',
             '..L.L.l.L.......',
             '..L.L.l.L.......'],
    'stand': ['.w.....w........',
              '..v...v.........',
              '...vvv...w......',
              '.....vV.v.......',
              '......vVv..w....',
              '.......vV.v.....',
              '........vVe.....',
              '.......NNHHH....',
              '.TTTTTNNNNhHm...',
              'RttttttdNNh.....',
              'RRtttttdN.......',
              'rRdttttdN.......',
              '.rdbbbbd........',
              '..LL..lL........',
              '..L.L.l.L.......',
              '..L.L.l.L.......',
              '..L.L.l.L.......'],
}
COW = {
    'graze': ['.TTTTTTn.....',
              'RtttttdNN....',
              'RRttttdNNN...',
              'rRbbbbd.NNe..',
              '.L.L..lL.NHh.',
              '.L.L..l.L.HH.',
              '.L.L..l.L.Hm.'],
    'look': ['.........e...',
             '........NHe..',
             '.TTTTTTnNHHm.',
             'RtttttdNN....',
             'RRttttdN.....',
             'rRbbbbd......',
             '.L.L..lL.....',
             '.L.L..l.L....',
             '.L.L..l.L....'],
    'far': ['RttttdN...',
            'rRdddNNN..',
            '.L.l.LLNh.',
            '.L.l.L.Hm.'],
}


def beast(T, rows, x, foot, flip=False, light=0.0):
    T.sprite(rows, x, foot, ELK_INK, flip=flip, light=light)


# ---- the land

def far_wood(T, H, x0, tall=0.0, seed=21):
    """The far side of the meadow: a low hazy wood along the horizon from column x0 on. Its top is one soft rolling line of round crowns of unlike width, with now and then a blunt spruce point a row or two
    above them, never a row of spikes; blue violet with a paler lit rim on the left of each crown, dusty gold where aspen bluffs stand."""
    xs = np.arange(N, dtype=float)
    top = H - 1.6 - tall - 1.4 * vn(xs, 0 * xs, 9.0, seed)
    crowns = np.zeros(N)
    lit = np.zeros(N, bool)
    x, i = float(x0) - 3, 0
    while x < N + 3:
        r = 1.6 + 1.4 * float(_hash(float(i), 1.0, seed))
        h = 0.8 + 1.0 * float(_hash(float(i), 2.0, seed))
        u = (xs - x) / r
        bump = h * np.sqrt(np.clip(1 - u * u, 0, 1))
        if _hash(float(i), 4.0, seed) < 0.22:
            bump = np.maximum(bump, (h + 1.6) * np.clip(1 - np.abs(xs - x) / 1.4, 0, 1))
        lit |= (bump > crowns) & (u < -0.2) & (bump > 0)
        crowns = np.maximum(crowns, bump)
        x += 2.0 + 2.2 * float(_hash(float(i), 3.0, seed))
        i += 1
    top = np.round(top - crowns)
    on = (YY >= top[None, :]) & (YY <= H) & (XX >= x0)
    gold = (vn(XX, 0 * XX, 6.0, seed + 5) > 0.62) & (XX > 52)
    edge = (YY <= top[None, :] + 1) & lit[None, :]
    s = np.where(gold, 4.8, 2.2) + 1.0 * edge - 0.4 * (YY >= H - 1)
    T.put(on, 'sk_parkland_far', whole(s, 2))


def meadow(T, H, shade, sun_=0.0, seed=31):
    """The frosty meadow from the horizon down: sunlit frost pale straw far off, warmer and coarser near, in long low drifts of tussock and hollow; in the wood's shadow the frost stays lilac blue. shade: the
    shadow mask."""
    q = np.clip((YY - H) / (N - H), 0, 1)
    n = vn(XX * 0.30, YY * 1.5, 1.6, seed) - 0.5
    fine = vn(XX * 0.8, YY * 2.0, 1.2, seed + 1) - 0.5
    sun = 6.3 + sun_ - 1.3 * q + (1.0 + 1.0 * q) * n + 0.6 * q * fine
    cold = 3.2 - 0.5 * q + (0.6 + 0.8 * q) * n + 0.4 * q * fine
    T.put(YY > H, 'sk_parkland_frost', whole(np.where(shade, cold, sun), 2))


# ---- the near wood

def wood(T, P, light=0.0, seed=41):
    """The aspen wood on the left: a dim interior first (olive and plum shade with far lilac trunks), then the trees from far to near, each a white trunk and a crown of gold clumps; a floor of shaded frost and
    fallen gold leaves."""
    back = np.zeros((N, N), bool)
    for pts in P['wood_back']:
        back |= poly(pts)
    low = YY > P['wood_floor'] - 16 + 4 * vn(XX, 0 * XX, 3.0, seed + 3)
    leaf = vn(XX * 1.3, YY * 1.1, 1.6, seed + 1)
    T.put(back & ~low, 'sk_aspen', whole(3.0 + 1.0 * (leaf > 0.6) - 0.8 * (leaf < 0.3) + light, 1))       # far crowns, in shade
    T.put(back & low, 'sk_parkland_frost', whole(1.6 + 0.10 * np.clip(YY - P['wood_floor'] + 16, 0, 14) + light, 2))   # the shaded floor of the wood, violet to lilac
    n = vn(XX * 2.6, YY * 0.2, 1.0, seed)
    T.put(back & low & (n > 0.72), 'sk_white', whole(2.6 + 0.6 * (n > 0.84) + light, 2))                   # far trunks, dim
    T.put(back & low & (YY > P['wood_floor'] - 4) & (leaf > 0.58) & ((XX < 19) | (XX > 50)), 'sk_aspen', 3.6 + light)      # gold undergrowth
    floor = np.zeros((N, N), bool)
    for pts in P['wood_ground']:
        floor |= poly(pts)
    m = vn(XX * 1.4, YY * 2.2, 1.2, seed + 2)
    T.put(floor, 'sk_parkland_frost', whole(3.6 + 0.8 * (m > 0.6), 2))
    T.put(floor & (m < 0.28) & ((XX < 16) | (XX > 50) | (YY > 50)), 'sk_aspen', 4.4 + light)               # fallen leaves
    for x, top, foot, wide, knots, twig, blobs in P['trees']:
        far = -1.2 * np.clip((52 - foot) / 9, 0, 1)                    # far trunks dimmer and cooler
        trunk(T, x, top, foot, wide, light + far + P.get('bark', 0.0), knots, twig)
        crown(T, blobs, light + 0.5 * far + P.get('leafy', 0.0), seed=x)


# ---- the picture

PLAN = {
    False: dict(H=44, sky=[(0, 1.5), (4, 5.0), (25, 5.0), (30, 4.0), (37, 3.75), (41, 4.5), (45, 5.75)], glow=(-6, 40, 18, 1.0, 0.8),
                bull=(25, 54), herd=BULL_FAR, bark=-1.8, leafy=-0.8, frost=-1.6, far=0.5, mouth=(37, 42), puff=0.85,
                leaves=((5, 20, 48, 0, 0.2), (2, 26, 52, 13, 0.6), (10, 33, 50, 22, 0.1)), litter=((7, 48), (5, 52), (13, 50)),
                cows=(('far', 14, 49, False), ('graze', 42, 53, False)),
                shade=((0, 47), (20, 49), (24, 55), (40, 56), (46, 54), (64, 50), (64, 64), (0, 64)), sun_gaps=((10, 50, 0.22, 1.0), (19, 50, 0.22, 1.4)),
                wood_back=(((0, 10), (12, 20), (17, 32), (17, 48), (0, 52)), ((64, 8), (54, 18), (50, 30), (50, 48), (64, 54))), wood_floor=48,
                wood_ground=(((0, 48), (17, 47), (21, 49), (8, 53), (0, 55)), ((64, 48), (50, 47), (47, 49), (58, 54), (64, 56))),
                trees=((15, 31, 46, 1, ((36, 1), (41, 0)), None, ((14, 30, 2.4, 4.0),)),
                       (11, 26, 45, 1, ((33, 0), (40, 1)), None, ((11, 25, 2.4, 4.5),)),
                       (9, 18, 48, 1, ((28, 1), (38, 0), (44, 1)), None, ((9, 16, 3.0, 6.0), (11, 22, 2.2, 3.0))),
                       (5, 10, 51, 1, ((22, 0), (31, 1), (40, 0), (47, 1)), (34, 0, 2), ((5, 9, 4, 7), (8, 15, 2.8, 3.5))),
                       (0, -2, 62, 2, ((16, 1), (25, 0), (35, 1), (44, 0), (53, 1)), None, ((-1, -2, 5, 10), (2, 8, 3, 4))),
                       (52, 27, 47, 1, ((34, 0), (41, 1)), None, ((52, 25, 2.6, 4.6), (54, 29, 2.0, 2.4))),
                       (56, 14, 52, 2, ((24, 1), (33, 0), (42, 1)), (30, 1, 2), ((56, 12, 4, 7), (53, 19, 2.6, 3.4))),
                       (61, -2, 61, 2, ((17, 0), (26, 1), (36, 0), (47, 1)), None, ((62, 2, 5, 9), (58, 6, 3, 4))))),
    True: dict(H=40, sky=[(0, 0.25), (12, 1.75), (24, 3.25), (32, 4.5), (38, 5.75), (41, 6.75)], glow=(-6, 34, 22, 1.5, 0.8),
               bull=(34, 51), herd=BULL, mouth=(50, 37), puff=0.9, leaves=((29, 26, 44, 0, 0.0), (13, 19, 46, 11, 0.4), (24, 22, 47, 21, 0.8)), litter=((31, 44), (15, 46), (26, 47)), cows=(('far', 22, 45, False), ('graze', 51, 48, False)),
               shade=((0, 46), (18, 49), (34, 51), (64, 56), (64, 64), (0, 64)), sun_gaps=((13, 50, 0.30, 1.4), (21, 50, 0.30, 2.2), (29, 50, 0.30, 1.2)),
               wood_back=(((0, 10), (24, 16), (31, 28), (31, 44), (0, 50)),), wood_floor=44, wood_ground=(((0, 44), (30, 43), (34, 46), (12, 52), (0, 54)),),
               trees=((28, 26, 43, 1, ((32, 0), (38, 1)), None, ((28, 24, 2.4, 4.4), (27, 28, 2.0, 2.2))),
                      (10, 14, 45, 1, ((26, 0), (35, 1)), None, ((10, 10, 4, 6),)),
                      (21, 18, 47, 1, ((30, 1), (38, 0)), (34, 1, 2), ((22, 16, 4, 6.5), (25, 21, 2.5, 3.5))),
                      (18, 13, 49, 2, ((22, 1), (29, 0), (37, 1), (43, 0)), None, ((18, 10, 5, 7), (21, 16, 3.5, 4), (15, 15, 3, 3))),
                      (8, 6, 53, 2, ((20, 0), (28, 1), (39, 0), (46, 1)), (25, 0, 2), ((8, 2, 6, 8), (12, 8, 3.5, 4), (3, 7, 3.5, 4))),
                      (1, -2, 61, 3, ((17, 1), (27, 0), (34, 1), (46, 0), (53, 1)), None, ((-1, -4, 6, 10), (3, 4, 3, 4))))),
}


def cast(T, rows, x, foot, flip=False, deep=2.0):
    """An animal's long morning shadow on the sunlit frost: each of its pixels laid along the ground, right and a little toward us (x + 1.6 h, row + 0.22 h), as steps taken off the frost's own ramp; broken, never a
    level bar under the hooves."""
    out = np.zeros((N, N))
    for j, row in enumerate(rows):
        h = len(rows) - 1 - j
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch != '.':
                for f in (0.0, 0.5):
                    sx, sy = int(np.floor(x + i + 1.6 * (h + f) + 0.5)), int(np.floor(foot + 0.22 * (h + f) + 0.5))
                    if 0 <= sx < N and 0 <= sy < N:
                        out[sy, sx] = -deep
    return out


BUGLE = 28                                          # the pose at which the bull starts to bugle; he holds it to pose 7 of the next loop
BREATH = (28, 29, 30, 31, 0, 1, 2, 3, 4)            # poses at which a puff of breath leaves his mouth
LIFE = 12                                           # poses a puff lasts
BREATH_COLOUR = '#F6EEE6'                           # breath lit by the low sun: warm white


def bull_pose(p):
    """The bull lifts his head, bugles round the loop's join, so frame 0 shows the call, then lowers his head and stands."""
    if p >= BUGLE or p <= 7:
        return 'bugle'
    if p in (8, 9, 26, 27):
        return 'rise'
    return 'stand'


def cow_pose(p, who):
    """The near cow lifts her head to listen after the call, then grazes again; the far cow grazes on."""
    if who == 'graze':
        return 'look' if 7 <= p <= 16 else 'graze'
    return who


def breath(P, p):
    """The bull's breath: soft puffs leave the open mouth while he calls and drift up and away on the cold air, swelling and thinning, each a little longer along its way than across. Returns how thick the breath
    is at each pixel (0 to 1), in twelfths, so that it has no hard edge and never jumps."""
    x0, y0 = P['mouth']
    out = np.zeros((N, N))
    for e in BREATH:
        a = (p - e) % BEATS
        if a >= LIFE:
            continue
        cx, cy = x0 + 0.85 * a + 0.6, y0 - 0.60 * a - 0.02 * a * a - 0.4
        r = 0.9 + 0.26 * a
        u, v = (XX - cx) * 0.8 - (YY - cy) * 0.6, (XX - cx) * 0.6 + (YY - cy) * 0.8      # along and across the way it drifts
        ragged = 1 + 0.35 * (vn(XX + 3 * a, YY - 2 * a, 1.8, e) - 0.5)
        strong = P['puff'] * (1 - a / LIFE) ** 1.2
        out = np.maximum(out, strong * np.exp(-((u / 1.5) ** 2 + v ** 2) / (r * r) * ragged))
    return np.floor(np.clip(out, 0, 1) * 12) / 12


def leaves(T, P, p):
    """A few gold leaves let go of the crowns one after another and drift down, swaying a pixel, to land on the gold litter: each starts hidden in its crown and ends on a leaf already lying there."""
    for x0, y0, y1, start, phase in P['leaves']:
        a = (p - start) % BEATS
        t = a / (BEATS - 1)
        y = y0 + (y1 - y0) * t
        x = x0 + 1.4 * np.sin(2 * np.pi * (1.5 * t + phase)) + 1.5 * t
        T.dot(x, y, 'sk_aspen', 7.0)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    H = P['H']
    sky(T, P['sky'], glow=P['glow'])
    far_wood(T, H, 10, P.get('far', 0.0))
    shade = poly(P['shade'])
    for x, y, slope, w in P['sun_gaps']:                               # sun slanting through gaps in the wood: narrow lit fingers across the shade
        line_ = y + slope * (XX - x)
        shade &= ~((XX > x) & (np.abs(YY - line_) < w * (0.6 + 0.025 * (XX - x))))
    meadow(T, H, shade, P.get('frost', 0.0))
    wood(T, P)
    for x, y in P['litter']:
        T.dot(x, y, 'sk_aspen', 5.0)
    uncross(T)                                                          # the sky, the land and the wood stand still, so this is safe here
    lift = np.zeros((N, N))
    x, foot = P['bull']
    bull = P['herd'][bull_pose(p)]
    lift += cast(T, bull, x, foot)
    for who, x, foot, flip in P['cows']:
        lift += cast(T, COW[cow_pose(p, who)], x, foot, flip)
    ground = np.where(shade | (YY <= H), 0, np.maximum(lift, -2.0))
    beast(T, bull, *P['bull'])
    for who, x, foot, flip in P['cows']:
        beast(T, COW[cow_pose(p, who)], x, foot, flip=flip)
    leaves(T, P, p)
    T.lift = ground
    T.behind = (T.name == T.index('sk_day')) | (T.name == T.index('sk_parkland_far'))   # what the breath may veil: the sky and the far wood, never an animal or a tree
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    T = scene(art, p)
    T.lay(im, lift=T.lift, only=('sk_parkland_frost',))
    a = np.where(T.behind, breath(PLAN[art], p), 0)[..., None]
    return im * (1 - a) + np.array(rgb(BREATH_COLOUR), float) * a


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bugle')


if __name__ == '__main__':
    stops = [(0, 1.5), (4, 5.0), (25, 5.0)]
    skies = {'frosty morning': [(y, pk.shade('sk_day', s)) for y, s in stops]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
