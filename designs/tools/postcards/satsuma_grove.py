"""satsuma-grove: a family's own satsuma trees behind a cottage near Mobile at midday in late November, a picker on a short ladder, a child with the basket, and a mockingbird on the fence; Alabama, on a 64x64 LED panel.

The picture. We look over an old plank fence into a backyard. A low, round, glossy dark-green tree fills the left, heavy with small orange fruit in loose clusters, some of it half behind leaves. A picker in a coral shirt, jeans
and a straw hat stands on a short ladder that leans into it; a child in yellow holds up a basket. Behind them are two more trees, the end of a plain cottage with a tin roof, a wood and one tall longleaf pine under a deep blue
sky. The sun is high, so each tree's shade lies short and blue-green straight under it. A mockingbird, grey with white in its wings and tail, has the fence's cap board to itself.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The picker's hand is in among the leaves; it twists, and comes out with a satsuma. The picker turns, holds it down to the child and lets go. It lands
on the heap and the basket gives a little. The child looks, takes it out again, and eats it looking up, smiling, while the picker watches. The bird has hopped along the rail; it sings, opens both wings once to show the white,
sings again, turns and hops back.

How the loop closes. The picked fruit is never seen on the tree: the hand goes in behind the leaves and finds it there, no fruit in sight is touched, and no bare stem fills again. One satsuma goes into the basket and the child eats
that one, so the heap ends as it began; peeling it is left out, and it is gone quicker than a real one would be. The bird walks back the way it came. The leaves' shine is one wave a loop.

The face. It is laid out for the clock: the tree is lower and rounder, the picker stands a rung lower, and the clock and date have plain still sky. Nothing changes between columns 10 and 54 above row 29.

The facts, from written sources. Satsumas are grown in Mobile and Baldwin counties and picked by hand; the common kind ripens around Thanksgiving. The trees are low and round, 2 to 6 m by their rootstock. A northern
mockingbird is 21-26 cm long with a long tail, two white wing bars, white wing patches that show when the wings open, and white outer tail feathers. The yard, the cottage and the people are invented.

Scale. Seen from 1.6 m up. 12 px a metre at the ladder: the picker 1.7 m = 20 rows with the hat, the child about 1.15 m = 15 rows, the ladder's side 25 rows in the art and 22 on the face = 2.1 and 1.8 m, the near tree about 3.2 m = 39 rows
in the art and 2 m on the face. The fence is about four times nearer, so the bird is 17 px from bill to tail. The fruit, 6 cm, would be under a pixel: it is drawn 2 or 3 px wide, three to four times too large.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'satsuma-grove'
FRAMES, SPEED = 48, 200
META = {"title": "Satsuma Grove", "category": "nature",
        "description": "Satsumas are ripe in a backyard grove near Mobile, Alabama: a picker on a short ladder drops one into a child's basket, and a mockingbird sings from the fence. "
                       "#alabama #harvest #pixelart"}
# the series' dark text pair, for day skies
TEXT = ('#0A1744', '#520E2C')

pk.register_ramps({
    # ---- the grove
    # a deep, clear blue at midday (2-4), paler and warmer low down (7-9)
    'al_noonsky': pk.make_ramp(['#2C62A6', '#4482C2', '#5C9CD4', '#82B8DE', '#B0D2DE', '#DCE6DA']),
    # satsuma leaves: glossy, dark blue-green (0-3), green in the sun (5-6), the sky's shine on them (8-10)
    'al_satsumaleaf': pk.make_ramp(['#0B2536', '#124440', '#1E6442', '#3C8A48', '#7CB878', '#CDE8C8']),
    # the fruit: red-brown in the shade (0-2), orange (4-6), its shine (8-10)
    'al_satsuma': pk.make_ramp(['#5A2430', '#A03E22', '#E06A14', '#FA8E1E', '#FFBA54', '#FFEBB4']),
    'al_grass': pk.make_ramp(['#16303A', '#2A5040', '#4E7842', '#86A050', '#C4C878', '#F0ECB4']),
    'al_pine': pk.make_ramp(['#102632', '#1C4244', '#32664C', '#648C52', '#A8B46A', '#E8E0A4']),
    'al_bark': pk.make_ramp(['#1E1836', '#3A2A4A', '#64465A', '#986458', '#DC965C', '#FFD088']),
    # ---- made things
    'al_steel': pk.make_ramp(['#1C2640', '#3C4A62', '#66788A', '#96A4A8', '#C8CCC0', '#F4ECD6']),
    'al_timber': pk.make_ramp(['#241830', '#48303C', '#785040', '#AA7A50', '#DAAC74', '#FADCA8']),
    'al_paint_cream': pk.make_ramp(['#4C4464', '#867A90', '#C0AE9E', '#EAD6B0', '#FDEECA', '#FFFBE8']),
    'al_glass': pk.make_ramp(['#101C36', '#20385A', '#3C6280', '#74949E', '#B8C4B4', '#F6ECC8']),
    'al_canvas': pk.make_ramp(['#4A4668', '#807A92', '#B8AAA8', '#E2D0B8', '#FAEBCE', '#FFFAE8']),
    'al_burlap': pk.make_ramp(['#362838', '#645044', '#967A54', '#C2A472', '#E2CA9C', '#FAECCA']),
    'al_paint_blue': pk.make_ramp(['#161E4C', '#243E7C', '#3A68AC', '#6A98C8', '#A8C8DC', '#EAF0E8']),
    # ---- living things
    'al_mockingbird': pk.make_ramp(['#22243A', '#484A5C', '#767478', '#A6A09A', '#D6CEBC', '#FCF4E2']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    'al_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'al_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'al_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
FINE = ('al_noonsky',)   # quarter steps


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


# ---- the people, the bird and the basket, drawn by hand

# the picker on the ladder, facing the tree (left): shoulders to shoes; the head and the arms are laid on by pose
PICKER = ['..uttttT.',
          '.uttttttT',
          '.utttttTT',
          '.utttttTT',
          '..ttttTT.',
          '..ttttTT.',
          '..eddddD.',
          '..eddddD.',
          '..eddDdDD',
          '..edD.ddD',
          '..edD.ddD',
          '..edD.dDD',
          '.kkK..dD.',
          '.....kkK.']
# the picker's head: turned to the tree, and turned to the child below on the right
PHEAD = {
    'tree': ['...cccc...',
             '..cccccC..',
             '..bbbbbB..',
             'cccccccCCC',
             '..nssshh..',
             '..sessjh..',
             '..nssshh..',
             '...ssSh...'],
    'child': ['...cccc...',
              '..cccccC..',
              '..bbbbbB..',
              'cccccccCCC',
              '..hhsssn..',
              '..hjsses..',
              '..hhsssn..',
              '...hSss...'],
    'smile': ['...cccc...',
              '..cccccC..',
              '..bbbbbB..',
              'cccccccCCC',
              '..hhsssn..',
              '..hjsses..',
              '..hhsSsn..',
              '...hSms...'],
}
# the arm on the tree's side: (rows, columns left of the body's corner, rows above the shoulder)
LEFTARM = {
    'reach': ['f.......',
              'fa......',
              '.aa.....',
              '..aav...',
              '...vvv..',
              '....vv..'],
    'pull': ['........',
             '........',
             'ofa.....',
             'offaav..',
             '...avvv.',
             '....vv..'],
    'chest': ['........',
              '........',
              '........',
              '....vv..',
              '...vvv..',
              '...avv..',
              '...aa...',
              '...ffo..',
              '....fo..'],
    'hold': ['........',
             '........',
             '........',
             '....vv..',
             '...vvv..',
             '..aav...',
             '.faa....',
             '.ff.....'],
}
RIGHTARM = {
    'rest': ['vv..',
             'vvv.',
             '.va.',
             '.aa.',
             'aa..',
             'ff..'],
    'down': ['vv.....',
             'vvv....',
             '.vaa...',
             '...aa..',
             '....aa.',
             '.....ff',
             '.....oo',
             '.....oO'],
    'open': ['vv.....',
             'vvv....',
             '.vaa...',
             '...aa..',
             '....aa.',
             '.....ff',
             '....f..'],
}
PKINK = dict(c=('al_burlap', 9.0), C=('al_burlap', 7.0), b=('al_paint_blue', 3.6), B=('al_paint_blue', 2.4), n=('al_skin', 3.9), s=('al_skin', 3.1), S=('al_skin', 2.1), h=('al_hair', 0.4), j=('al_skin', 2.4), e=('al_hair', 0.0), m=('al_skin', 1.7),
             u=('al_cloth_red', 7.4), t=('al_cloth_red', 6.0), T=('al_cloth_red', 4.2), v=('al_cloth_red', 6.8), a=('al_skin', 3.4), f=('al_skin', 4.2), d=('al_denim', 4.6), D=('al_denim', 3.0), k=('al_cloth_white', 7.0), K=('al_cloth_white', 4.4),
             o=('al_satsuma', 6.0), O=('al_satsuma', 4.0))
PLEG = dict(PKINK, e=('al_denim', 6.2))

CHILD = ['..yyyY..',
         '.yyyyyY.',
         '.yyyyyY.',
         '.yyyyYY.',
         '..dddD..',
         '..dddD..',
         '..ss.S..',
         '..s..S..',
         '.kk.kk..']
CHEAD = {
    'up': ['...hhhh.',
           '.nsshhhh',
           '.sesshhh',
           '.nssshhh',
           '.nssshh.',
           '..ssS...'],
    'level': ['..hhhh..',
              '.sshhhh.',
              '.nssshhh',
              '.sesshhh',
              '.nssshh.',
              '..ssS...'],
    'basket': ['..hhhh..',
               '.shhhhh.',
               '.nsshhhh',
               '.nssshhh',
               '.sesshh.',
               '..nsS...'],
    'smile': ['...hhhh.',
              '.nsshhhh',
              '.sesshhh',
              '.nssMhhh',
              '.nmMshh.',
              '..ssS...'],
    'chew': ['...hhhh.',
             '.nsshhhh',
             '.sesshhh',
             '.nssshhh',
             '.nmsshh.',
             '..ssS...'],
}
# the arms: (rows, columns from the body's corner, rows from the shoulder); 'hold' is on the basket, the others are the near hand
CARM = {
    'hold': (['...v', '.aav', 'fa..'], -1, 1),
    'take': (['fa...', '.aaa.', '...aa'], -4, -3),
    'lift': (['qo..', 'oO..', '.fa.', '..aa', '...a'], -4, -5),
    'peel': (['qo..', 'oO..', '.fa.', '..aa', '...a'], -4, -4),
    'bite': (['qp.', 'fa.', '.av'], -2, -2),
}
CINK = dict(v=('al_cloth_yellow', 6.0), q=('al_satsuma', 7.8), h=('al_hair', 0.8), s=('al_skin', 4.2), n=('al_skin', 5.0), S=('al_skin', 3.0), e=('al_hair', 0.0), m=('al_skin', 2.0), M=('al_skin', 3.2), y=('al_cloth_yellow', 7.0), Y=('al_cloth_yellow', 5.0), d=('al_paint_blue', 4.0), D=('al_paint_blue', 2.8),
            k=('al_cloth_white', 8.0), a=('al_skin', 4.4), f=('al_skin', 5.0), o=('al_satsuma', 6.0), O=('al_satsuma', 4.0), p=('al_satsuma', 8.4))
BASKET = ['wwwwwwwww',
          'BBbbBbBbB',
          '.BBbbBbB.',
          '.bBBbbBB.',
          '..BBBBB..']
HEAP = ['..oq.oq..',
        'oqoOoqoOq']
BINK = dict(w=('al_burlap', 8.6), b=('al_burlap', 6.4), B=('al_burlap', 4.4), o=('al_satsuma', 6.0), O=('al_satsuma', 3.6), q=('al_satsuma', 7.4))

# the mockingbird, facing right; its feet are on the last row
BIRD = {
    'perch': ['............ggg..',
              '...........gggegb',
              '...........wggg..',
              '.........GGggw...',
              '.......GGGGgww...',
              '......dWdGGwww...',
              '.....ddWWdwww....',
              '...tttdddwww.....',
              'tttx...ww.l......',
              '.........l.l.....'],
    'flick': ['............ggg..',
              '...........gggegb',
              '...........wggg..',
              'tt.......GGggw...',
              '.ttt...GGGGgww...',
              '.xttt.dWdGGwww...',
              '...tttdWWdwww....',
              '.....tdddwww.....',
              '.......ww.l......',
              '.........l.l.....'],
    'hop': ['.............ggg..',
            '............gggegb',
            '............wggg..',
            '.........GGGggw...',
            '......GGGGGgww....',
            '.....ddWdGGwww....',
            'tttttddWWdwww.....',
            '.xttt.dddww.......',
            '........l.l.......'],
    'sing': ['............gg..b',
             '...........ggegb.',
             '...........gggg..',
             '...........wggbb.',
             '.........GGgww...',
             '.......GGGGgww...',
             '......dWdGGwww...',
             '.....ddWWdwww....',
             '..tttttdddwww....',
             'tttx...ww.l......',
             '.........l.l.....'],
    'hush': ['............gg...',
             '...........ggegbb',
             '...........gggg..',
             '...........wgg...',
             '.........GGgww...',
             '.......GGGGgww...',
             '......dWdGGwww...',
             '.....ddWWdwww....',
             '..tttttdddwww....',
             'tttx...ww.l......',
             '.........l.l.....'],
    'half': ['.................',
             '............ggg..',
             '....d......gggegb',
             '...ddd.....wggg..',
             '...dWWd..GGggw...',
             '...dWWWdGGGgww...',
             '....dWWdGGGwww...',
             '.....ddddGwww....',
             '...tttGGGwww.....',
             'tttx...ww.l......',
             '.........l.l.....'],
    'wings': ['....ddd...d......',
              '...dddd..dd......',
              '...dddd.ddd.ggg..',
              '...dWWWddWdgggegb',
              '...dWWWWdWWwggg..',
              '....dWWWGGGggw...',
              '.....dWGGGGgww...',
              '......dGGGGwww...',
              '......GGGGwww....',
              '..tttttGGGwww....',
              'tttx...ww.l......',
              '.........l.l.....'],
}
MINK = dict(g=('al_mockingbird', 5.2), G=('al_mockingbird', 4.0), d=('al_mockingbird', 2.6), W=('al_cloth_white', 8.6), w=('al_mockingbird', 8.4), t=('al_mockingbird', 2.4), x=('al_cloth_white', 8.0), e=('al_hair', 0.0), b=('al_bark', 4.6), l=('al_hair', 1.0), y=('al_mockingbird', 7.0))


# ---- the plan of each version: rows and columns on the panel

# far: the horizon's row (we look from 1.6 m up, over the fence); a thing s px a metre stands on row far + 1.6 s
# crown: the near tree, middle and radii; ladder: the columns of its left rail at the foot and at the top, foot row, top row; picker: first column and the row of the lower shoe; child: first column and foot row; rail: the fence's top row; bird: first column
PLAN = {
    True: dict(far=34, crown=(8, 28, 20, 19.0), ladder=(32, 23, 54, 29), picker=(25, 45), child=(47, 54), rail=56, bird=4,
               trees=[(63, 47, 9, 8.6, 2), (39, 41, 4, 4.2, 1)], pine=(57, 38, 4, 7), house=(42, 39), clouds=[(37, 10, 8, 3.0, 3)]),
    False: dict(far=34, crown=(4, 38.6, 21, 9.6), ladder=(32, 24, 54, 32), picker=(25, 48), child=(47, 54), rail=56, bird=4,
                trees=[(63, 47, 9, 8.6, 2), (39, 41, 4, 4.2, 1)], pine=(60, 38, 5, 4), house=(42, 39), clouds=[(1, 11, 7, 2.6, 3)]),
}
SKY = {True: [(0, 1.0), (12, 2.4), (24, 4.2), (34, 6.6)], False: [(0, 3.6), (20, 4.0), (27, 4.6), (34, 6.6)]}


# ---- the yard, still

def sky(art):
    T = Tones()
    T.put(YY >= 0, 'al_noonsky', whole(sky_steps(SKY[art], YY), 4))
    for cx, cy, rx, ry, seed in PLAN[art]['clouds']:
        for dx, dy, r in ((0.55, 0.30, 0.34), (0.80, 0.55, 0.20), (0.16, -0.20, 0.40), (-0.30, 0.10, 0.36), (-0.66, 0.50, 0.26), (0.0, 0.45, 0.5)):
            d = np.hypot((XX - cx - dx * rx) / (r * rx), (YY - cy - dy * ry) / (r * rx * 0.86))
            on = d < 0.90 + 0.22 * vn(XX / 2.0, YY / 1.5, 1.0, seed)
            on &= YY <= np.round(cy + 0.75 * ry + 0.7 * np.sin(XX / 1.9 + seed))
            T.put(on, 'al_canvas', whole(8.4 - 1.5 * (YY - cy - dy * ry) / (r * rx * 0.86) - 0.6 * (YY - cy) / ry, 2))
    return T


def pine(T, x, foot, s, top):
    """A longleaf pine far behind the yard: a tall bare trunk, then a few open tufts of long needles."""
    T.put(box(x, top + 2, x, foot), 'al_bark', 4.6)
    T.put(box(x + 1, top + 14, x + 1, foot), 'al_bark', 2.8)
    for i, (dx, dy, rx, ry) in enumerate(((0, 0, 2.6, 2.4), (-3, 4, 2.8, 1.7), (3.4, 6.4, 3.0, 1.9), (-2.4, 10, 2.8, 1.6), (3, 12.6, 2.4, 1.4))):
        d = np.hypot((XX - x - dx) / rx, (YY - top - dy) / ry)
        on = d < 0.62 + 0.8 * (0.5 * _hash(XX, YY, 60 + i) + 0.5 * vn(XX / 1.5, YY / 1.5, 1.0, 65 + i))
        T.put(on, 'al_pine', whole(3.8 - 1.0 * (YY - top - dy) / ry + 1.6 * (_hash(XX, YY, 61 + i) - 0.5), 2))


def house(T, x, foot):
    """A plain cottage at the yard's end, half hidden: a low tin roof, the porch in its own shade and a door."""
    end = x + 22
    T.put(box(x + 1, foot - 9, end, foot), 'al_paint_cream', 5.0)
    T.put(box(x + 1, foot - 9, end, foot - 8), 'al_paint_cream', 3.0)
    T.put(box(x + 7, foot - 6, x + 9, foot - 1), 'al_cloth_teal', 3.0)
    T.put(box(x + 3, foot - 6, x + 4, foot - 4), 'al_glass', 2.6)
    for j in range(5):
        T.put(box(x - 1 + j, foot - 10 - j, end, foot - 10 - j), 'al_steel', 5.2 + 0.4 * j if j else 3.4)


def ground(T, art):
    """Mown grass in the sun, with the short blue-green shade of each tree straight under it."""
    P = PLAN[art]
    far = P['far']
    top = far - 1.2 - 2.4 * vn(XX / 6.0, 0 * XX, 1.0, 5) - 1.4 * vn(XX / 2.4, 0 * XX, 1.0, 6)
    T.put((YY >= np.round(top)) & (YY <= far + 3), 'al_pine', whole(4.0 + 1.6 * (vn(XX / 2.6, YY / 1.6, 1.0, 7) - 0.5) + 0.5 * (far - YY), 2))
    on = YY > far + 2
    t = (YY - far) / (N - 1.0 - far)
    grain = 0.6 * (vn(XX / (2 + 3 * t), YY / 0.9, 1.0, 11) - 0.5) + 0.3 * (_hash(XX, YY, 12) - 0.5)
    T.put(on, 'al_grass', whole(6.0 - 0.9 * t + 1.6 * grain, 2))


def shade(T, cx, cy, rx, ry, seed):
    d = np.hypot((XX - cx) / rx, (YY - cy) / ry) + 0.3 * (vn(XX / 3.0, YY / 1.2, 1.0, seed) - 0.5)
    T.put(tidy(d < 1) & T.isa('al_grass'), 'al_grass', whole(2.2 + 0.7 * (vn(XX / 3.0, YY / 1.0, 1.0, seed + 1) - 0.5), 2))


def crown(T, cx, cy, rx, ry, seed, size):
    """A satsuma tree: a low round crown with drooping skirts, built of leafy boughs that each catch the high sun on top and are blue-green underneath, small glossy leaves on each."""
    r = np.random.RandomState(seed)
    every = np.zeros((N, N), bool)
    lobes = []
    y, row = -ry, 0
    while y <= ry:
        half = rx * max(0.30, 1 - abs(y / ry) ** 2.8) ** 0.5
        x = -half + size * (0.2 + 0.7 * (row % 2))
        while x < half + 0.2 * size:
            lobes.append((cx + x + r.uniform(-0.25, 0.25) * size, cy + y + r.uniform(-0.3, 0.3) * size, size * r.uniform(0.85, 1.35)))
            x += size * 1.35
        y += size * 0.80
        row += 1
    for i, (x, y, s) in enumerate(lobes):
        ux, uy = (XX - x) / s, (YY - y) / (0.80 * s)
        on = np.hypot(ux, uy) < 0.74 + 0.50 * (0.5 * _hash(XX, YY, seed + i) + 0.5 * vn(XX / 1.6, YY / 1.3, 1.0, seed + i))
        on &= YY <= cy + ry + 1.5
        high, side = (cy - y) / ry, (x - cx) / rx
        leaf = _hash((XX + YY) // 2, YY, seed + 90 + i) - 0.5
        T.put(on, 'al_satsumaleaf', whole(3.1 + 0.9 * high + 0.5 * side - 2.3 * uy + 0.6 * ux + 1.7 * leaf, 2))
        shine = on & (uy < -0.2) & (_hash((XX + YY) // 2, YY, seed + 91 + i) > 0.86) & (high > -0.7)
        T.put(shine, 'al_satsumaleaf', whole(7.2 + 0.8 * high, 2))
        every |= on
    return every


FINK = dict(o=('al_satsuma', 5.4), q=('al_satsuma', 7.8), O=('al_satsuma', 3.6), d=('al_satsumaleaf', 0.8), l=('al_satsumaleaf', 5.0))
# one fruit whole (a, b), and with leaves across it (c, d, e, f): lit from above, dark leaves under it
SHAPES = {'a': ['qoO', 'ooo', 'OoO', 'dd.'], 'b': ['oqo', 'ooO', '.Od'], 'c': ['qo', 'oO', 'dd'], 'd': ['lqo', 'loO', '.dd'], 'e': ['qoo', 'oll', 'd..'], 'f': ['qol', 'oOl', 'dd.']}
# the near tree's fruit, in loose clusters, as (column, row) from the crown's middle and a shape
FRUIT = {
    True: [(-5, -15, 'c'), (7, -14, 'c'), (-7, -13, 'a'), (-3, -12, 'c'), (4, -12, 'd'), (10, -9, 'a'), (14, -8, 'f'), (12, -5, 'c'), (-2, -5, 'a'), (1, -3, 'c'), (-7, -3, 'e'), (13, -2, 'c'), (11, 3, 'd'), (5, 1, 'a'), (8, 0, 'c'), (6, 5, 'e'), (-6, 4, 'a'), (-2, 5, 'b'), (-5, 8, 'c'),
           (1, 10, 'a'), (5, 11, 'f'), (12, 9, 'a'), (10, 12, 'c'), (-8, 13, 'd'), (-5, 14, 'c'), (3, 13, 'c')],
    False: [(4, -7, 'd'), (-4, -6, 'a'), (0, -4, 'c'), (9, -5, 'a'), (13, -4, 'f'), (10, -1, 'c'), (4, 0, 'a'), (8, 3, 'e'), (15, 1, 'a'), (-4, 1, 'a'), (0, 3, 'c'), (3, 3, 'c'), (-4, 6, 'd'), (18, 3, 'c'), (12, 3, 'c')],
}


def fruit(T, art):
    cx, cy, rx, ry = PLAN[art]['crown']
    for dx, dy, s in FRUIT[art]:
        rows = SHAPES[s]
        T.sprite(rows, cx + dx, round(cy) + dy + len(rows) - 1, FINK)
    r = np.random.RandomState(5)
    for x, foot, rx, ry, big in PLAN[art]['trees']:
        for k in range(9 if big == 2 else 5):
            a, q = r.uniform(0, 2 * np.pi), np.sqrt(r.uniform(0.05, 0.75))
            fx, fy = x + rx * q * np.cos(a), foot - ry + ry * q * np.sin(a)
            if fx < 41:
                continue
            T.dot(fx, fy, 'al_satsuma', 5.4)
            if big == 2:
                T.dot(fx + 1, fy, 'al_satsuma', 6.6 if k % 2 else 4.4)
                if k % 3 == 0:
                    T.dot(fx, fy + 1, 'al_satsuma', 4.0)


def ladder(T, art):
    """A short ladder leaning into the crown: two rails side by side and level rungs, nothing crossing."""
    x0, x1, foot, top = PLAN[art]['ladder']
    for y in range(top, foot + 1):
        x = int(round(x1 + (x0 - x1) * (y - top) / (foot - top)))
        if (foot - y) % 3 == 2:
            for i in range(1, 6):
                T.dot(x + i, y, 'al_steel', 8.4)
        T.dot(x, y, 'al_steel', 8.0)
        T.dot(x + 6, y, 'al_steel', 5.6)


def fence(T, art):
    """The top of the old plank fence we look over: a flat weathered cap board, and upright boards under it with dark seams."""
    y = PLAN[art]['rail']
    T.put(YY == y, 'al_timber', whole(7.4 + 1.2 * (vn(XX / 5.0, 0 * XX, 1.0, 31) - 0.5), 2))
    T.put(YY == y + 1, 'al_timber', whole(5.6 + 0.8 * (vn(XX / 4.0, 0 * XX, 1.0, 32) - 0.5), 2))
    edges = [-3, 4, 12, 18, 26, 33, 41, 47, 55, 62, 70]
    for i, (a, b) in enumerate(zip(edges, edges[1:])):
        on = (YY > y + 1) & (XX >= a) & (XX < b)
        grain = vn(XX / 1.2, YY / 5.0, 1.0, 33 + i) - 0.5
        T.put(on, 'al_timber', whole(4.0 + 0.9 * _hash(i, 0, 3) + 1.2 * grain - 0.7 * (YY == y + 2), 2))
        T.put(on & (XX == a), 'al_timber', 1.6)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = sky(art)
        pine(T, *P['pine'])
        ground(T, art)
        house(T, *P['house'])
        for x, foot, rx, ry, big in P['trees'][::-1]:
            shade(T, x, foot + 0.6, rx * 1.05, 1.0 + big, 50 + big)
            crown(T, x, foot - ry, rx, ry, 70 + big, 1.5 + 0.9 * big)
        cx, cy, rx, ry = P['crown']
        shade(T, cx + 2, P['far'] + 16.5, rx * 1.12, 6.2, 53)
        crown(T, cx, cy, rx, ry, 77, 4.4)
        fruit(T, art)
        ladder(T, art)
        _STILL[art] = T
    return _STILL[art]


# ---- the people

def picker(T, art, p):
    """The picker, pose by pose (32 a loop): reaches in, finds a fruit, hands it down, watches, and reaches in again."""
    x, foot = PLAN[art]['picker']
    sh = foot - len(PICKER) + 1                                      # the shoulders' row
    left = 'reach' if p < 6 or p >= 27 else 'pull' if p in (6, 26) else 'chest' if p == 7 else 'hold'
    right = 'down' if 8 <= p < 11 else 'open' if 11 <= p < 14 else 'rest'
    head = 'tree' if p < 7 or p >= 24 else 'smile' if p >= 12 else 'child'
    T.sprite(PICKER, x + 3, foot, PLEG)
    T.sprite(PHEAD[head], x + 3, sh - 1, PKINK)
    rows = LEFTARM[left]
    dip = int(p in (3, 5))                                           # the twist: the hand turns down a pixel and back
    T.sprite(rows, x - 1, sh - 4 + len(rows) + 1 + dip, dict(PKINK, o=PKINK['o'] if p in (6, 7) else PKINK['a']))
    if left == 'reach':                                              # leaves over the fingers
        for dx, dy, s in SPRAY:
            T.dot(x - 1 + dx, sh - 2 + dy + dip, 'al_satsumaleaf', s)
    rows = RIGHTARM[right]
    T.sprite(rows, x + 9, sh + len(rows), PKINK)


SPRAY = [(0, 0, 5.0), (-1, 0, 6.0), (1, -1, 5.5), (0, -1, 4.0), (-1, 1, 3.5), (2, 0, 4.5), (-2, 1, 5.0)]


def child(T, art, p):
    """The child: holds the basket up, looks at what lands in it, takes it out and eats it."""
    x, foot = PLAN[art]['child']
    head = 'up' if p < 12 or p >= 25 else 'basket' if p < 16 else 'level' if p < 18 else 'smile' if p in (18, 19, 22, 23, 24) else 'chew'
    dip = 2 if 16 <= p < 25 else int(p in (12, 13))                  # the basket gives a little under what lands in it, and hangs lower while one hand eats
    T.sprite(CHILD, x, foot, CINK)
    T.sprite(CHEAD[head], x - 1, foot - len(CHILD), CINK)
    T.sprite(BASKET, x - 9, foot - 4 + dip, BINK)
    T.sprite(HEAP, x - 9, foot - 9 + dip, BINK)
    if p == 11:                                                      # in the air
        T.sprite(['qo', 'oO'], x - 6, foot - 12, CINK2)
    if 12 <= p < 15:                                                 # one more on the heap, until the child takes it out again
        T.sprite(['qo', 'oO'], x - 6, foot - 11 + dip, CINK2)
    near = 'take' if p == 14 else 'lift' if p == 15 else 'peel' if p == 16 else 'bite' if 17 <= p < 25 else ''
    for name in ('hold', near):
        if name:
            rows, dx, dy = CARM[name]
            T.sprite(rows, x + dx, foot - 8 + dy + len(rows) - 1 + (dip if name == 'hold' else 0), CINK)


CINK2 = dict(o=('al_satsuma', 5.6), q=('al_satsuma', 7.8), O=('al_satsuma', 4.0))


def bird(T, art, p):
    x, foot = PLAN[art]['bird'], PLAN[art]['rail'] - 1
    pose, dx, up, flip = BIRDS[p]
    T.sprite(BIRD[pose], x + dx - 2 * (not flip), foot - up, MINK, flip)


# the bird, pose by pose: which drawing, how far along the rail, how high off it, facing left or not
BIRDS = [('perch', 0, 0, 0)] * 4 + [('flick', 0, 0, 0)] * 2 + [('perch', 0, 0, 0)] * 6 + [('flick', 0, 0, 0)] * 2 + [('hop', 2, 2, 0), ('perch', 4, 0, 0), ('hop', 6, 2, 0), ('perch', 8, 0, 0)] \
    + [('sing', 8, 0, 0), ('hush', 8, 0, 0), ('sing', 8, 0, 0), ('sing', 8, 0, 0), ('half', 8, 0, 0), ('wings', 8, 0, 0), ('wings', 8, 0, 0), ('half', 8, 0, 0), ('sing', 8, 0, 0), ('perch', 8, 0, 0)] \
    + [('perch', 6, 0, 1), ('hop', 4, 2, 1), ('perch', 2, 0, 1), ('hop', 0, 2, 1)]


def breeze(T, p, top):
    """A breath of air over the glossy leaves: the lit ones turn and shine a little more or less, in small steps, one wave a loop."""
    lit = T.isa('al_satsumaleaf') & (T.step >= 4.0) & (_hash(XX, YY, 201) > 0.45) & (YY >= top)
    wave = np.sin(2 * np.pi * (p / BEATS - (XX + 0.5 * YY) / 52.0 + 0.25 * _hash(XX, YY, 202)))
    T.lift(lit, np.round(1.6 * wave) / 2)


def scene(p, art, k=None):
    im = np.zeros((N, N, 3))
    T = still(art).copy()
    breeze(T, p, 0 if art else 29)
    picker(T, art, p)
    child(T, art, p)
    fence(T, art)
    bird(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene(beat(k), art, k), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'grove')


if __name__ == '__main__':
    skies = {'midday': [(y, pk.shade('al_noonsky', s)) for y, s in SKY[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
