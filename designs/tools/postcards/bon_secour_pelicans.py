"""bon-secour-pelicans: brown pelicans at a calm inlet at Bon Secour, Alabama, at late dusk, one of them folding up to dive, a great blue heron on the sandbar turning its head to follow it; on a 64x64
LED panel.

The picture. We stand low on the inside of the inlet and look west past the dunes to the open Gulf. The sun has gone: the sky is lilac blue overhead and apricot low down at the left, with a few long
thin clouds lit from below. The water is very still and holds the same colours, apricot in the inlet's mouth, lilac and slate toward us. On the right broad white dunes lie in cool shade, the last
light only along their crests, with a low dark pine wood behind. Near us are the shoulder of another dune with sea oats bending over it, and a wet sandbar with a tide pool and a few shells.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A pelican tips over with its wings half open (the first frame), folds as it falls, neck drawn back and wings bent, and
stretches out behind its bill just above the water: a small splash, spreading rings. It bobs up, points its bill down so that the water runs out of the pouch, tips it up to swallow, rests, opens its
wings and takes off with a few beats. It climbs to the left, swings round, crosses to the right, swings round again and comes back to where it tips over. A second pelican floats with its bill on its
breast, and the ring lifts it once. A third glides past low over its own double. The heron looks up at the falling bird, lowers its head at the splash, watches the catch, and looks up again as the
bird climbs.

How the loop closes. The diving bird is on the panel in every pose except the one it spends under its splash, and its last pose, a level glide, runs straight into the first. The gliding bird leaves
the picture at the left edge, comes back far out over the Gulf, small, flying the other way, passes behind the dunes, and comes in again at the right edge: one bird flying round the dunes, whose way
behind them is not seen. The sea oats and the breathing of the water run whole cycles.

The face. The picture is laid out again for it: the horizon ten rows lower, clock and date on plain lilac blue, and the circling, the dive and the splash all from row 28 down.

The place, from written sources: the refuge's own pages and brochure and an encyclopedia (white dunes with sea oats, pines behind them, sheltered water, pelicans and great blue herons), and for the
dive a bird guide and a study of the birds' plunge (the head is drawn in, the body rolls to the left as it falls). The inlet itself, its dunes and the view are invented.

Scale. One eye height a version: 2.0 m above the water in the art, 1.5 m on the face, so a row's distance below the horizon gives the pixels to a metre. Heron, 1.1 m: 16.5 px a metre at its feet in
the art, 16 on the face, 18 rows to the crown and 17 with the head lowered. The diving pelican, 1.2 to 1.3 m from bill to tail: 11 px a metre where it meets the water, 14 px level and 18 to 19 px
along its slant folded, about a third too long so that bill, bent wing and tail can be told apart. The floating bird is about 1.3 times and the glider 1.6 times true size. The dive falls about 3 m in
the art and 2 m on the face; the real one is often from 10 m or more. The dunes stand about 5 m high.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bon-secour-pelicans'
FRAMES, SPEED = 48, 200
META = {"title": "Brown Pelicans", "category": "nature",
        "description": "Late dusk on a calm inlet at Bon Secour, Alabama: a brown pelican folds and dives, others glide and float on the lilac water, and a great blue heron on the sandbar turns to watch. "
                       "#alabama #pelicans #pixelart"}
# the series' light text pair, for dusk skies
TEXT_LIGHT = ('#FFF6E8', '#FFD98C')

pk.register_ramps({
    'al_dusk': pk.make_ramp(['#1E1C4A', '#38306A', '#644684', '#A4628E', '#E48E92', '#FFC6A0']),
    'al_after': pk.make_ramp(['#262C5C', '#444A80', '#7470A0', '#B68A9C', '#F2AA7C', '#FFDC9C']),
    'al_foam': pk.make_ramp(['#5A5682', '#8C82A6', '#C0AEBC', '#EACEC0', '#FFE8C8', '#FFF8E4']),
    'al_sand': pk.make_ramp(['#565074', '#8E84A0', '#C4B2B6', '#EAD4C0', '#FAEBD2', '#FFF9EA']),
    'al_pine': pk.make_ramp(['#102632', '#1C4244', '#32664C', '#648C52', '#A8B46A', '#E8E0A4']),
    'al_spanishmoss': pk.make_ramp(['#2A3450', '#4A5A66', '#768474', '#A6A882', '#DEC48C', '#FFECB4']),
    'al_seaoats': pk.make_ramp(['#3A3444', '#6A5C48', '#A48A50', '#D4B466', '#F2D890', '#FFF4C8']),
    'al_paint_yellow': pk.make_ramp(['#4E2E3A', '#98622E', '#DC9E2E', '#FCCC4A', '#FFE890', '#FFF9D6']),
    'al_heron': pk.make_ramp(['#161C32', '#323E5A', '#5A6C84', '#8A9AA6', '#C4CAC4', '#FAF2DE']),
    'al_pelican': pk.make_ramp(['#1E1A2C', '#403844', '#6E6262', '#A08E7A', '#D4C09C', '#FCF0CE']),
    # added here. the inlet at late dusk, the sky lying in it: ink violet (0-2), slate lilac (3-5), mauve (6), rose apricot (7-8), the last light (10)
    'al_inlet': pk.make_ramp(['#1C2146', '#34396A', '#575686', '#86709A', '#C68C94', '#F6BE90']),
    # sand still wet from the tide, in shade: plum (0-2), mauve brown (3-5), and the sheen of the sky in it (7-10)
    'al_wetsand': pk.make_ramp(['#282344', '#443A5A', '#6A5872', '#957A86', '#C89C92', '#F4CAA0']),
    # a bill in low light
    'al_bill': pk.make_ramp(['#33263C', '#5E4650', '#8E6A62', '#BC9276', '#E2BC92', '#FBE4BC']),
})
FINE = ('al_after', 'al_dusk', 'al_foam', 'al_sand', 'al_inlet', 'al_wetsand')   # quarter steps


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the pelicans: fixed hand-drawn sprites, all facing left, never rotated. The last row given is the lowest.
# H cream head, y its yellow crown, e the eye, n the dark neck, k K the bill in shade and lit, u the full pouch, W w the silver wing in light and shade,
# B b the brown body, d its dark underside, P the dark flight feathers, t the short tail

PELICAN = {
    # wings held out and a little bowed, head drawn back on the shoulders
    'glide': ['..........PPP..',
              '........wwPP...',
              '...yH..wWw.....',
              'KKKHeHnBWBBBtt.',
              '..kkknBWWWBbtt.',
              '.....dbWWWwd...',
              '........wWWPP..',
              '..........PPPPP'],
    'up': ['..........PP...',
           '.........PPPP..',
           '........wWPP.P.',
           '...yH..wWWPP...',
           'KKKHeHnWWWwBtt.',
           '..kkknBBWBBbtt.',
           '.....dbbbbbd...'],
    'down': ['...yH..........',
             'KKKHeHnBBBBBtt.',
             '..kkknWWWWBbtt.',
             '.....dWWWwbd...',
             '......wWWPP....',
             '......wWPPP....',
             '.......PPP.....'],
    # swinging round: the bird seen from in front of one wing, foreshortened
    'bank': ['.........PP.',
             '........wPP.',
             '.yH...wWwP..',
             'KHeHnBWWBt..',
             '.kknBWWbt...',
             '...wWWdd....',
             '..PWw.......',
             '.PPP........',
             '.PP.........'],
    # tipping over: the bill goes down, the wings half open
    'tip': ['.........PP....',
            '.....PP.PPPP...',
            '.....PPwWPPP...',
            '......PWWPPP...',
            '......wWWPP..t.',
            '.....nWWWwBBtt.',
            '....nnBWWBBBt..',
            '..yHHnBBwBbb...',
            '.HHeHnBBbbd....',
            '.KKHHkbbd......',
            'KKkuk..........',
            'KKk............',
            'Kk.............'],
    # falling: the wings closing
    'half': ['.........P.....',
             '........PP.....',
             '.....P.PPP..t..',
             '.....PPwPP.tt..',
             '.....PwWPPBBt..',
             '.....PWWwBBb...',
             '.....WWWBBBb...',
             '....nWWwBBb....',
             '....nnWBBb.....',
             '..yHHnBBb......',
             '..HeHHnd.......',
             '..KKHHk........',
             '.KKkuk.........',
             '.KKk...........',
             'KKk............',
             'Kk.............'],
    # folded: neck drawn back on the shoulders, the near wing bent, its wrist forward and its tip past the tail, a sliver of the far one
    'fold': ['..........P.',
             '.........PP.',
             '.........P.t',
             '........PPtt',
             '.......wPBBt',
             '......PwwBBb',
             '.....PWwwBBb',
             '.....PWWwBb.',
             '.....nWWBb..',
             '....nnnBb...',
             '...yHHnb....',
             '..HHeHk.....',
             '..KKHHk.....',
             '.KKkuk......',
             '.KKk........',
             'KKk.........',
             'Kk..........'],
    # just above the water: stretched out behind the bill
    'spear': ['........P.',
              '.......PP.',
              '.......P.t',
              '......PPtt',
              '......wPBt',
              '......wPBb',
              '.....WwPBb',
              '.....WWBb.',
              '.....WwBb.',
              '....nnBBb.',
              '....nnBb..',
              '...yHHn...',
              '...HeHHk..',
              '...KKHk...',
              '..KKuk....',
              '..KKk.....',
              '.KKk......',
              '.Kk.......']}

FLOAT = {
    # resting, the bill laid on the breast
    'rest': ['...yHH.......',
             '..HHeHn......',
             '..KKkHn......',
             '.KKk.nn.wWw..',
             '.KK.nnBWWWWBt',
             'KK.BBBBBwwBPt',
             '...bBBBBbbd..'],
    # just up from the dive: low, wet, the wings coming in
    'surface': ['........PP...',
                '...yH..WwPP..',
                'KK.HeHnWWwwP.',
                '.KKKHnBWWwwBt',
                '..uuuBBBBbbd.'],
    # the bill points down, the water runs out of the pouch
    'drain': ['....yHHn.....',
              '....HeHnn....',
              '...KKHnnn....',
              '...KKuunwWWw.',
              '..KKuu.BWWWtt',
              '..KKu.BBwwPt.',
              '..Kk.bBBBbd..'],
    # and up it goes, to swallow
    'swallow': ['.K...........',
                '.KK..........',
                '..KKH........',
                '..uKeHy......',
                '...uuHHn.....',
                '....uunn.....',
                '.....nnwWWw..',
                '.....nBWWWBtt',
                '....BBBwwBPt.',
                '....bBBBbbd..'],
    # the wings open for the start
    'open': ['.......PPPP.',
             '......wWPPP.',
             '..yH..WWPP..',
             'KKHeHnWWWP..',
             '..kknBWWBBtt',
             '....bBBBbbt.',
             '.....bbbd...'],
}

COAT = dict(H=('al_pelican', 9.6), y=('al_paint_yellow', 7.4), e=('al_pelican', 0.0), n=('al_pelican', 1.0), K=('al_bill', 6.6), k=('al_bill', 2.2), u=('al_bill', 5.0),
            W=('al_pelican', 6.4), w=('al_pelican', 4.8), B=('al_pelican', 3.4), b=('al_pelican', 2.4), d=('al_pelican', 1.2), P=('al_pelican', 0.6), t=('al_pelican', 1.8))

# the glider, farther out: 11 px from bill to tail
FAR = {'glide': ['........PP.',
                 '.....wWP...',
                 '.yH.wWw....',
                 'KKenBWBBtt.',
                 '..kbWWWbd..',
                 '......wWPPP']}

# ---- the great blue heron, facing left: a slate body on long legs, a pale neck in an S, a dagger bill, a black plume
# s S the slate wing in shade and lit, g the grey neck, p its pale front, h the white face, c the black crown and plume, e the eye, Y y the bill, l m the legs, f the ragged feathers of the breast

HERON_BODY = ['...pgSSss....',
              '...fgSSsssd..',
              '...ffSssssddd',
              '....fsssssdd.',
              '......ssdd...',
              '......l..m...',
              '......l..m...',
              '......l..m...',
              '......l..m...',
              '......l..m...',
              '.....ll.mm...']
HERON_NECK = {
    'level': ['....ccc.....',
              'YYYYehcc....',
              '...yhhg.c...',
              '.....pg.....',
              '.....pg.....',
              '....pgg.....',
              '...pgg......'],
    'up': ['Y...........',
           '.YY.cc......',
           '..YYehcc....',
           '...yhhg.c...',
           '.....pg.....',
           '.....pg.....',
           '....pgg.....',
           '...pgg......'],
    'low': ['...ccc......',
            '...ehhcc....',
            'YYYyhhgc....',
            '....pg......',
            '....pgg.....',
            '...pgg......']}
PLUME = dict(s=('al_heron', 2.8), S=('al_heron', 4.6), d=('al_heron', 1.4), g=('al_heron', 4.4), p=('al_heron', 8.0), h=('al_heron', 9.0), c=('al_heron', 0.2), C=('al_heron', 1.0), e=('al_heron', 0.0),
             Y=('al_paint_yellow', 5.4), y=('al_paint_yellow', 3.8), f=('al_heron', 7.0), l=('al_heron', 0.8), m=('al_heron', 0.0))

# far out over the Gulf
SPECK = ['..PP.', '.wWP.', 'KHBBt']

# the water thrown up by the dive, pose by pose
SPLASH = [['.f...........',
           '..f.......f..',
           '.fFf....fFf..',
           'ffFFFffFFFFff'],
          ['...f....f....',
           '.f..f.......f',
           '..f.fFf..ff..',
           '.fFfFFFffFf..',
           'ffFFFFFFFFFff'],
          ['.....f...f...',
           '.f..ff....f..',
           '..fFFFf.ff...',
           'ffFFfFFFFFfff'],
          ['..ff.fFFff.f.']]
# ---- the plan of each version: rows and columns on the panel

# far: the horizon, the first row of water in the inlet's mouth; sky: stops on al_after; shore: the foot of the dunes; dive: the column and row where the pelican meets the water;
# path: where the middle of the flying pelican is, pose by pose; glide: the glider's lowest row and the row of its water; out: the lowest row of the bird far out; rest: the floating pelican; heron: first column, foot
PLAN = {
    True: dict(far=28, sky=[(0, 0.4), (9, 1.4), (17, 3.0), (23, 5.2), (28, 7.8)], glow=0,
               clouds=[(12, 12.0, 21, 1.5, 3), (52, 6.4, 19, 1.3, 5), (36, 17.6, 15, 1.1, 8), (3, 21.0, 14, 1.2, 11), (62, 13.0, 9, 1.0, 14)],
               pines=[(27, 27.4), (32, 24.6), (38, 23.0), (45, 21.0), (52, 19.4), (58, 18.8), (64, 18)],
               dunes=[([(21, 29.6), (27, 28.4), (34, 26.2), (42, 23.6), (49, 22.4), (56, 23.2), (64, 25.6)], 1.9, 21), ([(34, 33), (38, 31), (43, 29.2), (48, 28.8), (53, 30), (58, 32), (62, 34)], 2.7, 23)],
               shore=[(0, 28), (21, 28.6), (30, 31), (42, 33.0), (64, 34.4)], dive=(21, 50),
               path={0: (31, 17), 1: (28, 29), 2: (24, 40), 3: (22, 53), 18: (20, 45), 19: (17, 39), 20: (13, 33), 21: (10, 28), 22: (8, 23), 23: (11, 19), 24: (16, 17), 25: (22, 14), 26: (28, 12), 27: (34, 10), 28: (40, 9),
                     29: (44, 8), 30: (41, 8), 31: (36, 12)},
               phase=4, away=(17, 4), glide=(36, 38), out=25, rest=(32, 45), heron=(49, 61),
               bar=[(0, 61), (12, 60.8), (22, 59), (32, 56.4), (44, 54), (54, 53), (64, 52.6)], pool=[(36, 60.0, 7.4, 1.9), (43, 58.8, 5.0, 1.5)],
               near=(0, 63, 19)),
    False: dict(far=38, sky=[(0, 0.2), (12, 1.2), (25, 2.7), (30, 4.4), (34, 6.0), (38, 7.8)], glow=28,
                clouds=[(10, 30.6, 17, 1.0, 3), (46, 28.4, 10, 0.7, 8), (4, 34.4, 12, 0.9, 11)],
                pines=[(28, 38.4), (34, 36.2), (40, 34.2), (46, 32.6), (52, 31.8), (58, 31), (64, 30.2)],
                dunes=[([(21, 38.8), (27, 37.8), (34, 36), (42, 34), (49, 33), (56, 33.6), (64, 35.4)], 1.9, 21), ([(34, 41.6), (38, 40), (43, 38.6), (48, 38.2), (53, 39.2), (58, 40.8), (62, 42.6)], 2.7, 23)],
                shore=[(0, 38), (21, 38.4), (30, 40.6), (42, 42.0), (64, 43.2)], dive=(21, 54),
                path={0: (23, 36), 1: (22, 38), 2: (21, 44), 3: (20, 57), 18: (20, 49), 19: (17, 44), 20: (13, 39), 21: (9, 35), 22: (7, 33), 23: (9, 32), 24: (13, 33), 25: (18, 32), 26: (22, 32), 27: (25, 32), 28: (27, 32),
                      29: (28, 33), 30: (26, 32), 31: (23, 34)},
                phase=5, away=(17, 4), glide=(42, 46), out=35, rest=(32, 52), heron=(49, 62),
                bar=[(0, 62), (12, 62), (22, 61), (32, 59.4), (44, 57.6), (54, 56.8), (64, 56.4)], pool=[(36, 61.6, 7, 1.3), (43, 60.8, 4.6, 1.1)],
               near=(0, 63, 13)),
}

_STILL = {}


# ---- sky, pines and dunes

def sky(art):
    """Late dusk after the sun has gone: lilac blue overhead, apricot low at the left over the open Gulf, a few long thin clouds lit from below."""
    P = PLAN[art]
    T = Tones()
    warm = np.clip(1 - np.hypot((XX - 6) / 2.6, YY - P['far']) / 15.0, 0, 1) * np.clip((YY - P['glow']) / 6.0, 0, 1) ** (not art)
    cool = np.clip((XX - 26) / 38.0, 0, 1) * np.clip((YY - P['glow'] + 1) / 8.0, 0, 1) * (YY >= P['glow'])
    step = sky_steps(P['sky'], YY)
    T.put(YY >= 0, 'al_after', whole(step + 1.1 * warm - 1.0 * cool, 4))
    for cx, cy, half, thick, seed in P['clouds']:
        u = (XX - cx) / half
        y = cy + 0.7 * np.sin(u * 2.0 + seed) + 0.8 * (vn(XX / 7.0, 0 * XX, 1.0, seed) - 0.5)
        w = thick * (1 - np.abs(u) ** 1.5) * (0.4 + 0.9 * vn(XX / 5.0, 0 * XX, 1.0, seed + 1))
        on = (np.abs(YY - y) < w) & (np.abs(u) < 1)
        base = float(np.interp(cy, [q for q, _ in P['sky']], [v for _, v in P['sky']]))
        T.put(on, 'al_dusk', whole(np.clip(base + 0.9, 2.6, 5.4), 4))
        under = on & ~shifted(on, 0, -1)
        T.put(under & (vn(XX / 4.0, 0 * XX, 1.0, seed + 2) > 0.3), 'al_dusk', whole(np.clip(base + 3.2 - 0.02 * XX, 5.0, 8.6), 4))
    return T


def pines(T, art):
    """The woods behind the dunes, low and dark: flat-topped pines of unlike height, thinning out toward the inlet's mouth."""
    P = PLAN[art]
    top = curve(P['pines'], XX) + 2.6 * (vn(XX / 3.1, 0 * XX, 1.0, 61) - 0.5) + 1.8 * (vn(XX / 1.4, 0 * XX, 1.0, 62) - 0.5)
    on = (YY >= np.round(top)) & (YY < P['far'] + 1) & (XX > P['pines'][0][0])
    T.put(on, 'al_pine', whole(0.8 + 1.7 * (vn(XX / 2.4, YY / 1.3, 1.0, 63) - 0.35), 2))
    T.lift(on & ~shifted(on, 0, 1) & (vn(XX, 0 * XX, 2.0, 64) > 0.4), 0.8)


def dunes(T, art):
    """White dunes in cool shade, broad and rounded, the last light along the crests where they turn to the west (left)."""
    P = PLAN[art]
    foot = curve(P['shore'], XX)
    for pts, tone, seed in P['dunes']:
        x = np.arange(-2, N + 2, dtype=float)
        line = curve(pts, x)
        line = np.convolve(np.pad(line, 3, mode='edge'), np.ones(7) / 7, 'valid')
        crest = np.interp(XX, x, line)
        slope = np.interp(XX, x, np.gradient(line))
        d = YY - crest
        on = (d >= 0) & (YY < foot) & (XX >= pts[0][0])
        step = tone - 0.13 * d - 2.6 * np.clip(slope, -0.25, 0.5) + 0.9 * (vn(XX / 6.0 - YY / 5.0, YY / 2.4, 1.0, seed) - 0.5)
        T.put(on, 'al_sand', whole(np.clip(step, 0.8, 3.0), 4))
        lit = np.clip(0.5 - 3.4 * slope, 0, 1) * (vn(XX / 2.6, 0 * XX, 1.0, seed + 3) > 0.16)      # only where the crest turns to the light
        T.lift(on & (d < 1.0), whole(2.7 * lit, 4))
        T.lift(on & (d >= 1.0) & (d < 2.0), whole(0.8 * lit, 4))


OATS = {'big': ['..oOoo....',
                'ooOoOOoo..',
                '....oOoOo.',
                '......oOoo',
                '.......oO.',
                '........o.'],
        'mid': ['.oOoo...',
                'ooOoOoo.',
                '...ooOo.',
                '.....oO.',
                '......o.'],
        'small': ['.oOo..',
                  'oooOo.',
                  '...oO.',
                  '....o.']}


def near_oat(T, x, y, h, lean, head, tone):
    """One stem close to us: the stalk leaning downwind, its heavy flat head nodding over (hand drawn, never turned)."""
    for j in range(h):
        T.dot(x + lean * (j / h) ** 1.6, y - j, 'al_seaoats', tone - 0.8 + 0.6 * j / h)
    rows = OATS[head]
    T.sprite(rows, x + lean, y - h + len(rows) - 2, dict(o=('al_seaoats', tone + 0.8), O=('al_seaoats', tone + 2.0), s=('al_seaoats', tone - 0.2)))


def breeze(p, x):
    """How far a breath of air bends the oats, in pixels: once out and back a loop."""
    return np.sin(2 * np.pi * (p / BEATS + x / 80.0))


# ---- the inlet

def inlet(art, p, back):
    """Very calm water: the apricot of the sky at the inlet's mouth, lilac and slate toward us, the pale dunes and dark pines lying in it as long level strokes. Only its tone breathes, a quarter of a step."""
    P = PLAN[art]
    far = P['far']
    foot = curve(P['shore'], XX)
    t = np.clip((YY - far) / (N - 1.0 - far), 0, 1)
    broad = vn(XX / (13 - 3 * t), YY / 1.1, 1.0, 21) - 0.5
    fine = vn(XX / 5.0, YY / 0.9, 1.0, 23) - 0.5
    slow = np.round(2 * np.sin(2 * np.pi * (p / BEATS + vn(XX / 9.0, YY / 1.0, 1.0, 25)))) / 2
    left = np.clip(1 - (XX - 8) / 40.0, 0, 1)
    step = np.interp(t, [0, 0.08, 0.25, 0.5, 0.75, 1.0], [8.6, 7.8, 6.7, 4.9, 3.3, 2.4]) - 1.7 * (1 - left) * (1 - t) + 1.5 * broad + 0.9 * fine
    step = step - 1.7 * (YY < far + 1) - 0.6 * ((YY >= far + 1) & (YY < far + 2))              # the Gulf's edge, a little darker than the sky
    d = (YY - foot) / (0.5 + 0.5 * art)                                   # rows below the dunes' foot
    land = np.clip((XX - 22) / 8.0, 0, 1)
    wood = np.exp(-((d - 10.0) / 4.2) ** 2) * land * np.clip((XX - 26) / 16.0, 0, 1)
    step = step - 1.7 * wood
    im = colours('al_inlet', whole(np.clip(step + 0.2 * slow, 0.6, 9.4), 4))
    pale = np.clip(1.15 - d / 6.5, 0, 1) * land * (d >= 0)
    m = np.round(np.clip(pale * (0.55 + 1.3 * fine + 0.9 * broad) * 1.3, 0, 0.8) * 4)[..., None] / 4
    return im * (1 - m) + colours('al_sand', whole(np.clip(1.0 + 1.2 * fine + 0.15 * slow, 0.4, 2.2), 4)) * m


def rings(im, art, p):
    """Two flat rings run out from the dive, each a lit crest with a dark back, thinning as they widen."""
    cx, cy = PLAN[art]['dive']
    for lag, most in ((0, 0.9), (6, 0.6)):
        age = (p - 3 - lag) % BEATS + 0.5
        fade = float(np.clip((15.0 - age) / 9.0, 0, 1)) * most
        if fade <= 0:
            continue
        r = 4.0 + 1.25 * age if not lag else 2.0 + 1.15 * age
        if lag:
            fade *= float(np.clip((r - 6.0) / 3.0, 0, 1))
        e = np.hypot(XX - cx, (YY - cy) * 3.0) - r
        for on, st, k in ((np.abs(e) < 1.2, 7.4, 0.62), ((e <= -1.2) & (e > -2.8), 1.6, 0.35)):
            on &= YY >= PLAN[art]['far'] + 9
            im[on] = im[on] * (1 - fade * k) + colours('al_inlet', np.full((N, N), st))[on] * fade * k


def bar(T, art):
    """The wet sandbar near us: a low tongue of sand still shining from the tide, a shallow pool in it with the sky inside, and a few shells."""
    P = PLAN[art]
    top = curve(P['bar'], XX) + 0.9 * (vn(XX / 4.0, 0 * XX, 1.0, 71) - 0.5)
    d = YY - np.round(top)
    on = d >= 0
    T.put(on, 'al_wetsand', whole(3.2 - 0.16 * d + 1.5 * (vn(XX / 7.0, YY / 1.2, 1.0, 72) - 0.5) + 0.9 * (vn(XX / 3.0, YY / 0.9, 1.0, 73) - 0.5), 4))
    T.put(on & (d < 1) & (vn(XX / 3.0, 0 * XX, 1.0, 74) > 0.25), 'al_wetsand', whole(6.4 + 1.2 * (vn(XX / 5.0, 0 * XX, 1.0, 75) - 0.5), 4))
    pool = np.zeros((N, N), bool)
    for cx, cy, rx, ry in P['pool']:
        pool |= np.hypot((XX - cx) / rx, (YY - cy) / ry) < 0.85 + 0.8 * (vn(XX / 3.0, YY / 1.2, 1.0, 76) - 0.5)
    pool &= d >= 1
    T.put(pool, 'al_inlet', whole(6.6 + 1.6 * (vn(XX / 4.0, YY / 0.9, 1.0, 77) - 0.5), 4))
    T.put(pool & ~shifted(pool, 0, 1), 'al_inlet', 4.2)
    for x, y, name, st in SHELLS:
        T.dot(x, y + (0 if art else 1), name, st)


SHELLS = [(27, 62, 'al_foam', 5.6), (28, 62, 'al_foam', 3.4), (47, 61, 'al_foam', 4.4), (46, 61, 'al_foam', 2.6), (61, 60, 'al_foam', 5.4), (62, 60, 'al_foam', 3.4), (62, 59, 'al_foam', 4.4)]


# ---- what the birds do, pose by pose

START = 31                             # the pose shown first: the pelican tipping over with its wings half open
FLY = {0: ('half', 0), 1: ('fold', 0), 2: ('spear', 0), 3: ('spear', 0), 18: ('up', 0), 19: ('down', 0), 20: ('up', 0), 21: ('down', 0), 22: ('bank', 0), 23: ('bank', 1), 24: ('up', 1), 25: ('down', 1), 26: ('up', 1),
       27: ('glide', 1), 28: ('glide', 1), 29: ('bank', 1), 30: ('glide', 0), 31: ('tip', 0)}
SIT = {5: 'surface', 6: 'surface', 7: 'drain', 8: 'drain', 9: 'drain', 10: 'drain', 11: 'swallow', 12: 'swallow', 13: 'swallow', 14: 'swallow', 15: 'rest', 16: 'rest', 17: 'open'}
LOOK = ['up', 'up', 'level'] + ['low'] * 6 + ['level'] * 12 + ['up'] * 11


def lay_bird(T, rows, x, foot, flip=False, cut=None):
    """A bird's sprite from its first column and last row; what lies at or under row `cut` is under water."""
    if cut is not None:
        rows = rows[:max(0, len(rows) - max(0, foot - cut + 1))]
        foot = min(foot, cut - 1)
    if rows:
        T.sprite(rows, x, foot, COAT, flip)


def double(im, rows, x, water, gap, flip, k):
    """A bird's double in the water under it: its dark shape turned over, `gap` rows of water between, fading and broken as it comes toward us."""
    for j, row in enumerate(reversed(rows)):
        y = water + gap + j
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in COAT and 0 <= x + i < N and y < N and _hash(np.array((x + i) // 3), np.array(y), 91) > 0.12 + 0.05 * j:
                w = k * max(0.0, 1 - j / 9.0)
                im[y, x + i] = im[y, x + i] * (1 - w) + np.array(rgb(pk.shade('al_inlet', 6.0 if ch in 'HyK' else 0.6)), float) * w


def diver(T, im, art, p):
    P = PLAN[art]
    cx, water = P['dive']
    if p in FLY:
        name, flip = FLY[p]
        rows = PELICAN[name]
        x, y = P['path'][p]
        x0, foot = x - len(rows[0]) // 2, y + len(rows) // 2
        if p in (18, 19):
            double(im, rows, x0, water, max(1, water - foot), flip, 0.5)
        lay_bird(T, rows, x0, foot, flip, water if p < 4 else None)
    elif p in SIT:
        rows = FLOAT[SIT[p]]
        x0 = cx - 7
        double(im, rows[-4:], x0, water, 1, False, 0.55)
        lay_bird(T, rows, x0, water)
        if p in (8, 9, 10):                                                # the water runs out of the pouch
            T.dot(x0 + 2, water - (p % 2), 'al_foam', 4.4)
    if p in (3, 4, 5, 6):
        T.sprite(SPLASH[p - 3], cx - 8, water + (p > 4), dict(F=('al_foam', 6.0), f=('al_foam', 3.6)))
    if p == 18:
        for x in (2, 3, 4, 7, 8):                                           # the feet push off
            T.dot(cx + x, water, 'al_foam', 3.4)


def glider(T, im, art, p):
    """The second pelican glides in from the right low over its double, goes out on the left, comes back far out over the Gulf and passes behind the dunes, round to where it came in."""
    P = PLAN[art]
    q = (p + P['phase']) % BEATS                                                  # 0 as its bill comes in on the right
    foot, water = P['glide']
    if q < 16:
        rows, x = FAR['glide'], 64 - 5 * q
        double(im, rows, x, water, water - foot, False, 0.5)
        lay_bird(T, rows, x, foot)
    elif q >= P['away'][0]:
        x = -5 + P['away'][1] * (q - P['away'][0])
        T.sprite(SPECK, x, P['out'], COAT, True)


def floater(T, im, art, p):
    x, foot = PLAN[art]['rest']
    foot -= p in (10, 11)                                                  # the ring lifts it once
    double(im, FLOAT['rest'][-4:], x, foot, 1, False, 0.5)
    lay_bird(T, FLOAT['rest'], x, foot)


def heron(T, art, p):
    x, foot = PLAN[art]['heron']
    T.sprite(HERON_BODY, x, foot, PLUME)
    T.sprite(HERON_NECK[LOOK[p]], x, foot - len(HERON_BODY), PLUME)


def near_oats(T, art, p):
    """The shoulder of a near dune at the left edge, in shade, with a clump of sea oats bending over it."""
    x, y, h = PLAN[art]['near']
    top = curve([(0, y - 6), (4, y - 5), (9, y - 2), (13, y + 1)], XX)
    on = (YY >= top) & (XX < 13)
    T.put(on, 'al_sand', whole(1.2 - 0.09 * (YY - top) + 0.7 * (vn(XX / 3.0, YY / 1.4, 1.0, 81) - 0.5), 4))
    T.lift(on & ~shifted(on, 0, 1), 0.9)
    for i, (dx, tall, lean) in enumerate(((0, 6, 3.0), (2, 9, 4.6), (4, 5, 4.0), (6, 7, 5.4), (8, 3, 3.0))):       # its leaves, long and narrow
        for j in range(tall):
            T.dot(x + dx + lean * (j / tall) ** 1.8, y - 4 + dx // 3 - j, 'al_spanishmoss', 1.6 + 2.2 * j / tall)
    for i, (dx, k, lean, head) in enumerate(((0, 0.66, 1.0, 'mid'), (2, 1.0, 2.0, 'big'), (5, 0.40, 2.0, 'small'))):
        near_oat(T, x + dx, y - 5 + dx // 3, int(h * k), lean + 0.8 * breeze(p, 9 * i), head, 3.0)


def still(art):
    if art not in _STILL:
        S_ = sky(art)
        im = np.zeros((N, N, 3))
        S_.lay(im)
        L = Tones()
        pines(L, art)
        dunes(L, art)
        B = Tones()
        bar(B, art)
        _STILL[art] = (im, L, B)
    return _STILL[art]


def scene(p, art):
    P = PLAN[art]
    back, land, sand = still(art)
    im = back.copy()
    wet = YY >= P['far']
    water = inlet(art, p, back)
    rings(water, art, p)
    im[wet] = water[wet]
    F, birds = Tones(), Tones()
    glider(F, im, art, p)
    G = land
    if (p + P['phase']) % BEATS >= 16:                                             # far out: behind the dunes
        F.lay(im)
        G.lay(im)
    else:
        G.lay(im)
        F.lay(im)
    floater(birds, im, art, p)
    diver(birds, im, art, p)
    birds.lay(im)
    sand.lay(im)
    N_ = Tones()
    heron(N_, art, p)
    near_oats(N_, art, p)
    N_.lay(im)
    if p in FLY and p not in (2, 3):
        over = Tones()
        diver(over, np.zeros((N, N, 3)), art, p)
        over.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene((p + START) % BEATS, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'evening')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('al_after', i / 10))) for t in TEXT_LIGHT for i in range(0, 29)) >= 4.55
    skies = {'dusk': [(y, pk.shade('al_after', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
