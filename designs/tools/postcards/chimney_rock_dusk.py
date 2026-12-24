"""chimney-rock-dusk: the thin spire of Chimney Rock on its cone of clay over the North Platte valley at dusk, the last light sliding up to the tip while a cottontail hops after the sun and gives up under a yucca; one of the Nebraska series, for 23 March 2028, on a 64x64 LED panel.

The picture. We stand on a grassy rise to the southwest and look past the rock to the northeast, across the valley to a pale line of river with bare cottonwoods. The sun is low in the west, behind us on the left. The rock is two things. The cone is broad, with a broken ledge on either side at unlike heights, worn gullies and soft, broken darker layers, and its foot runs out into the grass in uneven tongues of clay and a few clods. On it, with a clear shoulder below, stands the spire: a ragged column with nearly upright sides, broken off slanting at the top, lit on the left, dark on the right, with one crack; it stands a little right of the middle. Small flat-bottomed clouds lie in a line behind it, lower than the tip and clear of the spire. In front grow dry straw-gold grass and one small soapweed yucca with last year's stalk.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The cottontail nibbles in the last warm patch of ground. Shade comes in from the left and covers it; it hops to the edge of the sun, nibbles, and is caught again; it hops to the last lit ground by the yucca, and that goes too. It sits up and looks round at the rock, where the light has only begun to climb: cone, shoulder, spire, tip. The tip goes out. Its ears go down and it tucks itself in under the blades, eyes shut, and three of them hang over its back.

How the loop closes. The sun had not set; it had gone behind a bar of cloud in the west. Now it shines out through the gap below the bar. A cloud's shade leaves the low ground first, so light comes back the same way it went, from the grass up the cone to the tip. It wakes the cottontail, which hops back to where it fed. The sky does not change, because no night has passed; that is also why no star comes out. The tip is still filling with light in the last frame.

The face. The rock is drawn smaller, whole, from row 28 down, so the clock and the date have only deep blue sky behind them, and nothing changes there. Grass, yucca and cottontail are the same in both versions.

Facts, each from a page that was read. The National Register nomination kept by the National Park Service: the rock rises about 325 feet above the base of its cone and 480 feet above the river valley, the spire alone about 120 feet; it is made of layers of Brule clay and volcanic ash, with a stratum of sandstone near the foot of the cone, and stands on the south edge of the valley. The National Park Service's leaflet on the site: Brule clay with volcanic ash and Arikaree sandstone, the harder sandstone high up; visitors are warned of rough ground, rattlesnakes and yucca plants. Earth magazine: a spire 36 metres tall. The University of Nebraska extension service: the desert cottontail lives only in the west of the state, the eastern one everywhere. Animal Diversity Web and Wikipedia: a desert cottontail is 36 to 42 cm long with ears of 6 to 9 cm, most active in early morning and evening. The Lady Bird Johnson Wildflower Center: soapweed grows to about 18 inches, in clumps 3 to 4 feet wide, with leaves of 20 to 30 inches and a flower stalk of up to about 4.5 feet.

Sizes. The rock is 43 px for 99 m on the art version, 2.3 m to the pixel, and 27 px on the face, 3.7 m to the pixel; the spire is 16 px of the 43 and 10 of the 27, for 37 percent in the source. The near ground has a scale of its own, 25 px to the metre: the cottontail is 10 px long, the yucca 13 px high and 17 wide, a small one, its broken stalk 18 px.

Where it departs from them. The light climbs far too fast: over a level horizon the edge of the shade needs about a minute and a half from the foot to the tip on that evening, and the half shade of the sun's disc three minutes more, by our own reckoning; here it takes two and a half seconds. The half shade is drawn 5 px wide so that its edge can be seen. The width of the cone is not in the sources; it is drawn from general knowledge of the shape. The spire is wider than life, or its tip would be thinner than a pixel. The cottonwoods are 1 to 2 px high and would be less. The cloud that hides the sun is behind us and is never seen. Of the visitor centre, the fences and the cemetery near the rock nothing is shown.

Set here: the ramps `ne_clayglow`, `ne_strawdusk` and `ne_rabbitfur`, in which a step up is a step from blue shade into warm sun; `sun` with SHADE and LIGHT, one way of light for the whole picture; the outline EDGE with its CRACK, the uneven foot APRON and the clods LUMPS; the cottontail BUNNY with its timing TALE.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chimney-rock-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Chimney Rock", "category": "nature",
        "description": "Dusk over the North Platte valley in Nebraska. The thin spire of Chimney Rock stands on its broad cone of clay, small clouds in a line behind it, and the last light slides up the rock to the tip. A cottontail hops after the sun from tuft to tuft until there is none left, looks round at the rock and creeps in under a yucca. Then the sun finds a gap below the clouds. "
                       "#chimneyrock #nebraska #pixelart"}
# the text pair of the series for dark skies, clock and date
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ne_farbank': pk.make_ramp(['#26284A', '#444668', '#686684', '#9486A0', '#C6A8B2', '#F2D8CC']),
    'ne_spiredusk': pk.make_ramp(['#1C2A58', '#3E4680', '#74629A', '#B87EA0', '#F0AE9C', '#FFE4C0']),
    'ne_yucca': pk.make_ramp(['#18243A', '#34485A', '#5E7264', '#96A078', '#CCCA9C', '#F4F0D2']),
    'ne_clayglow': pk.make_ramp(['#26284E', '#4A4876', '#7E6890', '#C08E92', '#F2BE96', '#FFEAC2']),
    'ne_strawdusk': pk.make_ramp(['#1C2644', '#384260', '#66647A', '#A68C76', '#DEBA76', '#FEE8AA']),
    'ne_rabbitfur': pk.make_ramp(['#1E1A30', '#443848', '#74605E', '#AA8C72', '#DCC2A0', '#FFF6E4']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
})
# drawn in quarter steps
FINE = ('ne_spiredusk',)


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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the plan. Both versions share the foreground, the rabbit and the yucca; the face has a smaller rock, all of it below the date
AXIS = 29                                                                     # the column of the cone's middle
ROCK = {True: (8, 50), False: (28, 54)}                                       # the row of the tip and of the cone's foot
PLAIN = {True: 45, False: 50}                                                 # the row of the horizon
SKY = {True: ((0, 10, 22, 34, 45), (.7, 1.5, 3.3, 5.6, 7.4)), False: ((0, 12, 25, 31, 41, 50), (.5, 1.1, 2.1, 3.4, 5.8, 7.4))}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def spread(table, p):
    """The value at pose p between the poses a table names."""
    k = sorted(table)
    return float(np.interp(p, k, [table[q] for q in k]))


# ---- the light. Everything in the picture has a place on one way up: the grass in front first, then the plain, the cone, the spire, the tip.
# The sun sinks behind a bar of cloud: shade climbs that way. Then it shines out below the bar: light climbs the same way after it.
SHADE = {0: -4, 2: 3, 4: 3.6, 5: 4.5, 6: 7, 8: 7.6, 9: 10, 10: 14, 22: 55, 31: 55}
LIGHT = {23: -14, 24: -6, 25: 2, 26: 11, 27: 20, 28: 30, 29: 41, 30: 53, 31: 66}
SOFT, WIDE = 5.0, 22.0                                                        # the width of the edge of the shade, and of the light that returns


def sun(way, p):
    """How much sun (0..1) falls at each place on the way up."""
    s = np.clip((way - spread(SHADE, p)) / SOFT, 0, 1)
    if p >= 23:
        s = np.maximum(s, np.clip((spread(LIGHT, p) - way) / WIDE, 0, 1))
    return s


# ---- the rock: its first and last column in every row from the tip down to the foot of the cone, drawn by hand
EDGE = {True: ((31, 32), (30, 32), (30, 33), (30, 33), (30, 32), (29, 32), (29, 33), (29, 33), (28, 33), (29, 33), (29, 33), (29, 34), (29, 33), (29, 33), (28, 33), (28, 33),
               (25, 34), (24, 35), (23, 36), (22, 36), (22, 37), (21, 38), (20, 38), (20, 39), (19, 40), (18, 41), (15, 41), (15, 42), (14, 42), (13, 43), (13, 44), (12, 47),
               (11, 47), (10, 48), (9, 48), (9, 49), (8, 50), (7, 51), (5, 52), (4, 53), (2, 55), (1, 56), (0, 58)),
        False: ((31, 32), (30, 32), (30, 32), (30, 31), (30, 32), (29, 32), (30, 32), (30, 33), (29, 32), (29, 32), (26, 33), (25, 34), (24, 36), (23, 36), (22, 36), (22, 37), (20, 38),
                (20, 38), (19, 39), (18, 41), (17, 41), (16, 42), (14, 43), (13, 45), (11, 46), (9, 48), (7, 50))}
CRACK = {True: ((13, 31), (14, 31), (15, 31), (16, 32), (17, 32), (18, 31), (19, 31), (20, 31), (21, 31), (22, 32)), False: ((32, 31), (33, 31), (35, 32), (36, 31))}   # the dark crack down the column: row, column
APRON = {0: -1, 4: 0, 9: 1, 11: 2, 17: 1, 18: 0, 21: 1, 25: 0, 26: 2, 29: 1, 31: 2, 32: 0, 37: 1, 39: 2, 43: 1, 44: 0, 49: -1}   # how many rows below the foot the clay runs out, from this column on
LUMPS = ((7, 2), (14, 4), (16, 3), (29, 4), (35, 3), (41, 3))                  # clods on the grass before it: column, rows below the foot
BANDS = ((19, 2.4, 1.3), (35, 2.0, 1.2), (53, 1.8, 1.1), (81, 1.6, .8))         # darker layers of clay: height, half thickness, depth


def rock(art):
    """The rock: its mask, its height in metres, its tone in the shade, and how much of the sun its surface takes."""
    top, foot = ROCK[art]
    h = (foot - YY) * 99.0 / (foot - top)
    left, right = np.moveaxis(np.array(EDGE[art], float)[np.clip(YY - top, 0, foot - top).astype(int)], -1, 0)
    on = (XX >= left) & (XX <= right) & (YY <= foot - (0 if art else 2) + np.array([at_pose(APRON, x) for x in range(N)])) & (YY >= top)
    u = np.clip((XX - (left + right) / 2) / ((right - left) / 2 + 1), -1, 1)
    turn = np.arcsin(u)                                                       # round the cone, from the left edge to the right one
    lean = turn * 5.2 + .5 * vn(h, turn, 14.0, 3)
    rib = vn(lean + .22, h / 60, 1.0, 11) - vn(lean - .22, h / 60, 1.0, 11)
    fine = vn(lean * 2.3 + .2, h / 25, 1.0, 21) - vn(lean * 2.3 - .2, h / 25, 1.0, 21)
    slope = np.clip(1.0 - h / 62, 0, 1)
    face = np.clip(.62 - .52 * u + 1.0 * rib + .5 * fine * slope + .10 * (h > 62), 0, 1)
    side = np.clip((XX - left) / (right - left), 0, 1)
    face = np.where(h > 62, 1.0 - .8 * side ** 1.4, face)                      # the column: a lit left side and a shaded right edge
    for y, x in CRACK[art]:
        face[y, x] = .12
    band = np.zeros((N, N))
    wave = h + 2.6 * (vn(turn * 3, h * 0, 1.0, 31) - .5) + 1.5 * u
    for at, half, deep in BANDS:
        band = np.maximum(band, deep * np.clip(1.6 - np.abs(wave - at) / half, 0, 1) * np.clip(1.9 * vn(turn * 2.4, h * 0 + at, 1.0, 37) - .1, 0, 1))
    grain = vn(XX / 1.7, YY / 1.3, 1.0, 71) - .5
    dim = 2.7 + 1.1 * (face - .5) - .55 * band + .5 * grain
    warm = 4.9 * face ** .75 - .75 * band + .8 * grain
    return on, h, dim, np.maximum(0, warm)


CLOUDS = ((-2, 0, ['..vv....', '.vvuuu..', 'vvuuuuuu', '.ttttttt']), (11, -1, ['..vu..', 'vvuuu.', '.ttttt']), (45, 0, ['..vu.', 'vuuuu', 'tttt.']),   # first column, rows below the line, drawing
          (54, -2, ['....vv...', '.vvvuuuu.', 'vuuuuuuuu', '.tttttt..']))
CLOUD_ROW = {True: 31, False: 41}


def sky(T, art):
    """Blue above, rose near the ground, and the line of small flat clouds, lit from the left."""
    T.put(YY >= 0, 'ne_spiredusk', whole(np.interp(YY, *SKY[art]), 4))
    for x0, dy, rows in CLOUDS:
        T.sprite(rows, x0, CLOUD_ROW[art] + dy, {'v': ('ne_spiredusk', 8.4), 'u': ('ne_spiredusk', 7.6), 't': ('ne_spiredusk', 6.4)})


def plain(T, art, p):
    """The wide valley: a pale line of river with bare cottonwoods far off, and straw-gold grass."""
    y0 = PLAIN[art]
    way = 3 + .8 * ground(XX, YY)
    s = sun(way, p)
    T.put(YY >= y0, 'ne_strawdusk', whole(2.7 + 3.1 * s + .7 * (vn(XX / 5, YY * 1.3, 1.0, 61) - .5), 2))
    T.put(YY == y0, 'ne_farbank', 3.6)
    trees = np.round(2.3 * vn(XX / 1.6, 0 * XX, 1.0, 64) - .5)
    T.put((YY >= y0 - trees) & (YY < y0), 'ne_farbank', 4.4)
    T.put((YY == y0 + 1) & ((XX < 13) | (XX > 47)), 'ne_spiredusk', 7.4)


CREST = ((0, 8, 20, 30, 40, 50, 63), (57, 56.4, 55.6, 55, 53.6, 53, 54))      # the edge of the near slope


TUFT = (['..v..v', 'v.vu.v', '.uvuu.', '.tuut.'], ['v...v', '.v.uv', '.uuu.', '..tt.'], ['...v..', '.v.v.v', '..uuu.', '..tu..'], ['.v..', 'v.uv', '.uu.'], ['v.v', '.u.'])   # dry grass: tips v, stems u, foot t
GRASS = ((1, 58, 3), (3, 63, 1), (9, 57, 4), (17, 58, 0), (24, 63, 2), (26, 57, 3), (33, 58, 1), (36, 63, 4), (14, 63, 3), (40, 56, 4), (60, 57, 1), (19, 56, 4), (5, 56, 4))   # first column, foot, drawing


def near(T, p):
    """The near slope, rising to the right to a hummock, with tufts of dry grass."""
    edge = np.round(np.interp(XX, *CREST))
    s = sun(ground(XX, YY), p)
    tone = 2.5 + 4.2 * s - .10 * (YY - edge)
    hill = np.clip(1 - np.abs(((XX - 46) / 17) ** 2 + ((YY - 66) / 8) ** 2 - .85) / .16, 0, 1) * (YY < 63)
    T.put(YY >= edge, 'ne_strawdusk', whole(tone + .5 * hill + .8 * (vn(XX / 4.4, YY / 1.5, 1.0, 73) - .5), 2))
    for x, y, k in GRASS:
        u = float(tone[y, min(x + 2, N - 1)])
        lit = float(s[y, min(x + 2, N - 1)])
        T.sprite(TUFT[k], x, y, {'v': ('ne_strawdusk', u + .8 + .5 * lit), 'u': ('ne_strawdusk', u - .1), 't': ('ne_strawdusk', u - 1.0)})


def ground(x, y):
    """The place of the near ground on the light's way."""
    return x * .27 + (62 - y) * .25


# ---- the yucca: stiff thin blades from one point, and last year's stalk
HEART = (53, 61)
BLADES = ((-10, 11, 1), (36, 11, 1), (-52, 10, 1), (60, 9, 1), (-66, 6, 0), (-40, 13, 0), (-28, 13, 0), (-3, 12, 0), (14, 13, 0), (28, 14, 0), (47, 12, 0), (72, 9, 0))   # degrees from upright, length, 1: behind and darker
FRONT = ((-52, 10, 0), (-66, 6, 0), (-40, 13, 0))                             # those that hang over the cottontail when it lies down


def yucca(T, p, blades=BLADES):
    """A small soapweed on its hummock."""
    x0, y0 = HEART
    s = float(sun(np.array(ground(x0, y0 - 4)), p))
    for i in range(18 if blades is BLADES else 0):                                                       # the dry stalk leans, with a few empty pods
        T.dot(x0 + 1 + i * .30, y0 - i, 'ne_rabbitfur', 3.4 + 2.2 * s - .04 * i)
    for i, side in ((12, 1), (15, -1), (17, 1)) if blades is BLADES else ():
        T.dot(x0 + 1 + i * .30 + side, y0 - i, 'ne_rabbitfur', 4.0 + 2.6 * s)
    for a, n, far in blades:
        r = np.radians(a)
        for i in range(n):
            x, y = x0 + i * np.sin(r), y0 - i * np.cos(r) * (1 - .02 * i * (abs(a) > 60))
            T.dot(x, y, 'ne_yucca', (1.2 if far else 2.4) + (1.3 if far else 2.9) * s * (1.1 if a < 20 else .75) + (.4 if far else 1.8) * i / n)


# ---- the cottontail, drawn facing right. Fur: g and h, dark back k, belly l; tail w; eye z with the pale ring y; ears o with the dark edge n; feet p
FUR = {'k': 3.0, 'g': 4.2, 'h': 4.8, 'l': 6.4, 'y': 6.6, 'o': 5.6, 'n': 1.4, 'z': .2, 'p': 5.6, 'q': 3.4, 'w': 9.6, 'x': 5.0}
BUNNY = {
    'sit': ['......n.no',
            '......nono',
            '.....nono.',
            '.....ghhh.',
            '..kkkhhzyh',
            '.kkgghhhhl',
            'kggggghll.',
            'kgggqghl..',
            'wwggqqgh..',
            'xwqppp.pp.'],
    'nibble': ['....n.n....',
               '....no.n...',
               '..kk.nono..',
               '.kkggghhhh.',
               'kggggghhzyh',
               'kgggqghhhhl',
               'wwggqqglhl.',
               'xwqppp.pp..'],
    'chew': ['....n..n...',
             '....no.no..',
             '..kk.nonn..',
             '.kkggghhhh.',
             'kgggghhhzyh',
             'kgggqghhhhl',
             'wwggqqgll..',
             'xwqppp.pp..'],
    'up': ['..n.no.',
           '..nono.',
           '..nono.',
           '..ghhh.',
           '.ghhzyh',
           '.ghhhhl',
           '.kghll.',
           'kgghlp.',
           'kggglpp',
           'kgqggl.',
           'wwqqgl.',
           'xwqppp.'],
    'listen': ['....no.',
               '.nnono.',
               '..nono.',
               '..ghhh.',
               '.ghhzyh',
               '.ghhhhl',
               '.kghll.',
               'kgghlp.',
               'kggglpp',
               'kgqggl.',
               'wwqqgl.',
               'xwqppp.'],
    'droop': ['.....hhhh.',
              '..nnnhhzyh',
              '.knooghhhl',
              'kggggghll.',
              'kgggqghl..',
              'wwggqqgh..',
              'xwqppp.pp.'],
    'leap': ['...nn.......',
             '....nonhhh..',
             '..kkknohhzyh',
             'wkgggggghhhl',
             'wwgggggggl..',
             '.gqqgll..pp.',
             'qqp.......pp',
             'pp..........'],
    'land': ['.....nn....',
             '.wkkk.non..',
             'wwggggnohh.',
             '.ggggghhzyh',
             '.qqgghhhhhl',
             '..qpp.gll..',
             '......ppp..'],
    'tuck': ['....nnnhhh..',
             '.kkknoohhhh.',
             'kggggghhqqhh',
             'kggggghhhhhl',
             'wwggqqghhhl.',
             'xwqpppll.pp.']}
TALE = {0: ('nibble', 8, 62, -1), 1: ('chew', 8, 62, -1), 2: ('sit', 8, 62, -1), 3: ('leap', 14, 58, 1), 4: ('land', 21, 61, 1), 5: ('chew', 22, 61, 1), 6: ('sit', 22, 61, 1), 7: ('leap', 27, 57, 1), 8: ('land', 32, 60, 1),
        9: ('sit', 32, 60, 1), 10: ('up', 34, 60, -1), 13: ('listen', 34, 60, -1), 14: ('up', 34, 60, -1), 18: ('listen', 34, 60, -1), 19: ('up', 34, 60, -1), 22: ('droop', 33, 60, -1), 23: ('sit', 34, 60, 1), 24: ('tuck', 39, 61, -1), 27: ('sit', 34, 60, -1), 28: ('leap', 25, 57, -1), 29: ('land', 20, 61, -1), 30: ('leap', 12, 58, -1), 31: ('land', 8, 62, -1)}


def rabbit(T, p):
    """The cottontail at pose p, lit by the sun that reaches the place where it sits."""
    look, x, foot, way = at_pose(TALE, p)
    rows = BUNNY[look]
    wide = max(len(r) for r in rows)
    rows = [r.ljust(wide, '.') for r in rows]
    s = float(sun(np.array(ground(x + wide / 2, foot - 4)), p))
    fur = {c: ('ne_paint_cream', 5.2 + 3.4 * s) if c == 'w' else ('ne_rabbitfur', v if c in 'zn' else .62 * v + .6 + s * (.16 * v + .1)) for c, v in FUR.items()}
    T.sprite(rows, x, foot, fur, flip=way < 0)


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    plain(T, art, p)
    on, h, dim, warm = rock(art)
    s = sun(15 + h * .37 - (XX - AXIS) * .10 + 1.6 * (vn(XX / 2.5, YY / 2.5, 1.0, 81) - .5), p)
    T.put(on, 'ne_clayglow', whole(dim + warm * s, 2))
    near(T, p)
    for x, d in LUMPS:
        for dx, tone in ((0, 5.6), (1, 3.4)):
            T.dot(x + dx, (50 if art else 53) + d, 'ne_clayglow', 2.9 + tone * .7 * float(sun(np.array(3 + .8 * ground(x, 50 + d)), p)))
    yucca(T, p)
    rabbit(T, p)
    if at_pose(TALE, p)[0] == 'tuck':
        yucca(T, p, FRONT)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'chimney rock')


if __name__ == '__main__':
    skies = {'dusk sky': [(y, pk.shade('ne_spiredusk', float(np.interp(y, *SKY[False])))) for y in (0, 27)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
