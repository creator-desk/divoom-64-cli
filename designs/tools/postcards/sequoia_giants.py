"""sequoia-giants: Giant Sequoias, from the California series.

The picture. A clear evening in May, high in the Sierra. We stand low, close to the foot of one colossal giant sequoia. Its cinnamon
bark runs up in long soft rounded flutes and out of the frame; its base flares into buttresses as wide as half the panel, with an
old black fire scar between two of them. The low sun on the left lights that side orange and leaves the other in wine shade. More
giants stand further off in bright air, before hazy blue-green firs. The last of the winter's snow lies between them in two
melting drifts, warm white in the sun and blue-violet in the trees' long shadows, with wet brown earth, a few new shoots and a
thread of meltwater.

Something alive. A hiker seven pixels tall, in blue with a yellow pack, at the foot of the big tree: only that size makes it a
giant. Near us a chickaree, the little Douglas squirrel of these groves, sits on a root with a cone.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the hiker's hand is on the bark, and the
chickaree gnaws its cone. The chickaree runs along the root, stops to gnaw, and runs back. The hiker takes a few steps back,
looks up for a long while, and returns to the tree. The sun on the bark warms one slow step and eases. Drops fall from the
melting edge into the meltwater, each with a tiny ring.

The face. The giant's trunk stands in the right side column and its base spreads below the date; a second giant stands at the left
edge. The clock and the date sit on plain sky, and nothing at x 10-54 above row 28 changes.

Helpers worth copying: giant (a sequoia's fluted trunk between two hand-laid edges, with its scar and sun), far_giant (a whole
tree further off), drift (a melting snow drift), root (a limb of wood along a hand-laid line).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sequoia-giants'
FRAMES, SPEED = 48, 200
META = {"title": "Giant Sequoias", "category": "nature",
        "description": "A tiny hiker looks up at a colossal giant sequoia among the last patches of snow, while a chickaree gnaws a cone on "
                       "its root. #sequoia #forest #pixelart"}
# the series' day pair: a jacaranda-violet clock and a cinnamon date
TEXT = ('#2C1660', '#581E08')

pk.register_ramps({
    # the opener's: day to evening sky, and needles
    'ca_sky': pk.make_ramp(['#4F86C4', '#86AEDC', '#BCC8E4', '#E8D4D4', '#FFDCA6', '#FFF2C8']),
    'ca_pine': pk.make_ramp(['#0C1A3C', '#10324A', '#1A5048', '#3E7446', '#8EA048', '#F0D47C']),
    'ca_meadow': pk.make_ramp(['#143A4C', '#1E6450', '#3E9444', '#8CC040', '#D2DC58', '#FFF4A4']),
    'ca_sea': pk.make_ramp(['#0C2250', '#155488', '#2F8CB0', '#7CBCD0', '#DCD8DC', '#FFE4AC']),
    # sequoia bark: wine shade (0-2), red cinnamon (3-5), orange in the sun (6-8), gold edge (9-10)
    'ca_sequoia_bark': pk.make_ramp(['#2A1034', '#5E2036', '#9C3A2C', '#D06434', '#F09A50', '#FFD490']),
    # melting snow: violet-blue shade (0-4), lilac (5-6), warm white in the sun (7-10)
    'ca_sequoia_snow': pk.make_ramp(['#4C58A0', '#7484C4', '#A4B0E0', '#D8CCE4', '#FFECD4', '#FFFAEC']),
    # wet earth under needles: plum (0-2), brown (3-5), dry and sunlit (6-10)
    'ca_sequoia_earth': pk.make_ramp(['#24142E', '#442838', '#6C4038', '#986044', '#C48C58', '#ECC484']),
    # far firs in haze: blue-green from near (0) to far (10)
    'ca_sequoia_fir': pk.make_ramp(['#0E2644', '#154458', '#266468', '#4C8A88', '#84AEB4', '#BCCCD8']),
})
FINE = ('ca_sky',)                    # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (-0.90, -0.44)                  # toward the sun: low on the left


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


# ---- sky and far ridges

def sky(T, stops, warm=None, clouds=(), ramp='ca_sky'):
    """The sky: stops of (row, step of the ramp); warm: (x, row, reach, lift) round the sun; clouds: (x, row, half length,
    depth), long thin drifts lit along their lower edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if warm:
        x, y, r, up = warm
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(clouds):
        u = (XX - cx) / half
        y0 = cy - 0.06 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.6 + 0.8 * vn(XX, 0 * XX, 5, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.2 + 1.2 * (YY >= np.round(y0)), s)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


# ---- trees

def far_pines(T, line, tall, step, seed, gap=3.2, ramp='ca_sequoia_fir'):
    """A rank of small pines along a ground line: one dark mass of overlapping narrow crowns, unlike in height and spacing, each
    with a 1 px tip and its sunny side on the left. line: the ground (column, row); tall: rows; gap: pixels between stems."""
    rnd = np.random.RandomState(seed)
    x, end = line[0][0] - 1.0, line[-1][0]
    while x <= end:
        h = tall * rnd.uniform(0.55, 1.12)
        foot = float(np.interp(x, *zip(*line)))
        d = YY - round(foot - h)
        half = 0.35 + 0.22 * d + 0.7 * (_hash(XX > x, YY // 2, seed + round(x)) - 0.4)
        on = (d >= 0) & (YY <= np.round(np.interp(XX, *zip(*line)))) & (np.abs(XX - round(x)) <= np.where(d < 2, 0, half)) & (XX <= end)
        s = step + 1.6 * (XX < round(x)) - 0.6 * (XX > round(x)) + 1.0 * (d < 2) - 0.09 * d + 1.0 * (_hash(XX, YY // 2, seed) - 0.5)
        T.put(on, ramp, whole(np.clip(s, 0.4, 8)))
        x += gap * rnd.uniform(0.6, 1.4)


def figure(im, rows, x, foot, ink):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


def edge(pts, rag=0.0, seed=1):
    """A column for each row, through (row, column) points laid by hand, with a little wander."""
    return np.interp(YY, *zip(*pts)) + rag * (vn(0 * XX, YY, 5.0, seed) - 0.5)


def giant(T, G):
    """A giant sequoia close by. G: left and right (its edges, (row, column) lists by hand), foot (its ground line, (column, row)), flutes
    (its furrows: where each lies across the trunk at the top and at the foot, 0..1, and the row it starts on), lit and dark (its tones
    toward the sun and away), seed. Between two furrows the bark is one long rounded rib: bright on the sun's side, dark as it turns into
    the next furrow. Returns the trunk's mask."""
    a, b = edge(G['left'], 0.8, G['seed']), edge(G['right'], 0.8, G['seed'] + 1)
    foot = np.interp(XX, *zip(*G['foot']))
    on = (XX >= np.round(a)) & (XX <= np.round(b)) & (YY <= np.round(foot))
    wide = np.maximum(1, b - a)
    u = (XX - a) / wide
    down = ease((YY - G['spread'][0]) / (G['spread'][1] - G['spread'][0]))
    lines = []
    for i, (top, low, start) in enumerate(G['flutes']):
        at = top + (low - top) * down
        x = np.round(a + at * wide + 1.5 * (vn(0 * XX, YY, 9.0, G['seed'] + 5 + i) - 0.5))
        lines.append((x, start))
    # the tone of the whole round trunk: full sun a little in from its left edge, falling into wine shade on the right
    s = np.interp(u, *zip(*G['light']))
    left, right = np.full((N, N), -99.0), np.full((N, N), 999.0)
    for x, start in lines:
        here = YY >= start
        left = np.where(here & (x <= XX) & (x > left), x, left)
        right = np.where(here & (x > XX) & (x < right), x, right)
    left, right = np.maximum(left, a - 1), np.minimum(right, b + 1)
    v = np.clip((XX - left) / np.maximum(1, right - left), 0, 1)
    s = s + 1.1 - 2.3 * np.abs(v - 0.36) ** 1.15 * np.where(v > 0.36, 1.5, 1.6)
    s = s + 1.1 * (vn(left * 3.1, YY, 11.0, G['seed'] + 30) - 0.5)             # long soft patches, rib by rib
    for i, (x, start) in enumerate(lines):
        lean = np.abs(np.roll(x, -2, 0) - np.roll(x, 2, 0)) / 4                   # softer where it runs aslant, or its steps read as scales
        lean[-2:] = lean[-3]
        deep = (1.5 + 1.5 * vn(0 * XX + 9 * i, YY, 7.0, G['seed'] + 40)) * np.clip(1.15 - 0.7 * lean, 0.35, 1)
        s = np.where((XX == x) & (YY >= start), s - deep * np.clip((YY - start + 2) / 4, 0, 1), s)
    s = np.where(XX == np.round(b), np.minimum(s, 1.5), s)
    T.put(on, 'ca_sequoia_bark', whole(np.clip(s, 0.5, 9.5), 2))
    return on


def scar(T, S, where):
    """An old fire scar: a black tent between two buttresses. S: left and right (its edges, (row, column) lists by hand). Charcoal with a lip
    of new bark rolled in over its sunny edge."""
    a, b = edge(S['left'], 0.9, 3), edge(S['right'], 0.9, 4)
    top, foot = S['left'][0][0], S['left'][-1][0]
    on = where & (YY >= top) & (YY <= foot) & (XX >= np.round(a)) & (XX <= np.round(b))
    u = (XX - a) / np.maximum(1, b - a)
    s = 0.2 + 1.5 * (u > 0.55) * (vn(XX * 1.6, YY * 0.3, 2.0, 8) > 0.4) + 0.8 * (YY > foot - 3)
    T.put(on, 'ca_sequoia_bark', whole(s, 2))
    lip = where & ~on & np.roll(on, -1, 1)
    T.put(lip, 'ca_sequoia_bark', S['lip'])
    lip = where & ~on & np.roll(on, 1, 1)
    T.put(lip, 'ca_sequoia_bark', S['lip'] + 1.5)


def root(T, pts, lit=7.5):
    """A root along a hand-laid line of (column, row of its top, depth): lit along its back, red in the middle, dark beneath."""
    top = np.round(np.interp(XX, [q[0] for q in pts], [q[1] for q in pts]))
    deep = np.round(np.interp(XX, [q[0] for q in pts], [q[2] for q in pts]))
    d = YY - top
    on = (XX >= pts[0][0]) & (XX <= pts[-1][0]) & (d >= 0) & (d < deep)
    s = np.where(d == 0, lit, np.where(d >= deep - 1, 1.5, lit - 2.5)) + 1.4 * (vn(XX, YY, 4.0, 17) - 0.5)
    T.put(on, 'ca_sequoia_bark', whole(s, 2))


def far_giant(T, x, foot, top, wide, seed, light=0.0, crown=()):
    """A whole giant further off. x: its middle; wide: its width above the flare; crown: its tufts (dx, row, half width, half height)."""
    t = np.clip((YY - top) / (foot - top), 0, 1)
    half = wide * (0.36 + 0.14 * t) + wide * 0.34 * np.clip((t - 0.86) / 0.14, 0, 1) ** 1.6
    a, b = np.round(x - half), np.round(x + half)
    on = (YY >= top) & (YY <= foot) & (XX >= a) & (XX < b)
    u = (XX - a) / np.maximum(1, b - a)
    s = 7.6 - 5.2 * u + light + 1.0 * (vn(XX * 3, YY, 8.0, seed) - 0.5)
    furrow = _hash(np.floor((XX - x) / 1.0), 1, seed) > 0.62
    s = s - 1.6 * (furrow & (vn(XX * 4, YY, 9.0, seed + 1) > 0.35))
    T.put(on, 'ca_sequoia_bark', whole(np.clip(s, 0.8, 8.5), 2))
    for i, (dx, r, rx, ry) in enumerate(crown):
        d = ((XX - x - dx) / rx) ** 2 + ((YY - r) / ry) ** 2 + 1.1 * (vn(XX, YY, 2.0, seed + i) - 0.5)
        c = 4.6 + light - 2.2 * (XX - x - dx) / rx * 0.6 - 2.0 * (YY - r) / ry + 1.2 * (vn(XX, YY, 2.0, seed + 9 + i) - 0.5)
        T.put(d < 1, 'ca_pine', whole(np.clip(c, 1.5, 8), 1))


def drift(T, D, shade):
    """A melting drift. D: top and foot (its edges, (column, row) lists by hand), seed. Warm white on its crest, lilac where it rolls under, with a
    wet dark line at its foot; shade: how deep in the trees' shadow each pixel lies, 0..1."""
    cols = [q[0] for q in D['top']]
    a = np.interp(XX, *zip(*D['top'])) + 1.0 * (vn(XX, 0 * XX, 4.0, D['seed']) - 0.5)
    b = np.interp(XX, *zip(*D['foot'])) + 1.6 * (vn(XX, 0 * XX, 3.0, D['seed'] + 1) - 0.5)
    on = (XX >= cols[0]) & (XX <= cols[-1]) & (YY >= np.round(a)) & (YY <= np.round(b))
    for x, y, rx, ry in D.get('hollows', ()):            # the snow has melted back round a trunk's foot
        on &= ((XX - x) / rx) ** 2 + ((YY - y) / ry) ** 2 + 0.5 * (vn(XX, YY, 2.4, D['seed'] + 7) - 0.5) > 1
    under = np.round(b) - YY
    low = ~np.roll(on, -1, 0) & on
    s = 8.1 + 0.9 * (YY - np.round(a) < 1) + 1.2 * (vn(XX * 0.4, YY, 2.6, D['seed'] + 2) - 0.5)
    s = np.where((under < 1) | low, 4.4, np.where((under < 2) | np.roll(low, -1, 0), 6.4, s))
    s = s - 5.4 * shade
    T.put(on, 'ca_sequoia_snow', whole(np.clip(s, 1.0, 9.6), 2))
    wet = ~on & np.roll(on, 1, 0)
    T.put(wet & (T.name == T.index('ca_sequoia_earth')), 'ca_sequoia_earth', 1.0)
    return on


# the hiker, seen from the side and a little from behind: h hair, s skin, j jacket, d its shade, p pack, o the pack's shade, t near leg, q far leg
HIKER = dict(
    touch=['..hh.',
           '..hs.',
           'ppjjjs',
           'opjd.',
           'opjd.',
           '..tq.',
           '..tq.'],
    stand=['..hh.',
           '..hs.',
           'ppjj.',
           'opjd.',
           'opjs.',
           '..tq.',
           '..tq.'],
    step=['..hh.',
          '..hs.',
          'ppjj.',
          'opjd.',
          'opjs.',
          '..tq.',
          '.t..q'],
    up=['..hs.',
        '.hhs.',
        'ppjj.',
        'opjd.',
        'opjs.',
        '..tq.',
        '..tq.'])
HIKER_INK = dict(h='#3A2030', s='#E8A880', j='#2470D0', d='#1A4A9C', p='#FFC830', o='#D88A28', t='#22264E', q='#343C6C')
# the chickaree, facing left: b back, l its lit edge, d the dark line on its side, u buff belly, e ear, k eye and nose, t tail, f the tail's frosted
# edge, c cone, g feet
CHICKAREE = dict(
    sit=['.e...tf.',
         'bbb..btf',
         'bkbb.btf',
         'cubbbbt.',
         'cuudbbt.',
         '.uudbb..',
         '.gg.gg..'],
    gnaw=['.....tf.',
          '.eb..btf',
          'bkbb.btf',
          'cbbbbbt.',
          'cuudbbt.',
          '.uudbb..',
          '.gg.gg..'],
    run=['.e.........',
         'bkbbb...tt.',
         'ubbbbbbtttf',
         '.uddddbbttf',
         '.uuuuubb...',
         'gg.....gg..'],
    leap=['...bbb.....',
          '.ebbbbb..tf',
          'bkbbbbbbttf',
          'uuudddbbtt.',
          '..uuuubb...',
          '...gg.gg...'])
CHICKAREE_INK = dict(b='#8C4824', l='#B8683C', d='#2E1824', u='#F0B46C', e='#5A2C24', k='#180C1C', t='#6C3424', f='#C88C58', c='#B89048', g='#6A3A2C')

# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 1.2), (12, 2.6), (24, 4.6), (34, 6.6), (42, 7.4)],
        ranks=[([(0, 43), (64, 43)], 18, 6.6, 21, 3.4), ([(0, 44), (64, 44)], 13, 3.6, 23, 3.6)],
        far=[dict(x=17, foot=44, top=3, wide=4.6, seed=4, light=-0.4, crown=[(3.0, 23.6, 2.4, 1.6), (-3.0, 20.6, 2.8, 1.9), (3.2, 17.4, 3.0, 2.2), (-3.2, 15, 3.2, 2.5), (2.8, 12, 3.4, 2.8),
                  (-2.8, 9.4, 3.2, 2.8), (0.6, 10, 2.2, 2.2), (2.2, 6.4, 3.2, 2.8), (-1.8, 4.4, 3.0, 2.6), (0.6, 1.8, 2.8, 2.2)]),
             dict(x=6, foot=47, top=-14, wide=9.5, seed=9),
             dict(x=62.5, foot=48, top=-10, wide=7, seed=12, light=-2.4)],
        ground=43,
        giant=dict(left=[(0, 32.4), (16, 31.4), (30, 30.4), (38, 29), (44, 26.6), (48, 24.2), (51, 22), (53, 18.6), (56, 16)],
                   right=[(0, 55), (16, 56), (30, 57), (40, 58.4), (47, 61), (52, 64), (60, 67)],
                   foot=[(14, 51), (20, 51), (25, 52), (30, 55), (36, 55.4), (42, 56), (48, 55), (54, 56), (64, 54)],
                   flutes=[(0.19, 0.14, 0), (0.36, 0.30, 0), (0.50, 0.42, 0), (0.56, 0.50, 27), (0.68, 0.69, 0), (0.82, 0.80, 0), (0.93, 0.91, 12)],
                   light=[(0, 8.2), (0.14, 8.0), (0.4, 6.4), (0.62, 4.4), (0.82, 2.8), (1, 1.6)], spread=(30, 54), seed=2),
        scar=dict(left=[(36, 48.6), (41, 48.0), (46, 46.4), (51, 45.4), (57, 44)], right=[(36, 48.8), (41, 49.4), (46, 50.2), (51, 51.4), (57, 53)], lip=4.0),
        drifts=[dict(top=[(-1, 46.4), (4, 45.6), (12, 44.4), (19, 43.8), (25, 44)], foot=[(-1, 59), (6, 60), (12, 58), (18, 55), (25, 52)], seed=3, hollows=[(6.5, 46.6, 7.4, 2.6), (27, 53.4, 5.8, 3.2), (17, 43.6, 4, 1.8)]),
                dict(top=[(38, 57.6), (43, 56.4), (52, 56.4), (65, 55.6)], foot=[(38, 57.8), (42, 59), (46, 60.6), (52, 60.4), (65, 61)], seed=8)],
        shadows=[(10, 47.8, 7, 1.0), (-2, 50.6, 11, 1.0)],
        roots=[[(0, 61.4, 2), (6, 60.8, 3), (13, 59.4, 3), (19, 57, 4), (25, 53.6, 5), (30, 51, 6)]],
        stream=[(47, 61.4, 0.5), (43, 61.4, 0.5), (42, 62, 1), (39, 62, 1), (35, 62.4, 1), (30, 62, 0.5), (26, 62, 0.5), (22, 63, 0.5), (18, 63.4, 0.5)],
        shoots=[(23, 60, 3), (26, 59, 2), (35, 59, 3)],
        hiker=(18, 53), chickaree=(9, 8), drop=(40, 58, 61), glints=[(47, 3), (49, 4), (46, 2), (48, 3), (47, 4), (48, 2)],
        warm=(34, 34, 8, 14)),
    False: dict(
        sky=[(0, 1.45), (10, 1.7), (20, 2.5), (27, 4.0), (40, 7.4)],
        ranks=[([(0, 45), (64, 45)], 13, 5.6, 21, 3.4), ([(0, 46), (64, 46)], 9, 2.8, 23, 3.6)],
        far=[dict(x=18.5, foot=46, top=28, wide=2.4, seed=4, light=-0.4, crown=[(1.8, 38, 1.5, 1.2), (-1.8, 36.4, 1.9, 1.5), (2.0, 34.4, 2.0, 1.8), (-1.6, 32.4, 2.2, 1.9), (1.2, 31, 2.2, 1.9), (-0.2, 28.8, 1.8, 1.6)]),
             dict(x=4, foot=49, top=-14, wide=8.4, seed=9)],
        ground=44,
        giant=dict(left=[(0, 49.6), (14, 48.8), (28, 47.6), (35, 46.6), (41, 44.6), (45, 41.4), (48, 38.4), (51, 35.6), (53, 31), (56, 26)],
                   right=[(0, 70), (60, 72)],
                   foot=[(20, 53), (27, 53), (32, 54), (38, 56), (44, 55.4), (50, 56), (57, 55), (64, 56)],
                   flutes=[(0.17, 0.15, 0), (0.34, 0.31, 0), (0.48, 0.44, 0), (0.64, 0.62, 0), (0.80, 0.80, 0)],
                   light=[(0, 8.2), (0.16, 8.0), (0.4, 6.4), (0.62, 4.4), (0.8, 2.8), (1, 1.6)], spread=(30, 54), seed=2),
        scar=dict(left=[(39, 56.6), (43, 56.2), (48, 54.6), (52, 53.8), (57, 52.6)], right=[(39, 56.8), (43, 57.4), (48, 58.0), (52, 59.2), (57, 60.6)], lip=4.0),
        drifts=[dict(top=[(-1, 48), (6, 47.4), (14, 46.6), (24, 45.4), (30, 44), (42, 43.6)], foot=[(-1, 60), (6, 61), (14, 59), (22, 57), (33, 53.4), (42, 50)], seed=3,
                     hollows=[(4, 48.6, 7.4, 2.6), (37, 53.4, 5.0, 2.6), (18.5, 45.8, 3.4, 1.4)]),
                dict(top=[(39, 57.6), (44, 56.6), (54, 57), (65, 56.6)], foot=[(39, 57.8), (43, 59), (47, 60.6), (54, 60.6), (65, 61)], seed=8)],
        shadows=[(9, 50.4, 20, 1.6), (20, 46.6, 8, 0.6)],
        roots=[[(0, 62, 2), (6, 61.4, 3), (14, 60, 3), (22, 57.6, 4), (30, 54.4, 5), (36, 52, 6)]],
        stream=[(48, 61.4, 0.5), (44, 61.4, 0.5), (43, 62, 1), (40, 62, 1), (36, 62.4, 1), (31, 62, 0.5), (27, 62, 0.5), (23, 63, 0.5), (19, 63.4, 0.5)],
        shoots=[(33, 60, 3), (36, 59, 2)],
        hiker=(33, 51), chickaree=(10, 8), drop=(41, 58, 61), glints=[(48, 3), (50, 4), (47, 2), (49, 3), (48, 4), (49, 2)],
        warm=(45, 42, 9, 10)),
}


def stroke_water(T, pts):
    """A thread of meltwater along hand-laid points (column, row, half width), pale where it holds the sky."""
    for (x0, y0, r0), (x1, y1, r1) in zip(pts, pts[1:]):
        n = int(3 * max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n + 1):
            t = i / n
            x, y, r = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r0 + (r1 - r0) * t
            for j in range(int(round(2 * r)) or 1):
                T.dot(x, round(y - r + j), 'ca_sea', 5.0 if j == 0 else 3.6)


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    for line, tall, step, seed, gap in P['ranks']:
        far_pines(T, line, tall, step, seed, gap)
    g = P['ground']
    s = 3.6 + 1.4 * (vn(XX * 0.5, YY, 2.4, 31) - 0.5) + 1.8 * np.clip((30 - XX) / 30, 0, 1)
    T.put(YY >= g, 'ca_sequoia_earth', whole(s, 2))
    for f in P['far']:
        far_giant(T, **f)
    shade = np.zeros((N, N))
    for x, y, long, half in P['shadows']:
        t = (XX - x) / long
        shade = np.maximum(shade, np.where((t >= 0) & (t < 1) & (np.abs(YY - y - 0.12 * (XX - x)) <= half), 1 - 0.3 * t, 0))
    drift(T, P['drifts'][0], shade)
    G = P['giant']
    on = giant(T, G)
    scar(T, P['scar'], on)
    for r in P['roots']:
        root(T, r)
    drift(T, P['drifts'][1], np.ones((N, N)) * 0.95)
    stroke_water(T, P['stream'])
    for x, y, h in P['shoots']:
        for j in range(h):
            T.dot(x + (j == h - 1), y - j, 'ca_meadow', 4 + 1.4 * j)
        T.dot(x - 1, y - 1, 'ca_meadow', 6.0)
    _STILL[art] = T, on
    return _STILL[art]


# ---- the stories: (from this pose on, its drawing, pixels from its place)
HIKES = [(0, 'touch', 0), (8, 'step', -1), (9, 'stand', -2), (10, 'step', -3), (11, 'up', -4), (21, 'stand', -4), (22, 'step', -3), (23, 'stand', -2), (24, 'step', -1),
         (25, 'touch', 0)]
RUNS = [(0, 'sit', 0), (2, 'gnaw', 0), (3, 'sit', 0), (4, 'run', -2), (5, 'leap', -5), (6, 'run', -8), (7, 'sit', -8), (9, 'gnaw', -8), (10, 'sit', -8), (12, 'gnaw', -8), (13, 'sit', -8),
        (16, 'gnaw', -8), (17, 'sit', -8), (25, 'runr', -6), (26, 'leapr', -3), (27, 'runr', -1), (28, 'sit', 0)]


def now(tale, p):
    return [q for q in tale if q[0] <= p][-1]


def frame_at(p, art):
    P = PLAN[art]
    T, trunk = still(art)
    im = np.zeros((N, N, 3))
    x, y, rx, ry = P['warm']
    amount = ease(math.sin(math.pi * np.clip((p - 5) / 22, 0, 1)) ** 1.0)
    lift = 1.6 * amount * np.exp(-((XX - x) / rx) ** 2 - ((YY - y) / ry) ** 2) * trunk * (T.step > 2.5)
    if not art:
        lift = lift * np.clip((YY - 29) / 4, 0, 1)
    T.lay(im, np.round(lift * 2) / 2, ('ca_sequoia_bark',))
    _, pose, dx = now(HIKES, p)
    hx, hf = P['hiker']
    figure(im, HIKER[pose], hx + dx, hf, HIKER_INK)
    _, pose, dx = now(RUNS, p)
    cx, _ = P['chickaree']
    cx += dx
    rows = CHICKAREE[pose.rstrip('r') if pose.endswith('rr') or pose in ('runr', 'leapr') else pose]
    if pose in ('runr', 'leapr'):
        rows = [r[::-1] for r in rows]
    r0 = P['roots'][0]
    foot = int(round(np.interp(cx + 3.5, [q[0] for q in r0], [q[1] for q in r0]))) - 1
    figure(im, rows, cx, foot, CHICKAREE_INK)
    wet = T.name == T.index('ca_sea')
    for i, (x0, half) in enumerate(P['glints']):         # pale dashes slip down the thread of water, two pixels a pose
        x = x0 - 2 * ((p - 5 * i) % BEATS)
        for q in range(x, x + half):
            for y in range(58, N):
                if 0 <= q < N and wet[y, q] and not wet[y - 1, q]:
                    im[y, q] = colours('ca_sea', np.array(7.6))
    dx, dy, low = P['drop']
    for begin in (2, 13, 22):                            # a drop gathers on the melting lip, falls, and opens a ring of two unlike arcs
        t = p - begin
        if t in (0, 1):
            im[dy + 1 + t, dx] = colours('ca_sea', np.array(8.0))
        for q in {2: (dx,), 3: (dx - 2, dx + 1), 4: (dx - 4, dx - 3, dx + 3)}.get(t, ()):
            im[low, q] = colours('ca_sea', np.array(7.6))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'grove')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('ca_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {c for ink in (HIKER_INK, CHICKAREE_INK) for c in ink.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
