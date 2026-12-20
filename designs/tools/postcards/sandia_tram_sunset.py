"""sandia-tram-sunset: the Sandia Peak Tramway at sunset, its car climbing two cables up the west face of the Sandia Mountains above Albuquerque.

The picture. We stand on the mesa west of the city and look east. The range's long west face fills the middle of the panel: granite cliffs cut by canyons
and fluted gullies, lit watermelon pink and coral by the low sun behind us, with spires standing in the heads of the canyons. Dark spruce and fir line the
crest, the gully floors and the gentler ledges. Above the crest the sky goes from rose at the range to deep blue violet at the top. Below the face lie the
foothills and then the dark plain of the city, where warm lights are scattered along streets with patches of dark between them.

The tram. Two track cables, one above the other, run from the lower terminal on the foothills (left) over one lattice tower on a ridge, then make the long
span to the top terminal on the crest (off the right edge in the art; the top station stands in the right side column on the face). The cables sag under
their weight and never cross each other or the tower; the tower's head is three pixels wide and both cables pass through it. The car is plain cream, with
no name or logo: a cabin with a long window and a door's window, hung by a short hanger from its carriage, a dark block that rides on both cables.

The story, over one loop. The car climbs the whole visible run of the line in 27 poses, then is out of sight in the terminals for 5. At frame 0 it is high in
the long span. The valley's shadow, cast by the land to the west as the sun sinks, climbs the foot of the face for 25 poses and sinks back over 6. The city's lights
come on one by one in the first half of the loop and stay steady (no twinkle); the newest go out again as the shadow sinks, so the loop joins.

The face. The clock and date sit on the sky at rows 6 and 18, with no box, in the series' light pair. The sky behind them stays at nm_sandia_sky step 4.6
or less, where the pair keeps its contrast (asserted below). The face looks from further back and lower, so the crest is at row 26, below the date, and
nothing in x 10-54 above row 28 changes. The top station stands in the right side column.

Scale. The range is a height field in kilometres: the foot at about 14 km from us and 2.0 km up, the crest at about 17.5 km and 3.2 km up, the canyons
cut back into the face up to 0.6 km deep. The camera is a pinhole 2.3 km above the sea (f 483 px a km at 1 km in the art, 380 on the face). The tram is
placed in the same world and projected; the car, carriage, hanger and tower are drawn far larger than they would be at this distance (the car would be
under a pixel), so they read. The second cable is the first moved down three rows on screen.

Ramps added: nm_sandia_sky (the sky over the range), nm_sandia_rock (the west face's granite in the last sun), nm_sandia_forest (spruce and fir),
nm_sandia_valley (the dark plain of the city), nm_sandia_car (the car's cream paint).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sandia-tram-sunset'
FRAMES, SPEED = 48, 200
META = {"title": "Sandia Tram", "category": "nature",
        "description": "A tram car climbs its two cables up the steep west face of the Sandia Mountains as the granite glows watermelon pink at sunset, and the lights of Albuquerque come on below. "
                       "#newmexico #mountains #pixelart"}
# the series' text pairs: dark for pale turquoise skies, light for dusk, lamplight and night
TEXT = ('#0B1640', '#4E1430')
TEXT_LIGHT = ('#FFF6EC', '#FFD08A')

pk.register_ramps({
    # ---- skies
    # turquoise day sky: deep cobalt (0-2), turquoise blue (3-5), pale turquoise (6-8), warm haze (9-10)
    'nm_day': pk.make_ramp(['#123C8C', '#1E64B0', '#2E92C8', '#62BED8', '#A8DEE4', '#EEF4E6']),
    # high-desert blue, deeper and clearer at altitude: ink blue (0-2), cobalt (3-5), blue (6-8), pale (9-10)
    'nm_desert_blue': pk.make_ramp(['#0C1A5C', '#14308A', '#2250B4', '#3E78D0', '#7EA8E2', '#D4E4F4']),
    # sunset: violet (0-2), rose (3-5), coral (6-8), gold (9-10)
    'nm_sunset': pk.make_ramp(['#2A1E5E', '#5E3478', '#B44E7A', '#EE7A5A', '#FFB45A', '#FFE6A0']),
    # deep violet dusk to turquoise: indigo violet (0-2), violet blue (3-5), steel blue (6-7), turquoise (8-10)
    'nm_dusk': pk.make_ramp(['#140E34', '#2A1E5C', '#3E3C86', '#3C6C9E', '#4EA2AE', '#A6DCCC']),
    # clear cold night: ink (0-2), night violet blue (3-5), stars (8-10)
    'nm_night': pk.make_ramp(['#06061A', '#0E0E30', '#1C1C4C', '#363A72', '#8088BA', '#F2F0FF']),
    # far ranges: dark violet silhouette (0-2), mauve (3-6), pale haze (7-10)
    'nm_haze': pk.make_ramp(['#161430', '#2C2450', '#4E3E6E', '#7E6A8E', '#B8A6B6', '#ECE0E0']),
    # lamplight and lit windows: dim (0-3), amber (4-6), bright (7-10)
    'nm_lamp': pk.make_ramp(['#3A1C20', '#8A4220', '#D8862A', '#FFC04A', '#FFE498', '#FFFBE6']),
    # cavern dark: rock out of the lamps' reach (0-4), warm limestone where they fall (5-10)
    'nm_cavern': pk.make_ramp(['#0C0A12', '#1E1820', '#3A2E30', '#5E4A42', '#8C7058', '#C8A47E']),
    # ---- adobe, earth and shade
    # adobe pink: violet shade (0-2), rose brown (3-5), adobe pink in sun (6-8), pale (9-10)
    'nm_adobe': pk.make_ramp(['#2E1E36', '#5A3442', '#8E5450', '#C47E68', '#E6AA8A', '#F8DCC4']),
    # tan earth, dirt and sand: violet shade (0-2), brown (3-5), tan in sun (6-8), dust (9-10)
    'nm_tan': pk.make_ramp(['#2A2236', '#56404A', '#8A6A5A', '#B8946E', '#DCBE92', '#F6E6C8']),
    # cool shadow laid over sunlit walls and sand: deep violet (0-2), violet blue (3-6), lilac (7-10)
    'nm_shade': pk.make_ramp(['#141230', '#262250', '#3E386E', '#5E5688', '#8A7EA6', '#BDB0C8']),
    # ---- plants
    # cottonwood gold: olive shade (0-2), ochre (3-4), gold (5-7), lemon lit (8-10)
    'nm_cottonwood': pk.make_ramp(['#2E2620', '#6A5020', '#B88A18', '#ECBE24', '#FFE070', '#FFF6C8']),
    # juniper and pinon, dark blue green
    'nm_juniper': pk.make_ramp(['#0C1618', '#16282A', '#24403A', '#3A5C48', '#62845E', '#A8BE94']),
    # sagebrush and chamisa leaves, grey green
    'nm_sage': pk.make_ramp(['#1E2430', '#3A4648', '#5E6E62', '#86967E', '#B2BEA0', '#E0E6CC']),
    # yucca leaves (0-7) and its cream flower stalk (8-10)
    'nm_yucca': pk.make_ramp(['#14201E', '#24402E', '#3E6438', '#6A8A44', '#A8B86A', '#E8EAB8']),
    # grass gold and a field at dusk: blue violet shade (0-2), olive brown (3-4), gold (5-7), straw (8-10)
    'nm_grass': pk.make_ramp(['#1A1A30', '#3A3436', '#6E5E3A', '#A88E48', '#D6BC6E', '#F4E6B0']),
    # ---- rock
    # gypsum white: blue lilac shade (0-3), lilac white (4-6), white (7-10)
    'nm_gypsum': pk.make_ramp(['#3A4074', '#6C74A6', '#A6AACC', '#D6D8E8', '#F4F2F0', '#FFFFFF']),
    # red rock bands: wine shade (0-2), brick (3-5), red orange lit (6-8), pale (9-10)
    'nm_red_rock': pk.make_ramp(['#2A1222', '#5E1E26', '#963428', '#C85A36', '#E8906A', '#F8C8A8']),
    # ochre and cream bands
    'nm_ochre': pk.make_ramp(['#2E2226', '#644630', '#A47A3A', '#D4AA52', '#EED08A', '#FAF0D0']),
    # grey granite
    'nm_granite': pk.make_ramp(['#1A1C2C', '#383C50', '#62667A', '#9094A2', '#C0C2C8', '#EEEEEA']),
    # pink granite, watermelon at sunset
    'nm_granite_pink': pk.make_ramp(['#2A1A2C', '#56303E', '#8C5258', '#C07E7C', '#E4AEA6', '#F8DED6']),
    # black basalt of the gorge's rim
    'nm_basalt': pk.make_ramp(['#0A0A12', '#18181F', '#2A2A32', '#44424A', '#6E6A70', '#A8A2A2']),
    # ---- water
    # the Rio Grande: deep teal (0-2), green teal (3-5), sky in the water (6-8), foam (9-10)
    'nm_river': pk.make_ramp(['#0A1820', '#14303A', '#20505A', '#3A7680', '#7AAAB0', '#D4E8E4']),
    # ---- chile and paint
    'nm_red_chile': pk.make_ramp(['#2A0A1A', '#600E22', '#A01826', '#D42C24', '#F46A44', '#FFC4A0']),
    'nm_green_chile': pk.make_ramp(['#0E1E14', '#1C3A1C', '#2E5E22', '#4E8A2C', '#8EBC56', '#DCEEA8']),
    # turquoise paint on doors and window frames
    'nm_turquoise': pk.make_ramp(['#0E2A3A', '#145A66', '#1E8C8E', '#3CBCB0', '#8EE2D2', '#E6FAF2']),
    # ---- balloons: the burner's flame, and fabric dim at dusk (0-3) and lit from inside (5-10)
    'nm_flame': pk.make_ramp(['#3A0E1E', '#8A2A14', '#E0641A', '#FFA830', '#FFE07A', '#FFFCE8']),
    'nm_fabric_red': pk.make_ramp(['#1C0C26', '#481834', '#902434', '#E04A30', '#FF9A4C', '#FFE6A6']),
    'nm_fabric_gold': pk.make_ramp(['#241A2E', '#5A3E36', '#A87A2A', '#F2B828', '#FFE068', '#FFF8D0']),
    'nm_fabric_orange': pk.make_ramp(['#221228', '#5C2A30', '#B0501E', '#F68420', '#FFBC58', '#FFEDB8']),
    'nm_fabric_blue': pk.make_ramp(['#0C0E30', '#1A2460', '#2E4C9A', '#4A84D0', '#96C2EE', '#EEF6FF']),
    'nm_fabric_teal': pk.make_ramp(['#0A1A28', '#143E4C', '#1E7478', '#36AC9C', '#86DCC0', '#E8FAE6']),
    'nm_fabric_purple': pk.make_ramp(['#140C2C', '#2E1A52', '#5C2C86', '#9A4CB4', '#D492D8', '#FAE2F4']),
    'nm_fabric_green': pk.make_ramp(['#0C1A1E', '#1A3C2A', '#2E6A30', '#5AA43A', '#AAD866', '#F0FAC8']),
    'nm_fabric_white': pk.make_ramp(['#1E1C34', '#4A465E', '#868092', '#C8BEB6', '#F4E6CE', '#FFFCF0']),
    # wicker baskets and woven things
    'nm_wicker': pk.make_ramp(['#1A1218', '#3A2624', '#664430', '#966A44', '#C49C6C', '#EED4AC']),
    # ---- animals
    'nm_horse_grey': pk.make_ramp(['#1A1A26', '#3A3A48', '#62606E', '#908C96', '#C2BEC2', '#F0EEEA']),
    'nm_roadrunner': pk.make_ramp(['#1A1418', '#3C2C28', '#6A5040', '#9A7A5E', '#C8AC8C', '#F2E6D2']),
    'nm_elk': pk.make_ramp(['#1E1218', '#46281E', '#7A4628', '#A86E3E', '#D0A070', '#F0D8B4']),
    'nm_pronghorn': pk.make_ramp(['#2A1A1A', '#5E3A24', '#9C6630', '#CC9248', '#EAC48A', '#FAF2E4']),
    'nm_bighorn': pk.make_ramp(['#1E1A20', '#423832', '#6E5E4E', '#9A8870', '#C6B69C', '#EEE6D8']),
    # ---- people: skin, hair, cloth, steel
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'nm_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'nm_hair': pk.make_ramp(['#140C16', '#2E1C22', '#583428', '#8A5A38', '#C08E5A', '#EED4A6']),
    'nm_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'nm_cloth_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    'nm_cloth_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    'nm_cloth_green': pk.make_ramp(['#0E2A30', '#14503E', '#1E7A4A', '#46A85A', '#94D28A', '#E4F6D6']),
    'nm_cloth_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'nm_cloth_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    'nm_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
})
# this design's own ramps, for the Sandias at sunset
pk.register_ramps({
    # the sky over the range, looking east at sunset: deep blue violet (0-3), violet (4-6), the rose band above the crest (7-10)
    'nm_sandia_sky': pk.make_ramp(['#141036', '#221C52', '#33306E', '#544684', '#8C6496', '#C88EA4']),
    # the granite of the west face in the last sun: violet crease (0-2), wine rose (3-4), watermelon (5-7), coral peach (8-10)
    'nm_sandia_rock': pk.make_ramp(['#22162E', '#4A2242', '#84344E', '#C45460', '#EC8676', '#FFC6A8']),
    # spruce and fir on the crest and in the gullies: near black (0-2), dark green (3-5), crowns warmed by the low sun (6-10)
    'nm_sandia_forest': pk.make_ramp(['#0C1418', '#16242A', '#22363A', '#384A44', '#62604E', '#A07A66']),
    # the dark plain of the city at dusk, under the valley's shadow
    'nm_sandia_valley': pk.make_ramp(['#0A0A1C', '#141430', '#201E40', '#302A52', '#463A62', '#62527A']),
    # the tram car's plain cream paint, warm in the sun
    'nm_sandia_car': pk.make_ramp(['#1C1A30', '#443C54', '#7C6C84', '#BCA2A4', '#EED0BE', '#FFF4E6']),
})
FINE = ('nm_day', 'nm_desert_blue', 'nm_sunset', 'nm_dusk', 'nm_night', 'nm_haze', 'nm_river', 'nm_grass',
        'nm_sandia_sky', 'nm_sandia_valley')      # ramps laid in quarter steps; the others in half steps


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
    """Round tones to whole steps, so that shapes stay crisp."""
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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.__dict__.update(self.__dict__)
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def uncross(T, lum=12, rounds=4, keep=None):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. keep: a mask of pixels never changed."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = [(y, x) for y, x in zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))) if keep is None or not keep[y + 1, x]]
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


# ---- sky

def sky(T, stops, ramp='nm_dusk', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift)."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / r) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the range as a height field, in kilometres: X along the range (south to the right), Z eastward away from us, Y above sea level

XS = np.arange(N) + 0.0
# canyons cut back into the face: (X at the mouth, drift east per km, depth, half width, Z of the head under the crest)
CANYONS = [(-2.72, 0.05, 0.30, 0.22, 17.35), (-2.12, -0.04, 0.22, 0.17, 17.0), (-1.58, 0.06, 0.36, 0.26, 17.4), (-1.06, 0.03, 0.26, 0.19, 17.1),
           (-0.64, -0.05, 0.18, 0.14, 16.2), (-0.24, 0.08, 0.40, 0.25, 17.4), (0.34, 0.02, 0.24, 0.17, 17.15), (0.80, 0.07, 0.32, 0.22, 17.45), (1.28, -0.03, 0.22, 0.18, 17.0)]
# granite spires standing in the heads of canyons, against their dark floors: (index of the canyon, how far below its head in km, height, radius)
SPIRES = [(2, 0.5, 0.24, 0.04), (5, 0.42, 0.3, 0.045), (7, 0.62, 0.2, 0.035), (3, 0.5, 0.18, 0.035)]


def spire_at(i, below):
    c0, drift, d, w, head = CANYONS[i]
    z = head - below
    return c0 + drift * (z - 14.0) + 0.05 * np.sin(z * 2.3 + c0 * 5), z
A0, A1 = 2.02, 2.22          # the valley shadow's top, km above the sea: at frame 0, and at its highest


def crest_z(X):
    return 17.55 + 0.18 * np.sin(X * 1.7 + 0.6) + 0.1 * np.sin(X * 4.3 + 2.0)


def crest_y(X):
    return 3.18 + 0.08 * np.sin(X * 1.6 + 0.3) + 0.035 * np.sin(X * 4.1) + 0.03 * (vn(X * 6.0, 0 * X, 1.0, 3) - 0.5)


def foot_z(X):
    return 14.0 + 0.15 * np.sin(X * 2.3 + 1.1)


def terrain(X, Z):
    """The ground's height at (X, Z): the city's plain rising as a long slope to the foothills, the west face climbing ever steeper to the cliffs under the crest, the forested top
    behind it; canyons cut into the face, spires stand out of the cliffs."""
    zc, z0 = crest_z(X), foot_z(X)
    top = crest_y(X)
    s = (Z - z0) / (zc - z0)
    sc = np.clip(s, 0, 1)
    face = 2.0 + (top - 2.0) * (0.4 * sc + 0.6 * sc ** 6)
    beyond = top - 0.06 * np.clip(Z - zc, 0, None)
    plain = 1.6 + 0.4 * ease((Z - 11.0) / (z0 - 11.0)) ** 1.3
    Y = np.where(s > 1, beyond, np.where(s >= 0, face, plain))
    # the foothills: low rounded humps along the face's foot
    hum = vn(X * 9.0, Z * 6.0, 1.0, 5)
    Y = Y + 0.09 * np.clip(hum - 0.35, 0, None) * np.exp(-((Z - z0 + 0.1) / 0.35) ** 2)
    for c0, drift, d, w, head in CANYONS:
        c = c0 + drift * (Z - 14.0) + 0.05 * np.sin(Z * 2.3 + c0 * 5)
        depth = 1.5 * d * ease((head - Z) / 0.8) * ease((Z - 13.7) / 0.5)
        Y = Y - depth * np.clip(1 - np.abs(X - c) / w, 0, 1) ** 1.1
    # flutes down the cliffs and the steep upper face: narrow ribs and gullies of unlike width, running down the slope
    flute = 1 - np.abs(2 * vn(X * 9.0 + 0.6 * np.sin(Z * 3.0), Z * 1.4, 1.0, 9) - 1)
    fine = 1 - np.abs(2 * vn(X * 21.0 + 0.4 * np.sin(Z * 5.0), Z * 2.2, 1.0, 10) - 1)
    Y = Y + (0.06 * flute + 0.025 * fine) * ease((s - 0.25) / 0.4) * (s <= 1)
    for i, below, h, r in SPIRES:
        xs, zs = spire_at(i, below)
        Y = Y + h * np.exp(-((X - xs) / r) ** 2 - ((Z - zs) / (1.4 * r)) ** 2)
    Y = Y + 0.014 * (vn(X * 26.0, Z * 14.0, 1.0, 7) - 0.5) * (s > 0)
    return Y


SUN = np.array([0.45, 0.045, -0.89])
SUN = SUN / np.linalg.norm(SUN)


class View:
    """One pinhole camera on the west side of the city, high on the mesa: f px a km at 1 km, horizon on row h, the eye ye km above the sea, the axis on column cx."""

    def __init__(self, f, h, cx, ye):
        self.f, self.h, self.cx, self.ye = f, h, cx, ye

    def row(self, Y, Z):
        return self.h - self.f * (Y - self.ye) / Z

    def col(self, X, Z):
        return self.cx + self.f * X / Z

    def trace(self):
        """What each pixel sees: (X, Z) on the ground, nan for sky. The nearest ground that rises to each pixel's ray, column by column."""
        zs = np.arange(10.6, 19.6, 0.004)
        X = (XS[None, :] + 0.5 - self.cx) * zs[:, None] / self.f
        R = self.row(terrain(X, zs[:, None]), zs[:, None])
        cm = np.minimum.accumulate(R, axis=0)
        Zh = np.full((N, N), np.nan)
        for x in range(N):
            idx = np.searchsorted(-cm[:, x], -(XS + 0.5))
            Zh[:, x] = np.where(idx < len(zs), zs[np.minimum(idx, len(zs) - 1)], np.nan)
        Xh = (XX + 0.5 - self.cx) * Zh / self.f
        return Xh, Zh


def ground_light(X, Z):
    """Height, slope and light at ground points: (Y, steepness, sun on it 0..1, sky on it 0..1, in a cast shadow)."""
    e = 0.004
    Y = terrain(X, Z)
    gx = (terrain(X + e, Z) - terrain(X - e, Z)) / (2 * e)
    gz = (terrain(X, Z + e) - terrain(X, Z - e)) / (2 * e)
    n = np.stack([-gx, np.ones_like(gx), -gz])
    n = n / np.linalg.norm(n, axis=0)
    lam = np.clip(np.tensordot(SUN, n, 1), 0, 1)
    # a gully's floor, lower than the ground either side of it, takes less light (and holds the trees)
    hollow = np.clip(((terrain(X - 0.045, Z) + terrain(X + 0.045, Z)) / 2 - Y) * 30.0, 0, 1)
    lam = lam * (1 - 0.55 * hollow)
    cast = np.zeros(X.shape, bool)
    for t in np.arange(0.03, 1.6, 0.03):
        cast |= terrain(X + t * SUN[0], Z + t * SUN[2]) > Y + t * SUN[1] + 0.003
    return Y, np.hypot(gx, gz), lam, n[1], cast, hollow


def land(T, V):
    """Lay the ground: granite where it is steep, the forest on the crest's top and in patches over the gentler slopes, the foothills' decomposed granite with juniper, and the plain
    of the city. Returns (Y, kind, sunlit tones, shade tones) for the valley's shadow to choose between, kind 0 sky, 1 face, 2 foothills, 3 city."""
    X, Z = V.trace()
    ok = np.isfinite(Z)
    Xs, Zs = np.where(ok, X, 0.0), np.where(ok, Z, 15.0)
    Y, steep, lam, up, cast, hollow = ground_light(Xs, Zs)
    z0 = foot_z(Xs)
    kind = np.where(~ok, 0, np.where(Zs < z0 - 0.32, 3, np.where(Zs < z0 + 0.22, 2, 1)))
    trees = vn(Xs * 15.0, Zs * 9.0, 1.0, 11)
    rim = crest_y(Xs) - 0.1 + 0.08 * (trees - 0.5)
    forest = (kind == 1) & ((Y > rim) | ((hollow > 0.55) & (trees > 0.4)) | ((steep < 0.55) & (trees > 0.68)))
    shrub = (kind == 2) & (trees > 0.6)
    lit = np.where(cast, 0.0, lam)
    streak = vn(Xs * 40.0, Y * 7.0, 1.0, 13) - 0.5
    rock = (kind == 1) & ~forest
    T.put(rock, 'nm_sandia_rock', whole(2.9 + 6.4 * lit ** 1.1 + 0.6 * streak, 2))
    T.put(forest, 'nm_sandia_forest', whole(1.4 + 5.0 * lit + 0.4 * (trees - 0.5), 2))
    T.put((kind == 2) & ~shrub, 'nm_tan', whole(1.6 + 6.0 * lit, 2))
    T.put(shrub, 'nm_sandia_forest', whole(1.6 + 4.0 * lit, 2))
    # what each takes in the valley's shadow: violet shade lit only by the sky
    sh = Tones()
    sh.put(rock | ((kind == 2) & ~shrub), 'nm_shade', whole(1.2 + 2.2 * up + 0.4 * streak, 2))
    sh.put(forest | shrub, 'nm_sandia_forest', whole(0.9 + 0.8 * up, 2))
    # the city's plain: a little lighter far off by the foothills, where the dusk haze lies
    far = np.clip((Zs - 11.0) / 2.6, 0, 1)
    T.put(kind == 3, 'nm_sandia_valley', whole(1.0 + 2.6 * far ** 1.5 + 0.4 * (vn(XX / 4, YY / 2, 1.0, 43) - 0.5), 4))
    return Y, kind, Zs, sh


# ---- the city's lights

def city_lights(T, P, Z):
    """The city's lights on the long slope below the foothills: thick far off and thinning toward us, in loose rows along the cross streets with houses between, neighbourhoods with
    dark gaps (parks, arroyos, the open ground round the lower terminal), none touching another, not even at a corner; dim ones more than bright. In a fixed order: (x, row, step)."""
    city = T.isa('nm_sandia_valley')
    street = ((Z - 11.0) / 0.4) % 1.0 < 0.22
    out = []
    taken = np.zeros((N + 2, N + 2), bool)
    for i in range(P['tries']):
        x, y = int(64 * _hash(float(i), 1.0, 61)), int(64 * _hash(float(i), 2.0, 61))
        if not city[y, x] or taken[y:y + 3, x:x + 3].any():
            continue
        if any(abs(x - ax) <= aw and ay0 <= y <= ay1 for ax, aw, ay0, ay1 in P['dark']):
            continue
        far = np.clip((Z[y, x] - 11.0) / 2.6, 0, 1)
        patch = ease((vn(x * 0.8, y * 1.6, 5.0, 63) - 0.28) / 0.35)
        dens = (0.25 + 0.5 * far) * (0.1 + 0.9 * patch) * (1.0 if street[y, x] else 0.45)
        if _hash(float(i), 3.0, 61) > dens:
            continue
        taken[y + 1, x + 1] = True
        r = _hash(float(i), 4.0, 61)
        out.append((x, y, 2.8 + 1.4 * (1 - far) + 4.6 * r ** 2.6))
    return out


def carpet(T):
    """The city's glow seen as grain between its lights: faint pixels a step or so above the plain, never bright enough to read as lights."""
    on = T.isa('nm_sandia_valley') & (_hash(XX, YY, 67) < 0.16)
    T.put(on, 'nm_sandia_valley', whole(T.step + 1.0 + 0.8 * _hash(XX, YY, 69), 4))


# ---- the tram: two track cables over two towers, one car

# the line's supports: (X, Z, height above the ground in km): the lower terminal on the foothills, tower 1 on a low ridge, tower 2 on a granite spur, the upper terminal on the crest
LINE = [(-0.85, 14.05, 0.03), (0.2, 15.75, 0.44), (1.33, 17.62, 0.02)]
SAGS = [0.05, 0.09]             # each span's sag under its own weight, km


def line_points(V, line):
    """The upper cable from the lower terminal to the crest: (col, row, Y, length along it in km) at fine steps, straight between supports with each span's sag."""
    out, run = [], 0.0
    sup = [(x, z, terrain(np.array(x), np.array(z)) + h) for x, z, h in line]
    for (x0, z0, y0), (x1, z1, y1), sag in zip(sup[:-1], sup[1:], SAGS):
        L = float(np.sqrt((x1 - x0) ** 2 + (z1 - z0) ** 2 + (y1 - y0) ** 2))
        for u in np.linspace(0, 1, 160, endpoint=False):
            X, Z, Y = x0 + (x1 - x0) * u, z0 + (z1 - z0) * u, y0 + (y1 - y0) * u - sag * 4 * u * (1 - u)
            out.append((V.col(X, Z), V.row(Y, Z), float(Y), run + L * u))
        run += L
    x, z, y = sup[-1]
    out.append((V.col(x, z), V.row(y, z), float(y), run))
    return np.array(out)


def rope_y(P, x, which=0):
    """The row of a cable at column x (an array); which 0 the upper cable, 1 the lower; nan beyond its ends."""
    c = P['line']
    return np.interp(np.asarray(x, float), c[:, 0], c[:, 1], left=np.nan, right=np.nan) + P['gap'] * which


def rope_mask(P, which):
    """The pixels of one cable: one pixel in each column at the cable's row through the column's middle, and where it climbs more than a row a column, the rows between, so the
    line stays one pixel thin and unbroken."""
    on = np.zeros((N, N), bool)
    ys = rope_y(P, XS + 0.5, which)
    for x in range(N):
        if np.isnan(ys[x]):
            continue
        y = int(round(ys[x] - 0.5))
        lo = y
        if x + 1 < N and not np.isnan(ys[x + 1]):
            lo = min(y, int(round(ys[x + 1] - 0.5)) + 1)
        for yy in range(lo, y + 1):
            if 0 <= yy < N:
                on[yy, x] = True
    return on


def ropes(T, P):
    """Both cables in steel: dark over the lit granite, a paler line catching the sky where they cross the shade, the woods and the plain."""
    for w in (0, 1):
        on = rope_mask(P, w)
        dark = T.isa('nm_shade', 'nm_sandia_forest', 'nm_sandia_valley', 'nm_lamp') | (T.step < 3.0)
        T.put(on, 'nm_steel', np.where(dark, 5.0, 1.6) + 0.3 * w)


def steel_over(T, x, y):
    """Steel that stands out from what is behind it: dark over the lit granite, pale over shade, woods, the plain and the sky."""
    if 0 <= x < N and 0 <= y < N and T.isa('nm_sandia_rock')[y, x] and T.step[y, x] >= 4.0:
        return 1.2
    return 6.6


def tower(T, P, x, foot, sun):
    """A lattice tower on a ridge between two canyons: a head three pixels wide whose top row carries the upper cable and whose sides the lower cable meets, and under it a
    body that is one pixel wide below the head and spreads to three and then five at its foot, alike on both sides, its middle a step darker; it stands on a concrete footing
    seven wide on the ridge, whose sunlit crest runs on down the face below it. Galvanised steel, pale where the last sun catches it (sun 0..1), darker on its left. No pixel of it rises above the upper cable."""
    ya, yb = rope_y(P, np.array([x + 0.5]))[0], rope_y(P, np.array([x + 0.5]), 1)[0]
    top, hb = int(round(ya - 0.5)), int(round(yb - 0.5))
    lit = 3.0 + 3.6 * sun
    for y in range(top, hb + 2):
        for xx in (x - 1, x, x + 1):
            T.dot(xx, y, 'nm_granite', lit + 0.8 * (xx == x + 1) - 1.4 * (xx == x - 1))
    n = foot - (hb + 2)
    for j, y in enumerate(range(hb + 2, foot + 1)):
        t = j / max(1, n)
        half = 0 if t < 0.4 else (1 if t < 0.8 else 2)
        for xx in range(x - half, x + half + 1):
            if half == 2 and xx == x:
                continue
            edge = abs(xx - x) == half
            T.dot(xx, y, 'nm_granite', lit + (0.8 if xx > x else -1.4 if xx < x else 0) * edge - (1.2 if half and not edge else 0))
    for xx in range(x - 3, x + 4):
        T.dot(xx, foot + 1, 'nm_granite', 1.6 + 1.6 * sun + 0.6 * (xx > x))
    for k in range(1, 7):
        for xx in (x - k // 2 - 1, x - k // 2):
            y = foot + 1 + k
            if not (0 <= xx < N and 0 <= y < N and T.isa('nm_sandia_rock')[y, xx]):
                continue
            T.dot(xx, y, 'nm_sandia_rock', 6.4 + 2.2 * sun - 0.35 * k - 0.8 * (xx == x - k // 2 - 1))


# the car, hung from its carriage: k the hanger and roof gear, c cream paint, d its shaded lower band, g a window pane, G a pane's top catching the sky, u the floor's underside
CAR_ART = ['..kkk..',
           '.ccccc.',
           'cGGGcGc',
           'cgggcgc',
           'ddddddd',
           '.uuuuu.']
def car_ink(sun):
    """The car's colours: sun 1 in the last sunlight (its front warm cream, its panes dark glass with a lit top), 0 in the valley's shadow."""
    return dict(k=('nm_steel', 6.4 - 5.0 * sun), c=('nm_sandia_car', 5.4 + 2.8 * sun), d=('nm_sandia_car', 3.8 + 2.2 * sun), g=('nm_steel', 1.6 + 0.4 * sun),
                G=('nm_steel', 2.6 + 1.4 * sun), u=('nm_steel', 1.0 + 0.6 * sun))


def tram_car(T, P, xc, sun):
    """The carriage riding the lower cable at column xc, a hanger under it and the car hung from the hanger's foot: always the same height under the cable, drawn whole on whole
    pixels. Carriage, hanger and the car's roof gear share one steel, chosen to stand out from what is behind the hanger: dark over lit granite, pale over shade and the plain.
    The car's paint is lit only while the car itself is out of the valley's shadow."""
    yb = rope_y(P, np.array([xc + 0.5]), 1)[0]
    if np.isnan(yb):
        return
    yb = int(round(yb - 0.5))
    car = P['car']
    top = yb + 2 + P['hang']
    ink = steel_over(T, xc, yb + 2)
    mid = min(N - 1, top + len(car) // 2)
    if 0 <= xc < N and T.isa('nm_shade', 'nm_sandia_valley', 'nm_lamp')[mid, xc]:
        sun = 0.0
    for xx in (xc - 1, xc, xc + 1):
        for y in (yb - 1, yb, yb + 1):
            T.dot(xx, y, 'nm_steel', ink + 0.6 * (xx == xc + 1) - 0.4 * (xx == xc - 1))
    for y in range(yb + 2, top):
        T.dot(xc, y, 'nm_steel', ink)
    legend = car_ink(sun)
    legend['k'] = ('nm_steel', ink)
    T.sprite(car, xc - len(car[0]) // 2, top - 1 + len(car), legend)


def station(T, box, lit, windows):
    """A terminal on the line: a plain concrete block, flat roofed, warm grey where the sun reaches it (lit 1) or violet grey in the valley's shadow (lit 0), one band of lit windows
    (x0, x1, row). It hides the car docked inside."""
    x0, y0, x1, y1 = box
    on = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
    face = 2.4 + 2.8 * lit + 1.0 * lit * (XX > (x0 + x1) / 2)
    T.put(on, 'nm_granite', whole(face - 1.0 * (YY == y0), 2))
    T.put(on & (YY == y0 + 1), 'nm_granite', 3.2 + 3.2 * lit)
    wx0, wx1, wy = windows
    T.put((XX >= wx0) & (XX <= wx1) & (YY == wy), 'nm_lamp', 6.6)


# ---- the plan of each version

PLAN = {
    True: dict(view=(483.0, 35.4, 31.5, 2.3), line=LINE, gap=3.0, hang=2, car=CAR_ART,
               sky=[(0, 1.8), (4, 3.2), (8, 5.2), (12, 6.8)],
               tries=3200, dark=[(3, 5, 44, 63)], new=12),
    False: dict(view=(380.0, 47.5, 38.0, 2.3), line=LINE, gap=3.0, hang=2, car=CAR_ART,
                sky=[(0, 1.0), (12, 2.0), (22, 3.4), (26, 4.6), (29, 6.4)],
                tries=2400, dark=[(14, 5, 54, 63)], new=8),
}

RISE_TO, SINK = 25, 6          # the valley's shadow climbs for RISE_TO poses, then sinks back over SINK
MOVING = 27                    # the car is on the move this many poses a loop, out of sight the rest
Q0 = 18                        # where the car is along its run at frame 0: high in the long span


def shadow_alt(p):
    """The top of the valley's shadow at pose p (km above the sea): climbing slowly up the face's foot, then sinking back for the loop."""
    if p <= RISE_TO:
        return A0 + (A1 - A0) * p / RISE_TO
    return A1 - (A1 - A0) * (p - RISE_TO) / SINK


def car_at(P, p):
    """The car's column and height (km) at pose p, or None while it is out of sight in a terminal."""
    q = (p + Q0) % BEATS
    if q >= MOVING:
        return None
    c = P['line']
    run = c[-1, 3] * q / (MOVING - 1)
    return int(round(np.interp(run, c[:, 3], c[:, 0]))), float(np.interp(run, c[:, 3], c[:, 2]))


def light_level(i, p, new):
    """How far the i-th of the city's new lights is on at pose p: each comes on over three poses, one every two poses or so, and they go out again in turn while the shadow sinks."""
    on = 1 + (2 * i * 12) // new
    up = np.clip((p - on + 1) / 3.0, 0, 1)
    off = RISE_TO + i % 5
    down = np.clip(1 - (p - off) / 2.0, 0, 1) if p > off else 1.0
    return float(up * down)


_STILL = {}


def still(art):
    """Everything that stays put: sky, the range and the plain with their light and shade, the city's steady lights, the line's places."""
    if art not in _STILL:
        P = PLAN[art]
        V = View(*P['view'])
        P.setdefault('line_sup', P['line'])
        T = Tones()
        sky(T, P['sky'], ramp='nm_sandia_sky')
        Y, kind, Z, sh = land(T, V)
        carpet(T)
        L = city_lights(T, P, Z)
        n = P['new']
        pick = [int(round((i + 0.5) * len(L) / n)) for i in range(n)]
        for i, (x, y, st) in enumerate(L):
            if i not in pick:
                T.dot(x, y, 'nm_lamp', st)
        P['line'] = line_points(V, P['line'])
        P['towers'] = []
        for x, z, h in P['line_sup'][1:-1]:
            yg = terrain(np.array(x), np.array(z))
            P['towers'].append((int(round(V.col(x, z) - 0.5)), int(round(V.row(yg, z) - 0.5)), float(yg + h)))
        w, h = len(P['car'][0]), len(P['car'])
        c0, r0 = P['line'][0, 0], P['line'][0, 1]
        P['lower'] = dict(box=(int(c0) - w // 2 - 1, int(r0) - 1, int(c0) + w // 2 + 1, int(r0 + P['gap']) + P['hang'] + h + 2), lit=0.0, windows=(int(c0) - w // 2, int(c0), int(r0) + 2))
        c1, r1 = P['line'][-1, 0], P['line'][-1, 1]
        P['upper'] = dict(box=(int(c1) - 6, int(r1) - 4, int(c1) + 4, int(r1) + 1), lit=1.0, windows=(int(c1) - 5, int(c1) - 3, int(r1) - 2))
        T.Y, T.kind, T.sh = Y, kind, sh
        T.new = [L[i] for i in pick]
        _STILL[art] = T
    return _STILL[art]


def in_shadow(T, T0, a):
    """Lay the valley's shadow: every ground pixel below the shadow's top drops into its shade tones, a band half a step soft at the line (an altitude's contour on the mountain)."""
    ground = (T0.kind == 1) | (T0.kind == 2)
    full = ground & (T0.Y < a - 0.006)
    half = ground & (T0.Y >= a - 0.006) & (T0.Y < a + 0.006)
    for i, nm in enumerate(T0.sh.names):
        on = full & (T0.sh.name == i)
        T.put(on, nm, T0.sh.step)
    T.step = np.where(half, whole(0.62 * T.step + 0.3, 2), T.step)


def scene(art, p=0):
    P = PLAN[art]
    T0 = still(art)
    T = T0.copy()
    for i, (x, y, st) in enumerate(T0.new):
        lv = light_level(i, p, len(T0.new))
        if lv > 0.01:
            T.dot(x, y, 'nm_lamp', 1.0 + (st - 1.0) * lv)
    a = shadow_alt(p)
    in_shadow(T, T0, a)
    for x, foot, ytop in P['towers']:
        tower(T, P, x, foot, float(ytop > a + 0.03))
    ropes(T, P)
    at = car_at(P, p)
    if at is not None:
        xc, yc = at
        tram_car(T, P, xc, float(np.clip((yc - 0.03 - a) / 0.02, 0, 1)))
    station(T, **P['lower'])
    station(T, **P['upper'])
    uncross(T)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tram')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 54)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nm_sandia_sky', i / 10))) for t in TEXT_LIGHT for i in range(0, 47)) >= 4.55
    skies = {'sandia sunset': [(y, pk.shade('nm_sandia_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
