"""rhine-castle: Pfalzgrafenstein, the small white castle on its reef in the middle of the Rhine at Kaub, with a barge sliding past, bare vineyards above and a grey heron near us; Germany, the opener, on a 64x64
LED panel.

The picture. A clear afternoon at the end of winter. The castle is seen over the water from the north-west: its short north end in pale blue shade, the long west wall honey-cream in the sun, slate cones of unlike
height at the corners, a slate-hung oriel, the frieze of little red arches, the five-sided keep with its bell of slate and red lantern, and the rose-stone prow against the stream at the right. Under it a low
broken reef, bare willows on the lee end. Behind, steep slopes: terraces between walls of slate, lines of stakes, plum scrub, a trace of snow in one gully, a few houses of the town. The river is grey-green and runs
to the left; it breaks the castle's double, parts white on the upstream end and carries the barge's wash. The heron stands on a flat stone in the shallows.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A laden barge bound downstream passes in front of the castle and goes out at the left, somebody on deck pegging out washing, a lamp
in the wheelhouse. Its wash runs out behind it, rocks the reflection and then climbs the heron's stone. The heron stretches up, lifts one foot, stares after the barge, shakes itself, settles and looks down into the
water. A thin cloud, never seen, takes the edge off the sun meanwhile, and a lamp shows in two of the castle's windows and in one house.

How the loop closes. The barge that comes in at the right near the end is not the one that left: it is the next one, drawn the same, 160 columns behind. The streaks on the river slide by whole
periods of their noise, the wash of the pass before is still worked out while the new one starts, the cloud is gone and the lamps are out before the last pose, and the heron is back at rest.

The face. Plain sky holds the clock and nothing moves above row 29; the castle is drawn again, smaller, from row 28 down.

The place, from written sources and a few photographs looked at for facts of shape only. Built from 1326 as a five-sided tower, a six-sided wall of 12 m round it from about 1340, the prow of 1607 on the
upstream side, the tower's cap of 1714, 36 m to its top; about 51 by 21 m; on the reef called Falkenau, 110 m from the right bank and 160 m from the left. The view and the light are invented.

Scale. Art: the castle at 0.75 px a metre (36 m = 29 rows, 12 m of wall = 9 rows, 44 columns for its length and its end together). The barge, an invented one of the 85 m class, at 0.73 px a metre is 62 columns, so
it is drawn at the castle's own distance though it passes on our side; its wheelhouse is about one and a half times its true height and the person on deck about four times, so that they read. Face: the castle at
0.5 px a metre (18 rows, 33 columns), the same barge. The heron, 0.95 m, is 19 rows (20 px a metre), true at some 27 times nearer than the castle; seen from a true eye at that height the river would be a thin line, so
the river is looked down on from higher up than the heron is.

The sun is low in the south-west, over our right shoulder and a little ahead: right sides lit, left sides blue.

Set here for the series: the de_* ramps and the text pairs (see "Set by the opener of Germany" in the brief); `slopes`, `cone`, `drum`, `castle`, `rock`, `willows`, `pvn`, `wash`, `river`, `barge`, `HERON`,
`stone`; and, seen only in still scenes, `snowfield`, `spruce`, `rock_wall`, `icicles`, `boards`, `warehouse`, `fog`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rhine-castle'
FRAMES, SPEED = 48, 200
META = {"title": "The Castle in the River", "category": "creative",
        "description": "Late winter on the Rhine at Kaub: a barge slides past the small white castle on its rock in the middle of the river, bare vineyards above, and a grey heron watches its wash come in. "
                       "#germany #rhine #pixelart"}
# the series' text pairs: dark for dawn, day, honey and fog skies; light for dusk, the blue hour, storm and lamplight
TEXT = ('#081640', '#4C0C2A')
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    # ---- skies
    # dawn over fog: blue-grey (0-3), mauve (4), rose (5-6), cream (8-10)
    'de_dawn': pk.make_ramp(['#33456C', '#667C9E', '#A8A4B8', '#DDB6B2', '#F6D3B2', '#FFEFD2']),
    # clear pale winter blue (2-6) going to cream at the horizon (8-10)
    'de_day': pk.make_ramp(['#3A6090', '#6594BE', '#92B9D3', '#BBD2DA', '#E4DFCB', '#FFF2DA']),
    # late gold: slate mauve (0-2), straw (4-5), honey (6-8), cream (10)
    'de_honey': pk.make_ramp(['#4B5272', '#847E8C', '#BEA48A', '#E7C182', '#F8DDA0', '#FFF3D4']),
    # dusk: blue-violet overhead (0-5), plum rose (6), coral at the horizon (8-9)
    'de_dusk': pk.make_ramp(['#151B40', '#26315F', '#454B7E', '#79648E', '#CB7F82', '#FAB98E']),
    # blue hour: ink (0-2), cobalt slate (3-6), the last pale green-blue (8-10)
    'de_blue': pk.make_ramp(['#0A1230', '#142250', '#243C72', '#3F6190', '#7C9CB4', '#C8D8D6']),
    # storm: slate (0-3), pewter (4-6), the yellow rift (8-10)
    'de_storm': pk.make_ramp(['#1C2434', '#364254', '#586674', '#868E8E', '#C8BB8C', '#F8E4AC']),
    # mist and fog: blue in shade (0-4), rose cream in the sun (8-10)
    'de_mist': pk.make_ramp(['#4A5C80', '#7087A6', '#9CB0C2', '#C6CDD0', '#EADCCA', '#FFF3E0']),
    # ---- ground
    # snow: blue shade (0-5), lilac turn (6), cream to rose in the light (8-10)
    'de_snow': pk.make_ramp(['#33487A', '#5E7CAE', '#92AACE', '#C2CCDE', '#EEDFD8', '#FFF4E6']),
    'de_grass': pk.make_ramp(['#152A30', '#2C4A3E', '#4E6C48', '#7E8E56', '#B6B67A', '#E6E0B0']),
    # salt meadow: grey olive, straw
    'de_meadow': pk.make_ramp(['#1E2A34', '#3C4C48', '#66705A', '#94946C', '#C2B88A', '#EADEB8']),
    # bare terraces: slate violet shade (0-3), brown (4-5), straw (6-8)
    'de_vine': pk.make_ramp(['#2C3048', '#4E4A58', '#7A6A5E', '#A88C6A', '#D2B684', '#F4E2B4']),
    'de_cobble': pk.make_ramp(['#1C2236', '#3A4258', '#646A78', '#92928E', '#C2B8A2', '#EEE0C2']),
    'de_sand': pk.make_ramp(['#3A3E50', '#6C6868', '#9E8E78', '#C8B08A', '#E8D2A6', '#FFF0CC']),
    # ---- water
    # the Rhine: grey-green, deep (0-3), river light (5-7), the sky in it (8-10)
    'de_rhine': pk.make_ramp(['#142C38', '#28484E', '#48696A', '#728F88', '#A8BCAE', '#E2E6D0']),
    # ice-melt green in a gorge
    'de_gorge': pk.make_ramp(['#0C2A3A', '#144C5A', '#2A7A7C', '#5AA89E', '#A0D2C4', '#E4F4E8']),
    # a canal at night between warehouses
    'de_canal': pk.make_ramp(['#070C20', '#101B38', '#1E3252', '#3A5470', '#7A8C98', '#D2CDB8']),
    'de_lake': pk.make_ramp(['#08262E', '#0E4648', '#1C6E66', '#469882', '#94C6A8', '#DEEED4']),
    'de_baltic': pk.make_ramp(['#17405A', '#2A6A7C', '#4A9496', '#7EBAAC', '#B8DAC6', '#EEF4DE']),
    'de_northsea': pk.make_ramp(['#16202E', '#2C3C4A', '#4C5E68', '#748488', '#A8B0A8', '#E0DCC8']),
    'de_foam': pk.make_ramp(['#3C546A', '#6C8898', '#A0B6BA', '#CEDAD4', '#EEECDE', '#FFFAEC']),
    'de_ice': pk.make_ramp(['#1E4468', '#3A729A', '#6AA2C0', '#A2C8D8', '#D4E6E8', '#F8FAF2']),
    # ---- stone and walls
    # slate roofs: blue-black (0-2), slate (3-5), silver in the sun (7-9)
    'de_slate': pk.make_ramp(['#141A2E', '#2A3248', '#485268', '#727E90', '#A6AEB2', '#DEDCCC']),
    # Elbe sandstone: grey-violet shade, buff in the light
    'de_sandstone': pk.make_ramp(['#2A2840', '#524E62', '#807472', '#AE9678', '#DABD90', '#FBE6BE']),
    'de_chalk': pk.make_ramp(['#4A6288', '#7C96B4', '#AEBECC', '#D8DAD2', '#F2E8CE', '#FFF8E6']),
    'de_cliff': pk.make_ramp(['#24304A', '#465470', '#707C90', '#9CA0A2', '#CCC4B0', '#F2E6CA']),
    'de_brick': pk.make_ramp(['#22142A', '#4A2236', '#7C363A', '#AA5442', '#D68A62', '#F6C89C']),
    'de_yellowbrick': pk.make_ramp(['#2E2838', '#5E4C46', '#947648', '#C4A05A', '#E6C884', '#FFECBC']),
    'de_copper': pk.make_ramp(['#14303A', '#26525A', '#44807C', '#74A898', '#AECCB4', '#E6EED6']),
    # white plaster: pale blue shade (3-5), honey cream in the sun (7-9)
    'de_plaster': pk.make_ramp(['#42547E', '#7288B0', '#A2B4CE', '#D2D0CC', '#F6E3BC', '#FFF5DE']),
    # oxide red trim
    'de_trim': pk.make_ramp(['#2E1428', '#64202C', '#9C3630', '#C8583E', '#EA9068', '#FFD0A8']),
    'de_tile': pk.make_ramp(['#2C1A30', '#5A2E3C', '#904A40', '#BC6E4C', '#E0A070', '#FAD8AC']),
    'de_thatch': pk.make_ramp(['#26222E', '#4A4040', '#74644E', '#A08C64', '#CCB88A', '#F0E2BC']),
    # rose sandstone: the castle's prow
    'de_rosestone': pk.make_ramp(['#34304E', '#645872', '#96767E', '#C49A8E', '#E8C0A6', '#FFE6CC']),
    # ---- trees
    # a haze of bare twigs: plum (0-4), rose brown in the sun (6-8)
    'de_twig': pk.make_ramp(['#2A2440', '#4A3A54', '#6E5464', '#967470', '#C29E86', '#EACCAA']),
    'de_bark': pk.make_ramp(['#1A1626', '#362E3A', '#5A4A48', '#84705C', '#B4997A', '#E8D2AC']),
    # beech trunks, silver-grey to cream
    'de_beech': pk.make_ramp(['#262A3C', '#4A5060', '#767A80', '#A6A49A', '#D2C8AE', '#F6E8CA']),
    'de_spruce': pk.make_ramp(['#0A1A2A', '#142E3E', '#24484C', '#426654', '#789068', '#C0C498']),
    'de_alder': pk.make_ramp(['#201E2E', '#3C3844', '#625858', '#8E7E6C', '#BAA686', '#E8D8B2']),
    # ---- made things
    'de_timber': pk.make_ramp(['#1A1420', '#38282E', '#5E4238', '#8C664A', '#BE946A', '#EECC9C']),
    # fresh carving wood
    'de_limewood': pk.make_ramp(['#3C2830', '#745040', '#AC7E54', '#D8AE74', '#F4D6A2', '#FFF2D4']),
    'de_iron': pk.make_ramp(['#0C1020', '#1E2434', '#363E4E', '#5A626C', '#8E9090', '#D0C8B4']),
    'de_steel': pk.make_ramp(['#182234', '#364458', '#5E6E80', '#8E9CA6', '#C0C6C4', '#F0ECDC']),
    # an invented engine's bottle green-black
    'de_engine': pk.make_ramp(['#0A121C', '#162630', '#28404A', '#486468', '#80948C', '#CED2B8']),
    # an invented barge's blue-green
    'de_hull': pk.make_ramp(['#0E1E30', '#17344A', '#265468', '#4A7E8A', '#8CB0B0', '#D8E4D4']),
    # lamps and lit windows: dim rose (0-2), amber (4-6), bright (7-10)
    'de_lamp': pk.make_ramp(['#3A2234', '#7E4434', '#C87C34', '#F8B44A', '#FFDC8C', '#FFF7DC']),
    'de_torch': pk.make_ramp(['#3A1626', '#86282A', '#D4502A', '#FA9234', '#FFCF62', '#FFF6C8']),
    'de_steam': pk.make_ramp(['#46527A', '#7484A4', '#A6B0C2', '#D4D0CE', '#F4E2CA', '#FFF7E8']),
    'de_smoke': pk.make_ramp(['#3A4666', '#5E6E8C', '#8A98AC', '#B4BCC2', '#DAD8CC', '#F6EEDC']),
    # papier-mache
    'de_paper': pk.make_ramp(['#5A3E52', '#96686C', '#CC9A86', '#EEC6A4', '#FCE2C2', '#FFF6E4']),
    'de_paint_red': pk.make_ramp(['#320E28', '#701830', '#B02A34', '#E04A3E', '#FA8C6C', '#FFD4BA']),
    'de_paint_yellow': pk.make_ramp(['#4E3038', '#966430', '#DA9C2C', '#FCCB46', '#FFE78C', '#FFF9D4']),
    'de_paint_blue': pk.make_ramp(['#121C46', '#1E3A78', '#3464AC', '#6494CC', '#A6C6E0', '#E8F0F0']),
    'de_paint_green': pk.make_ramp(['#0C2830', '#14503E', '#287C4A', '#58A85A', '#A2D084', '#E6F4CA']),
    'de_paint_violet': pk.make_ramp(['#20123E', '#44286C', '#744896', '#A67CBE', '#D6B6DE', '#F8ECF4']),
    # ---- living things
    # grey heron: flight feathers and crest (0-2), slate back (4-5), pale neck (8), white (9-10)
    'de_heron': pk.make_ramp(['#141A2C', '#303C54', '#56687E', '#8496A6', '#BEC8CA', '#F8F2E4']),
    'de_fox': pk.make_ramp(['#26141E', '#602A26', '#A44C2A', '#D67C3E', '#F4B67A', '#FFEEDA']),
    'de_goose': pk.make_ramp(['#10141E', '#262C38', '#484C54', '#74746E', '#ACA696', '#ECE6D4']),
    'de_peregrine': pk.make_ramp(['#141A2A', '#2C3850', '#50607A', '#8292A2', '#C2C6C0', '#F8EEDC']),
    'de_kingfisher': pk.make_ramp(['#0C2044', '#10457C', '#1C78AE', '#4CAACC', '#9AD6DE', '#EAF6EC']),
    'de_cat': pk.make_ramp(['#1C1820', '#40363A', '#6C5A52', '#98826E', '#C6B094', '#F2E4CA']),
    'de_duck': pk.make_ramp(['#141620', '#342C30', '#5E4C3E', '#8E7454', '#C2A884', '#F0E4C8']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'de_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'de_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'de_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'de_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
})
FINE = ('de_dawn', 'de_day', 'de_honey', 'de_dusk', 'de_blue', 'de_storm', 'de_mist', 'de_snow', 'de_rhine', 'de_gorge', 'de_canal', 'de_lake', 'de_baltic', 'de_northsea', 'de_foam',
        'de_steam', 'de_smoke')   # quarter steps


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



# ---- the plan of each version: rows and columns on the panel

# far: the first row of water under the far bank; castle: its left column and the row its walls stand on; barge: its deck's row and its first column at pose 0;
# heron: its left column and the row its feet stand on; skyline: (column, row) points
PLAN = {
    True: dict(far=29, castle=(3, 32), spread=1.5, barge=(43, -10), heron=(48, 59),
               sky=[(0, 2.5), (4, 3.1), (10, 4.8), (16, 6.6), (30, 8.0)],
               skyline=[(-2, 1), (4, 3), (9, 6.5), (14, 10), (20, 13), (27, 14.5), (33, 14), (39, 11.5), (45, 9), (51, 5.5), (57, 3.5), (66, 0)],
               vines=[([(-1, 5), (4, 5), (9, 9), (15, 13), (15, 22), (-1, 22)], 0.55, 0.40, 1), ([(37, 15), (45, 11), (50, 9), (47, 19), (43, 26), (37, 26)], -0.45, -0.34, 2),
                      ([(54, 7), (59, 5), (64, 4), (64, 16), (56, 21), (50, 22)], -0.60, -0.42, 3), ([(48, 25), (57, 22), (64, 19), (64, 26), (48, 26)], -0.35, -0.22, 4)],
               gully=(52.0, 14, -0.42, 6, 18), town=(52, 29), snow=[(53, 9, 1), (52, 10, 2), (52, 11, 1), (50, 15, 3), (50, 16, 2), (49, 17, 1), (47, 21, 2), (47, 22, 1)]),
    False: dict(far=43, castle=(9, 45), spread=0.7, barge=(52, -11), heron=(49, 61),
                sky=[(0, 2.1), (4, 2.1), (12, 2.3), (25, 2.9), (31, 4.2), (42, 7.2)],
                skyline=[(-2, 21), (3, 24), (7, 28), (11, 31), (17, 33.5), (24, 34.5), (31, 34), (38, 32.5), (46, 30.5), (53, 28.6), (57, 25), (61, 22), (66, 19)],
                vines=[([(-1, 25), (4, 28), (10, 33), (10, 40), (-1, 40)], 0.55, 0.40, 1), ([(37, 35), (46, 33), (48, 33), (46, 40), (37, 40)], -0.45, -0.30, 2),
                       ([(54, 31), (60, 26), (64, 24), (64, 38), (50, 40)], -0.60, -0.42, 3)],
                gully=(50.5, 36, -0.42, 32, 38), town=(43, 43), snow=[(52, 32, 1), (51, 33, 2), (51, 34, 1), (49, 37, 2)]),
}
SPAN = 160                             # a barge comes by every 160 columns: BEATS poses of STEP pixels
STEP = 5


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))


def dim(p):
    """How far a thin high cloud takes the sun, 0..1: it comes over as the barge leaves and is gone before the next one is in."""
    return np.round(swell(p, 8, 15, 21, 29) * 8) / 8


# ---- the slopes

def slopes(T, art, warm=0.0):
    """Steep bare vineyards over the far bank: terraces between long low walls of slate that climb with the hill, lines of stakes up each terrace, plum scrub between the fields, a trace of
    snow in the gully the sun does not reach."""
    P = PLAN[art]
    crest = np.round(curve(P['skyline'], XX) + 1.2 * (vn(XX, 0 * XX, 3.0, 5) - 0.5))
    far = P['far']
    on = (YY >= crest) & (YY < far)
    light = 0.5 * np.sin((XX - 0.45 * (YY - 20)) / 5.4 + 0.8)              # spurs: their right sides face the sun
    grain = vn(XX / 3.2, YY / 1.7, 1.0, 12) - 0.5
    T.put(on, 'de_twig', whole(4.7 + 1.0 * light + 2.0 * grain, 2))
    for pts, lean, climb, seed in P['vines']:
        field = poly(pts) & on & (YY > crest)
        up = (YY - climb * XX + 0.9 * np.sin(XX / 4.0 + seed)) / 6.0       # terraces lie across the slope and climb with it
        k, part = np.floor(up), up - np.floor(up)
        line = np.round(XX + 0.72 * lean * YY + 0.5 * k)
        T.put(field, 'de_vine', whole(5.7 + 0.9 * light + 1.0 * (vn(XX / 9.0, k, 1.0, seed) - 0.5) - 1.4 * (line % 4.0 < 1.0), 2))
        wall = field & (part < 1.0 / 6) & (vn(XX / 5.0, k, 1.0, seed + 7) > 0.22)
        T.put(wall, 'de_slate', whole(5.0 + 0.8 * light, 2))
    x0, y0, tilt, top, end = P['gully']
    d = np.abs(XX - x0 - tilt * (YY - y0) - 0.8 * np.sin(YY / 1.7))
    T.put(on & (d < 2.0) & (YY >= top - 2) & (YY <= end + 2), 'de_twig', whole(3.4 + 1.2 * grain, 2))
    for x, y, w in P['snow']:                                              # slivers that follow the gully: one unbroken streak is a waterfall, square patches are windows
        T.put(on & box(x, y, x + w - 1, y), 'de_snow', 4.6 if w > 1 else 4.0)
    # the foot of the hill: scrub, then the walled bank of the road
    T.put(on & (YY >= far - 2), 'de_twig', whole(3.8 + 1.2 * grain, 2))
    x0, y0 = P['town']
    for dx, w, h, wall, tone in ((0, 4, 3, 'de_plaster', 6.4), (5, 3, 2, 'de_sandstone', 6.0), (9, 4, 3, 'de_plaster', 5.8))[:3 if art else 2]:      # a few of Kaub's houses along the bank
        T.put(box(x0 + dx, y0 - 1 - h, x0 + dx + w - 1, y0 - 2), wall, tone)
        T.put(box(x0 + dx, y0 - 2 - h, x0 + dx + w - 1, y0 - 2 - h), 'de_slate', 4.6)
        T.put(box(x0 + dx + 1, y0 - 3 - h, x0 + dx + w - 1, y0 - 3 - h), 'de_slate', 5.6)
        if dx < 9:
            T.dot(x0 + dx + (1 if dx else 2), y0 - 3, *(('de_lamp', 1.6 + 5.0 * warm) if warm > 0.02 and not dx else ('de_slate', 2.4)))
    T.put(on & (YY == far - 1), 'de_slate', whole(4.8 + 0.8 * grain, 2))


# ---- the castle

def cone(T, cx, tip, eave, half, name='de_slate'):
    """A steep slate cone: its tip on row `tip`, its eave on row `eave`, `half` pixels either side of the column cx there; lit on the right."""
    for y in range(tip, eave + 1):
        w = half * (y - tip + 0.6) / (eave - tip + 0.6)
        a, b = int(np.ceil(cx - w - 1e-6)), int(np.floor(cx + w + 1e-6))
        for x in range(a, b + 1):
            u = (x - cx) / max(half, 1)
            T.dot(x, y, name, 7.0 if u > 0.15 else 5.2 if u > -0.35 else 4.0)
    return T


def drum(T, x0, x1, y0, y1, turn):
    """A round turret's plastered wall: shade up to the column `turn`, sun from there on; an oxide-red band under the eave."""
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            T.dot(x, y, 'de_plaster', 3.8 if x < turn else 6.6 if x == turn else 7.8)
        T.dot(x, y0, 'de_trim', 3.0 if x < turn else 4.8)


def castle(art, warm=0.0):
    """Pfalzgrafenstein seen from the north-west, over the river: the short north end in shade, the long west wall in the sun, the rose-stone prow against the stream at the right.
    Returns its Tones; `warm`: how far two of its windows are lit."""
    T = Tones()
    ox, by = PLAN[art]['castle']
    B = lambda a, b, c, d: box(ox + a, by - b, ox + c, by - d)      # columns a to c, from b rows above the foot down to d rows above it
    dot = lambda a, b, n, s: T.dot(ox + a, by - b, n, s)
    glow = lambda s: ('de_lamp', 1.6 + 5.6 * warm) if warm > 0.02 else ('de_slate', s)
    if art:
        # the keep: five-sided, two of its sides seen
        T.put(B(19, 18, 27, 9), 'de_plaster', 7.8)
        T.put(B(19, 18, 21, 9), 'de_plaster', 4.0)
        T.put(B(27, 18, 27, 9), 'de_plaster', 8.8)
        for r, a, c in ((19, 18, 28), (20, 18, 28), (21, 19, 27), (22, 19, 27), (23, 20, 26), (24, 21, 25)):      # its bell of slate
            T.put(B(a, r, c, r), 'de_slate', 3.0)
            T.put(B(22, r, c, r), 'de_slate', 4.6)
            T.put(B(25, r, c, r), 'de_slate', 6.4)
        T.put(B(18, 19, 28, 19), 'de_slate', 2.4)
        T.put(B(22, 26, 24, 25), 'de_trim', 4.6)                     # the lantern on top
        T.put(B(22, 26, 22, 25), 'de_trim', 2.6)
        T.put(B(22, 27, 24, 27), 'de_slate', 4.4)
        T.put(B(23, 29, 23, 28), 'de_slate', 5.0)
        T.put(B(24, 16, 24, 15), 'de_trim', 4.6)
        T.put(B(20, 13, 20, 13), 'de_slate', 1.6)
        # the turret on the far side, over the roofs
        T.put(B(13, 13, 16, 11), 'de_plaster', 4.4)
        cone(T, ox + 15, by - 19, by - 14, 2.0)
        cone(T, ox + 31, by - 15, by - 12, 1.4)
        # the north end in shade, and the long west wall in the sun
        T.put(B(2, 9, 10, 0), 'de_plaster', 4.0)
        T.put(B(11, 9, 36, 0), 'de_plaster', 7.8)
        T.put(B(11, 1, 36, 0), 'de_plaster', 7.0)
        T.put(B(2, 1, 10, 0), 'de_plaster', 3.4)
        # the covered wall-walk: one long slate roof, a little uneven
        T.put(B(2, 12, 10, 10), 'de_slate', 3.8)
        T.put(B(3, 13, 9, 13), 'de_slate', 4.6)
        T.put(B(11, 12, 36, 10), 'de_slate', 4.8)
        T.put(B(13, 13, 35, 13), 'de_slate', 5.8)
        T.put(B(11, 10, 36, 10), 'de_slate', 3.2)
        # the frieze of little red arches
        for x in range(2, 37):
            if x % 3 != 1:
                dot(x, 7, 'de_trim', 2.8 if x < 11 else 4.6)
        # corner turrets, no two alike
        drum(T, ox + 1, ox + 5, by - 14, by - 8, ox + 5)
        cone(T, ox + 3, by - 21, by - 15, 3.0)
        drum(T, ox + 8, ox + 14, by - 14, by - 7, ox + 10)
        cone(T, ox + 11, by - 24, by - 15, 4.0)
        dot(13, 11, 'de_slate', 1.4)
        dot(13, 10, 'de_slate', 1.4)
        drum(T, ox + 33, ox + 37, by - 13, by - 8, ox + 33)
        cone(T, ox + 35, by - 20, by - 14, 2.5)
        # a slate-hung oriel on red struts
        T.put(B(17, 10, 20, 7), 'de_slate', 3.4)
        T.put(B(17, 11, 20, 11), 'de_slate', 5.6)
        T.put(B(18, 6, 19, 6), 'de_trim', 3.4)
        # the rose-stone prow against the stream, its gun storey corbelled out in red
        T.put(poly([(ox + 37, by - 6), (ox + 42, by - 6), (ox + 44, by + 1), (ox + 37, by + 1)]), 'de_rosestone', 6.0)
        T.put(B(37, 10, 42, 7), 'de_plaster', 8.4)
        T.put(B(37, 6, 42, 6), 'de_trim', 4.4)
        T.put(B(38, 5, 41, 5), 'de_trim', 3.4)
        T.put(B(37, 12, 43, 11), 'de_slate', 5.4)
        T.put(B(38, 13, 41, 13), 'de_slate', 6.2)
        T.put(B(39, 14, 40, 14), 'de_slate', 6.0)
        dot(40, 8, 'de_trim', 4.0)
        # the door high in the north end, small windows low in the long wall
        T.put(B(6, 5, 7, 3), 'de_trim', 3.0)
        T.put(B(6, 4, 6, 3), 'de_slate', 1.2)
        dot(15, 4, 'de_slate', 2.4)
        dot(24, 4, *glow(2.4))
        dot(25, 4, *glow(2.4))
        dot(31, 4, 'de_slate', 2.4)
        dot(24, 15, *(('de_lamp', 1.6 + 5.6 * warm) if warm > 0.02 else ('de_slate', 1.6)))
    else:
        T.put(B(14, 12, 19, 6), 'de_plaster', 7.8)
        T.put(B(14, 12, 15, 6), 'de_plaster', 4.0)
        for r, a, c in ((13, 13, 20), (14, 14, 19), (15, 15, 18)):
            T.put(B(a, r, c, r), 'de_slate', 3.0)
            T.put(B(16, r, c, r), 'de_slate', 5.0)
            T.put(B(18, r, c, r), 'de_slate', 6.4)
        T.put(B(16, 16, 17, 16), 'de_trim', 4.6)
        dot(16, 17, 'de_slate', 4.4)
        dot(17, 17, 'de_slate', 5.4)
        T.put(B(2, 6, 7, 0), 'de_plaster', 4.0)
        T.put(B(8, 6, 26, 0), 'de_plaster', 7.8)
        T.put(B(2, 8, 7, 7), 'de_slate', 2.8)
        T.put(B(8, 8, 26, 7), 'de_slate', 4.4)
        T.put(B(9, 9, 25, 9), 'de_slate', 5.8)
        for x in range(2, 27):
            if x % 3 != 1:
                dot(x, 5, 'de_trim', 2.8 if x < 8 else 4.6)
        drum(T, ox + 1, ox + 3, by - 9, by - 6, ox + 3)
        cone(T, ox + 2, by - 13, by - 10, 1.6)
        drum(T, ox + 6, ox + 10, by - 9, by - 5, ox + 8)
        cone(T, ox + 8, by - 16, by - 10, 3.0)
        drum(T, ox + 23, ox + 25, by - 9, by - 6, ox + 23)
        cone(T, ox + 24, by - 13, by - 10, 1.6)
        T.put(B(12, 7, 13, 5), 'de_slate', 3.4)
        T.put(poly([(ox + 27, by - 3), (ox + 30, by - 3), (ox + 32, by + 1), (ox + 27, by + 1)]), 'de_rosestone', 6.0)
        T.put(B(27, 6, 30, 5), 'de_plaster', 8.4)
        T.put(B(27, 4, 30, 4), 'de_trim', 4.2)
        T.put(B(27, 8, 31, 7), 'de_slate', 5.4)
        T.put(B(28, 9, 29, 9), 'de_slate', 6.2)
        T.put(B(5, 3, 5, 2), 'de_slate', 1.2)
        dot(11, 2, 'de_slate', 2.4)
        dot(18, 2, *glow(2.4))
        dot(19, 2, *glow(2.4))
        dot(18, 10, *(('de_lamp', 1.6 + 5.6 * warm) if warm > 0.02 else ('de_slate', 1.6)))
    return T


def rock(T, art):
    """The long low reef the castle stands on: broken ledges of slate and gravel, with a loose rock in the water and the lee end trailing away in a gravel bar."""
    ox, by = PLAN[art]['castle']
    a, b = (-6, 50) if art else (-9, 38)
    x = XX - ox
    top = np.round(by + curve([(a, 1.4), (a + 6, 0.4), (4, 0.6), (b - 10, 0.4), (b - 5, 0.2), (b, 1.6)], x) + 1.6 * (vn(XX, 0 * XX, 2.0, 61) - 0.5))
    low = np.round(by + curve([(a, 1.8), (a + 5, 2.0), (6, 2.4), (18, 3.4), (b - 14, 2.6), (b - 5, 3.0), (b, 1.8)], x) + 1.8 * (vn(XX, 0 * XX, 2.6, 66) - 0.5))
    on = (x >= a) & (x <= b) & (YY >= top) & (YY <= low)
    g = vn(XX / 2.2, YY / 1.0, 1.0, 63) - 0.5
    T.put(on, 'de_sandstone', whole(5.0 + 3.4 * g, 2))
    T.put(on & (YY == top), 'de_sandstone', whole(6.8 + 2.0 * g, 2))
    T.put(on & (YY == low) & (vn(XX, 0 * XX, 1.7, 68) > 0.15), 'de_slate', 4.0)
    for dx, dy, w in ((b - 9, 4, 3),):
        T.put(box(ox + dx, by + dy, ox + dx + w - 1, by + dy), 'de_sandstone', 6.6)
        T.put(box(ox + dx, by + dy + 1, ox + dx + w - 1, by + dy + 1) if w > 1 else np.zeros((N, N), bool), 'de_slate', 3.6)
    return on


def willows(T, art):
    """Bare willows on the lee end of the rock: a few leaning trunks in a haze of plum twigs."""
    ox, by = PLAN[art]['castle']
    k = 1.0 if art else 0.7
    x, y = (XX - ox) / k, (YY - by) / k
    haze = np.zeros((N, N), bool)
    for cx, cy, rx, ry in ((-1.5, -6.5, 2.6, 4.6), (0.2, -4.0, 2.0, 3.0)):
        haze |= np.hypot((x - cx) / rx, (y - cy) / ry) < 0.78 + 0.5 * (vn(XX, YY, 1.6, 71) - 0.4)
    T.put(haze & (YY < by + 1), 'de_twig', whole(5.2 + 0.3 * (x + 2) + 2.4 * (vn(XX, YY, 1.3, 73) - 0.5), 2))
    for q, lean in ((-2, -0.10), (0, 0.12)):
        for j in range(int(5 * k) + 1):
            T.dot(ox + q * k + lean * j, by - j, 'de_bark', 2.6)


_STILL = {}


def layers(art, warm):
    """The still picture above the water, in two parts: (far bank and sky, castle and rock with their mask)."""
    key = (art, warm)
    if key not in _STILL:
        P = PLAN[art]
        back = Tones()
        back.put(YY < N, 'de_day', whole(sky_steps(P['sky'], YY), 4))
        slopes(back, art, warm)
        near = Tones()
        rock(near, art)
        willows(near, art)
        c = castle(art, warm)
        on = c.step >= 0
        for i, n in enumerate(c.names):
            near.put(on & (c.name == i), n, c.step)
        for q in (back, near):                                # the cloud takes the edge off the sun; shade stays as it is
            q.lift(q.isa('de_plaster', 'de_rosestone') & (q.step > 5), -0.8 * warm)
            q.lift(q.isa('de_vine', 'de_twig', 'de_sandstone', 'de_slate') & (q.step > 4), -0.7 * warm)
        _STILL[key] = (back, near)
    return _STILL[key]


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the river

def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def barge_x(art, p):
    """The first column of the barge in view at pose p (its bow); the next one, a whole SPAN behind, is the same boat again."""
    x = PLAN[art]['barge'][1] - STEP * p
    return x if x + LONG > -4 else x + SPAN


def wash(art, p):
    """The barge's wash: how high the water stands, -1..1, and how much it is stirred, 0..1. Two crests leave the hull's line as the stern goes by each column and run out to both sides,
    lower and wider as they go."""
    deck, x0 = PLAN[art]['barge']
    line = deck + 3.5
    high, stir = np.zeros((N, N)), np.zeros((N, N))
    for lap in (0, 1):                                      # this pass, and the one before it whose last ripples are still running
        stern = x0 + LONG - 4 - STEP * (p + BEATS * lap)
        age = (XX - stern) / STEP
        d = YY - line
        out = np.where(d > 0, d / PLAN[art]['spread'], -d / 0.95)          # poses the crest needs to get here
        since = age - out
        fade = np.clip(1.15 - age / 21.0, 0, 1)
        crest = np.exp(-((since - 0.6) / 0.75) ** 2) - 0.6 * np.exp(-((since - 2.1) / 0.8) ** 2) + 0.5 * np.exp(-((since - 3.7) / 0.9) ** 2)
        high += np.where(age > 0, crest * fade, 0)
        stir = np.maximum(stir, np.where(age > 0, ease(since / 1.5) * (1 - ease((since - 5) / 7.0)) * fade, 0))
    return high, stir


def river(art, p, back, near, sun):
    """The Rhine: grey-green, the sky and the banks broken in it, streaks sliding downstream (to the left), the wake at the rock's upstream end and the barge's wash.
    back, near: colour pictures of what stands over it, `near` with its mask."""
    P = PLAN[art]
    far = P['far']
    ox, by = P['castle']
    (nim, non) = near
    high, stir = wash(art, p)
    depth = np.clip((YY - far) / (N - 1.0 - far), 0, 1)
    slow = pvn((XX + p) / 8.0, YY * 1.0, 4, 81)                      # far water: a pixel a pose
    fast = pvn((XX + 2 * p) / 8.0, YY * 0.62, 8, 83)                 # near water: two
    n = slow * (1 - depth) + fast * depth
    step = 5.1 - 2.0 * depth + 2.8 * (n - 0.5) + 1.5 * high - 0.5 * sun + 1.5 * ease((n - 0.62) / 0.16)
    base = colours('de_rhine', whole(step, 4))
    # what stands over the water, upside down in it, pulled sideways by the ripples more and more toward us
    roll = pvn((XX + 2 * p) / 32.0, np.floor(YY / 2) * 1.7, 2, 95) - 0.5
    pull = np.round((roll * (1.0 + 5.0 * depth) + 1.7 * stir * np.sin(np.floor(YY / 2) * 2.2 + p * 1.57)) * 1.0).astype(int)
    xs = np.clip(XX.astype(int) + pull, 0, N - 1)
    yb = np.clip(2 * far - 1 - YY.astype(int), 0, N - 1)
    im = back[yb, xs]
    foot = by + 2
    yn = 2 * foot + 1 - YY.astype(int)
    ok = (yn >= 0) & (yn <= foot)
    yn = np.clip(yn, 0, N - 1)
    hit = ok & non[yn, xs]
    im = np.where(hit[..., None], nim[yn, xs], im)
    keep = np.where(hit, 0.66 - 0.42 * depth, 0.36 - 0.14 * depth)
    keep = keep * (1 - 0.55 * stir) * np.where(n > 0.66, 0.35, 1.0)
    keep = np.round(np.clip(keep, 0, 1) * 10)[..., None] / 10
    out = base * (1 - keep) + im * keep
    # the stream parts on the upstream end: a low cushion of foam and two trailing lines that slide away down both sides
    a = ox + (49 if art else 37)
    for side, reach in ((1, 17), (-1, 9)):
        for x in range(a - reach, a + 1):
            u = a - x
            y = foot + 0.4 + (0.17 * u if side > 0 else -0.10 * u - 1.0)
            if pvn(np.array((x + 2 * p) / 8.0), np.array(side * 3.0), 8, 91) > 0.16 + 0.018 * u and 0 <= x < N:
                w = 0.95 * (1 - u / (reach + 4.0))
                r = int(round(y))
                out[r, x] = out[r, x] * (1 - w) + colours('de_foam', np.array(8.0)) * w
    for dx, dy, st in ((2, 0, 7.0), (3, 0, 8.4), (4, 0, 7.4), (0, 1, 7.0), (1, 1, 8.0), (2, 1, 7.4), (3, 1, 6.4)):      # the cushion, swelling slowly
        x, y = a + dx, by + 1 + dy
        if x < N:
            w = 0.62 + 0.25 * np.sin(2 * np.pi * (p / 16.0 + dx / 5.0))
            out[y, x] = out[y, x] * (1 - w) + colours('de_foam', np.array(st)) * w
    # the barge's double under its hull, and the churned water its screw leaves behind it
    deck = P['barge'][0]
    x0 = barge_x(art, p)
    for j, w in enumerate((0.62, 0.48, 0.34, 0.20)):
        r = deck + 4 + j
        m = (XX >= x0 + 3 + j) & (XX <= x0 + LONG - 2) & (YY == r)
        out[m] = out[m] * (1 - w) + colours('de_hull', np.array(1.8)) * w
        m = (XX >= x0 + 49) & (XX <= x0 + 58) & (YY == r) & (j > 0)
        out[m] = out[m] * 0.75 + colours('de_steel', np.array(7.0)) * 0.25
    for j, a, b, w in ((3, 0, 12, 0.75), (4, 2, 18, 0.45), (2, 1, 5, 0.45)):
        for u in range(a, b):
            x = x0 + LONG + u
            if 0 <= x < N and pvn(np.array((x + 2 * p) / 4.0), np.array(j * 2.0), 16, 93) > 0.22 + 0.5 * u / b:
                k = w * (1 - u / (b + 3.0))
                out[deck + j, x] = out[deck + j, x] * (1 - k) + colours('de_foam', np.array(8.0)) * k
    return out


# ---- the barge

LONG = 62


def barge(T, art, p, x0, y):
    """An invented river barge laden low, bound downstream: a raised bow, a long run of hatch covers, washing on a line, somebody on deck, a white cabin with the wheelhouse on it. y: the row of its rail."""
    B = lambda a, b, c, d: box(x0 + a, y + b, x0 + c, y + d)
    for r, a, c in ((0, 0, 61), (1, 1, 61), (2, 2, 61), (3, 3, 60)):
        T.put(B(a, r, c, r), 'de_hull', 3.6 if r < 3 else 2.6)
    T.put(B(3, 3, 60, 3), 'de_trim', 2.0)
    T.put(B(0, 0, 61, 0), 'de_hull', 7.6)
    T.put(B(0, -1, 7, 0), 'de_hull', 4.2)
    T.put(B(-1, -2, 6, -2), 'de_hull', 8.0)
    T.put(B(7, -1, 8, -1), 'de_hull', 8.0)
    T.put(B(3, -3, 4, -3), 'de_iron', 3.0)
    T.put(B(11, -2, 39, -1), 'de_steel', 5.2)
    T.put(B(11, -2, 39, -2), 'de_steel', 7.4)
    for i in range(17, 39, 6):
        T.put(B(i, -2, i, -1), 'de_steel', 4.4)
    T.put(B(58, -1, 61, -1), 'de_hull', 7.6)
    # washing on a line from the cabin to a short pole, and somebody pegging it out
    T.put(B(40, -5, 40, -1), 'de_iron', 3.6)
    T.put(B(40, -5, 48, -5), 'de_steel', 7.0)
    T.put(B(41, -4, 41, -3), 'de_paint_blue', 5.6)
    T.put(B(42, -4, 43, -4), 'de_cloth_teal', 6.4)
    T.put(B(42, -3, 42, -3), 'de_cloth_teal', 5.4)
    T.sprite(CREW[p // 3 % 2], x0 + 44, y - 1, CREW_INK)
    # cabin and wheelhouse
    T.put(B(49, -4, 59, -1), 'de_steel', 7.6)
    T.put(B(49, -5, 60, -5), 'de_hull', 5.6)
    T.put(B(51, -3, 52, -2), 'de_lamp', 6.2)
    T.put(B(57, -3, 58, -1), 'de_hull', 4.4)
    T.put(B(50, -9, 56, -6), 'de_steel', 8.4)
    T.put(B(50, -8, 56, -7), 'de_slate', 2.4)
    T.put(B(53, -8, 55, -7), 'de_lamp', 6.8)
    T.put(B(49, -10, 57, -10), 'de_slate', 4.6)


CREW = [['.hhh',
         '.ssh',
         'aYYy',
         '.YYy',
         '.pp.',
         '.p.p'],
        ['.hhh',
         'assh',
         'aYYy',
         '.YYy',
         '.pp.',
         '.p.p']]
CREW_INK = dict(h=('de_hair', 1.6), s=('de_skin', 5.0), a=('de_skin', 5.6), Y=('de_cloth_yellow', 6.0), y=('de_cloth_yellow', 4.0), p=('de_denim', 2.6))


# ---- the heron

BODY = ['......nw.BBB...',
        '......nwBBBBb..',
        '......nnbBBBBb.',
        '.......wnbbBBbd',
        '........wnbbbdd',
        '..........b..dd']
LEGS = ['..........l.m..',
        '..........l.m..',
        '..........l.m..',
        '..........l.m..',
        '..........l..m.',
        '.........ll.mm.']
UP = ['..........l.m..',
      '..........l.m..',
      '........ll..m..',
      '.......l....m..',
      '.......l.....m.',
      '............mm.']
TALL = ['....kkk........',
        '...wewwkk......',
        'YyywwwwLk......',
        '.....nw........',
        '.....nw........',
        '.....dw........',
        '.....dw........',
        '.....nnw.......',
        '......nw.......']
HERON = {
    'rest': ['.....kkk.......',
             '....wewwkk.....',
             '.Yyywwww..k....',
             '......nw.......',
             '.......nw......',
             '.......dw......',
             '......dnw......'] + BODY + LEGS,
    'tall': TALL + BODY + LEGS,
    'lift': TALL + BODY + UP,
    # shaking itself out: neck drawn in, every feather on end
    'shake': ['......kkk......',
              '.....wewwkk....',
              '..Yyywwwwnk....',
              '......nnwBBB...',
              '.....nwnBBBBBb.',
              '....nwnBbBBBBBb',
              '.....nwbBBbBBBb',
              '.....nnwbBBbBbd',
              '......nwnbbBbbd',
              '.......nwnbbbdd',
              '.........b.b.dd'] + LEGS,
    'shook': ['.....kkk.......',
              '....wewwkk.....',
              '.Yyywwwwnk.....',
              '.....nnwBB.....',
              '....nwnBBBBB...',
              '.....nwBBBBBBb.',
              '....nwnbBBbBBBb',
              '.....nwbbBBBBbd',
              '.....nnwbbBBbbd',
              '......nwnbbbbdd',
              '.........b.b.dd'] + LEGS,
    # looking down into the shallows
    'peer': ['......kkkk.....',
             '.....weww.k....',
             '....ywwww......',
             '...yy..nw......',
             '..Y....dw......',
             '......dnw......'] + BODY + LEGS,
}
HINK = dict(k=('de_heron', 0.8), e=('de_heron', 0.2), w=('de_heron', 9.2), n=('de_heron', 7.2), L=('de_heron', 7.2), y=('de_paint_yellow', 5.2), Y=('de_paint_yellow', 3.8), B=('de_heron', 5.8), b=('de_heron', 4.4),
            d=('de_heron', 1.8), l=('de_bark', 6.8), m=('de_bark', 4.8))
STORY = ['rest'] * 4 + ['tall'] * 6 + ['lift'] * 4 + ['tall'] * 4 + ['shake', 'shook', 'shake', 'shook'] + ['rest'] * 4 + ['peer'] * 4 + ['rest'] * 2


def lap(p):
    """How far the barge's wash stands up on the heron's stone, 0..1: two pushes, the second weaker."""
    return max(swell(p, 8, 10, 10.5, 13), 0.6 * swell(p, 12, 14, 14.5, 17))


def stone(out, art, p):
    """The heron's stone in the shallows: a flat slab of slate with a wet foot. The wash climbs it, breaks white along its edge and runs off again."""
    ox, fy = PLAN[art]['heron']
    cx = ox + 11
    T = Tones()
    wide = np.interp(YY, [fy + 1, fy + 2, fy + 3, fy + 4], [5.2, 6.8, 7.8, 7.4])
    on = (np.abs(XX - cx - 0.3 * (YY - fy)) < wide + 0.8 * (vn(YY, 0 * YY, 1.0, 97) - 0.5)) & (YY > fy) & (YY <= fy + 4)
    g = vn(XX / 2.4, YY, 1.0, 95) - 0.5
    T.put(on, 'de_slate', whole(3.4 + 1.6 * g, 2))
    T.put(on & (YY == fy + 1), 'de_slate', whole(6.4 + 1.6 * g, 2))
    T.lay(out)
    w = lap(p)
    ring = shifted(on, -1, 0) | shifted(on, 1, 0)
    ring &= ~on & (YY > fy + 2)
    out[ring] = out[ring] * (0.7 - 0.4 * w) + colours('de_foam', np.array(7.0)) * (0.3 + 0.4 * w)
    if w > 0:
        rim = fy + 4 - np.round(2.6 * w - 0.9 * np.abs(XX - cx) / 7.0 * w)      # the water's edge as it climbs
        up = on & (YY >= rim)
        out[up] = out[up] * (1 - 0.8 * w) + colours('de_rhine', np.array(5.6)) * 0.8 * w
        up = on & (YY == rim) & (vn(XX / 1.7, YY, 1.0, 98) > 0.42)
        out[up] = out[up] * (1 - 0.8 * w) + colours('de_foam', np.array(7.6)) * 0.8 * w


# ---- for the rest of the series: seen only in the still scenes of ramps-scene.png, not used in this picture

def snowfield(T, on, seed=1, light=1.0, turn=1):
    """Snow over the mask `on`: a few broad swells, cream where they face the sun (turn: 1 from the right, -1 from the left), blue behind them, lilac between. light 0: all in shade."""
    a = vn(XX / 15.0, YY / 5.0, 1.0, seed)
    b = vn((XX + 2.0 * turn) / 15.0, (YY - 0.6) / 5.0, 1.0, seed)
    face = np.clip((a - b) * 9.0, -1, 1)
    T.put(on, 'de_snow', whole(4.4 + light * (2.2 + 1.7 * face) + (1 - light) * 0.7 * face, 2))


def spruce(T, x, foot, tall, snow=0.7, turn=1, seed=0):
    """A narrow spruce `tall` rows high with drooping loads of snow: unlike tiers, a dark ragged underside to each, left and right a row apart, the tip bowed."""
    k = max(3, int(tall / 4.2))
    half = tall * 0.21
    T.put((np.abs(XX - x) < 0.62 * half * np.clip((YY - foot + tall) / tall, 0, 1) + 0.3) & (YY > foot - tall) & (YY < foot - 1), 'de_spruce', 1.6)
    for i in range(k):
        t = (i + 1.0) / k
        y0 = foot - tall + tall * (i + 0.15) / k
        for side in (-1, 1):
            w = half * t ** 0.8 * (0.78 + 0.44 * float(_hash(i, side, seed)))
            y = y0 + (side > 0)
            for d in range(int(round(w)) + 1):
                r = y + 0.55 * d + tall / k * 0.35
                T.dot(x + side * d, r + 1, 'de_spruce', 2.2)
                T.dot(x + side * d, r + 2, 'de_spruce', 1.4 if d % 2 else 2.8)
                T.dot(x + side * d, r, 'de_snow' if d < w * (0.4 + 0.7 * snow) and snow > 0 else 'de_spruce', (7.6 if side == turn else 4.4) if snow > 0 else 4.0)
    T.dot(x, foot - tall, 'de_snow' if snow > 0 else 'de_spruce', 6.4 if snow > 0 else 4.0)
    for y in range(int(foot - tall * 0.16), int(foot) + 1):
        T.dot(x, y, 'de_bark', 2.0)


def rock_wall(T, on, name, step, seed=1, tilt=0.5, ledges=None):
    """A rock face over the mask `on`: a few large leaning masses in three or four tones, a dark joint between some, a lit edge at the right of each; ledges: a ramp to lie on its few shelves."""
    u = XX + tilt * YY + 5.0 * (vn(XX, YY, 13.0, seed) - 0.5)
    k = np.floor(u / 7.0)
    part = u / 7.0 - k
    tone = 2.6 * (_hash(k, np.floor((YY + 6 * _hash(k, 0 * k, seed)) / 11.0), seed) - 0.5)
    s = step + tone + 1.2 * (vn(XX / 2.2, YY / 4.0, 1.0, seed + 3) - 0.5) + 0.9 * (part > 0.80) - 1.9 * (part < 0.13)
    T.put(on, name, whole(s, 2))
    if ledges:
        shelf = on & ((YY + 9 * _hash(k, 0 * k, seed + 5)) % 13.0 < 1.4) & (part > 0.2) & (part < 0.2 + 0.75 * _hash(k, 0 * k + 1, seed))
        T.put(shelf, ledges, 5.4)


def icicles(T, line, a, b, seed=1, longest=14):
    """Icicles from the edge `line(x)` between columns a and b: clusters of unlike lengths that run together at the root, never an even row of teeth."""
    for x in range(a, b + 1):
        n = longest * float(vn(np.array(x / 3.1), np.array(0.0), 1.0, seed)) ** 2.2 * (0.55 + 0.6 * float(_hash(x, 1, seed)))
        for j in range(int(n)):
            T.dot(x, float(line(x)) + j, 'de_ice', 7.4 - 3.4 * j / max(n, 1) + 0.8 * (x % 3 == 0))


def boards(T, on, name, step, pitch=6, seed=1, level=False):
    """Planks over the mask `on`, upright or level: each its own tone, a dark seam of one pixel, a little grain along them."""
    a, b = (YY, XX) if level else (XX, YY)
    k = np.floor(a / pitch)
    T.put(on, name, whole(step + 1.2 * (_hash(k, 0 * k, seed) - 0.5) + 0.9 * (vn(a / 1.2, b / 9.0, 1.0, seed) - 0.5) - 1.5 * (a % pitch < 1), 2))


def warehouse(T, x0, x1, eave, foot, name='de_brick', step=4.0, lit=(), seed=1):
    """A brick warehouse straight out of the water: a stepped gable, a bay of loading doors under a hoist off its middle, narrow windows; `lit`: the (column, floor) of windows with a lamp on."""
    on = box(x0, eave, x1, foot)
    c = (x0 + x1) // 2
    for i in range((x1 - x0) // 4 + 1):
        on |= box(x0 + 2 * i, eave - 2 * i - 2, x1 - 2 * i, eave - 2 * i)
    T.put(on, name, whole(step + 1.0 * (vn(XX / 2.6, YY / 1.2, 1.0, seed) - 0.5) - 0.9 * (XX == x0), 2))
    T.put(on & (YY == foot), 'de_sandstone', 2.6)
    bay = c - 1 + seed % 2
    for f, y in enumerate(range(eave + 1, foot - 4, 6)):
        T.put(box(x0, y + 4, x1, y + 4) & on, name, step + 0.9)
        for i, x in enumerate(range(x0 + 2, x1 - 1, 3)):
            if bay - 1 <= x <= bay + 2:
                continue
            on_ = (i, f) in lit
            T.put(box(x, y, x, y + 2), 'de_lamp' if on_ else 'de_slate', 6.6 if on_ else 1.6)
        T.put(box(bay, y, bay + 1, y + 3), 'de_copper' if f % 2 else 'de_timber', 2.6)


def fog(T, rows, seed=1, step=6.6, name='de_mist', banks=5):
    """A sea of fog below the row `rows` (a number or an array by column): banks one behind another, wider and deeper toward us, each a line of unlike billows, pale on its back and sinking into blue before the next."""
    y, gap = rows, 3.0
    for k in range(banks):
        w = 5.0 + 2.6 * k
        top = y - (1.2 + 0.9 * k) * (2.2 * np.abs(vn(XX / w + 9 * k, 0 * XX, 1.0, seed + k) - 0.5) + 0.5 * vn(XX / 2.0, 0 * XX, 1.0, seed + 20 + k))
        d = YY - np.round(top)
        T.put(d >= 0, name, whole(step + 1.1 - 0.30 * k - np.clip(d, 0, gap + 4) * (2.6 / (gap + 4)) + 0.9 * (vn(XX / 6.0, YY / 2.6, 1.0, seed + 40 + k) - 0.5), 4))
        y, gap = y + gap, gap * 1.45


def scene(art, p=0):
    P = PLAN[art]
    s = dim(p)
    back, near = layers(art, s)
    bim, nim = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    back.lay(bim)
    near.lay(nim)
    non = near.step >= 0
    out = river(art, p, bim, (nim, non), s)
    dry = YY < P['far']
    out[dry] = bim[dry]
    out[non] = nim[non]
    T = Tones()
    barge(T, art, p, barge_x(art, p), P['barge'][0])
    T.lay(out)
    T = Tones()
    stone(out, art, p)
    T.sprite(HERON[STORY[p]], *P['heron'], HINK)
    T.lay(out)
    return out


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('de_day', i / 10))) for t in TEXT for i in range(20, 101)) >= 4.55
    assert min(pk.contrast(rgb(t), rgb(pk.shade('de_dusk', i / 10))) for t in TEXT_LIGHT for i in range(0, 51)) >= 4.55
    skies = {'rhine afternoon': [(y, pk.shade('de_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
