"""pecan-harvest: late-afternoon sun in an Alabama pecan grove, a tree shaker rattling the nuts down, a sweeper gathering them behind it, a grower at the burlap sacks, and a dog racing a squirrel to the nearest tree; Alabama,
on a 64x64 LED panel.

The picture. We stand on the floor of a grove and look between grey plated trunks into dusty honey light; the sun is low, out of the picture on the left. Long broken plum shade runs over straw-gold grass and fallen
leaves, and the wood at the grove's end is lost in haze. A low red machine holds a trunk between two pads close to the ground, its operator in the open seat. Farther back a small blue sweeper drives along its lane
beside a low windrow. Near us a grower kneels at two open sacks, lifts a handful of pecans and lets them run back. Three people of different ages and skin tones, all at work.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). While the dog sits watching the grower's hands, the shaker runs: trunk and crown shiver a pixel, and a few nuts and leaves come down, bounce
and lie. Under the rattle the squirrel comes down its tree, runs behind the dog's back to the sacks, takes a pecan and is off. The dog whirls round and tears after it, always behind; the squirrel goes up the trunk to the
stump of a limb, and the dog stands with its paws on the bark and looks up, tail going. Then it trots back to its place.

How the loop closes. The squirrel comes back down the same trunk, in plain sight, and the dog walks back: neither leaves the picture. The nuts that fall in the lane lie there until the sweeper's brush reaches them, on its next
time round; the windrow is drawn as already full and does not grow. The few that fall on our side of the machine sink from sight among the straw after some three seconds, which nothing in the picture explains. The sweeper leaves
at the right and comes in again at the left, as it would on its next round. The shaker stays at one tree, where a real one would move on after a few seconds.

The face. It is laid out again: the two trunks stand in the side columns, plain hazy sky lies behind the clock and date, and the nuts drop from a low limb under the date. Nothing changes between columns 10 and 54 above row 28.

The facts, from written sources. Baldwin and Mobile counties hold most of Alabama's pecans, shaken from late October into December; a shaker grips the trunk about waist high with rubber pads, and sweepers then draw nuts and
leaves into long windrows. Pecans grow 21-30 m tall, with trunks of 0.6-1.2 m, grey plated bark and yellow leaves in autumn. The grove, the machines and the people are invented.

Scale. Seen from about 2.2 m up: 13 px a metre at the grower and the dog, about 7 at the shaker, about 4 at the sweeper. The trunk it holds is 0.85 m = 6 px; the shaker with its arm 5 m = 35 px; the dog 0.55 m at the shoulder =
8 px. The people on the machines are drawn half as large again as they should be, so that they have faces, and the squirrel about twice its size.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pecan-harvest'
FRAMES, SPEED = 48, 200
META = {"title": "Pecan Harvest", "category": "nature",
        "description": "Late sun in an Alabama pecan grove: a tree shaker rattles the nuts down, a sweeper gathers them behind it, a grower lets a handful run back into a burlap sack, and a dog races a squirrel to the nearest tree. "
                       "#alabama #harvest #pixelart"}
# the series' dark text pair, for day skies
TEXT = ('#0A1744', '#520E2C')

pk.register_ramps({
    # ---- the grove
    # fallen leaves, plum brown to copper straw
    'al_leaflitter': pk.make_ramp(['#2A1C32', '#543438', '#8A543A', '#B87E4C', '#DEAE72', '#F8DEAC']),
    # copper oaks
    'al_copper': pk.make_ramp(['#321A32', '#642E34', '#A04C2C', '#CE7634', '#F0A85A', '#FFDCA0']),
    # gold leaves
    'al_gold': pk.make_ramp(['#46283A', '#865030', '#C48428', '#F0B438', '#FFD974', '#FFF4C2']),
    # pecan leaves, olive to thinning yellow
    'al_pecan': pk.make_ramp(['#262C34', '#4A4E36', '#7E7A36', '#B4A048', '#DCC878', '#F8EEBE']),
    # pecan bark, grey brown
    'al_pecanbark': pk.make_ramp(['#241E34', '#463C4C', '#746460', '#A48E7C', '#D0B898', '#F2E2C0']),
    # live oak bark: plum (0-3), brown (4-5), copper in the low sun (7-8), gold (10)
    'al_bark': pk.make_ramp(['#1E1836', '#3A2A4A', '#64465A', '#986458', '#DC965C', '#FFD088']),
    # a dusty late-afternoon sky: soft slate blue overhead (0-3), honey haze (6-8), cream by the sun (10)
    'al_grovesky': pk.make_ramp(['#5A76A4', '#8C9ABC', '#BCAEB8', '#E0BEA0', '#F4D090', '#FFE8B0']),
    # the grove's floor: plum shade (0-3), russet litter (4), straw grass in low sun (6-8), dusty glare (10)
    'al_grovefloor': pk.make_ramp(['#2A2146', '#4E3856', '#86604E', '#C0944C', '#E8C268', '#FFE9A8']),
    # the wood and the far rows, thick with lit dust: plum olive to honey
    'al_grovewood': pk.make_ramp(['#28284A', '#443F56', '#746458', '#A98F62', '#DCBE84', '#F8E6BC']),
    # ---- made things
    'al_iron': pk.make_ramp(['#10122A', '#24263E', '#424458', '#6A6A74', '#A09A94', '#DACCB6']),
    'al_steel': pk.make_ramp(['#1C2640', '#3C4A62', '#66788A', '#96A4A8', '#C8CCC0', '#F4ECD6']),
    'al_timber': pk.make_ramp(['#241830', '#48303C', '#785040', '#AA7A50', '#DAAC74', '#FADCA8']),
    # burlap, sunlit straw brown
    'al_burlap': pk.make_ramp(['#362838', '#645044', '#967A54', '#C2A472', '#E2CA9C', '#FAECCA']),
    'al_canvas': pk.make_ramp(['#4A4668', '#807A92', '#B8AAA8', '#E2D0B8', '#FAEBCE', '#FFFAE8']),
    # warm enamels
    'al_paint_red': pk.make_ramp(['#3A1030', '#781C32', '#B83032', '#E45242', '#FB9270', '#FFD6BA']),
    'al_paint_yellow': pk.make_ramp(['#4E2E3A', '#98622E', '#DC9E2E', '#FCCC4A', '#FFE890', '#FFF9D6']),
    'al_paint_blue': pk.make_ramp(['#161E4C', '#243E7C', '#3A68AC', '#6A98C8', '#A8C8DC', '#EAF0E8']),
    'al_paint_cream': pk.make_ramp(['#4C4464', '#867A90', '#C0AE9E', '#EAD6B0', '#FDEECA', '#FFFBE8']),
    # ---- living things
    # the squirrel's back and tail, the dog's coat
    'al_squirrel': pk.make_ramp(['#281E30', '#544044', '#866450', '#B48C66', '#DCB88C', '#FAE6C2']),
    'al_dog': pk.make_ramp(['#24182A', '#543634', '#8E5E3C', '#C08E58', '#E6C08C', '#FFEDCC']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    'al_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'al_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'al_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'al_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
FINE = ('al_grovesky',)   # quarter steps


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


def tube(pts, r0, r1, per=6):
    """A thick line through (x, row) points, tapering from radius r0 to r1: for each pixel how far along it lies (0..1), how far off its middle (-1 upper or left edge, 1 lower or right edge) and whether it is inside."""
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
        r = r1 + (r0 - r1) * (1 - s) ** 0.8
        d_ = np.hypot(ex, ey) / r
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, s * run[-1], along)
        off = np.where(new, np.where(ey * -dx + ex * dy >= 0, 1, -1) * d_, off)
    return along, off, best


# ---- the crew, the animals and the machines, drawn by hand

GROWER_HEAD = ['...cccc..',
               '..cccccC.',
               'bbbccccCg',
               '..nnsshhg',
               '..nesshgg',
               '..nssssg.',
               '..nssS...',
               '....SS...']
# the body kneels on the far knee, the near knee up; arms are laid on by pose
GROWER_BODY = ['......uttt....',
               '.....uttttT...',
               '.....uttttTT..',
               '.....uttttTT..',
               '.....uttttTT..',
               '......utttTT..',
               '..dddddtttT...',
               '.edddddddDD...',
               '.edDDDDddDDD..',
               '.edD...DdddDD.',
               '.edD....ddddDk',
               'kkkK....DDDDkk']
# sleeve, forearm and hand: (rows, dx, dy) from the body's corner; n is nuts held or running back
ARMS = {
    'dip': (['.....vv..', '....vvv..', '...aav...', '..aa.....', '.fa......', '.f.......'], -1, 1),
    'lift': (['.nN......', 'nNnn.....', 'fffa.vv..', '.faaavv..', '...aav...'], -1, -2),
    'pour': (['..nn.....', 'fffa.....', 'nfaa.vv..', 'n..aavv..', 'N...av...', 'nN.......'], -1, -2),
    'last': (['.........', 'fff......', 'ffaa.vv..', '...aavv..', 'n...av...', 'N........'], -1, -2),
}
GRINK = dict(c=('al_cloth_plum', 6.0), C=('al_cloth_plum', 4.0), b=('al_cloth_plum', 4.6), h=('al_steel', 3.4), g=('al_steel', 5.4), s=('al_skin', 3.2), n=('al_skin', 4.2), S=('al_skin', 2.2), e=('al_hair', 0.0))
GBINK = dict(u=('al_cloth_teal', 7.0), t=('al_cloth_teal', 5.4), T=('al_cloth_teal', 3.4), e=('al_denim', 6.4), d=('al_denim', 4.6), D=('al_denim', 2.8), k=('al_timber', 3.6), K=('al_timber', 2.0))
GAINK = dict(v=('al_cloth_teal', 6.4), a=('al_skin', 3.6), f=('al_skin', 4.6), n=('al_bark', 4.4), N=('al_bark', 2.6))

SACKS = [(['.rrrrrrr..',
           'rnNnnNnnr.',
           'RrNnnNrrR.',
           '.BRRRRRb..',
           '.LBBBBbbb.',
           'LLBBBbBbb.',
           'LBBwBBBbd.',
           'LBBBwBbbd.',
           'LBBBBwBbd.',
           '.LBBBBbd..'], 0, 0),
         (['..rrrrr..',
           '.rnNnnnNr',
           '.RRrrrrR.',
           '..LBBBbb.',
           '.LLBBBbbd',
           '.LBBwBBbd',
           '.LBBwBbbd',
           '..LBBBbd.'], 9, 1)]
SACKINK = dict(r=('al_burlap', 8.4), R=('al_burlap', 5.0), L=('al_burlap', 8.0), B=('al_burlap', 6.6), b=('al_burlap', 5.0), d=('al_burlap', 3.4), w=('al_burlap', 5.4), n=('al_bark', 5.4), N=('al_bark', 3.2))

# the dog, facing left
DOG = {
    'reach': ['....rd...........w',
              '...rddr.........ww',
              '..wedddr.......dd.',
              'nwwdddddddddddddd.',
              '..wwwdddddddddddD.',
              '...wwwdddddddDDD..',
              '...ww.wddd..DDddd.',
              '.www.www......DDdd',
              'ww..ww..........Dw'],
    'gather': ['....rd..........w.',
               '...rddr.......dww.',
               '..wedddr.dddddd...',
               'nwwdddddddddddD...',
               '..wwwdddddddddD...',
               '...wwwdddddddDD...',
               '.....wwdddDddD....',
               '.....DwwdddDD.....',
               '......wwwwd.......'],
    'sit': ['...rd.........',
            '..rddr........',
            '.wedddr.......',
            'nwwddddd......',
            '..wwwdddd.....',
            '...wwwdddd....',
            '...wwwdddddd..',
            '...wwddddddD..',
            '....wdDddddDD.',
            '....w.Dddddd..',
            '...ww..wwddDtt'],
    'alert': ['..r.dr........',
              '..rrdr........',
              '.wedddr.......',
              'nwwddddd......',
              '..wwwdddd.....',
              '...wwwdddd....',
              '...wwwddddd...',
              '...wwdddddd...',
              '....wdDdddDD..',
              '....w.dddddD..',
              '...ww..wwddDtt'],
    'up': ['.n..........',
           '.wwer.......',
           '..wddr......',
           '..wwddr.....',
           'ww.wwdd.....',
           '.wdwwddd....',
           '..ddwwdd....',
           '..w.wwddd...',
           '.ww..wdddd..',
           '.....wddddd.',
           '......ddddd.',
           '.......dddDt',
           '......dd.DD.',
           '......D...d.',
           '......w...w.',
           '.....ww..ww.'],
    'trotA': ['.....rd...........',
              '....rddr........w.',
              '...wedddr......wd.',
              '.nwwdddddddddddd..',
              '...wwwddddddddddD.',
              '....wwwdddddddDDD.',
              '....www.....DDDdd.',
              '...ww..D....d...D.',
              '...w...DD..ww..DD.'],
    'trotB': ['.....rd..........w',
              '....rddr........ww',
              '...wedddr......dd.',
              '.nwwdddddddddddd..',
              '...wwwddddddddddD.',
              '....wwwdddddddDDD.',
              '.....www....DddD..',
              '.....Dww....Ddd...',
              '.....DDww....Dww..'],
    'turn': ['...rd.....',
             '..rddr..w.',
             '..dddd.ww.',
             '..wdew.dd.',
             '...ww.ddd.',
             '..dwwddddD',
             '..dwwddddD',
             '..wwD.Ddd.',
             '..w.D..Dd.',
             '..w.w..ww.'],
}
TAIL = {0: ['..ww', '.dw.', 'dd..'], 1: ['....', '..ww', 'dddw']}
DINK = dict(d=('al_dog', 2.6), D=('al_dog', 1.4), r=('al_dog', 1.0), w=('al_cloth_white', 8.0), e=('al_hair', 0.0), n=('al_hair', 0.2), t=('al_cloth_white', 7.0))

# the squirrel, facing left; T the tail's lit fringe
SQ = {
    'runA': ['......TTTT.',
             '.r..TTTTTTT',
             'sesTTTT..TT',
             'Nqqqqqqq...',
             '.ppqqqqq...',
             '.q.q..qqqq.',
             'qq.......q.'],
    'runB': ['.....TTTTT.',
             '.r..TTTTTTT',
             'sesTTTT..T.',
             'Nqqqqqq....',
             '.ppqqqq....',
             '..qqqqq....',
             '...qq.qq...'],
    'nib': ['......TT.',
            '.r...TTTT',
            'ses.TTTTT',
            'NpqqTTTT.',
            '.ppqqTTT.',
            '.ppqqqT..',
            '..ppqqq..'],
    'climbA': ['..r..',
               '.ses.',
               'pqqq.',
               '.qqqq',
               '.pqqTT',
               'pqqqqT',
               '..TqqT',
               '..TqT.',
               '...T..'],
    'climbB': ['..r..',
               '.ses.',
               '.pqq.',
               'pqqq.',
               '.pqqTT',
               '.qqqqT',
               'qqTqqT',
               '...TqT',
               '....T.'],
}
SQINK = dict(q=('al_squirrel', 2.0), s=('al_squirrel', 5.0), r=('al_squirrel', 2.6), p=('al_paint_cream', 8.0), T=('al_copper', 4.0), e=('al_hair', 0.0), N=('al_bark', 3.0))

# the shaker, facing right: a low red machine, its operator in the open seat, the padded arm forward and low
SHAKER = ['......cccc....................',
          '......ccccCbb.................',
          '......hhssn...................',
          '......hhsen...................',
          '......hSssn...................',
          '.......Sss....................',
          '...q..ggggg...................',
          '...q.gGgggaa.o................',
          '...qqgGGgg.aao.HHHHHHHr.......',
          '...qqgGjjjj..oHrrrrrrrrR......',
          '....qqqjjjjj.orrrrrrrrrR......',
          '..rrrrrrrrjjorrrYYYYYYrR......',
          '..rrrrrrrrjj.rrrrrrrrrRR......',
          '..RRRRRRRRkkRRRRRRRRRRRR......']
SHINK = dict(c=('al_paint_cream', 7.4), C=('al_paint_cream', 5.0), b=('al_paint_cream', 5.6), h=('al_steel', 7.0), s=('al_skin', 6.0), n=('al_skin', 7.2), S=('al_skin', 4.6), e=('al_hair', 0.0), g=('al_cloth_green', 5.6), G=('al_cloth_green', 3.6), a=('al_skin', 6.0),
             j=('al_denim', 3.6), k=('al_timber', 1.4), q=('al_iron', 2.0), o=('al_iron', 1.6), H=('al_paint_red', 7.4), r=('al_paint_red', 5.0), R=('al_paint_red', 2.8), Y=('al_paint_cream', 6.8))
WHEEL9 = ['..ooooo..', '.oOOOOOo.', 'oOOyyyOOo', 'oOyyyyYOo', 'oOyyoyYOo', 'oOyyyYYOo', 'oOOYYYOOo', '.oOOOOOo.', '..ooooo..']
WHEEL6 = ['.oooo.', 'oOyyOo', 'oyyyYo', 'oyyYYo', 'oOYYOo', '.oooo.']
WINK = dict(o=('al_iron', 1.0), O=('al_iron', 2.4), y=('al_paint_cream', 6.4), Y=('al_paint_cream', 4.0))

SWEEPER = ['....cccb........',
           '....hhsn........',
           '....hsen........',
           '....Ssn.........',
           '...uuuS.........',
           '..quuaw.........',
           '..vjj.wVVVv.....',
           '.VVVvvvvvvvvm...',
           '.ooovvvvvooDmyY.',
           'oOgOoDDDogOoYyYy',
           'ogggo..oggGoyYyY',
           '.ooo....ooo..Yy.']
SWINK = dict(c=('al_denim', 4.6), b=('al_denim', 3.0), h=('al_hair', 6.0), s=('al_skin', 8.0), n=('al_skin', 8.8), S=('al_skin', 6.4), e=('al_hair', 0.0), u=('al_cloth_red', 6.4), a=('al_skin', 7.4), q=('al_iron', 2.0), w=('al_iron', 1.4), j=('al_denim', 3.0), V=('al_paint_blue', 6.4),
             v=('al_paint_blue', 4.4), D=('al_paint_blue', 2.4), o=('al_iron', 1.0), O=('al_iron', 2.4), m=('al_iron', 2.4), g=('al_paint_cream', 6.0), G=('al_paint_cream', 4.0), y=('al_paint_yellow', 4.6), Y=('al_paint_yellow', 2.6))


# ---- the plan of each version: rows and columns on the panel

# far: the horizon's row, seen from about 2.2 m up; the row a thing s px a metre stands on is far + 2.2 s; shaken: the trunk the machine holds (first column, width);
# shaker, grower, sacks: first columns and foot rows; sweep: the lane's row; near: the near tree's first free column; perch: the row the squirrel sits on; dog: its first column at rest; ground: the row of its feet; sun: the sun's foot
PLAN = {
    True: dict(far=30, shaken=(46, 6), shaker=(13, 47), grower=(50, 63), sacks=(37, 63), sweep=38, near=6, perch=29, dog=21, ground=62, sun=(-8, 30)),
    False: dict(far=35, shaken=(56, 6), shaker=(23, 49), grower=(50, 63), sacks=(37, 63), sweep=44, near=6, perch=35, dog=21, ground=62, sun=(-8, 35)),
}
SKY = {True: [(0, 2.4), (10, 4.2), (20, 6.6), (30, 9.0)], False: [(0, 2.2), (12, 2.8), (24, 3.9), (29, 6.2), (35, 9.0)]}


def shake(p):
    """1 while the crown leans a pixel to the side, 0 at rest: the machine runs for eight poses, once a loop."""
    return int(RUN[0] <= (p - RUN[0]) % BEATS + RUN[0] < RUN[1] and p % 2 == 1)


RUN = (22, 30)


# ---- the grove, still

def sky(art):
    T = Tones()
    sx, sy = PLAN[art]['sun']
    glow = 1.6 * np.clip(1 - np.hypot((XX - sx) / 2.4, YY - sy) / 16.0, 0, 1) * (YY > (0 if art else 28))
    T.put(YY >= 0, 'al_grovesky', whole(sky_steps(SKY[art], YY) + glow, 4))
    return T


def wood(T, art):
    """The wood at the grove's end and the farthest rows, in dust: rounded crowns of unlike size, palest toward the sun."""
    far = PLAN[art]['far']
    haze = np.clip(1 - (XX + 4) / 46.0, 0, 1)
    top = far - 3.0 - 3.0 * vn(XX / 7.0, 0 * XX, 1.0, 5) - 2.2 * vn(XX / 2.4, 0 * XX, 1.0, 6)
    on = (YY >= np.round(top)) & (YY <= far + 1)
    T.put(on, 'al_grovewood', whole((4.0 if art else 3.4) + 3.2 * haze + 1.8 * (vn(XX / 2.6, YY / 1.6, 1.0, 7) - 0.5) + 0.35 * (YY - far + 3), 2))
    T.lift(on & ~shifted(on, 0, 1) & (vn(XX / 2.0, 0 * XX, 1.0, 8) > 0.4), 1.2)


def floor(T, art):
    """The grove's floor: straw grass and leaves lit from low on the left, with the long broken shade of crowns and trunks across it, all of it running away from the sun."""
    P = PLAN[art]
    far = P['far']
    on = YY > far
    t = (YY - far) / (N - 1.0 - far)
    grain = 0.55 * (vn(XX / (1.6 + 3 * t), YY / 0.9, 1.0, 11) - 0.5) + 0.35 * (_hash(XX, YY, 12) - 0.5)
    step = np.interp(t, [0, 0.12, 0.45, 1.0], [8.0, 7.2, 6.4, 5.8]) - (0 if art else 0.3) + (0.6 + 1.5 * t) * grain
    sx, sy = P['sun']
    turn = np.arctan2(YY - sy + 3.0, XX - sx)                       # the bearing from the sun's foot, and how far out
    out = np.log(np.hypot(XX - sx, 2.4 * (YY - sy)) + 1.0)
    crowns = vn(turn * 6.5, out * 2.2, 1.0, SEED[art]) + 0.34 * (vn(turn * 26, out * 9.0, 1.0, 17) - 0.5) + 0.10 * (_hash(XX, YY, 18) - 0.5)
    open_ = np.exp(-((XX - 18) / 15.0) ** 4 - ((YY - P['ground'] + 3) / 6.5) ** 4) + np.exp(-((XX - 48) / 4.5) ** 4 - ((YY - P['grower'][1] + 13) / 4.0) ** 4)        # the strip the race runs over lies in the sun
    dark = np.clip((crowns - (0.47 if art else 0.43) - 0.5 * open_) * 9, 0, 1) * np.clip((t - 0.05) * 9, 0, 1)
    for m, w, start in SHADOWS[art]:
        e = np.clip(1.5 - np.abs(np.tan(turn) - m) / (w * (0.8 + 0.4 * vn(XX / 4.0, YY / 1.4, 1.0, 19))), 0, 1) * (XX > start)
        dark = np.maximum(dark, e)
    low = np.clip((t - 0.97 + 0.26 * (vn(XX / 5.0, YY / 1.6, 1.0, 14) - 0.5)) * 9, 0, 1)
    dark = np.round(np.maximum(dark, 0.9 * low) * 3) / 3
    clean = tidy(tidy(dark > 0.5))                                  # no specks or little rings of shade
    dark = np.where(clean, np.maximum(dark, 2 / 3), np.minimum(dark, 1 / 3))
    T.put(on, 'al_grovefloor', whole(step - 3.8 * dark, 2))
    litter = on & (_hash(XX, YY, 15) > 0.965 - 0.03 * t) & (t > 0.25)
    litter &= (open_ < 0.3) & ~((XX > 46) & (YY > P['grower'][1] - 20)) & ((XX > 14) | (YY < P['sweep']))
    T.put(litter, 'al_gold', whole(6.0 - 2.8 * dark, 2))
    # the windrow the sweeper leaves along its lane: nuts and leaves in a low ragged line
    y = P['sweep'] + 1
    row = (YY == y) & (vn(XX / 3.0, 0 * XX, 1.0, 41) > 0.25)
    T.put(row, 'al_leaflitter', whole(4.4 + 1.6 * (_hash(XX, YY, 42) - 0.5) - 0.8 * dark, 2))
    T.put((YY == y - 1) & (vn(XX / 3.0, 0 * XX, 1.0, 41) > 0.62), 'al_leaflitter', 6.0)


# the shadows of the two trunks we see: slope from the sun's foot, half width, first column
SEED = {True: 13, False: 13}
SHADOWS = {True: [(0.335, 0.022, 50), (3.2, 0.22, 4)], False: [(0.262, 0.020, 60), (3.2, 0.22, 4)]}


def trunk(T, x0, w, foot, top, seed, lean=0.0, lit=0.0):
    """A pecan trunk: grey plated bark, honey along its sunny left edge, plum behind; it flares a little at the foot."""
    h = np.clip((foot - YY) / 9.0, 0, 1)
    flare = (1 - h) ** 3 * w * 0.28
    x = XX - np.round(lean * (foot - YY)) - x0
    on = (x >= -np.round(flare)) & (x <= w - 1 + np.round(flare)) & (YY <= foot) & (YY >= top)
    u = np.clip(x / max(w - 1, 1), 0, 1)
    plate = vn(x / 1.3, YY / 3.4, 1.0, seed) - 0.5
    T.put(on, 'al_pecanbark', whole(5.4 - 3.4 * u + 2.6 * plate + lit, 2))
    T.lift(on & ~shifted(on, 1, 0) & (_hash(0 * XX, YY // 2, seed) > 0.18), 2.4)
    return on


def limb(T, pts, r0, r1, seed):
    along, off, best = tube(pts, r0, r1)
    on = best <= 1.0
    T.put(on, 'al_pecanbark', whole(3.2 - 1.0 * off + 2.4 * (vn(along / 3.0, off, 1.0, seed) - 0.5), 2))
    return on


def leaves(T, blobs, seed):
    """Sprays of pecan leaves, thinned by autumn: olive shade inside, yellow where the sun comes through, sky in between."""
    every = np.zeros((N, N), bool)
    for i, (cx, cy, rx, ry) in enumerate(blobs):
        ux, uy = (XX - cx) / rx, (YY - cy) / ry
        on = np.hypot(ux, uy) < 0.46 + 1.05 * (0.62 * vn(XX / 2.6, YY / 1.7, 1.0, seed + i) + 0.38 * _hash(XX, YY, seed + i) - 0.10)
        on &= vn(XX / 1.9, YY / 1.3, 1.0, seed + 40 + i) < 0.80
        g = 0.6 * vn(XX / 1.8, YY / 1.2, 1.0, seed + 80 + i) + 0.4 * _hash(XX, YY, seed + 81 + i) - 0.5
        T.put(on, 'al_pecan', whole(3.0 - 1.4 * ux + 0.5 * uy + 3.6 * g, 2))
        every |= on
    rim = every & ~shifted(every, 1, 0)
    gold = rim & (_hash(XX, YY, seed + 7) > 0.35)
    T.put(gold, 'al_gold', whole(4.4 + 2.4 * vn(XX, YY, 4.0, seed + 9), 2))
    return every


GROVE = {
    True: dict(mid=[(19, 2, 36, 0, 21, 0.03, -1.4), (33, 2, 35, 0, 22, -0.02, -1.0), (27, 1, 33, 0, 23, 0.0, -0.4), (60, 3, 38, 0, 24, 0.0, -1.6)],
               limbs=[([(47, 17), (41, 11), (33, 7), (23, 5)], 1.9, 0.6, 31), ([(50, 14), (56, 8), (66, 3)], 1.9, 0.8, 32), ([(48, 9), (45, 2), (43, -4)], 1.6, 0.8, 33)],
               crown=[(39, 6, 9, 3.6), (28, 4, 9, 3.2), (45, 2, 8, 3), (55, 3, 9, 3.6), (62, 9, 5, 3), (33, 11, 6, 2.0), (42, 14, 5, 1.8), (57, 14, 5, 2.0)],
               rest=[(2, 2, 10, 4), (13, 1, 8, 3), (8, 8, 6, 2.6), (22, 0, 8, 2), (36, 0, 8, 2), (17, 17, 5, 2.2), (24, 20, 4, 1.6), (32, 18, 4, 1.8), (10, 14, 4, 2)]),
    False: dict(mid=[],
                limbs=[([(57, 32), (50, 30.0), (42, 30.4), (36, 30.8)], 1.4, 0.6, 31), ([(58, 14), (62, 6), (66, 2)], 1.6, 0.8, 32), ([(61, 22), (66, 17)], 1.4, 0.8, 33)],
                crown=[(61, 3, 4, 4), (62, 12, 3, 3), (60, 9, 2.4, 2), (45, 31.6, 6, 1.7), (38, 31.6, 4, 1.6), (53, 32, 4, 1.6), (62, 26, 3, 3)],
                rest=[(1, 3, 7, 4), (4, 10, 4, 2.6), (3, 18, 5, 2.4), (6, 26, 3, 1.6), (0, 24, 6, 3)]),
}


_STILL = {}


def still(art):
    """What never moves behind the machine: sky, wood, floor, the other trees."""
    if art not in _STILL:
        P, G = PLAN[art], GROVE[art]
        T = sky(art)
        wood(T, art)
        floor(T, art)
        for x, w, foot, top, seed, lean, lit in G['mid']:
            trunk(T, x, w, foot, top, seed, lean, lit)
        near = Tones()
        leaves(near, G['rest'], 60)
        trunk(near, P['near'] - 9, 9, P['ground'] + 1, 0, 26)
        # the squirrel's limb: short, thick where it leaves the trunk, broken off
        x, y = P['near'] - 2, P['perch'] + 1
        limb(near, [(x, y + 4.0), (x + 4, y + 2.2), (x + 7, y + 0.8), (x + 9, y + 0.6)], 1.9, 0.8, 35)
        _STILL[art] = (T, near)
    return _STILL[art]


def shaken(art, dx):
    """The tree the machine holds, everything above the pads moved by dx pixels."""
    P, G = PLAN[art], GROVE[art]
    x0, w = P['shaken']
    foot = P['shaker'][1] - 1
    T = Tones()
    trunk(T, x0, w, foot, 0, 27)
    for pts, r0, r1, seed in G['limbs']:
        limb(T, pts, r0, r1, seed)
    leaves(T, G['crown'], 90)
    if dx:
        grip = foot - 6
        up = np.zeros((N, N), bool)
        up[:grip] = True
        s, n = T.step.copy(), T.name.copy()
        s[:, dx:], n[:, dx:] = T.step[:, :-dx], T.name[:, :-dx]
        T.step[up], T.name[up] = s[up], n[up]
    return T


# ---- the machines

def shaker(T, art, p):
    x, foot = PLAN[art]['shaker']
    tx, tw = PLAN[art]['shaken']
    T.sprite(SHAKER, x, foot - 3, SHINK)
    # the arm: low, level and thick, to a pad on each side of the trunk
    y = foot - 6
    a = x + 21
    T.put(box(a, y, tx - 2, y), 'al_paint_red', 6.6)
    T.put(box(a, y + 1, tx - 2, y + 1), 'al_paint_red', 3.6)
    T.put(box(tx - 2, y - 2, tx - 1, y + 3), 'al_iron', 2.0)
    T.put(box(tx - 1, y - 2, tx - 1, y + 3), 'al_canvas', 4.6)
    T.put(box(tx, y + 2, tx + tw - 1, y + 3), 'al_paint_red', 4.6)
    T.put(box(tx + tw, y - 1, tx + tw, y + 3), 'al_canvas', 3.4)
    T.put(box(tx + tw + 1, y - 1, tx + tw + 1, y + 3), 'al_paint_red', 3.0)
    T.sprite(WHEEL9, x + 1, foot, WINK)
    T.sprite(WHEEL6, x + 14, foot, WINK)


def sweep_x(p, art=True):
    """The sweeper drives left to right along the lane behind the shaker, 88 columns a loop, so it is off the panel when it starts again."""
    return int(round(-22 + 88 * ((p + (19 if art else 27)) % BEATS) / BEATS))


def sweeper(T, art, p, at):
    x, foot = sweep_x(at, art), PLAN[art]['sweep']
    rows = SWEEPER if p % 2 else SWEEPER[:-5] + [r[:17] + r[17:].replace('y', '_').replace('Y', 'y').replace('_', 'Y') for r in SWEEPER[-5:]]
    T.sprite(rows, x, foot, SWINK)


# ---- the grower and the sacks

def grower(T, art, p):
    x, foot = PLAN[art]['grower']
    sx, sf = PLAN[art]['sacks']
    for rows, dx, up in SACKS[::-1]:
        T.sprite(rows, sx + dx - 2 * (dx > 0), sf - up, SACKINK)
    arm = HANDS[p]
    T.sprite(GROWER_BODY, x, foot, GBINK)
    T.sprite(GROWER_HEAD, x + 3, foot - 11 + (arm == 'dip'), GRINK)
    rows, dx, dy = ARMS[arm]
    T.sprite(rows, x + dx, foot - 11 + dy + len(rows) - 1, GAINK)


HANDS = ['lift'] * 4 + ['pour'] * 5 + ['last'] * 2 + ['dip'] * 5 + ['lift'] * 4 + ['pour'] * 5 + ['last'] * 2 + ['dip'] * 5


# ---- the dog and the squirrel: which drawing, where, and turned which way, pose by pose

def dog(T, art, p):
    P = PLAN[art]
    x0, near, foot = P['dog'], P['near'], P['ground']
    q = (p + 4) % BEATS                                              # the story starts with the squirrel at the sacks; the loop starts with the race
    if q < 2 or q >= 25:
        pose, x, flip = 'sit', x0, True
    elif q == 2:
        pose, x, flip = 'alert', x0, True
    elif q == 3:
        pose, x, flip = 'turn', x0 + 2, False
    elif q < 8:
        pose, x, flip = ('reach', 'gather')[q % 2], (x0, x0 - 4, x0 - 9, near + 2)[q - 4], False
    elif q < 19:
        pose, x, flip = 'up', near - 1, False
    elif q == 19:
        pose, x, flip = 'turn', near + 3, True
    elif q < 25:
        pose, x, flip = ('trotA', 'trotB')[q % 2], near + 1 + (x0 - near - 4) * (q - 20) // 4, True
    T.sprite(DOG[pose], x, foot, DINK, flip)
    if pose == 'up':
        T.sprite(WAG[q // 2 % 2], x + 11, foot - 3, DINK)


WAG = [['..ww', '.dw.', 'dd..'], ['....', '...w', 'dddw']]


def squirrel(T, art, p):
    P = PLAN[art]
    near, foot, sack = P['near'], P['ground'] - 5, P['sacks'][0]
    q = (p + 4) % BEATS
    if q < 2:
        T.sprite(SQ['nib'], sack - 2, foot - 3, SQINK)
    elif q < 5:
        T.sprite(SQ[('runA', 'runB')[q % 2]], (sack - 10, sack - 21, near + 4)[q - 2], (foot - 4 + (not art), foot - 3, foot + 1)[q - 2], SQINK)
    elif q < 8:
        T.sprite(SQ[('climbA', 'climbB')[q % 2]], near - 1, (foot - 3, foot - 11, foot - 18)[q - 5], SQINK)
    elif q < 22:
        T.sprite(SQ['nib'], near + 1 + (q > 10), P['perch'] + 1, SQINK, flip=q > 10)
    elif q < 25:
        T.sprite(SQ[('climbA', 'climbB')[q % 2]][::-1], near - art, (foot - 17, foot - 9, foot - 1)[q - 22], SQINK)
    else:
        i = q - 25
        T.sprite(SQ[('runA', 'runB')[i % 2]], near + 1 + (sack - near - 7) * i // 6, foot - (0, 2, 4, 5, 5, 5, 4)[i] + (not art and i > 1), SQINK, flip=True)


# ---- what the shaking brings down

# each fall: the pose it lets go, its column, the row it lets go from, the row it lands on; the sweeper's lane first, then the ones that come down on our side of the machine
FALLS = {
    True: [(23, 10, 14, 'lane'), (24, 34, 13, 'lane'), (24, 35, 11, 'lane'), (25, 56, 17, 'lane'), (26, 41, 17, 54), (26, 12, 17, 'lane'), (27, 57, 15, 'lane'), (28, 54, 16, 'lane'), (28, 32, 13, 51), (28, 33, 11, 52), (29, 43, 16, 'lane'),
           (29, 28, 9, 52), (30, 57, 16, 'lane'), (30, 42, 17, 53), (30, 38, 11, 'lane'), (31, 36, 12, 55), (31, 35, 10, 54), (31, 54, 17, 'lane'), (31, 25, 8, 'lane')],
    False: [(23, 40, 33, 'lane'), (24, 38, 33, 'lane'), (25, 48, 34, 'lane'), (25, 47, 32, 'lane'), (26, 39, 33, 54), (26, 46, 33, 'lane'), (27, 53, 34, 'lane'), (28, 41, 33, 53), (28, 42, 32, 54), (29, 44, 33, 'lane'),
            (30, 53, 34, 'lane'), (30, 41, 33, 55), (31, 45, 33, 55), (31, 44, 32, 54), (31, 49, 34, 'lane'), (0, 38, 33, 54), (0, 43, 34, 'lane')],
}
# a few leaves come down slowly: the pose, column, first row, last row, how they drift
DRIFTS = {True: [(24, 36, 17, 39, 3.0), (26, 57, 18, 41, -2.0), (28, 28, 11, 37, 2.4), (31, 42, 18, 40, -2.0)], False: [(24, 47, 34, 46, 3.0), (27, 39, 33, 46, -2.6), (31, 40, 34, 45, 2.0)]}


def nuts(T, art, p, front):
    """Pecans fall in clumps, bounce once and lie. Those in the lane lie until the sweeper's brush reaches them; the few on our side sink among the straw and the nuts already there."""
    lane = PLAN[art]['sweep']
    for i, (go, x, y0, land) in enumerate(FALLS[art]):
        if (land != 'lane') != front:
            continue
        foot = lane - i % 3 if land == 'lane' else land
        a = (p - go) % BEATS
        y = y0 + 1.5 * a * a
        hit = int(np.ceil(np.sqrt((foot - y0) / 1.5)))
        if a < hit:
            T.dot(x, y, 'al_bark', 3.0)
            continue
        side = 1 if i % 2 else -1
        if a == hit:
            T.dot(x, foot, 'al_bark', 3.0)
        elif a == hit + 1:
            T.dot(x + side, foot - 3, 'al_bark', 3.0)
        elif land == 'lane':
            come = next(n for n in range(BEATS) if sweep_x(go + hit + n, art) + 13 >= x > sweep_x(go + hit + n, art))
            if a < hit + max(come, 2):
                T.dot(x + side, foot, 'al_bark', 3.0)
        elif a < hit + 13:
            T.dot(x + 2 * side, foot, 'al_bark', 3.0 if a < hit + 9 else 4.4)


def drifting(T, art, p):
    for go, x, y0, y1, side in DRIFTS[art]:
        a = (p - go) % BEATS
        y = min(y0 + 2.4 * a, y1)
        if y < y1 or a < (y1 - y0) / 2.4 + 5:
            T.dot(x + side * np.sin(min(a, (y1 - y0) / 2.4) / 2.6), y, 'al_gold', 7.4 if y < y1 else 6.0)


def dust(im, art):
    """Golden dust hanging where the low sun comes between the trunks: slanting, soft, palest near the light, and quite still."""
    P = PLAN[art]
    far = P['far']
    u = XX + 0.55 * (YY - far)
    beams = 0.45 + 0.55 * np.clip(1.6 * vn(u / 7.0, 0 * XX, 1.0, 71) - 0.3, 0, 1)
    k = 0.42 * beams * np.exp(-np.abs(YY - far + 1) / 9.0) * np.clip(1.15 - XX / 70.0, 0, 1)
    k = np.round(k * 14) / 14 * (YY > (12 if art else 28))
    return im * (1 - k[..., None]) + colours('al_grovesky', np.full((N, N), 9.4)) * k[..., None]


LATE = 2
LEAN = {True: 0.64, False: 1.0}


def scene(p, art, k=None):
    at = p if k is None else beat((k + LATE) % FRAMES)                # the sweeper keeps the same beat, a frame apart from the dog
    back, near = still(art)
    im = np.zeros((N, N, 3))
    back.lay(im)
    T = Tones()
    nuts(T, art, p, False)
    sweeper(T, art, p, at)
    T.lay(im)
    im = dust(im, art)
    tree = im.copy()
    shaken(art, 0).lay(tree)
    if shake(p):                                                     # a shiver: half way between the tree at rest and the tree a pixel to the side
        side = im.copy()
        shaken(art, 1).lay(side)
        tree = (1 - LEAN[art]) * tree + LEAN[art] * side
    im = tree
    T = Tones()
    drifting(T, art, p)
    shaker(T, art, p)
    nuts(T, art, p, True)
    T.lay(im)
    near.lay(im)
    T = Tones()
    squirrel(T, art, p)
    dog(T, art, p)
    grower(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene(beat(k), art, k), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harvest')


if __name__ == '__main__':
    skies = {'late afternoon': [(y, pk.shade('al_grovesky', s)) for y, s in SKY[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
