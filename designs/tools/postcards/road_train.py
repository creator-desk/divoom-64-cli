"""road-train: a truck with three trailers crosses red outback country just after sunset, its dust lit from behind, and galahs lift off the fence; Australia, the fourth design, on a 64x64 LED panel.

The picture. We stand by a wire fence and look west-south-west over flat red ground to a far, low, broken line of hills and a few mulga. The sun has just gone down at the left of the middle, so everything on the ground is in shade, plum and rust, and the sky runs from plum to orange.
An unsealed track crosses the panel and comes a little nearer towards the left. On it runs a road train: a blue bonneted prime mover with a bull bar, an upright exhaust and one lamp, then three trailers that differ (a green tarpaulin, a steel stock crate with slats, a red canvas over a load that stands
higher in front), each on road wheels in unlike groups with a mudflap behind, joined by drawbars. At the right stands a steel wind pump on one evenly tapering tower with level bars, and left of it, clear of its feet, its tank and a trough. Galahs sit on the top wire, and one hangs under it by its feet.

The story, once a loop (48 frames at 200 ms, on the shared beat of three frames, 32 poses). The road train goes by from right to left. Its dust stands up behind it, drifts and thins. One galah after another opens its wings, goes up over the dust and flies a round, small on the far side; the one that hangs does not
let go, it only swings with a wing out. The dust sinks, the birds drop back beside it one by one, a neighbour bends down to look at it, one bird looks round at a hum, and the crests go up.

How the loop closes. The truck leaves the picture whole at the left. Ten poses before the end of the loop another truck of the same line comes in at the right; road trains of one haulier often follow each other. Nothing is seen to drive back. Each bird lands on the place it left. All shapes in the dust depend only on
the time since the wheels passed that column, and the old dust is gone before the next truck comes, so nothing in it can jump at the join. The wind pump turns a third of a turn, and its three duller blades stand a third apart.

The dust. Fine dust with the light behind it is brightest where it is thin, so its top edge is pale gold and its depth is rose. It rises fast behind the wheels, then slowly, and lies in long level streaks; between the trailers it stands in their shade.

The face. The same place with the horizon three rows lower; the sky behind the clock and date is plain, the light text pair stands on plum, and no bird and no dust rises above row 28 between columns 10 and 54. The wind pump stands at the right edge.

Facts, from written sources. A triple road train may be 53.5 m long and 4.3 m high (4.6 m for some stock crates); three trailers follow one prime mover, with dollies between. Steel wind pumps in this country have wheels of 1.8 to 4.3 m on towers of 6 to 18 m. A galah is about 35 cm long, grey above, rose below and on the
face, with a short pale crest that it raises when alarmed; galahs often hang upside down from wires in play. The place is not a named one.

Scale. The truck stands about 150 m off and is 9 to 11 rows high, close to 2 px a metre; its length of 56 px is about half of what a true side view would give, because it comes towards us at a slant. The wind pump is nearer, about 3 px a metre. The fence is about 10 m from us: a galah is 11 rows from crest to wire.

Set here: the ramps au_litdust, au_redshade and au_galahgrey; the helpers `dust`, `spray`, `truck`, `mill`, `bird` and `steady`, which lets a wing give way where it and the truck would make a pixel blink. The au_* ramps, the text pair and the small helpers are the opener's (kangaroo_beach.py).
"""
import os
import sys
from itertools import combinations

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'road-train'
FRAMES, SPEED = 48, 200
META = {"title": "Road Train", "category": "nature",
        "description": "Sunset on red outback country: a truck with three trailers rolls by with a mile of lit dust behind it, and the galahs lift off the fence, all but one that hangs upside down from the wire and will not let go. "
                       "#australia #outback #pixelart"}
# the series' light text pair, for the plum top of a sunset
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    'au_sunset': pk.make_ramp(['#28174A', '#56265E', '#9C3A62', '#DE5E4C', '#F99A4C', '#FFDE92']),
    'au_harbour': pk.make_ramp(['#0E2144', '#1C4066', '#3A6A88', '#7C98A0', '#D2BE9C', '#FFEAB8']),
    'au_redearth': pk.make_ramp(['#341636', '#682838', '#A23E30', '#CE6034', '#EE9250', '#FFCE8E']),
    'au_drygrass': pk.make_ramp(['#3A2C3C', '#6C5442', '#A6854C', '#D4B264', '#F0D690', '#FEF2C8']),
    'au_headland': pk.make_ramp(['#141A38', '#232C4A', '#38465A', '#5A6A64', '#969672', '#E0CC94']),
    'au_timber': pk.make_ramp(['#1E1628', '#3E2C36', '#6A4A40', '#9A7054', '#CAA076', '#F0D4A6']),
    'au_oldboard': pk.make_ramp(['#22202E', '#423E48', '#6C6866', '#989286', '#C6BEAA', '#F2EAD2']),
    'au_iron': pk.make_ramp(['#1E2438', '#3E485A', '#6C7880', '#9CA4A0', '#CECAB6', '#F8EED2']),
    'au_asphalt': pk.make_ramp(['#14182E', '#2A2E46', '#484C5E', '#72727C', '#A8A09A', '#DECFB8']),
    'au_glass': pk.make_ramp(['#101C36', '#22385A', '#426484', '#749AB0', '#B2CCCE', '#ECF4EA']),
    'au_lamp': pk.make_ramp(['#381A36', '#7A3638', '#C26C34', '#F2A648', '#FFD684', '#FFF5D6']),
    'au_paint_red': pk.make_ramp(['#340E2E', '#6E1A34', '#AC2E34', '#DC5040', '#F69470', '#FFD8B8']),
    'au_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'au_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'au_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'au_galah': pk.make_ramp(['#4A1E44', '#8C3658', '#CC5C74', '#EC8C92', '#FBBEB4', '#FFEADC']),
    # ---- this design's own
    'au_litdust': pk.make_ramp(['#5A3354', '#8C5264', '#BE7E72', '#E4AC86', '#F8D6A2', '#FFF1D0']),      # dust with the sunset behind it: rose in its shade, pale gold where it is thin
    'au_redshade': pk.make_ramp(['#24132F', '#451F3A', '#74303C', '#A34A40', '#CC6E4C', '#F0A268']),     # red earth after the sun has gone: plum to rust
    'au_galahgrey': pk.make_ramp(['#2C2A44', '#4C4C64', '#747888', '#9CA2A8', '#C6C8C2', '#EEEAD8']),    # a galah's back and wings
})
FINE = ('au_sunset', 'au_harbour', 'au_litdust')                    # quarter steps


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


# ---- the galahs, drawn facing left. c crest and cap, l rose turned to the light, p rose, P rose in shade, w pale grey rump and wing edge, g grey back, G dark wing and tail, b beak, e eye, f foot

SIT = ['...cc....',
       '..cccc...',
       '.lppppp..',
       '.bpeppp..',
       '.b.pppgg.',
       '..lppgggg',
       '..lppggGg',
       '..lpgggGw',
       '..lpggGGw',
       '...pPgGGw',
       '....f.fGG',
       '.......GG',
       '.......GG']
UP = ['.....cc..',                                    # alert, its crest raised
      '....ccc..',
      '..cccc...'] + SIT[2:]
BACK = ['.....cc..',                                  # looking over its shoulder
        '....cccc.',
        '...pppppl',
        '...pppepb',
        '...pppp.b',
        '..pppgggg'] + SIT[6:]
DOWN = ['.........',                                   # bending down to look under the wire
        '.........',
        '.........',
        '....pggg.',
        '..ppggggg',
        '.pppgggGg',
        '.pppggGGw',
        'ccpeppGGw',
        'cppppPpGw',
        '.bpp...Gw',
        '.b..f.fGG',
        '.......GG',
        '.......GG']
PREEN = ['.........',                                  # its beak in its breast feathers
         '...ccc...',
         '..cccpp..',
         '..pepppp.',
         '..pppppgg',
         '..bbppggg',
         '..bppggGg',
         '..lpgggGw',
         '..lpggGGw',
         '...pPgGGw',
         '....f.fGG',
         '.......GG',
         '.......GG']
HANG = ['......GG..',                              # upside down: its feet hold the wire on row 2 and its tail stands up behind
        '......GG..',
        '....f.fG..',
        '...PpgGGw.',
        '..lppgGGw.',
        '..lppggGg.',
        '..lppgggg.',
        '..lpppgg..',
        '...pppp...',
        '..bpeppp..',
        '..b.pppp..',
        '....cccc..',
        '....cc....']
HANGL = ['.......GG...',                              # swung to the left, a wing out behind it
         '......GG....',
         '....f.fG....',
         '...PpgGw....',
         '..lppgGg....',
         '.lppggggg...',
         '.lpppggggGG.',
         '.ppppggGGG..',
         'bpepp.GG....',
         'b.pppp......',
         '..cccc......',
         '..cc........']
HANGR = ['......GG...',                               # swung to the right, the wing on this side out: rose beneath
         '......GG...',
         '.....f.fG..',
         '.....PpgGw.',
         '.....lppgGw',
         'GG...lppggG',
         '.GGlplppggg',
         '..GGpppppgg',
         '....Gpppppp',
         '.....bpeppp',
         '.....b.pppp',
         '.......cccc',
         '.......cc..']
FLY = {                                                # flying to the left, near
    'up': ['.......GG....',
           '......GGg....',
           '......Ggpw...',
           '.....GGgpp...',
           '.....Ggpp....',
           '.cc..ggppl...',
           'cppppgppp....',
           'bpepppppgg...',
           '.bpppppppggw.',
           '...lppppPPgGG',
           '.....PP....GG'],
    'mid': ['........GGG..',
            '.cc...ggGG...',
            'cppppgggG....',
            'bpeppgggg....',
            '.bppppppggw..',
            '...lppppPgwGG',
            '.....PP....GG'],
    'low': ['.cc..........',
            'cppppggg.....',
            'bpepppgggggw.',
            '.bppppgggg.GG',
            '...lppggg..GG',
            '....pggg.....',
            '....pgG......',
            '....GG.......',
            '....G........']}
FAR = {                                                # the same, farther off
    'up': ['....GG..',
           '...GGp..',
           '...gpp..',
           'cpgppg..',
           'bppppgw.',
           '..PPp.GG'],
    'mid': ['cp.gGG..',
            'bppgggG.',
            '..pppggw',
            '...PP.GG'],
    'low': ['cpgg....',
            'bppgggww',
            '..pgg.GG',
            '..pG....',
            '..G.....']}
TINY = {'up': ['..G.', '.gp.', 'pppg'], 'mid': ['.gG.', 'pppg'], 'low': ['ppgg', '.pG.']}

# spinifex: y straw tips, o needles, d dark foot
TUFT = [['..y...y.y..',
         'y..y.yy.y.y',
         '.yyoyyoyyy.',
         'yoyooyooyoy',
         '.odooodoodo'],
        ['.y..y..',
         '..yy.y.',
         'yoyoyoy',
         '.odoodo'],
        ['...y..',
         'y.yy.y',
         '.yoyo.',
         '.dodo.'],
        ['y.y', 'oyo']]

# ---- the truck, drawn driving to the left. H paint in the light, R paint, r paint in shade, g glass, G glass with the sky in it, b chrome, B dull steel, L lamp, o marker lamp, k dark under the frame, w tyre, h wheel's middle, m mudflap

CAB = ['.........b....',
       '....HHHHHbHH..',
       '...oRRRRRbRR..',
       '...GggRgRbRR..',
       '...GggRgRbRr..',
       'bHHHRRRRRbRr..',
       'bRRRRRRRRbRrkk',
       'bLRRRRrrrbrrkk',
       'bBrwwwrBBrkkkk',
       'b.kwhwkBB.ww.w',
       '...www....ww.w']
# each trailer: its body's rows, over the same frame and wheels
LOAD = [['tHHHHHHHHHHH',                              # a tarpaulin over a load, its ropes at unlike distances
         'tTTTTuTTTTTu',
         'tTTTTuTTTTTu',
         'tTTTuTTTTTuT',
         'tTTTuTTTTTuT',
         'tuuuuuuuuuuu'],
        ['BHHHHHHHHHHH',                              # a stock crate: slats, and dark between them; its bars stand three columns apart, half as far as it moves in a pose
         'BSSBSSBSSBSS',
         'Bsssssssssss',
         'BSSBSSBSSBSS',
         'Bsssssssssss',
         'BSSBSSBSSBSS'],
        ['..HHHHH.....',                              # a load that stands higher in front, under canvas
         'tHCCCCCHHHHH',
         'tCCCcCCCCcCC',
         'tCCCcCCCCcCC',
         'tCCcCCCCcCCC',
         'tccccccccccc']]
FRAME = ['kkkkkkkkkkkkm',
         'ww....ww.ww.m',
         'ww....ww.ww..']


# ---- the plan of each version: rows and columns on the panel

# hor: the ground's first row; sky: (row, step) stops on au_sunset; sun: the column where the sun went down; road: the row under the wheels at the left edge and at the right;
# mill: (column and row of the hub, radius, row of the feet, half the width between them); wire: the top wire's row at the left and right edge; high: how high the dust stands
PLAN = {
    True: dict(hor=33, sky=[(0, 0.6), (12, 2.2), (21, 4.4), (28, 6.6), (33, 8.4)], sun=20, road=(40.8, 39.6), mill=(56, 13, 6.4, 43, 4), wire=(53.0, 51.6), high=23),
    False: dict(hor=36, sky=[(0, 0.4), (13, 1.8), (25, 3.6), (30, 6.0), (36, 8.4)], sun=20, road=(43.6, 42.4), mill=(59, 23, 4.6, 46, 4), wire=(53.0, 52.0), high=14),
}

TANK = {True: (41, 8, 4, 46), False: (41, 8, 4, 48)}                       # its left column, width, height, foot


def sky(T, art):
    P = PLAN[art]
    glow = np.exp(-(((XX - P['sun']) / 20.0) ** 2 + ((YY - P['hor']) / 8.0) ** 2))
    st = sky_steps(P['sky'], YY) + 1.4 * glow
    T.put(YY < P['hor'], 'au_sunset', whole(st, 4))
    for i, (x, y, a, b) in enumerate(CLOUDS if art else LOW):              # long drifts, lit from below
        u = (XX - x) / a
        thick = b * np.sqrt(np.clip(1 - u * u, 0, 1)) * (0.5 + 1.0 * vn(XX / 3.4, 0 * XX, 1.0, 40 + i))
        on = (np.abs(YY - y) < thick) & (YY < P['hor'])
        under = on & ~shifted(on, 0, -1)
        T.put(on, 'au_sunset', whole(st + 0.8, 4))
        T.put(under, 'au_sunset', whole(np.minimum(st + 2.0, 8.6), 4))


CLOUDS = [(18, 4.6, 14, 1.6), (40, 8.4, 9, 1.1), (6, 12.6, 9, 1.0), (30, 16.4, 11, 1.0), (10, 21.4, 7, 0.7)]
LOW = [(20, 28.6, 9, 0.7), (40, 31.4, 7, 0.6)]


def road_row(art, x):
    """The row under a wheel at column x: the road comes a little towards us from right to left."""
    a, b = PLAN[art]['road']
    return a + (b - a) * x / 63.0


SCRUB = {True: [(18, 63, 0), (52, 63, 2), (0, 61, 1)],
         False: [(17, 63, 0), (51, 62, 1)]}        # hummocks of spinifex: left column, foot, drawing
TUSSOCK = {'y': ('au_drygrass', 4.4), 'o': ('au_drygrass', 2.8), 'd': ('au_drygrass', 1.2)}


def land(T, art):
    """Flat red country: a far broken line of low hills, a thin dark line of mulga, the road, and the plain in the shade that follows the sun."""
    P = PLAN[art]
    h = P['hor']
    far = curve([(-1, h - 0.6), (6, h - 1.6), (13, h - 0.9), (27, h - 0.4), (36, h - 1.4), (41, h - 2.2), (45, h - 2.6), (50, h - 1.8), (58, h - 1.6), (65, h - 0.8)], XX)
    T.put((YY + 0.5 > far) & (YY < h), 'au_sunset', 3.4)
    d = np.maximum(YY - h, 0.0)
    n = vn(XX / (4.0 + 0.5 * d), YY / 1.3, 1.0, 21) - 0.5
    T.put(YY >= h, 'au_redshade', whole(5.8 - 0.95 * np.sqrt(d) + 0.0016 * d ** 2 + 1.5 * n, 2))
    # mulga, far off: small dark crowns of unlike size, no two groups alike
    for x, w, up in ((7, 6, 1), (12, 3, 1), (33, 5, 1), (37, 3, 1), (46, 7, 1), (48, 4, 2)):
        on = (np.abs(XX - x) <= w / 2.0) & (YY >= h - up + (np.abs(XX - x) > w / 2.0 - 1.1)) & (YY <= h)
        T.put(on, 'au_headland', whole(1.6 + 1.2 * (YY < h - up + 1), 2))
    r = road_row(art, XX)
    on = (YY > r - 1.6) & (YY < r + 1.4)
    T.put(on, 'au_redearth', whole(6.4 - 0.8 * (YY - r) + 1.0 * (vn(XX / 5.0, YY, 1.0, 8) - 0.5), 2))
    T.put((YY >= r + 1.4) & (YY < r + 2.4) & (vn(XX / 4.0, 0 * XX, 1.0, 12) > 0.35), 'au_redshade', 2.0)
    for x, foot, i in SCRUB[art]:
        T.put(box(x + 1, foot + 1, x + len(TUFT[i][0]) - 1, foot + 1), 'au_redshade', 1.2)
        T.sprite(TUFT[i], x, foot, TUSSOCK)


# ---- the windmill and its tank

def turned(p):
    """How far the wheel has turned, in turns: a third of a turn a loop, a little faster while the truck's wind goes by."""
    v = np.array([1.0 + 0.8 * np.exp(-((((q + 12) % BEATS) - 14) / 6.0) ** 2) for q in range(BEATS)])
    return float(v[:p].sum() / v.sum()) / 3.0


def mill(T, art, p):
    """A steel wind pump: a full round disc of narrow blades in the last light that run in to a small pale hub, a thin darker ring that ties them, three duller blades that show it turning, a tail vane, and one tower, the same on both sides of the wheel's axis."""
    cx, cy, r, foot, half = PLAN[art]['mill']
    top = int(cy + r) + 1
    bay = (foot + 1 - top) / half                                          # each bay is one column wider on both sides than the one above it
    out = lambda y: 1 + min(half - 1, int((y - top) / bay))                # noqa: E731
    for y in range(int(cy), foot + 1):
        w = out(max(y, top))
        if y >= top and w < half and out(y + 1) > w:                       # a level bar at the foot of each bay, above the row where both legs step out
            for x in range(cx - w + 1, cx + w):
                T.dot(x, y, 'au_iron', 2.4)
        T.dot(cx - w, y, 'au_iron', 4.0)
        T.dot(cx + w, y, 'au_iron', 4.0)
    # the vane: a boom and a slanting plate, behind the wheel
    x0 = int(round(cx - r - (5 if art else 4)))
    for x in range(x0, cx):
        T.dot(x, cy, 'au_iron', 2.6)
    for i in range(4 if art else 3):
        for y in range(-2 + (i > 1), 3 - (i > 0)):
            T.dot(x0 + i, cy + y, 'au_iron', 5.6 - 1.4 * (y > 0))
    dist, a = np.hypot((XX - cx) / 0.94, YY - cy), np.arctan2(YY - cy, (XX - cx) / 0.94) / (2 * np.pi)
    count = 24 if art else 18
    on = dist < r + 0.2
    b = (a - turned(p)) % 1.0
    st = 6.4 - 0.13 * (XX - cx) + 0.10 * (YY - cy)
    if art:
        st = st + 0.9 * (np.floor(b * count) % 2 - 0.5) * (dist > 1.9)
    dull = (((b * 3) % 1.0) < 0.17) & (dist > 1.9)
    ring = np.abs(dist - r * 0.5) < (0.5 if art else 0.42)
    T.put(on, 'au_iron', whole(st - 1.6 * dull - (1.5 if art else 1.1) * ring, 2))
    T.put((np.abs(XX - cx) <= 1) & (np.abs(YY - cy) <= 1), 'au_iron', 4.8)
    T.dot(cx, cy, 'au_iron', 7.2)


def tank(T, art):
    """A squat tank of corrugated iron on the ground, left of the tower and nearer to us, and the trough it fills, with the sky in its water."""
    x0, w, h, foot = TANK[art]
    on = box(x0, foot - h, x0 + w - 1, foot)
    T.put(on, 'au_iron', whole(5.4 - 0.55 * (XX - x0) + 0.0 * YY - 0.8 * ((YY - foot) % 2 == 0), 2))
    T.put(box(x0, foot - h, x0 + w - 1, foot - h), 'au_iron', 6.8)
    T.put(box(x0 - 1, foot + 1, x0 + w, foot + 1), 'au_redshade', 1.0)
    T.put(box(x0 - 7, foot, x0 - 2, foot + 1), 'au_iron', 2.6)
    T.put(box(x0 - 7, foot - 1, x0 - 2, foot - 1), 'au_harbour', 7.0)


# ---- the road train

STRIDE = 6                                                                 # columns a pose
START = 1                                                                  # the column of its bull bar in frame 0
PAINT = {'H': ('au_paint_blue', 6.0), 'R': ('au_paint_blue', 4.4), 'r': ('au_paint_blue', 2.8), 'g': ('au_glass', 2.6), 'G': ('au_glass', 5.8), 'b': ('au_iron', 5.6), 'B': ('au_iron', 3.4), 'L': ('au_lamp', 9.4), 'o': ('au_lamp', 6.4),
         'k': ('au_asphalt', 0.8), 'w': ('au_asphalt', 0.6), 'm': ('au_iron', 4.0), 'h': ('au_iron', 4.0),
         't': ('au_paint_green', 1.4), 'T': ('au_paint_green', 3.6), 'u': ('au_paint_green', 2.6), 'S': ('au_timber', 1.8), 's': ('au_iron', 4.6), 'C': ('au_paint_red', 3.4), 'c': ('au_paint_red', 2.4)}
TOPS = [('au_paint_green', 5.6), ('au_iron', 6.8), ('au_paint_red', 5.0)]
UNIT = 14                                                                  # columns from one trailer's front to the next


def nose(k):
    """The column of the bull bar in frame k. The first truck drives out at the left; the next one of the same line comes in at the right, so it is never seen to come back."""
    p = beat(k % FRAMES)
    return START - STRIDE * p if p < 16 else START + STRIDE * (BEATS - p)


def truck(T, art, k):
    x = nose(k)
    row = lambda c: int(round(road_row(art, min(max(c, -8), 72))))          # noqa: E731
    for i in (2, 1, 0):
        x0 = x + 14 + i * UNIT
        foot = row(x0 + 6)
        T.put(box(x0, foot + 1, x0 + 12, foot + 1), 'au_redshade', 1.0)
        T.sprite(FRAME, x0, foot, PAINT)
        body = LOAD[i]
        T.sprite(body, x0, foot - 3, {**PAINT, 'H': TOPS[i], 't': {0: PAINT['t'], 1: PAINT['B'], 2: ('au_paint_red', 1.2)}[i]})
        T.dot(x0 - 1, foot - 1, 'au_asphalt', 0.8)                          # the drawbar
        T.dot(x0 - 2, foot - 1, 'au_asphalt', 0.8)
    foot = row(x + 6)
    T.put(box(x, foot + 1, x + 13, foot + 1), 'au_redshade', 1.0)
    T.sprite(CAB, x, foot, PAINT)


def dust(im, art, k):
    """The dust the truck leaves standing: at each column as old as the time since the first trailer's wheels passed there. It rises fast, then slowly, leans away from the road, breaks up and thins to nothing. Lit from behind: pale gold along its thin top, rose in its depth."""
    P = PLAN[art]
    p = beat(k)
    for lead in (START - STRIDE * p, START + STRIDE * (BEATS - p)):        # the truck that has gone by, and the one that comes
        age = (XX - (lead + 16)) * 1.5 / STRIDE                            # frames since the wheels passed this column: all the dust's shapes follow this age, so it closes with the loop
        base = road_row(art, XX) + 1.0
        a = np.maximum(age, 0.0)
        wide = P['high'] * (1.0 - np.exp(-a / 4.0)) * (0.68 + 0.40 * vn((XX - 0.35 * a) / 9.0, 0 * XX, 1.0, 84) + 0.26 * (vn((XX - 0.2 * a) / 2.6, a / 9.0, 1.0, 82) - 0.5))
        up = (base - YY)
        v = up / np.maximum(wide, 0.6)
        inside = (age > 0) & (up > -1.2) & (v < 1)
        body = vn((XX - 0.3 * a) / 7.5, (YY + 0.35 * a) / 2.8, 1.0, 83)
        thick = np.clip(1.15 - (a / 25.0) ** 1.5, 0, 1) * np.clip((1 - v) * 3.2, 0, 1) * np.clip(1.25 - 0.9 * (1 - body) * np.clip(a / 10.0, 0, 1.4), 0, 1)
        if not art:                                                        # nothing may change under the date
            thick = thick * np.where((XX >= 9) & (XX <= 54), np.clip((YY - 27.0) / 3.0, 0, 1), np.clip((YY - 23.0) / 3.0, 0, 1))
        glow = np.exp(-((XX - P['sun']) / 34.0) ** 2)
        step = 3.6 + 2.9 * np.clip(v, 0, 1) ** 1.2 + 1.3 * glow + 1.5 * (body - 0.5) + 0.05 * a
        al = np.where(inside, np.round(np.clip(thick, 0, 0.94) * 6) / 6, 0)[..., None]
        im[:] = im * (1 - al) + colours('au_litdust', whole(np.clip(step, 0, 9), 2)) * al


def spray(im, art, k, low=False):
    """Low fresh dust that streams from the wheels: behind the trailers, and, low, a thin veil at the wheels' foot."""
    x = nose(k)
    r = road_row(art, XX)
    n = vn((XX - x) / 2.6 + 0.0, YY / 1.2 + 0.0, 1.0, 91)
    along = np.clip((XX - x - 8) / 22.0, 0, 1)
    on = (XX > x + 9) & (XX < x + 14 + 3 * UNIT) & (YY > (r + 0.4 if low else r - 3.0 * along - 0.5)) & (YY < r + 2)
    if not low:                                                            # between the trailers the dust stands in their shade
        gap = (XX > x + 12) & (YY > r - 7 + 0.9 * np.maximum(XX - x - 12 - 3 * UNIT, 0)) & (YY <= r)
        dim = np.where(gap, 0.75 * np.clip((x + 19 + 3 * UNIT - XX) / 5.0, 0, 1), 0)[..., None]
        im[:] = im * (1 - dim) + colours('au_litdust', 2.8 + 0 * XX) * dim
    al = np.where(on, np.round(np.clip(0.25 + 0.9 * (n - 0.35) + 0.25 * along, 0, 0.6 if low else 0.8) * 5) / 5, 0)[..., None]
    im[:] = im * (1 - al) + colours('au_litdust', (4.4 if low else 3.2) + 0 * XX) * al


# ---- the fence and the galahs

LEG = {'c': ('au_galah', 8.6), 'l': ('au_galah', 6.4), 'p': ('au_galah', 4.8), 'P': ('au_galah', 3.2), 'w': ('au_galahgrey', 7.4), 'g': ('au_galahgrey', 5.4), 'G': ('au_galahgrey', 3.0), 'b': ('au_paint_cream', 6.4),
       'e': ('au_galahgrey', 0), 'f': ('au_galahgrey', 1.6)}
POSTS = {True: (30, 3), False: (30, 3)}


def wire_row(art, x, sag=1.0):
    a, b = PLAN[art]['wire']
    q = POSTS[art][0]
    left, right = q + 34.0, 52.0
    u = np.where(x < q, (q - x) / left, (x - q - 3) / right)
    return a + (b - a) * x / 63.0 + 1.6 * sag * np.clip(4 * u * (1 - u), 0, 1)


def fence(T, art, sag):
    q, w = POSTS[art]
    top = int(round(float(wire_row(art, q)))) - 3
    for dy, st in ((0, 3.2), (10, 1.8)):
        for x in range(N):
            T.dot(x, int(round(float(wire_row(art, x, sag)))) + dy, 'au_asphalt', st + 1.2)
    # a weathered post, split at the top, its wires in holes through it
    on = box(q, top, q + w - 1, 63) & ~((YY == top) & (XX == q + 2))
    T.put(on, 'au_oldboard', whole(4.6 - 1.3 * (XX - q) + 1.2 * (_hash(XX, YY // 5, 5) - 0.5), 2))


# each bird: its home column, the way it faces there (0 left, 1 right), the pose it leaves at, the pose it is back at, its own ring in the air (how far out, how high or low against the others), and how often it goes round
FLOCK = [(1, 0, 3, 12, 17, -3.5, 1), (11, 0, 7, 16, 25, 1.5, 1), (20, 0, 12, 18, 17, -1.5, 1), (47, 0, 0, 20, 15, -2.0, 1), (56, 0, 27, 22, 21, -2.0, 2)]
PHASE = (1, 0, 0, 2, 1, 1, 1)                                             # each bird, the one that hangs and the windmill keep their own time on the beat, so that few things move in one frame
HANGS = 37
SWING = {6: HANGL, 7: HANGL, 9: HANGR, 10: HANGR, 12: HANGL, 13: HANGL, 15: HANGR, 17: HANGL}
RING = {True: (31, 21.5, 6.5), False: (31, 31.2, 2.8)}                     # the flock's round over the dust: its middle, and half its height
ACTS = {(2, 22): BACK, (2, 23): BACK, (2, 24): BACK, (3, 20): DOWN, (3, 21): DOWN, (3, 22): DOWN, (3, 23): DOWN, (0, 16): PREEN, (0, 17): PREEN, (0, 18): PREEN, (1, 27): PREEN, (1, 28): PREEN, (1, 30): BACK, (1, 31): BACK, (1, 0): BACK, (1, 1): BACK, (1, 2): BACK}


def aloft(i, p):
    """How many poses ago bird i left the wire and how many until it is back; None while it sits."""
    a, b = FLOCK[i][2:4]
    gone = (p - a) % BEATS
    total = (b - a) % BEATS
    if gone >= total:
        return None
    return max(0, gone - 1), total - gone                                   # it holds its wings up for two poses before it goes


def bird(T, art, i, p, sag):
    x, right, _, _, wide, off, laps = FLOCK[i]
    foot = int(round(float(wire_row(art, x + 4, sag))))
    fly = aloft(i, p)
    if fly is None:
        kind = ACTS.get((i, p), UP if (26 if i == 0 else 23) <= p or p <= 6 else SIT)
        T.sprite(kind, x, foot + 2, LEG, bool(right))
        return
    s, left = fly
    if s == 0 or left == 1:                                                # on the wire with its wings up, or just about to touch it
        T.sprite(FLY['up'], x - 2, foot + (1 if s == 0 else -1), LEG)
        return
    cx, cy, high = RING[art]
    a0 = float(np.arccos(np.clip((x + 4 - 5 - cx) / wide, -0.97, 0.97)))
    a = a0 + 2 * np.pi * laps * (s - 0.5) / (s + left - 1.0)
    if not art and (p <= 8 or p >= 28):                                                 # over the trailers while they are there
        high = 1.0
    w = float(ease(s / 3.6) * ease(left / 3.6))
    bx, by = cx + wide * np.cos(a), cy + off + high * np.sin(a)
    px, py = (x + 5 - 1.4 * s - s * s / 2.0) * (1 - w) + bx * w if s < left else (x + 4 + 5 * left) * (1 - w) + bx * w, (foot - (4 if s < left else 5)) * (1 - w) + by * w
    book = FLY if w < 0.75 else TINY if np.sin(a) < -0.55 else FAR
    rows = book[('up', 'mid', 'low', 'mid')[(s + i) % 4]]
    x0, y0 = int(round(px - max(map(len, rows)) / 2.0)), int(round(py - len(rows) / 2.0))
    if not art and x0 + max(map(len, rows)) > 9 and x0 < 55:
        y0 = max(y0, 28)
    T.sprite(rows, x0, y0 + len(rows) - 1, LEG, bool(np.sin(a) < 0 and w > 0.75))


def own(k, i):
    """The pose of bird i (5: the one that hangs, 6: the windmill) in frame k."""
    return (beat(k + PHASE[i]) - beat(PHASE[i])) % BEATS


def scene(k, art, flock=True):
    T = still(art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    dust(im, art, k)
    spray(im, art, k)
    U = Tones()
    truck(U, art, k)
    U.lay(im)
    spray(im, art, k, True)
    V = Tones()
    mill(V, art, own(k, 6))
    tank(V, art)
    sag = 0.35 + 0.13 * sum(aloft(i, own(k, i)) is None for i in range(len(FLOCK)))
    seated = [i for i in range(len(FLOCK)) if aloft(i, own(k, i)) is None]
    for i in range(len(FLOCK)):
        if flock and i not in seated:
            bird(V, art, i, own(k, i), sag)
    fence(V, art, sag)
    for i in seated:
        bird(V, art, i, own(k, i), sag)
    foot = int(round(float(wire_row(art, HANGS + 4, sag))))
    kind = SWING.get(own(k, 5), HANG)
    V.sprite(kind, HANGS - (kind is HANGR), foot + len(kind) - 3, LEG)
    V.lay(im)
    return im


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        land(T, art)
        _STILL[art] = T
    return _STILL[art]


def blinks(c):
    """Whether one pixel's colours, frame by frame, come back to a peak within three frames, or turn three times in half a second."""
    b = pk.lightness(c[:, None])[:, 0]
    if np.ptp(b) > 7:
        seq = np.roll(b, -int(np.argmin(b)))
        tops = pk._peaks(seq, 7.0)
        late = [max([j for j in range(t, min(t + 3, FRAMES)) if 0 < abs(seq[j] - seq[t]) < 0.5 and (seq[t:j + 1] > seq[t] - 0.5).all()] or [t]) for t in tops]    # a colour fit may move an all but level top
        if len(tops) > 1 and min((q - t) % FRAMES for t, q in zip(late, tops[1:] + tops[:1])) < 3:
            return True
    return bool(pk._flickers((c @ np.array([0.299, 0.587, 0.114]))[:, None, None], SPEED / 1000.0, 9.5, 0.5))


def crumbs(on, most):
    """The groups of at most so many touching pixels in a mask."""
    left, out = set(zip(*(v.tolist() for v in np.nonzero(on)))), []
    while left:
        group, edge = [], [left.pop()]
        while edge:
            y, x = edge.pop()
            group.append((y, x))
            for q in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if q in left:
                    left.remove(q)
                    edge.append(q)
        if len(group) <= most:
            out.append(sorted(group))
    return out


def steady(F, bare):
    """Where a wing and the truck cross one pixel within two frames of each other it would blink: there the wing gives way and leaves what lies behind it, in as few frames as will do. No bird's colour ever stays behind. bare: the same frames without the birds in the air."""
    given = F.copy()
    for y, x in zip(*np.nonzero(np.abs(F - bare).max(axis=(0, 3)) > 0)):
        c = F[:, y, x]
        if not blinks(c):
            continue
        wing = sorted(np.nonzero(np.abs(c - bare[:, y, x]).max(axis=1) > 0)[0], key=lambda k: (k == 0, k))
        for few in (g for n in range(1, len(wing) + 1) for g in combinations(wing, n)):
            t = c.copy()
            t[list(few)] = bare[list(few), y, x]
            if not blinks(t):
                F[:, y, x] = t
                break
    for k in np.nonzero(np.abs(F - given).max(axis=(1, 2, 3)) > 0)[0]:     # crumbs of a wing that the gaps cut off go too
        whole = crumbs(np.abs(given[k] - bare[k]).max(axis=2) > 0, 9)      # a bird far off is small to begin with
        for crumb in crumbs(np.abs(F[k] - bare[k]).max(axis=2) > 0, 6):
            if any(set(crumb) <= set(w) for w in whole):
                continue
            for y, x in crumb:
                t = F[:, y, x].copy()
                t[k] = bare[k, y, x]
                if not blinks(t):
                    F[k, y, x] = t[k]
    return F


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = steady(*(np.stack([np.clip(scene(k, art, flock), 0, 255).round() for k in range(FRAMES)]) for flock in (True, False)))
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'outback')


if __name__ == '__main__':
    skies = {'sunset': [(y, pk.shade('au_sunset', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
