"""blakeney-seals: grey seals and white pups lie along a Norfolk sandbar in pale gold light, a small boat standing off; United Kingdom, on a 64x64 LED panel.

The picture. Blakeney Point on a winter morning, seen from low over the sand. A long bar with a scalloped edge runs from our feet back to low dunes capped with marram; the channel lies in level bands
beyond it, with gold on the side of the sun and a thin far shore. The colony is strewn along the bar, large near us and a few pixels long far off: near-black, slate, brown and silver coats, each
seal gold along its back with a blue shadow on the sand. A white pup lies against its dark mother, a second beside the slate seal, a third far along the bar. An open boat with three people keeps well off.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: a wet seal has just heaved its chest out of the shallows. It humps up the wet sand and lies down; the near silver
seal scratches its side; the brown one turns to look at us; the pup wriggles along its mother and back to her chest, and she lays her head down beside it. The seal at the edge turns round, slides
in, comes up a little way off, looks and sinks. Two small waves run along the bar.

How it closes. The seal at the edge goes in and comes out again: at the end its head and shoulders rise from the shallows where frame 0 finds it. The pup ends where it began. The boat drifts 8 columns
stern first with the tide and stems it back, its bow the same way throughout. The waves pass twice a loop.

The face. The clock and the date stand on plain sky; the far shore is row 33, the top of the dunes row 30, and nothing moves above row 34. The same colony, with fewer seals.

The place. A shingle and sand spit with dunes, England's largest colony of grey seals, whose pups are born from late October to early January; people see it from open boats that keep their distance.

Scale. A level view: a thing's size is (its row - the horizon) / eye height, in pixels a metre. Art: horizon on row 18, the eye 3.2 m up; the mother 10 px a metre (an adult of 2.2 m = 22 px, drawn 24),
a pup of 0.9 m 9 px, drawn 12 with its flippers; the brown seal 17 px, drawn 19; the farthest 6 px. The boat 1.25 px a metre: 10 m = 13 px. Face: horizon on row 34, the eye 2.5 m up.

The sun is low on the left and a little beyond: gold along each back, shade toward us, shadows to the right."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'blakeney-seals'
FRAMES, SPEED = 48, 200
META = {"title": "Blakeney Point", "category": "nature",
        "description": "Pale gold light on the Norfolk coast: grey seals and their white pups lie along the sandbar at Blakeney Point, one hauls out of the shallows, and a small boat keeps its distance. "
                       "#seals #norfolk #pixelart"}
TEXT = ('#081640', '#4C0C2A')          # the series' pair for pale winter skies

pk.register_ramps({
    # from the opener of the series (cotswold_frost.py)
    'uk_iron': pk.make_ramp(['#0A0C18', '#1A1E2E', '#303646', '#50545E', '#848078', '#C8B898']),
    'uk_foam': pk.make_ramp(['#33486A', '#647E9C', '#98AEC0', '#C8D4D6', '#ECEAE0', '#FFFAEC']),
    'uk_hull': pk.make_ramp(['#0C1626', '#183048', '#28506A', '#547E8C', '#9CB6B4', '#EEEEDE']),
    'uk_skin': pk.make_ramp(['#30142A', '#683230', '#A25C3C', '#DA9464', '#F8C49C', '#FFEAD6']),
    'uk_cloth_red': pk.make_ramp(['#34102E', '#701632', '#AE2632', '#DC4C3C', '#F88E6C', '#FFD8BE']),
    'uk_cloth_yellow': pk.make_ramp(['#4E2E3C', '#966034', '#D89A30', '#FAC84C', '#FFE692', '#FFF8D6']),
    'uk_cloth_navy': pk.make_ramp(['#0C1230', '#1A2650', '#304476', '#5C74A2', '#9CB0CC', '#E4EAEE']),
    # a wide winter sky: slate blue, pale blue, pearl, pale gold
    'uk_blakeney_sky': pk.make_ramp(['#3E5480', '#6480A8', '#8CA6C2', '#BCC4C4', '#EAD2A0', '#FFEAB8']),
    # the channel: slate blue, then the pearl and gold of the sky in it
    'uk_blakeney_water': pk.make_ramp(['#182A4C', '#305078', '#54789E', '#8A9EB0', '#DCC08C', '#FFE6A8']),
    # the bar: blue shade (0-3), wet lilac brown (4), pale gold (6-8)
    'uk_blakeney_sand': pk.make_ramp(['#222C4E', '#424E7A', '#786F7C', '#A08464', '#CDAA74', '#F6DCA4']),
    # marram on the dunes: blue-green shade, sage, straw
    'uk_blakeney_marram': pk.make_ramp(['#1C2A40', '#34465A', '#5A6060', '#8A7E5C', '#BCA068', '#ECD092']),
    # four coats, each blue in shade and gold where the sun lies along the back
    'uk_blakeney_slate': pk.make_ramp(['#10162C', '#2A3450', '#4A566E', '#7C828C', '#C4B8A0', '#FBE6B8']),
    'uk_blakeney_brown': pk.make_ramp(['#1A1424', '#3A2C38', '#644A40', '#947052', '#CEA878', '#FCDFA8']),
    'uk_blakeney_silver': pk.make_ramp(['#1E263E', '#424E68', '#707A8A', '#A2A49E', '#DACDAE', '#FFF0C8']),
    'uk_blakeney_black': pk.make_ramp(['#0A0C1A', '#1A1E30', '#30364A', '#5C5A60', '#B89C78', '#F6DCA4']),
    # a pup's white fur: blue shade, cream
    'uk_blakeney_pup': pk.make_ramp(['#4A5478', '#7480A2', '#A2A8BC', '#D2CEC8', '#F2E4C8', '#FFF8E4']),
})
FINE = ('uk_blakeney_sky', 'uk_blakeney_water', 'uk_blakeney_sand', 'uk_foam')   # quarter steps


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


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



def interp(pts, x):
    return np.interp(x, *zip(*pts))


# ---- the seals: a body is a tapering tube along a hand-set spine; heads, flippers and pups are drawn by hand

COATS = {   # ramp, the flank's step, how far its blotches lie from it, and the step of its sunlit back
    'slate': ('uk_blakeney_slate', 4.0, -1.7, 8.4), 'brown': ('uk_blakeney_brown', 4.2, -1.7, 8.6), 'silver': ('uk_blakeney_silver', 4.8, -1.0, 9.2), 'black': ('uk_blakeney_black', 2.8, 1.6, 8.6),
}

# heads facing left. l lit fur, h and m the flank's tones, s shade, p pale muzzle, q its shade, e eye, n nostril, k mouth
HEADS = {
    'roman': ['....lll..',
              '..llhhmm.',
              'llhhemmmm',
              'nhqmmmmms',
              'pqpmmmms.',
              '.kqsss...'],
    'low': ['.....ll..',
            '..lllhhm.',
            'lhhhemmmm',
            'nhqmmmmms',
            'pqpkmmss.'],
    'sleep': ['.....ll..',
              '..lllhhm.',
              'lhhkkmmmm',
              'nhqmmmmms',
              'pqpkmmss.'],
    'front': ['..lhhm..',
              '.lhhhmm.',
              '.hemmes.',
              '.hmppms.',
              '.hpnnps.',
              '..qppq..'],
    'mid': ['..lll..',
            '.lhhmm.',
            'lhhemmm',
            'nqmmmms',
            '.pqsss.'],
    'mid_low': ['...ll..',
                '.lhhmm.',
                'lhhemmm',
                'nqpmmss'],
    'mid_front': ['.llhm..',
                  'llhhhmm',
                  'lehhems',
                  'hhppmms',
                  '.pnnqs.',
                  '..qqs..'],
}
FLIPPERS = {
    'hind': ['.hl.', 'lmhl', 'smms'],            # lying on the sand, spread
    'hind_up': ['l..l', 'hl.m', '.hms', '..s.'],     # held up
    'hind_s': ['.l', 'hm', 'sm'],
    'hind_up_s': ['l.h', 'hmm', '.ms'],
    'fore': ['hm..', 'lmh.', '.llh'],            # propping the chest
    'fore_s': ['hm.', '.lh'],
    'flat': ['ss..', 'shm.', '.shh'],             # lying along the belly
    'scratch': ['...ll..', '..ldd..', '..dddk.', '.dddkk.', '.ddd...', '.dd....'],       # lifted clear of the back, bent over at the wrist, its claws on the side
    'scratch_b': ['...lll.', '..ldddl', '..dddkk', '.ddd..k', '.ddd...', '.dd....'],
}
# a pose: the spine (x, y, r) with y 0 at the foot row's lower edge, the head with its top left pixel, and the flippers; all face left
POSES = {
    'rest': ([(23, -.6, 1.0), (20, -1.5, 1.8), (15.5, -3.0, 2.9), (10.5, -3.8, 3.5), (7, -5.0, 3.2), (5.4, -7.0, 2.7)], ('roman', -1, -11), [('hind', 22, -3), ('fore', 7, -3)]),
    'look': ([(23, -.6, 1.0), (20, -1.5, 1.8), (15.5, -3.0, 2.9), (10.5, -3.8, 3.5), (6.6, -4.2, 3.0), (4.6, -5.0, 2.6)], ('low', -2, -7), [('hind', 22, -3), ('fore', 8, -3)]),
    'side': ([(24, -.6, 1.0), (21, -1.5, 1.8), (16, -3.0, 2.9), (11, -3.4, 3.3), (7, -2.9, 2.9), (4.5, -2.4, 2.4)], ('sleep', -3, -5), [('hind', 23, -3), ('flat', 9, -4)]),
    'side_b': ([(24, -.6, 1.0), (21, -1.5, 1.8), (16, -3.0, 2.9), (11, -3.4, 3.3), (7, -2.9, 2.9), (4.5, -2.4, 2.4)], ('sleep', -3, -5), [('hind_up_s', 23, -4), ('flat', 10, -5)]),
    'side_mid': ([(24, -.6, 1.0), (21, -1.5, 1.8), (16, -3.0, 2.9), (11, -3.4, 3.3), (7.2, -3.9, 3.2), (4.6, -4.3, 2.7)], ('low', -3, -7), [('hind', 23, -3), ('flat', 9, -4)]),
    'side_up': ([(24, -.6, 1.0), (21, -1.5, 1.8), (16, -3.0, 2.9), (11, -3.4, 3.3), (7.4, -3.8, 3.0), (5, -5.2, 2.6)], ('roman', -2, -9), [('hind', 23, -3), ('flat', 9, -4)]),
    'scratch': ([(24, -.6, 1.0), (21, -1.5, 1.8), (16, -3.0, 2.9), (11, -3.4, 3.3), (7.4, -3.8, 3.0), (5, -5.2, 2.6)], ('roman', -2, -9), [('hind', 23, -3), ('scratch', 9, -9)]),
    'scratch_b': ([(24, -.6, 1.0), (21, -1.5, 1.8), (16, -3.0, 2.9), (11, -3.4, 3.3), (7.4, -3.8, 3.0), (5, -5.2, 2.6)], ('roman', -2, -9), [('hind', 23, -3), ('scratch_b', 9, -9)]),
    # smaller: 16-19 px
    'banana': ([(18.6, -5.4, .9), (16.8, -3.7, 1.4), (13.4, -2.7, 2.3), (9.4, -2.7, 2.8), (6, -3.5, 2.6), (4.2, -5.4, 2.2)], ('mid', -1, -9), [('hind_up_s', 17, -8), ('fore_s', 6, -2)]),
    'banana_f': ([(18.6, -5.4, .9), (16.8, -3.7, 1.4), (13.4, -2.7, 2.3), (9.4, -2.7, 2.8), (6, -3.5, 2.6), (4.2, -5.4, 2.2)], ('mid_front', 0, -10), [('hind_up_s', 17, -8), ('fore_s', 6, -2)]),
    'mid': ([(17, -.5, .8), (14.6, -1.2, 1.4), (11, -2.3, 2.2), (7.4, -2.8, 2.6), (5, -3.6, 2.4), (3.8, -5.0, 2.1)], ('mid', -1, -8), [('hind_s', 16, -3), ('fore_s', 5, -2)]),
    'mid_front': ([(17, -.5, .8), (14.6, -1.2, 1.4), (11, -2.3, 2.2), (7.4, -2.8, 2.6), (5, -3.6, 2.4), (3.8, -5.0, 2.1)], ('mid_front', 0, -9), [('hind_s', 16, -3), ('fore_s', 5, -2)]),
    'mid_flat': ([(17.6, -.5, .8), (15, -1.2, 1.4), (11.4, -2.2, 2.1), (7.6, -2.5, 2.4), (5, -2.4, 2.1), (3.6, -2.4, 1.9)], ('mid_low', -2, -4), [('hind_s', 17, -3), ('fore_s', 7, -2)]),
    'mid_hump': ([(15.4, -.5, .8), (13.4, -1.6, 1.5), (10.4, -3.6, 2.3), (7.4, -3.6, 2.5), (5, -3.0, 2.2), (3.6, -3.0, 1.9)], ('mid_low', -2, -5), [('hind_s', 15, -3), ('fore_s', 5, -2)]),
}


def spline(pts, n=14):
    """A smooth line through (x, y, r) points."""
    p = np.array(pts, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    out.append(p[-2])
    return np.array(out)


def seal(T, pose, x, foot, coat, seed=0, right=False, wet=0.0, width=22, belly=False):
    """An adult lying with its lowest row on `foot`, its drawing's column 0 at x: gold along the back, its coat's own tone and blotches on the flank, blue shade below. The blotches keep their
    places on the body in every pose. `right` mirrors it about its `width`."""
    spine, (hname, hx, hy), flips = POSES[pose]
    ramp, base, spots, sun = COATS[coat]
    s = spline([((width - a if right else a) + x, b + foot + 1, r) for a, b, r in spine])
    px, py = XX + 0.5, YY + 0.5
    d = np.hypot(px[..., None] - s[:, 0], py[..., None] - s[:, 1]) - s[:, 2]
    i = d.argmin(-1)
    on = (d.min(-1) <= 0) & (YY <= foot)
    along = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(s[:, :2], axis=0).T))])
    up = (s[i, 1] - py) / np.maximum(s[i, 2], 0.8)
    a = vn(along[i] / 2.3 + seed * 7.3, up * 1.3 + 9, 1.0, 40 + seed)
    tone = base + np.where(up > 0.25, 0.9, np.where(up < -0.45, -1.3, 0.0)) + spots * (a > 0.62)
    if belly:
        tone = np.where((up < -0.1) & (up > -0.75) & (along[i] / along[-1] > 0.3), base + 1.3, tone)
    T.put(on, ramp, whole(np.clip(tone - wet, 0.6, 9), 2))
    top = on & ~shifted(on, 0, 1)
    T.put(top, ramp, whole(sun - 0.5 * wet - 0.8 * (a < 0.4), 2))
    base += 0.9 * (coat == 'black')                          # a near-black face needs lighter fur round its eye
    tones = {'l': sun - 0.3, 'h': base + 1.8, 'm': base + 0.6, 's': base - 1.0, 'p': base + 2.7, 'q': base + 1.2, 'd': base - 2.4}
    ink = {c: (ramp, max(0.6, min(9.6, v - 0.6 * wet))) for c, v in tones.items()}
    ink.update(e=('uk_iron', 0.3), n=('uk_iron', 0.8), k=(ramp, max(0.6, base - 2.6)))
    for name, fx, fy in [(HEADS[hname], hx, hy)] + [(FLIPPERS[f], u, v) for f, u, v in flips]:
        w = len(name[0])
        T.sprite(name, x + (width - fx - w if right else fx), foot + fy + len(name), ink, right)


# seals farther along the bar, facing left: H lit, M flank, S shade, e eye
SMALL = {
    'up': ['.HH.......', 'HeMM......', 'SMMMHHH...', '.MMMMMMHHH', '..SSSSMMMS'],
    'down': ['....HHH...', '.HHMMMMHH.', 'HeMMMMMMMH', 'SMSSSSSMMS'],
    'curl': ['.HH.......', 'HeMM.....H', 'SMMMHHH.HM', '.MMMMMMMM.', '..SSSSSS..'],
    'back': ['..HH......', '.HMMM.....', '.MMMMHH...', '.SMMMMMHH.', '..SSSMMMMH'],
}
TINY = {'up': ['HM....', 'MMHH..', '.SMMMH'], 'down': ['..HHH.', 'HMMMMH', 'MSSSMM'], 'pup': ['wc.', 'wcc']}
PUPS = {    # w lit fur, c fur, v and b blue shade, e eye, n nose
    'tuck': ['...www........',
             '..wcccw.......',
             '.wcecccwww....',
             '.ncccccccccw..',
             '..vccccccccccw',
             '..cvvcccccccwc',
             '...vbbvvvvvvv.'],
    'up': ['...www........',
           '..wcccw.......',
           '.wceccc.......',
           '.ncccccwww....',
           '..vccccccccwcw',
           '..cvvccccccccc',
           '...vbbvvvvvvv.'],
    'hump': ['.....wwww.....',
             '..wwwccccww...',
             '.wcecccccccw..',
             '.nccccccccccw.',
             '..vvvcccccccwc',
             '...vbbvvvvvvv.'],
    'small': ['.ww.....',
              'wecwww..',
              'nccccccw',
              '.vbbvvvb'],
}
# a seal turning round on the sand, seen from the front
TURN = ['...lhhm...',
        '..lhhhmm..',
        '..hemmes..',
        '..hmppms..',
        '..hpnnps..',
        '.lhqppqms.',
        'lhhmmmmmss',
        'hhmmmmmmss',
        '.smmmmsss.']
# the head of a swimming seal, looking left; right is its mirror
SWIM = {'side': ['..lll..',
                 '.lhhmm.',
                 'lhhemmm',
                 'nqmmmmm',
                 '.pqsmms'],
        'low': ['..lll..',
                'lhhemm.',
                'nqmmmms'],
        'front': ['..lhm..',
                  '.lhhhm.',
                  '.ehhem.',
                  '.hppms.',
                  '.hnnqs.']}


def small_ink(coat):
    ramp, base, _, sun = COATS[coat]
    return dict(H=(ramp, sun), M=(ramp, base + 0.2), S=(ramp, max(0.6, base - 1.4)), e=('uk_iron', 0.3))


PUP_INK = dict(w=('uk_blakeney_pup', 9.4), c=('uk_blakeney_pup', 8.0), v=('uk_blakeney_pup', 5.4), b=('uk_blakeney_pup', 3.6), e=('uk_iron', 0.3), n=('uk_iron', 1.0))

# the open boat, its bow to the left: three people sitting in it, a small motor at the stern
BOAT = ['...a...b.c...',
        'w.oo..yy.nn.t',
        'wwwwwwwwwwwwt',
        '.hhhhhhhhhhh.',
        '..ddddddddd..']
BOAT_INK = dict(a=('uk_skin', 7), b=('uk_skin', 4), c=('uk_skin', 8), o=('uk_cloth_red', 5.0), y=('uk_cloth_yellow', 5.0), n=('uk_cloth_navy', 5.4), w=('uk_hull', 9), h=('uk_hull', 4.4), d=('uk_hull', 2.0),
                t=('uk_iron', 2.4))

PLAN = {
    True: dict(horizon=18, sky=[(0, 1.0), (6, 1.9), (11, 3.6), (17, 7.6)],
               clouds=[(4, 38, 70, 0.9), (7, -8, 24, 0.8), (10, 18, 50, 1.0), (13, -6, 16, 0.7), (12, 52, 70, 0.7)],
               dunes=[(33, 21), (37, 19.4), (41, 18), (45, 18), (49, 16.4), (54, 14.6), (58, 14.8), (61, 13.8), (64, 13.4)],
               far=[(4, 27.6), (8, 26.6), (16, 25.6), (28, 24.6), (40, 23.6), (50, 22.6), (64, 22)],
               shore=[(26, 4), (27.6, 4), (29, 8), (31, 13), (33, 14), (36, 11), (38, 11), (41, 15), (44, 17), (47, 16), (50, 14), (54, 15), (58, 20), (61, 22), (64, 21)],
               runnel=[(56, 25.4, 13, 0.8), (40, 26.2, 4, 0.5)],
               boat=(13, 22), mother=(30, 50), pup=(34, 52), scratcher=(39, 62), banana=(44, 42), looker=(25, 37), pup2=(34, 38), diver=(5, 46), reach=9, swim=(3, 57),
               small=[('up', 14, 32, 'brown', False, 20, 26), ('up', 34, 31, 'black', True, 14, 19), ('up', 52, 31, 'silver', False, 8, 12)],
               tiny=[('up', 13, 28, 'slate', 0), ('up', 23, 27, 'black', 0), ('down', 32, 26, 'brown', 0), ('up', 43, 27, 'slate', 1)], tiny_pup=(28, 27)),
    False: dict(horizon=34, sky=[(0, 2.8), (5, 3.0), (16, 3.3), (25, 3.8), (33, 7.0)],
                clouds=[(29, -4, 18, 0.8), (31, 26, 54, 0.8)],
                dunes=[(34, 37), (38, 35.6), (42, 34), (46, 34), (50, 32.6), (55, 31), (59, 31.2), (62, 30.2), (64, 30)],
                far=[(4, 41.6), (8, 41), (16, 40.4), (28, 39.8), (40, 39), (50, 38.4), (64, 38)],
                shore=[(40, 4), (41.6, 4), (43, 8), (44.6, 12), (46.6, 11), (48, 9), (51, 13), (53, 14), (56, 11), (59, 12), (62, 16), (64, 16)],
                runnel=[(54, 42.6, 12, 0.6)],
                boat=(13, 37), mother=(20, 60), pup=(23, 62), scratcher=(42, 63), banana=(43, 52), looker=(24, 50), pup2=(33, 51), diver=(-3, 54), reach=1, swim=(1, 61),
                small=[],
                tiny=[('up', 12, 43, 'brown', 0), ('up', 32, 42, 'black', 0), ('up', 47, 41, 'slate', 1)], tiny_pup=(37, 42)),
}

# ---- the story: what each seal does at each of the 32 poses
SCRATCH = ['side_up'] * 3 + ['scratch'] * 2 + ['scratch_b'] * 2 + ['scratch'] * 2 + ['scratch_b'] * 2 + ['side_up'] * 5 + ['side_mid'] * 2 + ['side'] * 2 + ['side_b'] * 2 + ['side'] * 2 + ['side_mid'] * 2 + ['side_up'] * 6
# the pup: its pose, how far it has wandered along its mother's side, and whether it faces right
PUP = [('tuck', 0, 0)] * 13 + [('up', 0, 0), ('up', 0, 1), ('hump', 1, 1), ('up', 3, 1), ('hump', 4, 1), ('up', 6, 1), ('up', 6, 1), ('up', 6, 0), ('hump', 5, 0), ('up', 3, 0), ('hump', 2, 0), ('up', 0, 0),
                               ('up', 0, 0)] + [('tuck', 0, 0)] * 6
MOTHER = ['rest'] * 24 + ['look'] * 6 + ['rest'] * 2
LOOKER = ['mid_front'] * 15 + ['mid'] * 13 + ['mid_front'] * 4
BANANA = ['banana'] * 7 + ['banana_f'] * 8 + ['banana'] * 17
# the seal at the water's edge: (pose, columns from its place, rows of it under water, facing right, wet)
DIVER = [('mid', 0, 0, 1, 1.0), ('mid', 0, 0, 1, 1.0), ('mid_hump', 1, 0, 1, 1.0), ('mid', 2, 0, 1, .8), ('mid_hump', 3, 0, 1, .8), ('mid_flat', 4, 0, 1, .7)] + [('mid_flat', 4, 0, 1, .4)] * 7 + \
        [('mid', 3, 0, 1, .3)] * 3 + [('turn', 5, 0, 0, .3)] * 2 + [('mid_flat', 1, 0, 0, .3), ('mid_hump', -1, 0, 0, .3), ('mid_flat', -5, 1, 0, .8), ('mid_flat', -9, 3, 0, 1)] + \
        [('ring', -8, 0, 0, 0), ('swim_low', 0, 0, 0, 0), ('swim_side', 0, 0, 0, 0), ('swim_side', 0, 0, 0, 0), ('swim_front', 0, 0, 0, 0), ('swim_front', 0, 0, 0, 0), ('swim_low', 0, 0, 0, 0), ('ring', 0, 0, 0, 0)] + \
        [('mid', -7, 3, 1, 1), ('mid', -3, 1, 1, 1)]


def boat_at(p):
    """The boat drifts stern first with the tide, 8 columns in 20 poses, then stems it slowly back to where it lay."""
    return int(round(8 * p / 20)) if p <= 20 else int(round(8 * (BEATS - p) / 12))


def runup(p, y):
    """How far the last of a wave has run up the sand at pose p, in pixels across the shore: two waves a loop, reaching each stretch of the edge in turn."""
    a = (p / BEATS * 2 + 0.035 * y) % 1.0
    return 2.6 * np.where(a < 0.35, ease(a / 0.35), ease((1 - a) / 0.65))


def land_view(p, art):
    """Everything but the animals and the boat. Returns the tones, the dry sand's mask and the bar's edge distance (columns inland of the waterline)."""
    P = PLAN[art]
    h = P['horizon']
    T = Tones()
    T.put(YY < N, 'uk_blakeney_sky', whole(interp(P['sky'], YY) + 1.0 * np.exp(-(XX / 22) ** 2 - ((YY - h) / 7) ** 2), 4))
    for y, x0, x1, t in P['clouds']:                       # long level bars of cloud, lit from below on the sun's side
        a = np.clip((XX - x0) / (x1 - x0), 0, 1)
        thick = t * (4 * a * (1 - a)) ** 0.6 * (0.7 + 0.6 * vn(XX, 0 * XX + y, 4.0, 3))
        on = (thick > 0.3) & (YY <= y) & (YY > y - 1.6 * thick)
        T.lift(on, -0.7)
        T.lift(on & (YY == y), 1.9 - 0.010 * XX)
    d = np.maximum(YY - h, 0.4)
    # ---- water: level bands, the sky's gold on the sun's side
    lev = vn(XX / (3 + 0.35 * d), YY * 1.0, 1.0, 21) - 0.5
    gold = np.exp(-((XX - 1) / 12) ** 2)
    breathe = 0.35 * np.cos(2 * np.pi * (p / BEATS + _hash(XX // 5, YY, 9))) * (np.abs(lev) > 0.15)
    w = 4.3 - 1.9 * np.clip(d / 34, 0, 1) + 1.5 * lev + breathe
    dash = _hash(np.floor((XX + 7 * _hash(YY, 0 * YY, 5)) / (3 + 0.05 * d)), YY, 23)
    s = (XX + 0.5) - interp(P['shore'], YY + 0.5)
    k = 0.55 + 0.7 * d / (N - h)
    sx, sy = P['swim']
    calm = (np.abs(XX - sx - 3) < 7) & (np.abs(YY - sy + 1) < 5)
    lit = ~calm & ((s < -4.2 * k) | (YY + 0.5 <= interp(P['far'], XX + 0.5))) & (dash < 0.50 * gold * (1 - 0.6 * d / (N - h)))
    lit &= shifted(lit, 1, 0) | shifted(lit, -1, 0)
    T.put(YY >= h, 'uk_blakeney_water', whole(np.clip(np.where(lit, 8.0 + 1.6 * lev + breathe, w), 2.0, 9), 2))
    far = (YY == h - 1) & (vn(XX, 0 * XX, 5.0, 12) > 0.3) | (YY == h)
    T.put(far, 'uk_blakeney_slate', whole(np.where(YY == h, 3.0, 4.4) + 0.8 * vn(XX, YY, 3.0, 13), 2))
    # ---- the bar
    run = runup(p, YY) * k
    in_bar = YY + 0.5 > interp(P['far'], XX + 0.5)
    swell = vn(XX / (5 + 0.3 * d), YY / (1.0 + 0.02 * d), 1.0, 31) - 0.5
    rip = vn(XX / (2 + 0.12 * d), YY / 0.9, 1.0, 32) - 0.5
    T.put(in_bar & (s > -4.2 * k) & (s <= 0), 'uk_blakeney_water', whole(5.0 + rip, 2))          # shallows
    land = in_bar & (s > 0)
    T.put(land, 'uk_blakeney_sand', whole(5.4 + 1.3 * swell + 0.7 * rip + 1.3 * (swell + 0.35 * rip > 0.27), 2))
    T.put(land & (s < (4.4 + 3 * swell) * k), 'uk_blakeney_sand', whole(4.7 + 0.8 * rip, 2))      # wet sand
    tide = land & (s < run)
    T.put(tide, 'uk_blakeney_water', whole(5.6 + 1.0 * rip, 2))
    edge = in_bar & (np.abs(s - run) < 0.6)
    foam = vn(XX, YY + 0.5 * p, 2.2, 14)
    T.put(edge & (foam > 0.36), 'uk_foam', np.where(foam > 0.6, 7.0, 5.6))
    for cx, cy, rx, ry in P['runnel']:                     # what the tide left behind the bar's crest
        T.put(land & (((XX - cx) / rx) ** 2 + ((YY - cy + 0.8 * swell) / ry) ** 2 < 1), 'uk_blakeney_water', whole(5.4 + rip, 2))
    # ---- low dunes: sand slopes under ragged caps of marram
    x0 = P['dunes'][0][0]
    top = interp(P['dunes'], XX + 0.5) + 1.0 * (vn(XX, 0 * XX, 1.3, 17) - 0.5)
    foot = interp(P['far'], XX + 0.5) + 0.4
    dune = (YY + 0.5 > top) & (YY + 0.5 <= foot) & (XX >= x0)
    lee = interp(P['dunes'], XX + 2.5) > interp(P['dunes'], XX - 0.5) - 0.3          # the sides that look away from the sun
    deep = YY + 0.5 - top
    tuft = vn(XX + 0.7 * YY, YY * 0.8, 1.5, 19) - 0.5
    T.put(dune, 'uk_blakeney_marram', whole(np.where(lee, 4.8, 6.2) - 0.35 * deep + 2.0 * tuft + 1.2 * (deep < 1), 2))
    bare = dune & (deep > 1.5) & (vn(XX - 1.5 * YY, YY * 1.6, 4.5, 24) + 0.10 * (YY - foot + 3) > 0.60)
    bare = tidy(bare) & dune
    T.put(bare, 'uk_blakeney_sand', whole(np.where(lee, 5.0, 6.4), 2))
    return T, land & ~tide, tide, s


def water_ring(T, x, y, w):
    """A ring on still water: a short bright line on its near side and a shorter one beyond."""
    for i in range(w):
        T.dot(x + i, y + 1, 'uk_foam', 6.6)
        if 1 < i < w - 1:
            T.dot(x + i, y - 1, 'uk_foam', 5.4)


def animals(p, art):
    """Every seal at pose p, farthest first, as (foot row, its tones, casts a shadow)."""
    P = PLAN[art]
    out = []

    def add(y, draw, casts=True):
        S = Tones()
        draw(S)
        out.append((y, S, casts))

    for kind, x, y, coat, right in P['tiny']:
        add(y, lambda S: S.sprite(TINY[kind], x, y, small_ink(coat), right))
    add(P['tiny_pup'][1], lambda S: S.sprite(TINY['pup'], *P['tiny_pup'], PUP_INK))
    for kind, x, y, coat, right, a, b in P['small']:
        kind = {'up': 'down', 'down': 'up'}[kind] if a <= p < b else kind
        add(y, lambda S: S.sprite(SMALL[kind], x, y, small_ink(coat), right))
    x, y = P['looker']
    add(y, lambda S: seal(S, LOOKER[p], x, y, 'slate', 4))
    add(P['pup2'][1], lambda S: S.sprite(PUPS['small'], *P['pup2'], PUP_INK))
    x, y = P['banana']
    add(y, lambda S: seal(S, BANANA[p], x, y, 'brown', 3, right=True, width=18))
    x, y = P['mother']
    add(y, lambda S: seal(S, MOTHER[p], x, y, 'black', 1))
    kind, dx, right = PUP[p]
    add(P['pup'][1], lambda S: S.sprite(PUPS[kind], P['pup'][0] + dx, P['pup'][1], PUP_INK, bool(right)))
    x, y = P['scratcher']
    add(y, lambda S: seal(S, SCRATCH[p], x, y, 'silver', 2, belly=True))
    kind, dx, under, right, wet = DIVER[p]
    x, y = P['diver']
    dx = min(dx, P['reach'])
    if kind == 'ring':
        add(y, lambda S: water_ring(S, *(P['swim'] if dx == 0 else (x + dx + 2, y - 2)), 7), False)
    elif kind.startswith('swim'):
        ramp, base, _, sun = COATS['slate']
        ink = {'l': (ramp, sun), 'h': (ramp, 5.6), 'm': (ramp, 4.4), 's': (ramp, 3), 'p': (ramp, 6), 'q': (ramp, 5), 'e': ('uk_iron', .3), 'n': ('uk_iron', .8)}
        x, y = P['swim']

        def head(S):
            S.sprite(SWIM[kind[5:]], x, y, ink)
            for i in range(-2, 9):                         # the water round its neck: dark under the chin, a bright line either side
                side = i < 1 or i > 5
                S.dot(x + i, y + 1, 'uk_foam' if side else 'uk_blakeney_water', 6.0 if side else 1.6)
        add(y, head, False)
    elif kind == 'turn':
        ramp, base, _, sun = COATS['slate']
        ink = {'l': (ramp, sun), 'h': (ramp, base + 1.8), 'm': (ramp, base + .6), 's': (ramp, base - 1), 'p': (ramp, base + 2.7), 'q': (ramp, base + 1.2), 'e': ('uk_iron', .3), 'n': ('uk_iron', .8)}
        add(y, lambda S: S.sprite(TURN, max(0, x + dx), y, ink))
    else:
        add(y + under, lambda S: seal(S, kind, x + dx, y + under, 'slate', 5, right=bool(right), wet=wet, width=17), under == 0)
        S = out[-1][1]                                     # what lies in the shallows is a row or more under water
        away = (XX + 0.5 < interp(P['shore'], YY + 0.5) - 1) & (YY >= y) | (YY > y)
        S.step[away] = -1
        S.name[away] = -1
    return sorted(out, key=lambda o: o[0])


def frame_at(p, art):
    P = PLAN[art]
    T, land, tide, s = land_view(p, art)
    bx, by = P['boat']
    T.sprite(BOAT, bx + boat_at(p), by, BOAT_INK)
    im = np.zeros((N, N, 3))
    T.lay(im)
    figs = animals(p, art)
    shade = np.zeros((N, N), bool)
    for y, S, casts in figs:                               # the low sun stands to the left and a little beyond: shadows fall right and toward us
        if not casts:
            continue
        for r, c in zip(*np.nonzero(S.step >= 0)):
            g = y - r
            for q in (0, 1):
                u, v = int(round(c + 1.3 * g + q)), int(round(y + 0.6 + 0.3 * g))
                if 0 <= u < N and 0 <= v < N:
                    shade[v, u] = True
    shade = tidy(shade) & land
    G = Tones()
    G.put(shade, 'uk_blakeney_sand', whole(2.7 + 0.6 * (vn(XX, YY, 3.0, 33) - 0.5), 2))
    G.lay(im)
    for y, S, casts in figs:
        S.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'shore')


if __name__ == '__main__':
    skies = {'pale gold morning': [(y, pk.shade('uk_blakeney_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
