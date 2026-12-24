"""kangaroo-beach: kangaroos and wallabies on a wide wet beach as the sun comes up out of the sea at Cape Hillsborough, Queensland; Australia, the opener, on a 64x64 LED panel.

The picture. The sea and the sun lie at the left; at the right a dark wooded headland comes down to the beach, with a small islet off its point. The shore runs from the lower left up to the headland's foot. It has four parts, each with a tone of its own:
the sea, the wash with its bright edge, the wet sand, and a wedge of dry sand at the right that mirrors nothing. The wet sand takes the colours of the sky above it, coral and gold far out, violet near us, and thin level ripples break it up.
Four animals, two of each kind: a big eastern grey kangaroo at the right, another farther out, a young agile wallaby at the left, and a grown one on the dry sand. The sun is behind them, so they are dark with a warm rim, but their coats keep their colour.

The story, once a loop (48 frames at 200 ms, on a three-frame beat). A wash slides up the sand. The young wallaby looks up, waits a moment too long, gets its feet wet and hops up the beach past the big kangaroo in two long hops. The kangaroo sits chewing
and turns its head to follow; the two farther out look round as well. The wash draws back and has left a new mangrove pod. The wallaby walks down again with its nose to the sand, and once it is well clear the big kangaroo bends down on its
forepaws and tail to feed too, then sits up as the next wash comes in.

How the loop closes. The wallaby goes out and comes home over the same sand. The first pod is eaten and the next wash brings another to the same place. The swells close on themselves after 32 poses. The sun stands still: in ten seconds it would rise
by less than a tenth of its own width, under a pixel here.

The mirror. An animal's image is its own drawing of the same pose, turned over about the row its feet stand on and painted in the tones of the wet sand. It meets the feet while the animal stands, parts from them when it hops, and loses rows to the ripples.
The images of the two dark kangaroos are bluer than their coats and fade out within a few rows, so that they are not read as legs.

The face. The horizon lies eight rows lower than in the art, on row 32, and the headland starts at the right of the date, so that the clock and date have plain violet sky and the light text pair. The ears of the big kangaroo stay below row 28.

Facts, from written sources. Agile wallabies and eastern grey kangaroos come down to this beach at sunrise and look for mangrove pods and seaweed left by the tide. The headlands are steep and rocky, with hoop pines; an islet is joined to the shore by a
causeway at low tide. The agile wallaby is sandy, paler below, with a pale cheek stripe and a black tail tip. The grey kangaroo is larger and grey brown, and leans on its tail as on a fifth leg when it moves slowly. The islet's outline and the exact
direction of the view are not taken from a source. Visitors are asked not to feed the animals; there are no people in the picture.

Scale. The big kangaroo is 22 rows tall when it sits up, about 1.2 m, so about 18 px a metre where it stands; the young wallaby in front of it is 12 rows, about 0.6 m. The two animals farther out are drawn smaller for their distance.

Set here for the series: the au_* ramps and the text pairs; Tones and the small helpers around it; `mirror`, `ripples`, `shore`, `beast`, `stand`, `pale_image`; and, tried only in still scenes, `tube`, `rock_wall`, `gum`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kangaroo-beach'
FRAMES, SPEED = 48, 200
META = {"title": "Kangaroos on the Beach", "category": "nature",
        "description": "Kangaroos and wallabies nose along the tideline at Cape Hillsborough, Queensland, as the sun comes up out of the sea. A young wallaby gets its feet wet and hops up the shining sand past a big grey kangaroo. "
                       "#australia #kangaroo #pixelart"}
# the series' text pairs: light for the violet top of a sunrise or sunset, storm, dusk and night; dark for morning and late skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- skies
    'au_sunrise': pk.make_ramp(['#1C1E50', '#43347C', '#8E4C8A', '#E07A78', '#FBB56E', '#FFECBE']),
    'au_morning': pk.make_ramp(['#4A78AC', '#7AA2C6', '#A8C2D2', '#D6D6CC', '#F6E2BE', '#FFF4DC']),
    'au_late': pk.make_ramp(['#345E96', '#628AB2', '#A2AEAE', '#DEBC88', '#FACB78', '#FFEEC0']),
    'au_sunset': pk.make_ramp(['#28174A', '#56265E', '#9C3A62', '#DE5E4C', '#F99A4C', '#FFDE92']),
    'au_storm': pk.make_ramp(['#1C1A3A', '#34305A', '#544C78', '#7E6E8C', '#C69C80', '#FBDC9A']),
    'au_dusk': pk.make_ramp(['#10304C', '#1F5268', '#4C7C8C', '#9C93A0', '#DE9C9C', '#FCCFAE']),
    'au_night': pk.make_ramp(['#0A0E2C', '#121E48', '#20346A', '#3A5488', '#7288A8', '#C4CCD0']),
    # ---- water
    'au_sea': pk.make_ramp(['#17244E', '#2F4070', '#6A5688', '#BC7484', '#F2A878', '#FFE6B4']),
    'au_turquoise': pk.make_ramp(['#0C3C5A', '#0F6680', '#1C98A4', '#56C6BE', '#A6E4D2', '#EEFAEA']),
    'au_pool': pk.make_ramp(['#0E3850', '#14605F', '#2A9088', '#66BCA6', '#B0DEC4', '#F2F8E2']),
    'au_harbour': pk.make_ramp(['#0E2144', '#1C4066', '#3A6A88', '#7C98A0', '#D2BE9C', '#FFEAB8']),
    'au_wetsand': pk.make_ramp(['#2A2048', '#503A6C', '#90587E', '#CE7C78', '#F0AE74', '#FFE3AC']),
    'au_flood': pk.make_ramp(['#141A34', '#283452', '#485876', '#76809A', '#B2AEB4', '#EEE0C0']),
    'au_tarn': pk.make_ramp(['#0E1A30', '#1C3448', '#365866', '#648488', '#A2B4AC', '#E6E2CC']),
    'au_bay': pk.make_ramp(['#1E4668', '#3C7690', '#6CA4AE', '#A4C8C0', '#DADFC4', '#FFF4D8']),
    'au_shallows': pk.make_ramp(['#1A7090', '#2CA0AE', '#66C8C0', '#A6E0CE', '#D8EEDA', '#FCFAE8']),
    'au_creek': pk.make_ramp(['#10221E', '#20402E', '#40684A', '#729474', '#B0C6A4', '#ECF2D6']),
    'au_river': pk.make_ramp(['#1E2A34', '#3A4C48', '#66745A', '#A09668', '#DCBE80', '#FFE8B4']),
    'au_foam': pk.make_ramp(['#5C5A8C', '#9084AC', '#C4AABC', '#EACBC0', '#FCE6CC', '#FFF9EC']),
    # ---- ground
    'au_sand': pk.make_ramp(['#402E54', '#725262', '#A67C6E', '#D0A67E', '#F0CF9E', '#FFF0CC']),
    'au_whitesand': pk.make_ramp(['#56688E', '#8C9CB2', '#BCC4C4', '#E0D8C8', '#F6EAD2', '#FFFAEC']),
    'au_redearth': pk.make_ramp(['#341636', '#682838', '#A23E30', '#CE6034', '#EE9250', '#FFCE8E']),
    'au_dust': pk.make_ramp(['#5A2C44', '#944A48', '#CC7650', '#EEA264', '#FFCF92', '#FFF0CC']),
    'au_rock': pk.make_ramp(['#2C2440', '#54424E', '#86685A', '#B8936C', '#E2C08E', '#FBE8BE']),
    'au_darkrock': pk.make_ramp(['#121630', '#262A44', '#42465A', '#6C6A72', '#A49688', '#E0CCAA']),
    'au_dolerite': pk.make_ramp(['#181C38', '#30364E', '#525A6C', '#7E8288', '#B2ACA2', '#E8DAC2']),
    'au_opalrock': pk.make_ramp(['#341C30', '#6A3A3C', '#A8664C', '#D69A68', '#F2C890', '#FFEDC6']),
    'au_ochre': pk.make_ramp(['#3E2440', '#764446', '#B4703C', '#DC9C4C', '#F6CA7E', '#FFEEC0']),
    'au_drygrass': pk.make_ramp(['#3A2C3C', '#6C5442', '#A6854C', '#D4B264', '#F0D690', '#FEF2C8']),
    'au_buttongrass': pk.make_ramp(['#221E30', '#46383A', '#785A3C', '#A88648', '#D2B676', '#F4E6B8']),
    # ---- plants
    'au_gum': pk.make_ramp(['#1C2636', '#36443E', '#5C6A4C', '#8A9266', '#BEBE8E', '#EEE8C4']),
    'au_gumbark': pk.make_ramp(['#342C4A', '#665468', '#A08482', '#CEB2A0', '#EED8BC', '#FFF6E0']),
    'au_headland': pk.make_ramp(['#141A38', '#232C4A', '#38465A', '#5A6A64', '#969672', '#E0CC94']),
    'au_rainforest': pk.make_ramp(['#0A1E26', '#12382F', '#24603C', '#4E8C48', '#96BC64', '#E0EEA6']),
    'au_fanpalm': pk.make_ramp(['#0E2A22', '#1E5230', '#458238', '#84B046', '#C6DA70', '#F6F8BC']),
    'au_lily': pk.make_ramp(['#14262E', '#2A4A3C', '#4E7850', '#86A266', '#C0CC8C', '#F0F0C6']),
    # ---- made things
    'au_steel': pk.make_ramp(['#161E3C', '#303E58', '#586A7C', '#8C989C', '#C8BCA4', '#FFEBC4']),
    'au_pylon': pk.make_ramp(['#2C2A48', '#5A5468', '#8C8286', '#BEAC98', '#E6D0AC', '#FFF2D2']),
    'au_timber': pk.make_ramp(['#1E1628', '#3E2C36', '#6A4A40', '#9A7054', '#CAA076', '#F0D4A6']),
    'au_oldboard': pk.make_ramp(['#22202E', '#423E48', '#6C6866', '#989286', '#C6BEAA', '#F2EAD2']),
    'au_brick': pk.make_ramp(['#2A1630', '#562C38', '#8A4840', '#B87054', '#DEA47C', '#FAD8B0']),
    'au_iron': pk.make_ramp(['#1E2438', '#3E485A', '#6C7880', '#9CA4A0', '#CECAB6', '#F8EED2']),
    'au_asphalt': pk.make_ramp(['#14182E', '#2A2E46', '#484C5E', '#72727C', '#A8A09A', '#DECFB8']),
    'au_canvas': pk.make_ramp(['#443C64', '#7C7288', '#B2A298', '#DCC8A8', '#F6E6C6', '#FFFAE6']),
    'au_glass': pk.make_ramp(['#101C36', '#22385A', '#426484', '#749AB0', '#B2CCCE', '#ECF4EA']),
    'au_lamp': pk.make_ramp(['#381A36', '#7A3638', '#C26C34', '#F2A648', '#FFD684', '#FFF5D6']),
    'au_opal': pk.make_ramp(['#101A4C', '#14487E', '#128A8E', '#3CC88A', '#A2F0A8', '#F2FFE0']),
    'au_paint_red': pk.make_ramp(['#340E2E', '#6E1A34', '#AC2E34', '#DC5040', '#F69470', '#FFD8B8']),
    'au_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'au_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'au_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'au_paint_rose': pk.make_ramp(['#42204C', '#82406A', '#C06882', '#E896A0', '#FAC4BC', '#FFEADC']),
    'au_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    # ---- living things
    'au_roo': pk.make_ramp(['#1C1630', '#38293C', '#62484C', '#907060', '#D29E70', '#FFDFA0']),
    'au_wallaby': pk.make_ramp(['#281A32', '#5A3638', '#92603E', '#C08E54', '#EABE7E', '#FFEBBC']),
    'au_wombat': pk.make_ramp(['#1C1626', '#3A2E36', '#64524C', '#907A66', '#C0AA88', '#EADCB8']),
    'au_penguin': pk.make_ramp(['#0E1636', '#1E3260', '#3C5E8E', '#7A98B0', '#C6D2D2', '#FAF6E8']),
    'au_galah': pk.make_ramp(['#4A1E44', '#8C3658', '#CC5C74', '#EC8C92', '#FBBEB4', '#FFEADC']),
    'au_pelican': pk.make_ramp(['#12142C', '#3A3C58', '#787C98', '#B4B4BE', '#E6DED0', '#FFFAEA']),
    'au_jabiru': pk.make_ramp(['#0C1230', '#143050', '#2C5C6C', '#9CA4AC', '#DAD8D0', '#FCF8EA']),
    'au_croc': pk.make_ramp(['#121A20', '#28342E', '#4A543C', '#787C54', '#B0AC7E', '#E8DEB4']),
    'au_cassowary': pk.make_ramp(['#0A0C1C', '#161A32', '#2A3450', '#56627A', '#98A0A6', '#DEDCCE']),
    'au_magpie': pk.make_ramp(['#0A0C20', '#181E3A', '#343E60', '#8088A0', '#D0D0D0', '#FCF8EC']),
    'au_dog': pk.make_ramp(['#22142A', '#502C30', '#8A5038', '#BC8052', '#E2B482', '#FAE4BC']),
    'au_pod': pk.make_ramp(['#1E1A2C', '#3E3A34', '#6A6A3A', '#A09244', '#D8BE6C', '#FBEAB0']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'au_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'au_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'au_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'au_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'au_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'au_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'au_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'au_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'au_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'au_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
FINE = ('au_sunrise', 'au_morning', 'au_late', 'au_sunset', 'au_storm', 'au_dusk', 'au_night', 'au_sea', 'au_turquoise', 'au_pool', 'au_harbour', 'au_wetsand', 'au_flood', 'au_tarn', 'au_bay', 'au_shallows', 'au_creek', 'au_river', 'au_foam')   # quarter steps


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


# ---- the animals, drawn facing left. d shade, D deep shade, m coat, l coat turned to the open sky, b pale throat, belly and cheek, E inside of an ear, e eye, n nose or paw, k black tail tip; the sun's rim is laid on by `beast`
ROO = {
    'feed': ['................mmmmm...............',
             '..............mmmmmmmm..............',
             '............mmmmmmmmmmm.............',
             '..m..m.....mmmmmmmmmmmmm............',
             '..mE.mE...mmmmmmmmmllmmm............',
             '..mE.mE..mmmmmmmmdllllmmm...........',
             '..mE.mE.mmmmmmmmdlllllmmm...........',
             '...m.mmmmmmmmmmdlllllldmm...........',
             '..mmmmmmmmmmmbdlllllldDdmm..........',
             '.mmemmmm.mmmb.dlllllddD.dmm.........',
             '.mmmmmb..dmm..dllldddD...dmmm.......',
             'mmmbbb..dm.....ddlldd.....dmmmm.....',
             'nmbb....dm......dddddd.....dmmmmmmmm',
             'nb......dm......Ddddd.......dmmmmmmm',
             '.......nn....ddddddddd........dddddd'],
    'half': ['.....m..m...........................',
             '.....mE.mE......mmmmm...............',
             '.....mE.mE....mmmmmmmm..............',
             '.....mE.mE..mmmmmmmmmmm.............',
             '......m.mm.mmmmmmmmmmmmm............',
             '.....mmmmmmmmmmmmmmllmmm............',
             '...mmemmmmmmmmmmmdllllmmm...........',
             '..mmmmmmmmmmmmmmdlllllmmm...........',
             '..nmbbb.bmmmmmmdlllllldmm...........',
             '...bb...bmmmmbdlllllldDdmm..........',
             '.........mmmb.dlllllddD.dmm.........',
             '.........dmm..dllldddD...dmmm.......',
             '........dm.....ddlldd.....dmmmm.....',
             '........dm......dddddd.....dmmmmmmmm',
             '........dm......Ddddd.......dmmmmmmm',
             '.......nn....ddddddddd........dddddd'],
    'rise': ['......m..m....................',
             '.....mE.mE....................',
             '.....mE.mEm...................',
             '.....mE.mEm...................',
             '......mmmm....................',
             '....mmmmmm....................',
             '..mmmemmmmm...................',
             '..nmmmmmmmmmm.................',
             '...bbb.bmmmmmmm...............',
             '........bmmmmmmmm.............',
             '.......dmmmmmmmmmm............',
             '......dmbmmllllmmmm...........',
             '......dm.bllllllmmm...........',
             '.....dm..blllllllmmm..........',
             '.....n...bllllllldmmm.........',
             '..........dlllllddmmmm........',
             '..........ddllllDDdmmm........',
             '...........dddddD..dmmmm......',
             '..........Dddddd.....ddmmm....',
             '........dddddddd.......dddmmm.'],
    'look': ['......m..m................',
             '.....mE.mE................',
             '.....mE.mEm...............',
             '.....mE.mEm...............',
             '......m.mm................',
             '.....mmmmm................',
             '...mmemmmm................',
             '..mmmmmmmm................',
             '..nmbbbmm.................',
             '...bb.bmm.................',
             '......bmmm................',
             '.....dmmmmm...............',
             '....dmbmmmmm..............',
             '...dm.bmmmmmmm............',
             '...dm.bllllmmmm...........',
             '...n..bllllllmmm..........',
             '.....blllllllldmm.........',
             '.....dllllllllddmm........',
             '.....ddllllllddmmmm.......',
             '......dddlllDD.ddmmmm.....',
             '.....Dddddd.....ddmmmmm...',
             '...dddddddd.......dddmmmmm'],
}
ROO['back'] = [(('.' + r[:14][::-1]) if j < 10 else r).ljust(26, '.') for j, r in enumerate(ROO['look'])]
YOUNG = {                                           # the young wallaby
    'feed': ['..............mmm...........',
             '...m..m.....mmmmmm..........',
             '...mE.mE..mmmmmmllm.........',
             '...mE.mE.mmmmmmdlllm........',
             '....m.m.mmmmmmdllllm........',
             '..mmemmmmmmm.dlllldmm.......',
             '.mmmmm.dm....dllld.mmm......',
             'nmbb...dm.....ddld...mmm....',
             'nb.....dm......ddd....mmmmk.',
             '......nn....dddddd......mmkk'],
    'step': ['..............mmm...........',
             '..m..m......mmmmmm..........',
             '..mE.mE...mmmmmmllm.........',
             '..mE.mE..mmmmmmdlllm........',
             '...m.m.mmmmmmmdllllm........',
             '.mmemmmmmmmm.dlllldmm.......',
             'mmmmm.dmdm...dllld.mmm......',
             'nbb..dm..dm...ddld...mmm....',
             '.....dm...n....ddd....mmmmk.',
             '....nn.....dddddd.......mmkk'],
    'look': ['..m..m............',
             '..mE.mE...........',
             '..mE.mE...........',
             '.mmemm............',
             'mmmmmm............',
             'nbb.bmm...........',
             '...dmmmm..........',
             '..dmbllmm.........',
             '..n.bllllmm.......',
             '....dlllddmm......',
             '.....dddD.dmmm....',
             '...ddddd....mmmmkk'],
    'turn': ['..m..m.....',
             '..mE.mE....',
             '..mE.mE....',
             '.mmemm.....',
             '.nmmmm.....',
             '..bbmmm....',
             '..bblmmm...',
             '.dbbllmm...',
             '.n.blllmm..',
             '...dlllddm.',
             '...dddddmm.',
             '..ddd.dd.m.'],
    'off': ['..m..m..............',
            '..mE.mE.............',
            '..mE.mE.............',
            '.mmemm..............',
            'mmmmmmm.............',
            'nbb.bmmmm...........',
            '...dmbmmmmm......mkk',
            '...n..blllmmm..mmm..',
            '......blllllmmmmm...',
            '.......bdlldmmm.....',
            '.........ddd........',
            '..........dd........',
            '...........dd.......',
            '.........dddd.......'],
    'air': ['..m..m...............',
            '..mE.mE..............',
            '..mE.mE..............',
            '.mmemmm..............',
            'mmmmmmmmm............',
            'nbb.bmmmmmmm.........',
            '...dm.bllllmmm.......',
            '...n..bllllldmmmmm...',
            '......dddlldd.mmmmmkk',
            '....ddddddd..........',
            '...dd................'],
    'down': ['...m..m..............',
             '...mE.mE.............',
             '...mE.mE.............',
             '..mmemm..............',
             '.mmmmmmm.............',
             '.nbb.bmmmm.......mkk.',
             '....dmbmmmmm..mmmmm..',
             '....n.bllllmmmmmm....',
             '......bllllldm.......',
             '.....dddlddd.........',
             '....dd.dd............',
             '...dd................',
             '.ddd.................'],
}
FAR = {                                             # a grey kangaroo farther off, and a grown wallaby
    'look': ['..m.m.........',
             '..m.m.........',
             '..m.mm........',
             '.memm.........',
             'nmmmm.........',
             '.bb.mm........',
             '..dmmmm.......',
             '..dbllmm......',
             '..n.bllmmm....',
             '....bllllmm...',
             '...dlllldDmmm.',
             '..dddddd...mmm'],
    'wlook': ['..m.m.......',
              '..E.E.......',
              '.memm.......',
              'nbbmm.......',
              '..bmmm......',
              '.dbllmm.....',
              '.n.bllmm....',
              '...dlldmm...',
              '..dddd..mmkk'],
}
FAR['flick'] = ['..m........', '..m........', '..m.mmm....'] + FAR['look'][3:]                       # an ear laid back
FAR['back'] = ['...m.m........', '...m.m........', '..mm.m........', '...mmem.......', '...mmmmn......', '...mmbb.......'] + FAR['look'][6:]
FAR['wflick'] = ['..m.........', '..E.mm......'] + FAR['wlook'][2:]
FAR['wback'] = ['...m.m......', '...E.E......', '...mmem.....', '...mmbbn....'] + FAR['wlook'][4:]


# ---- the plan of each version: rows and columns on the panel

# hor: the sea's first row; far: the column where the shore meets the headland; sun: (column, radius); sky: (row, step) stops on au_sunrise; feet: the row under each animal's feet
PLAN = {
    True: dict(hor=24, far=50, sun=(10, 4.4), sky=[(0, 1.0), (8, 2.6), (15, 4.6), (20, 6.2), (24, 7.8)],
               head=[(40, 23.6), (43, 22), (45, 19), (47, 17.4), (49, 15), (52, 13.4), (55, 11), (58, 10), (61, 7.6), (64, 6.6)],
               isle=[(31.4, 24), (32, 21.6), (33, 19.4), (35, 18.6), (37, 20), (39.4, 21.6), (42, 24)],
               roo=(27, 48), young=52, mate=(14, 34), wall=(52, 30)),
    False: dict(hor=32, far=50, sun=(9, 4.4), sky=[(0, 0.8), (13, 1.8), (25, 3.0), (28, 5.2), (32, 7.6)],
                head=[(42, 31.6), (45, 30), (47, 28), (49, 26.6), (52, 25.4), (55, 23), (58, 21.6), (61, 19.6), (64, 18.4)],
                isle=[(33.4, 32), (34, 30), (35, 28.4), (37, 28), (39, 29.2), (41, 30.4), (43.6, 32)],
                roo=(27, 52), young=55, mate=(14, 41), wall=(52, 37)),
}
CLOUDS = [(28, 4.4, 15, 1.7), (50, 3.0, 10, 1.2), (21, 10.4, 12, 1.4), (39, 13.4, 6, 0.8), (3, 15.2, 8, 0.9), (26, 17.6, 7, 0.7)]        # in the art: (column, row, half its width, half its height)
LOW = [(24, 28.4, 7, 0.7), (45, 25.6, 5, 0.6)]                                                                                         # on the face, under the date


def wash_level(p):
    """How far the wash has run up the sand at each pose, 0 to 1: it comes in over six poses and draws back more slowly."""
    return {0: .36, 1: .70, 9: .90, 10: .84, 11: .60, 12: .43, 13: .31, 14: .21, 15: .12, 16: .05, 30: .06, 31: .18}.get(p, 1.0 if p < 9 else 0.0)


def shore(art, w):
    """The column of the water's edge on each row. Lines along the shore run away from us to the headland's foot; the wash swings the near part of the edge up the sand in shallow tongues."""
    P = PLAN[art]
    d = np.maximum(YY - P['hor'], 0.01)
    lobe = 0.74 + 0.26 * ease((d - 3) / 17.0)
    tongue = 0.035 * d * np.sin(d * 0.42 + 0.4) * w
    return P['far'] - d * (4.4 - 2.75 * w * lobe) + tongue


def dry(art):
    """The dry beach: a wedge at the right, above the last high water."""
    P = PLAN[art]
    return (YY >= P['hor']) & (XX > P['far'] - 5 + 0.95 * (YY - P['hor']) + 1.4 * (vn(YY / 3.0, 0 * YY, 1.0, 5) - 0.5))


def sky(T, art):
    P = PLAN[art]
    cx, r = P['sun']
    glow = np.exp(-(((XX - cx) / 17.0) ** 2 + ((YY - P['hor']) / 7.0) ** 2))
    st = sky_steps(P['sky'], YY) + 1.5 * glow
    T.put(YY < P['hor'], 'au_sunrise', whole(st, 4))
    for i, (x, y, a, b) in enumerate(CLOUDS if art else LOW):              # long drifts, lit from below
        u = (XX - x) / a
        thick = b * np.sqrt(np.clip(1 - u * u, 0, 1)) * (0.5 + 1.0 * vn(XX / 3.4, 0 * XX, 1.0, 40 + i))
        on = (np.abs(YY - y) < thick) & (YY < P['hor'])
        under = on & ~shifted(on, 0, -1)
        T.put(on, 'au_sunrise', whole(st + 0.9, 4))
        T.put(under, 'au_sunrise', whole(np.minimum(st + 2.4, 7.4), 4))
    T.put((np.hypot(XX - cx, YY - P['hor'] + 0.4) < r) & (YY < P['hor']), 'au_sunrise', 10)


def land(T, art):
    """The wooded headland at the right, ending in broken rock, and the wedge of an islet off its point."""
    P = PLAN[art]
    for name, seed, st in (('isle', 3, 3.4), ('head', 7, 2.4)):
        top = curve(P[name], XX + 0.5) - 1.5 * (_hash(XX, 0 * XX, seed) > 0.74) + 0.7 * (_hash(XX, 0 * XX, seed + 1) - 0.5)
        x0, x1 = P[name][0][0], P[name][-1][0]
        on = (YY + 0.5 > top) & (YY < P['hor']) & (XX + 0.5 > x0) & (XX + 0.5 < x1 + 0.01)
        lit = 1.7 * (vn(XX / 3.2, YY / 2.0, 1.0, seed) - 0.5) - 0.05 * (YY - top)
        T.put(on, 'au_headland', whole(st + lit, 2))
        edge = on & ~shifted(on, 1, 0) | on & ~shifted(on, 0, 1) & (_hash(XX, YY, seed) > 0.45)
        T.put(edge, 'au_headland', whole(st + 3.4 - 0.05 * (XX - x0), 2))    # the side towards the sun takes its colour
        T.put(on & (YY > P['hor'] - 2.5) & (vn(XX / 2.0, YY, 1.0, seed) > 0.42), 'au_darkrock', whole(2.6 + 2.0 * (vn(XX / 1.6, YY, 1.0, 9) - 0.4), 2))


def mirror(art):
    """What wet sand shows at each pixel: the sky as far above the horizon as the pixel lies below it, darker, with the sun's glow drawn out below the sun."""
    P = PLAN[art]
    up = sky_steps(P['sky'], 2 * P['hor'] - YY)
    d = YY - P['hor']
    glow = np.exp(-((XX - P['sun'][0] - 0.12 * d) / (6.5 + 0.10 * d)) ** 2) * np.exp(-d / 26.0)
    return 0.92 * up + 1.0 + 2.0 * glow + 0.9 * (vn(XX / 15.0, YY / 3.4, 1.0, 14) - 0.5)


def ripples(art):
    """Thin level strokes where a ridge of sand stands out of the film of water: dark ones and a few bright ones, longer towards us, unevenly spread."""
    P = PLAN[art]
    d = np.maximum(YY - P['hor'], 0)
    n = vn(XX / (4.0 + 0.22 * d), YY * 1.0, 1.0, 33) + 0.35 * (vn(XX / 17.0, YY / 6.0, 1.0, 34) - 0.5)
    return n > 0.74, n < 0.19


def sands(T, art):
    P = PLAN[art]
    wet = YY >= P['hor']
    dark, light = ripples(art)
    st = mirror(art)
    T.put(wet, 'au_wetsand', whole(st, 4))
    T.put(wet & dark, 'au_wetsand', whole(st - 1.0, 4))
    T.put(wet & light, 'au_wetsand', whole(st + 1.0, 4))
    # a few unlike pieces of the sun's own light, none below another
    cx = P['sun'][0]
    for dy, dx, w in ((9, 2, 4), (12, -2, 3), (17, -8, 4)):
        y = P['hor'] + dy
        T.put((YY == y) & (XX >= cx + dx) & (XX < cx + dx + w), 'au_wetsand', 9.0 - 0.07 * dy)
    # dry sand: no mirror, a plain warm violet brown, with a damp line along its foot
    on = dry(art)
    d = YY - P['hor']
    T.put(on, 'au_sand', whole(4.6 - 0.05 * d + 1.5 * (vn(XX / 5.0, YY / 1.6, 1.0, 17) - 0.5), 2))
    T.put(~on & (shifted(on, -1, 0) | shifted(on, -2, 0) | shifted(on, -3, 0)) & (YY > P['hor'] + 1), 'au_sand', whole(3.0 + 1.0 * shifted(on, -1, 0), 2))


def sea(T, art, p, w):
    """The sea to its last thin wash: a gold road near the sun, low swells that come in, a small breaking line, and the film that slides up the sand with a broken lace of foam."""
    P = PLAN[art]
    d = np.maximum(YY - P['hor'], -1.0)
    rest = shore(art, 0.0) - 1.0
    edge = shore(art, w)
    water = (d >= 0) & (XX < edge)
    deep = (d >= 0) & (XX < rest) & (d < 13)
    cx = P['sun'][0]
    glow = np.exp(-((XX - cx) / (5.0 + 0.5 * d)) ** 2)
    st = mirror(art)
    # the film: smoother and a little brighter than the sand it covers
    T.put(water, 'au_wetsand', whole(st + 0.8 + 0.6 * (pvn(XX / 9.0 + p / 8.0, YY / 1.4, 4, 26) - 0.5), 4))
    swell_ = pvn(XX / 8.0 - p / 8.0, YY * 1.0, 4, 3)                       # repeats every four cells and drifts four in 32 poses, so the loop closes
    T.put(deep, 'au_sea', whole(4.4 - 0.12 * d + 3.6 * glow + 2.0 * (swell_ - 0.5), 4))
    # small breakers: pale broken crests that run along the shore, come in one after the other and fade into the film
    for k in range(2):
        t = ((p + 16 * k + 5) % 32) / 32.0
        c = (P['far'] - XX) / (17.0 - 12.6 * t ** 0.6)
        on = deep & (np.abs(d + 0.0 - c) < 0.5) & (XX < P['far'] - 12) & (vn(XX / 4.0, 0 * XX + 9 * k, 1.0, 50) > 0.50)
        T.put(on, 'au_foam', whole(np.full((N, N), 2.4 + 4.0 * np.sin(np.pi * min(1, t + 0.1))), 2))
        T.put(shifted(on, 0, 1) & deep, 'au_sea', whole(3.4 + 2.0 * glow, 4))
    # the edge: a bright line of foam, thicker in the hollows between the tongues, with a dark wet line in front and one older thread behind
    near = np.clip((d - 3) / 12.0, 0, 1)
    gap = edge - XX
    T.put((d > 2) & (gap <= 0) & (gap > -1.6), 'au_wetsand', whole(st - 1.4, 4))
    slope = 4.4 - 2.75 * w * (0.74 + 0.26 * ease((d - 3) / 17.0))              # columns to a row: the line stays joined where it runs flat
    T.put(water & (d > 1) & (gap <= np.maximum(1.0, slope * 0.85) + 0.7 * near * w) & (vn(XX / 3.0, YY / 2.0, 1.0, 61) > 0.24), 'au_foam', whole(4.8 + 2.4 * near + 0.8 * w, 2))
    if w > 0.05:                                                           # what the last wave left on the film: a few level threads
        for r, back, long in ((9, 5, 3), (12, 9, 4), (15, 5, 5), (19, 10, 4), (23, 6, 6)):
            y = P['hor'] + r
            x = edge[y, 0] - back - r * 0.25
            T.put(water & (YY == y) & (XX > x - long) & (XX <= x), 'au_wetsand', whole(st + 2.0, 4))
    return water


# ---- the animals on the sand

RISE = 8.4
COAT = {'au_roo': dict(D=1.5, d=2.9, m=3.7, l=4.9, b=6.2, E=4.8, e=0, n=0, k=0.4), 'au_wallaby': dict(D=1.2, d=2.4, m=4.4, l=5.3, b=7.6, E=6.0, e=0, n=0, k=0.4)}


def beast(rows, ramp, x0, foot, flip=False, up=0):
    """An animal as {(x, y): step}: its letters' tones, and a warm rim along every edge that faces up or towards the sun at the left. up: rows its feet are off the sand."""
    w = max(map(len, rows))
    rows = [r.ljust(w, '.') for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]
    at = lambda i, j: rows[j][i] if 0 <= i < w and 0 <= j < len(rows) else '.'      # noqa: E731
    out = {}
    for j in range(len(rows)):
        for i in range(w):
            c = at(i, j)
            if c == '.':
                continue
            s = COAT[ramp][c]
            if c in 'ml':
                if at(i, j - 1) == '.':
                    s = RISE
                elif at(i - 1, j) == '.':
                    s = min(s + 1.8, RISE)
            out[(int(x0 + i), int(foot - up - len(rows) + 1 + j))] = s
    return out


def stand(T, art, body, ramp, foot, image=True):
    """Lay an animal and, on wet sand, its image: mirrored about the row its feet stand on, so that the two meet at the feet and part when it hops."""
    _, light = ripples(art)
    dryland, ground = dry(art), mirror(art)
    for (x, y), s in body.items():
        r = 2 * foot + 1 - y
        if not (image and 0 <= x < N and foot < r < N):
            continue
        q = x + (int(_hash(r, 3, 71) * 3) - 1 if r > foot + 4 else 0)      # a ripple moves a whole row of the image a pixel aside
        if 0 <= q < N and not dryland[r, q] and (r <= foot + 2 or not light[r, q]) and T.name[r, q] == T.index('au_wetsand'):
            if r - foot > 6 and _hash(r, 5, 72) < 0.07 * (r - foot - 6):
                continue                                                   # farther from the feet more rows are lost in the ripples
            lift = 0.45 * (min(ground[r, q], 6) - 3.0)                    # the image takes the colour of the wet sand, so it is never read as more animal
            T.dot(q, r, 'au_wetsand', (np.interp(s, [0, 3.7, 4.7, 6.2, RISE], [0.4, 0.7, 1.5, 2.6, 4.3]) if ramp == 'au_roo' else 0.9 + 0.72 * min(s, 6.4)) + lift)
    for (x, y), s in body.items():
        T.dot(x, y, ramp, s)


def pale_image(T, art, body, foot, reach):
    """The image of a dark animal: paler and bluer than its coat, broken by a ripple two rows under the feet, fading into the wet sand over `reach` rows, so that it is never read as legs."""
    _, light = ripples(art)
    dryland, ground = dry(art), mirror(art)
    for (x, y), s in body.items():
        r = 2 * foot + 1 - y
        k = r - foot
        if not (0 <= x < N and 0 < k <= reach and r < N) or k == 3:
            continue
        q = x + (int(_hash(r, 3, 71) * 3) - 1 if k > 3 else 0)
        if 0 <= q < N and not dryland[r, q] and not light[r, q] and T.name[r, q] == T.index('au_wetsand') and _hash(r, 5, 72) > 0.5 * (k / reach) ** 2:
            T.dot(q, r, 'au_wetsand', ground[r, q] - (1.3 - 0.25 * (min(s, 5.0) - 3.7)) * (1 - 0.6 * k / reach))


# pose by pose: the big kangaroo's drawing; it bends only when the young wallaby is clear of it, at the left
BIG = {p: 'look' for p in range(BEATS)}
BIG.update({p: 'back' for p in range(8, 13)})
BIG.update({21: 'rise', 22: 'half', 29: 'half', 30: 'rise'})
BIG.update({p: 'feed' for p in range(23, 29)})
SEAT = {'feed': 0, 'half': 0, 'rise': 6, 'look': 10, 'back': 10}            # columns that keep the hind foot in one place
EAR = (3, 4, 17, 18, 25, 26)                                                # poses in which one ear turns away
CHEW = (2, 5, 10, 12, 15, 19)                                               # poses in which its jaw is down

# the young wallaby, pose by pose: the column of its haunch, rows off the sand, the drawing, facing right
HOME, REST = 17, 53
ROUND = {p: (HOME, 0, 'feed', 0) for p in range(BEATS)}
ROUND.update({0: (HOME, 0, 'look', 0), 1: (HOME, 0, 'look', 0), 2: (HOME, 0, 'look', 0), 3: (HOME, 0, 'turn', 1), 4: (20, 0, 'off', 1), 5: (26, 5, 'air', 1), 6: (32, 2, 'down', 1),
              7: (36, 0, 'off', 1), 8: (42, 5, 'air', 1), 9: (48, 2, 'down', 1), 10: (51, 0, 'look', 1), 11: (51, 0, 'look', 1), 12: (REST, 0, 'turn', 0)})
for _i, _x in enumerate((49, 45, 41, 37, 32, 28, 24, 20)):
    ROUND[13 + _i] = (_x, 0, 'feed' if _i % 2 else 'step', 0)
NIBBLE = (24, 26, 28)                                                       # its nose works at the pod
MID = {'feed': 14, 'step': 13, 'look': 7, 'turn': 5, 'off': 9, 'air': 10, 'down': 9}


def large(p):
    """The big kangaroo's drawing with its small habits: the jaw that slides as it chews, an ear that turns."""
    rows = list(ROO[BIG[p]])
    if p in CHEW:
        rows[9] = rows[9].replace('.bb.', '..bb')
    if p in EAR:
        k = next(i for i, r in enumerate(rows) if 'm..m' in r)
        rows[k], rows[k + 1] = rows[k].replace('m..m', 'm...', 1), rows[k + 1].replace('mE.mE', 'mE..E', 1)
    return rows


def young(p, foot):
    x, up, kind, right = ROUND[p]
    rows = list(YOUNG[kind])
    if p in NIBBLE:
        rows[7] = '.nmb' + rows[7][4:]
    w = max(map(len, rows))
    return beast(rows, 'au_wallaby', x - (w - 1 - MID[kind] if right else MID[kind]), foot, bool(right), up)


POD = [(0, 0, 3.4), (1, 0, 4.6), (2, -1, 5.4)]                              # a mangrove pod: three pixels on a slant
TIDE = {True: [(24, 57, 0), (42, 61, 1), (55, 57, 2), (60, 62, 0), (12, 60, 2)], False: [(24, 60, 0), (42, 62, 1), (57, 59, 2), (62, 62, 0)]}


def litter(T, art, p):
    """What the tide left: pods, a leaf, a curl of weed, unevenly strewn; the young wallaby's pod is eaten by pose 28 and the wash brings another at pose 3."""
    for x, y, kind in TIDE[art]:
        for dx, dy, st in (POD, [(0, 0, 2.6), (1, 0, 4.4)], [(0, 0, 1.6), (1, 0, 2.4), (2, 0, 1.6), (3, -1, 3.0)])[kind]:
            T.dot(x + dx, y + dy, 'au_pod', st)
    if 3 <= p < 28:
        for dx, dy, st in POD[1:] if p in (26, 27) else POD:
            T.dot(1 + dx, PLAN[art]['young'] + dy, 'au_pod', st)


# ---- for the designs that follow: tried only in still scenes, called by nothing in this picture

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


def rock_wall(T, on, name, step, seed_=1, tilt=0.5, shelf=None):
    """A rock face over the mask `on`: a few large leaning masses in three or four tones, a dark joint between some, a lit edge at the left of each; shelf: a ramp to lie on its few ledges."""
    u = XX + tilt * YY + 5.0 * (vn(XX, YY, 13.0, seed_) - 0.5)
    k = np.floor(u / 7.0)
    part = u / 7.0 - k
    tone = 2.6 * (_hash(k, np.floor((YY + 6 * _hash(k, 0 * k, seed_)) / 11.0), seed_) - 0.5)
    T.put(on, name, whole(step + tone + 1.2 * (vn(XX / 2.2, YY / 4.0, 1.0, seed_ + 3) - 0.5) + 0.9 * (part < 0.20) - 1.9 * (part > 0.87), 2))
    if shelf:
        lies = on & ((YY + 9 * _hash(k, 0 * k, seed_ + 5)) % 13.0 < 1.4) & (part > 0.05) & (part < 0.1 + 0.75 * _hash(k, 0 * k + 1, seed_))
        T.put(lies, shelf, 5.0)


def gum(T, x, foot, tall, seed_=1, turn=-1, lean=0.12, leaf='au_gum', bark='au_gumbark'):
    """A gum tree `tall` rows high: a bent pale trunk that forks low, and open clumps of grey olive leaves that hang below their branches, with sky between them. turn: the side the sun is on, -1 left, 1 right."""
    top = foot - tall
    limbs = [([(x, foot), (x + lean * tall * 0.4, foot - 0.35 * tall), (x + lean * tall, foot - 0.62 * tall)], 0.045 * tall + 0.5, 0.03 * tall + 0.4)]
    fork = limbs[0][0][-1]
    tips = []
    for k, (dx, dy) in enumerate(((-0.30, 0.86), (0.05, 0.97), (0.34, 0.80), (-0.16, 0.66), (0.24, 0.62))):
        tip = (x + lean * tall + dx * tall * (0.85 + 0.3 * float(_hash(k, 1, seed_))), foot - dy * tall)
        tips.append(tip)
        limbs.append(([fork, ((fork[0] + tip[0]) / 2 + 0.04 * tall * (-1) ** k, (fork[1] + tip[1]) / 2 + 0.03 * tall), tip], 0.028 * tall + 0.3, 0.3))
    for pts, r0, r1 in limbs:
        _, off, near = tube(pts, r0, r1)
        T.put(near < 1, bark, whole(5.4 + 2.2 * turn * off, 2))
    for k, (cx, cy) in enumerate(tips):
        wide, high = tall * (0.17 + 0.07 * float(_hash(k, 2, seed_))), tall * 0.10
        u, v = (XX - cx) / wide, (YY - cy - 0.02 * tall) / high
        rag = 1.1 * (vn(XX / 1.9, YY / 2.6, 1.0, seed_ + k) - 0.5)
        on = (np.hypot(u, np.where(v > 0, v * 0.62, v)) + rag < 0.92) & (YY >= top - 2)
        T.put(on, leaf, whole(3.8 + 1.5 * turn * u - 1.5 * v + 2.2 * (vn(XX / 1.7, YY / 1.5, 1.0, seed_ + 9) - 0.5), 2))


SPLASH = {3: [(-6, 1), (7, 0)], 4: [(-5, 3), (-2, 1), (5, 2)], 5: [(-3, 0), (3, 1)]}      # drops off its wet feet

_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        land(T, art)
        sands(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    P = PLAN[art]
    T = still(art).copy()
    sea(T, art, p, wash_level(p))
    litter(T, art, p)
    x, foot = P['mate']
    far = beast(FAR['back' if 11 <= p < 18 else 'flick' if p in (2, 20, 24) else 'look'], 'au_roo', x, foot)
    pale_image(T, art, far, foot, 9)
    stand(T, art, far, 'au_roo', foot, False)
    x, foot = P['wall']
    stand(T, art, beast(FAR['wback' if 12 <= p < 20 else 'wflick' if p in (1, 6, 24) else 'wlook'], 'au_wallaby', x, foot), 'au_wallaby', foot, False)
    x, foot = P['roo']
    big = beast(large(p), 'au_roo', x + SEAT[BIG[p]], foot)
    pale_image(T, art, big, foot, 14)
    stand(T, art, big, 'au_roo', foot, False)
    stand(T, art, young(p, P['young']), 'au_wallaby', P['young'])
    for dx, dy in SPLASH.get(p, ()):
        T.dot(HOME + dx, P['young'] - dy, 'au_foam', 7.4)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tide')


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('au_sunrise', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
