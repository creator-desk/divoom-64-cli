"""crane-lake-dusk: thousands of sandhill cranes drop in long lines onto Last Mountain Lake at dusk, a small birdwatcher on the shore; Saskatchewan on a 64x64 LED panel.

The picture. A still evening in the middle of September at the north end of Last Mountain Lake, where the cranes gather before they leave. The sun has just set on the left. The sky is very large: peach and rose low on the
left where the sun went down, mauve higher up and violet overhead. The lake is long, shallow and calm. Its far side is a low, flat-topped valley wall, a thin blue line a few kilometres off with one shallow coulee and a
shelterbelt; on the right the water runs on to the horizon. The water mirrors the sky in broken level bands. Along the far shallows lies a dark band of thousands of resting cranes, too far off to be more than specks.
Nearer, a loose group stands knee-deep in the shallows, some with heads up and some feeding.

Long loose lines of cranes come in from the right. The nearest line sweeps down across the sky from specks high in the upper right to large birds over the middle of the lake, necks out in front and legs trailing; a
second, farther line descends toward the far shallows, the birds growing smaller until they melt into the resting band; a third line of specks runs high across the top and thins into the violet. A gravel spit
runs out from the right, where a small birdwatcher in an orange jacket stands still with binoculars raised; the near beach at our feet is gravel and dusky prairie grass.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Every line flies on: each crane moves into the place of the one ahead (the near line one place a loop, the far ones two), its size set by
where it is, its wingbeat by its own phase, so the loop has no seam. The nearest crane at the head of the near line cups its wings, drops its legs, touches down in the shallows with a small splash, folds its wings
and wades off to the left out of the picture. The next crane in the line arrives in its place as the loop closes. Half-way through, the watcher lowers the binoculars for a moment and raises them again.

The face. The sky behind the clock and the date is violet, deep enough for the series' light text pair. Over the clock the lines keep to the side columns: the near line comes down the right edge and crosses below
the date to land on the left; the far line comes down the left edge to the far shallows. Nothing at x 10-54 above row 28 changes.

Scale (a person is 1.7 m). We stand on the near beach, the eye 1.6 m above the water, with a slightly long lens of 96 px a radian: a point d metres off lies 154 / d rows below the horizon, and a metre there
is 96 / d px. A sandhill crane stands about 1.15 m tall and is about 2 m from bill to toe in flight.
- Art, horizon (the far waterline) on row 41. The birdwatcher stands on a gravel spit about 19 m off (feet on row 49, 5 px a metre): 8 px. The landing crane touches down about 12 m off (feet on row 54, 8 px a
  metre): 9 rows standing. The nearest standing cranes are 13 to 15 m off (feet on rows 51 to 53): 7 rows; one farther back at about 25 m is 5 to 6 rows. The near line's largest birds pass about 12 m off:
  16 px from bill to toe. The far line and the specks are hundreds of metres to kilometres away, the resting band over a kilometre: 1 to 2 px a bird. The far valley wall, about 50 m high and 3 km off, is
  1 to 3 px. The standing cranes keep to the left of the lake, the nearest well over 10 m from the watcher, who stays still on the spit.
- Face, the same view with the horizon on row 45: the watcher about 22 m off, 8 px (feet on row 52); the landing and nearest standing cranes 13 m off, 9 and 7 rows; the near line's largest birds 16 px.

Colour: the series' ramps from the opener (prairie_grain_train.py on saskatchewan-g), with one of this design's own, sk_crane_lake (the dusk sky turned over in shallow water: deep blue near us, lilac, rose and peach far
out). Text: the series' light pair, TEXT_LIGHT, behind which the face's sky stays at sk_dusk 3.5 or lower from row 4 to row 25."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'crane-lake-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Cranes at Last Mountain Lake", "category": "nature",
        "description": "Long lines of sandhill cranes drop out of a peach and violet dusk onto the shallows of Last Mountain Lake, Saskatchewan, while a birdwatcher on the shore follows them with binoculars. "
                       "#saskatchewan #cranes #pixelart"}
# the series' light pair, for dusk and night: a clock in cream and a date in wheat gold
TEXT_LIGHT = ('#FFF6E0', '#FFD47A')

# The series' ramps: shadow .. full light, 11 steps (0-10), as the opener set them.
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



# This design's own: the dusk sky turned over in shallow water: deep blue near us (0-1), blue (2-3), lilac (4-5), rose (6-7), peach (8-9), pale peach (10).
pk.register_ramps({'sk_crane_lake': pk.make_ramp(['#18265E', '#30489A', '#6A68B4', '#B278AC', '#F09C94', '#FFD6B4'])})
FINE = FINE + ('sk_crane_lake',)


# ---- sky, far shore, lake and beach

def sky_steps(stops, glow=None):
    """The sky's step on its ramp at every pixel: stops of (row, step), and a glow (column, row, reach, lift, how flat it lies) where the sun went down."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    return np.clip(s, 0, 10)


def sky(T, stops, glow=None, ramp='sk_dusk'):
    """The sky, laid in quarter steps."""
    T.put(YY < N, ramp, whole(sky_steps(stops, glow), 4))


def far_shore(T, H, wall, point):
    """The far side of the lake on the horizon row H: a long, low, flat-topped valley wall (column, height) laid by hand, in haze blue with a slightly paler crest and a darker wooded foot, ending in a point; and a low
    far headland `point` (column from, column to) on the open right, one row high."""
    xs, hs = [w[0] for w in wall], [w[1] for w in wall]
    h = np.interp(XX, xs, hs, left=0, right=0)
    top = H - np.round(h)
    on = (YY >= top) & (YY < H) & (h > 0.4)
    T.put(on, 'sk_dusk', whole(1.5 + 0.5 * (YY == top) - 0.5 * (YY == H - 1) + 0.25 * (vn(XX, YY, 2.0, 21) > 0.6), 4))
    a, b = point
    T.put((XX >= a) & (XX <= b) & (YY == H - 1), 'sk_dusk', 3.5)


def lake(T, stops, glow, H, edge, seed=5):
    """The lake from the horizon row H down to the beach: each row mirrors the sky as far above the horizon as it lies below it, turned onto sk_crane_lake and a little darker toward us; under the far wall a dark band
    (its reflection); then broken level dashes of light and shade on every second row, 2 to 6 px long, stronger nearer. edge: the first beach row of each column."""
    s = sky_steps(stops, glow)
    q = YY - H
    src = np.clip(H - 1 - q, 0, N - 1).astype(int)
    mirror = s[src, XX.astype(int)] * 0.9 - 0.5 - 0.11 * q
    wall = (T.name == T.index('sk_dusk')) & (YY < H) & (YY >= H - 4) & (T.step < 2.6)
    under = np.zeros((N, N), bool)
    for x in range(N):
        tall = int(np.sum(wall[:H, x]))
        if tall:
            under[H:H + max(1, tall - 1), x] = True
    mirror = np.where(under, 2.6 + 0.5 * (vn(XX, YY, 1.5, seed) > 0.5), mirror)
    d = vn(XX / 3.2, YY, 1.0, seed + 1)
    near = np.clip(q / 10.0, 0.3, 1.0)
    dash = (q % 2 == 1) & (q > 1)
    mirror = mirror + dash * near * (0.8 * (d > 0.70) - 0.7 * (d < 0.24))
    on = (YY >= H) & (YY < edge[None, :])
    T.put(on, 'sk_crane_lake', whole(np.clip(mirror, 0.4, 9.6), 2))
    return on


def beach(T, edge, seed=8):
    """The near shore: a dark wet line at the water's edge, two rows of gravel in the dusk light, broken, then prairie grass darkening toward us in short leaning streaks, with a few copper tufts."""
    e = edge[None, :]
    T.put(YY == e, 'sk_gravel', 1.4)
    wide = np.round(1.0 + 2.6 * vn(XX, 0 * XX, 7.0, seed))
    gravel = (YY > e) & (YY <= e + wide)
    T.put(gravel, 'sk_gravel', whole(2.6 - 0.5 * (YY - e) + 0.8 * (vn(XX * 1.4, YY * 2.0, 1.0, seed + 1) > 0.72), 2))
    grass_ = YY > e + wide
    n = vn((XX + 0.7 * YY) / 1.8, YY * 1.2, 1.0, seed + 2)
    deep = np.clip((YY - e - 3) / 9.0, 0, 1)
    T.put(grass_, 'sk_grass', whole(1.2 - 0.6 * deep + 0.6 * (n > 0.66) - 0.4 * (n < 0.26), 2))
    tuft = grass_ & (vn(XX * 0.9, YY * 0.7, 3.0, seed + 3) > 0.80)
    T.put(tuft, 'sk_grass', whole(2.8 - 0.8 * deep, 2))


def spit(T, top, foot, seed=17):
    """A low gravel spit running out from the right edge: its upper edge a line through (column, row) points, its waterline level on the row `foot`; a lit gravel crest, dark grass behind it, a dark wet row at
    the water, then its reflection two rows deep, darker than the water round it."""
    xs, ys = [p[0] for p in top], [p[1] for p in top]
    t = np.floor(np.interp(XX, xs, ys, left=99) + 0.5)
    on = (YY >= t) & (YY <= foot) & (XX >= xs[0])
    T.put(on, 'sk_grass', whole(1.2 + 0.6 * (vn(XX * 1.3, YY * 2, 1.0, seed) > 0.6), 2))
    T.put(on & (YY == foot - 1), 'sk_gravel', whole(3.6 + 0.6 * (vn(XX, YY, 1.0, seed + 1) > 0.6), 2))
    T.put(on & (YY == foot), 'sk_gravel', 1.4)
    for dy, down in ((1, 2.0), (2, 1.2)):
        y = foot + dy
        for x in range(int(xs[0]) + dy, N):
            T.dot(x, y, 'sk_crane_lake', max(0.6, T.step[y, x] - down))


def resting_band(T, H, cols, seed=13):
    """Thousands of cranes resting in the far shallows, over a kilometre off: a soft, low row of small grey-violet mounds on the first two water rows, one tone lighter than the far shore, each wider at the
    water than at its top so that nothing hangs, with open water between the groups."""
    x = cols[0]
    while x <= cols[1]:
        r = _hash(float(x), 3.0, seed)
        w = 2 + int(r * 4)                                         # a group 2 to 5 px wide at the water
        for i in range(w):
            if x + i <= cols[1]:
                T.dot(x + i, H + 1, 'sk_dusk', 2.5)
        if w >= 3:                                                 # its backs, one row up, set in a pixel at each end
            for i in range(1, w - 1):
                T.dot(x + i, H, 'sk_dusk', 2.5)
        x += w + 1 + int(_hash(float(x), 4.0, seed) * 3)


# ---- the cranes

# Hand-drawn sprites, facing left (bill at the left). Letters: q bill, k head and neck, r red crown, n body, o belly in shade, w near wing, v wing tips, f far wing, l legs, x a far crane's one tone.
# Each entry: (rows, column of its anchor, row of its anchor). Flying birds are anchored on the middle of the back, landing and standing birds on their feet.
FLY = {
    'l': {'up': ([".........nn.....",
                  "........wnnn....",
                  "........wnnn....",
                  ".......wnnn.....",
                  ".......wnnn.....",
                  ".rn....wnn......",
                  "qnnnnnnnnnnnllll",
                  "......nnnn......",
                  "................",
                  "................",
                  "................",
                  "................"], 8, 6),
          'mid': (["................",
                 "................",
                 "................",
                 "..........nnn...",
                 "........wnnnn...",
                 ".rn....wnnn.....",
                 "qnnnnnnnnnnnllll",
                 "......nnnn......",
                 "................",
                 "................",
                 "................",
                 "................"], 8, 6),
          'down': (["................",
                  "................",
                  "................",
                  "................",
                  "................",
                  ".rn.............",
                  "qnnnnnnnnnnnllll",
                  "......nnnnn.....",
                  "......wnnnn.....",
                  ".......wnnn.....",
                  "........wnnn....",
                  ".........nn....."], 8, 6),
          'low': (["................",
                 "................",
                 "................",
                 "................",
                 "................",
                 ".rn.............",
                 "qnnnnnnnnnnnllll",
                 "......nnnnn.....",
                 ".......wnnnn....",
                 ".........wnnn...",
                 "................",
                 "................"], 8, 6)},
    'm': {'up': ([".......n....",
                ".......wn...",
                "......wn....",
                "......wn....",
                "qnnnnnnnllll",
                ".....nnn....",
                "............",
                "............"], 6, 4),
          'mid': (["............",
                 "............",
                 "........n...",
                 "......wnn...",
                 "qnnnnnnnllll",
                 ".....nnn....",
                 "............",
                 "............"], 6, 4),
          'down': (["............",
                  "............",
                  "............",
                  "............",
                  "qnnnnnnnllll",
                  ".....nnnn...",
                  "......wn....",
                  ".......w...."], 6, 4),
          'low': (["............",
                 "............",
                 "............",
                 "............",
                 "qnnnnnnnllll",
                 ".....nnnn...",
                 ".......wn...",
                 "............"], 6, 4)},
    's': {'up': ([".....n..",
                "....wn..",
                "...wn...",
                "nnnnnnll",
                "...nn...",
                "........"], 4, 3),
          'mid': (["........",
                 "........",
                 "....wnn.",
                 "nnnnnnll",
                 "...nn...",
                 "........"], 4, 3),
          'down': (["........",
                  "........",
                  "........",
                  "nnnnnnll",
                  "...nnn..",
                  "....wn.."], 4, 3),
          'low': (["........",
                 "........",
                 "........",
                 "nnnnnnll",
                 "...nnwn.",
                 "........"], 4, 3)},
    'xs': {'up': ([".....", "..x..", "xxxxx", "....."], 2, 2),
           'mid': ([".....", "...x.", "xxxxx", "....."], 2, 2),
           'down': ([".....", ".....", "xxxxx", "..x.."], 2, 2),
           'low': ([".....", ".....", "xxxx.", "....."], 2, 2)},
    '2': {k: (["xx"], 0, 0) for k in ('up', 'mid', 'down', 'low')},
    '1': {k: (["x"], 0, 0) for k in ('up', 'mid', 'down', 'low')},
}
# the landing, anchored on the feet: upright with the neck raised, the wings spread wide and up in a V to brake, legs hanging to the water; then standing and wading off
LAND = {
    'cup': (["..ww......ww",
             "..wwn....wnn",
             ".r.wnn..wnn.",
             "qn..wnnnnn..",
             "..n..nnnn...",
             "...nnnnnn...",
             ".....nnn....",
             ".....n.n....",
             ".....n.n...."], 6, 8),
    'touch': (["............",
               "...ww.....wn",
               ".r.wwn...wnn",
               "qn..wnnnnnn.",
               "..n..nnnn...",
               "...nnnnnn...",
               ".....nnn....",
               ".....n.n....",
               ".....n.n...."], 6, 8),
    'fold': (["........",
              ".r......",
              "qkk.....",
              "..k...v.",
              "..k..wv.",
              "..knnww.",
              "..nnnnoo",
              "...onoo.",
              "...l.l..",
              "...l.l.."], 4, 9),
    'stand': (["........",
               ".r......",
               "qkk.....",
               "..k.....",
               "..k.....",
               "..knnn..",
               "..nnnnoo",
               "...onoo.",
               "...l.l..",
               "...l.l.."], 4, 9),
    'walk1': (["........",
               ".r......",
               "qkk.....",
               "..k.....",
               "..k.....",
               "..knnn..",
               "..nnnnoo",
               "...onoo.",
               "..l..l..",
               ".l...l.."], 4, 9),
    'walk2': (["........",
               ".r......",
               "qkk.....",
               "..k.....",
               "..k.....",
               "..knnn..",
               "..nnnnoo",
               "...onoo.",
               "...ll...",
               "...l.l.."], 4, 9),
}
# cranes standing in the shallows, anchored on the feet (the waterline row is drawn under them)
STAND = {
    7: {'up': ([".r.....",
                "qkk....",
                "..k....",
                "..knn..",
                "..nnnoo",
                "...l.l.",
                "...l.l."], 3, 6),
        'feed': ([".......",
                  "......o",
                  "....nno",
                  "..knnn.",
                  ".k..l.l",
                  ".k..l.l",
                  "q...l.l"], 4, 6)},
    5: {'up': (["qk...",
                ".k...",
                ".knn.",
                "..noo",
                "..l.l",
                "..l.l"], 2, 5),
        'feed': ([".....",
                  "....o",
                  "..nno",
                  ".knn.",
                  "k.l.l",
                  "q.l.l"], 2, 5)},
}
# the near birds' tones (sandhill grey at dusk, a silhouette against the bright west) and the far birds' one tone
NEAR_INK = dict(q=('sk_steel', 1.4), k=('sk_timber', 2.6), r=('sk_red', 4.4), n=('sk_timber', 2.0), o=('sk_timber', 1.2), w=('sk_timber', 1.6), v=('sk_timber', 0.6), f=('sk_timber', 1.0),
                l=('sk_steel', 1.2), x=('sk_timber', 1.4))
FAR_INK = {ch: ('sk_timber', 2.2) for ch in 'qkrnowvflx'}
FLY_INK = dict(q=('sk_timber', 2.0), n=('sk_timber', 2.0), l=('sk_timber', 2.0), w=('sk_timber', 3.2), r=('sk_red', 4.4))   # fliers and the landing: one grey-violet, the near wing's edge lighter
WING = ('up', 'up', 'mid', 'down', 'down', 'low')            # a wingbeat of six poses (1.8 s): the wings sweep down, then rise


def draw(T, spr, x, y, ink, flip=False, light=0.0):
    """A sprite (rows, anchor column, anchor row) with its anchor on (x, y), rounded to whole pixels; flip faces it right."""
    rows, ax, ay = spr
    x0, y0 = int(np.floor(x + 0.5)), int(np.floor(y + 0.5))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in ink:
                c = (len(row) - 1 - i) if flip else i
                cx = x0 + c - ((len(row) - 1 - ax) if flip else ax)
                T.dot(cx, y0 + j - ay, ink[ch][0], ink[ch][1] + light)


def ink_for(size):
    return FLY_INK if size in ('l', 'm', 's') else FAR_INK


def line_cranes(T, line, p):
    """One line of cranes at pose p. Every crane moves `per` places a loop into the place of one ahead, so pose BEATS is pose 0 again; its size is that of the nearer place, its wingbeat its own (offset 32/per
    poses from the crane behind, so the loop closes). A line with a `land` table ends in the landing: the last crane comes down through those keyframes instead and wades out of the picture."""
    places, per = line['places'], line['per']
    last = len(places) - 1
    land = line.get('land')
    for j in range(-per, last + 1):
        f = j + per * p / BEATS
        if f < 0 or f >= last + (1 if land else 0):
            continue
        beat_ = WING[(p + (BEATS // per) * j) % len(WING)]
        if land and f >= last:
            landing(T, land, f - last, p)
            continue
        i = int(np.floor(f))
        u = f - i
        a, b = places[i], places[i + 1]
        x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
        size = a[2] if u < 0.5 or b[2] not in FLY else b[2]
        if size == '0':
            continue
        draw(T, FLY[size][beat_], x, y, ink_for(size))


def landing(T, keys, u, p):
    """The landing crane at fraction u of its last stretch: keyframes of (fraction, feet column, feet row, pose); between two it moves evenly, and the walk swaps its legs every second pose. A splash stands beside
    the feet for the first poses after it touches down, and the waterline crosses its legs once it stands."""
    for k in range(len(keys) - 1):
        if keys[k][0] <= u < keys[k + 1][0]:
            break
    a, b = keys[k], keys[k + 1]
    t = (u - a[0]) / (b[0] - a[0])
    x, y = a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t
    pose = a[3]
    if pose == 'walk':
        pose = 'walk1' if (p // 2) % 2 == 0 else 'walk2'
    draw(T, LAND[pose], x, y, FLY_INK if pose in ('cup', 'touch') else NEAR_INK)
    fx, fy = int(np.floor(x + 0.5)), int(np.floor(y + 0.5))
    if pose == 'touch' or (pose == 'fold' and t < 0.5):
        for dx in (-3, 4):
            T.dot(fx + dx, fy, 'sk_crane_lake', 9.0)
        T.dot(fx - 2, fy - 1, 'sk_crane_lake', 8.0)
    if pose in ('fold', 'stand', 'walk1', 'walk2'):
        waterline(T, fx - 2, fx + 3, fy + 1)


def waterline(T, a, b, y):
    """A short soft ripple under a wading bird's feet, and a darker smudge of its reflection two rows down, shorter than the ripple, so legs and ripple never make a cross."""
    for x in range(a, b + 1):
        if 0 <= y < N and 0 <= x < N:
            T.dot(x, y, 'sk_crane_lake', whole(T.step[y, x] + 1.2, 2))
    for x in range(a + 1, b):
        if 0 <= y + 2 < N and 0 <= x < N:
            T.dot(x, y + 2, 'sk_crane_lake', max(0.6, T.step[y + 2, x] - 1.4))


def standers(T, birds, p):
    """Cranes standing in the shallows: (feet column, feet row, size, flip, feeding poses). A feeding bird lowers its head for the poses listed."""
    for x, y, size, flip, feed in birds:
        pose = 'feed' if any(a <= p < b for a, b in feed) else 'up'
        waterline(T, x - 1 - (size > 5), x + 3, y)
        draw(T, STAND[size][pose], x, y, NEAR_INK, flip=flip, light=0.4 * (size < 7))


# ---- the birdwatcher

# side on, facing left toward the cranes, binoculars raised in both hands; letters: h hair, s skin, z skin in shade, y lit cheek, b binoculars, c jacket, d jacket in shade, t trousers, u trousers in shade,
# e a soft eye, g shoes. 5 x 8 px.
WATCHER = {
    'look': ["..hh.",
             "bbyh.",
             ".zcc.",
             "..ccd",
             "..ccd",
             "..tu.",
             "..tu.",
             ".g.g."],
    'rest': ["..hh.",
             ".yeh.",
             "..sc.",
             "..ccd",
             "..ccd",
             "..tu.",
             "..tu.",
             ".g.g."],
}
WEAR = dict(h=('sk_fur', 1.8), e=('sk_skin', 3.8), s=('sk_skin', 6.2), z=('sk_skin', 4.6), y=('sk_skin', 7.6), b=('sk_steel', 0.8), c=('sk_orange', 4.8), d=('sk_orange', 3.0), t=('sk_denim', 2.2), u=('sk_denim', 1.2),
            g=('sk_timber', 1.4))


def watcher(T, x, foot, p, rest):
    pose = 'rest' if rest[0] <= p < rest[1] else 'look'
    T.sprite(WATCHER[pose], x, foot, WEAR)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 2.5), (8, 3.25), (18, 4.5), (27, 5.75), (33, 7.0), (38, 8.25), (41, 9.0)],
        glow=(4, 41, 20, 1.0, 0.5),
        horizon=41,
        wall=((-1, 2.4), (8, 2.6), (15, 2.2), (18, 1.4), (21, 2.0), (30, 2.4), (37, 1.8), (42, 1.0), (46, 0.5)),
        point=(55, 59),
        edge=((0, 58), (14, 57.6), (30, 58.2), (46, 58.6), (63, 59.4)),
        spit=(((42, 50.6), (48, 49.6), (56, 48.8), (64, 48.4)), 51),
        band=(2, 40),
        watcher=(50, 49), rest=(18, 26),
        standers=((20, 53, 7, False, ((4, 10),)), (29, 51, 7, True, ()), (36, 53, 7, False, ((20, 27),)), (24, 47, 5, True, ((12, 18),))),
        lines=(
            # the near line: specks far up on the right to large birds over the lake; it lands
            dict(per=1, places=((70, 1, '0'), (64, 3, '1'), (60, 5, '1'), (55, 8, '2'), (50, 10, 'xs'), (44, 12, 's'), (36, 14, 'm'), (21, 20, 'l'), (11, 33, 'cup')),
                 land=((0.0, 11, 38, 'cup'), (0.30, 10, 54, 'cup'), (0.36, 10, 54, 'touch'), (0.44, 10, 54, 'fold'), (0.54, 9, 54, 'stand'), (0.62, 8, 54, 'walk'), (1.0, -9, 54, 'walk'))),
            # the far line: from the right edge down and away toward the far shallows, shrinking into the resting band
            dict(per=2, places=((70, 17, 's'), (62, 20, 's'), (54, 24, 'xs'), (47, 27, 'xs'), (41, 30, '2'), (36, 32, '2'), (31, 34, '2'), (27, 36, '1'), (24, 38, '1'), (21, 40, '0'))),
            # specks high across the top, thinning into the violet
            dict(per=2, places=((68, 3, '0'), (62, 2, '1'), (56, 3, '1'), (49, 4, '1'), (43, 5, '1'), (37, 6, '1'), (30, 8, '1'), (24, 9, '1'), (17, 11, '1'), (11, 12, '0'))),
        ),
    ),
}
PLAN[False] = dict(
    sky=[(0, 2.0), (4, 2.5), (25, 3.25), (30, 5.0), (38, 6.75), (42, 8.0), (45, 9.0)],
    glow=(4, 45, 18, 1.0, 0.4),
    horizon=45,
    wall=((-1, 2.0), (8, 2.2), (15, 1.8), (18, 1.2), (21, 1.8), (30, 2.0), (37, 1.5), (42, 0.8), (46, 0.4)),
    point=(56, 60),
    edge=((0, 60), (14, 59.6), (30, 60.0), (46, 60.4), (63, 61.0)),
    spit=(((44, 53.6), (50, 52.6), (58, 51.8), (64, 51.4)), 54),
    band=(2, 40),
    watcher=(51, 52), rest=(18, 26),
    standers=((24, 57, 7, False, ((4, 10),)), (33, 55, 7, True, ()), (27, 50, 5, False, ((20, 27),))),
    lines=(
        dict(per=1, places=((61, -3, '0'), (60, 1, '1'), (59, 5, '1'), (58, 10, '2'), (58, 16, 'xs'), (58, 22, 'xs'), (59, 31, 's'), (51, 33, 'm'), (31, 35, 'l'), (13, 34, 'cup')),
             land=((0.0, 13, 39, 'cup'), (0.30, 15, 57, 'cup'), (0.36, 15, 57, 'touch'), (0.44, 15, 57, 'fold'), (0.54, 14, 57, 'stand'), (0.62, 13, 57, 'walk'), (1.0, -9, 57, 'walk'))),
        dict(per=2, places=((-3, 3, '0'), (2, 6, '1'), (4, 10, '2'), (3, 14, '2'), (5, 19, 'xs'), (4, 24, '2'), (5, 29, '2'), (4, 33, '1'), (5, 37, '1'), (5, 40, '0'))),
    ),
)


def edge_rows(pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return np.floor(np.interp(np.arange(N), xs, ys) + 0.5).astype(int)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    H = P['horizon']
    sky(T, P['sky'], P['glow'])
    far_shore(T, H, P['wall'], P['point'])
    edge = edge_rows(P['edge'])
    lake(T, P['sky'], P['glow'], H, edge)
    beach(T, edge)
    spit(T, *P['spit'])
    resting_band(T, H, P['band'])
    uncross(T)                                                          # sky, shore, water and beach stand still, so this is safe here
    standers(T, P['standers'], p)
    for line in P['lines']:
        line_cranes(T, line, p)
    x, foot = P['watcher']
    watcher(T, x, foot, p, P['rest'])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'crane lines')


if __name__ == '__main__':
    stops = PLAN[False]['sky']
    skies = {'dusk lake': [(y, hexc(colours('sk_dusk', whole(np.interp(y, [r for r, _ in stops], [v for _, v in stops]), 4)))) for y in range(0, 30)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
