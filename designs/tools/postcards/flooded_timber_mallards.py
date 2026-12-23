"""flooded-timber-mallards: inside a flooded oak wood at sunrise, mallards drop through the bare trees on cupped wings and land in the gold ripples while a raccoon watches from its limb; Arkansas,
on a 64x64 LED panel.

The picture. The view is from inside the wood, a little above the water. Two big oaks stand close on either side, cropped by the top of the panel, their bark furrowed and dark with a gold edge where
the low sun catches them; the others behind go thin and pale into the haze. The sun hangs between them and lies on the water as level dashes, short and close together far off, longer and wider apart
near. The trunks' reflections waver under them. A few copper leaves cling to the twigs and a few float. One drake sits near on the right: green head, white ring, chestnut breast, pale grey flank, blue
wing patch, black stern with a white tail. A raccoon lies along a limb above it, black mask and pale muzzle, its ringed tail hanging.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A drake and, higher and behind it, a hen come down with their wings cupped, bodies tilted back and orange feet out. Each
brakes with a few wing beats, skids in with two curls of spray and leaves a ring that spreads. The near drake wags its tail as the water rocks it, then puts its bill down and dabbles. The raccoon turns
its head after the birds, looks out at us, then up for the next pair, and its tail swings. The gold breaks up as the rings pass and draws together again.

How the loop closes. The two that land do not fly back up: they swim off to the left, behind the near trunk, and are gone before the next loop's landings. The pair that comes in at the end of the
loop is the pair that lands at the start of it (`flight` runs each bird's life past the join, `lap` by `lap`), so every loop has a new pair dropping into the same wood. The near drake, the far one and the
raccoon are back in their first pose, and the water moves by whole waves.

The face. Plain haze holds the clock and the date, the trunks frame it at the sides, the sun stands below the date, and nothing moves above row 28 between them. The far drake and the middle trees are in
the art only.

The place. The bottomland oak woods of eastern Arkansas (red, willow and Nuttall oaks), which flood about a foot deep in late autumn and draw mallards to the acorns. The wood is an invented one, not a survey.

Scale. One pinhole camera per version, f = 80 px a metre at 1 m, its eye about 0.8 m above the water. The near drake is 1.7 m away (46 px a metre): 0.55 m long is 24 px. The near trunks are 0.4-0.6 m
through, 10-15 px. The raccoon is 4 m away, 16 px with its body gathered, the tail 0.27 m. The dropping drake is 19 px across its cupped wings and 16 px on the water, a little over true for its place so
that the head, ring and feet read; the hen is 15 and 13-15 px, farther off.

The sun. Low and straight ahead, so the trunks are in shade with a lit edge on the side toward it; the birds carry a warm light along their backs.

Helpers: `haze` (the glow), `trunk`, `fog`, `bark` and `limb` (the wood), `still`, `calm`, `water`, `ring` and `mirror` (the flood), `flight` (one bird's fall, skid, rest and swim), `splash`, `mottled` (a hen's
plumage), `coon_rows` (the raccoon by head and tail)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'flooded-timber-mallards'
FRAMES, SPEED = 48, 200
META = {"title": "Flooded Timber", "category": "nature",
        "description": "Sunrise in a flooded Arkansas oak wood: mallards drop through the bare trees on cupped wings and land in the gold ripples while a raccoon watches from its limb. "
                       "#arkansas #mallards #pixelart"}
# the series' dark text pair, for pale skies
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({          # the series' ramps, copied from the opener (hawksbill_crag.py)
    'ar_dawn': pk.make_ramp(['#33456A', '#5C7296', '#8C9EB8', '#C2B8BA', '#F0CCAA', '#FFEBCB']),
    'ar_honey': pk.make_ramp(['#46465E', '#80717A', '#BC9878', '#E6B872', '#FAD896', '#FFF1CC']),
    'ar_oak': pk.make_ramp(['#26203C', '#4E2E40', '#883F34', '#C0652F', '#EA9C48', '#FFDC92']),
    'ar_bark': pk.make_ramp(['#191524', '#322A36', '#544642', '#7E6854', '#B0946E', '#E6CC9C']),
    'ar_leaf': pk.make_ramp(['#2C1C2A', '#5C3230', '#965030', '#CE8038', '#F0B45C', '#FFE6A6']),
    'ar_plaster': pk.make_ramp(['#363A54', '#666A80', '#9C9A9C', '#CCBEA8', '#EED8B0', '#FFF2D6']),
    'ar_slate': pk.make_ramp(['#121826', '#263044', '#424E62', '#687280', '#9CA09E', '#D8D0BC']),
    'ar_timber': pk.make_ramp(['#141420', '#2C2630', '#54423C', '#8C6844', '#D2A05C', '#FFE0A0']),
    'ar_foam': pk.make_ramp(['#3A5068', '#688496', '#9CB2B8', '#CCD6D0', '#EEEADA', '#FFFAEA']),
    'ar_white': pk.make_ramp(['#38425E', '#6A7896', '#9EA8BA', '#CED0CE', '#F0E8D6', '#FFFAEC']),
    'ar_lamp': pk.make_ramp(['#38202E', '#80442E', '#CC7C30', '#FAB648', '#FFDE8E', '#FFF8E0']),
    'ar_paint_blue': pk.make_ramp(['#162040', '#28426C', '#446C98', '#7498B4', '#AEC6CE', '#E8EEE4']),
    'ar_mallard_head': pk.make_ramp(['#08181E', '#0E3232', '#165648', '#2E805E', '#6EB082', '#C4E2B2']),
    'ar_duck': pk.make_ramp(['#16141E', '#362A2C', '#604A3A', '#8E7050', '#C2A680', '#F0E2C4']),
    'ar_raccoon': pk.make_ramp(['#121218', '#2A2A32', '#4C4A4E', '#767068', '#AAA08C', '#E6DCC2']),
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
})
FINE = ('ar_dawn', 'ar_honey', 'ar_timber', 'ar_foam')   # quarter steps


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the birds, hand drawn, facing left

# the near drake on the water: green head, white ring, chestnut breast, pale grey flank and back, black rump with its curl, white tail
SIT = ['...rRRRlllllll.......k..',
       '..rRRRllLLLLLLLll...kk..',
       '..rRRLLLLLLLLLllddb.kk..',
       '.rrRRPPPPPPPPlluuddkkxW.',
       '.rRRRPPPPPPPPPwuuukkxWWx',
       '.rrRRpPPPPPPPPPppkkkxx..',
       '..rrRqpPPPPPPPpppkkk....',
       '...rrqqqpppppqqqqk......']
WAG = ['...rRRRlllllll.....kk...',
       '..rRRRllLLLLLLLll...kkxW',
       '..rRRLLLLLLLLLllddbkxWWx',
       '.rrRRPPPPPPPPlluuddkkxx.',
       '.rRRRPPPPPPPPPwuuukkkk..',
       '.rrRRpPPPPPPPPPppkkkk...',
       '..rrRqpPPPPPPPpppkkk....',
       '...rrqqqpppppqqqqk......']
NEAR = {
    'rest': ['....gGGg................',
             '...GHHGGg...............',
             '..GGHGGGg...............',
             '..GeGGGgg...............',
             'YYyGGGGg................',
             '.yy.gGGg................',
             '....wwWw................'] + SIT,
    'wag': ['....gGGg................',
            '...GHHGGg...............',
            '..GGHGGGg...............',
            '..GeGGGgg...............',
            'YYyGGGGg................',
            '.yy.gGGg................',
            '....wwWw................'] + WAG,
    'low': ['........................',
            '........................',
            '........................',
            '..gGGg..................',
            '.GHHGGg.................',
            'GGHGGGgw................',
            'GeGGGgww................',
            'yGGGg.w..lllll.......k..',
            'yy.rRllllLLLLLLll...kk..'] + SIT[2:],
    'dip': ['........................',
            '........................',
            '........................',
            '........................',
            '........................',
            '..gGGGgw.....llll....k..',
            '.GHHGGggwllllLLLLll.kk..',
            'GGHGGGgwRLLLLLLLllddkk..',
            'GeGGGg.RRPPPPPPlluuddkxW',
            'gGGGg.rRRPPPPPPPwuuukxWW',
            '.yyg.rrRRpPPPPPPPppkkkxx',
            '.yy..rrrRqpPPPPPpppkkk..',
            '......rrrqqqppppqqqk....'],
}
NEAR_INK = dict(H=('ar_mallard_head', 7.6), G=('ar_mallard_head', 5.4), g=('ar_mallard_head', 3.0), e=('ar_hair', 0), Y=('ar_cloth_yellow', 5.6), y=('ar_cloth_yellow', 3.6),
                w=('ar_white', 7.4), W=('ar_white', 9.0), R=('ar_oak', 4.4), r=('ar_oak', 2.9), L=('ar_plaster', 6.6), l=('ar_plaster', 7.8), P=('ar_white', 6.0), p=('ar_plaster', 4.4), q=('ar_plaster', 2.8),
                d=('ar_duck', 4.4), b=('ar_duck', 2.6), u=('ar_paint_blue', 4.4), k=('ar_slate', 2.8), x=('ar_white', 5.0))

# a duck about 20 px a metre: dropping in, tilted back on cupped wings with its feet out; the wing beats; the skid; wings folding; at rest on the water
DROP = {
    'cup': ['......ooo..........',
            '....oOOOo...ooo....',
            '...oOUUO..ooOOOoo..',
            '...oUUU..oOUUUUOOo.',
            '...o.UU.oOUUUV..oo.',
            '.....UU.OUUUVV...o.',
            '.hHHh.UOUUUVV......',
            'hhHHhhUOUUVV.......',
            'YehhhwwBBBB........',
            'yy.hw.RRBSSBb......',
            '.....RRRSSSSBb.....',
            '......rRSSSSSBk....',
            '....fFfrsSSSSSkw...',
            '..FFf..Ff.sSSSkWWw.',
            '.Ff...FF...sskkWWw.',
            '.....Ff........wW..'],
    'up': ['......oo.....ooo...',
           '.....oOOo..oOOOOo..',
           '.....oOOo.oOOUUOo..',
           '.....oUUOoOUUUUo...',
           '......UUOoUUUUVo...',
           '......UUO.OUUVV....',
           '.hHHh..UU.OUUV.....',
           'hhHHhh.UUOUUVV.....',
           'YehhhwwBBBBV.......',
           'yy.hw.RRBSSBb......',
           '.....RRRSSSSBb.....',
           '......rRSSSSSBk....',
           '....fFfrsSSSSSkw...',
           '..FFf..Ff.sSSSkWWw.',
           '.Ff...FF...sskkWWw.',
           '.....Ff........wW..'],
    'mid': ['..ooo..............',
            '.oOOOoo............',
            'oOUUUUOo.....ooo...',
            'o...UUUOo..ooOOOOo.',
            '.hHHh.UUOoOOUUUUOOo',
            'hhHHhh.UOUUUUUV..oo',
            'YehhhwwBBBBVVV....o',
            'yy.hw.RRBSSBb......',
            '.....RRRSSSSBb.....',
            '......rRSSSSSBk....',
            '....fFfrsSSSSSkw...',
            '..FFf..Ff.sSSSkWWw.',
            '.Ff...FF...sskkWWw.',
            '.....Ff........wW..'],
    'skid': ['.......ooo.........',
             '.....oOOOo..ooo....',
             '....oOUUO.ooOOOoo..',
             '....oUUU.oOUUUUOOo.',
             '....o.UUoOUUUV...o.',
             '.hHHh.UUOUUUV......',
             'hhHHhhUOUUUVV......',
             'YehhhwwBBBB........',
             'yy.hwRRBSSBBb......',
             '....RRRSSSSSBkkw...',
             '..fFrRRSSSSSSkkWWw.',
             '.FF.frrsSSSSSkkwW..'],
    'fold': ['..........ooo......',
             '.hHHh....oOOO......',
             'hhHHhh..oOUUOo.....',
             'YehhhwoOOUUBBOo....',
             'yy.hwRROBBuuBBOkw..',
             '....RRRSSSSSBBkkWw.',
             '...rRRRSSSSSSkkkw..',
             '....rrrsSSSSSkk....'],
    'sit': ['.hHHh..............',
            'hhHHhh.............',
            'YehhhwBBBBbb...k...',
            'yy.hwRRSSSBBB.kkw..',
            '....RRRSSSSuukkWw..',
            '...rRRRSSSSSSkkk...',
            '....rrrsSSSSSkk....'],
}
MID_INK = dict(h=('ar_mallard_head', 3.4), H=('ar_mallard_head', 6.0), e=('ar_hair', 0), Y=('ar_cloth_yellow', 5.6), y=('ar_cloth_yellow', 3.6), w=('ar_white', 6.8), W=('ar_white', 7.8),
               u=('ar_paint_blue', 4.4), R=('ar_oak', 4.4), r=('ar_oak', 3.0), B=('ar_duck', 4.6), b=('ar_duck', 3.4), S=('ar_plaster', 5.8), s=('ar_plaster', 4.2), k=('ar_slate', 1.2),
               o=('ar_duck', 2.4), O=('ar_duck', 4.2), U=('ar_white', 5.8), V=('ar_white', 4.8), F=('ar_cloth_yellow', 3.4), f=('ar_lamp', 3.6))
# ---- the raccoon on its limb: head to the left, the back a hump, the ringed tail hanging
COON_BODY = ['.....aaa.....',
             '...aaAAAa....',
             '..aAAAAAAa...',
             '.aAAAAAAAAa..',
             '.aAAAaAAAAat.',
             'aAAaaaAAAAaTT',
             'aaaa..aaaa.TT',
             'mm.....mmm.tt']
# the hanging tail below its root, ring by ring
COON_TAIL = 'ttTTttTt'
# its face, 7 px across: toward us, turned to the left, turned to the left and down
COON_FACE = {
    'us': ['.b...b.',
           'bWbbbWb',
           'BBBaBBB',
           'WWBaBWW',
           'MeMaMeM',
           'WMWnWMW',
           '.WWnWW.',
           '..WWW..'],
    'left': ['..b..b.',
             '.bWbbWb',
             '.BBBBBa',
             'WWaBWWa',
             'eMaMeMM',
             'WWWWMMW',
             'nWWWWWa',
             '.WWWaa.'],
}
COON_INK = dict(b=('ar_raccoon', 3.0), B=('ar_raccoon', 6.0), W=('ar_raccoon', 9.4), M=('ar_raccoon', 1.2), e=('ar_hair', 0), n=('ar_raccoon', 0.2), a=('ar_raccoon', 4.0), A=('ar_raccoon', 5.4), T=('ar_raccoon', 8.4), t=('ar_raccoon', 1.8), m=('ar_raccoon', 1.6))


# farther off: a drake and a hen at rest, and ducks still small in the haze, wings set
FAR = ['..hHh........',
       '.hehh........',
       'yyhh.........',
       '..wwbBBBb..k.',
       '.RRSSSBBBukkW',
       '.rRSSSSSSkkw.']
FAR_HEN = ['..hHh........',
           '.hehh........',
           'YYhh.........',
           '..wwbBBBbb..k',
           '.RRSsSBBsSkkw',
           '.rRSSsSSsSk..']
MID = {
    'cup': ['....ooo...ooo..',
            '...oUUo..oOOOo.',
            '...oUU..oUUUOOo',
            '....UUoOUUV...o',
            '.hHh.UOUUV.....',
            'yehhwwBBBV.....',
            'y.hwRRSBBb.....',
            '....RRSSSBb....',
            '...frsSSSSkk...',
            '..f.ff.sSSkWw..',
            '.f.f.f...skWw..'],
    'up': ['....oo....oo...',
           '....OO..oOOo...',
           '....UU.oOUUo...',
           '....UU.OUUo....',
           '.hHh.UOUUV.....',
           'yehhwwBBBV.....',
           'y.hwRRSBBb.....',
           '....RRSSSBb....',
           '...frsSSSSkk...',
           '..f.ff.sSSkWw..',
           '.f.f.f...skWw..'],
    'skid': ['....ooo..ooo...',
             '....oUU.oUUOOo.',
             '.hHh.UUOUUV..o.',
             'yehhwwBBBb.....',
             'y.hwRRSSBBkk...',
             '..f.RRSSSSkkWw.',
             '.f.rrsSSSskkw..'],
}
SMALL = ['..ooo..oooo..',
         '..oUo.oUUUOo.',
         '...UUoUUV..o.',
         '.hh.UOUV.....',
         'yehwwBBB.....',
         '..RRRSSBb....',
         '..frSSSSkw...',
         '.f.f.sSkkw...']
TINY = ['OO.OO.',
        'hhO..o',
        '..Bk..',
        '.f..k.']
# a hen in a drake's pose: mottled brown all over, a dark line through the eye, a dull orange bill
HEN_INK = dict(MID_INK, h=('ar_duck', 5.4), H=('ar_duck', 7.2), Y=('ar_leaf', 6.4), y=('ar_leaf', 5.0), R=('ar_duck', 6.6), r=('ar_duck', 4.4), S=('ar_duck', 7.6), s=('ar_duck', 5.0),
               B=('ar_duck', 4.8), b=('ar_duck', 3.4), k=('ar_duck', 3.0), W=('ar_duck', 9.0), w=('ar_duck', 7.6))
# the same hen in the air, against the bright haze: darker
HEN_AIR = dict(HEN_INK, U=('ar_white', 5.8), V=('ar_white', 4.8), h=('ar_duck', 4.2), H=('ar_duck', 5.8), R=('ar_duck', 5.0), r=('ar_duck', 3.4), S=('ar_duck', 5.8), s=('ar_duck', 4.0), B=('ar_duck', 3.8), W=('ar_duck', 7.6), w=('ar_duck', 6.0))


def mottled(rows):
    """A hen's plumage: every third breast and flank pixel, on a slant, takes the darker brown."""
    return [''.join({'S': 's', 'R': 'r'}.get(ch, ch) if (i + 2 * j) % 4 == 0 else ch for i, ch in enumerate(q)) for j, q in enumerate(rows)]


def coon_rows(face, dx=0, dy=0, swing=0.0):
    """The whole raccoon as one sprite, 20 x 22: its face over the front of its body, moved by (dx, dy), and the ringed tail hanging, its tip `swing` pixels aside."""
    rows = [['.'] * 21 for _ in range(22)]

    def lay(part, x, y):
        for j, q in enumerate(part):
            for i, ch in enumerate(q):
                if ch != '.':
                    rows[y + j][x + i] = ch
    for j, ch in enumerate(COON_TAIL):
        x = 14 + int(round(swing * (j / 7) ** 1.4 - 0.05 * j))
        rows[11 + j][x] = ch
        rows[11 + j][x + 1] = ch if j < 7 else '.'
    lay(COON_BODY, 3, 3)
    lay(COON_FACE[face], 1 + dx, 2 + dy)
    return [''.join(q) for q in rows]


# ---- the wood

# each tree: where it stands on its waterline (column), how wide it is there, how far away (metres), how it leans (columns to the right for each 10 rows up), a seed
PLAN = {
    True: dict(
        h=25, reach=60.0, sun=(35.5, 17.0), sky=[(0, 2.6), (8, 4.2), (17, 6.2), (25, 7.0)],
        trees=[(20.0, 1.3, 44, 0.5, 1), (32.5, 1.5, 40, -0.3, 2), (46.5, 1.2, 46, 0.35, 3), (14.0, 1.4, 38, 0.3, 4), (52.5, 1.6, 36, -0.5, 5),
               (26.5, 2.4, 22, -1.1, 6), (42.5, 2.8, 19, 0.7, 7), (15.0, 3.8, 11, 1.2, 8), (55.5, 3.4, 13, -0.6, 9), (63.0, 10.5, 4.0, -0.3, 10), (3.0, 14.0, 2.3, 0.5, 11)],
        limb=[(63, 27), (57, 24), (50, 23), (43, 23), (38, 21)], coon=(40, 22), near=(39, 60), far_drake=(45, 36),
        a=((18, 1), (17, 46)), b=((25, 7), (25, 40)), small=False),
    False: dict(
        h=38, reach=36.0, sun=(33.5, 32.5), sky=[(0, 3.3), (10, 3.4), (16, 3.9), (25, 4.4), (32, 5.8), (38, 6.4)],
        trees=[(11.8, 1.5, 34, 0.15, 4), (53.0, 1.5, 32, 0.1, 5), (62.5, 12.5, 3.6, 0.1, 10), (2.0, 15.0, 1.95, -0.1, 11)],
        limb=[(63, 44), (57, 42), (50, 41), (43, 41), (38, 39)], coon=(42, 40), near=(39, 61), far_drake=None,
        a=((17, 37), (16, 55)), b=((28, 33), (25, 48)), small=True),
}


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def haze(P, rows, cols):
    """The colour of the lit haze at each place: dawn blue overhead going to peach, warmed to honey round the sun."""
    d = np.hypot((cols - P['sun'][0]) / 1.35, rows - P['sun'][1])
    g = np.round(np.clip(1 - d / 22, 0, 1) * 12) / 12 * 0.9
    im = colours('ar_dawn', whole(np.minimum(sky_steps(P['sky'], rows) + 3.2 * g, 9.0), 4))        # up its own ramp first, so that blue passes through rose
    g = np.round(np.clip(1.25 * g - 0.12, 0, 1) * 12) / 12
    gold = colours('ar_honey', whole(4.8 + 3.8 * np.clip(1 - d / 15, 0, 1), 4))
    return im * (1 - g[..., None]) + gold * g[..., None]


def waterline(P, z):
    return P['h'] + P['reach'] / z


def trunk(P, tree, up):
    """Left and right edge of a trunk at `up` rows above its waterline (an array): it leans, wavers, swells at the foot and thins with height."""
    x, w, z, lean, seed = tree
    c = x + lean * up / 10 + 0.10 * w * (vn(up, 0 * up, 11.0, seed) - 0.5) * np.clip(up / 6, 0, 1) * 2
    half = 0.5 * w * (1 - 0.0045 * np.clip(up, 0, 60)) + 0.16 * w * np.exp(-np.clip(up, 0, 99) / (0.45 * w + 0.6)) + (0.06 * w * (vn(up, 0 * up, 5.0, seed + 40) - 0.5) if w > 3 else 0)
    return c - half, c + half


def fog(z):
    """How much of the haze lies before something z metres away."""
    return float(np.round(np.clip(1.06 - np.exp(-z / 17.0), 0, 0.84) * 20) / 20) if z > 5 else 0.0


def bark(P, tree):
    """The step on ar_bark of each pixel of a trunk, and its mask: dark furrowed bark with the sun's gold along the side that faces it."""
    x, w, z, lean, seed = tree
    foot = waterline(P, z)
    up = foot - YY
    lo, hi = trunk(P, tree, up)
    on = (XX + 0.5 > lo) & (XX + 0.5 < hi) & (YY < np.round(foot))
    u = (XX + 0.5 - lo) / np.maximum(hi - lo, 0.5)                          # 0 at the left edge, 1 at the right
    if P['sun'][0] < x:
        u = 1 - u                                                           # now 1 on the side toward the sun
    s = 1.7 + 1.0 * u
    if w > 3:
        ridge = vn((XX - lo + 0.02 * up) / 1.0, YY / 5.5, 1.35, seed + 70)
        s = s + (3.6 if w > 6 else 2.3) * (ridge - 0.5) + (0.9 if w > 8 else 0.4) * (u > 0.55)
    px = (1 - u) * (hi - lo)                                                # pixels in from the sunlit edge
    glow = np.clip(1.15 - np.abs(YY - P['sun'][1]) / 46, 0.45, 1)
    if w > 6:                                                               # broken by the furrows
        cut = vn(0 * XX, YY, 2.3, seed + 80) + 0.25 * (vn(0 * XX, YY, 9.0, seed + 81) - 0.5)
        s = np.where(px < np.where(cut > 0.62, 2.0, 1.0), np.where(cut > 0.24, 4.6 + 3.4 * glow, 3.2), np.where(px < 3.0, s + 0.8 * glow, s))
    else:
        s = np.where(px < 1.0, 4.4 + 2.6 * glow, s)
    return on, s, (px < np.where(cut > 0.62, 2.0, 1.0)) & (cut > 0.24) if w > 6 else np.zeros((N, N), bool)


# bare limbs: (x, row) points, a width at the start, how far away; and the last copper leaves on them
LIMBS = {
    True: [([(9, 14), (15, 8), (19, 1), (20, -3)], 2, 2.4), ([(13, 10), (21, 6), (26, 4), (29, 1)], 1, 2.4), ([(10, 25), (15, 20), (17.5, 14)], 1, 2.4),
           ([(58, 9), (52, 5), (47, 2), (44, -2)], 2, 4.2), ([(52, 5), (48, 7), (43, 6.4)], 1, 4.2), ([(59, 1), (55, -3)], 1, 4.2),
           ([(17, 13), (21, 9), (23, 4)], 1, 12), ([(43.5, 11), (47, 6), (48, 0)], 1, 19), ([(24, 12), (21, 7), (20.5, 0)], 1, 22), ([(23.6, 9), (27, 4), (28, 0)], 1, 22)],
    False: [([(6, 18), (9, 11), (8.5, 4), (10, -2)], 1, 2.0), ([(6.5, 35), (12, 31), (15, 29)], 1, 2.0), ([(58, 16), (55, 9), (55.5, 2), (54, -2)], 1, 3.6), ([(57, 34), (54, 30)], 1, 3.6)],
}
LEAVES = {
    True: [(19, 2), (20, 3), (21, 1), (24, 5), (25, 6), (28, 2), (29, 3), (30, 1), (16, 18), (17, 15), (18, 15), (47, 3), (46, 1), (45, 2), (43, 7), (44, 8), (49, 7), (50, 8), (42, 6), (54, 1), (22, 0), (15, 9), (14, 11), (51, 3)],
    False: [(8, 6), (9, 5), (9, 12), (8, 13), (10, 3), (9, 1), (14, 30), (13, 31), (15, 29), (55, 10), (54, 8), (56, 4), (55, 1), (54, 30), (53, 31), (11, 32)],
}
FLOAT = {True: [(15, 55), (24, 59), (8, 60), (31, 53), (31, 38), (57, 52), (50, 41), (3, 56)], False: [(15, 60), (28, 62), (30, 50), (55, 54), (17, 48), (50, 51)]}


def limb(T, pts, step, width, sun_x):
    """A limb through (x, row) points, lit along its top."""
    k = 0
    seen = {}
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for t in np.linspace(0, 1, n):
            x, y = int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t))
            thick = max(1, int(round(width * (1.12 - 0.85 * k / (n * (len(pts) - 1))))))
            for d in range(thick):
                seen[x, y + d] = min(seen.get((x, y + d), 9), d)
            k += 1
    for (x, y), d in seen.items():
        T.dot(x, y, 'ar_bark', step + (1.6 if d == 0 and width > 1 else 0))


_STILL, _BRANCH = {}, {}


def still(art):
    """Everything that never moves above the water, in colour, and each tree's mask."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    air = haze(P, YY, XX)
    im = air.copy()
    h = P['h']
    # the far wood: a ragged grey rose thicket along the water, its tops lost in the haze, a few stems in it
    top = h - (7.5 if not art else 9.0) + 3.6 * (vn(XX, 0 * XX, 7.0, 21) - 0.5) + 2.2 * (vn(XX, 0 * XX, 2.6, 22) - 0.5) + 3.0 * np.exp(-((XX - P['sun'][0]) / 9.0) ** 2)
    for lift, a in ((0.0, 0.34), (3.4, 0.36), (6.4, 0.55)):
        k = a * (YY >= np.round(top + lift + 1.4 * (vn(XX, YY * 0 + lift, 3.0, 23) - 0.5)))
        im = im * (1 - k[..., None]) + colours('ar_honey', np.full((N, N), 2.8 if lift < 5 else 1.6)) * k[..., None]
    # the sun, low, in the thicket's top
    d = np.hypot(XX - P['sun'][0], YY - P['sun'][1])
    disc = d < 3.1
    im[disc] = colours('ar_honey', np.full((N, N), 10.0))[disc]
    ring = (d >= 3.1) & (d < 5.2)
    im[ring] = (im * 0.45 + colours('ar_honey', np.full((N, N), 9.2)) * 0.55)[ring]
    limbs = LIMBS[art]
    for tree in sorted(P['trees'], key=lambda q: -q[2]):
        z = tree[2]
        f = fog(z)
        T = Tones()
        on, s, rim = bark(P, tree)
        T.put(on, 'ar_bark', whole(s, 2))
        T.put(on & rim, 'ar_timber', whole(s - 0.5, 2))
        for pts, w, zz in limbs:
            if abs(zz - z) < 0.5:
                limb(T, pts, 2.4, w, P['sun'][0])
        if tree[4] == 10:
            before = T.step >= 0
            limb(T, P['limb'], 2.0, 3, P['sun'][0])
            _BRANCH[art] = (T.step >= 0) & ~before
        c = np.zeros((N, N, 3))
        T.lay(c)
        m = T.step >= 0
        im[m] = (c * (1 - f) + im * f)[m] if f < 0.5 else (c * (1 - f) + air * f)[m]
    T = Tones()
    for i, (x, y) in enumerate(LEAVES[art]):
        T.dot(x, y, 'ar_leaf', (6.6, 5.0, 4.2)[i % 3])
        if i % 4 == 0:
            T.dot(x + 1, y, 'ar_leaf', 5.6)
    T.lay(im)
    _STILL[art] = im
    return im


# ---- the water

def calm(p):
    """How lively the ripples are at pose p, 0.35..1: the landings set the gold shivering, then it settles."""
    q = (p - 6) % BEATS
    return 0.35 + 0.65 * float(ease(q / 5.0) * (1 - ease((q - 8) / 12.0)))


def water(art, p):
    """The still water under the wood: the haze upside down, darker toward us, each trunk's reflection wavering down it, and the sun's gold broken into level dashes."""
    P = PLAN[art]
    h = P['h']
    d = np.maximum(YY - h, 0.0) + 0.5                                       # rows under the horizon
    t = p / BEATS
    live = calm(p)
    pair = np.floor(YY / 2 + 0.5)                                           # ripples lie two rows deep
    sway = (0.10 + 0.045 * d) * (0.75 + 0.5 * live) * (np.sin(2 * np.pi * (_hash(pair, 0, 5) + 2 * t)) + 0.5 * np.sin(2 * np.pi * (pair / 3.7 - 2 * t)))
    x = XX + np.round(sway)
    deep = d / (N - h)
    im = colours('ar_honey', whole(np.maximum(0.7, 4.3 - 3.7 * deep ** 0.6 - 1.9 * np.clip(np.abs(XX - P['sun'][0]) / 30, 0, 1) ** 0.8) + 0.5 * (vn(XX / 3.0, pair, 1.6, 31) - 0.5), 4))
    shade = np.zeros((N, N))
    for tree in sorted(P['trees'], key=lambda q: -q[2]):
        foot = waterline(P, tree[2])
        up = YY + 1 - np.round(foot)
        lo, hi = trunk(P, tree, up)
        on = (x + 0.5 > lo) & (x + 0.5 < hi) & (up > 0)
        f = fog(tree[2])
        s = 1.3 + 0.9 * (vn(x, YY / 3, 2.0, tree[4]) - 0.5) + (0.7 if tree[1] > 6 else 0)
        c = colours('ar_timber', whole(np.broadcast_to(s, (N, N)), 2))
        a = (1 - f) * 0.86
        im = np.where(on[..., None], im * (1 - a) + c * a, im)
        shade = np.where(on, np.maximum(shade, a), shade)
    # a broken line of light where each near trunk stands in the water
    for tree in P['trees']:
        if tree[1] > 3:
            foot = waterline(P, tree[2])
            lo, hi = trunk(P, tree, 0 * XX)
            m = (YY == np.round(foot)) & (XX + 1.5 > lo) & (XX - 0.5 < hi) & (vn(XX, 0 * XX, 1.7, tree[4]) > 0.36)
            im[m] = im[m] * 0.35 + colours('ar_timber', np.array(6.6)) * 0.65
    # level dashes: the sun's own path, and stray ones where ripples tilt across the reflections
    cell = np.floor((XX + 7 * _hash(YY, 1, 3)) / np.maximum(2.0, np.round(1.6 + 0.10 * d)))
    pick = _hash(cell, YY, 11)
    ph = _hash(cell, YY, 13)
    path = np.exp(-((XX - P['sun'][0] - 1.5 * np.sin(YY / 3.1)) / (1.8 + 0.17 * d)) ** 2)
    row = (YY.astype(int) % 2 == 0) | (d < 5)
    wave = 0.5 + 0.5 * np.sin(2 * np.pi * (ph + 2 * t))
    a = path * (pick < 0.80) * row * (0.62 + 0.38 * (wave * live + (1 - live) * 0.7))
    b = 0.60 * (pick > 0.90) * row * (d > 3) * (0.35 + 0.65 * wave) * np.clip(1.2 - np.abs(XX - P['sun'][0]) / 40, 0.2, 1)
    a = np.round(np.maximum(a, b) * 8) / 8
    im = im * (1 - a[..., None]) + colours('ar_timber', whole(9.7 - 1.0 * deep, 4)) * a[..., None]
    return im


def ring(im, x, y, r, a, front):
    """One spreading ring: a lit arc with a darker one inside it, flat with the water, on the water pixels only."""
    e = np.hypot((XX - x) / r, (YY - y) / (0.24 * r))
    w = 0.9 / r * 1.6
    for lo, name, step, k in ((1.0, 'ar_timber', 9.0, a), (1.0 - 1.5 * w, 'ar_timber', 2.6, 0.7 * a)):
        m = (np.abs(e - lo) < w * 0.75) & front
        k = np.round(k * np.clip((1.15 - np.abs(XX - x) / r) / 0.6, 0.15, 1) * 8)[m][:, None] / 8          # it thins out toward its ends
        im[m] = im[m] * (1 - k) + colours(name, np.array(step)) * k


def mirror(im, rows, x0, foot, ink, a, p, flip=1):
    """A bird's reflection just under it, squashed by a third, wavering, taken down toward the water."""
    H = len(rows)
    for j in range(int(H * 0.62)):
        src = rows[H - 1 - min(H - 1, int(j * 1.5))]
        y = foot + 1 + j
        if not 0 <= y < N:
            continue
        dx = int(np.round((0.3 + 0.10 * j) * np.sin(2 * np.pi * (j // 2 * 0.37 + 2 * p / BEATS))))
        for i, ch in enumerate(src):
            c = x0 + i + dx
            if ch in ink and 0 <= c < N:
                name, st = ink[ch]
                k = a * (1 - 0.05 * j)
                im[y, c] = im[y, c] * (1 - k) + colours(name, np.array(max(0.0, st - 2.8))) * k


# ---- who does what, by pose

# the near drake: at rest, tail shaken twice after the splash reaches it, a dabble, at rest again
NEAR_AT = ['rest'] * 9 + ['wag', 'wag', 'rest', 'rest', 'wag', 'wag', 'rest', 'low', 'dip', 'dip', 'dip', 'dip', 'low'] + ['rest'] * 10
# the raccoon: (face, dx, dy)
COON_AT = [('left', 0, 0)] * 6 + [('left', -1, 1)] * 7 + [('left', 0, 0)] * 2 + [('us', 0, 0)] * 7 + [('left', 0, -1)] * 5 + [('left', 0, 0)] * 5
BEAT_AT = ['cup'] * 5 + ['up', 'up', 'mid', 'mid'] + ['cup'] * 5 + ['up', 'up', 'mid', 'mid', 'cup']     # its wings on the way down, pose by pose
FALL = len(BEAT_AT)


def flight(P, who, tau):
    """A dropping duck `tau` poses after it comes into view: (rows, left column, last row, stage). It lands, skids, rests, then swims off to the left behind the near trunk."""
    (x0, y0), (x1, y1) = P[who]
    if tau < 0:
        return None
    if tau < FALL:
        u = (tau + 0.0) / FALL
        x, y = x0 + (x1 - x0) * u * u, y0 + (y1 - y0) * (1 - (1 - u) ** 1.3)
        hazy = P['small'] and tau < 7                                       # on the face they come out of the haze, small at first; the hen lands farther off
        if hazy or who == 'b':
            rows = TINY if hazy and tau < 2 else SMALL if tau < (6 if P['small'] else 11) else MID['up' if BEAT_AT[tau] == 'up' else 'cup']
            return rows, int(round(x + (0 if who == 'b' else (18 - len(rows[0])) / 2))), int(round(y)), 'far' if hazy else 'air'
        return DROP[BEAT_AT[tau]], int(round(x)), int(round(y)), 'air'
    q = tau - FALL
    x = x1 - (1, 3, 4, 5)[min(q, 3)]
    if who == 'b' and q < 3:
        return MID['skid'], x, y1, 'skid'
    if q < 3:
        return DROP['skid'], x, y1, 'skid'
    if q < 5 and who == 'a':
        return DROP['fold'], x, y1, 'water'
    leave, gone = (26, 42) if who == 'a' else (23, 36)
    if tau > leave:
        x = x - ease((tau - leave) / (gone - leave) * 0.5 + 0.0) * 2 * (x + 19)
    return (FAR_HEN if who == 'b' else DROP['sit'], int(round(x)), y1, 'swim' if tau > leave else 'water') if tau < gone else None


START = {'a': 12, 'b': 5}          # how far each is into its drop at pose 0
HANG = (0, 1, 4, 7, 28)                      # poses where the hen hangs on her wings while the drake moves most


# water thrown up round a landing duck, 24 px wide, pose by pose: a curl at the breast, a low one behind, loose drops; it grows for two poses and falls back for three
SPRAY = [['........................',
          '.w......................',
          '...W.................w..',
          '..wWW..............W....',
          '...WWw...........wWWw...',
          '...wWWw..........wWWw...'],
         ['w.......................',
          '..W.....................',
          '.W.w..................w.',
          '..WWw..............W....',
          '.wWWWw............WWw...',
          '..wWWWw..........wWWWw..'],
         ['........................',
          'w.......................',
          '..w..................W..',
          '.W...................w..',
          '..WWw..............wW...',
          '.wWWWw...........wWWWww.'],
         ['........................',
          '........................',
          '........................',
          '........................',
          '.w...................w..',
          'wWWw..............wWWWw.'],
         ['........................',
          '........................',
          '........................',
          '........................',
          '........................',
          'ww.w..............ww.ww.']]
SPRAY_INK = dict(W=('ar_foam', 8.6), w=('ar_foam', 6.6))


def splash(im, x, y, q, small):
    """The spray of pose q after a landing, over the duck's foot; every other column and row of it for a small one."""
    rows = SPRAY[q]
    if small:
        rows = [r[::2] for r in rows[1::2]]
    T = Tones()
    T.sprite(rows, x - (2 if small else 5), y, SPRAY_INK)
    T.lay(im)


def frame_at(p, art):
    P = PLAN[art]
    top = still(art)
    im = water(art, p)
    # above each column's own waterline the wood stands still
    wet = YY >= P['h']
    for tree in P['trees']:
        on, _, _ = bark(P, tree)
        wet &= ~on
    wet &= ~_BRANCH[art]
    im = np.where(wet[..., None], im, top)
    for i, (x, y) in enumerate(FLOAT[art]):
        for e, st in ((0, 6.4), (1, 4.8)):
            im[y, x + e] = colours('ar_leaf', np.array(st - 0.8 * (i % 2)))
    # rings spread from each landing, and from the near drake's bill
    birds = []
    for who in ('b', 'a'):
        for lap in (1, 0, -1):          # the last pair on its way off, this one, the next one coming in
            tau = p + START[who] + lap * BEATS
            got = flight(P, who, tau - (who == 'b' and p in HANG and 0 < tau < FALL))
            q = tau - FALL
            if 0 <= q < 15:
                (_, _), (x1, y1) = P[who]
                for back in (0, 4):
                    if q - back > 0:
                        r = 5 + 2.0 * (q - back)
                        ring(im, x1 + 5, y1 - 1, r * (0.6 if who == 'b' else 1), np.round(0.95 * (1 - (q - back) / 15) * 8) / 8, wet)
            if got:
                birds.append((who, got, q))
    x, y = P['near']
    act = NEAR_AT[p]
    if act == 'dip':
        q = p - NEAR_AT.index('dip')
        ring(im, x + 1, y - 1, 3 + 1.2 * q, 0.6 - 0.08 * q, wet)
    birds.sort(key=lambda b: b[1][2])
    ink = {'a': MID_INK, 'b': HEN_INK}
    air = {'a': MID_INK, 'b': HEN_AIR}
    T = Tones()
    # the far hen, at rest
    if P['far_drake']:
        mirror(im, FAR, *P['far_drake'], MID_INK, 0.6, p)
        T.sprite(FAR, *P['far_drake'], MID_INK)
    T.sprite(coon_rows(*COON_AT[p], swing=1.6 * np.sin(2 * np.pi * (p / 16.0))), P['coon'][0], P['coon'][1] + 11, COON_INK)
    T.lay(im)
    clear = im.copy()
    for who, (rows, bx, by, stage), q in birds:
        rows = mottled(rows) if who == 'b' and stage in ('far', 'air', 'skid') else rows
        T = Tones()
        if stage in ('skid', 'water', 'swim'):
            mirror(im, rows, bx, by, ink[who], 0.3 if stage == 'skid' or who == 'b' else 0.55, p)
        if stage == 'swim':
            for dx, dy, w in ((17, 0, 4), (20, 1, 5)):
                for c in range(bx + dx, bx + dx + w):
                    if 0 <= c < N:
                        im[by + dy, c] = im[by + dy, c] * 0.5 + colours('ar_timber', np.array(9.0)) * 0.5
        T.sprite(rows, bx, by, (air if stage in ('far', 'air') else ink)[who])
        if stage == 'far':
            c = im.copy()
            T.lay(c)
            k = 0.45 if len(rows) < 5 else 0.75
            im = im * (1 - k) + c * k
        else:
            T.lay(im)
        if 0 <= q < 5:
            splash(im, bx, by, q, who == 'b')
    # the near trunk stands before those who swim behind it
    on, _, _ = bark(P, P['trees'][-1])
    im = np.where(on[..., None], top, im)
    foot = waterline(P, P['trees'][-1][2])
    _, hi = trunk(P, P['trees'][-1], 0 * XX)
    under = (YY >= np.round(foot)) & (XX < hi)                              # and its reflection hides theirs
    im = np.where(under[..., None], clear, im)
    rows = NEAR[act]
    mirror(im, rows, x, y, NEAR_INK, 0.5, p)
    T = Tones()
    T.sprite(rows, x, y, NEAR_INK)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'wood')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ar_dawn', i / 10))) for t in TEXT for i in range(33, 101)) >= 4.55
    skies = {'sunrise haze': [(y, pk.shade('ar_dawn', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
