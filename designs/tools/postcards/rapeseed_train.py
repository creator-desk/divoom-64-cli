"""rapeseed-train: a small railcar slides out from behind a wooded hill between banks of yellow rapeseed and cherry trees in the hills of Chiba, photographers on the slope, a skylark over the field; Japan, on a 64x64 LED panel.

The picture. A clear warm forenoon. We stand on the near slope under a cherry whose trunk fills the left edge, behind the people who have come to take a picture. In front of them lies a bank of rapeseed in
full flower, then a single line on sleepers and ballast, more rapeseed, three cherries and a wooded hill in cedar green and copper young leaf. The line runs level across the whole picture; at the right it passes
behind the wooded foot of the hill, through a shallow cutting.

The railcar is an invented one: deep teal below, pale green above, a grey rounded roof, one folding door, windows of unlike width, one headlamp off its middle and a small red marker. The railways of Chiba run cars in
yellow and green and in red and cream, so none of that is here, and the car carries no number, crest or lettering.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The railcar comes out of the cutting behind the trees, level on its rails, and slows. A child on somebody's shoulders waves, a child inside waves back and so does the driver, with a
white glove at the side window. A skylark goes up out of the flowers right across the picture as the woman at the tripod takes it. The railcar gathers speed and goes out behind the trunk; the flowers lean after it and
stand up again, petals lift, and the child holds on to the hat. The older man bends down over the woman's shoulder, they look at the camera's screen and laugh at the bird in the shot. The child points up at the lark, which sings high
in the sky and then drops back into the field.

How the loop closes. The railcar leaves to the left, wholly hidden by the trunk, and for three seconds the line is empty while the friends look at their picture and the lark sings. Then a railcar of the same kind comes
out from behind the trees at the right, as the next one of the day would; the wait between two of them is shortened. The lark lands among the flowers and goes up again from the same patch, and the people turn back to the line in between.

The face. The clock and the date stand on plain sky. The whole scene moves down: the railcar is drawn two rows and three columns smaller, its roof at row 29, and the lark keeps to the right of column 54 above row 28.

Comfort. The railcar is the largest mover, so it never goes more than 7 pixels a pose, its glass, pillars, door and passengers lie within about 20 L* of each other and hue tells them apart, and the hill behind it is of middle tone.

Scale. The people stand near, about 9.4 px a metre: the older man 16 rows, the child on the shoulders 8 above that. The railcar is beyond, 4.9 px a metre by its height (19 rows for 3.9 m, 17 on the face), but only 40 px long, 8 m, where the
railcars of these lines are 18.5 to 20 m: shortened so that it is seen whole. The lark is 6 px, about three times its size.

Helpers: `car` (one crisp drawing, moved by whole pixels), `flowers` with `PLANTS`, `woods`, `cherry`, `spur`, `near_tree`, `lean`, `lark`. `tube`, `bough` and `spray` are from
`himeji_blossom.py`.

"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rapeseed-train'
FRAMES, SPEED = 48, 200
META = {"title": "The Yellow Line", "category": "nature",
        "description": "A small railcar runs between banks of yellow rapeseed and cherry trees in the hills of Chiba, Japan. Photographers on the slope take the picture, and a skylark flies into the shot. "
                       "#japan #train #pixelart"}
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
    # ---- added for this design: the railcar's two invented colours, its glass, and rapeseed kept calm enough to move
    'jp_celadon': pk.make_ramp(['#2E4A50', '#56786E', '#83A48E', '#B0C8A6', '#D6E2BC', '#F4F6DC']),
    'jp_deepteal': pk.make_ramp(['#0C2436', '#123C4C', '#1A5862', '#2C7A7C', '#5CA6A0', '#A8D6CA']),
    'jp_carglass': pk.make_ramp(['#1C2C40', '#36495E', '#566E80', '#7E98A2', '#B0C6C8', '#E4EEE8']),
    'jp_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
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




# ---- the plan of each version: rows and columns on the panel

# rail: the row of the near rail; foot: the row the people stand on; sky: (row, step) stops; ridge: the wooded skyline, (column, row); trees: the cherries beyond the line, (column, crown's top row, half width);
# drop: the rows and columns of the railcar left out
PLAN = {
    True: dict(rail=37, foot=62, near=52, sky=[(0, 2.2), (8, 3.0), (16, 4.6)], ridge=[(0, 9), (10, 12), (22, 17), (34, 16), (46, 11), (56, 7), (64, 5)],
               trees=[(20, 10, 8), (38, 11, 9), (53, 15, 5)], drop=((), ())),
    False: dict(rail=46, foot=63, near=57, sky=[(0, 1.95), (12, 2.3), (24, 3.0), (32, 4.6)], ridge=[(0, 23), (10, 26), (22, 28), (34, 27), (46, 26), (55, 24), (64, 19)],
                trees=[(20, 25, 8), (37, 25, 9), (52, 29, 5)], drop=((1, 13), (24, 37, 38))),
}


# ---- the railcar, an invented one. It runs to the left, its front turned a little toward us.

# R roof in the light, r roof in shade, g gutter; C pale green side, c front, K sill in the light; T teal side, t front, U its lit upper edge; w glass, v glass with the sky in it, o front glass;
# X the folding door's frame and folds, x its leaves; D dark underframe, k wheel, h its hub, q coupler; L headlamp, l its rim, m the small red marker; W the wiper
CAR = ['.......rRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRr.',
       '....rrrRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRr',
       '...rrrrrRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRr',
       '..ggggggggggggggggggggggggggggggggggggggg',
       '..cccccccCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCc',
       '.cooccoooCvvvCXXXXXCvvvvvCCvvvvCCvvvvvvCc',
       '.cooccoooCwwwCXxXxXCwwwwwCCwwwwCCwwwwwwCc',
       '.cooccoooCwwwCXxXxXCwwwwwCCwwwwCCwwwwwwCc',
       '.cooccoooCwwwCXxXxXCwwwwwCCwwwwCCwwwwwwCc',
       '.cooccoooCwwwCXxXxXCwwwwwCCwwwwCCwwwwwwCc',
       '.cccccccccCCCCXxXxXCCCCCCCCCCCCCCCCCCCCCc',
       '.cccccccccKKKKXxXxXKKKKKKKKKKKKKKKKKKKKKc',
       '.ttttttttTUUUUXxXxXUUUUUUUUUUUUUUUUUUUUUt',
       '.tttttlLtTTTTTXxXxXTTTTTTTTTTTTTTTTTTTTTt',
       '.tmtttLLtTTTTTXxXxXTTTTTTTTTTTTTTTTTTTTTt',
       '.ttttttttTTTTTXXXXXTTTTTTTTTTTTTTTTTTTTTt',
       'qDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD.',
       'q.DDD..DDkkkDDkkkD..DDDD..DDkkkDDkkkDD...',
       '.........khk..khk...........khk..khk.....']
PAINT = dict(R=('jp_steel', 5.0), r=('jp_steel', 4.0), g=('jp_deepteal', 3.4), C=('jp_celadon', 5.5), c=('jp_celadon', 4.5), K=('jp_celadon', 6.5), T=('jp_deepteal', 4.5), t=('jp_deepteal', 3.5), U=('jp_deepteal', 5.5),
             w=('jp_carglass', 5.0), v=('jp_carglass', 5.5), o=('jp_carglass', 4.5), X=('jp_deepteal', 6.5), x=('jp_carglass', 4.0), D=('jp_timber', 2.5), k=('jp_tile', 1.0), h=('jp_tile', 4.5), q=('jp_tile', 2.5),
             L=('jp_paint_cream', 8.5), l=('jp_steel', 5.0), m=('jp_paint_red', 5.0),
             s=('jp_skin', 6.5), S=('jp_skin', 3.5), n=('jp_skin', 5.5), e=('jp_hair', 0.5), E=('jp_hair', 2.5), z=('jp_hair', 1.5), H=('jp_hair', 4.5), G=('jp_hair', 7.5), B=('jp_cloth_blue', 4.0), P=('jp_cloth_red', 5.0), Y=('jp_cloth_yellow', 4.5), O=('jp_cloth_plum', 4.5), F=('jp_cloth_white', 8.0))
# the driver and the passengers: (row, column) of the first letter of a piece laid over the car
DRIVER = [(5, 6, 'BBB'), (6, 6, 'esH'), (7, 6, 'ssH'), (8, 6, 'BBB'), (9, 6, 'BBB')]
RIDERS = [(5, 21, 'GGG'), (6, 21, 'EsE'), (7, 21, 'sss'), (8, 20, 'OOOOO'), (9, 20, 'OOOOO'),
          (6, 27, 'HHH'), (7, 27, 'EnE'), (8, 27, 'nnn'), (9, 27, 'YYY'),
          (5, 34, 'HHH'), (6, 34, 'zSz'), (7, 34, 'SSS'), (8, 33, 'PPPPP'), (9, 33, 'PPPPP')]
NOSE = {20: 54, 21: 49, 22: 44, 23: 39, 24: 35, 25: 31, 26: 27, 27: 23, 28: 19, 29: 16, 30: 13, 31: 11, 0: 10, 1: 9, 2: 8, 3: 6, 4: 2, 5: -3, 6: -9, 7: -15, 8: -21, 9: -28}      # the front's column at each pose; none: out of sight


def car(T, art, p):
    if p not in NOSE:
        return np.zeros((N, N), bool)
    rows = [list(r) for r in CAR]
    bits = DRIVER + RIDERS
    if p in (31, 0, 1, 2, 3):                                      # the driver's white glove at the side window
        bits = bits + [(6 + (p % 2), 11, 'F'), (7 + (p % 2), 11, 'B'), (8, 11, 'B'), (9, 11, 'BB')]
    if p in (28, 29, 30, 31, 0, 1, 2, 3):                          # a child inside waves
        bits = bits + [(6 + (p // 2 % 2), 26, 'n'), (7 + (p // 2 % 2), 26, 'Y'), (8, 26, 'Y')]
    for r, c, s in bits:
        for i, ch in enumerate(s):
            rows[r][c + i] = ch
    a, b = PLAN[art]['drop']
    rows = [[ch for i, ch in enumerate(r) if i not in b] for j, r in enumerate(rows) if j not in a]
    tall, wide = len(rows), len(rows[0])
    u, v = (XX - NOSE[p]).astype(int), (PLAN[art]['rail'] - 1 - YY).astype(int)          # columns from the front, rows above the rail
    on = np.zeros((N, N), bool)
    for y, x in zip(*np.nonzero((u >= 0) & (u < wide) & (v >= 0) & (v < tall))):
        ch = rows[tall - 1 - v[y, x]][u[y, x]]
        if ch in PAINT:
            T.dot(x, y, *PAINT[ch])
            on[y, x] = True
    return on


# ---- the country

def woods(T, edge, seed, foot, light=0.0):
    """A wooded hill below the skyline `edge` (a row for each column): rounded crowns laid from the back to the front, cedar green, fresh green and copper young leaf, each lit from the upper right."""
    T.put((YY >= edge) & (YY <= foot), 'jp_cedar', whole(3.0 + light, 2))
    k = 0
    for r in np.arange(0, 64, 2.6):
        for c in np.arange(-2, 67, 4.2):
            k += 1
            a, b, d, e = (float(_hash(k, j, seed)) for j in (1, 2, 3, 4))
            x, y, w = c + 3 * a, r + 2 * b, 2.2 + 1.5 * d
            i = int(np.clip(round(x), 0, 63))
            if y < edge[0, i] + 1.2 or y > foot + 1:
                continue
            q = np.hypot((XX - x) / w, (YY - y) / (w * 0.8))
            on = (q < 1) & (YY <= foot)
            tone = 0.75 * (XX - x) / w - 1.3 * (YY - y) / w
            if e < 0.60:
                T.put(on, 'jp_cedar', whole(3.7 + light + tone, 2))
            elif e < 0.82:
                T.put(on, 'jp_youngleaf', whole(3.6 + light + tone, 2))
            elif e < 0.96:
                T.put(on, 'jp_moss', whole(4.0 + light + tone, 2))
            else:
                T.put(on, 'jp_sakura', whole(3.8 + light + tone, 2))


def cherry(T, x, top, half, foot, seed, tall=1.35, limbed=True):
    """A cherry in full flower at middle distance: a forked dark trunk, a broad crown in lobes with gaps, lit from the upper right, lilac beneath."""
    h = half * tall
    cy = top + h * 0.55
    limbs = np.zeros((N, N), bool)
    for dx, reach_ in ((-0.36, 0.40), (0.34, 0.26)) if limbed else ():                  # two limbs of unlike length, slanting up out of the trunk; the blossom hides their ends
        long = reach_ * h
        for j in range(21):
            t = j / 20
            a, b = round(x + (half > 6) * (dx > 0) + dx * half * t), round(foot - 6 - long * t)
            limbs[min(N - 1, b), min(N - 1, a)] = True
    T.put(box(round(x), foot - 6, round(x) + (half > 6), foot), 'jp_cherrybark', whole(2.2 + 1.6 * (XX - round(x)), 2))
    lobes = [(-0.62, 0.62, 0.46), (0.02, 0.30, 0.55), (0.64, 0.58, 0.46), (-0.28, 0.42, 0.5), (0.34, 0.78, 0.44), (-0.2, 0.86, 0.42), (0.95, 0.9, 0.28), (-0.98, 0.95, 0.26)]
    for i, (u, v, r) in enumerate(lobes):
        px, py, w = x + u * half, top + v * h, r * half
        q = np.hypot((XX - px) / w, (YY - py) / (w * 0.78)) + 0.5 * (vn(XX / 1.5, YY / 1.3, 1.0, seed + i) - 0.5)
        T.put(q < 1, 'jp_sakura', whole(np.clip(6.0 + 1.2 * (XX - px) / w - 1.7 * (YY - py) / w - 1.0 * (py - cy) / h + 1.2 * (_hash(XX, YY, seed + i) - 0.5), 3.2, 8.4), 2))
    T.put(limbs, 'jp_cherrybark', 3.8)


# plants of rapeseed from the far ones to the near: a loose head of small flowers (y in the light, Y brightest, o in shade), and its stem
PLANTS = [[('.Y.', 'yyo', '.g.'), ('yY', 'oy', 'g.'), ('.yY', 'yo.', '.g.')],
          [('.Yy.', 'yyYo', '.oy.', '.g..'), ('.y.', 'yYy', 'oyo', '.g.', '.g.'), ('..Yy', '.yyo', 'yo..', '..g.')],
          [('..Yy.', '.yYyo', 'yyo.y', '.o.g.', '..g..', '.gg..'), ('.yY.', 'yyyY', 'oy.o', '.g..', '.gg.', '.g..'), ('.Y...', 'yyYy.', '.oyyo', '.g.o.', '.g...', '.g...')]]


def flowers(T, y0, y1, seed, dim=0.0, first=2.0, grow=1.12, x0=-3, x1=66, size=0):
    """A bank of rapeseed between two rows, in ranks from the far side to the near: loose flower heads over green stems, with shaded hollows where plants are thin."""
    area = (YY >= y0) & (YY <= y1) & (XX >= x0) & (XX <= x1)
    T.put(area, 'jp_rapeseed', whole(3.1 - 0.6 * dim + 1.6 * (vn(XX / 1.4, YY / 1.4, 1.0, seed) - 0.5), 2))
    T.put(area & (vn(XX / 2.6, YY / 1.7, 1.0, seed + 5) > 0.64), 'jp_moss', whole(2.6 - 0.4 * dim, 2))
    r, gap, k = 0.0, first, 0
    while y0 + r < y1 + 1:
        k += 1
        kind = PLANTS[min(2, size + (k > 3))]
        c, n = x0 + 3.0 * float(_hash(k, 0, seed)), 0
        while c < x1:
            n += 1
            h1, h2, h3, h4 = (float(_hash(k * 131 + n, j, seed)) for j in (1, 2, 3, 4))
            rows = kind[int(h1 * 2.999)]
            y = round(y0 + r + 1.6 * (h2 - 0.5) * gap / 2.0)
            if float(vn(c / 5.0, (y0 + r) / 3.0, 1.0, seed + 90)) + 0.25 * (h3 - 0.5) < 0.82:
                for j, row in enumerate(rows):
                    for m, ch in enumerate(row[::-1] if h4 > 0.5 else row):
                        x = round(c) + m
                        if ch != '.' and y0 - 1 <= y + j <= y1 and x0 <= x <= x1:
                            if ch == 'g':
                                T.dot(x, y + j, 'jp_grass', 4.0 - 0.5 * dim)
                            else:
                                T.dot(x, y + j, 'jp_rapeseed', {'Y': 7.2, 'y': 6.0, 'o': 4.4}[ch] - dim + 0.8 * (h3 - 0.5))
            c += len(rows[0]) * (0.62 + 0.45 * h2)
        r += gap
        gap *= grow


def railway(T, art):
    """The single line: two rails on sleepers over pale ballast."""
    g = PLAN[art]['rail']
    T.put((YY >= g - 3) & (YY <= g + 3), 'jp_gravel', whole(3.4 + 1.6 * (_hash(XX, YY, 61) - 0.5), 2))
    T.put(YY == g + 3, 'jp_gravel', whole(1.8 + 1.2 * (_hash(XX, YY, 62) - 0.5), 2))
    T.put((XX % 4 < 2) & ((YY == g - 1) | (YY == g + 1)), 'jp_timber', 3.6)
    T.put(YY == g - 2, 'jp_rock', 4.0)
    T.put(YY == g, 'jp_steel', 6.0)


def slope(T, art):
    """The near slope of short grass where the photographers stand."""
    y0 = PLAN[art]['rail'] + 2
    T.put(YY >= y0, 'jp_grass', whole(3.6 - 0.06 * (YY - y0) + 1.4 * (vn(XX / 3.5, YY / 1.5, 1.0, 71) - 0.5) + 0.8 * (_hash(XX, YY, 72) - 0.5), 2))


def spur(T, art):
    """The wooded foot of the hill at the right edge, nearer than the line, where the line runs on through a shallow cutting: rounded crowns one below the other, each lit from the upper left, one of them copper."""
    r0 = PLAN[art]['rail']
    T.put((XX >= 61) & (YY >= r0 - 20) & (YY <= r0 + 5), 'jp_cedar', 1.8)
    # column, rows above the rail, half width, half height, ramp, step; the upper crowns first, the lower ones stand before them
    for k, (x, up, w, h, ramp, at) in enumerate(((63.5, 21, 3.6, 3.2, 'jp_cedar', 3.8), (62, 16.5, 4.4, 3.4, 'jp_cedar', 4.0), (63, 11.5, 4.6, 3.6, 'jp_moss', 3.4),
                                                 (61.5, 7, 4.6, 3.6, 'jp_cedar', 4.0), (61, 2.5, 4.2, 3.0, 'jp_youngleaf', 3.6), (62, -2.5, 5.2, 3.6, 'jp_cedar', 3.8))):
        q = np.hypot((XX - x) / w, (YY - r0 + up) / h) + 0.22 * (_hash(XX, YY, 83 + k) - 0.5)
        T.put(q < 1, ramp, whole(at - 1.0 * (XX - x) / w - 1.5 * (YY - r0 + up) / h + 0.7 * (_hash(XX, YY, 93 + k) - 0.5), 2))


def bough(pts, r0, seed):
    """A bough of blossom: its wood, and the sprays along it as (x, row, radius)."""
    pts = np.array(pts, float)
    n = len(pts)
    wood = tube(pts, r0, 0.5)[2] <= 1.05
    puffs = []
    for k, a in enumerate(np.linspace(0, n - 1.001, 7 * (n - 1))):
        i = int(a)
        q = pts[i] * (1 - a + i) + pts[i + 1] * (a - i)
        s = a / (n - 1)
        j, g, m = (float(_hash(k, c, seed)) for c in (1, 2, 3))
        if g < 0.6 + 0.2 * (s > 0.7):
            puffs.append((q[0] + 6.0 * (j - 0.5) * (1.1 - 0.5 * s), q[1] + 0.6 + 3.4 * (m - 0.4), 1.0 + 1.3 * g))
    return wood, puffs


def spray(T, boughs):
    """Blossom in small loose bunches, white pink above, lilac beneath, the dark wood showing between them."""
    for wood, _ in boughs:
        T.put(wood, 'jp_cherrybark', whole(2.0 + 1.2 * vn(XX, YY, 2.0, 5), 2))
    for _, puffs in boughs:
        for k, (x, y, r) in enumerate(puffs):
            x, y = round(x), round(y)
            d = np.hypot((XX - x) / (r * 1.2), (YY - y) / (r * 0.8)) + 0.5 * (_hash(XX - x, YY - y, k) - 0.5)
            T.put(d < 1, 'jp_sakura', whole(np.clip(7.0 + 0.8 * (XX - x) / r - 1.9 * (YY - y) / r + 1.2 * (_hash(XX - x, YY - y, k + 50) - 0.5), 3.2, 8.8), 2))


def tube(pts, r0, r1, per=6):
    """A thick line through (x, row) points, tapering from radius r0 to r1: for each pixel how far along it lies, how far off its middle and whether it is inside (below 1)."""
    pts = np.array(pts, float)
    t = np.linspace(0, len(pts) - 1, (len(pts) - 1) * per + 1)
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    i = np.minimum(t.astype(int), len(pts) - 2)
    f = (t - i)[:, None]
    a, b, c, d = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
    line = 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(line, axis=0).T))])
    best, along_, off = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N))
    for k in range(len(line) - 1):
        (x0, y0), (x1, y1) = line[k], line[k + 1]
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        ex, ey = XX - x0 - q * dx, YY - y0 - q * dy
        s = (run[k] + q * (run[k + 1] - run[k])) / run[-1]
        d_ = np.hypot(ex, ey) / (r1 + (r0 - r1) * (1 - s) ** 0.8)
        new = d_ < best
        best, along_ = np.where(new, d_, best), np.where(new, s * run[-1], along_)
        off = np.where(new, np.where(ey * -dx + ex * dy >= 0, 1, -1) * d_, off)
    return along_, off, best


def near_tree(T, art):
    """The near cherry at the left edge: a dark ringed trunk with one lit side, and its boughs of blossom."""
    foot = PLAN[art]['foot'] - 1
    lean = 1.2 * np.cos((YY - 20) / 14.0)
    w = 5.4 + 1.6 * np.clip((YY - foot + 6) / 6.0, 0, 1) ** 2 + lean * 0.6
    top = 0 if art else 14
    on = (XX < w) & (YY <= foot) & (YY >= top)
    T.put(on, 'jp_cherrybark', whole(1.6 + 0.5 * (XX - w + 5) + 1.0 * (vn(XX / 1.2, YY / 4.0, 1.0, 91) - 0.5), 2))
    T.put(on & (vn(XX / 3.0, YY / 0.9, 1.0, 92) > 0.78), 'jp_cherrybark', 4.0)
    if art:
        B = [([(2, 12), (8, 8), (15, 6), (23, 6)], 1.4, 60), ([(1, 5), (7, 2), (14, 0), (22, -1)], 1.0, 61), ([(4, 20), (8, 17), (13, 17)], 1.0, 62)]
    else:
        B = [([(2, 24), (6, 20), (9, 15), (11, 10)], 1.2, 60), ([(1, 14), (3, 8), (6, 3), (8, -1)], 1.0, 61), ([(4, 31), (8, 28), (12, 28)], 1.0, 62)]
    spray(T, [bough(*b) for b in B])


# ---- the people on the slope

BONE, CHILD_BONE = 3.5, 3.0            # half an arm, shoulder to elbow and elbow to hand, the same in every pose: the grown-ups', the child's


def elbow(a, b, side, bone):
    """The elbow between shoulder a and hand b, on the clockwise side of the way from a to b for side 1; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * bone + 0.05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def reach(T, a, b, side, bone, ink, hand, more=(1, 0), thick=True):
    """An arm from the shoulder a over its elbow to the hand b, two pixels thick (the child's: one); the hand is two pixels, the second one `more` from the first."""
    path = []
    pts = [a, elbow(a, b, side, bone), b]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(int(np.floor(x0 + (x1 - x0) * i / n + 0.5)), int(np.floor(y0 + (y1 - y0) * i / n + 0.5))) for i in range(n + 1)]
    for u, v in path if thick else ():
        T.dot(u, v + 1, ink[0], ink[1] - 0.8)
    for u, v in path:
        T.dot(u, v, *ink)
    T.dot(*b, *hand)
    T.dot(b[0] + more[0], b[1] + more[1], hand[0], hand[1] - 0.4)


# a kneeling woman at the camera, facing right
A_HEAD = {'on': ['..hhhh..',
                 '.hhhhhh.',
                 'hhhsss..',
                 'hhSsses.',
                 '..Sssssn',
                 '...Sss..']}
A_BODY = ['...jjjj......',
          '..jjjjjj.....',
          '..jjjjjJ.....',
          '..jjjjjJ.....',
          '..ddddddddd..',
          '..dddd..DDd..',
          '.dddd....DD..',
          'kkk.....kkkk.']
AINK = dict(h=('jp_hair', 0.6), s=('jp_skin', 3.2), n=('jp_skin', 4.0), S=('jp_skin', 2.1), e=('jp_hair', 0.0), j=('jp_cloth_plum', 5.4), J=('jp_cloth_plum', 4.0), d=('jp_denim', 3.4), D=('jp_denim', 2.4), k=('jp_timber', 3.0))
B_HEAD = {'on': ['..hhhh..',
                 '.hhhhhh.',
                 '.hhsss..',
                 '.hSsses.',
                 '..Sssssn',
                 '...Sss..']}
B_BODY = ['..jjjj..',
          '.jjjjjJ.',
          '.jjjjjJ.',
          '.jjjjjJ.',
          '.jjjjjJ.',
          '..dddD..',
          '..ddDD..',
          '..dd.DD.',
          '..dd.KKK',
          '..kkk...']
BINK = dict(h=('jp_hair', 8.6), s=('jp_skin', 7.2), n=('jp_skin', 6.4), S=('jp_skin', 5.8), e=('jp_hair', 0.0), j=('jp_cloth_teal', 5.4), J=('jp_cloth_teal', 3.8), d=('jp_earth', 4.5), D=('jp_earth', 3.0), k=('jp_timber', 1.0), K=('jp_timber', 2.0))
C_HEAD = ['..hhhh.',
          '.hhhhhh',
          '.ssshhh',
          '.sesshh',
          'nsssShh',
          '..sSShh']
C_BODY = ['..jjjj..',
          '.Jjjjjj.',
          '.Jjjjjj.',
          '.Jjjjjj.',
          '.Jjjjjj.',
          '..ddddd.',
          '..dd.dd.',
          '..dd.dd.',
          '..DD.dd.',
          '.kkk.kkk']
CINK = dict(h=('jp_hair', 2.6), s=('jp_skin', 6.2), n=('jp_skin', 6.8), S=('jp_skin', 4.8), e=('jp_hair', 0.0), j=('jp_cloth_white', 6.0), J=('jp_cloth_white', 4.6), d=('jp_denim', 4.6), D=('jp_denim', 3.4), k=('jp_cloth_red', 4.6))
K_HEAD = ['..bbbb.',
          '.bbbbbb',
          'bbbbbbb',
          '.seshh.',
          'nsssS..',
          '..sS...']
K_BODY = ['.tttT.',
          '.tttT.',
          '.dddd.']
KINK = dict(b=('jp_cloth_blue', 5.4), h=('jp_hair', 1.6), s=('jp_skin', 5.6), n=('jp_skin', 6.2), S=('jp_skin', 4.2), e=('jp_hair', 0.0), t=('jp_cloth_red', 5.6), T=('jp_cloth_red', 4.4), d=('jp_cloth_blue', 4.0))


A_HEAD['down'] = ['..hhhh..',
                  '.hhhhhh.',
                  'hhhhsss.',
                  'hhSssss.',
                  '..Ssses.',
                  '...SsSn.']
A_HEAD['laugh'] = ['..hhh...',
                   '.hhhhs..',
                   'hhhsses.',
                   'hhSssssn',
                   '..SssFs.',
                   '...Ss...']
B_HEAD['down'] = ['..hhhh..',
                  '.hhhhhh.',
                  '.hhhsss.',
                  '.hhSsss.',
                  '..Ssses.',
                  '...SsSn.']
B_HEAD['laugh'] = ['..hhhh..',
                   '.hhhhhh.',
                   '.hhsss..',
                   '.hSsses.',
                   '..Sssssn',
                   '...SFS..']
C_UP = ['..hhhh.',
        '.ssshhh',
        '.seshhh',
        'nssshhh',
        '.sSShhh',
        '..sSShh']
K_UP = ['...bbbb',
        '..bbbbb',
        '.ssbbbb',
        '.esshh.',
        'nsssS..',
        '..sS...']
for ink in (AINK, BINK):
    ink['F'] = ('jp_cloth_white', 8.4)

LOOK = range(8, 18)                    # the poses in which the two friends look at the camera's screen
LAUGH = range(12, 16)


def tripod(T, cx, cy, f):
    for dx in (-3, 0, 4):
        for i in range(21):
            T.dot(cx + dx * i / 20, cy + 1 + (f - cy - 1) * i / 20, 'jp_tile', 1.8)
    T.sprite(['..k..', 'kkkkg', 'kkkkg'], cx - 2, cy, dict(k=('jp_tile', 1.4), g=('jp_steel', 6.0)))


def friends(T, art, p):
    """The older man with a phone and the kneeling woman at the camera; when the railcar has gone they look at the picture together."""
    f = PLAN[art]['foot']
    look, laugh = p in LOOK, p in LAUGH
    near = {7: 1, 8: 2, 17: 2, 18: 1}.get(p, 3 if look else 0)                    # how far he bends over her shoulder
    T.sprite(B_BODY[:5], 7 + (near > 0), f - 7, BINK)
    T.sprite(B_BODY[5:], 7, f - 2, BINK)
    T.sprite(B_HEAD['laugh' if laugh else 'down' if look else 'on'], 7 + near, f - 12 + near // 2, BINK)
    if not near:
        T.put(box(17, f - 17, 18, f - 15), 'jp_tile', 1.6)
        T.dot(17, f - 16, 'jp_day', 6.5)
        reach(T, (12, f - 9), (16, f - 14), 1, BONE, ('jp_cloth_teal', 6.4), ('jp_skin', 7.2))
    tripod(T, 28, f - 10, f)
    if 7 <= p <= 18:
        T.dot(26, f - 11, 'jp_day', 7.0)                                          # the picture on the camera's screen
        T.dot(26, f - 10, 'jp_celadon', 6.0)
    T.sprite(A_BODY, 15, f, AINK)
    T.sprite(A_HEAD['laugh' if laugh else 'down' if look else 'on'], 17 - (7 <= p <= 18), f - 8, AINK)
    if near:                                                                      # his hand on her shoulder
        reach(T, (12, f - 9), (17, f - 6), 1, BONE, ('jp_cloth_teal', 6.4), ('jp_skin', 7.2))
    reach(T, (20, f - 6), (24, f - 8) if laugh else (26, f - 9), 1, BONE, ('jp_cloth_plum', 6.4), ('jp_skin', 3.6), (0, -1) if laugh else (0, 1))


def riders(T, art, p):
    """A grown-up with a child on the shoulders: the child waves, holds on to the hat in the wind and points out the lark."""
    f, x = PLAN[art]['foot'], 46
    up = 10 <= p <= 17
    T.sprite(C_BODY, x, f, CINK)
    T.sprite(K_BODY, x + 1, f - 15, KINK)
    T.sprite(C_UP if up else C_HEAD, x + 1, f - 10, CINK)
    T.sprite(K_UP if up else K_HEAD, x, f - 18, KINK)
    # the child's near leg: over the grown-up's shoulder beside the hair, then down the chest to a small shoe in the grown-up's hand
    for r, c in ((15, 5), (14, 5), (13, 5), (12, 5), (11, 5), (10, 4), (9, 4), (8, 4)):
        T.dot(x + c, f - r, 'jp_cloth_blue', 4.6)
        T.dot(x + c + 1, f - r, 'jp_cloth_blue', 3.4)
    T.put(box(x + 3, f - 7, x + 5, f - 7), 'jp_cloth_green', 3.4)
    T.dot(x + 6, f - 7, 'jp_cloth_white', 4.4)
    T.put(box(x + 6, f - 6, x + 6, f - 6), 'jp_cloth_white', 4.4)
    T.put(box(x + 4, f - 6, x + 5, f - 6), 'jp_skin', 6.6)
    red, skin = ('jp_cloth_red', 6.6), ('jp_skin', 6.0)
    # the front arm goes beside the face, never over it; the other holds the hat; at rest a hand lies on the grown-up's hair, the elbow out
    if p >= 27 or p <= 3:
        reach(T, (x + 2, f - 17), (x - 3, f - 19 + (p // 2 % 2)), -1, CHILD_BONE, red, skin, (0, -1), False)
    elif up:
        reach(T, (x + 2, f - 17), (x - 3, f - 20), -1, CHILD_BONE, red, skin, (-1, -1), False)
    else:
        reach(T, (x + 2, f - 17), (x + 3, f - 15), 1, CHILD_BONE, red, skin, (1, 0), False)
    if 4 <= p <= 8:
        reach(T, (x + 5, f - 17), (x + 7, f - 22), 1, CHILD_BONE, red, skin, (-1, 0), False)


# ---- the skylark: it goes up out of the flowers, across in front of the railcar, sings high up, and drops back into the field

LARK = {'up': ['.d....', '.dd.hn', '.bbbw.', 'bt....'],
        'low': ['....hn', '.bbbw.', 'bddt..', '..d...'],
        'drop': ['b.....', 'tbd...', '.bbdd.', '..bwh.', '....n.']}
LINK = dict(b=('jp_skylark', 4.0), d=('jp_skylark', 2.4), h=('jp_skylark', 5.0), w=('jp_skylark', 9.0), n=('jp_skylark', 1.6), t=('jp_skylark', 9.0))
FLY = {True: {26: (31, 45), 27: (32, 41), 28: (33, 36), 29: (34, 30), 30: (36, 19), 31: (37, 13), 0: (37, 8), 1: (38, 8), 2: (38, 8), 3: (38, 7), 4: (39, 7), 5: (39, 6), 6: (40, 6), 7: (40, 5), 8: (41, 5), 9: (41, 4), 10: (42, 4), 11: (42, 4), 12: (43, 3),
              13: (43, 3), 14: (43, 3), 15: (44, 3), 16: (44, 4), 17: (43, 8), 18: (42, 14), 19: (41, 20), 20: (39, 27), 21: (37, 34), 22: (35, 41), 23: (34, 46)},
       False: {26: (36, 53), 27: (38, 49), 28: (41, 44), 29: (45, 40), 30: (52, 32), 31: (56, 23), 0: (57, 15), 1: (57, 14), 2: (57, 13), 3: (57, 12), 4: (58, 11), 5: (58, 11), 6: (57, 10), 7: (57, 10), 8: (57, 9), 9: (57, 9), 10: (57, 8), 11: (58, 8), 12: (58, 8),
               13: (57, 7), 14: (57, 7), 15: (58, 7), 16: (58, 8), 17: (57, 11), 18: (56, 16), 19: (56, 22), 20: (51, 32), 21: (47, 37), 22: (42, 43), 23: (38, 50)}}


def lark(T, art, p):
    if p in FLY[art]:
        x, y = FLY[art][p]
        down = 17 <= p <= 23
        T.sprite(LARK['drop' if down else 'low' if p % 2 else 'up'], x, y + 2, LINK, flip=down)


# ---- the wind of the railcar

def lean(T, art, p):
    """Beside the railcar the tops of the flowers lean after it by a pixel, and stand up again when it has gone."""
    if p not in NOSE or not 1 <= p <= 9:
        return
    a, b = NOSE[p] + 14, NOSE[p] + 54
    rail = PLAN[art]['rail']
    on = (XX >= a) & (XX < b) & (XX < 57) & (((YY >= rail + 3) & (YY <= rail + 7)) | ((YY <= rail - 5) & (YY >= rail - 9)))
    moss = T.index('jp_moss'), T.index('jp_rapeseed'), T.index('jp_grass')
    st, nm = shifted(T.step, -1, 0), shifted(T.name, -1, 0)
    on &= np.isin(T.name, moss) & np.isin(nm, moss)
    T.step[on], T.name[on] = st[on], nm[on]


# petals and flowers lifted by it: the pose each goes up, its column, rows above the rail, how far it is carried, how high, and whether it is cherry
LIFT = [(3, 44, -5, -12, 9, 1), (4, 36, -6, -14, 11, 0), (5, 50, -4, -15, 8, 0), (5, 31, -7, -9, 7, 1), (6, 41, -4, -13, 10, 0), (7, 34, -5, -10, 12, 1), (8, 48, -6, -12, 7, 1), (9, 26, -5, -8, 8, 0)]


def petals(T, art, p):
    rail = PLAN[art]['rail']
    for i, (go, x, up, far, high, pink) in enumerate(LIFT):
        t = (p - go) % BEATS
        if t < 9:
            u = t / 9.0
            q, r = x + far * (1 - (1 - u) ** 2), rail - up - high * np.sin(np.pi * min(1, 1.15 * u)) ** 0.8 + 2 * u
            if q < 28 and r > PLAN[art]['foot'] - 18:                       # none beside the two friends' faces
                continue
            T.dot(q, r, *(('jp_sakura', 8.8) if pink else ('jp_rapeseed', 7.6)))
            if t % 3 == 1 and pink:
                T.dot(q + 1, r, 'jp_sakura', 7.0)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.put(YY >= 0, 'jp_day', whole(sky_steps(P['sky'], YY), 4))
        rail = P['rail']
        ridge = np.tile(np.interp(np.arange(N), [c for c, _ in P['ridge']], [r for _, r in P['ridge']]), (N, 1))
        woods(T, ridge, 21, rail - 2)
        for i, (x, top, half) in enumerate(P['trees']):
            cherry(T, x, top, half, rail - 7, 31 + 9 * i, 1.35 if art else 1.0, art and half > 6)
        flowers(T, rail - 9, rail - 4, 51, dim=1.2, first=1.8, grow=1.1)
        slope(T, art)
        railway(T, art)
        flowers(T, rail + 4, P['near'], 55, first=1.9)
        flowers(T, P['foot'] - 7, 63, 57, first=2.6, x0=57, dim=0.4, size=2)
        _STILL[art] = T
    return _STILL[art].copy()


def scene(p, art):
    T = still(art)
    lean(T, art, p)
    car(T, art, p)
    spur(T, art)
    petals(T, art, p)
    near_tree(T, art)
    lark(T, art, p)
    friends(T, art, p)
    riders(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'forenoon')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_day', i / 10))) for t in TEXT for i in range(18, 101)) >= 4.55
    skies = {'day': [(y, pk.shade('jp_day', s)) for y, s in PLAN[False]['sky'] if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
