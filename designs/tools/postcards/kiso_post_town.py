"""kiso-post-town: a stone lane climbs between dark timber inns in the Kiso Valley, a waterwheel turns, and a swallow comes home to its nest over the heads of two walkers; Japan, on a 64x64 LED panel.

The picture. Late afternoon in the first days of April, in a steep valley. The sun is low, behind us on the left. The inns on the left stand in lilac shade, the wheel, the inn above it and the houses at the bend in warm light; a paler wooded ridge with
dark cedars closes the view, and one late plum is still in flower. The lane is paved, level as far as the trough, then one steady climb and a bend to the right. On the left, under the low roof between the floors, a band of plain plaster carries the
swallows' mud nest; below it are a lattice with lamplight behind, an open door with a plain teal curtain, split wood, a pot of flowers and a pair of red trainers. The people wear modern clothes: an innkeeper in a white shirt and a blue apron, a woman with a
teal cap and a purple day pack, an older man with a green hat and a blue one. No inn, curtain or board carries a mark.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). At frame 0 the swallow hangs at the nest with three beaks open, the woman points and all three look up. The swallow drops away over their heads and follows the
lane round the bend. The older man holds his bottle under the water from the wheel and drinks, the innkeeper sweeps, the woman turns to look. Then the swallow comes back round the bend, everybody looks up, and it lands.

How the loop closes. The swallow leaves by the bend, out of sight behind the wheel, and comes back the same way: a feeding trip shortened to about three seconds. The walkers never walk, so nobody has to jump back: they rest at the trough and only
turn. The wheel turns six of its fifteen paddles, which is two of its five arms, so it looks the same at the join, and the water's streaks run by whole lengths.

The face. The clock and the date stand on plain sky. The ridge, the houses at the bend and the plum sit lower than in the art and the inns' eaves are lower, so that the sky stays open between them; the wheel, the people and the swallow are the same drawings.
The swallow keeps to rows 35-44, and nothing changes at columns 10-54 above row 28.

The place. A post town of the kind that stands along the old Nakasendo road in the Kiso Valley, from written sources: Magome's lane is stone-paved and climbs for some 600 m between timber inns, with water channels and wooden waterwheels beside it, and
the inns of Tsumago and Narai have lattice fronts, deep eaves and jutting upper floors. This is no one house or corner of them; the bend, the houses and the wheel are invented. Swallows come back to Japan in March and April; young ones that early are the picture's
own licence.

Scale. One camera per version, the eye 1.6 m up. The near inn stands 4.5 m to the side, 5.7 m to the upper eave in the art and 4.9 on the face. The slope is 0.36 in the art and 0.29 in the other version, about three times the real one, so that it is seen to climb. The people are 18 rows, about 10 px a metre;
the wheel is 21 rows, some 2.6 m if it stood a little beyond them. The swallow is 11 or 12 px across near the nest and 5 at the bend, several times its real size, as the story hangs on it.

New here: the ramps marked "this design's own" in the list; `wall`, `spot`, `eave`, `pent`, `rim` (inns along a lane from one camera), `lane` with `ground` and `middle` (a climb and a bend), `wheel` (a drum of paddles laid in slices), `water`, `bend` (houses with stone-weighted shingle roofs),
`swallows` with `BIRD` and `FLIGHT`. `tube` and the jp_* ramps are from himeji_blossom.py, `limb` here has its own `elbow`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kiso-post-town'
FRAMES, SPEED = 48, 200
META = {"title": "The Old Post Road", "category": "creative",
        "description": "A stone lane climbs between dark timber inns in the Kiso Valley, Japan, in low April sun. A waterwheel turns, and two walkers stop to watch a swallow feed its young under the eaves. "
                       "#japan #swallow #pixelart"}
# the series' text pairs (from himeji_blossom.py, as are the jp_* ramps not marked here): dark for pearl, day, dawn, mist and snow skies; light for dusk, night, dark sea and lamplit rooms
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
    # this design's own: late sun over a valley, soft blue (0-3), pearl (4-6), warm cream (8-10)
    'jp_lateday': pk.make_ramp(['#4A6896', '#7496B8', '#A2B6C2', '#D0C4B8', '#EED2AC', '#FCE8C8']),
    # this design's own: a wooded ridge through a valley's haze, slate violet (0-2), sage (4-6), straw (8-10)
    'jp_ridge': pk.make_ramp(['#46567A', '#5E7088', '#7C8C8E', '#A2A68E', '#CCC092', '#EEDCAE']),
    # this design's own: old timber in low sun, umber (0-3), russet brown (4-6), honey (8-10)
    'jp_suntimber': pk.make_ramp(['#24182A', '#46302E', '#745036', '#A67646', '#D6A664', '#F8D89A']),
    # this design's own: old timber in evening shade, ink violet (0-2), lilac brown (4-6)
    'jp_shadetimber': pk.make_ramp(['#1A1630', '#302A46', '#4A425C', '#6C6078', '#968A9C', '#C8BEC6']),
    # this design's own: paving in the low sun, and in shade
    'jp_sunpaving': pk.make_ramp(['#463C4C', '#6E605E', '#9A8872', '#C4AA82', '#E4CA9A', '#FAEABE']),
    'jp_shadepaving': pk.make_ramp(['#262A48', '#3C4264', '#585E80', '#7A7E9A', '#A4A6B6', '#D0D0D4']),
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
})
FINE = ('jp_lateday', 'jp_ridge', 'jp_pearl', 'jp_day', 'jp_dawn', 'jp_gold', 'jp_dusk', 'jp_night', 'jp_snowsky', 'jp_mist', 'jp_moat', 'jp_river', 'jp_sea', 'jp_bay', 'jp_darksea', 'jp_spark', 'jp_pool', 'jp_pond', 'jp_stream', 'jp_snow',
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
    best, along, off = np.full((N, N), 99.0), np.zeros((N, N)), np.zeros((N, N))
    for k in range(len(line) - 1):
        (x0, y0), (x1, y1) = line[k], line[k + 1]
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        ex, ey = XX - x0 - q * dx, YY - y0 - q * dy
        s = (run[k] + q * (run[k + 1] - run[k])) / run[-1]
        d_ = np.hypot(ex, ey) / (r1 + (r0 - r1) * (1 - s) ** 0.8)
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, s * run[-1], along)
        off = np.where(new, np.where(ey * -dx + ex * dy >= 0, 1, -1) * d_, off)
    return along, off, best


# ---- the plan of each version

# level: the row of the eye; mid: the column the lane runs toward; eave: metres from a near inn's foot to its upper eave; crest: the ridge's skyline as (column, row) points;
# climb: the slope of the lane beyond the trough; sky: (row, step) stops on jp_lateday; far: rows the houses at the bend sit lower than in the art; plum: column, row and size of the tree in flower
PLAN = {
    True: dict(level=46, mid=35, eave=5.7, climb=0.36, far=-4, plum=(31, 25, 0.95),
               sky=[(0, 2.2), (10, 3.4), (20, 5.6), (30, 7.0)],
               crest=[(0, 2), (8, 6), (15, 9), (22, 13), (28, 15), (34, 14), (41, 10), (48, 8), (55, 4), (63, 1)]),
    False: dict(level=46, mid=35, eave=4.9, climb=0.29, far=2, plum=(31, 32, 0.8),
                sky=[(0, 2.0), (12, 2.4), (24, 3.4), (30, 4.6)],
                crest=[(0, 12), (5, 18), (9, 24), (14, 26.4), (22, 28.2), (30, 28.6), (38, 28), (46, 26.6), (53, 25), (57, 20), (63, 12)]),
}
EYE, LENS, SIDE, LIP = 1.6, 50.0, 4.5, 0.9          # the eye's height, the lens, how far each row of inns stands from the lane's middle, how far their eaves reach: metres
FLAT = 5.5                                          # the ground is level as far as the trough, then climbs


def ground(art, z):
    return PLAN[art]['climb'] * np.maximum(np.asarray(z, float) - FLAT, 0)


def spot(art, x, h, z):
    """Where a point x metres right of the lane's middle, h up and z away stands on the panel."""
    P = PLAN[art]
    return P['mid'] + x * LENS / z, P['level'] + (EYE - h) * LENS / z


def wall(art, side, z0, z1):
    """An inn's front along the lane, left (-1) or right (1): its columns, and each pixel's distance and height in metres."""
    P = PLAN[art]
    s = np.maximum(side * (XX + 0.5 - P['mid']) / SIDE, 1e-3)
    z = LENS / s
    return (z >= z0) & (z < z1), z, EYE + (P['level'] - YY - 0.5) / s


# ---- the valley

def valley(T, art):
    """The ridge that closes the view: paler with distance, its left flank in shade and its right one in the sun, bare larches in rows of fine strokes and dark cedars among them."""
    P = PLAN[art]
    T.put(YY >= 0, 'jp_lateday', whole(sky_steps(P['sky'], YY), 4))
    crest = np.round(curve(P['crest'], XX) - 1.6 * vn(XX / 1.7, 0 * XX, 1.0, 4) * (np.abs(XX - 32) < 23 if not art else 1))
    on = YY >= crest
    d = YY - crest
    sun = np.clip((XX - 26) / 18.0, 0, 1)
    fold = vn((XX + 0.7 * YY) / 6.0, YY / 9.0, 1.0, 21)
    st = 3.0 + 1.9 * sun + 1.9 * (fold - 0.5) + 0.9 * (vn(XX, YY / 3.0, 1.0, 23) - 0.5) - 0.03 * d
    T.put(on, 'jp_ridge', whole(st, 2))
    for i, (x, r, tall) in enumerate([(3, 14, 9), (18, 15, 7), (21, 17, 6), (33, 18, 5), (43, 14, 8), (46, 13, 7), (57, 10, 8)] if art else [(3, 22, 8), (16, 31, 4), (20, 32, 4), (45, 31, 4), (60, 22, 8)]):
        for k in range(tall + 2):
            half = min(0.45 + 0.24 * k, 2.2) - 0.7 * (k % 3 == 0) * (k > 0)
            T.put((np.abs(XX - x) <= half) & (YY == r + k), 'jp_cedar', whole(3.0 + 1.0 * (XX > x) * (x > 30) + 0.5 * (k % 3 == 1), 2))


def cedars(T, art):
    """Dark cedars close behind the roofs, so that lit shingles and the tree in flower stand out."""
    top = curve([(0, 22), (20, 24), (26, 27), (32, 25), (38, 22), (44, 18), (50, 15), (63, 10)] if art else [(0, 30), (20, 31), (28, 33), (34, 31.5), (40, 31), (47, 29.4), (54, 28.4), (63, 18)], XX)
    saw = 2.6 * np.abs(((XX + 1.3 * np.sin(XX * 0.9)) / 3.4) % 1.0 - 0.5) * 2 + 1.4 * vn(XX / 3.0, 0 * XX, 1.0, 31)
    if not art:
        saw = 0.6 * saw
    on = YY >= np.round(top + saw - 1)
    T.put(on, 'jp_cedar', whole(1.7 + 1.5 * np.clip((XX - 28) / 20.0, 0, 1) + 1.6 * (vn(XX / 1.3, YY / 2.6, 1.0, 33) - 0.5), 2))


# the houses at the bend stand square to us. T shingle in the sun, t in its lower course, R the ridge board, o a stone on it, O a stone's shade, E the eave's shade, W a lit wall, w the same lower down,
# b a lattice bar, d the dark between, D an open door, P pale plaster, F a flower pot, f its flowers, S the stone footing
BEND_A = ['....RRRRRRRRRRRR....',
          '...TTToTTTTToTTTT...',
          '..TTTTTTTTTTTTTTTT..',
          '..ToTTTToTTTTTToTT..',
          '.tttttttttttttttttt.',
          '.EEEEEEEEEEEEEEEEEE.',
          '..WPPPPWdbdbdWPPPW..',
          '..WPPPPWdbdbdWPPPW..',
          '..WWWWWWWWWWWWWWWW..',
          '.tttttttttttttttttt.',
          '..EEEEEEEEEEEEEEEE..',
          '..WdbdbdbWDDDWPPPW..',
          '..WdbdbdbWDDDWPPPW..',
          '..WdbdbdbWDDDWwwwW..',
          '..SSSSSSSSSSSSSSSS..',
          '..SSSSSSSSSSSSSSSS..']
BEND_B = ['...RRRRRRRRRRR..',
          '..TTTTToTTTTTo..',
          '..ToTTTTTTTTTTT.',
          '.tttttttttttttt.',
          '.EEEEEEEEEEEEEE.',
          '..WdbdbdWPPPPPW.',
          '..WdbdbdWPPPPPW.',
          '..WWWWWWWWWWWWW.',
          '.tttttttttttttt.',
          '..EEEEEEEEEEEEE.',
          '..WPPPWdbdbdbdW.',
          '..WPPPWdbdbdbdW.',
          '..SSSSSSSSSSSSS.',
          '..SSSSSSSSSSSSS.']
TILE = dict(R=('jp_suntimber', 3.0), T=('jp_steel', 5.0), t=('jp_steel', 6.4), o=('jp_paving', 7.6), O=('jp_paving', 3.0), E=('jp_suntimber', 0.8), W=('jp_suntimber', 5.0), w=('jp_suntimber', 4.0), b=('jp_suntimber', 5.6),
            d=('jp_suntimber', 1.8), D=('jp_lamp', 5.0), P=('jp_plaster', 6.8), S=('jp_stone', 3.4))


def bend(T, art):
    dy = PLAN[art]['far']
    T.sprite(BEND_B, 41, 35 + dy + (0 if art else 2), TILE)
    T.sprite(BEND_A, 24, 40 + dy, TILE)


def plum(T, art):
    """One late plum in flower, still in the sun: loose rose bunches on dark crooked wood that shows between them."""
    x, y, k = PLAN[art]['plum']
    foot = y + (11 if art else 9)
    limbs = [([(x, foot), (x - 0.6, y + 6), (x + 0.6, y + 2), (x - 0.6, y - 3)], 0.8), ([(x - 0.4, y + 6), (x + 3, y + 2.4), (x + 5.4, y - 1)], 0.6), ([(x - 0.4, y + 6), (x - 3, y + 3), (x - 5, y)], 0.6)]
    wood = np.zeros((N, N), bool)
    for pts, r in limbs:
        wood |= tube(pts, r, 0.5)[2] <= 1
    T.put(wood, 'jp_cherrybark', whole(1.8 + 1.4 * (YY > y + 5), 2))
    for i in range(int(20 * k)):
        a, q = 2 * np.pi * float(_hash(i, 1, 41)), float(_hash(i, 2, 41)) ** 0.5
        cx, cy = round(x + 6.4 * k * q * np.cos(a)), round(y + 4.4 * k * q * np.sin(a))
        r = 1.0 + 0.7 * float(_hash(i, 3, 41))
        d = np.hypot((XX - cx) / (r * 1.2), (YY - cy) / (r * 0.85)) + 0.5 * (_hash(XX - cx, YY - cy, i) - 0.5)
        on = (d < 1) & ~(wood & (YY > y - 1) & (YY <= y + 4))
        T.put(on, 'jp_sakura', whole(np.clip(6.6 + 0.5 * (cx - x) / 5 - 0.35 * (cy - y) - 1.0 * (YY - cy) + 1.2 * (_hash(XX - cx, YY - cy, i + 9) - 0.5), 3.6, 9.2), 2))


# ---- the inns along the lane

def left_inn(T, art):
    """The near inn, in shade: lattice with lamplight behind it, an open door, a plain band of plaster where the swallows build, a second floor under a deep eave."""
    P = PLAN[art]
    # the next inn up the lane, higher by the climb
    on, z, h = wall(art, -1, 14.6, 25)
    h = h - float(ground(art, 14.6))
    up = P['eave'] - 0.4
    on &= (h > -2.6) & (h < up)
    T.put(on, 'jp_shadetimber', 3.6)
    T.put(on & (h > 3.2) & (h < up - 0.6), 'jp_shadetimber', 1.8)
    T.put(on & (h <= 2.9), 'jp_plaster', whole(4.4 - 0.6 * (h < 0.6), 2))
    T.put(on & (h <= 0.2), 'jp_stone', 3.2)
    T.put(on & (np.abs(h - 3.1) < 0.35), 'jp_shadetimber', 2.0)
    eave(T, art, -1, 14.6, 25, up + float(ground(art, 14.6)), 'jp_shadetimber', 0.8, 4.2, 1.0)
    # the near one
    on, z, h = wall(art, -1, 4.0, 14.4)
    on &= (h > -0.2) & (h < P['eave'])
    T.put(on, 'jp_shadetimber', whole(2.6 + 0.8 * (vn(XX / 1.0, YY / 6.0, 1.0, 51) - 0.5), 2))
    upper = on & (h > 4.0) & (h < P['eave'] - 0.3)
    bars = upper & (h > 4.2)
    T.put(upper, 'jp_shadetimber', 4.0)
    T.put(bars & (XX % 3 != 0) & (XX < 12), 'jp_shadetimber', 1.0)
    T.put(bars & (XX % 3 == 0) & (XX < 12), 'jp_shadetimber', 4.6)
    T.put(bars & (XX >= 13) & (XX < 19), 'jp_plaster', whole(4.4 - 0.4 * (YY % 5 == 0), 2))
    band = on & (h > 1.95) & (h < 3.9)
    T.put(band, 'jp_plaster', whole(4.8 - 0.7 * (h > 3.4), 2))
    T.put(band & (h < 2.12), 'jp_shadetimber', 3.0)
    low = on & (h > 0.45) & (h <= 1.95)
    glow = np.clip(1.4 - 0.13 * np.abs(XX - 6) - 0.25 * np.abs(h - 1.3), 0, 1.4)
    T.put(low & (XX < 9) & (XX % 3 != 1), 'jp_paper', whole(1.8 + 0.12 * np.maximum(5 - XX, 0) + 0.5 * glow, 2))
    T.put(low & (XX < 9) & (XX % 3 == 1), 'jp_shadetimber', 1.6)
    door = on & (h > 0.1) & (h <= 2.0) & (XX >= 10) & (XX <= 17)
    T.put(door, 'jp_paper', whole(1.2 - 0.4 * (h < 0.4), 2))
    T.put(on & (h <= 0.45) & (XX < 10), 'jp_stone', 3.4)
    T.put(on & (h > 0.0) & (h < 2.0) & np.isin(XX, (9, 18)), 'jp_shadetimber', 3.8)
    # a door curtain in two plain lengths
    T.put(on & (h > 1.45) & (h <= 2.0) & (XX >= 10) & (XX <= 17) & (XX != 14), 'jp_cloth_teal', whole(3.4 - 0.8 * (XX % 2 == 0), 2))
    pent(T, art, -1, 4.0, 14.4, 3.75, 'jp_shadetimber', 0.8, 5.0)
    eave(T, art, -1, 4.0, 14.4, P['eave'], 'jp_shadetimber', 0.6, 4.6)


def eave(T, art, side, z0, z1, h, ramp, under, edge, out=0.8):
    """An upper eave seen from below: its dark underside with rafter ends, and the bright board along its rim."""
    a, b = [spot(art, side * SIDE, h - 0.35, z) for z in (z0, z1)], [spot(art, side * (SIDE - LIP), h, z) for z in (z1 * 0.97, z0 * out)]
    on = poly(a + b)
    T.put(on, ramp, under)
    T.put(on & (XX % 3 == 0), ramp, under + 1.2)
    rim(T, b[1], b[0], ramp, edge)


def pent(T, art, side, z0, z1, h, ramp, under, edge):
    """The low roof between the floors, seen edge on from below."""
    a, b = [spot(art, side * SIDE, h - 0.05, z) for z in (z0, z1)], [spot(art, side * (SIDE - LIP), h, z) for z in (z1 * 0.97, z0 * 0.8)]
    T.put(poly(a + b), ramp, under)
    rim(T, b[1], b[0], ramp, edge)


def rim(T, a, b, ramp, step):
    n = int(max(abs(a[0] - b[0]), abs(a[1] - b[1]))) * 3 + 1
    for i in range(n + 1):
        x, y = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
        T.dot(np.floor(x), np.floor(y) - 1, ramp, step)
        T.dot(np.floor(x), np.floor(y), ramp, step - 2.2)


def right_inn(T, art):
    """The inn across the lane, in the full sun, standing higher up the slope on a stone footing."""
    P = PLAN[art]
    b = 1.3
    on, z, h = wall(art, 1, 7.0, 17.5)
    h = h - b
    up = P['eave'] - 0.5
    T.put(on & (h > -3) & (h <= 0.0), 'jp_stone', whole(5.2 + 1.2 * (_hash(XX // 3, YY // 2, 61) - 0.5), 2))
    on &= (h > 0) & (h < up)
    T.put(on, 'jp_suntimber', whole(3.6 + 0.9 * (vn(XX / 1.0, YY / 6.0, 1.0, 62) - 0.5), 2))
    T.put(on & (h > 3.3) & (h < up - 0.6) & (XX % 2 == 1), 'jp_suntimber', 1.8)
    T.put(on & (h > 3.3) & (h < up - 0.6) & (XX >= 58), 'jp_plaster', 5.6)
    T.put(on & (h > 0.5) & (h < 2.0) & (XX % 2 == 0), 'jp_suntimber', 1.4)
    pent(T, art, 1, 7.0, 17.5, 2.7 + b, 'jp_suntimber', 1.0, 6.4)
    eave(T, art, 1, 7.0, 17.5, up + b, 'jp_suntimber', 1.0, 7.0)


# ---- the lane

def middle(z):
    """How far the lane's middle has swung to the right at z metres, in metres: straight at first, then the bend."""
    return 0.10 * np.maximum(np.asarray(z, float) - 15, 0) ** 1.5


def lane(T, art):
    """Paving in uneven courses, painted from the bend down to our feet; the left row's shadow lies over its left part."""
    P = PLAN[art]
    zs = np.geomspace(34, 2.6, 900)
    for z in zs:
        s = LENS / z
        r = int(np.floor(P['level'] + (EYE - ground(art, z)) * s))
        if not 0 <= r < N:
            continue
        x = (XX + 0.5 - P['mid']) / s - middle(z)
        on = (YY == r) & (np.abs(x) < SIDE + 0.2)
        T.put(on, 'jp_earth', whole(3.0 + 1.2 * (x > 0) + 0.8 * (vn(XX, YY, 2.0, 70) - 0.5), 2))
        wide = 2.7 if z > 7 else 2.7 + 0.6 * (7 - z)
        on = (YY == r) & (np.abs(x) < wide)
        c = np.floor(np.log(z) * 7.0)
        w = 0.62 + 0.3 * float(_hash(c, 0, 71))
        u = x / w + float(_hash(c, 1, 71)) * 5
        cell = np.floor(u)
        tone = 1.5 * min(1.0, s / 7.0) * (_hash(cell, c, 72) - 0.5)
        joint = ((u - cell) * w * s < 1.0) & (s > 4.4)
        r0 = int(np.floor(P['level'] + (EYE - ground(art, z * 1.03)) * LENS / (z * 1.03)))
        edge = 0.6 * (np.floor(np.log(z * 1.03) * 7.0) != c and r0 != r)      # the dark line between two courses
        lit = x > shade_line(z)
        T.put(on & lit, 'jp_sunpaving', whole(4.9 + tone - 1.4 * joint - edge, 2))
        T.put(on & ~lit, 'jp_shadepaving', whole(4.8 + 0.8 * tone - 1.2 * joint - edge, 2))


def shade_line(z):
    return -1.1 - 0.09 * np.asarray(z, float)


# ---- the wheel

WHEEL, WIDE = (54.6, 47.4, 10.6), 6.0                                      # its hub's column and row, and the radius to the paddles' ends
PADDLES, ARMS, PASS = 15, 5, 6                                # paddles, arms, and how many paddles go by in a loop


def wheel(p):
    """The overshot wheel at pose p, seen a little from the left: two rims of boards with sloping paddles between them, five arms, wet and dark where it comes up. Returns steps on a timber ramp, NaN where there is none."""
    q = 6
    g = (np.arange(N * q) + 0.5) / q
    X, Y = np.meshgrid(g, g)
    tone = np.full(X.shape, np.nan)
    turn = -2 * np.pi / PADDLES * PASS * p / BEATS
    n = 25
    for i in range(n):
        t = i / (n - 1.0)                                      # 0 the far rim, 1 the near one
        k = 0.92 + 0.08 * t
        a, b = (X - (WHEEL[0] - WIDE * (1 - t))) / k / 0.88, (Y - (WHEEL[1] - 0.8 * (1 - t))) / k
        r, ang = np.hypot(a, b) / WHEEL[2], np.arctan2(b, a) - turn
        wet = np.clip((b / WHEEL[2] + 0.4) / 1.1, 0, 1)
        lean = ang / (2 * np.pi) * PADDLES + 1.2 * (r - 0.8)
        u = np.mod(lean, 1.0)
        odd = _hash(np.floor(lean) % PADDLES, 0, 83)           # no two paddles are quite of one tone
        near = i == n - 1
        if not near:
            tone[(r > 0.70) & (r < 0.80)] = 0.8                   # the drum the paddles stand on, wet and dark
        paddle = (r > 0.68) & (r < 1.0) & (np.abs(u - 0.5) * 2 * np.pi / PADDLES * r * WHEEL[2] < 0.62)
        tone[paddle] = (6.4 + 1.2 * t + 2.2 * (odd - 0.5) - 2.6 * wet + 1.0 * near)[paddle]
        if not near:
            tone[paddle & (a > 0)] = 2.4                           # seen from inside, across the wheel
        if i in (0, n - 1):
            w = np.mod(ang / (2 * np.pi) * ARMS, 1.0)
            arm = (r < 0.80) & (np.abs(w - 0.5) * 2 * np.pi / ARMS * r * WHEEL[2] < 0.5)
            tone[arm] = 5.6 if near else 1.2
            ring = (r > 0.73) & (r < 0.88)
            tone[ring] = ((7.8 if near else 3.4) - 2.0 * wet - 0.6 * a / WHEEL[2])[ring]
            tone[r < 0.14] = 7.4 if near else 1.6
        else:
            tone[(r < 0.09)] = 1.8                             # the axle
    b = tone.reshape(N, q, N, q).transpose(0, 2, 1, 3).reshape(N, N, q * q)
    out = np.full((N, N), np.nan)
    on = np.isfinite(b).mean(-1) >= 0.5
    out[on] = np.nanmedian(b[on], axis=-1)
    return out


def flume(T, art):
    """The wet stone wall behind the wheel and the plank trough on a post that brings the stream over its top."""
    T.put((XX >= 45) & (YY >= 37) & (YY <= 57), 'jp_stone', whole(0.6 + 1.3 * _hash((XX + 2 * (YY // 3 % 2)) // 4, YY // 3, 84) + 0.4 * (YY % 3 == 0), 2))
    T.put(box(62, 37, 62, 58), 'jp_suntimber', 3.4)
    T.put(box(50, 34, 63, 34), 'jp_suntimber', 8.0)
    T.put(box(50, 35, 63, 35), 'jp_suntimber', 5.6)
    T.put(box(50, 36, 63, 36), 'jp_suntimber', 3.2)


def trough(T, art, p):
    """A long stone trough under the wheel, brim full, stirred where the water comes in."""
    T.put(box(42, 58, 63, 58), 'jp_stone', 8.0)
    T.put(box(44, 58, 63, 58), 'jp_stream', whole(5.4 + 1.2 * np.sin(XX * 1.1 + 2 * np.pi * p / 16) + 3.0 * np.exp(-((XX - 47) / 2.6) ** 2), 4))
    T.put(box(41, 59, 63, 59), 'jp_stone', 7.6)
    T.put(box(41, 60, 63, 63), 'jp_stone', whole(5.2 - 0.6 * (YY - 60) + 1.4 * (vn(XX / 2.0, YY / 1.5, 1.0, 81) - 0.5), 2))
    T.put(box(43, 60, 63, 63) & (vn(XX / 2.4, YY / 1.2, 1.0, 82) > 0.74), 'jp_moss', 3.6)


def water(T, p, front):
    """The stream: over the flume's lip on to the paddles (behind them), and from the lowest paddles in strings and drops into the trough (in front). All on one ramp."""
    run = lambda x, y, k: whole(6.8 + 1.7 * np.sin(2 * np.pi * (y / 8.0 - p / 8.0) + 2.3 * x + k), 4)          # noqa: E731
    if not front:
        for x, a, b in ((49, 34, 39), (48, 35, 42), (47, 37, 44)):
            T.put(box(x, a, x, b), 'jp_stream', run(x, YY, 0))
        return
    for x, a, b, k in ((49, 34, 37, 0.0), (48, 35, 39, 0.0), (47, 36, 42, 0.0), (44, 49, 57, 0.0), (46, 53, 57, 1.0), (47, 55, 57, 2.0), (50, 56, 57, 0.5)):
        T.put(box(x, a, x, b), 'jp_stream', run(x, YY, k))


# ---- people

# profile heads looking right. c cap or hat, C its shade, h hair, s skin, l lit front, n nose, S shaded skin, E ear, e eye, m mouth
HEADS = {
    'a': {'on': ['..ccccc..', '.ccccccc.', 'hhhCCCCCC', 'hhhhslel.', 'hhhEsslln', '.hhhSslm.', '..hhSss..', '....SS...'],
          'up': ['..cccc...', '.cccccCC.', 'hhccCllC.', 'hhhhslel.', 'hhhEsslln', '.hhhSslm.', '..hhSss..', '....SS...']},
    'b': {'on': ['..cccc...', '.cccccc..', 'CCCCCCCCC', '.hhhsses.', '.hhEssssn', '..hhsssm.', '...hSSs..', '....SS...'],
          'up': ['..cccc.C.', '.cccccCC.', '.ccCCsss.', 'CChhsses.', '.hhEssssn', '..hhsssm.', '...hSss..', '....SS...'],
          'sip': ['..cccc.C.', '.cccccCC.', '.ccCCsss.', 'CChhsses.', '.hhEssssn', '..hhssss.', '...hSss..', '....SS...']},
    'c': {'on': ['..hhhh...', '.hihhhh..', 'hhhhhsss.', 'hhhhsses.', 'hhhEssssn', '..hSsssm.', '...hSss..', '....SS...'],
          'up': ['..hhhh...', '.hihhhs..', 'hhhhhsss.', 'hhhhsses.', 'hhhEssssn', '..hSsssm.', '...hSss..', '....SS...'],
          'down': ['..hhhh...', '.hihhhh..', 'hhhhhhhs.', 'hhhhhsss.', 'hhhEsses.', '..hSssssn', '...hSsm..', '....SS...']},
}
# bodies from the shoulders down, looking right: P and p a day pack, j and J the jacket, d and D trousers, k shoes, w their soles, a and A an apron
PACK = ['.PPjjjj..',
        'PppjjjjJ.',
        'PppjjjjJ.',
        'PppjjjjJ.',
        'PppjjjjJ.',
        '.PPjjjJ..',
        '...dddd..',
        '...dddD..',
        '...dd.D..',
        '...dd.DD.',
        '..kkk.KK.']
APRON = ['..jjjj...',
         '.jjjjjJ..',
         '.jjjjjJ..',
         '.jjjaaaJ.',
         '..jaaaa..',
         '..jaaaa..',
         '..AaaaA..',
         '..AaaaA..',
         '...dd.D..',
         '...dd.D..',
         '..kkk.KK.']
INK = {
    'a': dict(c=('jp_cloth_teal', 5.8), C=('jp_cloth_teal', 3.8), h=('jp_hair', 0.8), s=('jp_skin', 3.2), l=('jp_skin', 3.9), n=('jp_skin', 4.4), S=('jp_skin', 2.2), E=('jp_skin', 3.8), e=('jp_hair', 0.0), m=('jp_skin', 1.8),
              j=('jp_cloth_yellow', 5.8), J=('jp_cloth_yellow', 4.2), P=('jp_cloth_plum', 3.8), p=('jp_cloth_plum', 5.2), d=('jp_denim', 3.8), D=('jp_denim', 2.4), k=('jp_cloth_red', 4.8), K=('jp_cloth_red', 3.4)),
    'b': dict(c=('jp_moss', 4.8), C=('jp_moss', 3.0), h=('jp_hair', 8.6), s=('jp_skin', 7.4), n=('jp_skin', 7.8), S=('jp_skin', 5.8), E=('jp_skin', 6.2), e=('jp_hair', 0.0), m=('jp_skin', 4.8),
              j=('jp_cloth_red', 5.4), J=('jp_cloth_red', 3.8), P=('jp_cloth_blue', 3.0), p=('jp_cloth_blue', 4.6), d=('jp_earth', 4.0), D=('jp_earth', 2.6), k=('jp_timber', 3.0), K=('jp_timber', 2.0)),
    'c': dict(h=('jp_hair', 0.8), i=('jp_hair', 3.0), s=('jp_skin', 6.6), n=('jp_skin', 7.2), S=('jp_skin', 5.0), E=('jp_skin', 5.4), e=('jp_hair', 0.0), m=('jp_skin', 3.2),
              j=('jp_cloth_white', 6.0), J=('jp_cloth_white', 4.2), a=('jp_cloth_blue', 3.8), A=('jp_cloth_blue', 2.6), d=('jp_denim', 1.8), D=('jp_denim', 1.0), k=('jp_cloth_green', 4.6), K=('jp_cloth_green', 3.2)),
}


BONE = 3.2                                          # half an arm, shoulder to elbow and elbow to the middle of the hand, the same for everybody and in every pose


def elbow(a, b, side):
    """The elbow between shoulder a and hand b for an arm that goes to `side` (1 right, -1 left): below a hand held out, behind one held low; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE + 0.05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(BONE ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def limb(T, a, b, side, ramp, step, skin):
    """An arm from the shoulder a over its elbow to the hand, whose middle b lies between pixels: two pixels thick, darker beneath, one at the wrist, and a hand of two by two."""
    path = []
    pts = [a, elbow(a, b, side), b]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n)), abs(y1 - y0) > abs(x1 - x0)) for i in range(n + 1)]
    x, y = int(np.floor(b[0])), int(np.floor(b[1]))
    path = [q for q in path if not (0 <= q[0] - x <= 1 and 0 <= q[1] - y <= 1)]
    for u, v, steep in path[:-1]:                                               # the second pixel lies in front of a steep part and under a level one
        T.dot(u + steep * side, v + (not steep), ramp, step - 1.2)
    for u, v, _ in path:
        T.dot(u, v, ramp, step)
    if not (0 <= u - x <= 1 or 0 <= v - y <= 1):                                # a wrist that would touch the hand by a corner only
        T.dot(min(max(u, x), x + 1), v, ramp, step - 0.6)
    for dx, dy, s in ((0, 0, 0.5), (1, 0, 0.5), (0, 1, 0), (1, 1, 0)):
        T.dot(x + dx, y + dy, 'jp_skin', skin + s)


def person(T, who, x, foot, head, flip, turn=None, rows=PACK):
    """One person: the body, then the head (`turn`: the way it looks, when that is not the body's way)."""
    T.sprite(rows, x, foot, INK[who], flip=flip)
    T.sprite(HEADS[who][head], x, foot - len(rows) + 1, INK[who], flip=flip if turn is None else turn)


def people(T, art, p):
    # the innkeeper, by the open door
    left = p >= 30 or p <= 6
    up = p >= 24 or p <= 12
    x, f = 7, 60
    person(T, 'c', x, f, 'up' if up else 'down', left, rows=APRON)
    # the broom
    sw = {14: 1, 15: 3, 16: 3, 17: 1, 18: 1, 19: 3, 20: 3, 21: 1}.get(p, 0)
    a, b = (x + 9, f - 14 + (13 <= p <= 21)), (x + 9 + sw * (13 <= p <= 21) + (13 <= p <= 21), f - 3)
    for i in range(14):
        T.dot(a[0] + (b[0] - a[0]) * i / 13.0, a[1] + (b[1] - a[1]) * i / 13.0, 'jp_rope', 6.6)
    T.sprite(['.R.', '.b.', 'bbB', 'bBb'], b[0] - 1, f + 1, dict(b=('jp_wood', 5.6), B=('jp_wood', 3.8), R=('jp_cloth_red', 3.6)))
    grip = min(10, round(9 + 0.55 * (b[0] - a[0]) - 0.6))                       # the hand goes with the handle
    limb(T, (x + 5, f - 9), (x + grip + 0.5, f - 7.5), 1, 'jp_cloth_white', 6.8, 6.2)
    # the walker who points
    x, f = 24, 61
    left = p >= 28 or p <= 9
    person(T, 'a', x, f, 'up' if up else 'on', left, turn=left or 15 <= p <= 21)
    if p >= 30 or p <= 6:
        limb(T, (x + 2, f - 9), (x - 2.5, f - 13.5), -1, 'jp_cloth_yellow', 6.8, 3.6)
    elif left:
        limb(T, (x + 2, f - 9), (x + 0.5, f - 4.5), -1, 'jp_cloth_yellow', 6.8, 3.6)
    else:
        limb(T, (x + 6, f - 9), (x + 7.5, f - 4.5), 1, 'jp_cloth_yellow', 6.8, 3.6)
    # the older walker at the trough
    x, f = 33, 62
    left = p >= 29 or p <= 8
    sip = 17 <= p <= 20
    person(T, 'b', x, f, 'sip' if sip else 'up' if up else 'on', left)
    bottle(T, p, x, f, left, sip)


def bottle(T, p, x, f, left, sip):
    sleeve = ('jp_cloth_red', 6.4, 7.2)
    if left:
        limb(T, (x + 2, f - 9), (x + 0.5, f - 4.5), -1, *sleeve)
        T.sprite(['K', 'k', 'k', 'k'], x - 1, f - 4, dict(K=('jp_steel', 8.0), k=('jp_cloth_teal', 6.4)))
    elif sip:
        limb(T, (x + 6, f - 9), (x + 9.5, f - 11.5), 1, *sleeve)
        T.sprite(['..kk', '.kk.', 'K...'], x + 8, f - 12, dict(K=('jp_steel', 8.0), k=('jp_cloth_teal', 6.4)))
    elif 13 <= p <= 16:
        limb(T, (x + 6, f - 9), (x + 9.5, f - 4.5), 1, *sleeve)
        T.sprite(['K', 'k', 'k', 'k'], x + 11, f - 3, dict(K=('jp_steel', 8.0), k=('jp_cloth_teal', 6.4)))
    else:
        limb(T, (x + 6, f - 9), (x + 7.5, f - 4.5), 1, *sleeve)
        T.sprite(['K', 'k', 'k', 'k'], x + 9, f - 4, dict(K=('jp_steel', 8.0), k=('jp_cloth_teal', 6.4)))


# ---- the swallows

# k the blue back, K its gloss, w the pale belly, r the rust throat, b the bill, all heading right
BIRD = {
    'cling': ['.......kkk..',
              '......KkkkB.',
              '.....Kkkrr..',
              '....KkkwwW..',
              '...KkkwwW...',
              '..kKkwwW....',
              '.kkkkW......',
              'kkkkk.......',
              'k...kk......',
              '.....k......'],
    'up': ['..k.........',
           '...kk.......',
           '....kKk.....',
           '.....kKkk...',
           'kkk..kkkkkk.',
           '...kkkkkkkrb',
           'kkkk.wwwwr..'],
    'down': ['kkk.....kkk.',
             '...kkkkkkkrb',
             'kkkkwkKkwr..',
             '....kKk.....',
             '...kk.......',
             '..k.........'],
    'mid': ['..kk....',
            'k..kKkk.',
            '.kkkkkkr',
            'k..www..'],
    'far': ['k.kk.',
            '.kkkr'],
}
FEATHER = dict(k=('jp_swallow', 2.2), K=('jp_swallow', 4.6), w=('jp_swallow', 9.2), W=('jp_swallow', 7.4), r=('jp_cloth_red', 3.4), b=('jp_hair', 0.0), B=('jp_hair', 0.0))
# pose: (drawing, column of its left edge, lowest row, heading left)
FLIGHT = {**{p: ('cling', 8, 44, True) for p in (30, 31, 0, 1, 2, 3, 4, 5, 6)}, 7: ('up', 10, 41, False), 8: ('down', 16, 44, False), 9: ('up', 26, 42, False), 10: ('mid', 34, 41, False), 11: ('far', 38, 40, False), 12: ('far', 41, 39, False),
          24: ('far', 41, 39, True), 25: ('far', 38, 40, True), 26: ('mid', 33, 41, True), 27: ('up', 25, 42, True), 28: ('down', 15, 43, True), 29: ('up', 10, 41, True)}


def swallows(T, art, p):
    # the mud cup and three open beaks of unlike height
    x, y = 1, 42
    T.sprite(['mmmMmmmM', 'mMMmmMM.', '.MmmMMM.'], x, y, dict(m=('jp_earth', 4.4), M=('jp_earth', 3.0)))
    wide = p >= 26 or p <= 8
    for i, (dx, r) in enumerate(((0, 1), (3, 0), (6, 1))):
        bob = 1 if wide and (p // 2 + i) % 4 == 0 else 0
        rows = ['.ky', 'kkr', 'kky'] if wide else ['kk.', 'kky']
        T.sprite(rows[:3 - bob] if wide else rows, x + dx, y - 3 - r * wide, dict(k=('jp_swallow', 2.2), y=('jp_cloth_yellow', 6.8), r=('jp_cloth_red', 4.6)))
        if wide and r:
            T.sprite(['kk'], x + dx, y - 3, dict(k=('jp_swallow', 2.2)))
    if p in FLIGHT:
        name, cx, foot, left = FLIGHT[p]
        T.sprite(BIRD[name], cx, foot, FEATHER, flip=left)


def shadows(T):
    """Late light from behind us on the left: long soft shadows up the lane to the right."""
    for x, f in ((25, 61), (35, 62)):
        for i in range(16):
            r = f - i // 6
            T.lift((YY == r) & (np.abs(XX - x - 3 - i) < 1.6) & T.isa('jp_sunpaving') & (T.step > 4.2), -2.2)


def props(T, art):
    # split wood stacked under the lattice, each piece its own cut end
    T.put(box(0, 52, 8, 57), 'jp_wood', 1.6)
    for j, r in enumerate((52, 55)):
        for i, x in enumerate(range(-j, 9, 3)):
            tone = 4.6 + 1.4 * float(_hash(i, j, 91))
            T.put(box(x, r, x + 1, r + 1) & (XX >= 0) & (XX < 9), 'jp_wood', tone)
            if 0 <= x < 9:
                T.dot(x, r, 'jp_wood', tone + 1.2)
    # a pot of flowers beside the door
    T.sprite(['.f.F.', 'fgFgf', '.gfg.', '.ppP.', '.ppP.', '..P..'], 18, 57, dict(f=('jp_cloth_red', 6.4), F=('jp_cloth_yellow', 6.4), g=('jp_grass', 4.0), p=('jp_cloth_blue', 5.6), P=('jp_cloth_blue', 4.0)))
    # trainers left on the stone by the door, a pot of flowers
    T.sprite(['.rr..rr', 'rrr.rrr', 'www.www'], 1, 59, dict(r=('jp_cloth_red', 5.4), w=('jp_paint_cream', 6.0)))


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        valley(T, art)
        cedars(T, art)
        bend(T, art)
        lane(T, art)
        plum(T, art)
        right_inn(T, art)
        left_inn(T, art)
        flume(T, art)
        shadows(T)
        props(T, art)
        im = np.zeros((N, N, 3))
        T.lay(im)
        _STILL[art] = im
    return _STILL[art]


def scene(p, art):
    im = still(art).copy()
    T = Tones()
    water(T, p, False)
    w = wheel(p)
    T.put(np.isfinite(w), 'jp_suntimber', np.where(np.isfinite(w), w, 0))
    water(T, p, True)
    trough(T, art, p)
    swallows(T, art, p)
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
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_lateday', i / 10))) for t in TEXT for i in range(20, 101)) >= 4.55
    skies = {'late afternoon': [(y, pk.shade('jp_lateday', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
