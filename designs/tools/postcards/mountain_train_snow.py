"""mountain-train-snow: a stout little steam engine pushes one yellow car of skiers up a steep wooden trestle on a snowy mountainside until it runs out of puff, and somebody helps; New Hampshire, on a 64x64 LED panel.

The picture. Bright noon high on a white mountain, under a deep blue sky. A trestle crosses the whole panel at one slope. At its lower end stands a tiny red engine of our own design: frame and wheels lie along the track, but the boiler is set level, with a black wedge of firebox under it, and cab, dome and chimney are upright.
Its smokebox touches the rear platform of one yellow car, which is slanted like the track while the people in it stay level. Two skiers look out of the windows, a third stands on the open platform, and two pairs of skis lie in a rack on the roof. Dark smoke goes away to the left and up, white steam goes down past the beams. Under the posts stand low spruces with snow
on them, in the trestle's shade; far blue ranges show between the posts.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). They climb and wave. The puffs come further apart, the train slows down and stops. The two in the windows look at each other, the one on the platform looks back at the engine, turns round, puts both mittens on the wall of the very car they stand on, and pushes. Behind their back a white feather of steam grows on the dome.
The engine gives one great puff and moves. The skier looks at both mittens, sure of having done it, and bows; the others clap; the driver leans out and scratches their head.

What sets it going again is the steam: while the engine stands its pressure rises until the valve on the dome lifts, and the feather is gone as soon as the engine has the steam to use. The push does nothing, since whoever stands on a thing cannot push it along.

How the loop closes. The train never leaves its place on the panel; the mountain slides down past it by 36 columns and 12 rows a loop, and everything on it (three bents of the trestle, three spruces, the swells and drifts of the snow) repeats every 36 columns, so the last step lands on the first frame. Honestly said: the same three spruces and three bents pass once each loop, and two of the
spruces can be seen twice at the same time, and the same climb runs out of steam every ten seconds. The wheels turn exactly twice. Each puff is counted round the loop, so smoke that leaves in the last poses is still there in the first. The far ranges stand still. Everybody ends in the pose they began in.

The face. The same train twelve rows lower, a shorter trestle and less snow under it. The clock and date stand on plain, still sky with the light text pair; the smoke bends level under row 28 and rises only in the columns left of the clock. The car's roof and the skis reach higher than row 28 at the right, but they never move and pass two rows under the date's lower right corner.

Facts, from written sources (the ASME landmark booklet on the state's old cog railway, Wikipedia, American-Rails.com, a museum newsletter, a railway history site). There one engine pushes one car, from below. The steepest grade is about 37 in 100 and the average over 25. Later engines have a horizontal boiler that is slanted on the frame so as to lie near level on the grade. A steam
train climbs at 2.8 miles an hour, 1.25 m a second. The steepest trestle is about 90 m long and 7.6 m high. From 2003 to 2006 winter trains carried skiers part of the way up.

Sizes. The track climbs 33 in 100, one row every three columns. The skier on the platform is 19 rows with the hat's bobble, about 10 px to the metre. Engine and platform car are 21 and 41 columns: at 6 and 11 m that is 3.5 px to the metre.

Where it departs from them. The people are drawn about three times too large for the train, so that they can act, and the car has two windows where a real one has many. At the train's scale the trestle is 3 to 4 m high. The train moves one or two columns a pose, at most 1.9 m a second at the train's scale. Real skiers would not stand on the platform while it runs, though a rail closes it here. The rack rail between the
rails is not shown, the engine's own cogwheel neither. Engine, car and colours belong to no real railway, and nothing on them is lettered.

New here: the ramps nh_trestle and nh_farpeaks; `rail`, `under`, `slab` (a piece that follows a slope), `trestle`, `TREES` and `spruces`, `wheel`, `engine`, `car`, `lid`, `HEAD`, `PUSHER`, `DRIVER`, `rider` (a level head behind a slanting sill), `hands` (clapping mittens over the sill), `plume`, `smoke`, `steam`, `valve`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mountain-train-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Mountain Train", "category": "creative",
        "description": "A stout little steam engine pushes one yellow car of skiers up a steep trestle on a snowy mountainside, until it runs out of puff and somebody has to help. "
                       "#newhampshire #steamtrain #pixelart"}
# the series' text pairs: light for hard blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'nh_trestle': pk.make_ramp(['#1A1630', '#38304A', '#5E4E5C', '#8A7468', '#B8A48E', '#E8DCC8']),
    'nh_farpeaks': pk.make_ramp(['#1C4484', '#3A68A8', '#5E8CC2', '#88AED4', '#B8D0E4', '#E8F0F4']),
    # ==== from the series' opener, unchanged
    'nh_rime': pk.make_ramp(['#343C70', '#6470A6', '#9CA8D0', '#CACFE4', '#EAE9EE', '#FFFBF0']),
    'nh_rimesun': pk.make_ramp(['#4A5290', '#7C84B8', '#BCB2CA', '#F2DCCA', '#FFEBCC', '#FFF9E8']),
    'nh_scud': pk.make_ramp(['#343C56', '#525C76', '#767F94', '#9BA0AE', '#C2C1C6', '#E8E2DC']),
    'nh_hardblue': pk.make_ramp(['#0A2052', '#123C80', '#205CAC', '#4A8ACE', '#8EBAE2', '#D2E6F2']),
    'nh_granite': pk.make_ramp(['#1C2034', '#393D50', '#5E606C', '#888788', '#B8B0A6', '#E6DCCA']),
    'nh_wintersea': pk.make_ramp(['#15272F', '#2A444A', '#456868', '#76978C', '#B0C8B6', '#EEF0E0']),
    'nh_neoprene': pk.make_ramp(['#060812', '#101626', '#1E283A', '#384858', '#687884', '#B0BABC']),
    'nh_millbrick': pk.make_ramp(['#26122A', '#4C2434', '#783A3C', '#A25C4C', '#CC9074', '#F0CCAC']),
    'nh_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'nh_blackriver': pk.make_ramp(['#04080F', '#0A151F', '#152634', '#2C4658', '#64808E', '#C2D4DA']),
    'nh_marshstraw': pk.make_ramp(['#382C34', '#685442', '#9C8252', '#C8AC70', '#E6D09C', '#FAF0D0']),
    'nh_owl': pk.make_ramp(['#2C2836', '#5C5864', '#9698AA', '#CACDD8', '#ECEAE6', '#FFFCF2']),
    'nh_moose': pk.make_ramp(['#120E16', '#2A1E22', '#48342C', '#705440', '#A28668', '#D8C2A2']),
    'nh_headlight': pk.make_ramp(['#382E42', '#78594C', '#BC8C54', '#EEC67C', '#FEE6B4', '#FFFAEA']),
    'nh_alpen': pk.make_ramp(['#2A386C', '#4C5A94', '#8874AA', '#D28CA2', '#F6B29C', '#FFDEC2']),
    'nh_cloudsea': pk.make_ramp(['#384878', '#6072A2', '#96A2C6', '#C8C4D6', '#F0DAD2', '#FFF2DE']),
    'nh_stovelight': pk.make_ramp(['#2A0E18', '#661E1A', '#B2421E', '#EC7C2C', '#FCBE5E', '#FFF0BC']),
    'nh_floorboard': pk.make_ramp(['#20142A', '#44282C', '#6C4234', '#966446', '#C2926C', '#EACCA6']),
    'nh_parka': pk.make_ramp(['#3A0C2A', '#7A142C', '#C0242C', '#E8443A', '#FA8464', '#FFD0B0']),
    # ==== from Illinois (il_*), unchanged but for the name
    'nh_sunrise': pk.make_ramp(['#1E3458', '#33557F', '#5F7199', '#BC8CA2', '#F0B4A4', '#FFE6B4']),
    'nh_seasmoke': pk.make_ramp(['#33496E', '#566C90', '#8088A8', '#B79CAE', '#E8B8B2', '#FFE4CC']),
    'nh_shoreice': pk.make_ramp(['#3A5478', '#6480A4', '#93AECA', '#BFD2DE', '#EAE4E0', '#FFF2DC']),
    'nh_sunice': pk.make_ramp(['#6A6488', '#9C84A0', '#D0A8A8', '#F0C8A8', '#FCE0B4', '#FFF4D8']),
    'nh_gull': pk.make_ramp(['#3A4A6C', '#6C7C9C', '#9FB0C8', '#D0D6DE', '#F0E8E2', '#FFF8EC']),
    'nh_gullback': pk.make_ramp(['#161A2C', '#48587A', '#6E7E9A', '#94A0B2', '#BCC2C8', '#E2DED8']),
    'nh_gullleg': pk.make_ramp(['#5A3048', '#8C4C60', '#BC7480', '#DC9A9A', '#F0BEB4', '#FCE0D4']),
    'nh_slate': pk.make_ramp(['#2E3A54', '#4C5C76', '#74849A', '#A0AAB4', '#CCCEC8', '#F4EEDC']),
    'nh_dusk': pk.make_ramp(['#1C2448', '#303C66', '#535684', '#8C6E92', '#D0909A', '#FCCAA8']),
    'nh_night': pk.make_ramp(['#0A1028', '#142044', '#243862', '#41587E', '#7C8EA6', '#CCD2D6']),
    'nh_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'nh_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'nh_late': pk.make_ramp(['#3C6696', '#6A92B4', '#A6B4B4', '#DEC492', '#F8D08A', '#FFF0C8']),
    'nh_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    'nh_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'nh_blackwater': pk.make_ramp(['#060C1C', '#0E1A30', '#1C3048', '#3E566C', '#8094A0', '#D4DAD6']),
    'nh_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'nh_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'nh_citywater': pk.make_ramp(['#0A1430', '#182848', '#3A3C58', '#8C6450', '#DCA25C', '#FFE6A8']),
    'nh_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'nh_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'nh_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'nh_lampsnow': pk.make_ramp(['#2C2C58', '#5A4A70', '#9A6E6C', '#DA9C66', '#F8CE8A', '#FFF2CC']),
    'nh_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'nh_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'nh_ledge': pk.make_ramp(['#20243C', '#3E4258', '#646674', '#8E8C8C', '#BCB6A6', '#ECE4CC']),
    'nh_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'nh_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'nh_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'nh_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'nh_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'nh_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'nh_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'nh_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'nh_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'nh_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'nh_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nh_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'nh_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'nh_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'nh_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'nh_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'nh_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'nh_whitelight': pk.make_ramp(['#2A3258', '#5A6286', '#9894A4', '#D6CAB8', '#FAEED2', '#FFFDF2']),
    'nh_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'nh_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'nh_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nh_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'nh_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'nh_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'nh_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'nh_eagle': pk.make_ramp(['#14101E', '#2C222C', '#4C3C3C', '#94887E', '#DCD8CC', '#FEFAEC']),
    'nh_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'nh_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nh_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'nh_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nh_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'nh_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'nh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nh_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'nh_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nh_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'nh_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'nh_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
})
FINE = ('nh_farpeaks', 'nh_spruce', 'nh_rime', 'nh_rimesun', 'nh_scud', 'nh_hardblue', 'nh_wintersea', 'nh_blackriver', 'nh_alpen', 'nh_cloudsea', 'nh_sunrise', 'nh_seasmoke', 'nh_shoreice', 'nh_sunice', 'nh_slate', 'nh_dusk',
        'nh_night', 'nh_bluehour', 'nh_morning', 'nh_late', 'nh_overcast', 'nh_river', 'nh_blackwater', 'nh_ice', 'nh_foam', 'nh_citywater', 'nh_snow', 'nh_snowshade', 'nh_nightsnow', 'nh_lampsnow')
        # quarter steps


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


# ---- the people, drawn by hand
# Letters: s skin, S skin in shade, t the nose, q a paler corner of the mouth, m mouth, e eye, d a shut lid; h hair; c C hat, v its band, o its bobble; G goggles, g their lit edge; J j jacket in light and shade, w cuff, M mitten; P p trousers, b ski boots

# heads, 7 columns and 8 rows: from the front, looking left, looking left and laughing, looking down
HEAD = {
    'front': '''
.cCCCC.
cCCCCCC
vGgGGGv
hsssssh
hsetesh
.sssss.
.sqmqs.
..sss..''',
    'side': '''
.cCCCC.
cCCCCCC
GGgvvvv
.sssshh
.sesshh
tsssSh.
.mssS..
.sssS..''',
    'laugh': '''
.cCCCC.
cCCCCCC
GGgvvvv
.sssshh
.sdsshh
tsssSh.
.mqsS..
.sssS..''',
    'flat': '''
.cCCCC.
cCCCCCC
vGgGGGv
hsssssh
hsetesh
.sssss.
.ssmss.
..sss..''',
    'down': '''
.cCCCC.
cCCCCCC
vGgGGGv
hsssssh
hdstdsh
.sssss.
.ssmss.
..sss..''',
}

# the pusher on the car's open platform, column 0 on column 22 of the panel. The floor climbs a row every three columns and so do the feet. Each: (the head's kind, turned to the right, its column, its first row counted from the body's), the body
PUSHER = {
    'wave': (('front', False, 3, -8), '''
.MM.........
.MM.........
.ww.........
.JJ.........
.JJJJJJJJ...
..JJJJJJJJj.
...JJJJJjJj.
...JJJJJjJj.
...JJJJJjww.
...JJJJJjMM.
...PPPPPp...
...PP.PPp...
...PP.bbb...
..bbb.......'''),
    'wave2': (('front', False, 3, -8), '''
MM..........
MM..........
ww..........
JJ..........
.JJJJJJJJ...
..JJJJJJJJj.
...JJJJJjJj.
...JJJJJjJj.
...JJJJJjww.
...JJJJJjMM.
...PPPPPp...
...PP.PPp...
...PP.bbb...
..bbb.......'''),
    'rest': (('flat', False, 3, -8), '''
...JJJJJJJ..
..JJJJJJJJj.
..JjJJJJjJj.
..JjJJJJjJj.
..wwJJJJjww.
..MMJJJJjMM.
...PPPPPp...
...PP.PPp...
...PP.bbb...
..bbb.......'''),
    'look': (('side', False, 3, -8), '''
...JJJJJJJ..
..JJJJJJJJj.
..JjJJJJjJj.
..JjJJJJjJj.
..wwJJJJjww.
..MMJJJJjMM.
...PPPPPp...
...PP.PPp...
...PP.bbb...
..bbb.......'''),
    'turn': (('side', True, 3, -8), '''
...JJJJJJ...
..JJJJJJJJ..
..JJJjJJJJJ.
..JJJJjjJJww
..JJJJJJ.MM.
...JJJJj....
...PPPPp....
...PP.PPp...
...PP.bbb...
..bbb.......'''),
    'push': (('side', True, 4, -7), '''
...JJJJJJ...
..JJJJJJJwMM
.JJJJjJJJwMM
.JJJJJjj....
.JJJJJ......
.JJJJj......
.PPPPPp.....
.PPp.PPp....
.PP...bbb...
.bbb........'''),
    'push2': (('side', True, 4, -6), '''
............
..JJJJJJJwMM
.JJJJjJJJwMM
JJJJJJjj....
JJJJJJ......
JJJJj.......
.PPPPPPp....
.PPp..PPp...
.PP...bbb...
.bbb........'''),
    'mitts': (('down', False, 3, -8), '''
...JJJJJJJ..
..JJJJJJJJj.
..JJJJJJjJj.
..jJwwwwJjj.
...jMMMMj...
...JMMMMj...
...PPPPPp...
...PP.PPp...
...PP.bbb...
..bbb.......'''),
    'bow': (('laugh', True, 4, -5), '''
..JJJJJ.....
.JJJJJJJ....
.JJJJJJJJ...
.jJJwMMJ....
.jJJwMM.....
ww.JJJj.....
MM.PPPPp....
...PP.PPp...
...PP.bbb...
..bbb.......'''),
}

# the driver at the cab's window, looking up the line. Letters: K cap, k its peak, W moustache, R collar, U u overalls, H glove
DRIVER = {
    'drive': '''
.KKKK..
KKKKKkk
.hssss.
.hsses.
.sssstt
..sSWW.
..Sss..
.URRUU.
UUUUUU.''',
    'out': '''
..KKKK..
.KKKKKkk
..hssss.
..hsses.
..sssstt
...sSWW.
...Sss..
.UURRUU.
UUUUUUUu
.UUUUUUu''',
    'scratch': '''
.HHKKK..
.HHKKKkk
.uhssss.
Uuhsses.
Uusssstt.
Uu.sSWW.
UUUSss..
.UURRUU.
..UUUUUu
..UUUUUu''',
    'scratch2': '''
..HHKK..
.KHHKKkk
.uuhsss.
Uuhsses.
Uusssstt.
Uu.sSWW.
UUUSss..
.UURRUU.
..UUUUUu
..UUUUUu''',
}


# ---- the plan of each version

# rail: the row of the rail at the panel's left edge (it climbs one row every three columns); sky: (row, step) on nh_hardblue; peaks: the row about which the far ranges stand
PLAN = {
    True: dict(rail=50, sky=[(0, 1.9), (18, 3.3), (32, 4.6), (46, 6.0)], peaks=28, deep=12.6, shade=7.5),
    False: dict(rail=62, sky=[(0, 2.0), (16, 2.9), (27, 3.7), (40, 4.8), (54, 6.0)], peaks=39, deep=10.0, shade=3.5),
}

# ---- the climb, pose by pose: columns the mountain slides down past the train. TURN in all, one repeat of everything that stands on it
TURN, BAY = 36, 12
CLIMB = [2, 2, 1, 2, 2, 1, 1, 1, 1] + [0] * 9 + [1, 1, 1] + [2, 2, 2, 2, 1, 2, 2, 2, 2, 1, 2]
GONE = np.concatenate([[0], np.cumsum(CLIMB)])
assert len(CLIMB) == BEATS and GONE[-1] == TURN, (len(CLIMB), GONE[-1])


def rail(art, x):
    """The rail's row at a column: 33 in 100."""
    return PLAN[art]['rail'] - np.floor(np.asarray(x) / 3.0).astype(int)


def under(art, u):
    """How many rows below the rail the snow lies at place u along the line: low swells that repeat every TURN columns, so that no two posts are alike."""
    t = 2 * np.pi * np.asarray(u, float) / TURN
    return PLAN[art]['deep'] + 2.1 * np.sin(t + 0.6) + 1.3 * np.sin(2 * t + 2.2)


# ---- what is far away and stands still

def sky(T, art):
    T.put(YY >= 0, 'nh_hardblue', whole(sky_steps(PLAN[art]['sky'], YY), 4))


def ranges(T, art):
    """Two far ranges, blue with distance, a little snow on their sunny sides: a low broken line seen between the posts, so that dome, valve and chimney stand against plain sky."""
    b = PLAN[art]['peaks']
    for pts, tone, seed in (([(0, 15), (6, 11), (12, 13), (20, 14), (27, 9), (33, 5), (41, 1), (48, 4), (56, -4), (63, 0)], 5.0, 3), ([(0, 18), (9, 14), (16, 16), (25, 8), (31, 9), (40, 6), (50, 9), (63, 5)], 4.2, 7)):
        top = b + np.interp(XX, [q[0] for q in pts], [q[1] for q in pts]) + 1.2 * (vn(XX / 2.4, 0 * XX, 1.0, seed) - 0.5)
        d = YY - top
        lit = vn((XX + 1.3 * d) / 4.2, YY / 9.0, 1.0, seed + 1) > 0.47 + 0.030 * d
        T.put(d >= 0, 'nh_farpeaks', whole(np.maximum(tone - 0.10 * d, 2.8) + np.clip(1.4 - 0.10 * d, 0.4, 1.4) * lit, 2))


# ---- the slope: snow, spruces, and the trestle that stands on it

def snow(T, art, s):
    g = rail(art, XX) + np.round(under(art, XX + s))
    d = YY - g
    u = XX + s
    edge = PLAN[art]['shade'] + 3.0 * pvn(u / 9.0, 0 * XX, TURN // 9, 24)                             # the trestle's own shade, a band along the slope
    e = d - 11 + 1.6 * np.sin(2 * np.pi * u / TURN)                                          # long drifts below it: a sunny crest, a blue hollow under it
    k = np.mod(e, 7.0) / 7.0
    h = np.where(k < 0.2, 7.6, 4.6 + 2.8 * k) - 0.5 * pvn(u / 6.0, d / 3.0, TURN // 6, 21)
    h = np.where(d < edge + 2, 3.9, h)
    h = np.where(d < edge, 2.1 + 0.4 * (pvn((u + 0.4 * d) / 9.0, d / 3.0, TURN // 9, 25) > 0.55), h)
    T.put(d >= 0, 'nh_snow', np.clip(whole(h, 2), 1.5, 8))
    T.put(d == 0, 'nh_snow', 3.6)


TREES = {
    'tall': '''
......L......
......G......
.....LGg.....
....LWGGg....
....GGGgg....
...LWWGGWw...
..WWGGGGgww..
....GGGGggg..
...LWWGGWWw..
.LWWGGGGGgww.
.GGGGGGGGggg.
...LWWWGGWw..
.LWWWGGGGWWww
WWGGGGGGGGgww
.GGGGGGgggg..
......b......''',
    'bent': '''
..LL.......
...Gg......
...WGG.....
..LWWGg....
..GGGGgg...
.LWWGGWWw..
WWGGGGGgww.
..GGGGGggg.
.LWWWGGWWw.
WWWGGGGGgww
.GGGGGGggg.
.....b.....''',
    'small': '''
....L....
...LGg...
..LWGGg..
..GGGgw..
.LWWGGWw.
WWGGGGgww
..GGGggg.
.LWWGGWw.
WWGGGGgww
.GGGGggg.
....b....''',
}
STAND = ((8, 'small', 5), (21, 'tall', 9), (32, 'bent', 7))
GREEN = dict(L=('nh_snow', 4.0), W=('nh_snow', 2.5), w=('nh_snow', 1.5), G=('nh_spruce', 6.75), g=('nh_spruce', 6.25), b=('nh_bark', 5.0))


def spruces(T, art, s):
    for u, what, deep in STAND:
        rows = TREES[what].strip('\n').split('\n')
        for x in range(u - s - TURN, N + 16, TURN):
            T.sprite(rows, x - len(rows[0]) // 2, int(rail(art, x) + round(float(under(art, u))) + deep), GREEN)


def trestle(T, art, s):
    """Bents of two posts each, twelve columns apart, upright, as tall as the ground leaves them; one short strut a bent, all slanting the same way; two beams and the rail."""
    x = np.arange(N)
    for u in range(3, TURN, BAY):
        for a in range(u - s - TURN, N + 4, TURN):
            foot = int(round(float(under(art, u)))) + 1
            for k, (dx, tone) in enumerate(((3, 4.0), (0, 4.8))):
                for w in (0, 1):
                    q = a + dx + w
                    if 0 <= q < N and (k or w == 0):
                        T.put((XX == q) & (YY > rail(art, q)) & (YY <= rail(art, a) + foot - k * 0), 'nh_trestle', tone + (0.9 if w == 0 and k else 0))
            for i in range(4):
                T.dot(a - 1 - i, int(rail(art, a)) + 6 - i, 'nh_trestle', 4.4)
    r = rail(art, x)
    for i in x:
        T.dot(i, r[i], 'nh_steel', 6.4)
        T.dot(i, r[i] + 1, 'nh_trestle', 5.0)
        T.dot(i, r[i] + 2, 'nh_trestle', 3.4)
        if (i + s) % BAY in (3, 9):
            T.dot(i, r[i] + 1, 'nh_trestle', 6.4)


# ---- the train: its frames lie along the track, what must be level is level

def slab(T, art, x0, x1, h0, h1, name, step):
    """A piece that follows the track: from column x0 to x1, h0 to h1 rows above the rail."""
    r = rail(art, XX)
    T.put((XX >= x0) & (XX <= x1) & (YY <= r - h0) & (YY >= r - h1), name, step)


def wheel(T, art, x, turn, big):
    """A small disc, a paler counterweight going round on it (big: its radius in pixels)."""
    c = int(rail(art, x)) - big
    r = np.hypot(XX - x, YY - c)
    T.put(r < big + 0.5, 'nh_steel', 2.6)
    if big > 1:
        T.put(r < big - 0.4, 'nh_steel', 4.2)
        a = 2 * np.pi * turn
        T.dot(x + round((big - 0.6) * np.cos(a)), c + round((big - 0.6) * np.sin(a)), 'nh_steel', 5.8)
    else:
        T.dot(x, c, 'nh_steel', 4.4)


def engine(T, art, p, who):
    s = GONE[p]
    b = PLAN[art]['rail']                      # rows below are counted from the rail's row at the panel's left edge
    turn = 2 * s / TURN
    slab(T, art, 1, 21, 3, 4, 'nh_shutter_black', 3.4)
    slab(T, art, 1, 21, 4, 4, 'nh_paint_red', 3.0)
    # the wedge between the slanting frame and the level boiler: the firebox
    r = rail(art, XX)
    T.put((XX >= 8) & (XX <= 20) & (YY > b - 12) & (YY < r - 4), 'nh_shutter_black', 2.6)
    # boiler, level
    y0 = b - 18
    for j, v in enumerate((7.4, 6.6, 5.8, 5.2, 4.6, 3.8, 3.0)):
        T.put(box(9, y0 + j, 17, y0 + j), 'nh_paint_red', v)
    for x in (12, 15):
        for j, v in enumerate((8.4, 7.0, 6.2, 5.4, 4.6, 3.6, 2.8)):
            T.dot(x, y0 + j, 'nh_paint_yellow', v)
    for j, v in enumerate((3.8, 5.0, 4.4, 3.4, 2.6, 2.0, 1.6)):
        T.put(box(18, y0 + j, 21, y0 + j), 'nh_shutter_black', v)
    # dome and chimney, upright
    T.put(box(12, y0 - 2, 14, y0 - 1), 'nh_paint_yellow', 5.4)
    T.dot(12, y0 - 2, 'nh_paint_yellow', 8.4)
    T.dot(14, y0 - 1, 'nh_paint_yellow', 3.8)
    T.put(box(18, y0 - 6, 20, y0 - 1), 'nh_shutter_black', 3.0)
    T.put(box(18, y0 - 6, 18, y0 - 1), 'nh_shutter_black', 5.0)
    T.put(box(17, y0 - 7, 21, y0 - 7), 'nh_shutter_black', 3.6)
    T.put(box(17, y0 - 7, 18, y0 - 7), 'nh_shutter_black', 5.6)
    # cab, upright
    T.put(box(1, b - 23, 9, b - 6) & (YY < r - 4), 'nh_paint_red', 5.0)
    T.put(box(1, b - 23, 1, b - 6) & (YY < r - 4), 'nh_paint_red', 6.4)
    T.put(box(2, b - 9, 8, b - 9), 'nh_paint_yellow', 6.0)
    T.put(box(2, b - 22, 8, b - 13), 'nh_snowshade', 4.5)
    if who == 'drive':
        driver(T, art, who)
    T.put(box(1, b - 12, 9, b - 12), 'nh_paint_red', 6.6)
    if who != 'drive':
        driver(T, art, who)
    T.put(box(0, b - 25, 10, b - 24), 'nh_shutter_black', 3.2)
    T.put(box(0, b - 25, 10, b - 25), 'nh_snow', 5.4)
    for x in (5, 16):
        wheel(T, art, x, turn, 2)


def driver(T, art, pose):
    b = PLAN[art]['rail']
    rows = grid(DRIVER[pose])
    T.sprite(rows, 2, b - 22 + len(rows) + (0 if pose == 'drive' else 1), {**SAME, **INK['driver']})


CAR = 33                                      # the car's rear wall; its open platform lies before it
PANES = ((36, 46), (50, 60))


def car(T, art):
    slab(T, art, 22, 62, 3, 4, 'nh_shutter_black', 3.4)
    slab(T, art, 23, 32, 4, 4, 'nh_timber', 6.4)
    slab(T, art, 23, 23, 5, 11, 'nh_shutter_black', 3.6)
    slab(T, art, 23, 25, 11, 11, 'nh_shutter_black', 4.4)
    slab(T, art, CAR, 62, 4, 18, 'nh_paint_yellow', 5.6)
    slab(T, art, CAR, 62, 4, 4, 'nh_paint_green', 3.6)
    slab(T, art, CAR, 62, 5, 5, 'nh_paint_yellow', 4.4)
    slab(T, art, CAR, CAR, 5, 18, 'nh_paint_yellow', 6.6)
    for a, c in PANES:
        slab(T, art, a, c, 8, 18, 'nh_snowshade', 5.0)
        slab(T, art, a, c, 18, 18, 'nh_snowshade', 3.6)


def lid(T, art):
    for a, c in PANES:
        slab(T, art, a - 1, c + 1, 7, 7, 'nh_paint_yellow', 7.4)
    slab(T, art, CAR - 1, 63, 19, 20, 'nh_paint_green', 3.4)
    slab(T, art, CAR - 1, 63, 20, 20, 'nh_paint_green', 5.4)
    for x in (47, 53, 58):                                     # the rack
        slab(T, art, x, x, 21, 22, 'nh_shutter_black', 4.0)
    for x0, x1, h, name, v in ((45, 60, 22, 'nh_paint_red', 6.0), (43, 57, 23, 'nh_paint_cream', 7.4)):
        slab(T, art, x0, x1, h, h, name, v)
        for k in (1, 2):                                       # the tip turns up
            slab(T, art, x1 + k, x1 + k, h + k, h + k, name, v)


# ---- the people

INK = {
    'pusher': dict(s=('nh_skin', 6.8), S=('nh_skin', 5.8), t=('nh_skin', 7.8), q=('nh_skin', 5.8), m=('nh_skin', 5.2), d=('nh_skin', 3.4), h=('nh_hair', 3.4), c=('nh_cloth_plum', 6.4), C=('nh_cloth_plum', 5.0), v=('nh_cloth_plum', 3.0),
                   o=('nh_paint_yellow', 6.6), J=('nh_cloth_white', 7.0), j=('nh_cloth_white', 4.4), w=('nh_cloth_plum', 6.4), M=('nh_cloth_plum', 3.8), P=('nh_cloth_rust', 6.0), p=('nh_cloth_rust', 4.4)),
    'first': dict(s=('nh_skin', 3.4), S=('nh_skin', 2.7), t=('nh_skin', 4.0), q=('nh_skin', 2.9), m=('nh_skin', 2.4), d=('nh_skin', 0.8), h=('nh_hair', 1.0), c=('nh_cloth_teal', 7.4), C=('nh_cloth_teal', 6.2), v=('nh_cloth_teal', 3.4),
                  J=('nh_cloth_rust', 6.4), j=('nh_cloth_rust', 4.6), w=('nh_cloth_teal', 6.6), M=('nh_cloth_red', 5.6)),
    'second': dict(s=('nh_skin', 8.4), S=('nh_skin', 7.4), t=('nh_skin', 9.0), q=('nh_skin', 7.2), m=('nh_skin', 6.6), d=('nh_skin', 4.6), h=('nh_steel', 4.0), c=('nh_cloth_red', 7.8), C=('nh_cloth_red', 6.8), v=('nh_cloth_red', 3.4),
                   J=('nh_denim', 4.4), j=('nh_denim', 3.0), w=('nh_cloth_white', 6.0), M=('nh_cloth_green', 5.6)),
}
INK['driver'] = dict(s=('nh_skin', 6.0), S=('nh_skin', 5.0), t=('nh_skin', 7.0), h=('nh_hair', 7.6), W=('nh_hair', 9.0), K=('nh_shutter_black', 3.6), k=('nh_shutter_black', 2.0), R=('nh_cloth_white', 6.0), U=('nh_denim', 4.6), u=('nh_denim', 3.0), H=('nh_drygrass', 7.4))
SAME = dict(e=('nh_hair', 0.0), G=('nh_shutter_black', 2.4), g=('nh_whitelight', 7.6), b=('nh_denim', 2.6))


def grid(text):
    return text.strip('\n').split('\n')


def head(T, who, kind, x, top, right=False):
    rows = grid(HEAD[kind])
    if who == 'second':                                          # longer hair: a row more of it
        rows[5] = 'h' + rows[5][1:6] + 'h' if kind in ('front', 'flat', 'down') else rows[5][:5] + 'hh'
    T.sprite(rows, x, top + 7, {**SAME, **INK[who]}, flip=right)


def pusher(T, art, pose):
    (kind, right, dx, dy), body = PUSHER[pose]
    rows = grid(body)
    foot = int(rail(art, 24)) - 5
    T.sprite(rows, 22, foot, {**SAME, **INK['pusher']})
    top = foot - 9 + dy
    head(T, 'pusher', kind, 22 + dx, top, right)
    for i in (0, 1):
        T.dot(24 + dx + i + (0 if not right else 1), top - 1, 'nh_paint_yellow', 7.0 - i)


def rider(T, art, who, x, kind, right, arm):
    """A skier in a window: head level, shoulders behind the slanting sill. x: the head's first column; arm: '' or 'up', 'up2' (waving, on the side where there is room); for 'apart' and 'clap' see `hands`."""
    top = int(rail(art, x)) - 17
    r = rail(art, XX)
    clip = np.zeros((N, N), bool)
    for a, c in PANES:
        clip |= (XX >= a) & (XX <= c) & (YY <= r - 8) & (YY >= r - 18)
    L, ink = Tones(), INK[who]
    L.put(box(x - 1, top + 8, x + 7, top + 13), *ink['J'])
    L.put(box(x + 6, top + 8, x + 7, top + 13), *ink['j'])
    L.put(box(x + 1, top + 8, x + 5, top + 8), *ink['w'])                                   # the collar, and the jaw's shadow on the neck
    L.put(box(x + 2, top + 8, x + 4, top + 8), ink['S'][0], ink['S'][1] - 0.8)
    head(L, who, kind, x, top, right)
    if arm in ('up', 'up2'):
        hx, hy = x + (-2 if who == 'first' else 7), top + (1 if arm == 'up' else 2)
        for j, ch in enumerate('MMwJJJJJ'):
            L.put(box(hx, hy + j, hx + 1, hy + j), *ink[ch])
    on = clip & (L.step >= 0)
    for i, n in enumerate(L.names):
        m = on & (L.name == i)
        T.step[m], T.name[m] = L.step[m], T.index(n)


SHIFT = {'first': 2, 'second': 3}               # columns they sit back to make room for their hands
CLAP = {
    'clap': '''
...Mn...
..MMnn..
..MMnn..
.ww..ww.
JJ....jj
JJ....jj''',
    'apart': '''
..M..n..
.MM..nn.
.MM..nn.
.ww..ww.
JJ....jj
JJ....jj''',
}


def hands(T, art, who, x, arm):
    """Two mittens clapping before the chest, thumbs up, the forearms over the sill of the open window. x: the head's first column."""
    ink = INK[who]
    top = int(rail(art, x)) - 17
    T.sprite(grid(CLAP[arm]), x - 5, top + 13, dict(ink, n=(ink['M'][0], ink['M'][1] - 1.4)))


# ---- who does what in each pose
PUSHES = ['wave', 'wave', 'wave2', 'wave2', 'wave', 'wave', 'wave2', 'rest', 'rest', 'rest', 'look', 'look', 'look', 'turn', 'push', 'push2', 'push2', 'push', 'push2', 'push2', 'push', 'turn', 'mitts', 'mitts', 'bow', 'bow', 'bow', 'turn', 'wave', 'wave', 'wave2', 'wave2']
FIRST = [('front', 0, 'up')] * 2 + [('front', 0, 'up2')] * 2 + [('front', 0, 'up')] * 3 + [('flat', 0, '')] * 3 + [('side', 1, '')] * 4 + [('side', 0, '')] * 9 + \
        [('laugh', 0, 'apart')] * 2 + [('laugh', 0, 'clap'), ('laugh', 0, 'apart')] * 2 + [('front', 0, 'up2')] * 3
SECOND = [('front', 0, 'up2')] * 1 + [('front', 0, 'up')] * 2 + [('front', 0, 'up2')] * 2 + [('front', 0, 'up')] * 3 + [('flat', 0, '')] * 3 + [('side', 0, '')] * 15 + \
         [('laugh', 0, 'apart'), ('laugh', 0, 'clap')] * 2 + [('front', 0, 'up')] + [('front', 0, 'up2')]
DRIVES = ['drive'] * 25 + ['out', 'scratch', 'scratch', 'scratch2', 'scratch2', 'out', 'drive']
assert len(PUSHES) == len(FIRST) == len(SECOND) == len(DRIVES) == BEATS, (len(PUSHES), len(FIRST), len(SECOND), len(DRIVES))

# ---- smoke and steam: puffs, each with the pose it leaves in, its strength and its size; one wind carries them all down the slope to the left
PUFFS = [(0, 1.0, 1.0), (2, 1.0, 1.0), (4, 1.0, 1.0), (6, 0.8, 0.9), (8.5, 0.6, 0.8), (11, 0.4, 0.6), (18, 1.3, 1.35), (18.7, 1.3, 1.35), (19.6, 1.2, 1.2), (21, 1.0, 1.0), (22.7, 1.0, 1.0), (24.4, 1.0, 1.0), (26, 1.0, 1.0), (28, 1.0, 1.0), (30, 1.0, 1.0)]


def plume(im, name, tones, levels, puffs):
    """Puffs melted into one body, in three levels of thinness, lit from above. puffs: (x, row, radius, weight)."""
    D, E = np.zeros((N, N)), np.zeros((N, N))
    for x, y, rad, w in puffs:
        D += w * np.exp(-((XX - x) ** 2 + (1.2 * (YY - y)) ** 2) / rad ** 2)
        E += w * np.exp(-((XX - x) ** 2 + (1.2 * (YY - y - 1.7)) ** 2) / rad ** 2)
    k = np.select([D > 0.62, D > 0.36, D > 0.18], levels, 0.0)
    lit = np.clip((D - E) * 1.5 + 0.4, 0, 1)
    return k, colours(name, whole(tones[0] + (tones[1] - tones[0]) * lit, 2))


def smoke(im, art, p):
    """Dark smoke from the chimney: one puff at every stroke, a thread between them, a great one when the fire has drawn up again."""
    b = PLAN[art]['rail']
    puffs = []
    for t, strong, size in PUFFS:
        a = (p - t) % BEATS
        life = 13 if strong > 0.5 else 6
        if a >= life:
            continue
        x = 19 - 2.0 * a
        if art:
            y = b - 26.0 - 1.9 * a + 0.03 * a * a
        else:
            y = b - 26.0 - 6.5 * (1 - np.exp(-a / 1.6)) + 1.4 * min(size, 1.0) - (0 if x > 4 else 1.5 * (4 - x))
        puffs.append((x, y, size * (1.6 + (0.36 if art else 0.24) * a), 1.1 * strong * (1 - a / life) ** 0.6))
    k, c = plume(im, 'nh_smoke', (2.4, 5.4), (0.92, 0.66, 0.34), puffs)
    if not art:
        k = np.where((YY < 28) & (XX > 8), 0.0, k)
    k = k[..., None]
    return im * (1 - k) + c * k


def steam(im, art, p):
    """White steam blown out low at the cylinder, down past the beams."""
    puffs = []
    for t, strong, size in PUFFS:
        a = (p - t) % BEATS
        if a < 8 and strong >= 0.5:
            x = 18 - 2.2 * a
            puffs.append((x, PLAN[art]['rail'] - x / 3.0 + 1.5 + 0.8 * a, size * (1.5 + 0.42 * a), strong * (1 - a / 8.0) ** 0.7))
    k, c = plume(im, 'nh_steam', (5.0, 7.2), (0.92, 0.7, 0.36), puffs)
    k = k[..., None]
    return im * (1 - k) + c * k


def valve(im, art, p):
    """While the engine stands, steam gathers until the valve on the dome lifts: a white feather that grows, and is gone when the engine has it to use."""
    puffs = []
    for i in range(14):
        t = 10.5 + 0.5 * i
        a = p - t
        if 0 <= a < 6.5:
            grow = min(1.0, 0.35 + 0.1 * i)
            puffs.append((13 - 1.5 * a, PLAN[art]['rail'] - 21.5 - (2.0 if art else 1.45) * a, grow * (1.2 + 0.42 * a), 0.8 * grow * (1 - a / 6.5) ** 1.1))
    k, c = plume(im, 'nh_steam', (5.4, 8.8), (0.94, 0.7, 0.36), puffs)
    k = k[..., None]
    return im * (1 - k) + c * k


def scene(p, art):
    p %= BEATS
    s = int(GONE[p])
    im = np.zeros((N, N, 3))
    T = Tones()
    sky(T, art)
    ranges(T, art)
    T.lay(im)
    im = valve(smoke(im, art, p), art, p)
    T = Tones()
    snow(T, art, s)
    trestle(T, art, s)
    T.lay(im)
    im = steam(im, art, p)
    T = Tones()
    spruces(T, art, s)
    car(T, art)
    for who, x, (kind, right, arm) in (('first', 38, FIRST[p]), ('second', 51, SECOND[p])):
        rider(T, art, who, x + SHIFT[who] * (arm in CLAP), kind, right, arm)
    lid(T, art)
    for who, x, (_, _, arm) in (('first', 38, FIRST[p]), ('second', 51, SECOND[p])):
        if arm in CLAP:
            hands(T, art, who, x + SHIFT[who], arm)
    engine(T, art, p, DRIVES[p])
    pusher(T, art, PUSHES[p])
    for x in (27, 40, 55):
        wheel(T, art, x, 2 * s / TURN, 1)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'climb')


if __name__ == '__main__':
    skies = {'hard blue': [(y, pk.shade('nh_hardblue', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
