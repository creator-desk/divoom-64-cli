"""pinhoti-ridge: a windy bright afternoon on a rocky ridge of the Pinhoti Trail; a hiker holds on to a hat in a gust, a dog waits ahead, and a red-tailed hawk hangs on the wind over folded blue hills; Alabama, on a 64x64 LED panel.

The picture. The spine of the ridge runs across near us: tilted slabs of pale quartzite with their broken shaded ends towards us, gold grass between them, a russet blackjack oak behind the left-hand rock and an old pine on the crag at
the right, every bough trained to the left by the wind. Behind lie six folds of hills, from blue-green to a blue that is nearly the sky's. The sun is high on the right, so the slabs' upper sides are cream and their edges plum. The hiker
has a cream sun hat, a coral jacket, a teal pack, a yellow scarf and a trekking pole; the dog is brown with a white chest and carries a small red pack.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The dog trots out from behind the left-hand rock, the hiker after it, step by step into the wind, the pole set down at every other step. In the middle a gust
comes in from the right: the grass lies down in its path, the scarf stands out, the hat's brim lifts. The hiker stops, holds the hat on and looks up at the hawk; the dog sits down and looks back. The gust passes, and they walk on
behind the crag. Then the ridge is empty and the hawk has it alone: it dips one wing and slides back across the open middle, levels, lets its wings down flatter with the tail spread, and hangs there on the wind before it comes slowly
forward again.

How the loop closes. The walkers leave behind the crag at the right and come in behind the rock at the left. The hiker is out of sight for thirteen frames, 2.6 s, and for ten of them, 2 s, nobody at all is on the ridge, only hawk, grass
and hills; then the dog comes first and the hiker 0.6 s after it. It is the same hiker and the same dog each time, so the walk is simply told again; nobody turns round and nothing jumps in sight. The hawk, the grass and the trees run on
over the join.

The face. It is laid out for the clock: the ridge and the horizon lie lower, the sky behind the clock and date is plain and still with no cloud, and the hawk hangs over the hills just above the hiker's hat. Nothing changes between
columns 10 and 54 above row 28; the pine's crown keeps to the last ten columns and stands still.

The facts, from written sources. The Pinhoti Trail runs along the Talladega Mountains and over Cheaha Mountain. Their summits are held up by the Cheaha Quartzite, white to light grey, thick-bedded and hard, over weaker slates and
phyllites. A red-tailed hawk is about 46 cm long and 1.2 m across the wings, with a dark band on a pale belly, a dark bar at the front of the wing and a rufous tail; it is one of the few hawks that often hang still facing into
the wind. This stretch of ridge, the hiker and the dog are invented, and so are the wind-bent pine and oak at these exact places.

Scale. The trail is drawn at thirteen pixels a metre. The hiker, 1.7 m tall, fills 22 rows, or 24 with the hat; the dog, half a metre at the shoulder, fills seven. A step covers nine pixels, 0.7 m. The hawk is 18 px from tail to bill,
larger than the scale of the trail, so it hangs nearer to us than the hiker.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pinhoti-ridge'
FRAMES, SPEED = 48, 200
META = {"title": "Pinhoti Trail", "category": "nature",
        "description": "A windy bright afternoon on a rocky ridge of the Pinhoti Trail in Alabama: a hiker holds on to a hat as a gust flattens the grass, a dog waits ahead, and a red-tailed hawk hangs on the wind over folded blue hills. "
                       "#alabama #hiking #pixelart"}
# the series' dark text pair, for day skies
TEXT = ('#0A1744', '#520E2C')

pk.register_ramps({
    # ---- the air and the far land
    # a deep, clear blue (2-4), paler and warmer low down (7-9)
    'al_noonsky': pk.make_ramp(['#2C62A6', '#4482C2', '#5C9CD4', '#82B8DE', '#B0D2DE', '#DCE6DA']),
    # folded hills: blue-green woods near us (0-3), blue (4-6), haze (7-10)
    'al_foldblue': pk.make_ramp(['#142C44', '#1F4660', '#346486', '#5484AC', '#7CA6C8', '#A6C6D8']),
    'al_canvas': pk.make_ramp(['#4A4668', '#807A92', '#B8AAA8', '#E2D0B8', '#FAEBCE', '#FFFAE8']),
    # ---- the ridge
    # pale quartzite: plum blue in the shade (0-3), rose grey (4-5), cream in the sun (7-10)
    'al_quartzite': pk.make_ramp(['#22243E', '#3E3F5E', '#6A6480', '#A4949A', '#DCC8B4', '#FBF0DA']),
    # dry ridge grass: olive brown at the root (1-3), gold (5-7), straw (8-10)
    'al_drygrass': pk.make_ramp(['#2A2A3A', '#564636', '#8C6A34', '#C0943E', '#E6C266', '#FBEBAA']),
    'al_copper': pk.make_ramp(['#321A32', '#642E34', '#A04C2C', '#CE7634', '#F0A85A', '#FFDCA0']),
    'al_pine': pk.make_ramp(['#102632', '#1C4244', '#32664C', '#648C52', '#A8B46A', '#E8E0A4']),
    'al_bark': pk.make_ramp(['#1E1836', '#3A2A4A', '#64465A', '#986458', '#DC965C', '#FFD088']),
    # ---- living things
    'al_hawk': pk.make_ramp(['#22182A', '#4C3234', '#825038', '#B87A4C', '#E4B47C', '#FEEBC8']),
    'al_rust': pk.make_ramp(['#2A1632', '#582838', '#924030', '#C4643A', '#E89A62', '#FFD2A0']),
    'al_dog': pk.make_ramp(['#24182A', '#543634', '#8E5E3C', '#C08E58', '#E6C08C', '#FFEDCC']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    # ---- clothes and gear
    'al_steel': pk.make_ramp(['#1C2640', '#3C4A62', '#66788A', '#96A4A8', '#C8CCC0', '#F4ECD6']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'al_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'al_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
FINE = ('al_noonsky', 'al_foldblue')   # quarter steps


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


# ---- the hiker, the dog and the hawk, drawn by hand

# the hiker walks right; every drawing is 17 columns wide with the hips on column 6, and stacks up as legs, body and head
LEGS = {
    # the near foot lands in front, the far one leaves behind
    'land': ['....DDdddd.......',
             '....DDdddd.......',
             '...DDD.ddd.......',
             '...DD..ddd.......',
             '...DD...ddd......',
             '..DDD...ddd......',
             '..DD.....dd......',
             '.KKK.....kkk.....',
             '..KK.....kkkk....'],
    # the near leg carries, the far one swings through
    'pass': ['....DDddd........',
             '....DDddd........',
             '....DDddd........',
             '....DDddd........',
             '....DDddd........',
             '..KDDDdd.........',
             '..KKD.dd.........',
             '...K..kkk........',
             '......kkkk.......'],
    # the far leg reaches forward
    'reach': ['....dddDD........',
              '....dddDDD.......',
              '....ddd.DD.......',
              '....ddd.DDD......',
              '....dd...DD......',
              '....dd...DDD.....',
              '...ddd....DD.....',
              '...kkk...KKKK....',
              '...kkkk..........'],
    'stand': ['....DDddd........',
              '....DDddd........',
              '....DDddd........',
              '....DD.dd........',
              '....DD.ddd.......',
              '....DD..dd.......',
              '...DDD..dd.......',
              '...KKK..kkk......',
              '...KKKK.kkkk.....'],
}
_SWAP = str.maketrans('dDkK', 'DdKk')
for _n in ('land', 'pass', 'reach'):                                 # the same three for the other foot
    LEGS[_n + '2'] = [r.translate(_SWAP) for r in LEGS[_n]]
WALK = ['land', 'pass', 'reach', 'land2', 'pass2', 'reach2']         # six poses, 3 columns apart: the foot on the ground keeps its place

BODY = ['...PPPrrrr.......',
        '..pPPQrrrrr......',
        '..pPPQrrrrr......',
        '..pPPQrrrrR......',
        '..pPPPrrrrR......',
        '..pPPPrrrR.......',
        '...PPPrrrR.......']
HEAD = {
    'on': ['.......cccc......',
           '......cccccC.....',
           '......bbbbbb.....',
           '....CcccccccC....',
           '...Chhhsssn..C...',
           '...hhhjsses......',
           '...hhhhsssn......',
           '.......Sss.......'],
    'gust': ['.......cccc......',
             '......cccccC.cc..',
             '......bbbbbbcC...',
             '....Ccccccc......',
             '...Chhhsssn......',
             '...hhhjsses......',
             '...hhhhsssn......',
             '.......Sss.......'],
    'look': ['......cccc.......',
             '.....cccccC......',
             '.....bbbbbbc.....',
             '...CccccccSC.....',
             '..Chhhhsses......',
             '...hhhjsssn......',
             '...hhhhsms.......',
             '.......Sss.......'],
}
# the near arm, with the pole's hand on it
ARM = {
    'fwd': ['......vv.........',
            '......vvv........',
            '.......vvvv......',
            '.........vvff....',
            '...........f.....'],
    'mid': ['......vv.........',
            '......vvv........',
            '......vvv........',
            '.......vvvff.....',
            '..........f......'],
}
# the far arm, up in front of the face to the brim: as long as the near one, 6 px over the elbow
HOLD = ['...........fff.....',
        '............ff.....',
        '............TR.....',
        '............TR.....',
        '...........TTTR....',
        '..........vTTT.....',
        '..........v........']
HINK = dict(c=('al_canvas', 7.6), C=('al_canvas', 5.4), b=('al_cloth_teal', 2.6), n=('al_skin', 3.9), s=('al_skin', 3.1), S=('al_skin', 2.1), h=('al_hair', 0.6), j=('al_skin', 2.4), e=('al_hair', 0.0), m=('al_skin', 1.7),
            r=('al_cloth_red', 6.0), R=('al_cloth_red', 4.2), v=('al_cloth_red', 7.0), T=('al_cloth_red', 5.0), P=('al_cloth_teal', 4.4), p=('al_cloth_teal', 2.8), Q=('al_cloth_teal', 5.8), f=('al_skin', 3.8), F=('al_skin', 2.6),
            d=('al_bark', 3.2), D=('al_bark', 1.6), k=('al_copper', 3.4), K=('al_copper', 1.8))
SCARF = {0: ['...yyy....', '.yyYYyyyyy'], 1: ['.yy.......', '..yyYyyyyy'], 2: ['yy.yyy....', '.yyyYYyyyy']}
SINK = dict(y=('al_cloth_yellow', 6.4), Y=('al_cloth_yellow', 4.4))

# the dog, brown with a white chest and a small red pack: trotting right, waiting, and sitting to look back at us
DOG = {
    'trot1': ['..........aA...',
              't........aaea..',
              'tt.......aawwn.',
              '.taaRRRaaawww..',
              '..aaRRRaaaw....',
              '..aaaaaaaaw....',
              '..aaa...Aaa....',
              '.aa.A....A.aa..',
              '.w...........w.'],
    'trot2': ['..........aA...',
              '.t.......aaea..',
              '.t.......aawwn.',
              '.taaRRRaaawww..',
              '..aaRRRaaaw....',
              '..aaaaaaaaw....',
              '...aaA..aaA....',
              '...aA....aA....',
              '...w.....w.....'],
    'wait': ['.........aA....',
             '........aaea...',
             't.......aawwn..',
             'ttaaRRRaawww...',
             '..aaRRRaaaw....',
             '..aaaaaaaaw....',
             '..aA.....aA....',
             '..aA.....aA....',
             '..w......w.....'],
    'back': ['.....aA........',
             '...aaaaA.......',
             '...eaaAA.......',
             '.nwwaaaA.......',
             '...waaRRa......',
             '...waaRRaa.....',
             '...waaaaaaa....',
             '...waAaaaaA..t.',
             '....aAAaaaAtt..',
             '....w..www.....'],
}
DINK = dict(a=('al_dog', 3.2), A=('al_dog', 2.0), w=('al_canvas', 8.6), t=('al_canvas', 8.0), e=('al_hair', 0.0), n=('al_hair', 0.4), R=('al_cloth_red', 4.6))

# the red-tailed hawk, seen from the side and a little below, facing right into the wind: the near wing swept up and back, the far one behind it and darker.
# wings raised in a shallow V; wings flatter with the tail spread; the far wing dipped as it slides
HAWK = {
    'vee': ['..d..d............',
            '..dW.Wd..gg.......',
            'd.dWdWWd..Gg......',
            '.dWWWWWWd.GGg.....',
            '...dWWWWWdGGg.....',
            '.....WWWWWkGGg....',
            'x.....WWWWkGGg.hh.',
            'xrr...WWWWWkbbbheh',
            'xrrrbbbbbbbbbbbhhy',
            'xrrrRwbbbwwwww...k',
            '......wwwwww......'],
    'flat': ['d..dd.............',
             '.dW.WWdd..........',
             'ddWWWWWWWd..gg....',
             '..dWWWWWWWd.GGg...',
             'x...ddWWWWWkGGg.hh',
             'xrr....WWWWkbbbheh',
             'xrrrbbbbbbbbbbbhhy',
             'xrrrRwbbbwwwww...k',
             'xrr...wwwwww......'],
    'dip': ['......d.d.........',
            '....d.dWdWd.......',
            '....dWdWWWWd......',
            '.....dWWWWWWd.....',
            '......WWWWWWd.....',
            '.......WWWWWk..hh.',
            'xr.....WWWWkbbbheh',
            'xrrrbbbbbbbbbbbhhy',
            '.xrrRwbbbwwwwGG..k',
            '..xr..wwwwwGGGg...',
            '.........gGGg.....',
            '........ggg.......'],
}
KINK = dict(d=('al_hawk', 1.4), W=('al_hawk', 7.8), w=('al_hawk', 9.4), k=('al_hawk', 1.8), b=('al_hawk', 3.0), h=('al_hawk', 4.2), G=('al_hawk', 5.4), g=('al_hawk', 1.4), e=('al_hair', 0.0), y=('al_cloth_yellow', 5.6), r=('al_rust', 6.0), R=('al_rust', 4.4), x=('al_rust', 2.0))


# ---- the plan of each version: rows and columns on the panel

# foot: the trail's row; hold: the hiker's column at the pause; hawk: its column and lowest row; hills: rows down from the far horizon `far`
PLAN = {
    True: dict(foot=55, far=23, squash=1.0, hold=18, hawk=(29, 24), pine=(62, 42, 5, 12.0)),
    False: dict(foot=61, far=31, squash=0.9, hold=18, hawk=(33, 36), pine=(63, 44, 8, 5.4)),
}
SKY = {True: [(0, 1.2), (12, 3.0), (24, 6.0)], False: [(0, 3.7), (20, 4.1), (27, 4.8), (32, 6.4)]}


def sky(art):
    T = Tones()
    T.put(YY >= 0, 'al_noonsky', whole(sky_steps(SKY[art], YY), 4))
    # torn high cloud: long thin streaks combed out to the left, thicker at their windward end
    for x, y, long, thick, s in (((30, 5, 30, 1.6, 1), (47, 10.5, 25, 1.3, 2)) if art else ()):
        t = (x - XX) / long
        mid = y + 1.6 * t * t * 2.0 + 0.8 * (vn(XX / 5.0, 0 * XX, 1.0, s) - 0.5)
        w = thick * np.sin(np.pi * np.clip(t, 0, 1) ** 0.6) * (0.35 + 1.1 * vn(XX / 3.0, YY / 1.0, 1.0, 10 + s))
        on = tidy((t >= 0) & (t <= 1) & (np.abs(YY - mid) < w))
        T.put(on, 'al_canvas', whole(8.0 - 1.4 * t - 0.8 * (YY > mid), 2))
        T.put(on & (np.abs(YY - mid) > 0.62 * w), 'al_noonsky', 8.4)
    return T


# the folded hills, far to near: (skyline as (column, row below the horizon) points, tone at the crest, tone at the foot, how strongly it is folded)
HILLS = [([(-2, 0.4), (10, -0.8), (22, 0.6), (30, 1.6), (41, 0.2), (52, -1.2), (66, 0.4)], 8.6, 9.0, 0.0),
         ([(16, 6), (24, 3.4), (33, 1.8), (40, 2.6), (47, 4.4), (66, 5)], 7.2, 8.2, 0.3),
         ([(-2, 2.2), (7, 1.2), (15, 3.0), (25, 6.6), (35, 9)], 6.0, 7.4, 0.5),
         ([(26, 14), (36, 9.4), (45, 6.8), (53, 5.8), (66, 7.4)], 4.8, 6.4, 0.7),
         ([(-2, 8.0), (6, 9.6), (13, 9.0), (22, 12.2), (32, 15.6), (44, 18), (66, 17)], 3.4, 5.0, 0.9),
         ([(-2, 17), (10, 16.6), (24, 20), (34, 21), (46, 17.6), (66, 14.8)], 1.8, 3.0, 1.0)]


def hills(T, art):
    P = PLAN[art]
    for i, (pts, crest, foot, fold) in enumerate(HILLS):
        sk = P['far'] + P['squash'] * np.interp(XX, [a for a, _ in pts], [b for _, b in pts]) + (0.5 + 0.16 * i) * (vn(XX / 3.4, 0 * XX, 1.0, 20 + i) - 0.5)
        on = (YY >= np.round(sk)) & (XX >= pts[0][0]) & (XX <= pts[-1][0])
        d = YY - sk
        # spurs run down from the crest, each with a sunny right side
        u = (XX + 0.9 * d * np.sin(XX / 9.0 + i)) / (5.0 + 1.3 * i)
        spur = vn(u, d / 14.0, 1.0, 40 + i) - vn(u + 0.35, d / 14.0, 1.0, 40 + i)
        T.put(on, 'al_foldblue', whole(crest + (foot - crest) * np.clip(d / 9.0, 0, 1) + 3.4 * fold * spur, 4 if i < 3 else 2))


# ---- the ridge

def slab(T, x0, y0, x1, y1, top, face, seed, lit=8.0, dim=3.0):
    """A tilted slab of quartzite from its high left end (x0, y0) to its low right end: a sunlit upper side `top` px deep, a shaded edge `face` px deep under it, both ends broken."""
    dx, dy = x1 - x0, y1 - y0
    n = np.hypot(dx, dy)
    u, v = ((XX - x0) * dx + (YY - y0) * dy) / n, (-(XX - x0) * dy + (YY - y0) * dx) / n
    r = _hash(np.floor(v / 1.6), 0 * v, seed) - 0.5
    on = (u >= 2.2 * r + 0.25 * v) & (u <= n + 2.4 * (_hash(np.floor(v / 1.9), 0 * v, seed + 1) - 0.5)) & (v >= 0.8 * (vn(u / 4.0, 0 * u, 1.0, seed + 2) - 0.5)) & (v < top + face)
    up = (top > 0) & (v < top + 0.9 * (vn(u / 3.0, 0 * u, 1.0, seed + 3) - 0.5))
    T.put(on & up, 'al_quartzite', whole(lit + 1.4 * (vn(u / 4.0, v / 1.2, 1.0, seed + 4) - 0.5) + 0.7 * (v < 1), 2))
    if face > 8:                                                     # a thick bed breaks into big blocks, each with its own tone and a dark crack down one side
        lane = np.floor((v - top) / 7.5 + 0.35)
        along = (u - 0.4 * v) / 8.0 + 0.45 * lane
        dim = dim + 1.9 * (_hash(np.floor(along), lane, seed + 6) - 0.45) - 1.3 * (along - np.floor(along) < 0.14)
    T.put(on & ~up, 'al_quartzite', whole(dim + 0.8 * (vn(u / 5.0, v / 2.6, 1.0, seed + 5) - 0.5) - 1.1 * (v > top + face - 1), 2))
    for k in range(1, int(n // 9) + 1 if face <= 8 else 1):                              # joints across the bed
        c = k * 9 + 5 * (_hash(k, 3, seed) - 0.5)
        crack = on & (np.abs(u - c - 0.35 * v) < 0.5)
        T.lift(crack, np.where(up, -2.6, -1.2))
    return on


def rise(x, art):
    """The trail's own steps: it climbs to the right by a row at two joints (only one on the face, to keep the hat clear of the hawk)."""
    return -1 if x < 9 else 1 if art and x >= 37 else 0


# the spine, back to front: (x0, y0, x1, y1, top, face) with rows counted from the trail's row
BACK = [(27, -9, 41, -3, 2.0, 5), (40, -7, 52, -2, 1.8, 5), (17, -4, 33, 1, 1.8, 5)]
LEFT = [(-8, -9, 17, 3, 2.2, 10, 2.8), (-10, -20, 14, -7, 1.6, 12, 3.4), (-12, -36, 9, -22, 3.0, 16, 3.4)]
RIGHT = [(47, -4, 72, 11, 3.4, 12, 2.4), (49, -15, 60, -8, 1.6, 10, 3.4), (53, -29, 76, -13, 3.0, 26, 3.2)]
FRONT = [(9, 4, 27, 8, 1.6, 8), (29, 3, 46, 8, 1.8, 8), (-6, 3, 8, 8, 1.8, 8)]


def spine(T, art):
    """The ridge's own ground behind the trail, the slabs along it, and the trail itself."""
    f = PLAN[art]['foot']
    top = f - 4.0 - 2.2 * vn(XX / 9.0, 0 * XX, 1.0, 61) - 1.0 * vn(XX / 3.0, 0 * XX, 1.0, 62)
    T.put(YY >= np.round(top), 'al_drygrass', whole(4.6 + 1.8 * (vn(XX / 2.6, YY / 1.2, 1.0, 63) - 0.5) - 0.12 * (YY - top), 2))
    for i, (x0, y0, x1, y1, a, b) in enumerate(BACK):
        slab(T, x0, f + y0, x1, f + y1, a, b, 100 + 7 * i, 7.4, 3.6)
    # the trail: worn flat tops of the beds, end to end, one a little higher than the last
    edges = [-4, 9, 17, 28, 37, 48, 58, 70]
    for i, (a, b) in enumerate(zip(edges, edges[1:])):
        on = (XX >= a) & (XX < b) & (YY >= f - 1 - rise(a, art)) & (YY <= f + 2)
        T.put(on, 'al_quartzite', whole(8.0 + 0.8 * (_hash(i, 1, 64) - 0.5) + 0.8 * (vn(XX / 3.0, YY, 1.0, 65) - 0.5) - 0.5 * (YY - f + rise(a, art)), 2))
        T.put(on & (YY > f + 1 - rise(a, art) - (i % 2) * (XX > (a + b) / 2)), 'al_quartzite', 3.4)
        T.put(on & (XX == a), 'al_quartzite', 4.4)
    under = YY > f + 2
    T.put(under, 'al_quartzite', whole(2.6 + 1.3 * (vn(XX / 3.5, YY / 2.0, 1.0, 66) - 0.5) - 0.12 * (YY - f), 2))


_STILL = {}


def still(art):
    """What never moves, back to front: the view, and what stands in front of the walkers."""
    if art not in _STILL:
        T = sky(art)
        hills(T, art)
        spine(T, art)
        F = Tones()
        f = PLAN[art]['foot']
        for i, (x0, y0, x1, y1, a, b) in enumerate(FRONT):
            slab(F, x0, f + y0, x1, f + y1, a, b, 200 + 7 * i, 7.0, 2.6)
        for i, (x0, y0, x1, y1, a, b, dim) in enumerate(LEFT + RIGHT):
            slab(F, x0, f + y0, x1, f + y1, a, b, 300 + 7 * i, 7.6, dim)
        _STILL[art] = T, F
    return _STILL[art]


# ---- the wind

def gust(p, x):
    """How hard it blows at column x: a light steady wind, and once a loop a gust that comes in from the right."""
    q = (p + 5 - (N - x) / 26.0) % BEATS
    return 1.0 + 1.6 * float(np.interp(q, [0, 2, 6, 9], [0, 1, 1, 0])) + 0.3 * np.sin(2 * np.pi * (2 * p / BEATS + x / 40.0))


# tufts of dry grass: (column, rows below the trail, height, half its width)
TUFTS = [(13, -1, 7, 4), (47, -2, 6, 3), (25, 4, 5, 6), (36, 9, 8, 7), (52, 6, 6, 4), (5, 7, 8, 6), (17, 9, 7, 5), (47, 9, 5, 5), (59, 9, 6, 5)]


def grass(T, art, p, front):
    """Each tuft is a solid clump, dark at the root and frayed at the top, and the whole of it leans; a gust lays it nearly flat."""
    f = PLAN[art]['foot']
    for i, (x, dy, h, w) in enumerate(TUFTS):
        if (dy > 1) != front:
            continue
        lean = min(3.0, round(gust(p, x) * 2) / 2)
        j = np.arange(-w, w + 1)
        tall = np.maximum(2.0, h * (1 - 0.5 * (j / (w + 1.0)) ** 2) * (0.45 + 0.55 * _hash(j, i, 71)) * (1.1 - 0.17 * lean))
        tone = 1.2 * (_hash(j // 2, i, 72) - 0.5)
        for r in range(h + 1):
            back = (0.8 + 1.5 * lean) * (r / h) ** 1.4 * h / 7.0
            for px in range(int(x - w - back) - 1, x + w + 2):
                k = int(round(px - x + back)) + w
                if 0 <= k < len(j) and r < tall[k]:
                    T.dot(px, f + dy - r, 'al_drygrass', 2.6 + tone[k] + 3.2 * r / h + 0.9 * (r + 1 >= tall[k]))


def pine(T, art, p):
    """An old pine on the crag, all its boughs trained to the left by the wind: a leaning trunk and separate flat pads of needles."""
    x, foot, top, reach = PLAN[art]['pine']
    h = foot - top
    for y in range(top, foot + 1):
        t = (foot - y) / h
        c = x - (4.0 if art else 2.6) * t ** 1.5
        T.dot(c, y, 'al_bark', 4.6)
        T.dot(c + 1, y, 'al_bark', 6.4 if (y * 5) % 7 < 4 else 5.0)
    for i, (t, back, long, thick) in enumerate(((1.0, 1.5, 0.62, 1.7), (0.80, 2.0, 1.0, 1.9), (0.60, 1.0, 0.72, 1.5), (0.44, 2.6, 0.95, 1.6))):
        y = foot - t * h
        c = x - (4.0 if art else 2.6) * t ** 1.5
        L = reach * long
        sway = round(max(0.0, gust(p, 56) - 1.2)) if art else 0
        u = (c + back - XX) / (L + back)
        mid = y + 0.5 - 1.6 * np.sin(np.pi * np.clip(u, 0, 1)) * (0.4 + 0.5 * (i % 2)) + sway * 0.5 * np.clip(u, 0, 1)
        w = thick * np.sin(np.pi * np.clip(0.12 + 0.86 * u, 0, 1)) ** 0.8 * (0.62 + 0.75 * vn((XX + sway) / 2.2, YY / 1.3, 1.0, 80 + i))
        on = (u >= 0) & (u <= 1) & (np.abs(YY - mid) <= w)
        T.put(on, 'al_pine', whole(3.4 - 1.3 * (YY - mid) / thick + 1.7 * (_hash((XX + YY) // 2, YY, 85 + i) - 0.5), 2))


def oak(T, art, p):
    """A small blackjack oak in its last russet leaves, crouched behind the left-hand rock and combed to the left like everything else."""
    f = PLAN[art]['foot']
    for x0, y0, x1, y1 in ((6, -24, 4, -32), (4, -31, 0, -36), (5, -29, 9, -33)):
        for t in np.linspace(0, 1, 14):
            T.dot(x0 + (x1 - x0) * t, f + y0 + (y1 - y0) * t, 'al_bark', 3.0)
    for i, (x, y, rx, ry) in enumerate(((0, -39, 4.4, 2.6), (6.4, -37, 4.2, 2.3), (-1, -34.4, 3.4, 2.0), (9.6, -33.4, 2.8, 1.7), (4, -34, 2.6, 1.6))):
        s = round(max(0.0, gust(p, x) - 1.3)) if art and i % 2 else 0
        d = np.hypot((XX - x + s) / rx, (YY - f - y) / ry)
        on = d < 0.60 + 0.62 * (0.5 * _hash(XX, YY, 90 + i) + 0.5 * vn(XX / 1.6, YY / 1.4, 1.0, 95 + i))
        T.put(on, 'al_copper', whole(4.4 - 1.1 * (YY - f - y) / ry + 0.7 * (XX - x) / rx + 1.6 * (_hash((XX + YY) // 2, YY, 91 + i) - 0.5), 2))


# ---- who is on the ridge, pose by pose (32 a loop)

def hiker_at(p):
    """The hiker's column from the pause, and what the legs do. Out of sight, behind the crag and the rock, for nine poses (13 frames, 2.6 s)."""
    q = (p + 4) % BEATS
    if q < 7:                                                        # the pause
        return 0, 'stand'
    if q < 16:
        return 3 * (q - 6), WALK[(q - 7) % 6]
    if q < 25:
        return None, ''
    return 3 * (q - 32), WALK[(q - 32) % 6]


def hiker(T, art, p):
    P = PLAN[art]
    dx, legs = hiker_at(p)
    if dx is None:
        return
    x = P['hold'] + dx
    f = P['foot'] - rise(x + 8, art)
    q = (p + 4) % BEATS
    stand = q < 7
    head = 'on' if not stand or q in (0, 6) else 'gust' if q in (1, 2) else 'look'
    # the pole: its point stays where it was planted, then swings on
    ph = 0 if stand else WALK.index(legs) % 6
    tip, up = {0: (15, 0), 1: (12, 0), 2: (9, 0), 3: (10, 1), 4: (13, 3), 5: (16, 2)}[ph] if not stand else (13, 0)
    arm = 'fwd' if stand or ph in (0, 1, 5) else 'mid'
    hx, hy = (12, 12) if arm == 'fwd' else (11, 12)
    for r in range(up, hy + 3):
        t = (r - up) / float(hy - up)
        T.dot(x + tip + (hx - tip) * t, f - r, 'al_steel', 6.4 if r < hy + 1 else 2.0)
    T.sprite(LEGS[legs], x, f, HINK)
    blow = 2 if stand and q in (1, 2, 3, 4) else p % 2
    T.sprite(SCARF[blow], x - 2, f - 15, SINK)
    T.sprite(BODY, x, f - 9, HINK)
    T.sprite(HEAD[head], x + 1, f - 16, HINK)
    if stand and 3 <= q <= 5:
        T.sprite(HOLD, x, f - 14, HINK)
    T.sprite(ARM[arm], x, f - 10, HINK)


def dog_at(p):
    """The dog's column from the hiker's pause: it is ahead all the way, sits while the hiker stands, and is the first to go and the first to come."""
    q = (p + 4) % BEATS
    if q < 6:
        return 14, 'back' if 1 <= q < 5 else 'wait'
    if q < 12:
        return 14 + 4 * (q - 5), ('trot1', 'trot2')[q % 2]
    if q < 23:
        return None, ''
    return 14 + 4 * min(0, q - 30), ('trot1', 'trot2')[q % 2] if q < 30 else 'wait'


def dog(T, art, p):
    dx, pose = dog_at(p)
    if dx is not None:
        x = PLAN[art]['hold'] + dx
        T.sprite(DOG[pose], x + 2 * (pose == 'back'), PLAN[art]['foot'] - rise(x + 6, art), DINK)


# the hawk, pose by pose: how far it has slid back from its own mark, how far it has risen, and which drawing. It moves little while the walkers are there. When the ridge is empty (poses 12-20) it
# slides across the open middle on a dipped wing, spreads its tail and hangs there, then comes slowly forward again.
SLIDE = [0] * 12 + [2, 5, 8, 10, 11, 11, 11, 10, 8, 6, 5, 4, 3, 3, 3, 3, 3, 1, 1, 0]
LIFT = [0] * 14 + [1, 1, 2, 2, 2, 1, 1] + [0] * 8 + [1, 1, 0]
WINGS = ['vee'] * 2 + ['flat'] * 10 + ['dip'] * 3 + ['vee'] * 2 + ['flat'] * 3 + ['vee'] * 2 + ['flat'] * 7 + ['vee'] * 3


def hawk(T, art, p):
    x, y = PLAN[art]['hawk']
    pose = WINGS[p]
    up = LIFT[p]
    if not art:                                                      # its top never rises above row 28, under the clock's still sky
        up = min(up, y - 28 - len(HAWK[pose]) + 1)
    T.sprite(HAWK[pose], x - SLIDE[p], y - up + (3 if pose == 'dip' and art else 0), KINK)


def scene(p, art, k=None):
    im = np.zeros((N, N, 3))
    back, front = still(art)
    T = back.copy()
    oak(T, art, p)
    hawk(T, art, p)
    grass(T, art, p, False)
    T.lay(im)
    T = Tones()
    dog(T, art, p)
    hiker(T, art, p)
    T.lay(im)
    T = Tones()
    pine(T, art, p)
    T.lay(im)
    front.lay(im)
    T = Tones()
    grass(T, art, p, True)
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
    skies = {'afternoon': [(y, pk.shade('al_noonsky', s)) for y, s in SKY[False] if y <= 27]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
