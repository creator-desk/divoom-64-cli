"""symi-armchair: one of the Greece series, for 11 June 2028. Two people carry an armchair up the five hundred wide stone steps of Symi; halfway they put it down, one of them sits in it, looks at the evening sea, and will not get up again. For a 64x64 LED panel.

The picture. A gold evening under a plum sky. Broad stone steps climb from the lower left to the upper right with a landing in the middle, a low wall along their far side. Behind it lies the bay, gold under the sky and plum toward the landing, with three small boats and a far shore of small houses; at the right painted houses in ochre, rose and pale blue stand stacked up the slope. The carriers are a broad man of forty with a black beard, a mustard T-shirt and dark trousers, below, and a young woman with long red-brown hair, a violet T-shirt and denim shorts, above. The armchair is dusty rose, with a low rounded back, two fat arms, a seat and short dark feet.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He sits in the chair, knees bent and both shoes on the stone, and looks at the sea. She bends down and takes him by the upper arm, lets go, points up the steps with a straight arm; he looks round, shakes his head, looks round again and goes back to the sea. She asks once more with both hands on the back of the chair, then turns away and sits down on the first step right beside it, shoes on the landing, a forearm along her thigh, and looks where he is looking. They stay like that while one lamp after another comes on in the harbour. Then she gets up, and he stands up after all. They bend their knees, lift the chair with both hands under it and carry it on, she above and backwards, he below. She is on the second step and he is at the foot of the first when he looks over his shoulder at the water, and that is that: they bring the chair back and set it on its old place.

How the loop closes. He straightens up while she still has her hands at the chair, and then he sits down in it again and she has him by the arm. The chair is where it was, nobody leaves the picture and nobody comes in, so the second attempt ends where the first one did. The lamps are switched off again one after another while the chair is brought back and she starts to ask; that an evening goes round like that is the loop's own idea.

The face. The light text pair stands on the plum top of the sky, a plain gradient. Roofs that rise above row 28 keep to columns 55 and up and never move; people, chair and lamps stay below row 28. In the art version everything stands four rows higher, the houses climb to the top of the picture, and the wall that carries the steps has a bougainvillea.

Facts, each from a page that was read. Greek National Tourism Organisation: the Kali Strata has five hundred wide stone steps with lively houses and small shops along it; the houses of the town stand like the seats of a theatre on the steep slopes, painted in warm colours; the harbour has colourful neoclassical houses. An encyclopedia: a stairway of stone with five hundred steps leads to the upper town, and the harbour town lies on the northeast coast. A travel site on the Dodecanese: the view from the steps is best at sunset, when the evening light falls on the harbour.

Not found in a source of that kind: the size of the steps, where along the way a landing lies, and what the gables look like in detail. They are kept plain here: a low gable with one small window, no columns.

Sizes. 11.2 px to the metre: the man 20 px for 1.78 m. A step rises 2 px or 0.18 m and is 8 px or 0.71 m deep; a guide to garden steps gives 0.15 m as the most for a riser and 0.30 m as the least for a tread, so the rise is a little high, because half of it would be one pixel. The chair is 12 by 11 px or 1.07 by 0.98 m, seat at 0.5 m; a furniture seller gives 0.85 to 0.95 m deep, 1.0 to 1.1 m high and a seat at 0.45 m. It is a little fat on purpose. The houses are smaller than life.

Set here: `stairs`, treads seen from in front and a little above whose risers show as slanting shaded bands; `sole`, which moves a foot by a column or two so that it never lies over an edge; `body`, seven rows from the hem of the shirt to the sole for everybody who stands or walks, and as much from the seat to the sole when he sits; `WALK`, a stride and a passing pose by turns, each foot on its column until it is lifted; `clear_view`, which keeps the lines of the background off a nose or a mouth; `arm`, eight pixels joined by their edges in every pose, or the build stops; `on_the_way`, where the chair stays the upright sprite of the landing and rises by whole rows while the arms of the two take up the slope.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'symi-armchair'
FRAMES, SPEED = 48, 200
META = {"title": "Halfway Up", "category": "creative",
        "description": "Evening on Symi. Two people carry an armchair up the five hundred wide stone steps from the harbour. On the landing halfway they put it down, and one of them sits in it and looks at the sea. She takes him by the arm, she points up the steps, he shakes his head. So she sits down on the step beside him, and the lamps come on across the bay. They do try once more. He is still at the foot of the next step when he looks round at the water, and the chair goes back where it was. "
                       "#greece #symi #dodecanese #armchair #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'gr_goldharbour': pk.make_ramp(['#402A4A', '#90465A', '#CE7660', '#E8A452', '#FAD27C', '#FFF4CC']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'gr_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'gr_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'gr_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'gr_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'gr_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'gr_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'gr_parasolviolet': pk.make_ramp(['#2A1A50', '#563482', '#8A5CB6', '#BC92D4', '#E2C8E8', '#FCF4F8']),
    'gr_shakepink': pk.make_ramp(['#7A3450', '#B85C7C', '#E88CA4', '#FAB6C0', '#FFDADA', '#FFF8F2']),
    'gr_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'gr_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'gr_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'gr_clay': pk.make_ramp(['#34182A', '#6E3630', '#A86040', '#CE9062', '#ECC496', '#FFF0D2']),
    'gr_plasterrose': pk.make_ramp(['#4C2E58', '#8C5070', '#C87E80', '#E8A894', '#F8CEB2', '#FFEEDC']),
    'gr_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'gr_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'gr_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'gr_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('gr_goldharbour',)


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
        self.faces = []                                # column, row and direction of every head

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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the stairs: treads eight columns deep and two rows high, a landing in the middle. Columns are told on the line the feet walk on (depth 0)
LOW, HIGH, TREAD, RISE = 8, 35, 8, 2
SLANT = 1.3                           # an edge runs this many columns to the right for each row it comes nearer
FAR, NEAR = -6, 4
STONE, WALL, CAP = 'gr_driftsand', 'gr_plasterrose', 'gr_cloth_plum'     # the cap is lilac, so that a hand or a nose before it stays skin


def up(x):
    """How many steps above (or under) the landing the tread at column x lies."""
    x = np.asarray(x, float)
    return np.where(x >= HIGH, np.floor((x - HIGH) / TREAD) + 1, np.where(x < LOW, -np.ceil((LOW - x) / TREAD), 0))


def ground(x):
    """How many rows the tread at column x lies above the landing."""
    return int(RISE * up(x))


def stairs(T, g):
    """Seen from in front and a little from above: light treads, shaded risers, worn light edges; a low wall along the far side, and under the near edge the wall that carries it all."""
    for i in range(N):
        foot = g + FAR - RISE * int(up(i - SLANT * FAR))
        for r in range(foot - 4, foot + 1):
            T.dot(i, r, *((CAP, 6) if r == foot - 4 else (WALL, 3.2 if r == foot - 3 else 2.6)))
        last = None
        for d in range(FAR, NEAR + 1):
            h = RISE * int(up(i - SLANT * d))
            r = g + d - h
            if last is not None and h < last:
                for q in range(r - RISE, r):
                    T.dot(i, q, STONE, 3.2 if q < r - 1 else 2.4)
                T.dot(i, r - RISE - 1, STONE, 7.4)
            T.dot(i, r, STONE, 7 if d == NEAR else 5.5)
            last = h
        for q in range(r + 1, N):
            T.dot(i, q, WALL, 1.6 if q == r + 1 else 2.6 + .5 * (float(_hash(i // 5 + q // 3 * 7, q // 3, 2)) > .6))


# ---- the harbour
WALLS = {'plum': ('gr_driftsand', 6, 1.7), 'slate': ('gr_denim', 6, 4), 'deep': ('gr_shirtblue', 4, 2.8), 'old rose': ('gr_plasterrose', 4, 2.8), 'ochre': ('gr_goldharbour', 5.6, 3.4), 'rose': ('gr_coral', 4.8, 3.0), 'blue': ('gr_shirtblue', 5, 3.2), 'cream': ('gr_driftsand', 6, 2.4)}


def house(T, x0, x1, top, foot, colour, lit, gable=True, windows=(), eye=True):
    """A plain painted house from column x0 to x1: `top` the row under its roof; a low gable with one small window, a tiled edge, a strip of shade at its right."""
    ramp, sun, shade = WALLS[colour]
    t = sun if lit else shade
    T.put((XX >= x0) & (XX <= x1) & (YY >= top) & (YY <= foot), ramp, t)
    T.put((XX == x1) & (YY >= top) & (YY <= foot), ramp, t - 1.8)
    T.put((XX == x0) & (YY >= top) & (YY <= foot), ramp, t + 1.2)
    mid, half, tile = (x0 + x1) / 2, (x1 - x0) / 2 + 1, 5.4 if lit else 3.2
    if gable:
        w, r = half, top - 1
        while w >= 1:
            on = (YY == r) & (np.abs(XX - mid) <= w)
            T.put(on, ramp, t + .3)
            T.put(on & ((np.abs(XX - mid) > w - 2) | (w < 3)), 'gr_clay', tile)
            w, r = w - 2, r - 1
        T.put((YY == top) & (XX >= x0) & (XX <= x1), ramp, t - 1.2)
        if half > 4:
            T.dot(np.floor(mid), top - 1, 'gr_goldharbour', .6)
    else:
        T.put((YY == top - 1) & (XX >= x0 - 1) & (XX <= x1 + 1), 'gr_clay', tile)
        T.put((YY == top) & (XX >= x0) & (XX <= x1), ramp, t - 1.2)
    for wx, wy, lamp in windows:
        on = (XX >= wx) & (XX <= wx + 1) & (YY >= wy) & (YY <= wy + 2)
        if lamp <= 0:
            T.put(on, 'gr_boatblue' if colour != 'blue' else 'gr_clay', 2.2 if lit else 1.4)
        else:
            T.put(on, 'gr_goldharbour', {1: 4.6, 2: 7.4, 3: 9}[lamp])


#      the lamps: number: (first pose, last pose) it is lit; it comes and goes in two steps
LAMPS = {1: (5, 31), 2: (6, 33), 3: (8, 32), 4: (9, 34), 5: (10, 35)}


def lamp(n, p):
    """0: dark; 1, 2: coming or going; 3: lit. The last ones burn past the end of the loop into its first poses."""
    a, b = LAMPS.get(n, (99, 98))
    q = max((v for v in (p, p + BEATS) if a <= v <= b), default=None)
    return 0 if q is None else min(3, q - a + 1, b - q + 1)


BOAT = ['..c..', 'hhhhh', '.dddd']
#      from the back to the front: columns, row under the roof, colour, in the sun or not, gable, windows (column, row, lamp). None stands behind a head
FACE = ((57, 65, 26, 'ochre', 1, 1, ((59, 29, 2), (62, 29, 0))),
        (47, 55, 30, 'blue', 1, 1, ((49, 32, 0), (52, 32, 0))),
        (39, 45, 31, 'rose', 1, 0, ((41, 33, 4),)),
        (32, 38, 36, 'slate', 0, 0, ()),
        (55, 62, 36, 'rose', 0, 0, ()),
        (39, 52, 38, 'plum', 0, 0, ()))
ART = ((55, 65, 8, 'old rose', 1, 1, ((57, 11, 0), (61, 11, 4))),
       (45, 53, 13, 'ochre', 1, 1, ((47, 16, 2), (50, 16, 0))),
       (37, 44, 18, 'blue', 1, 1, ((39, 20, 0), (42, 20, 5))),
       (54, 61, 18, 'rose', 1, 0, ((56, 20, 0), (59, 20, 0))),
       (45, 54, 24, 'deep', 1, 1, ((47, 27, 0), (51, 27, 0))),
       (58, 66, 26, 'ochre', 0, 0, ((60, 28, 0),)),
       (32, 40, 26, 'ochre', 1, 1, ((34, 28, 0), (37, 28, 0))),
       (39, 46, 32, 'plum', 0, 0, ()),
       (30, 38, 33, 'slate', 0, 0, ()),
       (47, 56, 33, 'cream', 0, 0, ()))
FAR_LAMPS = {1: (5, 30), 3: (9, 28), 5: (17, 31)}


def harbour(T, p, art):
    h = 26 if art else 32
    sky = ((0, 0), (10, .7), (17, 2.0), (22, 4.0), (26, 6.4)) if art else ((0, 0), (12, .4), (25, 1.0), (28, 2.6), (32, 5.4))
    T.put(YY < N, 'gr_goldharbour', whole(np.interp(YY, *zip(*sky)), 4))
    # the sea: gold under the sky, plum toward us
    T.put(YY >= h, 'gr_goldharbour', whole(np.interp(YY, (h, h + 4, h + 9), (5.6, 3.0, 2.2)) + .6 * (vn(XX / 3.2, YY * 1.3, 1.6, 3) > .64), 2))
    # the far side of the bay with its small houses
    T.put((YY < h + 1) & (YY >= h - 2 - 4 * np.cos(XX / 14)) & (XX < 22), 'gr_goldharbour', 1.6)
    for x, r, c in ((0, 28, 'ochre'), (4, 30, 'blue'), (8, 28, 'rose'), (12, 30, 'cream'), (16, 31, 'ochre')):
        house(T, x, x + 2, r + h - 32, r + h - 30, c, False, False)
    for n, (x, r) in FAR_LAMPS.items():
        if lamp(n, p):
            T.dot(x, r + h - 32, 'gr_goldharbour', {1: 4.6, 2: 7.4, 3: 9}[lamp(n, p)])
    T.put((YY == h) & (XX < 22), 'gr_goldharbour', 1.0)
    for x, r, ramp in ((1, 4, 'gr_cloth_white'), (25, 3, 'gr_boatblue'), (6, 9, 'gr_coral')):
        T.sprite(BOAT, x, h + r, {'h': (ramp, 5.4), 'd': (ramp, 2.4), 'c': ('gr_cloth_white', 5)})
    for x0, x1, top, colour, lit, gable, windows in ART if art else FACE:
        house(T, x0, x1, top, 60, colour, lit, gable, [(x, r, lamp(n, p)) for x, r, n in windows])


# ---- the armchair: one shape, twelve columns by eleven rows, looking left. BACK is what is behind somebody who sits in it, FRONT the near arm
ROSE = {'o': ('gr_shakepink', 5), 'q': ('gr_shakepink', 3.2), 's': ('gr_shakepink', 2.2), 'c': ('gr_shakepink', 4.2), 'd': ('gr_shakepink', 1.2), 'f': ('gr_dog', 1.6)}
BACK = ['.......ooo..',
        '.....ooqqqq.',
        '.....oqqqqqs',
        '.....oqqqqqs',
        'ooo..oqqqqqs',
        'oqqqcccqqqqs',
        'oqcccccccqqs',
        'dccccccccqqs',
        'dqqqqqqqqqqd',
        '.dddddddddd.',
        '.f........f.']
FRONT = ['............',
         '............',
         '............',
         '............',
         '..oooooo....',
         '.oqqqqqqo...',
         '.oqssssqqq..',
         '.dqqqqqqqqs.',
         '.dqqqqqqqqd.',
         '.dddddddddd.',
         '.f........f.']


def chair(T, x, foot, part):
    """Its left edge at column x, its feet on row `foot`. It is never tilted: whoever carries it takes up the slope."""
    T.sprite(part, x, foot, ROSE)


# ---- the two people. Told from the middle column c and the row F their soles are on, looking right; face=-1 turns them round
WHO = {'man': dict(skin=('gr_skinolive', 5), hair=('gr_hair', .8), top=('gr_mustard', 5), legs=('gr_denim', 1.4), shoe=('gr_dog', 2.2), wide=6),
       'woman': dict(skin=('gr_skinlight', 5.4), hair=('gr_ginger', 2.4), top=('gr_parasolviolet', 3.6), legs=('gr_denim', 4.6), shoe=('gr_boatblue', 2), wide=5)}
HEAD = {'man': ['.hhhh..', 'hhhhhh.', 'hhssss.', 'hssses.', 'hssssss', 'hbbbbb.', '.bbbb..'],
        'woman': ['.hHHh..', 'hhhhhh.', 'hhhsss.', 'hhsses.', 'hhsssss', 'hhssss.', 'hhmmm..']}


def by(tone, d):
    return tone[0], tone[1] + d


def limb(T, pts, tone, wide=1, face=1):
    """A line of pixels through the joints, `wide` columns."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(np.ceil(max(abs(x1 - x0), abs(y1 - y0)))))
        for i in range(n + 1):
            x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
            for w in range(wide):
                T.dot(np.floor(x + .5) - w * face, np.floor(y + .5), *tone)


BONE = 3


def steps(a, b):
    """The pixels from a (left out) to b, each sharing an edge with the one before it, as near to the straight line as may be."""
    out, (x, y), (dx, dy) = [], a, (b[0] - a[0], b[1] - a[1])
    i = j = 0
    while (i, j) != (abs(dx), abs(dy)):
        if j == abs(dy) or i < abs(dx) and (i + .5) * abs(dy) < (j + .5) * abs(dx):
            i += 1
        else:
            j += 1
        out.append((x + i * int(np.sign(dx)), y + j * int(np.sign(dy))))
    return out


def arm(T, who, s, e, h, face, far=False):
    """Shoulder, elbow, hand: one joined line of eight pixels in every pose, three steps to the elbow, three to the hand and one more for its width; or the build stops."""
    w = WHO[who]
    out = face if h[0] >= 0 else -face
    e, h = (s[0] + face * e[0], s[1] + e[1]), (s[0] + face * h[0], s[1] + h[1])
    for a, b in ((s, e), (e, h)):
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) != BONE:
            raise ValueError(f'arm out of reach: {a} {b}')
    d = -1.2 if far else 0
    for x, y in ([s] + steps(s, e))[:3]:
        T.dot(x, y, *by(w['top'], (-1.4 if far else .9)))
    for x, y in (steps(s, e) + steps(e, h))[2:] + [(h[0] + out, h[1])]:
        T.dot(x, y, *by(w['skin'], d))


def head(T, who, x, row, face):
    w = WHO[who]
    T.faces.append((x, row, face))
    L = {'h': w['hair'], 'H': by(w['hair'], .9), 's': w['skin'], 'm': by(w['skin'], -1), 'e': ('gr_hair', 0), 'b': ('gr_hair', 2.9)}
    for j, r in enumerate(HEAD[who]):
        for i, ch in enumerate(r):
            if ch in L:
                T.dot(x + face * (i - 3), row + j, *L[ch])
    if who == 'woman':
        for j, n in enumerate((3, 3, 2)):
            for i in range(n):
                T.dot(x + face * (i - 3 - (j > 0)), row + 7 + j, *by(w['hair'], -.4 * (i == 0)))


def clear_view(T, name, step):
    """No line of the background starts at a nose, a mouth or a chin. Two columns past the nose the sea lies without its streaks, the wall without its cap and, above the chin, its light row, and the shade over a door is door; two pixels or less of the cap beyond that go as well. `name`, `step`: the picture without the people."""
    sea, wall, cap = (T.index(n) for n in ('gr_goldharbour', WALL, CAP))
    for c, row, face in T.faces:
        for y in range(row + 3, row + 7):
            see = [x for x in (c + face * i for i in range(2, 9)) if 0 <= x < N and T.name[y, x] == name[y, x] and T.step[y, x] == step[y, x]]
            far = [x for x in see if abs(x - c) > 5 and name[y, x] == cap]
            for x in [x for x in see if abs(x - c) < 6] + (far if len(far) < 3 else []):
                if name[y, x] in (wall, cap):
                    T.name[y, x], T.step[y, x] = wall, step[y + 1, x] if y == row + 6 and name[y + 1, x] == wall else 2.6
                elif name[y, x] == sea:
                    T.step[y, x] = step[y, :32][name[y, :32] == sea].min()
                elif name[y, x] == name[y + 1, x] and (name[y - 1, x], step[y - 1, x]) != (name[y, x], step[y, x]):
                    T.step[y, x] = step[y + 1, x]


def trunk(T, who, c, row, rows, face, lean=0):
    w = WHO[who]
    b = w['wide'] // 2
    for j in range(rows):
        for i in range(-b, w['wide'] - b):
            if j == 0 and i in (-b, w['wide'] - b - 1):
                continue
            T.dot(c + face * (i + (lean if j < rows // 2 else 0)), row + j, *by(w['top'], -1.2 if i == -b or j == rows - 1 else 0))
    for i in (0, 1):
        T.dot(c + face * (i + lean), row, *(by(w['top'], -2) if who == 'man' else w['skin']))


def leg(T, who, hip, knee, foot, face, far=False, toe=3):
    """Hip, knee, ankle and a shoe; her shorts end at the knee."""
    w = WHO[who]
    d = -.9 if far else 0
    limb(T, [hip, knee], by(w['legs'], d), 2, face)
    limb(T, [knee, (foot[0], foot[1] - 1)] if who == 'man' else [(knee[0], knee[1] + 1), (foot[0], foot[1] - 1)], by(w['legs'], d) if who == 'man' else by(w['skin'], d), 2, face)
    for i in range(toe):
        T.dot(foot[0] + face * (i - 1), foot[1], *by(w['shoe'], d))


def sole(x):
    """The column nearest to x where a sole of three columns lies on one tread and not over an edge."""
    return next(x + d for d in (0, 1, -1, 2) if len({ground(x + d + i) for i in (-1, 0, 1)}) == 1)


def stand(c, feet, face):
    """Rows between the landing and the lower of the two treads somebody stands on: that leg is straight, whatever the other does."""
    return min(ground(sole(c + f * face)) for f in feet)


def body(T, who, c, F, face, feet, arms, down=0, lean=0, look=None, nod=0, lift=()):
    """Somebody on two legs, F the row of the landing. feet: columns of the near and the far foot from c, each on its own tread; arms: elbow and hand of the near and the far arm from the shoulder; lift: 'near' or 'far', the leg that swings past the other, its knee bent and its shoe off the ground."""
    hip = F - stand(c, feet, face) - 7 + down
    top = hip - 5
    s = (c + face * lean, top + 1)
    if arms[1]:
        arm(T, who, (s[0] + face, s[1]), *arms[1], face, True)
    for f, k in ((feet[1], True), (feet[0], False)):
        x = sole(c + face * f)
        y = F - ground(x)
        if ('far' if k else 'near') == lift:
            leg(T, who, (c, hip + 1), (c + face * 2, hip + 4), (c - face * 2, y - 1), face, k)
            continue
        knee = (c + face * 3, hip + 1) if down > 3 else ((c + x) / 2 + face * (.5 + down * .7), (hip + y) / 2)
        leg(T, who, (c, hip + 1), knee, (x, y), face, k)
    for k in range(lean + 1):                          # a bent back leaves no gap under the hair
        trunk(T, who, c, top, 6, face, k)
    head(T, who, c, top - 7 + nod, look or face)
    if arms[0]:
        arm(T, who, s, *arms[0], face)
    return s


def seated(T, c, F, look):
    """The man in the chair: his back against its back, thighs level on the seat, knees bent at its edge, the far shin a little further out."""
    leg(T, 'man', (c - 1, F - 6), (c - 7, F - 6), (c - 10, F), -1, True)
    leg(T, 'man', (c - 1, F - 5), (c - 6, F - 5), (c - 7, F), -1)
    trunk(T, 'man', c, F - 11, 6, -1)
    head(T, 'man', c + 1 - (look > 0), F - 18, look)


def crouched(T, x, F, up):
    """The chair and the woman at the back of it, knees bent, both hands under its lower edge; `up`: a hand's breadth off the ground. Thigh in denim, one bare shin, and stone between leg and arm."""
    w, c, top = WHO['woman'], x + 16, F - 8 - 3 * up
    L = {'t': w['top'], 'd': by(w['top'], -1.2), 'L': w['legs'], 'l': by(w['legs'], -1), 's': by(w['skin'], -.9), 'S': by(w['skin'], -2.2), 'b': w['shoe'], 'B': by(w['shoe'], -.9)}
    arm(T, 'woman', (c - 3, top + 1), (1, 2), (2, 4), -1, True)
    for part in (BACK, FRONT):
        chair(T, x, F - 3 * up, part)
    T.sprite(CROUCH[up], c - 5, F, L)
    head(T, 'woman', c, top - 7, -1)
    arm(T, 'woman', (c - 3, top + 1), (0, 3), (1, 5), -1)


def on_the_step(T, c, F, down):
    """The woman beside the chair: half way down with a hand at her knee, or sitting on the first step, shoes on the landing, a forearm along her thigh."""
    top = F - (8 if down else 11)
    leg(T, 'woman', (c, top + 5), (c - 3, F - 4 - (not down)), (c - 5, F), -1, True)
    trunk(T, 'woman', c, top, 6, -1, 0 if down else 1)
    limb(T, [(c, top + 5), (c - 3, F - 4)] if down else [(c, top + 6), (c - 3, F - 5)], WHO['woman']['legs'], 2, -1)
    leg(T, 'woman', (c - 2, F - 4), (c - 4, F - 4), (c - 4, F), -1)
    head(T, 'woman', c, top - 7, -1)
    if down:
        T.dot(c - 2, top, *WHO['woman']['top'])
        arm(T, 'woman', (c, top + 1), (1, 2), (4, 2), -1)
    else:
        arm(T, 'woman', (c - 1, top + 1), (0, 3), (2, 4), -1)


CROUCH = (['...ttttt..', '...ttttd..', '...tttttd.', '....LLttd.', '....LLLLd.', '....sSLLLL', '....sS.LLL', '....sS....', '...bbbBB..'],
          ['...ttttt..', '...ttttd..', '...ttttd..', '....ttttd.', '....ttttd.', '.....tttd.', '....LLLLl.', '....LLLl..', '....sS.Sl.', '....sS.SS.', '....sS.SS.', '...bbbBBB.'])


HANG, CARRY = ((-1, 2), (-1, 5)), ((0, 3), (3, 3))
LOWER, HIGHER, HIGHEST, LOWEST = ((1, 2), (2, 4)), ((1, 2), (4, 2)), ((2, 1), (5, 1)), ((0, 3), (1, 5))
BOTH = {n: (n, m) for n, m in ((LOWEST, LOWER), (LOWER, CARRY), (CARRY, HIGHER), (HIGHER, HIGHEST))}      # the far hand holds the rail one row higher
REST = 18
# ---- the story, pose by pose (32 poses)
#      the chair on its way: pose: how far from its place on the landing; None: it stands there
AWAY = {0: None, 15: 'low', **{16 + i: 3 * i for i in range(7)}, **{23 + i: 18 - 3 * i for i in range(7)}, 30: 'low', 31: None}
MAN = {0: 'sea', 1: 'her', 2: 'no', 3: 'her', 4: 'sea', 13: 'up', 14: 'grip', 23: 'look', 30: 'grip', 31: 'up'}
WOMAN = {0: 'tug', 1: 'point', 3: 'ask', 4: 'turn', 5: 'down', 6: 'sit', 12: 'down', 13: 'back', 14: 'grip'}
#      by how many rows she stands above him: his hands and hers; hers are up to two rows higher on the chair
HANDS = {0: (CARRY, CARRY), 2: (CARRY, LOWER), 4: (HIGHER, LOWER)}


#      his walk, by threes of columns from the old place: near and far foot from his middle, and the leg that swings. A foot that is down keeps its column
#      while he moves on by three and by six; back he goes the same way in reverse
WALK = ((1, -1, None), (-2, 3, None), (0, 0, 'near'), (3, -3, None), (0, 0, 'far'), (-3, 2, None), (1, -1, None))


def on_the_way(T, x, g, q, look):
    """Both carry: he below, looking up, she above, walking backwards. The chair is the one that stood on the landing, upright; where it is his hands decide, and it rises and sinks by whole rows."""
    a, b = x - 4, x + 15 + (q == 0)               # on the steps her face is above the chair's back and may come a column nearer
    his, hers = WALK[q][:2], (2, -1) if q % 2 else (-1, 2)
    sa, sb = stand(a, his, 1), stand(b, hers, -1)
    m, w = HANDS[sb - sa]
    s1 = body(T, 'man', a, g, 1, his, BOTH[m], look=look, lift=WALK[q][2])
    s2 = body(T, 'woman', b, g, -1, hers, BOTH[w], 0, 1)
    foot = g - sa - 10 + m[1][1]
    for part in (BACK, FRONT):
        chair(T, x, foot, part)
    arm(T, 'man', s1, *m, 1)
    arm(T, 'woman', s2, *w, -1)


def stoop(T, x, g, up):
    """The man at the front edge, knees bent, both hands under it: at the ground, or a hand's breadth above it."""
    body(T, 'man', x - 4, g, 1, (1, -1), BOTH[LOWER if up else LOWEST], 2 if up else 4, 1 if up else 2)


def people(T, p, g):
    x, his, hers, away = REST, at_pose(MAN, p), at_pose(WOMAN, p), at_pose(AWAY, p)
    if away == 'low':
        crouched(T, x, g, 1)
        stoop(T, x, g, 1)
        return
    if away is not None:
        on_the_way(T, x + away, g, away // 3, -1 if his == 'look' else 1)
        return
    if hers in ('tug', 'point', 'ask', 'turn', 'back'):
        c, face, near, far, lean = {'tug': (14, -1, HIGHER, None, 2), 'point': (15, 1, None, ((-1, 2), (-3, 3)), 0), 'ask': (14, -1, CARRY, HIGHER, 0), 'turn': (16, 1, HANG, None, 0), 'back': (16, -1, HANG, None, 0)}[hers]
        body(T, 'woman', x + c, g - 1, face, (1, -1), (near, far), 0, lean)
    if hers == 'point':                                # straight from the front of the shoulder, up along the steps
        arm(T, 'woman', (x + c + 2, g - 12), (3, 0), (5, -1), 1)
    if hers in ('sit', 'down'):
        on_the_step(T, x + 20, g, hers == 'sit')
    if hers == 'grip':
        crouched(T, x, g, 0)
    else:
        chair(T, x, g, BACK)
    if his in ('sea', 'her', 'no'):
        seated(T, x + 5, g, 1 if his == 'her' else -1)
        chair(T, x, g, FRONT)
        arm(T, 'man', (x + 5, g - 10), (0, 3), (3, 3), -1)
        if hers == 'tug':                              # her hand lies on his upper arm, in front of the shirt
            arm(T, 'woman', (x + 12, g - 12), *HIGHER, -1)
    else:
        if hers != 'grip':
            chair(T, x, g, FRONT)
        if his == 'up':
            body(T, 'man', x - 4, g, -1, (1, -1), (HANG, HANG))
        else:
            stoop(T, x, g, 0)


BLOOM = {'p': ('gr_wallpink', 3.4), 'q': ('gr_wallpink', 4.8), 'd': ('gr_wallpink', 1.6), 'g': ('gr_youngleaf', 1.4), 'G': ('gr_youngleaf', 2.6)}


def scene(p, art):
    p = p % BEATS
    g = 53 if art else 57
    T = Tones()
    harbour(T, p, art)
    stairs(T, g)
    if art:
        T.sprite(['.......gG.', '....pq.gpq', '.gpqdpqGdp', 'gGdpgdGpqg', 'pq.gpqgpqd', 'dpqgdpGgdG', 'GdpgGgpqgp'], 54, 63, BLOOM)
    name, step = T.name.copy(), T.step.copy()
    people(T, p, g)
    clear_view(T, name, step)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'halfway up')


if __name__ == '__main__':
    skies = {'the plum sky': [(y, pk.shade('gr_goldharbour', s)) for y, s in ((0, 0), (24, 1.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
