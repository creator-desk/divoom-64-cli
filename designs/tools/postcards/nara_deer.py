"""nara-deer: a hind bows for a cracker in the park at Nara and a child bows back, under the cherry trees; Japan, on a 64x64 LED panel.

The picture. A wide grassy park on a mild midday in the last days of March: short green-gold grass, two near cherries with dark leaning trunks and pale loose crowns at the sides, smaller cherries at the foot of a low
hill of dark cedar and young copper leaves. A hind and a child stand face to face, whole and in profile. The child's grown-up is behind with a packet of crackers in a plain paper band and a yellow bag. A yearling,
a deer standing under the right-hand tree and one that wanders up make the rest of the herd. No building of any kind is in view.

From written sources. The deer of the park have learned to bow their heads before they are fed. The crackers are round, of wheat flour and rice bran without sugar, sold in packets of ten. Sika stand 0.5-1.1 m at the
shoulder; in winter the coat is darker and shaggier and the spots are faint, so in March they are few and low in contrast here. Hinds carry no antlers. The park grows cherry, pine, maple, plum and cedar.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). The hind bows: the neck dips, the nose comes down to the height of her knees and never to the grass, and the head comes up with
the ears turning. She bows again and the child answers from the hips with a flat back and straight legs, eyes on her. She waits, the child holds the cracker out, she takes it in her lips, eats it in bites and
chews. Meanwhile the yearling steps up and noses at the grown-up's bag; the grown-up turns to look and lifts the packet out of reach, and the yearling steps back and grazes.

How the loop closes. The child turns round and is given a new cracker from the packet, so each loop spends one; the packet is not drawn smaller. The hind and the people never move their feet. The yearling comes four
pixels nearer and goes back over the same ground. The deer that wanders up from the left grazes, turns round and walks out by the same side, away for eleven poses. The one under the tree stays. Petals end on the grass.

Scale. About 15 px a metre in front: the child 17 rows (1.1 m), the hind 14 rows at the shoulder (0.9 m), 23 px long with her head up. The grown-up, half a step behind, 22 rows (1.6 m); the yearling 10 rows at the shoulder;
the far deer about 6 px a metre. The cracker is 5 px where a true one would be 1.5.

The face. The clock and the date have plain blue sky with a crown at each side; the hill begins at row 28 and nothing moves above it between columns 10 and 54. The people and deer are the same drawings in both versions, and the art version
raises the hill and hangs a long bough from the left.

Ramps of this design: `jp_noon`, a soft blue noon sky (the dark text pair is safe from step 1.8 up), and `jp_lawn`, short green-gold grass. Helpers to reuse: `cherries` (near trees from trunks and boughs), `hill`, `lawn`,
`hind` with NECK (up, ears, half, deep, reach, chew), YOUNG, `cracker`, `stack`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'nara-deer'
FRAMES, SPEED = 48, 200
META = {"title": "The Bowing Deer", "category": "nature",
        "description": "In the park at Nara, Japan, a deer bows for a cracker and a child bows back under the cherry trees, while a young deer noses at a grown-up's bag. "
                       "#japan #deer #pixelart"}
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
    # a mild noon: soft blue (0-3), pearl (4-6), cream (8-10); this design's own
    'jp_noon': pk.make_ramp(['#44648E', '#7896B8', '#A8BACA', '#D2D2D0', '#EDDCCE', '#FBEEDF']),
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
    # short park grass in the last days of March, green gold; this design's own
    'jp_lawn': pk.make_ramp(['#1E363C', '#44643A', '#7C9042', '#B2B456', '#D8D082', '#F2ECC0']),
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
FINE = ('jp_pearl', 'jp_noon', 'jp_day', 'jp_dawn', 'jp_gold', 'jp_dusk', 'jp_night', 'jp_snowsky', 'jp_mist', 'jp_moat', 'jp_river', 'jp_sea', 'jp_bay', 'jp_darksea', 'jp_spark', 'jp_pool', 'jp_pond', 'jp_stream', 'jp_snow',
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

# hill: the row of its ridge; far: the row where the grass begins; trees: near cherries as trunk points, boughs and how far they fill; lone: the small cherries at the foot of the hill
PLAN = {
    True: dict(far=36, hill=21,
               sky=[(0, 1.9), (10, 2.3), (20, 3.2), (30, 4.4)],
               lone=[(26, 32.5, 6, 3.4), (37, 33.5, 5, 2.6), (47, 32.8, 6, 3.2), (17, 33.6, 5, 2.6), (56, 33.6, 5, 2.6)],
               trunks=[([(2, 43), (0, 37), (2, 29), (6, 20), (11, 12)], 2.2, 1.1), ([(61, 42), (62, 37), (60, 31), (61, 24), (64, 16)], 1.7, 1.0)],
               boughs=[([(6, 20), (14, 16), (22, 14), (29, 15), (34, 18)], 0.9), ([(11, 12), (17, 6), (25, 3), (33, 3)], 0.9), ([(9, 15), (7, 7), (9, 0)], 0.9), ([(2, 29), (7, 25), (13, 25)], 0.8),
                       ([(2, 28), (-1, 20), (-1, 10)], 0.8), ([(60, 31), (55, 26), (49, 24)], 0.8), ([(61, 24), (56, 18), (53, 12)], 0.8), ([(62, 21), (63, 12), (61, 5)], 0.8)]),
    False: dict(far=37, hill=27.5,
                sky=[(0, 1.95), (12, 2.15), (24, 2.6), (32, 3.2)],
                lone=[(26, 34.0, 6, 3.0), (37, 34.8, 5, 2.4), (47, 34.2, 6, 2.8)],
                trunks=[([(2, 43), (0, 38), (1, 32), (4, 26), (4, 18)], 2.0, 1.0), ([(61, 43), (62, 38), (60, 33), (61, 27), (62, 18)], 1.7, 1.0)],
                boughs=[([(3, 28), (8, 27), (14, 29), (19, 30)], 0.8), ([(4, 21), (5, 13), (3, 6)], 0.8), ([(1, 33), (-1, 24), (0, 14)], 0.8),
                        ([(60, 34), (55, 31), (49, 31)], 0.8), ([(61, 27), (59, 20), (60, 12)], 0.8), ([(62, 20), (63, 12), (62, 5)], 0.8)]),
}


# ---- the park

def hill(T, art):
    """A low hill behind the park: dark cedar, with young copper leaves among it, hazier toward its foot."""
    P = PLAN[art]
    top, far = P['hill'], P['far']
    ridge = top + 0.0035 * (XX - 40) ** 2 + 2.2 * vn(XX / 3.4, 0 * XX, 1.0, 31) - 1.0 * (_hash(XX, 0 * XX, 32) > 0.8)
    on = (YY >= ridge) & (YY < far + 1)
    lump = vn(XX / 2.6, YY / 1.9, 1.0, 33) - vn((XX + 0.8) / 2.6, (YY - 0.9) / 1.9, 1.0, 33)
    deep = (YY - ridge) / (far - top)
    T.put(on, 'jp_cedar', whole(2.5 + 3.4 * lump + 1.3 * deep, 2))
    leaf = on & (vn(XX / 3.2, YY / 1.7, 1.0, 38) > 0.70)
    T.put(leaf, 'jp_youngleaf', whole(3.6 + 3.6 * lump + 1.2 * deep, 2))


def crown(T, cx, cy, rx, ry, seed):
    """A cherry in flower at the foot of the hill: a broad loose bank, lit along its top, lilac beneath, dark wood in the gaps."""
    d = np.hypot((XX - cx) / rx, (YY - cy) / ry)
    on = d < 0.72 + 0.7 * (vn(XX / 2.6, YY / 1.8, 1.0, seed) - 0.4)
    h = lambda a, b: vn((XX + a) / 3.1, (YY + b) / 1.9, 1.0, seed + 3)      # noqa: E731
    lit = 4.6 * (h(0.0, 0.0) - h(0.9, -0.9)) + 2.0 * (h(0, 0) - 0.5)
    T.put(on, 'jp_sakura', whole(np.clip(4.9 + lit - 1.2 * (YY - cy) / ry, 3.0, 7.4), 2))
    T.lift(on & ~shifted(on, 0, 1) & (_hash(XX, YY, seed + 6) > 0.35), 1.0)
    for r in range(int(cy + ry * 0.4), int(cy + ry) + 3):
        T.dot(cx + 0.3 * (r - cy), r, 'jp_cherrybark', 2.6)


def lawn(T, art):
    """Short spring grass, green gold, in long soft level strokes, with the trees' pale shade and a thin drift of fallen petals under them."""
    P = PLAN[art]
    far = P['far']
    on = YY >= far + 0.8 * np.round(vn(XX / 7.0, 0 * XX, 1.0, 41))
    t = np.clip((YY - far) / (N - far), 0, 1)
    st = 3.95 - 0.5 * t + 1.5 * (vn(XX / (5 + 6 * t), YY / (0.8 + 0.9 * t), 1.0, 42) - 0.5) + 0.8 * (vn(XX / 14.0, YY / 5.0, 1.0, 43) - 0.5)
    for x, y, rx, ry in ((5, far + 7, 15, 3.2), (59, far + 6, 13, 3.0)):
        st = st - 1.5 * ease(1.5 - np.hypot((XX - x) / rx, (YY - y) / ry))
    T.put(on, 'jp_lawn', whole(st, 2))
    fell = np.maximum(ease(1.6 - np.hypot((XX - 6) / 15, (YY - far - 8) / 4)), ease(1.6 - np.hypot((XX - 58) / 12, (YY - far - 7) / 4)))
    for i in range(60):
        x, y = int(_hash(i, 1, 44) * N), int(far + 2 + _hash(i, 2, 44) * 8)
        if _hash(i, 3, 44) < 0.62 * fell[y, x] and not (x > 47 and y > far + 4):
            T.dot(x, y, 'jp_sakura', 7.4 if i % 2 else 6.4)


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


def cherries(T, art):
    """The near cherries: dark leaning trunks, boughs, and pale blossom in loose bunches along them with the sky between."""
    P = PLAN[art]
    puffs = []
    for i, (pts, r) in enumerate(P['boughs']):
        q = np.array(pts, float)
        n = len(q)
        for k, a in enumerate(np.linspace(0.25, n - 1.001, 7 * (n - 1))):
            j = int(a)
            m = q[j] * (1 - a + j) + q[j + 1] * (a - j)
            u, v, w = (float(_hash(k, c, 80 + i)) for c in (1, 2, 3))
            if w < 0.68:
                puffs.append((m[0] + 6.5 * (u - 0.5), m[1] + 5.0 * (v - 0.5), 1.1 + 1.4 * w))
    puffs.sort(key=lambda c: c[1])
    for k, (x, y, r) in enumerate(puffs[::2]):                    # the far side of the crown, in shade
        d = np.hypot((XX - x - 1) / (r * 1.3), (YY - y - 1) / (r * 0.9)) + 0.5 * (_hash(XX, YY, k) - 0.5)
        T.put(d < 1, 'jp_sakura', whole(4.8 + 1.0 * (_hash(XX, YY, k + 7) - 0.5), 2))
    for pts, r in P['boughs']:
        on = tube(pts, r, 0.5)[0] <= 1.0
        T.put(on, 'jp_cherrybark', whole(2.2 + 1.2 * vn(XX, YY, 2.0, 5), 2))
    for pts, r0, r1 in P['trunks']:
        d, off = tube(pts, r0, r1)
        T.put(d <= 1.0, 'jp_cherrybark', whole(2.8 + 1.3 * off / r0 + 1.4 * (vn(XX / 2.0, YY / 1.0, 1.0, 9) - 0.5), 2))
        x, y = pts[0]
        T.put(box(x - r0 - 1, y, x + r0 + 1, y) | box(x - r0, y - 1, x + r0, y - 1), 'jp_cherrybark', whole(2.2 + 0.5 * np.clip(XX - x, -2, 2), 2))        # the flare of the roots
        T.put(box(x - r0 - 1, y + 1, x + r0 + 2, y + 3) & (d <= 1.0), 'jp_lawn', 2.6)
    for k, (x, y, r) in enumerate(puffs):
        x, y = round(x), round(y)
        d = np.hypot((XX - x) / (r * 1.2), (YY - y) / (r * 0.8)) + 0.5 * (_hash(XX - x, YY - y, k) - 0.5)
        T.put(d < 1, 'jp_sakura', whole(np.clip(6.4 + 0.5 * (XX - x) / r - 1.8 * (YY - y) / r + 1.2 * (_hash(XX - x, YY - y, k + 50) - 0.5), 3.8, 9.0), 2))


# ---- the deer (all face right as drawn)

# c coat, l coat in the light along the back, s coat in shade, o faint spot, u pale belly, w white rump, k its dark edge, f far leg, D cannon bone, H hoof
BODY = ['...llllllll.....',
        '.klccccccccll...',
        'kwcoccocccccccc.',
        'wwccccccoccocccc',
        'wwcccoccccccccc.',
        'wwsccccccccccc..',
        '.wsssccccccccs..',
        '..sssuuuuuusss..',
        '..ssf....f.ss...',
        '..sff....f.ss...',
        '.ss.f....f.ss...',
        '.sD.f....f.D....',
        '..D.f....f.D....',
        '..D.f....f.D....',
        '..HHhh...hhHH...']
# neck and head, each drawn with its first column on the body's column 10 and its last row on the body's row given
NECK = {
    'up': (6, ['.......e..e.',
               '......ee.ee.',
               '......eacc..',
               '.......ccEc.',
               '.......cccccN',
               '......cclmmm',
               '.....ccl....',
               '.....ccl....',
               '....cccl....',
               '...ccccl....',
               '..cccccl....',
               '..ccccl.....']),
    'ears': (6, ['............',
                 '.....e....e.',
                 '.....eeccee.',
                 '.......ccEc.',
                 '.......cccccN',
                 '......cclmmm',
                 '.....ccl....',
                 '.....ccl....',
                 '....cccl....',
                 '...ccccl....',
                 '..cccccl....',
                 '..ccccl.....']),
    'half': (6, ['......e.e....',
                 '.....eeee....',
                 '....cccccc...',
                 '..ccccccEc...',
                 '.cccccccccc..',
                 '.ccccc.sccmm.',
                 '..ccc....mmN.']),
    'deep': (11, ['.llll.....',
                  '.clcccc.e.',
                  '.ccccccce.e',
                  '..cccccceee',
                  '..sccccccc',
                  '...sssccce',
                  '......cEcc',
                  '......cccc',
                  '......mccc',
                  '......mmc.',
                  '.......mN.']),
    'reach': (6, ['.......e.e...',
                  '......eee....',
                  '.....ccccc...',
                  '....cccccEc..',
                  '...cccccccccN',
                  '..ccccc..mmm.',
                  '..cccc.......']),
}
NECK['chew'] = (6, [r if i != 5 else '......cclmmN' for i, r in enumerate(NECK['up'][1])])
COAT = dict(c=('jp_deer', 4.2), l=('jp_deer', 5.4), s=('jp_deer', 3.2), o=('jp_deer', 5.9), u=('jp_deer', 7.4), w=('jp_deer', 9.4), k=('jp_deer', 1.6), f=('jp_deer', 2.4), D=('jp_deer', 3.4), H=('jp_deer', 0.4), h=('jp_deer', 0.8),
            e=('jp_deer', 3.2), a=('jp_deer', 6.6), E=('jp_hair', 0.0), m=('jp_deer', 7.6), N=('jp_hair', 0.2))


def hind(T, x, foot, pose):
    """The hind that bows: her body stands still, her neck and head change."""
    T.sprite(BODY, x, foot, COAT)
    low, rows = NECK[pose]
    T.sprite(rows, x + 10, foot - len(BODY) + 1 + low, COAT)


# the yearling, facing left: smaller, a shorter face, greyer
YOUNG = {
    'stand': ['....ee.e......',
              '....eeee......',
              '..ccccc.......',
              '.cEccc........',
              'Ncccc.........',
              '.mm.cccllll...',
              '....cccccccl..',
              '....ccocccccck',
              '....ccccoccccw',
              '....scccccccsw',
              '.....suuuusss.',
              '.....sf..fss..',
              '.....Df...fD..',
              '.....Df...fD..',
              '....HHh..hHH..'],
    'nose': ['..............',
             '..............',
             '..............',
             '..............',
             '....e.e.......',
             '...eeeelllll..',
             '..ccccccccccl.',
             '.cEcccccocccck',
             'Nccccocccccccw',
             '.mm.scccccccsw',
             '.....suuuusssw',
             '.....sf..fss..',
             '.....Df...fD..',
             '.....Df...fD..',
             '....HHh..hHH..'],
    'graze': ['..............',
              '..............',
              '..............',
              '..............',
              '..............',
              '......lllllll.',
              '....cccccccccl',
              '..cccccocccccc',
              '..cccccccocccw',
              '.eecc.ccccccsw',
              'ecccc.uuuusss.',
              '.cEc.sf..fss..',
              '.ccc.Df...fD..',
              '.cmm.Df...fD..',
              '..mNHHh..hHH..'],
}
YOUNG['walk'] = YOUNG['stand'][:11] + ['....fs...ssf..',
                                       '...f..D..D..f.',
                                       '...f..D.D...f.',
                                       '..hh.HHHH..hh.']
YCOAT = {**COAT, 'c': ('jp_deer', 5.0), 'l': ('jp_deer', 6.2), 's': ('jp_deer', 4.0), 'e': ('jp_deer', 3.6), 'o': ('jp_deer', 7.2)}

# deer farther off, facing right: one that wanders up, grazes and wanders back, and one that stands under the right-hand tree
FAR = {'graze': ['..cccccc..',
                 '.wccccccc.',
                 '.wccccccce',
                 '..uuu.ccce',
                 '..s..s..cc',
                 '..s..s..mN'],
       'up': ['.......ee.',
              '.......ccN',
              '..cccccc..',
              '.wcccccc..',
              '.wcccccc..',
              '..suuus...',
              '..s...s...',
              '..s...s...'],
       'walk': ['.......ee.',
                '.......ccN',
                '..cccccc..',
                '.wcccccc..',
                '.wcccccc..',
                '..suuus...',
                '.s.s.s.s..',
                '.s.s.s.s..']}
FCOAT = {**COAT, 'c': ('jp_deer', 4.4), 's': ('jp_deer', 2.8)}


# ---- the people (both face left)

# h hair, s skin, S skin in shade, n nose, E eye, m mouth; j jacket, J in shade, p trousers, P in shade, t shoes
C_HEAD = ['..hhhh.',
          '.hhhhhh',
          '.ssshhh',
          '.sEsshh',
          'nsssSh.',
          '.smsS..']
CHILD = ['..jjj..',
         '.jjjjJ.',
         '.jjjjJ.',
         '.jjjjJ.',
         '.jjjjJ.',
         '.pppPP.',
         '.pp.PP.',
         '.ss.SS.',
         '.ss.SS.',
         '.kk.kk.',
         'ttt.tt.']
# bowing from the hips: a flat back, straight legs, the face toward the deer; the first column is 7 left of the standing one
C_BOW = ['..hhhh.........',
         '.hhhhhh........',
         '.sshhhh.jj.....',
         '.sEshhjjjjj....',
         'nsssShjjjjjjj..',
         '.smsSjjjjjjjjj.',
         '.......jjjjjJJ.',
         '.........jjJJJ.',
         '.........pppPP.',
         '.........pp.PP.',
         '.........ss.SS.',
         '.........ss.SS.',
         '.........kk.kk.',
         '........ttt.tt.']
C_HALF = ['..hhhh......',
          '.hhhhhh.....',
          '.ssshhh.....',
          '.sEsshh.....',
          'nsssShjjj...',
          '.smsSjjjjJ..',
          '....jjjjjJ..',
          '.....jjjjJJ.',
          '......jjjJJ.',
          '......pppPP.',
          '......pp.PP.',
          '......ss.SS.',
          '......ss.SS.',
          '......kk.kk.',
          '.....ttt.tt.']
CINK = dict(h=('jp_hair', 0.6), s=('jp_skin', 3.5), S=('jp_skin', 2.2), n=('jp_skin', 4.2), m=('jp_skin', 1.8), E=('jp_hair', 0.0), j=('jp_cloth_blue', 5.2), J=('jp_cloth_blue', 3.8), p=('jp_cloth_plum', 3.0), P=('jp_cloth_plum', 2.0),
            k=('jp_cloth_white', 8.0), t=('jp_cloth_red', 4.6))
A_HEAD = ['...hhhh.',
          '..hhhhhh',
          '..ssshhh',
          '..sEsshh',
          '.nsssshh',
          '..smsSh.',
          '...sS...']
ADULT = ['..jjjj..',
         '.jjjjjJ.',
         '.jjjjjJ.',
         '.jjjjjJ.',
         '.jjjjjJ.',
         '.jjjjjJ.',
         '.jjjjjJ.',
         '.jjjjJJ.',
         '.ppppPP.',
         '.ppp.PP.',
         '.ppp.PP.',
         '.pp..PP.',
         '.pp..PP.',
         '.pp..PP.',
         'ttt.ttt.']
AINK = dict(h=('jp_hair', 1.6), s=('jp_skin', 5.4), S=('jp_skin', 4.2), n=('jp_skin', 6.4), m=('jp_skin', 3.4), E=('jp_hair', 0.0), j=('jp_cloth_red', 5.4), J=('jp_cloth_red', 4.0), p=('jp_denim', 3.4), P=('jp_denim', 2.2), t=('jp_cloth_white', 7.0))


C_BONE, A_BONE = 2.8, 3.6                                                 # half an arm, shoulder to elbow and elbow to the middle of the hand, of the child and of the grown-up, both arms and every pose


def elbow(a, b, side, bone):
    """The elbow between shoulder a and hand b for an arm that goes to `side` (1 right, -1 left): below a hand held out, behind one held low; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * bone + 0.05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def reach(T, a, b, side, bone, ink, hand):
    """An arm from the shoulder a over its elbow to the hand, whose middle b lies between pixels: two pixels thick, darker beneath, one at the wrist, and a hand of two by two."""
    path = []
    pts, (ramp, step) = [a, elbow(a, b, side, bone), b], ink
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n)), abs(y1 - y0) > abs(x1 - x0)) for i in range(n + 1)]
    x, y = int(np.floor(b[0])), int(np.floor(b[1]))
    path = [q for q in path if not (0 <= q[0] - x <= 1 and 0 <= q[1] - y <= 1)]
    for u, v, steep in path[:-1]:                                               # the second pixel lies in front of a steep part and under a level one
        T.dot(u + steep * side, v + (not steep), ramp, step - 1.2)
    for u, v, _ in path:
        T.dot(u, v, ramp, step)
    if len(path) > 1 and path[-2][0] != u and path[-2][1] != v:                 # nor may the wrist hang on the sleeve by a corner
        T.dot(path[-2][0], v, ramp, step - 0.6)
    if not (0 <= u - x <= 1 or 0 <= v - y <= 1):                                # a wrist that would touch the hand by a corner only
        T.dot(min(max(u, x), x + 1), v, ramp, step - 0.6)
    for dx, dy, s in ((0, 0, 0.5), (1, 0, 0.5), (0, 1, 0), (1, 1, 0)):
        T.dot(x + dx, y + dy, hand[0], hand[1] + s)


def cracker(T, x, y, eaten=0):
    """A deer cracker: a thin tan round with an uneven baked rim; `eaten`: 1 with a bite out of it, 2 a last corner."""
    rows = {0: ['.BcB.', 'Bcccc', 'ccccB', 'Bdccc', '.cBB.'], 1: ['.BcB.', '..ccc', '..ccB', '.dccc', '.cBB.'], 2: ['.....', '.....', '..ccB', '..dB.', '.....']}[eaten]
    T.sprite(rows, x, y + len(rows) - 1, dict(B=('jp_wood', 4.4), c=('jp_wood', 7.2), d=('jp_wood', 5.6)))


def stack(T, x, y):
    """The packet the crackers are sold in: a short pile of rounds seen edge on, one plain paper band round it."""
    T.sprite(['CCwC', 'ccwc', 'ccwc', 'CCwC', 'CCwC'], x, y + 4, dict(c=('jp_wood', 6.4), C=('jp_wood', 5.2), w=('jp_cloth_white', 8.0)))


# ---- the story, pose by pose (32 poses a loop)

POSE = {**{p: 'up' for p in range(BEATS)}, 27: 'half', 28: 'deep', 29: 'half', 30: 'ears', 31: 'half', 0: 'deep', 1: 'deep', 2: 'deep', 3: 'half', 4: 'ears', 6: 'ears', 7: 'ears', 10: 'reach', 11: 'reach', 14: 'chew', 16: 'chew', 18: 'chew', 24: 'ears'}
BOW = {31: 1, 0: 2, 1: 2, 2: 2, 3: 1, 4: 1}
EATEN = {11: 0, 12: 0, 13: 1, 14: 1, 15: 2}
X_HIND, X_CHILD, X_ADULT, FOOT = 0, 31, 41, 61


def child(T, p):
    x, y = X_CHILD, FOOT
    blue, hand = ('jp_cloth_blue', 6.4), ('jp_skin', 3.8)
    b = BOW.get(p, 0)
    if b == 2:
        T.sprite(C_BOW, x - 8, y, CINK)
        cracker(T, x - 5, y - 6)
        reach(T, (x - 1, y - 9), (x - 1.5, y - 5.5), -1, C_BONE, blue, hand)
    elif b == 1:
        T.sprite(C_HALF, x - 5, y, CINK)
        cracker(T, x - 5, y - 7)
        reach(T, (x + 1, y - 10), (x - 1.5, y - 6.5), -1, C_BONE, blue, hand)
    elif 21 <= p <= 23:                          # turns round to the grown-up for another cracker
        T.sprite(CHILD, x, y, CINK, flip=True)
        T.sprite(C_HEAD, x, y - 11, CINK, flip=True)
        if p == 23:
            cracker(T, x + 6, y - 10)
        reach(T, (x + 3, y - 9), (x + 6.5 - (p == 23), y - 7.5 - (p == 22)), 1, C_BONE, blue, hand)
    else:
        T.sprite(CHILD, x, y, CINK)
        T.sprite(C_HEAD, x, y - 11, CINK, flip=16 <= p <= 20)
        if 8 <= p <= 10:                         # holds it out
            reach(T, (x + 3, y - 9), (x - 2.5, y - 8.5), -1, C_BONE, blue, hand)
            cracker(T, x - 8, y - 12)
        elif 11 <= p <= 14:                      # shows an empty hand
            reach(T, (x + 3, y - 9), (x - 1.5, y - 7.5), -1, C_BONE, blue, hand)
        elif p >= 24 or p <= 7:                  # keeps it at the chest
            cracker(T, x - 4, y - 9)
            reach(T, (x + 3, y - 9), (x + 0.5, y - 6.5), -1, C_BONE, blue, hand)
        else:
            reach(T, (x + 3, y - 9), (x + 1.5, y - 7.5), -1, C_BONE, blue, hand)


def adult(T, p):
    x, y = X_ADULT, FOOT - 3
    coat, hand = ('jp_cloth_red', 6.2), ('jp_skin', 5.8)
    turned = 14 <= p <= 18
    T.sprite(ADULT, x, y, AINK)
    T.sprite(A_HEAD, x + (0 if not turned else -1), y - 15, AINK, flip=turned)
    # the bag at the hip, on a strap
    for q in range(y - 14, y - 4):
        T.dot(x + 6, q, 'jp_cloth_yellow', 4.0)
    T.sprite(['bbbb', 'kBBk', 'bBBB', 'BBBB'], x + 5, y - 4, dict(b=('jp_cloth_yellow', 6.0), B=('jp_cloth_yellow', 5.0), k=('jp_cloth_yellow', 3.4)))
    if p in (21, 22):
        stack(T, x - 2, y - 12)
        T.dot(x - 2, y - 10, 'jp_skin', 4.6)                                   # the far hand's fingers round the packet
        T.dot(x - 2, y - 9, 'jp_skin', 4.6)
        reach(T, (x + 3, y - 13), (x - 0.5, y - 7.5), -1, A_BONE, coat, hand)
        cracker(T, x - 5, y - 7)
    elif turned and p >= 15:
        stack(T, x - 6, y - 21)
        reach(T, (x + 3, y - 13), (x - 3.5, y - 15.5), -1, A_BONE, coat, hand)
    else:
        stack(T, x - 2, y - 12)
        reach(T, (x + 3, y - 13), (x + 0.5, y - 7.5), -1, A_BONE, ('jp_cloth_red', 6.8), hand)


def young(p):
    """The yearling's place and pose: grazes near the edge, steps up, noses at the bag, steps back when the grown-up turns, and grazes again."""
    if p in (8, 9, 10, 11):
        return 52 - (p - 7), ('walk', 'stand')[p % 2]
    if 12 <= p <= 18:
        return 48 + (p % 2 if p > 13 else 0), 'nose'
    if p in (19, 20, 21, 22):
        return 48 + (p - 18), ('stand', 'walk')[p % 2]
    if 23 <= p <= 29:
        return 52, 'graze'
    return 52, 'stand'


def far_deer(p):
    """The deer that wanders up from the left under the trees: its column, pose and whether it is turned round; None while it is away."""
    q = (p - 20) % BEATS
    if q < 6:
        return -8 + 2 * q, ('walk', 'up')[q % 2], False
    if q < 17:
        return 3, 'graze', False
    if q < 22:
        return 2 - 2 * (q - 16), ('walk', 'up')[q % 2], True
    return None


# petals: the pose each lets go, its column and row then, the drift over its fall and the row where it lies down
FALL = {True: [(2, 22, 17, -9, 50), (9, 53, 26, -7, 47), (15, 14, 26, 9, 47), (24, 34, 19, -8, 49)],
        False: [(2, 17, 32, 7, 50), (10, 53, 32, -6, 47), (20, 19, 31, 8, 48)]}


def petals(T, art, p):
    for i, (go, x, r, side, end) in enumerate(FALL[art]):
        t = (p - go) % BEATS
        long = (end - r) / 1.6
        if t <= long:
            u = t / long
            T.dot(x + side * u + 1.0 * np.sin(2.1 * t + i), r + (end - r) * u, 'jp_sakura', 9.0)


def shade_under(T, x0, x1, row):
    """A soft shade on the grass under whoever stands there."""
    on = np.hypot((XX - (x0 + x1) / 2) / ((x1 - x0) / 2 + 1), (YY - row) / 1.4) < 1
    T.lift(on & T.isa('jp_lawn'), -1.6)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.put(YY >= 0, 'jp_noon', whole(sky_steps(P['sky'], YY), 4))
        hill(T, art)
        for i, c in enumerate(P['lone']):
            crown(T, *c, 40 + 7 * i)
        lawn(T, art)
        cherries(T, art)
        shade_under(T, X_HIND + 1, X_HIND + 15, FOOT)
        shade_under(T, X_CHILD, X_CHILD + 7, FOOT)
        shade_under(T, X_ADULT, X_ADULT + 7, FOOT - 3)
        T.sprite(FAR['up'], 49, P['far'] + 4, FCOAT)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    P = PLAN[art]
    T = still(art).copy()
    petals(T, art, p)
    at = far_deer(p)
    if at:
        T.sprite(FAR[at[1]], at[0], P['far'] + 6, FCOAT, flip=at[2])
    x, pose = young(p)
    shade_under(T, x + 3, x + 13, FOOT - 4)
    T.sprite(YOUNG[pose], x, FOOT - 4, YCOAT)
    adult(T, p)
    if p in EATEN:                                # held in her lips, so drawn before her muzzle
        cracker(T, X_HIND + {11: 23, 12: 21}.get(p, 20), FOOT - (12 if p == 11 else 16), EATEN[p])
    hind(T, X_HIND, FOOT, POSE[p])
    child(T, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'afternoon')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_noon', i / 10))) for t in TEXT for i in range(24, 101)) >= 4.55
    skies = {'noon': [(y, pk.shade('jp_noon', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
