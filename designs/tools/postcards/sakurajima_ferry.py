"""sakurajima-ferry: three passengers at a ferry's rail watch dolphins in Kagoshima's bay while the volcano across the water puffs a small grey plume; Japan, held for 2029, on a 64x64 LED panel.

The picture. We stand on the open upper deck of a car ferry on a bright, breezy afternoon. An older woman in a straw hat and a girl lean on the rail at the left, a man at the right, and between them lies the blue bay. A second
ferry of the same invented line sails beside ours in the middle distance: cream decks, a tangerine hull, a teal funnel, a wheelhouse and a short mast at each end. Behind it stands Sakurajima, seen from the city's side: a long
northern foot, the highest summit with a worn double top, a saddle, and the lower southern summit that smokes. The slopes are ridges and gullies in slate, plum and rust, lit from the right, over green skirts, a wooded knoll, a dark
lava shore and a few small white houses.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The volcano puffs; the girl points and the others look up. Then the dolphins rise, one far ahead of the other ferry's bow, one near us and a third
after them, and everybody turns to them. A gust lifts the straw hat, the girl catches it, the three laugh, and the woman takes it back and puts it on.

How the loop closes. Each part of the plume leaves the crater, rises, leans on the wind, widens, thins and is gone within 18 poses, and the next puff is already growing before frame 0, which shows it full. Each dolphin
comes out of the water and goes back into it. The hat ends on the head it came from. The other ferry draws four pixels ahead of ours and falls back again, as two boats on one course do, so neither has to leave the picture and return.
The paler lanes on the water travel exactly one repeat, and the glints keep their places and only brighten and dim.

The face. The same view with the horizon five rows lower and the mountain at its true, flatter proportion, moved to the right: the summits stay below row 25 and the plume rises at columns 55-63, right of the clock. Behind the clock
and the date is plain, still sky.

Scale. A head is 8 rows for about 0.23 m, near 35 px a metre at the rail. The dolphins, 14 to 18 px for 2.5 m, swim some way off, the ferry, 30 px for about 56 m, farther. The mountain, 1117 m high and about 10 km wide, is 22 rows high in the
art, about three times as steep as in life, and 12 rows on the face, about one and a half times.

New here for the series: the ramps jp_slope, jp_rust, jp_skirt, jp_tangerine and jp_straw; the helpers `mountain` (ridges listed by their crests), `plume`, `waves`, `ferry`, `dolphins`, `sleeve`, `torso`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sakurajima-ferry'
FRAMES, SPEED = 48, 200
META = {"title": "Sakurajima", "category": "nature",
        "description": "The volcano Sakurajima puffs a small grey plume over Kagoshima's bay in Japan as a ferry crosses with dolphins ahead of it. Three passengers at a rail watch, a gust takes a straw hat and a child catches it. "
                       "#japan #volcano #dolphin #pixelart"}
# the series' text pairs: dark for pearl, day, dawn, mist and snow skies; light for dusk, night, dark sea and lamplit rooms
TEXT = ('#0B1A46', '#4C0C2C')
TEXT_LIGHT = ('#FFF7EC', '#FFDB96')

pk.register_ramps({
    # ---- skies
    # a pearl morning: slate blue (0-2), grey pearl (3-5), pearl rose (6-7), cream (9-10)
    'jp_pearl': pk.make_ramp(['#4E6080', '#7F91A8', '#B2B6C2', '#D8C8C8', '#EDD5CA', '#FBECDD']),
    # clear spring blue (1-4), pale at the horizon (7-9)
    'jp_day': pk.make_ramp(['#34669E', '#6098C6', '#90BCD8', '#BCD8DE', '#E2E5D8', '#FBF4E2']),
    # dawn: blue violet (0-2), lilac (3-4), rose (5-6), peach (8)
    'jp_dawn': pk.make_ramp(['#383E74', '#67669C', '#A08CB6', '#D6A9B4', '#F4C9AE', '#FFEAD0']),
    # gold hour: blue (0-2), mauve grey (4), apricot (6), gold (8)
    'jp_gold': pk.make_ramp(['#3A5088', '#7080A6', '#B0989E', '#E4B184', '#FAD08A', '#FFF0C6']),
    # dusk: blue violet (0-4), mauve (5-6), rose (8), peach (10)
    'jp_dusk': pk.make_ramp(['#181C4A', '#2C326E', '#544E90', '#94669C', '#D68A9A', '#F8C0A6']),
    # night over lamps: ink (0-2), blue (3-6), the last light (8-10)
    'jp_night': pk.make_ramp(['#0A1030', '#121C48', '#203060', '#364A7C', '#6474A0', '#B4B8CC']),
    # a sky full of snow: blue grey, never white
    'jp_snowsky': pk.make_ramp(['#44546E', '#6A7C94', '#92A2B4', '#B6C0CA', '#D8DCDC', '#F4F2EC']),
    # sunrise mist: violet blue in the folds, pearl, rose cream toward the sun
    'jp_mist': pk.make_ramp(['#565F82', '#868CAA', '#B6B0C2', '#DCCACC', '#F3DFD4', '#FFF6EA']),
    # ---- water
    # the moat: green-black (0-1), grey green (3-5), pearl (8-10)
    'jp_moat': pk.make_ramp(['#1A2E38', '#2C484C', '#486662', '#728A7E', '#AAB4A2', '#E2DECC']),
    # a night river with warm lamps: ink (0-2), blue (3-4), rose brown (5-6), amber (8)
    'jp_river': pk.make_ramp(['#0A1230', '#142448', '#2C3A5E', '#6E4E5C', '#D0884C', '#FFD890']),
    # the inland sea at gold hour
    'jp_sea': pk.make_ramp(['#1C3256', '#385472', '#6C7A88', '#B69884', '#EEBE84', '#FFEBBE']),
    # a bright breezy bay
    'jp_bay': pk.make_ramp(['#0E386E', '#1C609E', '#3A8EC2', '#74BAD6', '#B6DEE4', '#F2F8F0']),
    # the sea before dawn
    'jp_darksea': pk.make_ramp(['#060E26', '#0C1C3E', '#143058', '#204C74', '#3C7494', '#7CAABA']),
    # firefly squid: deep blue glow (0-2), blue (4-6), blue white (9-10)
    'jp_spark': pk.make_ramp(['#0A2862', '#0E50A2', '#1886DA', '#48BEF4', '#9CE8FC', '#EEFEFF']),
    # milky turquoise hot spring
    'jp_pool': pk.make_ramp(['#1E485A', '#346E7C', '#5C9A9C', '#90C0BA', '#C4DED6', '#F2F8F0']),
    # a garden pond
    'jp_pond': pk.make_ramp(['#12282E', '#22443E', '#44664E', '#7A9274', '#B4C2A4', '#E8E8D4']),
    # a cold quick stream
    'jp_stream': pk.make_ramp(['#14283C', '#26485A', '#4A727E', '#82A2A4', '#BED0C8', '#F0F4E8']),
    # ---- blossom
    # someiyoshino: violet shade (0-2), lilac (3-5), pale pink (6-8), nearly white (10)
    'jp_sakura': pk.make_ramp(['#4E4468', '#7A6A92', '#A690B0', '#D0B2C4', '#F0D4D8', '#FFF1EC']),
    'jp_bud': pk.make_ramp(['#481E3A', '#7E304E', '#B64E6C', '#DA7E92', '#F2B0B6', '#FEDFDC']),
    'jp_cherrybark': pk.make_ramp(['#1A1626', '#332838', '#55424A', '#7E665F', '#AC9082', '#DAC4B0']),
    # ---- plants
    'jp_rapeseed': pk.make_ramp(['#3A482C', '#6C7828', '#AC9C22', '#E6C228', '#FFE25C', '#FFF6B4']),
    # black pine: blue green
    'jp_pine': pk.make_ramp(['#0E2230', '#183A40', '#2A5648', '#4E7A54', '#8AA46A', '#CCD49C']),
    'jp_cedar': pk.make_ramp(['#122030', '#20383E', '#365242', '#5C7450', '#92A06E', '#CED0A4']),
    'jp_grass': pk.make_ramp(['#1A3438', '#32583E', '#5A8444', '#90AE54', '#C4D080', '#EEF0BE']),
    'jp_moss': pk.make_ramp(['#16302C', '#2C5032', '#507634', '#86A042', '#BCC86C', '#EAECB0']),
    # young leaves: copper (2-4) to fresh green (6-10)
    'jp_youngleaf': pk.make_ramp(['#382A30', '#6E4838', '#A06E46', '#B2A254', '#CED47E', '#F2F6C0']),
    # a cherry leaf in salt
    'jp_saltleaf': pk.make_ramp(['#14241E', '#26402C', '#42602F', '#6C823E', '#9CA660', '#D0D09A']),
    # ---- ground
    # castle and moat walls
    'jp_stone': pk.make_ramp(['#1E2638', '#3A4454', '#606872', '#8C908E', '#BCB8AA', '#E8E0CC']),
    'jp_paving': pk.make_ramp(['#282A3E', '#4A4C60', '#74747E', '#A09C98', '#CAC2B2', '#EEE6D2']),
    'jp_gravel': pk.make_ramp(['#3E3C4C', '#6A666E', '#989088', '#C0B5A2', '#DFD4BC', '#F8F0DC']),
    'jp_earth': pk.make_ramp(['#2A1E2E', '#503C40', '#806450', '#AE8E6A', '#D4B890', '#F4E4C4']),
    'jp_snow': pk.make_ramp(['#4A5C86', '#7C90B2', '#ACBCD0', '#D2DAE0', '#EEEBE6', '#FFFCF4']),
    # a volcano's bare rock
    'jp_rock': pk.make_ramp(['#1E1C30', '#3A3446', '#5E5460', '#8A7A7C', '#BCA69C', '#E8D6C4']),
    # ---- made things
    # white plaster: violet (0-2), lilac shade (3-5), pearl (6), cream in the light (8-10)
    'jp_plaster': pk.make_ramp(['#4C5078', '#7A7CA2', '#A8A4BE', '#D4C8CC', '#F5E7D6', '#FFF9EA']),
    # grey roof tiles
    'jp_tile': pk.make_ramp(['#182034', '#2E3A50', '#4E5C70', '#76838E', '#A6AEB0', '#D8D8CE']),
    # dark inn wood
    'jp_timber': pk.make_ramp(['#160F1E', '#2E2028', '#4E3632', '#785442', '#A87E5E', '#DCB88E']),
    # pale counter wood, bamboo
    'jp_wood': pk.make_ramp(['#3A2230', '#704840', '#A87652', '#D4A470', '#F0CC98', '#FFEECA']),
    # lit paper: lanterns and windows
    'jp_paper': pk.make_ramp(['#4C2C46', '#8E4E4C', '#D0884E', '#F8BC66', '#FFE2A2', '#FFF8E2']),
    'jp_lamp': pk.make_ramp(['#3E1E3C', '#823A3C', '#D07434', '#FAB048', '#FFDC88', '#FFF8DC']),
    # gas light, paler and greener than a lamp
    'jp_gaslamp': pk.make_ramp(['#3A2A48', '#7C5244', '#C48C3E', '#F2C85A', '#FFEA9E', '#FFFBE6']),
    'jp_steel': pk.make_ramp(['#1A2640', '#384A64', '#627890', '#94A6B0', '#C8D0CC', '#F4F0DE']),
    'jp_redrail': pk.make_ramp(['#2E0F26', '#5E1C2C', '#962E30', '#C4543E', '#E48E68', '#FACAA4']),
    'jp_rope': pk.make_ramp(['#3A2A34', '#6C5444', '#A0845A', '#CCB07C', '#E8D4A6', '#FAF0D2']),
    # the blue picnic sheet
    'jp_sheet': pk.make_ramp(['#142050', '#1E3C86', '#2E62B8', '#5C92D4', '#9CC2E4', '#E0F0F4']),
    'jp_steam': pk.make_ramp(['#4C5672', '#7E889E', '#AEB2BE', '#D4D0D0', '#F0E8DE', '#FFFBF2']),
    'jp_ash': pk.make_ramp(['#3A3A4E', '#5E5C70', '#888592', '#B2ACB0', '#D6CEC8', '#F2EAE0']),
    'jp_paint_red': pk.make_ramp(['#3A1030', '#781C32', '#B83032', '#E45242', '#FB9270', '#FFD6BA']),
    'jp_paint_yellow': pk.make_ramp(['#4E2E3A', '#98622E', '#DC9E2E', '#FCCC4A', '#FFE890', '#FFF9D6']),
    'jp_paint_blue': pk.make_ramp(['#161E4C', '#243E7C', '#3A68AC', '#6A98C8', '#A8C8DC', '#EAF0E8']),
    'jp_paint_green': pk.make_ramp(['#0E2A36', '#18543F', '#307E4C', '#62A85C', '#A8D088', '#E8F4CC']),
    'jp_paint_cream': pk.make_ramp(['#4C4464', '#867A90', '#C0AE9E', '#EAD6B0', '#FDEECA', '#FFFBE8']),
    # ---- food
    'jp_mochi': pk.make_ramp(['#6A3458', '#A45A7A', '#D48A9E', '#F0B4BA', '#FCD8D4', '#FFF4EE']),
    'jp_bean': pk.make_ramp(['#1E0C1C', '#421A28', '#6E3034', '#9C5248', '#C88468', '#F0C09C']),
    'jp_broth': pk.make_ramp(['#381A24', '#6E3A28', '#A8662E', '#D69A48', '#F2CA7C', '#FFEEC0']),
    # ---- living things
    'jp_deer': pk.make_ramp(['#2A1A26', '#583A32', '#8E6040', '#BC8E5C', '#E0BC88', '#FAEAC8']),
    'jp_macaque': pk.make_ramp(['#2A2430', '#524848', '#80736A', '#AE9F8A', '#D6CAB0', '#F6EED8']),
    'jp_monkeyface': pk.make_ramp(['#3E1A28', '#743A3C', '#A85E52', '#CC8670', '#E8B096', '#FADCC4']),
    'jp_swallow': pk.make_ramp(['#0C1230', '#1A2650', '#34467A', '#6C7CA0', '#B4B8C0', '#F4EADA']),
    'jp_heron': pk.make_ramp(['#161C32', '#323E5A', '#5A6C84', '#8A9AA6', '#C4CAC4', '#FAF2DE']),
    'jp_skylark': pk.make_ramp(['#2A2028', '#54423A', '#86694E', '#B4966E', '#DCC49A', '#F8ECCE']),
    'jp_dolphin': pk.make_ramp(['#1E283E', '#3A4C62', '#5E7484', '#8E9EA2', '#C6C6BC', '#F4E8D2']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'jp_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'jp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B2A49C', '#ECE6E0']),
    'jp_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'jp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'jp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'jp_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'jp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'jp_cloth_blue': pk.make_ramp(['#141A46', '#22356E', '#345A9C', '#6088BE', '#9CB8D6', '#E2ECEE']),
    'jp_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'jp_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    # ---- new for this design: a volcano's worn slopes in the afternoon sun, its rust, its green skirt in the haze, and the invented ferry's paint
    'jp_slope': pk.make_ramp(['#2C2848', '#463C60', '#69587A', '#94798A', '#C0A096', '#E6D0B6']),
    'jp_rust': pk.make_ramp(['#38223E', '#603650', '#905056', '#B8705E', '#DA9E7C', '#F2D0AC']),
    'jp_skirt': pk.make_ramp(['#17323E', '#27504A', '#446E4E', '#6E9258', '#A4B66E', '#DADCA6']),
    'jp_tangerine': pk.make_ramp(['#4A1C34', '#8E3632', '#D25E30', '#F48A44', '#FFB87A', '#FFE2BC']),
    'jp_straw': pk.make_ramp(['#5A3A3C', '#967048', '#C89E58', '#EAC87C', '#FBE4A8', '#FFF6D8']),
})
FINE = ('jp_pearl', 'jp_day', 'jp_dawn', 'jp_gold', 'jp_dusk', 'jp_night', 'jp_snowsky', 'jp_mist', 'jp_moat', 'jp_river', 'jp_sea', 'jp_bay', 'jp_darksea', 'jp_spark', 'jp_pool', 'jp_pond', 'jp_stream', 'jp_snow',
        'jp_steam', 'jp_ash')   # quarter steps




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




# ---- where things stand in each version

# hz: the first row of the far water; ship: the ferry's waterline; rail: the handrail's row; vent: the smoking summit's column and row
PLAN = {
    True: dict(hz=33, ship=35, rail=53, vent=(41, 15.8), sky=[(0, 1.8), (10, 2.4), (22, 3.6), (33, 5.0)], gulls=((3, 10), (14, 3)), left=0),
    False: dict(hz=38, ship=40, rail=57, vent=(57.5, 28.4), sky=[(0, 1.95), (24, 2.0), (31, 2.7), (38, 4.2)], gulls=((0, 15),), left=55),
}

# the skyline from the city's side: the long northern foot, the highest summit with its broken double top, the saddle, the smoking southern summit, the southern slope
LINE = {
    True: [(-6, 31), (0, 29.6), (5, 27.4), (10, 24.4), (15, 20.6), (19, 17), (22.5, 13.6), (24.5, 12.4), (26, 11.4), (27.6, 12.4), (29.4, 11.6), (31.4, 12), (33, 13.8), (35.4, 13.4), (38, 14.8), (41, 15.4), (43, 14.6),
           (45, 13.2), (46.6, 13.4), (48.4, 15.4), (51.4, 18), (55, 20.8), (59, 23.4), (63, 25.4), (70, 28)],
    False: [(-4, 37.4), (4, 36.4), (10, 35.6), (17, 34.4), (24, 32.6), (30, 30.8), (35, 29), (38, 27.6), (40.5, 26.4), (42, 26), (43.4, 26.8), (45, 26.2), (47, 27), (49, 28.4), (51, 27.9), (54, 28.4), (57, 28.6),
            (59, 27.7), (61, 27.4), (63, 28.6), (68, 31)],
}
# the ridges: the column and row where each leaves the skyline or starts below it, the columns its foot has moved when it reaches the sea, and how proud it stands
RIDGES = {
    True: [(2, 28.6, -8, .8), (11, 23.6, -7, .9), (14.5, 25.5, -3, .5), (18.6, 17.4, -8, .9), (20.5, 21.5, -4, .6), (25.6, 11.4, -8, 1), (26.6, 20.5, -4, .6), (29.6, 11.6, 0, 1), (32.4, 12.6, 3, .7), (36, 13.4, 3, .9), (39, 20, 3, .6), (42, 15, 3, .7),
           (45.4, 13.2, -1, 1), (47.4, 19, 5, .6), (49.4, 16.4, 11, 1), (54, 22, 8, .6), (58.6, 23.2, 13, .9)],
    False: [(5, 36.2, -7, .7), (17, 34.4, -8, .8), (26, 32, -7, .8), (34, 29.3, -8, .9), (41, 26.2, -8, 1), (41.6, 31, -3, .6), (45, 26.2, 1, 1), (50.6, 28, 4, .9), (54, 31, 2, .5), (60, 27.4, 0, 1), (62, 29, 8, .8)],
}


def mountain(T, art):
    """The volcano, ridge by ridge: each ridge runs down from the skyline and spreads; the sun stands to the right, so what lies right of a ridge's crest is lit and what lies left of the next one is in shade."""
    hz = PLAN[art]['hz']
    line = curve(LINE[art], XX + 0.5)
    on = (YY + 0.5 >= line) & (YY < hz)
    pos = np.full((N, N, len(RIDGES[art])), 1e6)
    for i, (xs, ys, xf, _) in enumerate(RIDGES[art]):
        t = np.clip((YY + 0.5 - ys) / (hz - ys), 0, 1)
        x = xs + xf * t ** 0.9 + 3.0 * (vn(YY / 4.4, 0 * YY + i * 9.1, 1.0, 11) - 0.5) * np.minimum(t * 5, 1)
        pos[..., i] = np.where(YY + 0.5 >= ys - 0.6, x, 1e6)
    proud = np.array([r[3] for r in RIDGES[art]])
    d = XX[..., None] + 0.5 - pos
    left = np.where((d >= 0) & (pos < 1e5), d, 1e5)                # how far right of the nearest crest on the left
    right = np.where((d < 0) & (pos < 1e5), -d, 1e5)
    a, ia = left.min(-1), left.argmin(-1)
    b = right.min(-1)
    u = np.where(a > 1e4, 0.75, np.where(b > 1e4, np.clip(a / 9, 0, 1), a / np.maximum(a + b, 0.1)))
    k = proud[ia]
    deep = (YY + 0.5 - line) / np.maximum(hz - line, 1)             # 0 at the skyline, 1 at the sea
    # a lit flank, a shoulder and a shaded one, their widths changing down the slope, with short side spurs that cut the shade
    w = vn(XX / 6.0, YY / 4.0, 1.0, 12) - 0.5
    st = np.where(u < 0.46 + 0.5 * w, 5.9 + 0.5 * k, np.where(u < 0.68 + 0.4 * w, 4.7, 3.7 - 0.3 * k))
    spur = vn((XX + 0.8 * YY) / 2.6, (YY - 0.5 * XX) / 5.0, 1.0, 19)
    st = np.where((spur > 0.66) & (u >= 0.5), st + 1.0, np.where((spur < 0.27) & (u < 0.5), st - 1.0, st))
    st = 4.9 + 0.86 * (st - 4.9) - 0.3 * deep
    T.put(on, 'jp_slope', whole(st, 2))
    warm = vn(XX / 4.4 + 0.12 * YY, YY / 7.5, 1.0, 13)
    T.put(on & (warm + 0.22 * w > 0.54) & (deep < 0.74) & (deep > 0.05), 'jp_rust', whole(st - 0.1, 2))
    # the green skirt climbs the lower slopes, higher along the crests than in the gullies
    edge = (0.60 if art else 0.52) + 0.16 * (vn(XX / 4.0, 0 * YY, 1.0, 14) - 0.5) + 0.10 * (u - 0.4)
    g = on & (deep > edge)
    T.put(g, 'jp_skirt', whole(np.clip(st - 1.0 + 1.2 * (vn(XX / 2.1, YY / 1.3, 1.0, 15) - 0.5), 1.6, 6.4), 2))
    # a low wooded knoll before the mountain, the shore, and a few small white houses at unlike gaps
    kx, kr, kh = (29, 12, 4.6) if art else (22, 12, 2.6)
    knoll = (YY < hz) & (YY + 0.5 >= hz - kh * np.clip(1 - ((XX - kx) / kr) ** 2, 0, 1) - 0.8 * (vn(XX / 2.0, 0 * XX, 1.0, 16) - 0.4) - 0.6)
    T.put(knoll, 'jp_skirt', whole(2.4 + 1.6 * vn(XX / 2.0, YY / 1.2, 1.0, 17) + 0.05 * (XX - kx), 2))
    T.put((YY == hz - 1) & (vn(XX / 5.0, 0 * XX, 1.0, 18) > 0.35), 'jp_slope', 1.6)
    homes = ((44, 0, 2), (47, 1, 1), (50, 0, 1), (54, 1, 2), (59, 0, 1), (12, 0, 1), (8, 0, 2)) if art else ((36, 0, 2), (39, 1, 1), (43, 0, 1), (48, 0, 2), (53, 1, 1), (8, 0, 1))
    for x, up, w in homes:
        T.put(box(x, hz - 2 - up, x + w - 1, hz - 2 - up), 'jp_plaster', 7.6)
    return on


# ---- the plume

PUFFS = [(21 + 0.5 * i, 0.5 * np.sin(2.1 * i) + 0.3 * np.sin(5.3 * i), 0.72 + 0.4 * np.sin(np.pi * min((i + 5) / 34, 1)) + 0.12 * np.sin(3.7 * i)) for i in range(29)]     # the pose each leaves the crater, its sidestep and size
LIFE = 18


def plume(im, art, p):
    """One small puff a loop: pale grey rounds that leave the crater one after another, rise a little, lean on the wind, widen, thin and are gone before the next. Mixed over the sky in four strengths, along one ramp."""
    vx, vy = PLAN[art]['vent']
    f, light = np.zeros((N, N)), np.zeros((N, N))
    for go, side, size in PUFFS:
        a = (p - go) % BEATS
        if a >= LIFE:
            continue
        up = (10.5 if art else 12.5) * (1 - np.exp(-(a + 0.2) / 4.6))
        x = vx + 0.25 * a + (0.052 if art else 0.02) * a * a + side
        y = vy - up + (0.5 * side)
        r = size * (0.95 + (0.25 if art else 0.18) * a)
        fade = float(np.clip((LIFE - a) / 9.0, 0, 1))
        dx, dy = (XX + 0.5 - x) / (1.25 * r), (YY + 0.5 - y) / r
        v = (1.35 - dx * dx - dy * dy) * fade - 0.35 * (vn(XX / 2.4 - 0.4 * a, YY / 2.0, 1.0, 21) - 0.3) * min(a / 8.0, 1)
        top = v > f
        f = np.where(top, v, f)
        light = np.where(top, 0.55 * dx - 0.75 * dy, light)
    k = np.select([f > 0.55, f > 0.36, f > 0.18], [1.0, 0.66, 0.33], 0.0)
    if not art:
        k = k * (XX >= PLAN[art]['left'])
    k = k * (YY + 0.5 < curve(LINE[art], XX + 0.5) + 0.2)
    grey = colours('jp_ash', whole(np.clip(6.5 + 2.2 * light, 4.6, 8.4), 2))
    im += (grey - im) * (0.94 * k)[..., None]


# ---- the bay

def waves(art, p):
    """The bay's steps on jp_bay: paler far off, deep blue near, wind ruffled in level strokes; glints in fixed places that each brighten once a loop, and slow paler lanes that the wind draws along by 16 columns."""
    P = PLAN[art]
    d = np.maximum(YY - P['hz'], 0)
    st = curve([(0, 4.3), (1, 3.7), (4, 2.9), (10, 2.3), (18, 1.9), (31, 1.6)], d)
    n = vn(XX / (3.0 + 0.22 * d), YY * 3.7, 1.0, 31)
    st = st + np.where(n > 0.66, 0.7, np.where(n < 0.30, -0.6, 0))
    lane = pvn((XX - 16 * p / BEATS) / 4.0, np.floor(YY / 2.0) * 5.3, 16, 32)
    st = st + 0.6 * np.clip((lane - 0.62) / 0.2, 0, 1) * (d > 2)
    cell = _hash(np.floor(XX / 2), YY, 33)
    own = _hash(np.floor(XX / 2), YY, 34)
    lit = np.maximum(0, np.cos(np.pi * np.clip((((p / BEATS + own) % 1.0) - 0.5) / 0.34, -0.5, 0.5)))
    R = P['rail']
    face = box(8, R - 13, 28, R) | box(47, R - 13, 63, R)            # no glint beside a mouth or an eye
    st = st + np.where((cell > 0.90) & ~face, 0.5 + 2.6 * lit, 0) * (d > 0)
    return np.clip(st, 0.6, 8.6)


# ---- the other ferry: double-ended, 30 columns long, a wheelhouse at each end, an open upper deck between them

SHIP = ['.....m..................m.....',
        '.....m..................m.....',
        '...wwww......TTT......wwww....',
        '...gggw..a...tty..c...wggg....',
        '...wwww.rbrr.ttt.rrdr.wwww....',
        '..WWWWWWWWWWWWWWWWWWWWWWWWWW..',
        '...wggwggwggwggwggwggwggwgw...',
        '.wwwwwwwwwwwwwwwwwwwwwwwwwwww.',
        'oooookkookkookkookkookkooooooo',
        '.oooooooooooooooooooooooooooo.',
        '..OOOOOOOOOOOOOOOOOOOOOOOOOO..']
SHIP_INK = dict(m=('jp_steel', 6.0), w=('jp_cloth_white', 7.4), W=('jp_cloth_white', 5.4), g=('jp_tile', 2.6), y=('jp_cloth_teal', 6.0), T=('jp_cloth_teal', 2.4), t=('jp_cloth_teal', 4.4), r=('jp_cloth_white', 6.6), a=('jp_hair', 1.0), b=('jp_cloth_red', 5.6), c=('jp_hair', 5.0),
                d=('jp_cloth_blue', 5.0), k=('jp_tile', 1.6), o=('jp_tangerine', 5.6), O=('jp_tangerine', 3.0))
AHEAD = [0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 3, 3, 3, 3, 2, 2, 2, 1, 1, 1, 0, 0, 0]      # how far the other ferry has drawn ahead of ours


def ferry(T, art, p):
    x, y = 1 + AHEAD[p], PLAN[art]['ship']
    T.sprite(SHIP, x, y, SHIP_INK)
    # the wave she pushes, two states that alternate every fourth pose, and the wash along her side and behind her
    s = p // 4 % 2
    for i, j, st in ((29, 0, 8.0), (28, 0, 8.6), (30, 0, 7.0 + s), (29, -1, 7.4 if s else 6.0), (31, 0, 6.6 - s), (30, 1, 7.4), (31, 1, 6.4), (32, 1, 5.2 + s)):
        T.dot(x + i, y + j, 'jp_bay', st)
    for i in range(-6, 29):
        if x + i >= 0:
            T.dot(x + i, y + 1, 'jp_bay', (7.2 if i < 2 else 5.8) - 1.0 * (_hash(i // 4, 0, 41) > 0.5) if _hash(i // 3, 1, 42) > 0.3 else 3.0)
    for i in range(-6, 1):
        if x + i >= 0:
            T.dot(x + i, y, 'jp_bay', 7.6 if i % 3 else 6.2)


# ---- gulls riding the wind

GULL = [['k........', '.ww....wk', '..wwWww..', '....WW...'], ['.........', 'kww...wwk', '..wwWww..', '....WW...'], ['k.......k', '.ww...ww.', '..wwWw...', '....WW...']]
GULL_INK = dict(w=('jp_cloth_white', 8.2), W=('jp_cloth_white', 5.6), k=('jp_swallow', 3.0))
GLIDE = [(0, 0, 2), (0, 0, 2), (0, 0, 2), (0, -1, 2), (1, -1, 2), (1, -1, 1), (1, -2, 0), (1, -2, 1), (1, -2, 2), (1, -2, 2), (2, -2, 2), (2, -2, 2), (2, -1, 2), (2, -1, 2), (2, -1, 2), (1, -1, 2), (1, 0, 2), (1, 0, 2), (1, 0, 2), (0, 0, 2)]


def gulls(T, art, p):
    for i, (x, y) in enumerate(PLAN[art]['gulls']):
        dx, dy, q = GLIDE[((p + 14 * i) % BEATS) * len(GLIDE) // BEATS]
        dx = dx if art else min(dx, 1)                                  # clear of the clock
        T.sprite(GULL[q], x + (dx if i == 0 else -dx), y + dy + 3, GULL_INK, flip=i == 1)


# ---- the dolphins: each pose of a leap from the first (rising) to the last (diving), as its column and row from the middle of the body, and its rows

LEAP = {
    -4: (-5, -6, [
        '..........bb',
        '......DDDbb.',
        '.....DDkmm..',
        '....DDDmmp..',
        '.FFFDDmmpp..',
        'FFFDDDmff...',
        '..FDDmmpf...',
        '...DDmpp.f..',
        '...Dmmp.....',
        '...Dmp......',
        '...Dmp......',
        '...Dp.......',
        '...Dp.......',
        '...D........',
        '...D........',
        '...FF.......',
    ]),
    -3: (-4, -5, [
        '......DD....',
        '.....DDDDbb.',
        '.F..DDDkmb..',
        'FFFDDDmmp...',
        '.FDDDmmfp...',
        '..DDmmpf....',
        '..DDmppf....',
        '.DDmpp......',
        '.DDmp.......',
        '.Dmp........',
        '.Dm.........',
        '.Dp.........',
        '.D..........',
        '.D..........',
        'F.F.........',
    ]),
    -2: (-5, -4, [
        '.......DDDD...',
        '..FFFDDDDkDbb.',
        '..FFDDDDmmbb..',
        '...DDDmmmp....',
        '...DDmmpfp....',
        '..DDmmppf.....',
        '..Dmmpp.f.....',
        '.DDmp.........',
        '.Dmp..........',
        '.Dp...........',
        '.D............',
        '.p............',
        'FF............',
    ]),
    -1: (-7, -4, [
        '....FFF..........',
        '.....FFFDDDDD....',
        '.....FDDDDDkDbbb.',
        '.....DDDDmmmmbbbb',
        '....DDDmmmmpp....',
        '...DDmmmppfp.....',
        '..DDmmpppf.......',
        '..Dmpp...........',
        '.Dmp.............',
        '.D...............',
        'Fp...............',
        '.F...............',
    ]),
    0: (-9, -4, [
        '........F.........',
        '........FF........',
        '.......DFFFD......',
        '....DDDDDDDDDD....',
        '..DDDDDmmmmDDDD...',
        '.DDmmmmmmmmmmkDD..',
        'DDmppppppppppmmbb.',
        'FDp......f..ppbbbb',
        'F.................',
    ]),
    1: (-9, -5, [
        '..........F.....',
        '..........FF....',
        'F........FFF....',
        'FFDDDDDDDDDF....',
        'FFppmmmmDDDDD...',
        '.....ppmmmDDDD..',
        '.......ppmmmDDD.',
        '........ppfmmkD.',
        '.........ffpmmD.',
        '........f..pppb.',
        '..............bb',
        '...............b',
    ]),
    2: (-8, -5, [
        '.FF..........',
        'FFDDD.....F..',
        'F.pmDDDD.FFF.',
        '...ppmDDDDFF.',
        '....ppmmDDDF.',
        '.....ppmmDDD.',
        '......ppmmDDD',
        '.......ppmmDD',
        '......fffpmkD',
        '.........pmmD',
        '..........pmb',
        '...........bb',
        '............b',
    ]),
    3: (-8, -6, [
        '..F..........',
        '.FFDD........',
        'FF.pmDD....F.',
        '....pmDDD..F.',
        '.....pmDDDFF.',
        '.....ppmDDDF.',
        '......pmmDDD.',
        '......ppmDDD.',
        '.......pmmDD.',
        '......fffmDDD',
        '........pmkDD',
        '.........pmD.',
        '..........bb.',
        '..........bb.',
        '...........b.',
    ]),
    4: (-7, -7, [
        '..F.........',
        '.FFD........',
        'FFpmD.......',
        '...pmDD.....',
        '....pmDD..F.',
        '....pmmDDFFF',
        '.....pmDDDF.',
        '.....pmmDDF.',
        '.....ppmDDD.',
        '.....fpmmDD.',
        '.....fffmDD.',
        '......ppmkD.',
        '.......pmDD.',
        '........bb..',
        '........bb..',
        '.........b..',
    ]),
}
ROLL = {
    -3: (-3, -4, [
        '.....DD.bb',
        '....DDkbb.',
        'FFDDDmmp..',
        'FFDDmmp...',
        '.DDmm.....',
        '.DDmpp....',
        '.Dmp......',
        'DDp.......',
        'Dmp.......',
        'Dp........',
        'Dp........',
        'FF........',
    ]),
    -2: (-4, -3, [
        '..F..DDDD.b',
        '.FFFDDDkmbb',
        '..FDDmmmp..',
        '..DDmmpp...',
        '.DDmmp.....',
        '.Dmpp......',
        '.Dpp.......',
        '.m.........',
        'Dp.........',
        'D..........',
    ]),
    -1: (-6, -3, [
        '....FF........',
        '....FFDDDDD...',
        '....DDDDDDkbbb',
        '...DDDmmmmppbb',
        '...Dmmpppp....',
        '..Dmppp.......',
        '.Dmp..........',
        '.D............',
        'FF............',
    ]),
    0: (-7, -4, [
        '......F........',
        '......FF.......',
        '......FFD......',
        '....DDDDDDDD...',
        '...DDmmmmmDkD..',
        '.DDmpppppmmmb..',
        'Dp.....pppppbbb',
        'F..............',
    ]),
    1: (-8, -3, [
        '........FF....',
        '.....DDDDFF...',
        'FDDDDDDDDDD...',
        '..ppppmmmDDD..',
        '......pppmmDD.',
        '........ppmkD.',
        '..........ppb.',
        '.............b',
    ]),
    2: (-7, -3, [
        'FDDDD...FF..',
        'F.pmDDDDFF..',
        '...ppmDDDD..',
        '.....pmmDD..',
        '......pmmDD.',
        '......ppmmDD',
        '........pmkD',
        '.........pb.',
        '..........bb',
        '...........b',
    ]),
    3: (-6, -4, [
        'DD........',
        '.pmDDD..F.',
        '...pmDDFFF',
        '...ppmDDF.',
        '....pmmDD.',
        '.....pmmDD',
        '.......mDD',
        '......pmkD',
        '.......pmD',
        '........b.',
        '........b.',
    ]),
}
LOW = {
    -4: (-4, -5, [
        '..........b',
        '.....DDDbbb',
        '....DDDkm..',
        'FFFDDDmmp..',
        '.FFDDmmpp..',
        '..DDmm.....',
        '..Dmmpp....',
        '.DDmpp.....',
        '.Dmp.......',
        '.Dm........',
        '.Dp........',
        '.m.........',
        'Fp.........',
        '.F.........',
    ]),
    -3: (-4, -4, [
        '.......D...b',
        '..F..DDkDbb.',
        '.FFDDDDmmp..',
        '..FDDmmpp...',
        '..DDmmpp....',
        '.DDmmpp.....',
        '.Dmmp.......',
        '.Dmp........',
        'Dmp.........',
        'Dp..........',
        'p...........',
        'F...........',
    ]),
    -2: (-6, -3, [
        '...FFF.DDDD...',
        '....FFDDDDkbbb',
        '....DDDDmmmp..',
        '...DDDmmmpp...',
        '...DDmmp......',
        '..DDmpp.......',
        '..Dmp.........',
        '.Dp...........',
        '.m............',
        'FF............',
    ]),
    -1: (-7, -3, [
        '.....FFF........',
        '......FDDDDD....',
        '.....DDDDDDkDbb.',
        '....DDDmmmmmpbbb',
        '...DDmmppppp....',
        '..Dmppppp.......',
        '.Dpp............',
        'Dp..............',
    ]),
    0: (-8, -4, [
        '.......FF........',
        '.......FFF.......',
        '.......DDDDD.....',
        '.....DDDDDDDD....',
        '...DDDmmmmmDkD...',
        '.DDmmppppmmmmmb..',
        'Fp.....ppppppbbb.',
        '.................',
    ]),
    1: (-8, -4, [
        '........FF......',
        '........FF......',
        '.....DDDDDF.....',
        'FDDDDDDDDDDD....',
        'FppppmmmmDDDD...',
        '.....ppppmmmkD..',
        '........pppmmD..',
        '..........pppbb.',
        '..............bb',
    ]),
    2: (-8, -4, [
        '.........F....',
        'F........FF...',
        'FpmmDDDDDFF...',
        '...ppmmDDDD...',
        '.....ppmmDDD..',
        '......ppmmDDD.',
        '.......pppmkD.',
        '.........ppmD.',
        '..........ppbb',
        '.............b',
    ]),
    3: (-7, -4, [
        'F........F..',
        '.pmDDD...F..',
        '...pmDDDFF..',
        '....pmmDDD..',
        '.....pmmDDD.',
        '.....ppmmDD.',
        '......ppmmDD',
        '........pmkD',
        '........ppm.',
        '..........bb',
        '...........b',
    ]),
    4: (-7, -5, [
        '.D.........',
        'FpDDD......',
        '...mDDD..F.',
        '....pmDDDFF',
        '....ppmDDD.',
        '.....pmmDD.',
        '......pmmDD',
        '......ppmDD',
        '.......pmkD',
        '........pmD',
        '.........bb',
        '..........b',
        '..........b',
    ]),
}
FISH = dict(D=('jp_dolphin', 2.8), m=('jp_dolphin', 4.6), p=('jp_dolphin', 7.8), b=('jp_dolphin', 5.0), F=('jp_dolphin', 2.2), f=('jp_dolphin', 3.4), k=('jp_dolphin', 0.0))
# each dolphin's turn: the pose at the top of its leap, the column there, columns a pose, the row of the top and of the water from the rail, how much it falls, its drawings
TURNS = [(32, 35, 2.3, -8, -3, 0.62, 'LEAP'), (32, 44, 1.6, -15, -14, 0.45, 'ROLL'), (8, 35, 2.4, -10, -8, 0.42, 'LOW')]


def dolphins(T, art, p):
    R = PLAN[art]['rail']
    for top, x, vx, r0, wet, g, kind in TURNS:
        t = (p - top + 16) % BEATS - 16
        book = {'LEAP': LEAP, 'ROLL': ROLL, 'LOW': LOW}[kind]
        w = R + wet
        cx, cy = round(x + vx * t), round(R + r0 + g * t * t)
        if t in book:
            ox, oy, rows = book[t]
            rows = [r for j, r in enumerate(rows) if cy + oy + j <= w]
            if rows:
                T.sprite(rows, cx + ox, cy + oy + len(rows) - 1, FISH)
                last = [cx + ox + i for i, c in enumerate(rows[-1]) if c != '.']
                if last and cy + oy + len(book[t][2]) - 1 >= w:                 # where the body cuts the water
                    for q, st in ((last[0] - 1, 8.4), (last[0] - 2, 6.6), (last[-1] + 1, 8.4), (last[-1] + 2, 6.6)):
                        T.dot(q, w, 'jp_bay', st)
                    for q in range(last[0] - 1, last[-1] + 2):
                        T.dot(q, w + 1, 'jp_bay', 7.0 if q % 3 else 5.4)
        a = t - len(book) // 2                                              # the low splash left behind
        if 0 <= a <= 3:
            q = round(x + vx * (len(book) // 2))
            for dx, dy, st, last_ in ((-2, 0, 7.6, 3), (-1, 0, 8.6, 3), (0, 0, 8.8, 2), (1, 0, 8.2, 3), (2, 0, 7.0, 2), (0, -1, 8.0, 1), (1, -1, 7.4, 1), (3, -2, 7.6, 0), (0, 1, 6.4, 3), (3, 1, 5.6, 3)):
                if a <= last_:
                    T.dot(q + dx, w + dy, 'jp_bay', st - 0.8 * a)


# ---- our own boat's rail

def rail(T, art):
    R = PLAN[art]['rail']
    T.put(box(0, R + 4, 63, 63), 'jp_cloth_teal', 2.4)
    T.put(box(0, R + 4, 63, R + 4), 'jp_cloth_teal', 4.6)
    for x in range(3, 64, 14):
        T.put(box(x, R + 2, x, R + 3), 'jp_cloth_white', 4.4)
        T.put(box(x, R + 5, x, 63), 'jp_cloth_teal', 1.6)
    T.put(box(0, R, 63, R), 'jp_cloth_white', 6.6)
    T.put(box(0, R + 1, 63, R + 1), 'jp_cloth_white', 4.4)


# ---- the passengers

HEADS = {
    'w': {'on': ['..hhhh..', '.hihihh.', 'hhhhsss.', 'hhhssel.', 'hhEsssln', 'hhhSsll.', '.hhSsms.', '...SSs..'],
          'up': ['..hhhh..', '.hihhss.', 'hhhhssel', 'hhEsssln', 'hhhSssl.', '.hhSsms.', '...SSs..', '...SSs..'],
          'glad': ['..hhhh..', '.hihihh.', 'hhhhsss.', 'hhhssel.', 'hhEsssln', 'hhhSssM.', '.hhSsss.', '...SSs..']},
    'c': {'on': ['...hhhh..', '..hihhhh.', 'hhhhhsss.', 'hhhhssel.', 'h.hEsssln', '..hhSsll.', '...SSsm..', '....SS...'],
          'up': ['...hhhh..', '..hihhss.', 'hhhhhssel', 'hhhEsssln', 'h.hhSssl.', '...hSSm..', '....SS...', '....SS...'],
          'glad': ['...hhhh..', '..hihhhh.', 'hhhhhsss.', 'hhhhssel.', 'h.hEsssln', '..hhSssM.', '...SSss..', '....SS...']},
    'm': {'on': ['.hhhhh..', 'hhihhih.', 'hhhhlll.', 'hhhslel.', '.hEsslln', '..Sssll.', '..Ssslm.', '...SSs..'],
          'up': ['.hhhhh..', 'hhihhll.', 'hhhhslel', 'hhEsslln', '.hSssll.', '..Ssslm.', '...SSs..', '...SSs..'],
          'glad': ['.hhhhh..', 'hhihhih.', 'hhhhlll.', 'hhhslel.', '.hEsslln', '..SsssM.', '..Sssss.', '...SSs..']},
}
INK = {
    'w': dict(h=('jp_hair', 8.8), i=('jp_hair', 9.8), s=('jp_skin', 7.4), l=('jp_skin', 8.2), S=('jp_skin', 5.8), E=('jp_skin', 6.4), n=('jp_skin', 8.4), e=('jp_hair', 0.0), m=('jp_skin', 5.2), M=('jp_bean', 2.6)),
    'c': dict(h=('jp_hair', 1.4), i=('jp_hair', 3.4), s=('jp_skin', 4.8), l=('jp_skin', 5.6), S=('jp_skin', 3.6), E=('jp_skin', 4.0), n=('jp_skin', 6.0), e=('jp_hair', 0.0), m=('jp_skin', 3.2), M=('jp_bean', 2.0)),
    'm': dict(h=('jp_hair', 0.6), i=('jp_hair', 3.0), s=('jp_skin', 2.8), l=('jp_skin', 3.8), S=('jp_skin', 1.8), E=('jp_skin', 3.2), n=('jp_skin', 4.4), e=('jp_hair', 0.0), m=('jp_skin', 1.4), M=('jp_bean', 1.6)),
}
HAT = {'level': ['...oooo...', '..ooooOO..', '..rrrrrr..', 'OoooooooOO'],
       'rise': ['......oo..', '...ooooO..', '..orrrrO..', '.rroooooO.', 'oooOO.....'],
       'dive': ['..oo......', '..oooooo..', '..Orrrroo.', '.OooooorrO', '.....OOooo']}
HAT_INK = dict(o=('jp_straw', 7.4), O=('jp_straw', 5.4), r=('jp_cloth_plum', 4.4))
# the hat's flight: pose -> (column, row of its brim from the rail, drawing)
FLY = {11: (2, -12, 'rise'), 12: (7, -12, 'rise'), 13: (11, -13, 'level'), 14: (16, -12, 'dive'), 15: (17, -11, 'level'), 16: (17, -11, 'level'), 17: (17, -11, 'level'), 18: (11, -12, 'level'), 19: (4, -12, 'rise')}


def limb(T, pts, ramp, step, skin=None):
    """An arm: shoulder, elbow, hand, two pixels thick, darker beneath, the hand in skin at its end."""
    path = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        path += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n + 1)]
    steep = abs(pts[-1][1] - pts[0][1]) > abs(pts[-1][0] - pts[0][0])
    for x, y in path:
        T.dot(round(x) + (1 if steep else 0), round(y) + (0 if steep else 1), ramp, step - 1.2)
    for x, y in path:
        T.dot(round(x), round(y), ramp, step)
    if skin is not None:
        x, y = pts[-1]
        for dx, dy, s in ((0, 0, 0.6), (1, 0, 0.6), (0, 1, -0.4), (1, 1, -0.4)):
            T.dot(x + dx, y + dy, 'jp_skin', skin + s)


def sleeve(T, elbow, wrist, R, ramp, step, skin):
    """A forearm resting on the handrail: from the elbow toward the hand, two pixels thick, with a darker fold behind the elbow."""
    s = 1 if wrist > elbow else -1
    for i, x in enumerate(range(elbow, wrist + s, s)):
        T.dot(x, R - (i > 2), ramp, step)
        T.dot(x, R + 1 - (i > 2), ramp, step - 1.0)
        T.dot(x, R + 2 - (i > 2), ramp, step - 3.2)
    for y in range(R - 2, R + 1):
        T.dot(elbow - s, y, ramp, step - 2.6)
    for i in (1, 2):
        T.dot(wrist + s * i, R - 1, 'jp_skin', skin + 0.6)
        T.dot(wrist + s * i, R, 'jp_skin', skin - 0.4)


def torso(T, x0, x1, top, name, step, left):
    """A back and chest from the shoulders down to the panel's edge, rounded at the top, lit from the right."""
    for y in range(top, N):
        in_ = max(0, 2 - (y - top)) if y - top < 2 else 0
        for x in range(x0 + in_, x1 + 1 - in_):
            u = (x - x0) / (x1 - x0)
            T.dot(x, y, name, step + (0.8 if u > 0.72 else 0 if u > 0.30 else -1.4))


def acts(p):
    """What each passenger's face does at a pose: (woman, child facing back?, child, man)."""
    if 11 <= p <= 19:
        w = 'glad' if p >= 14 else 'up'
        c = 'up' if p <= 14 else 'glad'
        m = 'glad' if p >= 13 else 'on'
        return w, 16 <= p <= 19, c, m
    if 22 <= p <= 27:
        return 'up' if p >= 23 else 'on', False, 'up', 'up' if p >= 24 else 'on'
    return 'glad' if p in (0, 1, 2, 3) else 'on', False, 'glad' if p in (31, 0, 1, 2) else 'on', 'glad' if 1 <= p <= 4 else 'on'


def people(T, art, p):
    R = PLAN[art]['rail']
    w, back, c, m = acts(p)
    up = {k: int(p in q) for k, q in (('w', (15, 17)), ('c', (17,)), ('m', (14, 16, 18)))}      # they laugh: the heads bob, the necks a row longer
    # the older woman
    torso(T, 0, 10, R - 4, 'jp_cloth_plum', 5.4, False)
    T.sprite(HEADS['w'][w] + ['...SSs..'] * up['w'], 1, R - 5, INK['w'])
    # the child beside her
    torso(T, 12, 20, R - 1, 'jp_cloth_red', 5.6, False)
    T.sprite(HEADS['c'][c] + ['....SS...'] * up['c'], 12, R - 2, INK['c'], flip=back)
    # the man across from them
    torso(T, 52, 63, R - 4, 'jp_paint_yellow', 5.4, True)
    T.sprite(HEADS['m'][m] + ['...SSs..'] * up['m'], 53, R - 5, INK['m'], flip=True)
    sleeve(T, 57, 51, R, 'jp_paint_yellow', 6.6, 3.0)
    # arms
    if p in (18, 19, 20):
        limb(T, [(8, R - 2), (10, R - 6), (11 if p == 18 else 9, R - 10)], 'jp_cloth_plum', 6.4, 7.6)
    elif p in (12, 13):
        limb(T, [(8, R - 2), (10, R - 6), (10, R - 11)], 'jp_cloth_plum', 6.4, 7.6)
    else:
        sleeve(T, 5, 9, R, 'jp_cloth_plum', 6.6, 7.6)
    if p in (22, 23, 24, 25, 26, 27):
        limb(T, [(18, R + 1), (21, R - 3), (24, R - 8)], 'jp_cloth_red', 6.8, 5.0)
        T.dot(26, R - 9, 'jp_skin', 5.6)
    elif 13 <= p <= 17:
        limb(T, [(19, R + 1), (22, R - 4), (22, R - 9)], 'jp_cloth_red', 6.8, 5.0)
    elif p == 18:
        limb(T, [(19, R + 1), (22, R - 4), (20, R - 10)], 'jp_cloth_red', 6.8, 5.0)
    else:
        sleeve(T, 16, 20, R, 'jp_cloth_red', 7.0, 5.0)
    if p in FLY:
        x, y, how = FLY[p]
        T.sprite(HAT[how], x, R + y, HAT_INK)
    else:
        T.sprite(HAT['level'], 0, R - 11 - (w == 'up'), HAT_INK)


# ---- the picture

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.put(YY >= 0, 'jp_day', whole(sky_steps(P['sky'], YY), 4))
        sky = np.zeros((N, N, 3))
        T.lay(sky)
        M_ = Tones()
        mountain(M_, art)
        _STILL[art] = sky, M_
    return _STILL[art]


def scene(p, art):
    P = PLAN[art]
    sky, mount = still(art)
    im = sky.copy()
    plume(im, art, p)
    mount.lay(im)
    wet = YY >= P['hz']
    im[wet] = colours('jp_bay', whole(waves(art, p), 4))[wet]
    T = Tones()
    gulls(T, art, p)
    ferry(T, art, p)
    dolphins(T, art, p)
    rail(T, art)
    people(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'afternoon')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_day', i / 10))) for t in TEXT for i in range(19, 101)) >= 4.55
    skies = {'day': [(y, pk.shade('jp_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
