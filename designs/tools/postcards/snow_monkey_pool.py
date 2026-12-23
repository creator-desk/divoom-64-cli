"""snow-monkey-pool: a troop of Japanese macaques at ease in a steaming pool in a snowy valley of Nagano, and two young ones with a snowball; Japan, on a 64x64 LED panel.

The picture. A rocky warm pool in a narrow valley under grey-blue snow light: two steep pale slopes, cedars under snow at both sides, a leafless tree, a bank of snow, dark wet boulders with snow on top. Four grown macaques
sit in grey-green water to the chest: a pair, one parting the fur on the other's shoulder; the elder in the middle; one by the far rock. Two young ones run along the far edge. No person and nothing built is in view.

From written sources. Japanese macaques are 52-57 cm long in the body with a stub of a tail of 8-9 cm, brown to grey, with a bare pinkish face; the coat grows thicker as it gets colder, and they stand -20 C. They walk on all fours.
They bathe in the valley of Jigokudani, at about 850 m between steep slopes with snow for four months of the year, most in the coldest weeks; females groom one another all year; young ones roll snowballs for play.
The pool there was built for the monkeys; the one here is drawn as a natural pool among boulders. Coat: grey brown with a pale ruff; face: rose brown, never red.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). A young one rolls a snowball along the edge and another chases it. The ball tips over the edge and plops in beside the dozing elder.
The young ones look down; the elder opens its eyes; they bolt over the near side of the right boulder and drop behind its crest. The elder stands up on all fours and shakes its coat, left, right and left, each held for 0.6 s, in a spray of drops, while the pair and the far
one blink. The young ones peep over the boulder. The elder sinks back to the chest with a sigh of steam and shuts its eyes.

How the loop closes. The young ones run home behind the bank of snow, heads and backs showing over it, go round the left boulder and come out in front with a new small ball that grows as it rolls. The first ball has melted in
the warm water. Steam rises by a whole number of its own repeats and the flakes fall by exactly one of theirs.

Scale. The near ones about 40 px a metre: the elder's head 13 px with its ruff, its face 7, 20 px across the back; the far one 9 px across the head; the young ones, farther off and half grown, 13 px long.

The face. The clock and date have the plain misty slopes behind them. The edge lies at row 38, the troop below it; flakes keep to the side columns and nothing moves above row 28 between columns 10 and 54. The art version lifts the edge to
row 30 and opens the valley above it. The animals are the same drawings in both.

Ramps of this design: `jp_springpool` (warm grey-green water), `jp_wetrock` (wet boulders), `jp_macaqueface` (rose brown). Helpers to reuse: `coat` and `fur`, `cedar` with `settle_snow`, `rock`, `steam`, `sigh`, `wade`, `skewed`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'snow-monkey-pool'
FRAMES, SPEED = 48, 200
META = {"title": "Snow Monkeys", "category": "nature",
        "description": "In a snowy valley in Nagano, Japan, a troop of macaques dozes in a steaming pool until two young ones roll a snowball over the edge. "
                       "#japan #snowmonkey #pixelart"}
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
    # a warm mineral pool in a snowy valley, grey green; this design's own
    'jp_springpool': pk.make_ramp(['#18262A', '#2F413E', '#525F53', '#838C77', '#B5B89D', '#E6E4CE']),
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
    # wet boulders beside warm water, blue black to slate; this design's own
    'jp_wetrock': pk.make_ramp(['#151C2A', '#263140', '#3E4A56', '#626C74', '#939A9C', '#CCD0CC']),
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
    # a macaque's bare face in winter, rose brown and never red; this design's own
    'jp_macaqueface': pk.make_ramp(['#38222A', '#61413C', '#8F6153', '#B78771', '#DBB299', '#F6DCC6']),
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
FINE = ('jp_pearl', 'jp_day', 'jp_dawn', 'jp_gold', 'jp_dusk', 'jp_night', 'jp_snowsky', 'jp_mist', 'jp_moat', 'jp_river', 'jp_sea', 'jp_bay', 'jp_darksea', 'jp_spark', 'jp_pool', 'jp_springpool', 'jp_pond', 'jp_stream', 'jp_snow',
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
    """A thick line through (x, row) points, tapering from radius r0 to r1: for each pixel its distance off the middle (inside below 1) and which side of it, from -1 to 1."""
    pts = np.array(pts, float)
    t = np.linspace(0, len(pts) - 1, (len(pts) - 1) * per + 1)
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    i = np.minimum(t.astype(int), len(pts) - 2)
    f = (t - i)[:, None]
    a, b, c, d = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
    line = 0.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
    best, off = np.full((N, N), 99.0), np.zeros((N, N))
    for k in range(len(line) - 1):
        (x0, y0), (x1, y1) = line[k], line[k + 1]
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        ex, ey = XX - x0 - q * dx, YY - y0 - q * dy
        d_ = np.hypot(ex, ey) / (r0 + (r1 - r0) * (k + q) / (len(line) - 1))
        new = d_ < best
        best, off = np.where(new, d_, best), np.where(new, ex, off)
    return best, off


# ---- the plan of each version: rows and columns on the panel

# edge: the row the young ones run on, along the far side of the pool; sky: stops; near: how far the near troop sits below the edge; ridge: the bank of snow behind the edge, as (column, rows above the edge)
PLAN = {
    True: dict(edge=30, sky=[(0, 3.2), (12, 4.2), (24, 4.6)], sit=28, back=16,
               left=[(-20, -30), (4, -8), (20, 5), (33, 17), (40, 24)], right=[(26, 24), (37, 13), (50, 0), (63, -13)], slope=(1.9, 3.2)),
    False: dict(edge=38, sky=[(0, 3.7), (14, 4.2), (28, 4.5)], sit=21, back=13,
                left=[(-20, -30), (0, -7), (17, 9), (30, 24), (40, 32)], right=[(24, 32), (38, 17), (52, 3), (63, -10)], slope=(3.35, 3.6)),
}


# ---- the valley

def slopes(T, art):
    """The two steep sides of a narrow valley running back into the snow light: pale slopes, with leafless woods as a faint grain."""
    P = PLAN[art]
    a, b = P['slope']
    for i, (side, add) in enumerate((('right', 0.3), ('left', 0.0))):
        top = curve(P[side], XX) + 1.6 * vn(XX / 3.0, 0 * XX, 1.0, 11 + i)
        on = (YY >= top) & (YY <= P['edge'])
        t = np.clip((YY - 2) / (P['edge'] - 2), 0, 1)
        st = a + (b - a) * t + add
        run = (XX + YY * (-0.9 if side == 'left' else 0.9))
        grain = vn(run / 2.2, YY / 5.0, 1.0, 21 + i) - 0.5
        st = st + (1.5 if art else 0.45) * grain
        T.put(on, 'jp_snowsky', whole(np.maximum(st, 1.2 if art else 3.2), 4))


def cedar(T, x, top, foot, half, seed, lit=0.0):
    """A cedar under snow: a narrow spire of drooping boughs of unlike length, left and right by turns, each with a dark ragged underside and a cushion of snow."""
    n = max(2, int((foot - top) / 2.4))
    for k in range(n - 1, -1, -1):
        u = (k + 0.6) / n
        side = 1 if k % 2 else -1
        y = top + (foot - top) * k / n + 1.0
        for s_, less in ((-side, 0.62), (side, 1.0)):
            reach_ = (0.8 + half * u ** 0.85) * less * (0.75 + 0.5 * float(_hash(k, 2 + s_, seed)))
            for d in range(0, int(reach_ + 0.7) + 1):
                q = y + 0.45 * d + (0 if s_ == side else 1)
                deep = 3 if d < reach_ * 0.6 else 2
                for h in range(deep):
                    T.dot(x + s_ * d, q + 1 + h, 'jp_cedar', 1.3 + 1.7 * float(_hash(x + s_ * d, int(q) + h, seed + 5)) + lit)
                if u > 0.2 and d >= 1 - (half < 2.5) and _hash(k, 6 + s_, seed) > 0.22:
                    T.dot(x + s_ * d, q, 'jp_snow', 2.7 + 0.7 * float(_hash(k, d, seed)) + (0.5 if s_ > 0 else 0) + 0.3 * lit)
    for y in range(int(top) - 1, int(top) + 2):
        T.dot(x, y, 'jp_cedar', 2.0 + lit)


def bare(T, pts, r0, tone, snow=None):
    """A leafless trunk or bough, with a thin line of snow along its upper side."""
    on = tube(pts, r0, 0.45)[0] <= 1.0
    if snow is not None:
        T.put(shifted(on, 0, -1) & ~on & (_hash(XX, YY, 3) > 0.25), 'jp_snow', snow)
    T.put(on, 'jp_stone', tone)


def rock(T, pts, seed, tone=2.0, snow=(2.0, 4.0), cap=3.2, line=99):
    """A boulder: a few leaning faces of dark wet stone, and snow lying uneven on whatever faces up, above the row `line`."""
    on = poly(pts)
    cells = [(pts[0][0] + (pts[len(pts) // 2][0] - pts[0][0]) * float(_hash(i, 1, seed)), min(q[1] for q in pts) + (max(q[1] for q in pts) - min(q[1] for q in pts)) * float(_hash(i, 2, seed))) for i in range(6)]
    d = np.stack([np.hypot((XX - x) * 1.0 + 0.35 * (YY - y), (YY - y) * 0.75) for x, y in cells])
    i = np.argsort(d, 0)
    near = np.sort(d, 0)
    st = tone + 1.5 * (_hash(i[0], 0 * XX, seed + 3) - 0.4) - 0.9 * (near[1] - near[0] < 0.8) + 0.5 * (vn(XX, YY, 2.0, seed) - 0.5)
    T.put(on, 'jp_wetrock', whole(np.clip(st, 0.3, 4.8), 2))
    if cap:
        top = np.where(on.any(0), on.argmax(0), 99)[None, :]
        deep = cap * (0.55 + 0.9 * vn(XX / 3.6, 0 * XX, 1.0, seed + 8))
        s = on & (YY - top < deep) & (YY <= line)
        lo, hi = snow
        T.put(s, 'jp_snow', whole(hi - (hi - lo) * np.clip((YY - top) / np.maximum(deep, 1), 0, 1), 4))
    return on


def ridge_top(art):
    """The row where the snow bank behind the edge begins, column by column."""
    E = PLAN[art]['edge']
    return E - (7.2 if art else 5.0) - 1.4 * vn(XX / 9.0, 0 * XX, 1.0, 61) + 0.7 * np.sin(XX / 7.0)


def far_side(T, art):
    """What stands behind the pool and never moves: slopes, trees at both sides."""
    P = PLAN[art]
    E = P['edge']
    T.put(YY >= 0, 'jp_snowsky', whole(sky_steps(P['sky'], YY), 4))
    slopes(T, art)
    wood = E - 11 + 3.0 * vn(XX / 2.4, 0 * XX, 1.0, 41) - 2.0 * vn(XX / 9.0, 0 * XX, 1.0, 42) + (0 if art else 2)          # the far wood at the valley's foot, half lost in the snow light
    T.put((YY >= np.maximum(wood, 0 if art else 27)) & (YY < E), 'jp_snowsky', whole((1.5 if art else 1.9) + 1.0 * (vn(XX / 1.6, YY / 3.0, 1.0, 43) - 0.5) + 0.1 * (YY - wood), 4))
    if art:
        for x, top, foot, half, seed, lit in ((44, 13, 27, 2.8, 7, 1.4), (18, 14, 27, 2.6, 5, 1.4), (12, 6, 28, 4.2, 1, 0.7), (52, 4, 28, 4.4, 2, 0.7), (3, -4, 29, 5.4, 3, 0.0), (61, -6, 29, 5.6, 4, 0.0)):
            cedar(T, x, top, foot, half, seed, lit)
        settle_snow(T)
        for pts, rad in (([(33, 27), (32.6, 21), (34, 15), (33.4, 9), (35, 4)], 0.95), ([(33, 19), (29.5, 15.5), (28.5, 11), (26, 8)], 0.55), ([(34, 15), (37, 12.5), (38, 9)], 0.5), ([(29, 14), (26, 13)], 0.45), ([(33.5, 11), (31.5, 7.5)], 0.45),
                         ([(24.6, 27), (24, 22), (25, 17.5)], 0.6), ([(24.2, 22), (22, 19)], 0.45)):
            bare(T, pts, rad, 1.3, 3.4)
    else:
        for x, top, foot, half, seed, lit in ((3, 5, 37, 5.2, 3, 0.0), (61, 2, 37, 5.4, 4, 0.0)):
            cedar(T, x, top, foot, half, seed, lit)
        settle_snow(T)


def settle_snow(T):
    """No lone specks of snow among the needles, and no pinholes in a tree."""
    c, w = T.isa('jp_cedar'), T.isa('jp_snow')
    alone = w & ~shifted(w, 1, 0) & ~shifted(w, -1, 0)
    ring = shifted(c, 1, 0).astype(int) + shifted(c, -1, 0) + shifted(c, 0, 1) + shifted(c, 0, -1)
    T.put((alone & (ring >= 2)) | (~c & ~w & (ring >= 3)), 'jp_cedar', 2.4)


def boulder(T, art, which):
    """The two boulders at the ends of the edge, left (0) and right (1), that the young ones pass behind."""
    E = PLAN[art]['edge']
    if which == 0:
        rock(T, [(-3, E - 7), (2, E - 8.5), (5, E - 7), (8.5, E - 2), (9.5, E + 3), (7, E + 5), (-3, E + 6)], 71, 1.9, (2.0, 3.8), 3.0)
    else:
        rock(T, [(46.5, E + 4), (47.5, E - 2), (50, E - 5.5), (55, E - 6.5), (60, E - 9), (67, E - 8), (67, E + 8), (52, E + 6)], 72, 1.9, (2.0, 3.8), 3.0)


def banks(T, art, part):
    """part 0: the bank of snow behind the edge; part 1: the edge itself and the boulders the young ones pass behind; part 2: the near corner."""
    E = PLAN[art]['edge']
    if part == 0:
        top = ridge_top(art)
        on = (YY >= top) & (YY <= E)
        T.put(on, 'jp_snow', whole(np.clip(3.9 - (0.3 if art else 0.4) * (YY - top) + 0.9 * (vn(XX / 6.0, YY / 2.0, 1.0, 62) - 0.5), 1.8, 4.2), 4))
    elif part == 1:
        lip = E + 1 + np.round(1.5 * vn(XX / 4.0, 0 * XX, 1.0, 63))
        T.put((YY > E - 1) & (YY <= lip), 'jp_snow', whole(2.9 + 0.9 * (vn(XX / 3.0, YY, 1.0, 64) - 0.5) - 0.5 * (YY - E), 4))
        T.put((YY > lip) & (YY <= lip + 2 + 1.2 * vn(XX / 5.0, 0 * XX, 1.0, 65)), 'jp_wetrock', whole(1.6 + 1.6 * vn(XX / 3.0, YY / 1.5, 1.0, 66), 2))
        for k, (x, y, a, b) in enumerate(((13, 2.0, 5, 4), (21, 3.0, 4, 3), (33, 2.6, 6, 4), (41, 2.0, 3, 2.6))):
            rock(T, [(x - a, E + y + b), (x - a * 0.8, E + y), (x - 1, E + y - 1.4), (x + a * 0.6, E + y - 0.6), (x + a, E + y + b)], 75 + k, 2.3, (2.4, 3.4), 2.0, E + y)
        boulder(T, art, 0)
        boulder(T, art, 1)
    else:
        rock(T, [(-3, 58), (1, 57.5), (6, 60), (9, 65), (-3, 66)], 73, 1.8, (2.2, 3.6), 2.6)
        rock(T, [(47, 65), (50, 61.5), (56, 59.5), (60, 57), (67, 56), (67, 66)], 74, 1.8, (2.2, 3.6), 3.0)


# ---- the water

def pool(T, art, p):
    """Warm grey-green water: level strokes, paler toward the back where the light and the steam lie on it."""
    E = PLAN[art]['edge']
    on = (YY > E + 2) & (T.step >= -1)
    t = np.clip((YY - E - 2) / (N - E - 2), 0, 1)
    drift = np.where((YY.astype(int) // 2) % 2 == 0, 1, -1) * (p // 4)
    st = 4.1 - 1.2 * t + 1.5 * (pvn((XX + drift) / 8.0, YY / 1.6, 8, 81) - 0.5)
    T.put(on & ~T.isa('jp_wetrock', 'jp_snow'), 'jp_springpool', whole(st, 2))


# ---- the macaques

# fur: a near black, b dark, c, d, e light, f pale ruff, g pale chest; face: s shade, r skin, R lit skin, p lit muzzle; L closed lid, k eye, n nostril, m mouth, h hand
def coat(by=0.0, rosy=0.0):
    """The colours of one animal: `by` makes its fur lighter or darker, `rosy` its face."""
    f = dict(a=1.0, b=2.3, c=3.3, d=4.3, e=5.3, f=6.8, g=5.8)
    m = dict(s=3.3, r=4.3, R=5.2, p=6.0, L=2.1, n=2.6, m=3.0, h=3.6)
    return {**{k: ('jp_macaque', v + by * (0.5 if k in 'fg' else 1)) for k, v in f.items()}, **{k: ('jp_macaqueface', v + rosy) for k, v in m.items()}, 'k': ('jp_hair', 0.4)}


ELDER_INK, GROOM_INK, EASE_INK, FAR_INK, YOUNG_INK = coat(0.3), coat(-0.6, 0.3), coat(-0.1, 0.3), coat(-0.2, 0.0), coat(-0.4, 0.4)
# the elder's head, turned a little to the left: brow in two arcs with fur between, long muzzle, heavy pale ruff
ELDER = {'doze': ['....cdddc....',
                  '..cddeeeddc..',
                  '.cdeeeeeeedc.',
                  'cdeRRdRRreedc',
                  'deerRRRrrfeed',
                  'efrLLrLLrffed',
                  'effrrpRrsfffe',
                  'effrpppRsfffe',
                  '.ffspppprffe.',
                  '.effpnpnsffe.',
                  '..efsmmsffe..',
                  '....fffee....']}
ELDER['wake'] = [{5: 'efrkRrkRrffed'}.get(j, r) for j, r in enumerate(ELDER['doze'])]
# sunk to the chest: a round hunched back behind the head
SIT = ['......bccccccb......',
       '....bccddddddccb....',
       '...bcddddeeddddcb...',
       '..bcddddeeeedddccb..',
       '.bccdddeeffeeddddcb.',
       '.bccddddeffeedddccb.',
       'bbccddddeffedddcccbb',
       'bbcccddddffddddcccbb',
       'bbbcccddddddddcccbba',
       'abbbccccddddcccbbbba',
       '.abbbbccccccbbbbbaa.']
# up on all fours, seen from in front: long forelegs, the belly dark between them
STAND = ['......bccccccb......',
         '....bccddddddccb....',
         '...bcddddeeddddcb...',
         '..bcddddeeeedddccb..',
         '.bccdddeeffeeddddcb.',
         '.bccddddeffeedddccb.',
         '.bcdddddeffeddddccb.',
         '.bcdddddeffedddddcb.',
         '.bccddddddddddddccb.',
         '.bccddddcddcddddccb.',
         '..bcdddcbbbbcdddcb..',
         '..bcdddbbaabbdddcb..',
         '..bccddbaaaabddccb..',
         '...bcddbaaaabddcb...',
         '...bcddba..abddcb...',
         '...bccdb....bdccb...',
         '...bbccb....bccbb...',
         '....bbbb....bbbb....']
# the one being groomed: head lolling to its right, eyes shut
EASE = ['...bcccb...',
        '..cddddddc.',
        '.cdeeeeeddc',
        'cdRRdRRreed',
        'derRRRrrfed',
        'efLLrLLrffe',
        'efrrprrsffe',
        'effpppprfe.',
        '.efpnpnsfe.',
        '..efmmsfe..',
        '...fffee...']
EASE_WAKE = [{5: 'efkRrkRrffe'}.get(j, r) for j, r in enumerate(EASE)]
EASE_BODY = ['....bccccb.....',
             '..bccddddccb...',
             '.bcddddddddcb..',
             '.bcddeeeedddcb.',
             'bccddeffeeddccb',
             'bccdddeffeddccb',
             'bbcccdddddddccb',
             'bbbccccdddcccbb',
             '.abbbccccccbbba']
# the groomer, in profile, bent toward its neighbour
GROOM = ['...cdddcb..',
         '..cdeeeddc.',
         '.rrdeeeeddc',
         '.RRreeefedc',
         'rRkrrfffedc',
         'pRRrrsfffed',
         'ppRrssfffed',
         'nppRssfffed',
         '.mprsfffed.',
         '..sffffed..',
         '....ffed...']
GROOM_BODY = ['....bcccccb....',
              '..bccddddddcb..',
              '.bccddeeeeddcb.',
              '.bcddeeeeedddcb',
              'bccddddeeedddcb',
              'bccdddddddddccb',
              'bbccddddddddccb',
              '.bbccccdddcccbb',
              '.abbbcccccccbba']
# the one by the far rock
FAR = ['..bcccb..',
       '.cdeeedc.',
       'cdRRdRred',
       'derrrrrfe',
       'eLLrLLrfe',
       'efrppRsfe',
       '.fppppse.',
       '.efnnsfe.',
       '...ffe...']
FAR_WAKE = [{4: 'ekrrkrrfe'}.get(j, r) for j, r in enumerate(FAR)]
FAR_BODY = ['...bccccb...',
            '.bccddddccb.',
            '.bcddeedddcb',
            'bccdeffeddcb',
            'bbccdeedddcb',
            'bbcccdddcccb',
            '.abbbccccbba']


def fur(T, on, x, y, seed, amount=1.0):
    """Shaggy fur: strands two or three pixels long in slightly unlike tones, fixed to the animal so that they travel with it."""
    m = on & T.isa('jp_macaque')
    T.lift(m, amount * np.round(1.6 * (_hash(XX - x + 9, np.floor((YY - y + 40 + (XX - x) % 3) / 2.6), seed) - 0.5) * 2) / 2)


def wade(T, art, x0, x1, w):
    """Where a body meets the water: a dark wet line, the body's double broken under it, a pale ring at each side."""
    m = (x0 + x1) / 2
    half = (x1 - x0) / 2
    for r in range(4):
        on = (YY == w + 1 + r) & (np.abs(XX - m) <= half + 0.5 - 1.1 * r) & (T.name == T.index('jp_springpool'))
        T.put(on & ((r != 1) | (_hash(np.floor(XX / 3), YY, 91) > 0.3)), 'jp_springpool', 1.2 + 0.35 * r)
    for side in (-1, 1):
        for d, r, v in ((1, 0, 5.4), (2, 0, 5.0), (3, 1, 4.4), (4, 1, 4.2)):
            x, y = int(m + side * (half + d)), w + r
            if 0 <= x < N and T.name[y, x] == T.index('jp_springpool'):
                T.dot(x, y, 'jp_springpool', v)


def skewed(rows, top, low):
    """A sprite's rows slid sideways by whole pixels, from `top` at its first row to `low` at its last."""
    n = len(rows)
    side = [int(round(top + (low - top) * j / (n - 1))) for j in range(n)]
    pad = max(abs(top), abs(low))
    return ['.' * (pad + s) + r + '.' * (pad - s) for r, s in zip(rows, side)], pad


def elder(T, x, w, up=0, head='doze', twist=0, puff=False):
    """The elder: `up` rows out of the water (0 sunk to the chest, 9 on all fours), `twist` -1 or 1 in the shake, `puff` with its coat on end."""
    if up == 0:
        on = T.sprite(SIT, x, w, ELDER_INK)
        y = w - len(SIT) + 1
    else:
        y = w - 8 - up
        rows = STAND[:w - y + 1]
        if puff:
            rows = [r if not 2 <= j <= 11 else ('c' if _hash(j // 2, 3 + twist, 17) > 0.4 else '.') + 'c' + r.strip('.') + 'c' + ('c' if _hash(j // 2, 5 + twist, 18) > 0.4 else '.') for j, r in enumerate(rows)]
            wide = max(len(r) for r in rows)
            rows = [r.center(wide, '.') for r in rows]
            rows, pad = skewed(rows, 2 * twist, -twist)
            x0 = x - (wide - 20) // 2 - pad
        else:
            x0 = x
        on = T.sprite(rows, x0, y + len(rows) - 1, ELDER_INK)
    h = ELDER[head]
    pad = 0
    if twist:
        h, pad = skewed(h, 2 * twist, -2 * twist)
    on |= T.sprite(h, x + 3 - pad, y + 7, ELDER_INK)
    fur(T, on, x, y, 5, 0.7)


def groomers(T, x, w, awake, blink):
    """Two side by side: one shuts its eyes while the other parts the fur on its shoulder with both hands."""
    on = T.sprite(EASE_BODY, x, w, EASE_INK)
    on |= T.sprite(EASE_WAKE if awake else EASE, x + 1, w - 5, EASE_INK)
    fur(T, on, x, w, 6, 0.6)
    x += 13
    on = T.sprite(GROOM_BODY, x, w - 1, GROOM_INK)
    on |= T.sprite([g.replace('k', 'L') for g in GROOM] if blink else GROOM, x + 1, w - 6, GROOM_INK)
    fur(T, on, x, w, 7, 0.6)


def groomer_arm(T, x, w, q):
    """The groomer's long foreleg across to its neighbour's shoulder; q 0 or 1, the fingers a pixel on."""
    a = [(x + 18, w - 3), (x + 15, w - 3), (x + 12, w - 4 - q)]
    on = tube(a, 1.3, 1.0)[0] <= 1.0
    T.put(on, 'jp_macaque', 4.4)
    T.put(shifted(on, 0, 1) & ~on, 'jp_macaque', 1.8)
    T.dot(x + 11, w - 4 - q, 'jp_macaqueface', 3.4)
    T.dot(x + 11, w - 5 - q, 'jp_macaqueface', 4.0)
    T.dot(x + 10, w - 4 - q, 'jp_macaqueface', 3.4)


def far_one(T, x, w, awake):
    on = T.sprite(FAR_BODY, x, w, FAR_INK)
    on |= T.sprite(FAR_WAKE if awake else FAR, x + 1, w - 4, FAR_INK)
    fur(T, on, x, w, 8, 0.6)


# the young ones, running to the right: legs flung out, legs gathered; sitting and looking down; a head over a rock
RUN = [['........cddc.',
        '.......cdeedr',
        '.......ddeRkr',
        'b..cdddcddfRp',
        '.bcdddddddffn',
        '..cddddddddf.',
        '..bccccccdd..',
        '.bcc.aa.bdd..',
        'bb.a.....bcd.',
        'b..........bh'],
       ['........cddc.',
        '.......cdeedr',
        '...cdddddfRkr',
        '..cddddddffRp',
        'bbcddddddddfn',
        '.bbccdddddcc.',
        '...bbccccbdc.',
        '....abcb.bdc.',
        '.....abc..bd.',
        '.......bh..bh']]
# the same two with the tail down, for the way home behind the bank, where a raised tail would be a loose speck
HOME = [[r if j != 3 else '...cdddcddfRp' for j, r in enumerate(RUN[0])], [r if j != 4 else '..cddddddddfn' for j, r in enumerate(RUN[1])]]
SITTING = ['..cddc..',
           '.cdeedc.',
           'cdRRRRdc',
           'drkRRkrd',
           'dfRppRfd',
           '.ffnnff.',
           '.cdffdc.',
           'bcdffdcb',
           'bccddccb',
           '.bhbbhb.']
# the second one, bent over the edge to look, in profile
LOOKING = ['......cddc.',
           '.....cdeedr',
           '..cccddfRkr',
           '.bcddddfRRp',
           '.bcdddddfpn',
           'bbcdddddd..',
           '.bccddcdc..',
           '.bbccb.cd..',
           '..bbhh.bh..']
PEEP = SITTING[:6]


def snowball(T, x, y, size):
    """A lump of snow, never quite round, its middle at (x, y)."""
    rows = {2: ['ls', 'sd'], 3: ['.l.', 'lls', 'sdd'], 4: ['.ll.', 'llls', 'llsd', '.dd.'], 5: ['.lll.', 'lllls', 'llllss', 'lssd.', '.dd..']}[size]
    T.sprite(rows, x - size // 2, y + (size - 1) // 2, dict(l=('jp_snow', 6.6), s=('jp_snow', 4.0), d=('jp_snow', 1.6)))


# ---- the story, pose by pose (32 poses a loop)

LEAD = {28: 1, 29: 7, 30: 12, 31: 17, 0: 21, 1: 25, 2: 28}                 # rolls the ball along the edge
NEXT = {31: 2, 0: 6, 1: 11, 2: 14}                                 # chases behind
# the dash over the right boulder, as (column, rows above the edge's own footing, behind the crest): along the edge, up the near side whole, then only the head and back beyond the crest, then gone
BOLT = ({6: (37, 0, False), 7: (48, 4, False), 8: (52, 5, True)},
        {7: (23, 0, False), 8: (32, 0, False), 9: (41, 0, False), 10: (48, 4, False), 11: (52, 5, True)})
BALL = {28: 2, 29: 3, 30: 4, 31: 4, 0: 5, 1: 5, 2: 5}
UP = {8: 2, 9: 6, 19: 5}
UP.update({p: 9 for p in range(10, 19)})
TWIST = {11: -1, 12: -1, 13: 1, 14: 1, 15: -1, 16: -1}


def young(T, art, p, part):
    """The two young ones: part 0 behind the bank, part 1 behind the right boulder, part 2 on the edge, part 3 in front of the right boulder."""
    E = PLAN[art]['edge']
    if part == 0:
        for x0, t in ((45, p - 20.5), (47, p - 22)):                        # home again behind the bank of snow
            if p > 20 and t >= 0 and x0 - 8.0 * t > 3:
                x = int(round(x0 - 8.0 * t))
                on = T.sprite(HOME[p % 2], x, E - (3 if art else 1), YOUNG_INK, flip=True)
                fur(T, on, x, E, 9, 0.5)
        return
    if part in (1, 3):
        for q, bolt in enumerate(BOLT):
            if p in bolt and bolt[p][2] == (part == 1):
                x, up, over = bolt[p]
                on = T.sprite(LOOKING if over else RUN[(p + q) % 2], x, E + 1 - up, YOUNG_INK)
                fur(T, on, x, E - up, 9 + q, 0.5)
        if part == 3:
            return
        if 13 <= p <= 19:                                                   # peep over the boulder
            for x, a, b in ((49, 13, 19), (57, 14, 18)):
                if a <= p <= b:
                    on = T.sprite(PEEP, x, E - (5 if x == 49 else 8), YOUNG_INK)
                    fur(T, on, x, E, 9, 0.5)
        return
    for q, (at, still_x, go) in enumerate(((LEAD, 28, 6), (NEXT, 14, 7))):
        if p in at:
            x, rows = at[p], RUN[(p + q) % 2]
        elif 3 <= p < go:
            x, rows = still_x + 2, (LOOKING if q == 0 else SITTING)
        else:
            continue
        on = T.sprite(rows, x, E + 1, YOUNG_INK)
        fur(T, on, x, E, 9 + q, 0.5)
    if p in BALL:
        snowball(T, LEAD[p] + 13 + BALL[p] // 2, E - (BALL[p] - 1) // 2 + 0, BALL[p])
    elif p == 3:
        snowball(T, 44, E, 5)
    elif p == 4:
        snowball(T, 45, E + 4, 5)


def splash(T, art, p):
    """The ball goes in: a small uneven splash, then two rings that widen and fade."""
    E = PLAN[art]['edge']
    x, y = 45, E + 8
    if p == 5:
        T.sprite(['..l......', '......l..', '.ll..ll..', '.lllsll.l', 'slllllls.', '.sslllsss'], x - 4, y, dict(l=('jp_snow', 5.6), s=('jp_snow', 3.4)))
    if 6 <= p <= 12:
        for k, start in enumerate((5, 8)):
            r = 3.0 + 1.6 * (p - start)
            if p > start:
                d = np.abs(np.hypot((XX - x), (YY - y) * 2.2) - r)
                T.put((d < 0.75) & (np.abs(XX - x) < 0.8 * r) & (XX < 50) & (T.name == T.index('jp_springpool')), 'jp_springpool', 6.4 - 0.42 * (p - start) - k)


def spray(T, x, y, p):
    """Drops off the shaken coat, a fan at each held pose, thrown outward on both sides and then falling; none lands on a face."""
    if not 11 <= p <= 18:
        return
    k = (p - 11) // 2
    done = []
    for i in range(60):
        side = -1 if i % 2 else 1
        u, v = float(_hash(i, k, 101)), float(_hash(i, k, 102))
        r = 11 + 9 * u
        a = 1.4 - 1.7 * v if k < 3 else -0.2 - 0.5 * v
        px, py = int(round(x + side * r * np.cos(a))), int(round(y - 14 * np.sin(a) * (0.55 + 0.6 * u)))
        if any(abs(px - q[0]) < 3 and abs(py - q[1]) < 3 for q in done) or len(done) >= (24 if k < 3 else 7) or not (0 <= px < N and 0 <= py < N):
            continue
        done.append((px, py))
        near = T.name[max(0, py - 1):py + 2, max(0, px - 1):px + 2]
        if T.name[py, px] == T.index('jp_macaque'):
            continue
        if (near == T.index('jp_macaqueface')).any() or (near == T.index('jp_hair')).any():
            continue
        T.dot(px, py, 'jp_steam', 6.8 if u < 0.6 else 5.6)
        if u < 0.65:
            T.dot(px - side * (a < 1.1), py + (1 if a > 0.3 else 0 if a > -0.1 else -1), 'jp_springpool', 6.6)


# ---- steam and snow

def steam(im, art, p, hold, stone):
    """Soft steam behind the near troop: broad wisps that lie over the far water, climb past the rocks and the bank and thin out, coming and going; thin where `hold` is set, over the young ones, and over `stone`."""
    E = PLAN[art]['edge']
    q = np.where(YY < E + 3, p // 2 * 2, (p + 1) // 2 * 2 - 1) / BEATS          # the upper and the lower half step by turns
    lean = XX - 0.45 * (E - YY) + 1.5 * np.sin(YY / 4.0)
    n = pvn2(lean / 9.0 + 0.35, YY / 7.0 + 3 * q, 3, STEAM[art]) * 0.75 + pvn2(lean / 4.6 + 0.3, YY / 3.6 + 6 * q, 6, 112) * 0.25
    top = E - 20 if art else 28
    band = np.clip((YY - top) / (12.0 if art else 7.0), 0, 1) * np.clip((E + 15 - YY) / 5.0, 0, 1)
    a = np.clip((n - (0.43 if art else 0.39)) * 3.0, 0, 1) * band * 0.72
    a = np.where(hold, 0.25 * a, np.where(stone, 0.45 * a, a))
    a = np.round(a / 0.06) * 0.06
    c = colours('jp_steam', np.full((N, N), 5.2))
    return im * (1 - a[..., None]) + c * a[..., None]


STEAM = {True: 140, False: 112}


def pvn2(x, y, period, seed):
    """Smooth value noise that repeats every `period` cells in y, for what rises by whole periods."""
    return pvn(y, x, period, seed)


def sigh(im, art, p, x, y):
    """The puff of steam as the elder settles: it swells off the water at its shoulder, climbs and thins."""
    t = p - 20
    if not 0 <= t <= 7:
        return im
    a = np.zeros((N, N))
    for dx, dy, r in ((-13, 1, 6.0), (-3, -9, 7.0), (12, 0, 6.5), (20, 2, 5.0)):
        d = np.hypot((XX - x - dx) / (r + 0.5 * t), (YY - y - dy + 1.2 * t) / (r * 0.42 + 0.35 * t)) + 0.8 * (vn(XX / 1.4, YY + t, 2.6, 120) - 0.5)
        a = np.maximum(a, np.clip(1.3 - d, 0, 1))
    a = np.round(a * 0.6 * min(1, 0.4 + t * 0.3) * (1 - max(0, t - 2) / 6.0) / 0.06) * 0.06
    c = colours('jp_steam', np.full((N, N), 5.4))
    return im * (1 - a[..., None]) + c * a[..., None]


FLAKES = {True: [(4, 0), (13, 40), (19, 14), (27, 52), (35, 26), (42, 5), (50, 44), (58, 20), (62, 57), (9, 24)],
          False: [(2, 0), (6, 21), (4, 43), (59, 9), (62, 33), (57, 52)]}


def flakes(T, art, p):
    """A few slow flakes, one and a half pixels a pose, that go out where they meet the bank. On the face they keep to the two side columns."""
    E = PLAN[art]['edge']
    for i, (x, r) in enumerate(FLAKES[art]):
        y = (r + 1.5 * p) % 48 - 6
        if y < E - 5:
            xx = x + int(round(1.2 * np.sin(2 * np.pi * (p / 32 + i / 7))))
            T.dot(xx, y, 'jp_snow', 6.4)
            if i % 2:
                T.dot(xx, y + 1, 'jp_snow', 4.8)


_STILL = {}


def still(art):
    """What lies behind the bank of snow, which never moves; kept, because every pose starts from it."""
    if art not in _STILL:
        a = Tones()
        far_side(a, art)
        _STILL[art] = a
    return _STILL[art]


def scene(p, art):
    P = PLAN[art]
    E = P['edge']
    T = still(art).copy()
    flakes(T, art, p)
    young(T, art, p, 0)
    banks(T, art, 0)
    young(T, art, p, 1)
    banks(T, art, 1)
    pool(T, art, p)
    young(T, art, p, 2)
    boulder(T, art, 0)
    boulder(T, art, 1)
    young(T, art, p, 3)
    splash(T, art, p)
    w = E + P['sit']
    wf = E + P['back'] + 1
    im = np.zeros((N, N, 3))
    T.lay(im)
    im = steam(im, art, p, T.isa('jp_macaque', 'jp_macaqueface', 'jp_hair'), T.isa('jp_wetrock'))
    im = sigh(im, art, p, 33, w - 3)
    F = Tones()
    F.name, F.step, F.names = T.name.copy(), T.step.copy(), list(T.names)
    before = (F.name.copy(), F.step.copy())
    far_one(F, 51, wf, 12 <= p <= 18)
    wade(F, art, 51, 62, wf)
    wg = w - 2
    groomers(F, -1, wg, 12 <= p <= 18, 11 <= p <= 16)
    groomer_arm(F, -1, wg, int(p % 8 in (2, 3)))
    wade(F, art, -1, 27, wg)
    up, tw = UP.get(p, 0), TWIST.get(p, 0)
    elder(F, 25, w, up, 'wake' if 6 <= p <= 21 and not tw else 'doze', tw, puff=11 <= p <= 18)
    wade(F, art, 26, 43, w)
    spray(F, 34, w - 10, p)
    banks(F, art, 2)
    new = (F.name != before[0]) | (F.step != before[1])
    top = np.zeros((N, N, 3))
    F.lay(top)
    im[new] = top[new]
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
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_snowsky', i / 10))) for t in TEXT for i in range(32, 101)) >= 4.55
    skies = {'snow': [(y, pk.shade('jp_snowsky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
