"""Alabama: Boatyard. A steel fishing boat stands high on timber cribs in a boatyard at Bayou La Batre in the warm late morning, seen low from the bow.

Her second colour is half on: blue-green topsides and a red bottom reach back from the bow to a painter on a plank, and the rest is still grey primer. A welder kneels at the foot of the stem, where
the keel begins. A gull keeps an old post, and behind the bow lie an open shed with a smaller boat, gold marsh grass and a bend of the bayou.

Once a loop (32 poses on 48 frames): the painter rolls a stroke, lowers the roller and steps back to look; the arc sinks and goes out, the welder lifts the mask, looks at the seam and then up; the
two nod; the mask comes down, the roller is dipped, and both go back to work. The stroke is a wet shine over paint that is there already: it dries away in the pause and comes up under the next pass, so
nothing painted ever goes and the last pose runs into the first. The gull looks about, shakes itself and settles. In the art version a second gull glides over, in at the right and out at the left.

The arc is one steady point that swells by a tenth over 16 poses. Sparks are single pixels that fall, slow and dimming, one or two at a time.

Scale: about 9.5 px a metre at the painter (16 rows standing, 18 with the bandana), so the hull is about 3 m from keel to deck edge amidships and 4 m at the bow: a boat of some 15 m, smaller than the yards' 23 m trawlers.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bayou-la-batre-boatyard'
FRAMES, SPEED = 48, 200
META = {"title": "Boatyard", "category": "creative",
        "description": "A steel fishing boat stands on blocks in a boatyard at Bayou La Batre, Alabama: a painter rolls on the second coat, a welder closes a seam at the keel, and a gull keeps them company. "
                       "#alabama #boats #pixelart"}
# the series' dark text pair, for day skies
TEXT = ('#0A1744', '#520E2C')

pk.register_ramps({
    # ---- the sky, water and yard
    'al_noonsky': pk.make_ramp(['#2C62A6', '#4482C2', '#5C9CD4', '#82B8DE', '#B0D2DE', '#DCE6DA']),
    'al_canvas': pk.make_ramp(['#4A4668', '#807A92', '#B8AAA8', '#E2D0B8', '#FAEBCE', '#FFFAE8']),
    'al_pool': pk.make_ramp(['#0C2848', '#144C70', '#247C98', '#5CAEB4', '#A8D8CC', '#ECF8E6']),
    'al_marsh': pk.make_ramp(['#262A40', '#48483E', '#7E7038', '#BC9A40', '#ECC464', '#FFEAA4']),
    'al_pine': pk.make_ramp(['#102632', '#1C4244', '#32664C', '#648C52', '#A8B46A', '#E8E0A4']),
    'al_sandstone': pk.make_ramp(['#3A2A44', '#6E4E56', '#A87656', '#D49E66', '#F0C88C', '#FFEBC0']),
    # ---- the boat: blue-green topsides, red bottom paint, grey primer
    'al_topside': pk.make_ramp(['#0E2A4A', '#144E6C', '#1C7C8A', '#3CA6A2', '#8CD2C0', '#E4F6E4']),
    'al_paint_red': pk.make_ramp(['#3A1030', '#781C32', '#B83032', '#E45242', '#FB9270', '#FFD6BA']),
    'al_greyprimer': pk.make_ramp(['#2A2C4A', '#4C5068', '#74788A', '#9C9EA4', '#C4C2BC', '#EEE6D6']),
    'al_paint_blue': pk.make_ramp(['#161E4C', '#243E7C', '#3A68AC', '#6A98C8', '#A8C8DC', '#EAF0E8']),
    'al_paint_cream': pk.make_ramp(['#4C4464', '#867A90', '#C0AE9E', '#EAD6B0', '#FDEECA', '#FFFBE8']),
    'al_glass': pk.make_ramp(['#101C36', '#20385A', '#3C6280', '#74949E', '#B8C4B4', '#F6ECC8']),
    # ---- the yard's things; the weld's light and its sparks
    'al_steel': pk.make_ramp(['#1C2640', '#3C4A62', '#66788A', '#96A4A8', '#C8CCC0', '#F4ECD6']),
    'al_iron': pk.make_ramp(['#10122A', '#24263E', '#424458', '#6A6A74', '#A09A94', '#DACCB6']),
    'al_timber': pk.make_ramp(['#241830', '#48303C', '#785040', '#AA7A50', '#DAAC74', '#FADCA8']),
    'al_arc': pk.make_ramp(['#4A4A8C', '#6C84C8', '#9CC0EC', '#CCE6FA', '#EEFAFF', '#FFFFFF']),
    'al_spark': pk.make_ramp(['#401832', '#90302E', '#DC5C2C', '#FF9C3C', '#FFD878', '#FFFADC']),
    'al_rust': pk.make_ramp(['#2A1632', '#582838', '#924030', '#C4643A', '#E89A62', '#FFD2A0']),
    # ---- people and the gull; skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9; hair: black 0-1, browns 2-5, grey white 9-10
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    'al_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'al_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'al_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'al_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'al_burlap': pk.make_ramp(['#362838', '#645044', '#967A54', '#C2A472', '#E2CA9C', '#FAECCA']),
    'al_egret': pk.make_ramp(['#4A4A80', '#7C7CAE', '#B0A8C8', '#E0CED2', '#FFEFDC', '#FFFCF0']),
    'al_pigeon': pk.make_ramp(['#1C2036', '#3E4460', '#6A6E8A', '#969AAC', '#C6C4C4', '#F2EADC']),
})
FINE = ('al_noonsky', 'al_pool')   # quarter steps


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


def curve(pts, at):
    """A smooth curve through points (a, b) with a rising, read at `at`."""
    a, b = np.array(pts, float).T
    m = np.gradient(b, a)
    at = np.clip(at, a[0], a[-1])
    i = np.clip(np.searchsorted(a, at, 'right') - 1, 0, len(a) - 2)
    h = a[i + 1] - a[i]
    t = (at - a[i]) / h
    return (2 * t ** 3 - 3 * t ** 2 + 1) * b[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i] + (3 * t ** 2 - 2 * t ** 3) * b[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1]


def poly(pts):
    """The pixels whose middles lie inside a polygon."""
    on = np.zeros((N, N), bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if y0 != y1:
            on ^= ((y0 <= YY) != (y1 <= YY)) & (XX < x0 + (YY - y0) * (x1 - x0) / (y1 - y0))
    return on


def line(x0, y0, x1, y1):
    """The pixels of a thin line, one a step along its longer side, as (x, y) in order."""
    n = int(max(abs(x1 - x0), abs(y1 - y0)).__ceil__()) or 1
    return [(int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n))) for i in range(n + 1)]


# ---- the people and the gull, drawn by hand

# the painter, facing right to the hull: shoulders to shoes; head, arms and roller are laid on by pose
PAINTER = ['..ytttT..',
           '.yttttTT.',
           '.ytttttT.',
           '.ytttttT.',
           '..tttTT..',
           '..ddddD..',
           '..dddDD..',
           '..dddDD..',
           '..dd.DD..',
           '..dd.DD..',
           '..kkk.kk.']
PHEAD = {
    'up': ['...rrrr..',
           '..rrrrrr.',
           '.RRrrssn.',
           'RRhhsesn.',
           'R.hjsssn.',
           '..hSsssn.',
           '...SSsn..',
           '...SS....'],
    'level': ['..rrrrr..',
              '.Rrrrrrr.',
              'RRRrrrrr.',
              'R.hhsssn.',
              '..hjsesn.',
              '..hSsssn.',
              '...Sssn..',
              '...SS....'],
    'down': ['..rrrrr..',
             '.RRrrrrr.',
             'RRRRrrrr.',
             'R.hhssss.',
             '..hhjsen.',
             '...hSssn.',
             '...SSsn..',
             '...SS....'],
    'smile': ['..rrrrr..',
              '.RRrrrrr.',
              'RRRRrrrr.',
              'R.hhssss.',
              '..hhjsen.',
              '...hSsmn.',
              '...SSms..',
              '...SS....'],
}
PINK = dict(r=('al_cloth_teal', 7.4), R=('al_cloth_teal', 5.4), n=('al_skin', 3.6), s=('al_skin', 2.7), S=('al_skin', 1.7), j=('al_skin', 2.0), h=('al_hair', 0.4), e=('al_hair', 0.0), m=('al_skin', 1.2),
            y=('al_cloth_yellow', 7.6), t=('al_cloth_yellow', 6.4), T=('al_cloth_yellow', 4.6), d=('al_denim', 5.0), D=('al_denim', 3.2), k=('al_iron', 2.4))

# the welder, down on one knee and facing left to the keel
WELDER = ['...cccC....',
          '..cccccC...',
          '..ccccCC...',
          '..cccCCC...',
          '..cccCCC...',
          '.bbbbBBB...',
          'bbbbbBBB...',
          'bb..bBBB...',
          'bb...BBBB..',
          'kkk..BBBBkk']
WHEAD = {
    'mask': ['...HHHH..',
             '..HHHHhh.',
             '.aaaAhhh.',
             '.aaaaAhhh',
             '.gggaAhuh',
             '.aaaaAuu.',
             '..aaaA...',
             '....SS...'],
    'half': ['..aaaAH..',
             '.aaaaAhh.',
             '.gggaAhh.',
             '.aaaAHhhh',
             '..nsejhuh',
             '..nsssuu.',
             '...nsS...',
             '....SS...'],
    'open': ['.aaaaA...',
             'agggaAHh.',
             '.aaaAHhh.',
             '..nssshhh',
             '..nesjhuh',
             '..nsssuu.',
             '...nsS...',
             '....SS...'],
    'smile': ['.aaaaA...',
              'agggaAHh.',
              '.aaaAHhh.',
              '..nssshhh',
              '..nesjhuh',
              '..nsssuu.',
              '...mmS...',
              '....SS...'],
}
WINK = dict(H=('al_hair', 4.0), h=('al_hair', 2.8), u=('al_hair', 1.6), a=('al_cloth_plum', 5.0), A=('al_cloth_plum', 3.0), g=('al_glass', 0.8), n=('al_skin', 7.8), s=('al_skin', 6.8), S=('al_skin', 5.2), j=('al_skin', 5.8), e=('al_hair', 0.0), m=('al_skin', 5.2),
            c=('al_cloth_green', 5.0), C=('al_cloth_green', 3.2), b=('al_denim', 4.2), B=('al_denim', 2.6), k=('al_iron', 2.0))

# the gull, facing right; its feet are on the last row
GULL = {
    'rest': ['..........www..',
             '.........wwweyyo',
             '.........wwww...',
             '.........wwww..',
             '......Ggwwww...',
             '....GGggwwww...',
             '..GGGGgggwww...',
             'kkkGGGGgwwW....',
             '.kkkkGWWWW.....',
             '.......l.l.....',
             '.......l.l.....'],
    'back': ['........www....',
             '.....oyyeww....',
             '........www....',
             '.........www...',
             '......Ggwwww...',
             '....GGggwwww...',
             '..GGGGgggwww...',
             'kkkGGGGgwwW....',
             '.kkkkGWWWW.....',
             '.......l.l.....',
             '.......l.l.....'],
    'puff': ['.........www...',
             '........wwweyyo',
             '......g.wwww...',
             '.....ggwwwwww..',
             '....GGggwwwww..',
             '..GGGGgggwwww..',
             'kkGGGGggggwww..',
             '.kkGGGGggwwW...',
             '..kkkGWWWWW....',
             '.......l.l.....',
             '.......l.l.....'],
    'open': ['kk.....gg......',
             '.GGG..ggg......',
             '.GGGG.ggg..www.',
             '..GGGG.gg.wwweyyo',
             '...GGGGggwwww..',
             '....GGGggwwww..',
             '.....GGggwww...',
             '...wwgggwwwW...',
             '..wwwWWWWWW....',
             '.......l.l.....',
             '.......l.l.....'],
}
GINK = dict(w=('al_egret', 8.8), W=('al_egret', 5.0), g=('al_pigeon', 7.0), G=('al_pigeon', 5.6), k=('al_iron', 1.4), e=('al_hair', 0.0), y=('al_cloth_yellow', 6.4), o=('al_spark', 5.0), l=('al_cloth_yellow', 4.0))
# a second gull, far over the yard, facing right: gliding, banking, one beat
FAR = {'glide': ['kG.......gk.',
                 '.GGg...ggg..',
                 '..Gwwwwwgwwy',
                 '...Wwwwww...'],
       'bank': ['k...........',
                '.GG.....gk..',
                '..GGwwwggwwy',
                '...Wwwwwww..'],
       'beat': ['............',
                '...ggwwgwwwy',
                '..GGwwwwgg..',
                '.kG......gk.']}


# ---- the plan of each version: rows and columns on the panel

# The hull is five smooth lines seen from low by the bow: the deck edge, the stem, the waterline, the chine (where the side turns under) and the keel.
PLAN = {
    True: dict(far=44, sheer=[(-6, 21.4), (10, 20.6), (22, 19), (34, 15.6), (42, 12), (49, 8)], stem=[(8, 49), (16, 47.2), (24, 45.2), (32, 43), (40, 40.4), (45, 37.6), (48, 34)],
               water=[(-6, 34.6), (20, 34), (34, 32.4), (48, 29.4)], chine=[(-6, 41), (12, 40.6), (24, 39.8), (34, 38), (40, 35.6), (48, 31)], keel=48, foot=57,
               plank=51, painter=20, coat=30, welder=(43, 59), arc=(39, 48), post=(3, 55), shed=(50, 27), clouds=[(30, 11, 9, 3.0, 3), (61, 17, 8, 3.0, 5)], house=(-2, 5)),
    False: dict(far=48, sheer=[(-6, 33.6), (10, 33.0), (24, 31.8), (36, 29.6), (44, 27.2), (51, 23)], stem=[(23, 51), (30, 49), (38, 46.4), (45, 43.4), (49, 40.6), (52, 37)],
                water=[(-6, 43.6), (20, 43), (34, 41.6), (50, 38.6)], chine=[(-6, 47.4), (12, 47), (24, 46.4), (34, 45.2), (42, 43), (50, 39)], keel=52, foot=60,
                plank=54, painter=20, coat=30, welder=(46, 62), arc=(42, 51), post=(3, 58), shed=(52, 33), clouds=[(2, 9, 8, 2.8, 3), (62, 13, 7, 2.8, 5)], house=(-2, 20)),
}
SKY = {True: [(0, 2.6), (14, 3.8), (28, 5.4), (40, 8.0)], False: [(0, 3.6), (20, 4.2), (27, 4.8), (44, 8.0)]}


# ---- the yard, still

def sky(art):
    T = Tones()
    T.put(YY >= 0, 'al_noonsky', whole(sky_steps(SKY[art], YY), 4))
    for cx, cy, rx, ry, seed in PLAN[art]['clouds']:
        for dx, dy, r in ((0.55, 0.30, 0.34), (0.80, 0.55, 0.20), (0.16, -0.20, 0.40), (-0.30, 0.10, 0.36), (-0.66, 0.50, 0.26), (0.0, 0.45, 0.5)):
            d = np.hypot((XX - cx - dx * rx) / (r * rx), (YY - cy - dy * ry) / (r * rx * 0.86))
            on = d < 0.90 + 0.22 * vn(XX / 2.0, YY / 1.5, 1.0, seed)
            on &= YY <= np.round(cy + 0.75 * ry + 0.7 * np.sin(XX / 1.9 + seed))
            T.put(on, 'al_canvas', whole(8.0 - 1.5 * (YY - cy - dy * ry) / (r * rx * 0.86) - 0.6 * (YY - cy) / ry, 2))
    return T


def shore(T, art):
    """The far side of the yard: dark pines low on the sky, the gold marsh, a bend of the bayou in it, then the sunny shell ground."""
    far = PLAN[art]['far']
    top = far - 3.6 - 2.2 * vn(XX / 5.0, 0 * XX, 1.0, 5) - 1.2 * vn(XX / 1.8, 0 * XX, 1.0, 6)
    T.put((YY >= np.round(top)) & (YY <= far), 'al_pine', whole(3.4 + 1.4 * (vn(XX / 2.2, YY / 1.6, 1.0, 7) - 0.5) + 0.3 * (far - YY), 2))
    blade = vn(XX / 0.9, YY / 2.2, 1.0, 8) - 0.5
    T.put((YY >= far - 1 - np.round(1.2 * vn(XX / 2.0, 0 * XX, 1.0, 9))) & (YY <= far + 5), 'al_marsh', whole(6.4 + 2.2 * blade - 0.3 * (YY - far), 2))
    bend = far + 1.6 + 0.9 * np.sin(XX / 7.0 + 0.6)
    T.put((YY >= np.round(bend)) & (YY <= np.round(bend + 1.2)), 'al_pool', whole(5.0 + 0.8 * (vn(XX / 3.0, YY, 1.0, 10) - 0.5), 4))
    t = np.clip((YY - far - 4) / (N - far - 5.0), 0, 1)
    grain = 0.6 * (vn(XX / (2 + 3 * t), YY / 0.9, 1.0, 11) - 0.5) + 0.4 * (_hash(XX, YY, 12) - 0.5)
    T.put(YY >= far + 4, 'al_sandstone', whole(6.2 - 1.0 * t + 1.5 * grain, 2))


def shed(T, art):
    """The open shed at the back: a tin roof with one long slope, cool shade under it, a second, smaller boat half inside on her own cradle."""
    x, y = PLAN[art]['shed']
    far = PLAN[art]['far']
    roof = lambda c: y + (c - x) * -0.22 + 2.0
    back = far - 6 + np.round(1.2 * vn(XX / 3.0, 0 * XX, 1.0, 22))
    T.put((XX >= x + 1) & (YY > roof(XX)) & (YY <= back), 'al_iron', whole(2.8 + 0.6 * (vn(XX / 3.0, YY / 4.0, 1.0, 21) - 0.5) - 0.8 * (YY - roof(XX) < 4), 2))
    T.put((XX >= x + 1) & (YY >= far + 3) & (YY <= far + 4), 'al_iron', 3.4)
    T.put((XX >= x - 1) & (YY >= np.round(roof(XX)) - 1) & (YY <= np.round(roof(XX)) + 1), 'al_steel', whole(6.6 - 1.6 * (YY - np.round(roof(XX))), 2))
    T.put(box(x + 1, y + 3, x + 1, far + 4), 'al_timber', 5.4)
    # the small boat, bow to the left, on two blocks
    b = far + 2
    deck = b - 6 - np.clip((x + 9 - XX) / 3.0, 0, 2)
    T.put((XX >= x + 7) & (YY >= b - 11) & (YY <= b - 5), 'al_paint_cream', 6.6)
    T.put((XX >= x + 6) & (YY == b - 11), 'al_paint_blue', 5.0)
    T.put(box(x + 8, b - 9, x + 9, b - 8), 'al_glass', 2.4)
    hull = (YY >= np.round(deck)) & (YY <= b) & (XX >= x + 3 + 0.55 * np.clip(YY - b + 8, 0, 9))
    T.put(hull, 'al_paint_blue', whole(5.0 - 0.4 * (YY - deck), 2))
    T.put(hull & (YY == np.round(deck)), 'al_paint_cream', 8.0)
    T.put(hull & (YY >= b - 1), 'al_paint_red', 2.6)
    T.put(box(x + 9, b + 1, x + 10, b + 3), 'al_timber', 5.4)


def lines(art):
    """The hull's lines on the panel: which pixels are its near side and which the sliver beyond the stem, and the rows of the deck edge, waterline and chine."""
    P = PLAN[art]
    top, water, chine = (curve(P[k], XX) for k in ('sheer', 'water', 'chine'))
    stem = curve(P['stem'], YY)
    y0 = P['stem'][0][0]
    near = (YY >= np.round(top)) & (XX <= stem) & (YY <= P['keel']) & (YY >= y0)
    # the far bow, seen past the stem: widest near the top, gone where the stem turns under
    t = np.clip((YY - y0) / (P['stem'][-1][0] - y0), 0, 1)
    wide = 6.0 * np.sin(np.pi * np.clip(t * 0.86 + 0.16, 0, 1)) ** 0.8 * (1 - t) ** 0.35
    beyond = (XX > stem) & (XX <= stem + wide) & (YY >= y0 + 0.62 * (XX - P['stem'][0][1])) & (YY <= P['keel'])
    return near, beyond, top, water, chine, stem


def coated(art):
    """What the second colour has reached: the topsides from the bow back to the painter, in roller strokes of unlike length, and the red bottom, which went on first and further."""
    c = PLAN[art]['coat']
    n = np.floor((XX - 1) / 4.0)
    return XX >= c + np.round(2.5 * _hash(n * 0, np.floor(YY / 3.0), 31)), XX >= c - 18 + np.round(3 * _hash(n * 0, np.floor(YY / 2.0), 32))


def boat(T, art):
    P = PLAN[art]
    near, beyond, top, water, chine, stem = lines(art)
    side, bottom = near & (YY < np.round(water)), near & (YY >= np.round(water))
    under = near & (YY >= np.round(chine))
    painted, red = coated(art)
    rail = 3 if art else 2
    plate = _hash(np.floor((XX + 3 * np.floor((YY - top) / 7.0)) / 9.0), np.floor((YY - top) / 7.0), 33) - 0.5
    t = np.clip((YY - top) / np.maximum(water - top, 1), 0, 1)
    glow = 0.9 * np.clip(1 - (stem - XX) / 26.0, 0, 1)
    T.put(side, 'al_greyprimer', whole(6.4 - 1.3 * t + 0.8 * plate, 2))
    T.put(side & painted, 'al_topside', whole(5.0 - 1.5 * t + glow + 0.3 * plate, 2))
    T.put(bottom, 'al_greyprimer', whole(4.4 + 0.6 * plate, 2))
    T.put(bottom & red, 'al_paint_red', whole(4.4 + 0.5 * glow, 2))
    T.lift(under, whole(-1.6 - 0.12 * (YY - chine), 2))
    # welded seams, still to be seen in the primer
    for x, a, b in ((4, 0.30, 0.95), (15, 0.12, 0.55), (22, 0.55, 1.0)):
        T.lift(side & ~painted & (XX == x) & (t >= a) & (t <= b), -1.0)
    T.put(beyond, 'al_topside', whole(2.4 - 0.8 * (YY - P['stem'][0][0]) / 20.0, 2))
    T.put(beyond & (YY >= np.round(curve(P['water'], np.full((N, N), P['stem'][0][1])))), 'al_paint_red', 2.2)
    T.put(near & (XX >= np.floor(stem)) & (YY > P['stem'][0][0]), 'al_topside', 7.0)
    T.put(near & (XX >= np.floor(stem)) & (YY >= np.round(water)), 'al_paint_red', 6.0)
    # the deck edge: a cream cap, and a rubbing strake below it
    T.put(near & (YY == np.round(top)), 'al_paint_cream', 7.4)
    T.put(near & (YY == np.round(top) + 1 + rail), 'al_paint_cream', whole(5.6 + 0 * XX, 2))
    T.put(near & (YY == np.round(top) + 2 + rail), 'al_topside', 2.4)
    T.put(beyond & (YY < P['stem'][0][0] + 0.62 * (XX - P['stem'][0][1]) + 1), 'al_paint_cream', 4.0)


def wheelhouse(T, art):
    """The wheelhouse, cut by the panel's edge, one band of glass; in the art version a raked mast behind it with one boom topped up."""
    x, y = PLAN[art]['house']
    sheer = curve(PLAN[art]['sheer'], XX)
    if art:
        for a, b, s in (((13, 20), (17, 1), 4.0), ((14, 18), (33, 4), 5.0)):
            for px, py in line(*a, *b):
                T.dot(px, py, 'al_steel', s + 1.4)
                T.dot(px + 1, py, 'al_steel', s - 1.6)
    end = x + 12
    T.put(box(0, y + 1, end, 63) & (YY < np.round(sheer)), 'al_paint_cream', whole(7.0 - 0.06 * (YY - y), 2))
    T.put(box(end - 1, y + 1, end, 63) & (YY < np.round(sheer)), 'al_paint_cream', 4.6)
    T.put(box(0, y, end + 2, y), 'al_paint_cream', 8.8)
    T.put(box(0, y + 1, end + 1, y + 1), 'al_paint_cream', 3.6)
    T.put(box(0, y + 4, end - 3, y + 7), 'al_glass', whole(2.4 + 0.4 * (YY - y - 4), 2))


def standing(T, art):
    """What the boat stands on: cribs of heavy timbers under the keel and a steel prop at the turn of the side, and the shade under all of it."""
    P = PLAN[art]
    k, f = P['keel'], P['foot']
    d = (XX - 16) / 32.0
    on = (YY > k + 2 + 1.0 * vn(XX / 6.0, 0 * XX, 1.0, 41)) & (YY <= f + 1.6 - 5.0 * np.clip(d, 0, 2) ** 4 + 1.2 * vn(XX / 5.0, 0 * XX, 1.0, 42))
    T.put(on & (XX < P['welder'][0] + 7), 'al_iron', whole(2.6 + 0.8 * (vn(XX / 3.0, YY / 1.0, 1.0, 43) - 0.5) + 0.12 * (YY - k), 2))
    for x, w in ((-2, 8), (20, 8), (33, 5)):
        for j, y in enumerate(range(k + 1, f + 1)):
            r = j // 2
            in_ = r % 2
            a, b = x + in_, x + w - 1 - in_
            T.put(box(a, y, b, y), 'al_timber', whole(5.2 - 1.6 * (j % 2) - 0.8 * ((XX - a) / w), 2))


def scaffold(T, art):
    """One broad plank on a steel drum and a trestle, with a paint tray and a tin on it."""
    P = PLAN[art]
    y, x0, x1 = P['plank'], 13, 35
    T.put(box(15, y + 2, 20, P['foot'] + 1), 'al_paint_blue', whole(5.4 - 0.7 * np.abs(XX - 16.5), 2))
    for j in (y + 2, y + 5, P['foot'] + 1):
        T.lift(box(15, j, 20, j), 1.4 if j < P['foot'] else -1.0)
    for x in (30,):
        for px, py in line(x, y + 2, x - 2, P['foot'] + 2):
            T.dot(px, py, 'al_steel', 6.4)
        for px, py in line(x + 1, y + 2, x + 3, P['foot'] + 2):
            T.dot(px, py, 'al_steel', 4.4)
    T.put(box(x0, y, x1, y), 'al_timber', 8.4)
    T.put(box(x0, y + 1, x1, y + 1), 'al_timber', 4.8)
    T.put(box(15, y - 3, 17, y - 1), 'al_steel', 6.4)
    T.put(box(17, y - 3, 17, y - 1), 'al_steel', 4.4)
    T.put(box(15, y - 3, 17, y - 3), 'al_topside', 6.4)
    T.put(box(30, y - 1, 35, y - 1), 'al_steel', 7.4)


_STILL = {}


def still(art):
    if art not in _STILL:
        T = sky(art)
        shore(T, art)
        shed(T, art)
        standing(T, art)
        wheelhouse(T, art)
        boat(T, art)
        scaffold(T, art)
        _STILL[art] = T
    return _STILL[art]


# ---- the story, 32 poses a loop

def between(p, keys):
    """A value at pose p from (pose, value) keys, straight between them."""
    return float(np.interp(p, [k for k, _ in keys], [v for _, v in keys]))


# how far down the side the roller is (0 the top of the stroke, 1 its foot, 2 the pole at rest, 3 in the tray), pose by pose
ROLL = [0.0, 0.3, 0.6, 0.9, 0.6, 0.3, 0.7, 1.4] + [2.0] * 12 + [2.6, 3.0, 2.6, 1.8, 0.9, 0.5, 0.1, 0.4, 0.7, 0.9, 0.6, 0.3]
WET = [(0, 1.0), (6, 1.0), (20, 0.0), (23, 0.0), (26, 1.0), (32, 1.0)]
ARC = [(0, 1.0), (9, 1.0), (12, 0.0), (22, 0.0), (25, 1.0), (32, 1.0)]


def wet(T, art, p):
    """The stroke: a wet shine over paint that is there already. It comes up under the roller and dries away again, and nothing painted goes."""
    P = PLAN[art]
    near, _, top, water, _, _ = lines(art)
    painted, _ = coated(art)
    x = P['painter'] + 16
    on = near & painted & (XX >= x) & (XX <= x + 4) & (YY >= np.round(top) + (6 if art else 4)) & (YY < np.round(water))
    T.lift(on, whole(1.6 * between(p, WET), 2))


def limb(T, a, b, c, cloth, skin, sleeve=0.5):
    """An arm two pixels thick from shoulder a by elbow b to hand c, the cloth as far as `sleeve`."""
    pts = line(*a, *b)[:-1] + line(*b, *c)
    for i, (x, y) in enumerate(pts):
        name, s = cloth if i < sleeve * len(pts) else skin
        T.dot(x, y, name, s)
        T.dot(x, y + 1, name, s - 1.0)


def painter(T, art, p):
    P = PLAN[art]
    top = curve(P['sheer'], np.array([P['painter'] + 18.0]))[0] + (8 if art else 5)
    back = 2 if 8 <= p < 19 else 1 if p in (7, 19) else 0          # a step back to look at it
    x, foot = P['painter'] - back, P['plank'] - 1
    sh = foot - len(PAINTER) + 1
    down = ROLL[p]
    hold, dip = (P['painter'] + 15, sh - 2), (P['painter'] + 12, P['plank'] - 2)
    end = curve(P['water'], np.array([P['painter'] + 18.0]))[0] - 3   # the stroke stays on its own colour, clear of the red
    if down <= 1:
        tip = (P['painter'] + 17, int(round(top + (end - top) * down)))
    elif down <= 2:                                                # between the stroke's foot and the pole at rest
        tip = tuple(int(round(a + (b - a) * (down - 1))) for a, b in zip((P['painter'] + 17, end), hold))
    else:                                                          # and from there down into the tray
        tip = tuple(int(round(a + (b - a) * (down - 2))) for a, b in zip(hold, dip))
    low = (x + 8, sh + 2 + 0.6 * max(0, down - 2))
    d = np.hypot(tip[0] - low[0], tip[1] - low[1])
    ux, uy = (tip[0] - low[0]) / d, (tip[1] - low[1]) / d
    grip = (low[0] + 5.5 * ux, low[1] + 5.5 * uy)
    limb(T, (x + 6, sh + 1), ((x + 7 + grip[0]) / 2, max(sh + 2, grip[1])), grip, ('al_cloth_yellow', 4.6), ('al_skin', 1.8))
    T.sprite(PAINTER, x, foot, PINK)
    head = 'up' if down < 1.5 or 7 <= p < 13 else 'level' if p in (13, 19, 22) else 'smile' if p in (16, 17, 18) else 'down'
    T.sprite(PHEAD[head], x, sh - 1 + (1 if p == 16 else 0), PINK)
    for px, py in line(low[0], low[1], tip[0], tip[1] + 1):
        T.dot(px, py, 'al_timber', 8.6)
    limb(T, (x + 3, sh + 1), (x + 4, sh + 2), low, ('al_cloth_yellow', 8.4), ('al_skin', 3.4), 0.34)
    T.dot(grip[0], grip[1], 'al_skin', 3.6)
    T.dot(grip[0], grip[1] + 1, 'al_skin', 2.6)
    for i in range(5):
        T.dot(tip[0] - 1 + i, tip[1], 'al_topside', 8.6)
        T.dot(tip[0] - 1 + i, tip[1] + 1, 'al_topside', 6.6)


def welder(T, art, p):
    """Down on one knee; the near arm is 6.4 px from the shoulder over the elbow to the glove, at the seam and on the knee."""
    P = PLAN[art]
    x, foot = P['welder']
    ax, ay = P['arc']
    sh = foot - len(WELDER) + 1
    head = 'mask' if p < 12 or p >= 22 else 'half' if p in (12, 21) else 'smile' if 16 <= p < 19 else 'open'
    T.sprite(WELDER, x, foot, WINK)
    T.sprite(WHEAD[head], x, sh - 1 + (1 if p == 17 else 0), WINK)
    if p < 12 or p >= 22:                                          # both gloves up at the seam, the torch in them
        limb(T, (x + 4, sh + 1), (x + 2, sh + 2), (ax + 3, ay + 1), ('al_cloth_green', 7.0), ('al_rust', 5.0), 0.6)
        T.dot(ax + 4, ay + 1, 'al_rust', 5.0)
        T.dot(ax + 2, ay + 1, 'al_steel', 3.0)
    else:                                                          # the gloves at rest on the knee
        limb(T, (x + 4, sh + 1), (x + 3, sh + 4), (x, sh + 5), ('al_cloth_green', 7.0), ('al_rust', 5.0), 0.7)
        T.dot(x, sh + 4, 'al_rust', 5.0)


def weld(T, art, p):
    """The arc: one steady point that swells and sinks slowly, its cool light on the steel, and a few sparks that fall and die."""
    ax, ay = PLAN[art]['arc']
    a = between(p, ARC)
    if a <= 0:
        return
    s = a * (0.9 + 0.1 * np.cos(2 * np.pi * p / 16.0))
    d = np.hypot(XX - ax, YY - ay)
    T.lift((d < 5.5) & (d > 1), whole(2.4 * s * np.clip(1 - d / 5.5, 0, 1), 2))
    T.put(box(ax, ay, ax + 1, ay + 1), 'al_arc', 3 + 6 * s)
    T.dot(ax - 1, ay, 'al_arc', 1 + 3 * s)
    T.dot(ax, ay - 1, 'al_arc', 1 + 3 * s)
    for k, (t0, dx, life) in enumerate(SPARKS):
        t = (p - t0) % BEATS
        if t < life and a > 0.5:
            T.dot(ax + dx * (t + 1) / life, ay + 2 + 0.35 * t + 0.28 * t * t, 'al_spark', 6.4 - 0.9 * t)


SPARKS = [(0, -5, 5), (3, 2, 4), (6, -3, 4), (25, -4, 5), (28, 1, 4), (30, -2, 4)]


def post(T, art):
    x, y = PLAN[art]['post']
    T.put(box(x + 1, y, x + 6, 63), 'al_timber', whole(5.6 - 0.75 * (XX - x - 1) + 0.8 * (vn(XX, YY / 4.0, 1.0, 51) - 0.5), 2))
    T.put(box(x, y, x + 7, y), 'al_timber', 8.0)


def gull(T, art, p):
    x, y = PLAN[art]['post']
    pose, dx = GULLS[p]
    T.sprite(GULL[pose], x - 4 + dx, y - 1, GINK)


GULLS = [('rest', 0)] * 9 + [('back', 0)] * 3 + [('rest', 0), ('puff', 0), ('open', 0), ('open', 0), ('puff', 0), ('puff', 0)] + [('rest', -1)] * 6 + [('back', -1)] * 3 + [('rest', 0)] * 5


def far_gull(T, art, p):
    """Another gull glides over the yard once a loop, in at the right and out at the left (art version only: the clock's sky stays still)."""
    if art and 12 <= p < 28:
        pose = 'beat' if p in (12, 20) else 'bank' if p in (13, 21) else 'glide'
        T.sprite(FAR[pose], 64 - 5 * (p - 12), 4 + int(round(np.sin(p / 3.0))), GINK, True)


def scene(p, art, k=None):
    im = np.zeros((N, N, 3))
    T = still(art).copy()
    far_gull(T, art, p)
    wet(T, art, p)
    weld(T, art, p)
    painter(T, art, p)
    welder(T, art, p)
    post(T, art)
    gull(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene(beat(k), art, k), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'yard')


if __name__ == '__main__':
    skies = {'late morning': [(y, pk.shade('al_noonsky', s)) for y, s in SKY[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
