"""himeji-blossom: the white keep of Himeji above a bank of cherry blossom, and a small boat poled along the moat under a hanging bough; Japan, the opener, on a 64x64 LED panel.

The picture. We sit low over the moat and look up from the south-west, not from the plaza where the postcards are taken. The main keep stands to the right of the middle with the west small keep joined to it by a
roofed passage. The morning sun stands to the right, so the south walls are cream and the west walls lilac. Below the castle are its leaning stone base, a bank of cherry blossom, a dark
moat wall and black pines, and in the water their broken reflection. A bough of blossom hangs over the water from the left.

The roofs, from written sources (the city's own pages on each storey and the prefecture's museum page). On the south side a curved gable over a lattice window breaks the second roof, a pair of gables stands on the
third and a single one on the fourth. On the west side one great gable climbs from the second roof through the third. The top roof runs east and west with a fish at each end, small enough here to be two points.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The boatman holds the bough clear with one hand as the boat lies under it. Petals come loose and a child catches one. Leaning on the
pole he sends the boat out from under the bough, lets the bough down behind him, sets the pole again, pushes with both hands and lifts it dripping. The child turns round to show the petal, and an older man points
up at the castle.

How the loop closes. The boat never leaves the picture. Two pushes carry it 12 pixels forward, and a breath of air takes it back over the same water while the pole trails; he reaches for the bough behind him,
lifts it, and the boat slides under it to where it began. His hand keeps to one place on the bough while he passes beneath. The rafts of petals sway with the boat's wash, and each falling petal ends on the water.

The face. The whole castle is drawn again, smaller, and moved to the right edge: the top storey begins at row 17, to the right of the date's last column with three columns of sky between, and the wide lower
storeys spread below row 25. The clock and the date have plain pearl sky, and nothing moves above row 28 between columns 10 and 54.

Scale. The castle: about 1 px a metre in the art (32 rows from the ridge to the foot of the walls for 31.5 m) and 0.8 on the face (26 rows). The boat and its people are near: 8.5 px a metre, the boatman 16 rows, the child
9 rows above the gunwale. The boat is 42 px = 5 m, where the boats that carry visitors on this moat are about twice that and are sculled with an oar; the pole follows the plan's line.

Set here for the series: the jp_* ramps and the text pairs (see "Set by the opener of Japan" in the brief); `castle`, `masonry`, `crown`, `pine`, `bough`, `spray`, `moat`, `rafts`, `petals`, `hull`, `reach`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'himeji-blossom'
FRAMES, SPEED = 48, 200
META = {"title": "Himeji Castle", "category": "creative",
        "description": "The white castle of Himeji, Japan, stands above a cloud of cherry blossom in soft morning light. A small boat is poled along the moat, a low branch is lifted clear and a child catches a petal. "
                       "#japan #castle #pixelart"}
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

# keep, small: the first column and row of the castle's two sprites; bank: the row where the wall meets the water; wall: the row of its top; boat: the row of the gunwale;
# bough: the points the hanging bough runs through, from the trunk out to its tip
PLAN = {
    True: dict(keep=(33, 1), small=(18, 17), wall=41, bank=46, boat=(8, 57),
               sky=[(0, 2.1), (10, 2.8), (20, 4.3), (30, 6.2), (40, 7.4)],
               crowns=[(63, 36, 6, 5), (25, 38.4, 7, 4), (33, 40, 6, 3), (55, 40, 7, 3.4), (44, 39.4, 8, 4)],
               pines=[(3, 20, 7), (11, 27, 5), (30, 34, 3)],
               boughs=[([(-2, 12), (4, 15), (9, 20), (13, 27), (16, 36), (16, 45)], 1.5, 8.0), ([(4, 15), (10, 13), (17, 14)], 0.8, 0), ([(-2, 24), (2, 27), (5, 32)], 0.8, 0)]),
    False: dict(keep=(39, 17), small=(26, 30), wall=47, bank=51, boat=(8, 58),
                sky=[(0, 2.05), (12, 2.4), (24, 3.1), (36, 5.0), (46, 6.6)],
                crowns=[(63, 44, 4, 3), (26, 45, 6, 3.2), (34, 46.6, 6, 2.4), (55, 46.4, 6, 2.4), (45, 45.6, 7, 3)],
                pines=[(3, 28, 6.4), (11, 34, 5), (32, 41, 3)],
                boughs=[([(-2, 21), (4, 25), (9, 29), (13, 35), (16, 41), (16, 48)], 1.4, 8.0), ([(-2, 33), (2, 36), (5, 40)], 0.8, 0)]),
}


# ---- the castle

# T tile in the light, t tile in shade, H ridge and gable edge, h the fish on the ridge; W plaster in the light, V under an eave, L plaster in shade, l the same under an eave; o window, O window in shade, b lattice bar
KEEP_ART = ['...........h........h...........',
            '...........HHHHHHHHHH...........',
            '..........tLHTTTTTTTTT..........',
            '.........tLLHTTTTTTTTTT.........',
            '.......ttttttHTTTTTTTTTT........',
            '........tttttTTTTTTTTTT.........',
            '.........llllVVVVVVVVV..........',
            '.........LOLLWoWWoWoWW..........',
            '.........LLLLWWWWWWWWW..........',
            '.........tttttTTTTHTTTT.........',
            '......ttttttttTTTHWHTTTTTT......',
            '.......tttttttTTHWWWHTTTT.......',
            '........lllllVVVVVVVVVVV........',
            '........LLOLLWWoWWWWoWWW........',
            '.......HLLLLLWWWWWWWWWWW........',
            '......HLHttttTTHTTTTTHTTT.......',
            '....tHLLLHtttTHWHTTTHWHTTTTT....',
            '.....HLLLHttTHWWWHTHWWWHTTT.....',
            '....HLLLLLHlVVVVVVVVVVVVVV......',
            '....HLLOLLHLWWoWWWoWWWWoWW......',
            '...HLLLLLLLHWWWWWWWWWWWWWW......',
            '...HLLLLLLLHTTTTTTHHHTTTTTT.....',
            '..tttttttttttTTTHHWWWHHTTTTTT...',
            '...ttttttttttTTTHVVVVVHTTTTT....',
            '....lllllllVVVVVVVVVVVVVVVVV....',
            '....LLOLLLLWWoWWobobobWWWWoW....',
            '....LLLLLLLWWWWWobobobWWWWWW....',
            '...ttttttttTTTTTTTTTTTTTTTTTT...',
            '.ttttttttttTTTTTTTTTTTTTTTTTTTT.',
            '..tttttttttTTTTTTTTTTTTTTTTTTT..',
            '...llllllllVVVVVVVVVVVVVVVVVV...',
            '...LLOLLOLLWWoWWWWWoWWWWoWWWW...',
            '...LLLLLLLLWWWWWWWWWWWWWWWWWW...']
KEEP_FACE = ['.........h.......h.........',
             '.........HHHHHHHHH.........',
             '.........LHTTTTTTTT........',
             '........tttHTTTTTTTT.......',
             '.........ttTTTTTTTT........',
             '........lllVVVVVVV.........',
             '........LOLWoWWoWo.........',
             '........tttTTTHTTTT........',
             '.....ttttttTTHWHTTTTT......',
             '......tttttTHWWWHTTT.......',
             '.......llllVVVVVVVVV.......',
             '......HLOLLWWoWWWoWW.......',
             '.....HLHtttTHTTTTHTTT......',
             '...tHLLLHttHWHTTHWHTTTT....',
             '....HLLLHtHWWWHHWWWHTT.....',
             '...HLLLLLHVVVVVVVVVVVV.....',
             '...HLLOLLHWWoWWWWoWWoW.....',
             '..HLLLLLLLHTTTTHHHTTTTT....',
             '.tttttttttttTTHHWWHHTTTTT..',
             '..ttttttttttTTHVVVVHTTTT...',
             '...llllllVVVVVVVVVVVVVV....',
             '...LLOLLLWWoWWobobWWWoW....',
             'tttttttttTTTTTTTTTTTTTTTT..',
             '.tttttttttTTTTTTTTTTTTTTT..',
             '..lllllllVVVVVVVVVVVVVVV...',
             '..LLOLLLLWWoWWWWoWWWoWWW...',
             '..LLLLLLLWWWWWWWWWWWWWWW...']
SMALL_ART = ['.....h....h....',
             '.....HHHHHH....',
             '....tLHTTTTT...',
             '..tttttTTTTTT..',
             '...ttttTTTTT...',
             '....lllVVVVV...',
             '....LOLWoWWo...',
             '..tttttTHTTTT..',
             '.tttttTHWHTTTT.',
             '..ttttHWWWHTT..',
             '...lllVVVVVVV..',
             '...LOLWWoWWoW..',
             '..ttttTTTTTTT..',
             '.tttttTTTTTTTT.',
             '...lllVVVVVVV..',
             '...LLLWoWWWoW..',
             '...LLLWWWWWWW..']
SMALL_FACE = ['....h...h....',
              '....HHHHH....',
              '..ttLHTTTT...',
              '...tttTTT....',
              '....llVVV....',
              '....LLWoW....',
              '..tttTTHTTT..',
              '...ttTHWHT...',
              '...llVVVVV...',
              '...LOWWoWW...',
              '.ttttTTTTTTT.',
              '..tttTTTTTT..',
              '...llVVVVV...',
              '...LLWoWWo...',
              '...LLWWWWW...']
BRICK = dict(T=('jp_tile', 5.0), t=('jp_tile', 3.2), H=('jp_tile', 7.0), h=('jp_tile', 4.0), W=('jp_plaster', 8.4), V=('jp_plaster', 6.4), L=('jp_plaster', 5.0), l=('jp_plaster', 3.8),
             o=('jp_tile', 2.2), O=('jp_tile', 1.8), b=('jp_plaster', 6.0))


def masonry(T, on, seed, light, high=2.0, gap=1.5):
    """A dry stone wall: courses of unlike blocks, each its own tone, a dark joint at its side, `light` a step or an array of steps."""
    y = YY + 1.2 * vn(XX / 6.0, YY / 9.0, 1.0, seed)
    row = np.floor(y / high)
    wide = 3.0 + 1.8 * _hash(row, 0 * row, seed + 1)
    u = (XX + 5 * _hash(row, 0 * row, seed)) / wide
    cell = np.floor(u)
    joint = ((u - cell) * wide < 1.0) & (_hash(cell, row, seed + 4) > 0.35)
    T.put(on, 'jp_stone', whole(light + 2.6 * (_hash(cell, row, seed + 2) - 0.5) - gap * joint, 2))


def castle(T, art):
    """The main keep and the west small keep joined to it, on their leaning stone base."""
    P = PLAN[art]
    big, little = (KEEP_ART, SMALL_ART) if art else (KEEP_FACE, SMALL_FACE)
    (x, y), (u, v) = P['keep'], P['small']
    foot, low = y + len(big) - 1, v + len(little) - 1
    c = 11 if art else 9                                           # the near corner's column in the sprite
    w = len(big[0])
    for r in range(foot + 1, foot + 9):
        d = (r - foot) * 0.45
        on = box(x + 2 - d, r, x + w - 3 + d, r)
        masonry(T, on, 3, np.where(XX < x + c, 3.4, 5.6), gap=0.7)
    for r in range(low + 1, low + 9):
        d = (r - low) * 0.4
        masonry(T, box(u + 3 - d, r, u + len(little[0]) - 3 + d, r), 5, np.where(XX < u + 6, 3.0, 5.0), gap=0.7)
    T.sprite(big, x, foot, BRICK)
    # the passage that joins the two
    a, b = u + len(little[0]) - 4, x + (6 if art else 4)
    r = low - 5
    masonry(T, box(a, low + 1, b + 3, low + 8), 7, 4.0, gap=0.7)
    T.put(box(a, r, b, r + 1), 'jp_tile', whole(4.4 - 0.8 * (YY - r), 2))
    T.put(box(a, r + 2, b, r + 2), 'jp_plaster', 5.0)
    T.put(box(a, r + 3, b, low), 'jp_plaster', 6.6)
    T.dot(b - 2, r + 4, 'jp_tile', 2.2)
    T.sprite(little, u, low, BRICK)


# ---- trees

def crown(T, cx, cy, rx, ry, seed):
    """A cherry in full flower seen from far off: low broad banks of blossom, lit from the upper right, lilac underneath, dark wood and gaps showing through."""
    d = np.hypot((XX - cx) / rx, (YY - cy) / ry)
    edge = 0.72 + 0.7 * (vn(XX / 2.6, YY / 1.8, 1.0, seed) - 0.4)
    on = d < edge
    h = lambda a, b: vn((XX + a) / 3.1, (YY + b) / 1.9, 1.0, seed + 3)      # noqa: E731
    lit = 5.4 * (h(0.0, 0.0) - h(0.9, -0.9)) + 2.4 * (h(0, 0) - 0.5)
    T.put(on, 'jp_sakura', whole(np.clip(5.9 + lit - 1.3 * (YY - cy) / ry + 0.5 * (XX - cx) / rx, 2.6, 8.0), 2))
    T.lift(on & ~shifted(on, 0, 1) & (_hash(XX, YY, seed + 6) > 0.35), 1.4)
    gap = on & (h(0, 0) < 0.24) & (YY > cy - ry * 0.5)
    T.put(gap, 'jp_cherrybark', whole(2.6 + 1.6 * vn(XX, YY, 2.0, seed + 5), 2))


def pine(T, x, top, half, foot, seed):
    """A black pine: a leaning trunk and a few long flat pads of needles at unlike heights, lit along the top."""
    lean = 0.10 * (1 if seed % 2 else -1)
    for r in range(int(top) + 2, int(foot) + 1):
        T.dot(x + lean * (r - top), r, 'jp_cherrybark', 1.6)
        if half > 5:
            T.dot(x + 1 + lean * (r - top), r, 'jp_cherrybark', 2.8)
    n = max(3, int((foot - top) / 3.4))
    for i in range(n):
        r = top + 1.4 + i * (foot - top - 2) / n
        side = (-1) ** (i + seed) * half * 0.34 * (0.4 + _hash(i, 0, seed))
        wide = half * (0.5 + 0.5 * i / n + 0.25 * _hash(i, 1, seed))
        u = (XX - x - lean * (r - top) - side) / wide
        up = 1.5 * np.sqrt(np.clip(1 - u ** 2, 0, 1)) + 0.7 * (vn(XX / 1.7, 0 * XX, 1.0, seed + i) - 0.5)
        on = (np.abs(u) < 1) & (YY > r - up - 0.3) & (YY < r + 0.9 + 0.8 * vn(XX / 1.3, 0 * XX, 1.0, seed + i + 9))
        T.put(on, 'jp_pine', whole(2.4 + 0.8 * u + 1.6 * (r - YY) + 1.6 * (vn(XX, YY, 1.4, seed + i) - 0.5), 2))


def bank(T, art):
    """A low line of far hills in the haze."""
    P = PLAN[art]
    foot = P['bank']
    ridge = foot - 11 + 2.0 * np.cos((XX - 6) / 9.0) + 1.2 * vn(XX / 4.0, 0 * XX, 1.0, 8)
    T.put(YY >= ridge, 'jp_mist', whole(3.4 + 0.16 * (YY - ridge), 4))


def front(T, art):
    """Dark growth, pines, the bank of blossom and the moat wall under it."""
    P = PLAN[art]
    top, foot = P['wall'], P['bank']
    T.put(YY >= top - 2, 'jp_pine', whole(1.6 + 1.2 * vn(XX / 2.0, YY / 1.5, 1.0, 12), 2))
    for i, (x, r, half) in enumerate(P['pines']):
        pine(T, x, r, half, top, 11 + i)
    for i, c in enumerate(P['crowns']):
        crown(T, *c, 40 + 7 * i)
    masonry(T, (YY >= top) & (YY < foot), 21, 3.6 - 0.4 * (YY - top) + 0.6 * (XX - 32) / 32)
    T.lift((YY == top) & (vn(XX / 3.0, 0 * XX, 1.0, 22) > 0.3), 1.6)


# ---- the hanging bough

def bough(pts, r0, seed, lift):
    """A bough that hangs out over the water: its wood, and the sprays of blossom along it as (x, row, radius); `lift` raises its outer end, in pixels."""
    pts = np.array(pts, float)
    n = len(pts)
    pts[:, 1] -= lift * (np.arange(n) / (n - 1.0)) ** 2.5
    wood = tube(pts, r0, 0.5)[2] <= 1.05
    puffs = []
    for k, a in enumerate(np.linspace(0, n - 1.001, 8 * (n - 1))):
        i = int(a)
        q = pts[i] * (1 - a + i) + pts[i + 1] * (a - i)
        s = a / (n - 1)
        j, g, m = (float(_hash(k, c, seed)) for c in (1, 2, 3))
        if g < 0.62 + 0.2 * (s > 0.7):
            puffs.append((q[0] + 6.0 * (j - 0.5) * (1.1 - 0.5 * s), q[1] + 0.6 + 3.4 * (m - 0.4), 1.0 + 1.3 * g))
    return wood, puffs


def spray(T, boughs):
    """Blossom in small loose bunches, white pink above, lilac beneath, the dark wood showing between them."""
    for wood, _ in boughs:
        T.put(wood, 'jp_cherrybark', whole(2.0 + 1.2 * vn(XX, YY, 2.0, 5) + 2.8 * (YY > 40), 2))
    for _, puffs in boughs:
        for k, (x, y, r) in enumerate(puffs):
            x, y = round(x), round(y)
            d = np.hypot((XX - x) / (r * 1.2), (YY - y) / (r * 0.8)) + 0.5 * (_hash(XX - x, YY - y, k) - 0.5)
            T.put(d < 1, 'jp_sakura', whole(np.clip(7.4 + 0.8 * (XX - x) / r - 1.9 * (YY - y) / r + 1.2 * (_hash(XX - x, YY - y, k + 50) - 0.5), 3.6, 9.4), 2))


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


# ---- the moat

SEED = 31                              # of the water's long strokes: compared over sixty, the one with the fewest small crosses


def moat(art, p, above, extra):
    """Still grey-green water: the wall, the blossom and the castle lie in it upside down, shortened, broken into level strokes and drawn on the water's own ramp."""
    P = PLAN[art]
    far = P['bank']
    t = np.clip((YY - far) / (N - 1.0 - far), 0, 1)
    slow = np.round(2 * np.sin(2 * np.pi * (p / BEATS + vn(XX / 9.0, YY / 1.0, 1.0, 25)))) / 2
    shift = np.round((0.6 + 3.0 * t) * 2 * (vn(XX / 7.0, YY / 1.0, 1.0, 26) - 0.5))
    up = np.clip(np.round(far - 1 - (YY - far) * 2.7), 0, N - 1).astype(int)
    src = above[up, np.clip(XX + shift, 0, N - 1).astype(int)]
    lum = src @ np.array([0.299, 0.587, 0.114])
    step = 3.0 - 1.1 * t + np.where(lum > 120, 1 / 34.0, 1 / 44.0) * (lum - 120) * (1 - 0.35 * t) + 1.5 * (vn(XX / (10 - 3 * t), YY / 1.1, 1.0, SEED) - 0.5) + 0.22 * slow + extra
    im = colours('jp_moat', whole(np.clip(step, 1.0, 7.4), 4))
    pink = np.clip((src[..., 0] - src[..., 1] - 12) / 30.0, 0, 1)[..., None] * 0.34          # a breath of the blossom's colour
    white = np.clip((lum - 185) / 40.0, 0, 1)[..., None] * (1 - pink / 0.34) * 0.45                # and of the plaster's
    im = im * (1 - white) + colours('jp_plaster', whole(np.clip(step - 0.4, 1.0, 7.0), 2)) * white
    return im * (1 - pink) + colours('jp_sakura', whole(np.clip(step, 1.0, 7.4), 4)) * pink


# ---- the boat and the people

LONG = 42
AHEAD = [0, 0, 0, 0, 1, 2, 4, 5, 7, 8, 8, 8, 9, 10, 11, 12, 12, 12, 12, 12, 12, 11, 10, 9, 8, 7, 6, 4, 3, 2, 1, 0]     # the boat, in pixels ahead of its furthest place back


def hull(T, x, y):
    u = XX - x
    rise = np.where(u > LONG - 13, 3.2 * (np.clip(u - LONG + 13, 0, 13) / 13.0) ** 2, 0) + np.where(u < 3, 0.6 * (3 - u) / 3, 0)
    top = np.round(y - rise)
    low = np.round(y + 4 - 1.35 * rise - np.where(u < 3, 1.2 * (3 - u) / 3, 0))
    on = (u >= 0) & (u < LONG) & (YY >= top) & (YY <= low)
    T.put(on, 'jp_timber', whole(5.4 - 1.0 * (YY - top) + 0.8 * (vn(XX - x, YY - y, 5.0, 3) - 0.5), 2))
    T.put(on & (YY == top), 'jp_rope', 5.2)
    T.put(on & (YY == low), 'jp_timber', 1.4)


MAN_HEAD = {'on': ['.ccccc..',
                   '.ccccccC',
                   '.hhsss..',
                   '.hSsses.',
                   '..Sssssn',
                   '...Sss..'],
            'up': ['.cccccC.',
                   '.ccccsC.',
                   '.hhssse.',
                   '.hSssssn',
                   '..Sssss.',
                   '...Sss..']}
MAN = ['..jjjj...',
       '.jjjjjJ..',
       '.jjjjjJ..',
       '.jjjjjJ..',
       '.jjjjjJ..',
       '..dddD...',
       '..dddD...',
       '..ddDD...',
       '..dd.DD..',
       '.kkk.kkk.']
MINK = dict(c=('jp_cloth_teal', 6.0), C=('jp_cloth_teal', 4.0), h=('jp_hair', 0.8), s=('jp_skin', 6.4), n=('jp_skin', 6.8), S=('jp_skin', 4.8), e=('jp_hair', 0.0), j=('jp_cloth_blue', 4.6), J=('jp_cloth_blue', 3.4),
            d=('jp_denim', 2.6), D=('jp_denim', 1.6), k=('jp_timber', 2.6))
# where the pole's foot is at pose p, on the panel (column, rows below the gunwale) while it stands on the bottom, or from the boat's stern while it swings
STAND = {**{p: 4 for p in (31, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9)}, **{p: 14 for p in (11, 12, 13, 14, 15)}}
SWING = {10: (-5, 3), 16: (-12, 3), 17: (-11, 1), 18: (-9, 0), 19: (-8, 0), 20: (-7, 1), 21: (-6, 2), 22: (-5, 3), 23: (-5, 4), 24: (-4, 4), 25: (-4, 4), 26: (-4, 4), 27: (-4, 4), 28: (-4, 4), 29: (-4, 4), 30: (-4, 4)}
HOLD = {23, 24, 25, 26, 27, 28, 29, 30, 31, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9}         # poses in which he holds the bough up


def reach(T, a, b, ink, hand):
    """An arm from the shoulder a to the hand b, two pixels thick."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1))
    for i in range(n + 1):
        u, v = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
        T.dot(u, v, *(hand if i == n else ink))
        if i < n:
            T.dot(u, v + 1, ink[0], ink[1] - 0.8)


def boatman(T, art, p, x, y):
    foot = (STAND[p] + PLAN[art]['boat'][0] - 8, y + 5) if p in STAND else (x + SWING[p][0], y + SWING[p][1])
    push = p in (7, 8, 13, 14, 15)
    hand = (x, y - 7 + push)
    dx, dy = hand[0] - foot[0], hand[1] - foot[1]
    k = 1 + 3.0 / max(np.hypot(dx, dy), 1)
    n = 40
    for i in range(n + 1):
        q = k * i / n
        T.dot(foot[0] + dx * q, foot[1] + dy * q, 'jp_rope', 6.4)
    T.sprite(MAN, x + 1, y - 1, MINK)
    if p in HOLD:                                   # the hand keeps to one place on the bough while the boat carries him past beneath it
        tip = PLAN[art]['boat'][0] + 8
        up = y - 19 + int(round(6 * (1 - raised(p))))
        el = (x + 10, y - 11) if tip - x > 6 else (x + 3, y - 12)
        reach(T, (x + 6, y - 9), el, ('jp_cloth_blue', 5.6), ('jp_cloth_blue', 5.6))
        reach(T, el, (tip, up), ('jp_cloth_blue', 5.6), ('jp_skin', 6.8))
    T.sprite(MAN_HEAD['up' if p in HOLD else 'on'], x + 1 + push, y - 11, MINK)
    reach(T, (x + 2, y - 10), hand, ('jp_cloth_blue', 5.6), ('jp_skin', 6.6))
    if p not in HOLD:
        reach(T, (x + 6, y - 9), (hand[0] + 1, hand[1] - 2), ('jp_cloth_blue', 5.6), ('jp_skin', 6.4))


CHILD_HEAD = ['..hhhh.',
              '.hhhhhh',
              '.ssshhh',
              '.seshh.',
              'nssSh..',
              '..sS...']
CHILD = ['.ttttT.',
         '.ttttT.',
         '.ttttT.']
CINK = dict(h=('jp_hair', 0.8), s=('jp_skin', 4.8), n=('jp_skin', 5.4), S=('jp_skin', 3.4), e=('jp_hair', 0.0), t=('jp_cloth_yellow', 6.0), T=('jp_cloth_yellow', 4.4))
A_HEAD = ['..hhhh.',
          '.hhhhhh',
          '.ssshhh',
          '.sesshh',
          'nsssSh.',
          '..sSS..']
A_BODY = ['..tttT..',
          '.ttttTT.',
          '.ttttTT.',
          '.ttttTT.',
          '.ttttTT.']
AINK = dict(h=('jp_hair', 0.6), s=('jp_skin', 3.2), n=('jp_skin', 4.0), S=('jp_skin', 2.1), e=('jp_hair', 0.0), t=('jp_cloth_red', 5.8), T=('jp_cloth_red', 4.2))
BINK = dict(h=('jp_hair', 8.4), s=('jp_skin', 7.2), n=('jp_skin', 6.2), S=('jp_skin', 5.8), e=('jp_hair', 0.0), t=('jp_cloth_green', 5.0), T=('jp_cloth_green', 3.4))


def people(T, art, p, x, y):
    boatman(T, art, p, x, y)
    # an older man at the front looks up at the castle, and once points it out
    T.sprite(A_BODY, x + 31, y - 1, BINK, flip=True)
    T.sprite(A_HEAD, x + 32, y - 6, BINK, flip=True)
    if 13 <= p <= 21:
        reach(T, (x + 36, y - 4), (x + 41, y - 8 if p in (13, 21) else y - 10), ('jp_cloth_green', 6.2), ('jp_skin', 7.2))
    else:
        reach(T, (x + 35, y - 3), (x + 38, y - 1), ('jp_cloth_green', 6.2), ('jp_skin', 7.2))
    # the grown-up with the child: bends to look at the petal
    look = 11 <= p <= 18
    T.sprite(A_BODY, x + 21, y - 1, AINK)
    T.sprite(A_HEAD, x + 21, y - 6 + look, AINK)
    reach(T, (x + 23, y - 3), (x + 20, y - 2), ('jp_cloth_red', 6.6), ('jp_skin', 3.6))
    # the child: reaches up for a petal, looks at it, turns round to show it, puts it away
    show = 11 <= p <= 18
    T.sprite(CHILD, x + 11, y - 1, CINK)
    T.sprite(CHILD_HEAD, x + 11, y - 4, CINK, flip=show)
    a, b = {**{q: ((x + 12, y - 3), (x + 9, y - 8)) for q in (28, 29, 30)}, **{q: ((x + 12, y - 3), (x + 9, y - 6)) for q in (31, 0, 1, 2, 3)}, **{q: ((x + 12, y - 3), (x + 9, y - 5)) for q in (27, 4, 5, 6, 7, 8, 9, 10)},
            **{q: ((x + 14, y - 3), (x + 18, y - 2)) for q in range(11, 19)}}.get(p, ((x + 13, y - 3), (x + 11, y - 2)))
    reach(T, a, b, ('jp_cloth_yellow', 7.0), ('jp_skin', 5.2))
    if p == 31 or p <= 18:
        T.dot(b[0], b[1] - 1, 'jp_sakura', 9.4)
        T.dot(b[0] + (1 if show else -1), b[1] - 1, 'jp_sakura', 7.6)
    if 17 <= p <= 20:                             # the wet pole drips
        T.dot(x + SWING[p][0], y + 2 + (p % 2), 'jp_moat', 8.6)


# petals shaken loose: the pose each lets go, its column and row then, the sideways drift over its fall and the row where it meets the water; the first is the one the child catches
FALL = {True: [(24, 23, 40, -6, 50), (27, 20, 39, 6, 53), (27, 12, 36, -8, 52), (29, 22, 39, 9, 55), (8, 13, 40, -6, 54), (9, 18, 41, -9, 55), (10, 12, 38, 4, 52), (17, 15, 30, -11, 50), (21, 8, 30, -5, 53)],
        False: [(24, 23, 41, -6, 51), (27, 20, 40, 6, 54), (27, 12, 36, -8, 55), (29, 22, 40, 9, 56), (8, 13, 41, -6, 55), (9, 18, 42, -9, 56), (10, 12, 39, 4, 54), (17, 15, 32, -11, 54), (21, 8, 32, -5, 56)]}


def petals(T, art, p, caught):
    """A few petals fall slowly, slipping from side to side; each ends on the water, or in the child's hand."""
    for i, (go, x, r, side, end) in enumerate(FALL[art]):
        if (i == 0) != caught:
            continue
        t = (p - go) % BEATS
        long = (end - r) / 1.5
        if t <= long:
            u = t / long
            q = x + side * (u if i else u * u) + (1.1 if i else 0.5) * np.sin(2.1 * t + i)
            T.dot(q, r + (end - r) * u, 'jp_sakura', 9.2)
            if t % 3 == 1:
                T.dot(q + 1, r + (end - r) * u, 'jp_sakura', 7.4)


# rafts of petals on the water: column, row and half width; they sway a little with the boat's wash
RAFTS = {True: [(3, 50, 5), (1, 56, 4), (60, 50, 5), (63, 55, 4), (28, 63, 9), (57, 62, 6)],
         False: [(2, 54, 4), (61, 53, 5), (63, 58, 3), (27, 63, 9), (56, 63, 6)]}


def rafts(im, art, p):
    on = np.zeros((N, N), bool)
    for i, (x, r, half) in enumerate(RAFTS[art]):
        dx = round(0.28 * AHEAD[(p - 2) % BEATS])
        for j in (-1, 0, 1):
            y = r + j
            w = half * (1.0 if j == 0 else 0.62)
            u = XX - x - dx - 1.6 * j
            on |= (YY == y) & (np.abs(u) < w) & (vn((XX - dx) / 1.7, YY * 3.1 + i, 1.0, 71) > 0.42)
    on &= YY >= PLAN[art]['bank']
    st = whole(6.4 + 2.2 * (_hash(XX - round(0.28 * AHEAD[(p - 2) % BEATS]), YY, 73) - 0.4), 2)
    im[on] = 0.2 * im[on] + 0.8 * colours('jp_sakura', st)[on]


def stir(art, p):
    """What the boat, the pole and its drips do to the water, in steps of its ramp."""
    P = PLAN[art]
    out = np.zeros((N, N))
    x, y = P['boat'][0] + AHEAD[p], P['boat'][1]
    under = (YY >= y + 4) & (XX > x + 1) & (XX < x + LONG - 5)
    out[under] -= 1.8                                                      # the hull's own dark double
    for go, cx, cy, most in ((30, P['boat'][0] - 4, y + 4, 1.0), (11, P['boat'][0] + 5, y + 4, 1.0), (17, P['boat'][0] + 0, y + 3, 0.7), (20, P['boat'][0] + 3, y + 2, 0.6)):
        age = (p - go) % BEATS
        if age < 7:
            r = 1.5 + 1.0 * age
            e = np.abs(np.hypot(XX - cx, (YY - cy) * 2.6) - r)
            out += np.where(e < 0.95, 2.2 * most * (1 - age / 7.0), 0)
    moving = abs(AHEAD[(p + 1) % BEATS] - AHEAD[p - 1])
    if moving:
        bow = (YY == y + 4) & (XX >= x + LONG - 8) & (XX < x + LONG - 2)
        stern = (YY == y + 4) & (XX >= x - 4) & (XX < x + 2)
        out[(bow | stern) & (_hash(XX - x, YY, 5) > 0.35)] += 1.0 + 0.6 * moving
    return out


def raised(p):
    """How far the bough is lifted at pose p, 0 to 1."""
    return {23: 0.0, 24: 0.5, 9: 0.5}.get(p, 1.0 if p in HOLD else 0.0)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.put(YY >= 0, 'jp_pearl', whole(sky_steps(P['sky'], YY), 4))
        bank(T, art)
        castle(T, art)
        front(T, art)
        im = np.zeros((N, N, 3))
        T.lay(im)
        _STILL[art] = im
    return _STILL[art]


def scene(p, art):
    P = PLAN[art]
    im = still(art).copy()
    B = Tones()
    spray(B, [bough(pts, r, 60 + i, most * raised(p)) for i, (pts, r, most) in enumerate(P['boughs'])])
    above = im.copy()
    B.lay(above)
    wet = YY >= P['bank']
    im[wet] = moat(art, p, above, stir(art, p))[wet]
    rafts(im, art, p)
    T = Tones()
    x, y = P['boat']
    x += AHEAD[p]
    petals(T, art, p, False)
    hull(T, x, y)
    people(T, art, p, x, y)
    petals(T, art, p, True)
    B.lay(im)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'morning')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_pearl', i / 10))) for t in TEXT for i in range(24, 101)) >= 4.55
    skies = {'pearl': [(y, pk.shade('jp_pearl', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
