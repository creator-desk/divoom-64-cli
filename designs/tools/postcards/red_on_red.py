"""red-on-red: one of the Sweden series, for 20 June 2028. A wooden cottage in Småland is getting its coat of deep red and so is the painter, from cap to boots; a friend comes round the corner with coffee, looks left, looks right, sees a red wall, and an arm reaches out of it and takes a cup. For a 64x64 LED panel.

The picture. A bright, mild forenoon in June. The end wall of a cottage in upright boards with cover strips, freshly painted a matt earth red and standing in the shade of a birch; at the left a strip of old silver-grey boards that is still to do; a white corner board, one white window with a pink geranium, a low foot of grey stone. Beside the house blue sky, a wooded hill and the birch, below it grass with buttercups. A tin of the same red stands on the grass. In front of the wall, close to it, stands the painter with back to us: hood, long loose smock, wide trousers and boots, every pixel in the tone of the board behind it, with only outline and folds a tone darker and a thin light edge; no face, no hair, no skin but the hand at the brush. The friend has light olive skin, a short black bob with a grey streak, a yellow cardigan and blue trousers. She holds a wooden tray out before her with both hands: a blue enamel mug, a plate of buns, a white mug with a blue rim.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses), told from the brush. It goes up and down one board, in a wet stroke, as if by itself. A tray comes in from the right and the friend behind it. The brush stops where it is and leans at the wall, no hand to be seen. She looks along the wall, looks toward the birch, looks up at the roof, and shrugs with both shoulders. Then a red arm comes out of the wall and takes hold of the blue mug, and she jumps with her mouth open. Then the head turns and the hood is pushed back: short blond hair, a fair face with a rosy cheek and a smile, a red smock with pale cuffs, a step clearer than the wall; the painter has come one step out of it, the brush held up at the shoulder, and she laughs. The painter drinks twice and the friend once. The film opens on the friend looking straight at the painter and seeing nobody.

How the loop closes. Nothing is conjured: the painter puts the mug back on the tray, steps back, pulls up the hood, turns to the wall, and is wall again. She turns away with the tray ahead of her, looks back once at an empty wall, grins, and goes out past the birch the way she came; and the brush goes on, up and down the same board in the middle of what is painted. The grey strip never gets narrower.

The face. The clock stands on the shaded wall, which is one even red up there with strips a quarter of a step lighter; nothing moves above row 28 between columns 10 and 54. The sky beside the house would be as deep, but it is thirteen columns wide. In the art version the whole gable is lit, with its white bargeboard and the edge of a tiled roof.

Facts, each from a page or leaflet that was read. Swedish National Heritage Board, leaflet on traditional paints: this paint is water, rye or wheat flour, iron vitriol and an iron oxide pigment, some of it a by-product of the Falun copper mine, and is quite matt; it was used on grand houses in the 17th and 18th centuries and became the paint of the countryside in the 19th; the red cottage with white corners was a kind of national symbol early in the 20th; it holds well on rough, unplaned wood, goes on thinly with a brush, and strong sun is to be avoided, which is why this wall is in the shade. Visit Småland: red cottages with white trim, the red spreading to farms from the middle of the 19th century. Municipality of Tanum, advice on renovation: panels of upright boards with cover strips have been the most usual on dwellings since the early 19th century, and old windows are taller than wide. Jamtli museum, maintenance plan: panel boards 15 to 20 cm wide, windows from 90 by 90 to 97 by 134 cm. Visit Sweden: the coffee break is daily at many workplaces, often twice, in the middle of the morning and in the afternoon, with cinnamon buns the favourite, and is about the company as much as the coffee.

Not found in a source of that kind: the month in which people paint. The leaflet names the weather, not the season; June is ours. Nor a width for corner boards.

Sizes. About 13 px to the metre for the people: 23 px for the painter, 21 for the friend. The window is 11 by 14 px, 0.85 by 1.1 m with its frame, a small one. A board with its strip is 4 px or 0.3 m, nearly twice life, so that boards can be seen at all. The tray is 10 px, about one and a half times life, and the mugs are 3 px, because a mug in scale would be one pixel. The brush is 3 px wide, a broad one drawn large.

Where it departs from life. Nobody is overlooked at two metres. The wall in the clock version goes on above the frame. Nobody here is a real person, the cottage is none in particular, and there is no lettering on the tin.

Set here for the series: the new `sv_*` ramps and the light text pair on a red wall; the arm of a fixed number of pixels, `path`, carried on from Kansas, stops the build when a hand is out of reach.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'red-on-red'
FRAMES, SPEED = 48, 200
META = {"title": "Coffee's Ready", "category": "cartoon",
        "description": "June in Småland, and a wooden cottage is getting its coat of deep red. So is the painter, from cap to boots. A friend comes round the corner with a tray, two coffees and a plate of buns. She looks left: a red wall. She looks right: birches. Then the wall reaches out and takes a cup. "
                       "#sweden #cottage #coffee #june #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'sv_earthred': pk.make_ramp(['#2C0E12', '#5A1A1A', '#8C2E26', '#B44E38', '#DE926C', '#F8E0C4']),
    'sv_greyboard': pk.make_ramp(['#2E3036', '#585C62', '#868A8C', '#AEB0AC', '#D4D4CC', '#F6F6F0']),
    'sv_birchbark': pk.make_ramp(['#2A262C', '#6A646A', '#A8A4A6', '#D6D4D2', '#F0EEEA', '#FFFEFA']),
    # ---- carried over through Kansas's opener from earlier series, colours unchanged
    'sv_junecrown': pk.make_ramp(['#08302C', '#155036', '#2F7E34', '#6CB038', '#B4DA5C', '#F2FAB8']),
    'sv_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    'sv_fluffnoon': pk.make_ramp(['#12343C', '#2C5C54', '#5C8A70', '#9AB89A', '#D6E0CC', '#FFFFFA']),
    'sv_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'sv_rowbrick': pk.make_ramp(['#44201E', '#7C3A2C', '#B05C40', '#D4865E', '#EEB690', '#FFE8D0']),
    'sv_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'sv_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'sv_vatred': pk.make_ramp(['#3C0C1C', '#7A1A22', '#B83428', '#E2624A', '#F8A48A', '#FFE4D6']),
    'sv_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'sv_bun': pk.make_ramp(['#6A3420', '#AA6428', '#DC9C48', '#F4CC88', '#FCE8C2', '#FFFAEC']),
    'sv_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'sv_bigsky': pk.make_ramp(['#1A3E86', '#3266B4', '#5890D0', '#8EBAE2', '#C6DCEA', '#F4F4EC']),
    'sv_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'sv_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'sv_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'sv_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sv_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'sv_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sv_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'sv_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sv_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'sv_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sv_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'sv_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'sv_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('sv_earthred', 'sv_junecrown', 'sv_fluffnoon', 'sv_limewall', 'sv_icemorning', 'sv_slate',)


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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


OPEN = 8
RED, GREY, GRASS, SKY = 'sv_earthred', 'sv_greyboard', 'sv_shortgrass', 'sv_bigsky'
CORNER, FOOT, EAVE = 48, 58, 15

#      the story, pose by pose
STROKE = {0: 53, 1: 51, 2: 49, 3: 51, 4: 53, 5: 51, 23: 53, 24: 51, 25: 49, 26: 51, 27: 53, 28: 51, 29: 49, 30: 51, 31: 49}
#      paint: the hand at the brush; still: no hand to be seen; then the arm, and only then the face
HERS = {0: 'paint', 5: 'still', 14: 'reach', 16: 'face', 17: 'hold', 18: 'drink', 19: 'hold', 20: 'drink', 21: 'face', 22: 'still', 23: 'paint'}
#      the friend's body, the column of its left side and the row of her feet
WALK = {0: None, 4: ('L', 61, 61), 5: ('L', 56, 61), 14: ('L', 56, 60), 15: ('L', 56, 61), 23: ('R', 51, 61), 26: ('R', 56, 61), 27: ('R', 61, 61), 28: None}
LOOK = {0: 'left', 9: 'right', 11: 'up', 13: 'left', 23: 'away', 24: 'left', 26: 'away'}
MOOD = {0: '', 13: 'shrug', 14: 'start', 16: 'laugh', 18: '', 19: 'sip', 21: 'laugh', 23: '', 24: 'laugh', 26: ''}


def ground(T, art):
    T.put(YY < 46, SKY, whole(np.interp(YY, (0, 20, 45), (1.6, 3.2, 6.6)), 4))
    hill = 41 + 1.6 * np.sin(XX * .35)
    T.put((YY >= hill) & (YY < 47), 'sv_fluffnoon', 4.4)
    g = 5.6 + .8 * (vn(XX, YY * 1.8, 3.2, 12) - .5) - 1.4 * np.interp(YY, (46, 63), (-.6, 1))
    T.put(YY >= 46, GRASS, whole(g, 1))


def house(T, art):
    on = (XX < CORNER + 2) & (YY < FOOT)
    todo = np.where(XX < 4, -1, 23 + np.array([0, 2, 1, 3])[XX.astype(int) % 4])
    if art:
        on &= YY > EAVE - (CORNER + 2 - XX) * .8
    s = np.interp(YY, (0, 26, 34, 55), (4.3, 4.4, 4.2, 4.0) if art else (2.8, 3.1, 3.6, 4.0))
    k = XX % 4
    d = np.interp(YY, (0, 27, 32), (.25, .25, .5))
    s = s + np.where(k == 3, d, 0) - np.where((k == 0) & (YY > 28), .5, 0)
    # birch shade: soft leaf spots of light, on the face only under the text
    spot = vn(XX + .5 * YY, YY * 1.2, 4.2, 23) + .4 * vn(XX, YY, 1.8, 7)
    s = s + .5 * ((spot > .92) & (YY > (0 if art else 30))) * (1 if not art else np.interp(YY, (0, 30), (.7, 1)))
    T.put(on, RED, whole(s, 4))
    grey = on & (XX < 8) & (YY > todo)
    T.put(grey, GREY, whole(4.6 + .7 * (k == 3) - .9 * (k == 0) + .8 * (vn(XX * 2, YY * .4, 1.4, 5) - .5), 2))
    T.put(on & (XX >= CORNER), 'sv_limewall', np.where(XX == CORNER, 8.4, 7.0) - 2.2 * (YY > 41))
    if art:
        e = EAVE + 2 - (CORNER + 2 - XX) * .8
        roof = (XX < CORNER + 5)
        T.put(roof & (YY > e - 1) & (YY <= e + 1), 'sv_limewall', 8.2)
        T.put(roof & (YY > e + 1) & (YY <= e + 2) & (XX < CORNER), RED, 1.6)
        T.put(roof & (YY > e - 3) & (YY <= e - 1), 'sv_rowbrick', 3)
    T.put((XX < CORNER + 2) & (YY >= FOOT) & (YY < 60), 'sv_greystone', whole(4.4 + 1.6 * (vn(XX * .8, YY * 1.3, 2.2, 9) - .5) - .8 * (YY == FOOT), 1))
    # the window
    x0, y0 = 8, 29
    T.put((XX >= x0) & (XX <= x0 + 10) & (YY >= y0) & (YY <= y0 + 13), 'sv_limewall', 8.6)
    T.put((XX >= x0 + 1) & (XX <= x0 + 9) & (YY >= y0 + 1) & (YY <= y0 + 11), 'sv_slate', 2.4)
    T.put((XX >= x0 + 1) & (XX <= x0 + 9) & (YY >= y0 + 1) & (YY <= y0 + 11) & (XX + YY > x0 + y0 + 11), 'sv_slate', 3.2)
    T.put((XX == x0 + 3) & (YY > y0) & (YY < y0 + 12), 'sv_limewall', 8)
    T.put((XX >= x0 + 7) & (XX <= x0 + 9) & (YY > y0) & (YY < y0 + 7 + (XX - x0 - 7)), 'sv_limewall', 7)
    T.put((XX == x0 + 8) & (YY > y0) & (YY < y0 + 8), 'sv_limewall', 6.2)
    T.sprite(['.p...', 'pp.p.', '.gpg.', 'ggggg', '.ttt.', '.ttt.'], x0 + 4, y0 + 11, {'p': ('sv_wallpink', 6.4), 'g': ('sv_junecrown', 4), 't': ('sv_tangerine', 3)})
    T.put((XX >= x0 - 1) & (XX <= x0 + 11) & (YY == y0 + 13), 'sv_limewall', 9)
    T.put((XX >= x0) & (XX <= x0 + 11) & (YY == y0 + 14), RED, 2.2)


def birch(T, art):
    x = 61.6 + .8 * np.sin(YY * .1)
    on = (np.abs(XX - x) <= np.interp(YY, (0, 57), (1.0, 1.6))) & (YY < 58)
    T.put(on, 'sv_birchbark', np.where(XX < x, 8.4, 6.4))
    for y, a in ((9, 0), (21, 1), (30, 0), (36, 1), (43, 0), (53, 1)):
        T.put(on & (YY == y) & ((XX > x) == bool(a)), 'sv_birchbark', 1)
    T.put((np.abs(XX - 62) < 3.2) & (YY > 56) & (YY < 59) & ((XX + YY) % 3 > 0), GRASS, 2.6)
    for cx, cy, rx, ry in ((61, 4, 8, 7), (57, 13, 5, 6), (63, 20, 5, 8), (55, 5, 5, 4)):
        r = np.hypot((XX - cx) / rx, (YY - cy) / ry) + .8 * (vn(XX, YY, 1.6, cx) - .5)
        T.put((r < 1) & (XX > 50), 'sv_junecrown', whole(5.6 - 2 * (YY - cy) / ry + 2 * (vn(XX, YY, 1.5, cy) - .5), 1))


def meadow(T):
    for x, y in ((3, 61), (8, 62), (21, 62), (34, 62), (41, 61), (56, 62), (61, 60), (62, 49)):
        T.dot(x, y, 'sv_cloth_yellow', 7)


# ---- people
SKIN = 'sv_skinlight'


def path(a, c, n):
    """The n pixels of an arm from shoulder a to hand c, each sharing an edge with the next; what is too long hangs at the elbow."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    spare = n - 1 - abs(dx) - abs(dy)
    if spare < 0 or spare % 2:
        raise ValueError(f'an arm of {n} pixels does not end at {c} from {a}')
    s = 1 if dx > 0 else -1
    low, up = spare // 2 + max(dy, 0), spare // 2 + max(-dy, 0)
    out = [a]
    for i, j in [(0, 1)] * low + [(s, 0)] * (abs(dx) - (up > 0)) + [(0, -1)] * up + [(s, 0)] * (up > 0):
        out.append((out[-1][0] + i, out[-1][1] + j))
    return out


# from behind: a hood drawn in at the nape, a loose smock, wide trousers
HOOD = ['...oooi..', '..obbbbi.', '..obbbbi.', '..obbbbi.', '..obbbbi.', '..offffi.', '...offi..', '..obffbi.']
SMOCK = ['...bbbbi..', '..bbbbbbi.', '..obbbbbi.', '..obbfbbi.', '.obbbfbbi.', '.obfbfbbbi', '.obfbbfbbi', '.obfbbfbbi', '.obfbbfbbi',
         '..off.ffi.', '..obb.bbi.', '..obb.bbi.', '..obb.bbi.', '..obb.bbi.', '.kkk..kkk.']
# the same smock when the head has turned: the lit red, two folds, no dark outline
SMOCK_LIT = ['...bbbbi..', '..bbbbbbi.', '..bbbbbbi.', '..bbbfbbi.', '.bbbbfbbi.', '.bbfbfbbbi', '.bbfbbbbbi', '.bbfbbbbbi', '.bbfbbbbbi',
             '..ddd.ddi.', '..dbb.bbi.', '..dbb.bbi.', '..dbb.bbi.', '..dbb.bbi.', '.kkk..kkk.']
# profile facing left, hood pushed back: short blond hair to the nape, two rows of bare neck, the hood a fold behind it
HEAD = ['..yyyy..', '.yyyyyyy', '.yyyyyyy', '..sesyyy', '.nssrsyy', '..smsyyY', '..sss.Y.', '...ss.ii', '...ssiCi']
COAT = 'sv_vatred'      # the wall's hue, clearer: only for the painter seen
BRUSH = {'r': (RED, 1.6), 'b': ('sv_honeywood', 7.4), 'f': ('sv_steel', 6.4), 'w': ('sv_honeywood', 5)}


def veil(T, rows, x0, foot):
    """A figure in the wall's own red: every pixel keeps the tone of the board behind it, only edges and folds differ from it."""
    for j, row in enumerate(rows):
        y = foot - len(rows) + 1 + j
        for i, ch in enumerate(row):
            if ch != '.':
                by = {'b': 0, 'o': -1, 'f': -.6, 'i': .6, 'k': -1.7}[ch]
                T.dot(x0 + i, y, RED, (T.step[y, x0 + i] if y < FOOT else 3.8) + by)


def painter(T, q):
    p = at_pose(HERS, q)
    out = 13 < q < 22
    seen = 15 < q < 22
    x, foot = 32 + 2 * out, 61 if seen else 59      # one step out of the wall when the head turns
    top, s = foot - 14, foot - 13
    w = {'b': (COAT, 3.6), 'd': (COAT, 2.9), 'f': (COAT, 1.6), 'i': (COAT, 4.6), 'C': (COAT, 1.2), 'l': (COAT, 5), 'k': (RED, 1),
         's': (SKIN, 5.8), 'n': (SKIN, 5.5), 'm': (SKIN, 3.4), 'r': ('sv_coral', 6.6), 'e': ('sv_hair', .4), 'y': ('sv_straw', 5.8), 'Y': ('sv_straw', 4.6)}
    arm = w if seen else {'l': (RED, 6), 'f': (RED, 2.7), 's': w['s']}
    for y in range(44, 54):      # the wet stroke the brush goes up and down in
        for i, v in enumerate((4.6, 5.4, 4.9)):
            if (y + i) % 9:
                T.dot(23 + i, y, RED, v)
    if seen:
        T.sprite(SMOCK_LIT, x - 2, foot, w)
        T.sprite(HEAD, x, top, w, flip=True)
        a = path((x, s), (x - 4, s - 1), 8)      # the brush held up, the elbow bent
        T.sprite(['rrr', 'bbb', 'fff', '.w.'], a[-1][0] - 1, a[-1][1] - 1, BRUSH)
        sleeve(T, a, w, 2, 'd', True)
    else:
        veil(T, SMOCK, x - 2, foot)
        veil(T, HOOD, x - 2, top - 1)
        a = path((x, s), (28, s + at_pose(STROKE, q) - 50), 8)
        T.sprite(['rbf.', 'rbfw', 'rbf.'], a[-1][0] - 4, a[-1][1] + 1, BRUSH)
        for i, (c, y) in enumerate(a):
            if p == 'paint' and i > 5:
                T.dot(c, y, *w['s'])
            elif i < 6:
                T.dot(c, y, RED, T.step[y, c] + .4)
    if p != 'paint' and p != 'still':
        c = {'hold': (x + 9, 47), 'drink': (x + 9, 45)}.get(p, (x + 10, 48))
        sleeve(T, path((x + 5, s), c, 8), arm, 3 - seen, 'd' if seen else 'f', seen)
        at = c[0] - 3 if p == 'drink' else c[0] + 1
        if p in ('hold', 'drink'):
            mug(T, at, c[1] - 1, True)
        T.dot(at + 2 if p == 'drink' else at, c[1], *w['s'])


def sleeve(T, a, w, bare, under, cuff=False):
    """An arm two rows thick: a lit edge on top, `under` below, its last pixels wrist and hand. Out of the wall the sleeve ends in a pale cuff."""
    n = len(a) - bare
    for x, y in a[:n]:
        T.dot(x, y + 1, *w[under])
    for i, (x, y) in enumerate(a):
        T.dot(x, y, *w['l' if i < n else 's'])
    if cuff:
        x, y = a[n - 1]
        T.dot(x, y, 'sv_cloth_white', 7)
        T.dot(x, y + 1, 'sv_cloth_white', 6)


def tin(T):
    T.sprite(['.rrr.', 'wRRRw', 'gwwwd', 'glgdd', 'glgdd'], 12, 61, {'r': (RED, 3), 'R': (RED, 4.4), 'w': (GREY, 7.4), 'g': (GREY, 5.4), 'l': (GREY, 6.6), 'd': (GREY, 3.4)})


def mug(T, x, y, his):
    """Three columns, three rows, from row y down: the painter's is blue enamel with a pale rim, hers white with a blue one."""
    c, r = (('sv_boatblue', 4.4), ('sv_icemorning', 6.4)) if his else (('sv_cloth_white', 8.4), ('sv_boatblue', 4.4))
    T.sprite(['rrr', 'ccd', 'ccd'], x, y + 2, {'r': r, 'c': c, 'd': (c[0], c[1] - 1.4)})


def tray(T, x, y, mugs, flip):
    """Ten columns, level: a blue mug at the far end, a plate of buns, a white mug near her."""
    for i in range(10):
        T.dot(x + i, y, 'sv_honeywood', 7)
        if 0 < i < 9:
            T.dot(x + i, y + 1, 'sv_honeywood', 3.6)
    for his in (True, False):
        if mugs[not his]:
            mug(T, x + (0 if his != flip else 7), y - 3, his)
    T.sprite(['.ab.', 'abAb', 'pppp'], x + 3, y - 1, {'a': ('sv_bun', 6), 'A': ('sv_bun', 5), 'b': ('sv_bun', 3), 'p': ('sv_cloth_teal', 5)}, flip=flip)


HERHEAD = {'': ['..hhHh.', '.hhhhHh', '.hsshHh', '.seshhh', 'nssshhh', '.smsshh', '..sss..'],
           'laugh': ['..hhHh.', '.hhhhHh', '.hsshHh', '.seshhh', 'nssshhh', '.wmsshh', '..sss..'],
           'start': ['..hhHh.', '.hhhhHh', '.hsshHh', '.seshhh', 'nssshhh', '.sMsshh', '..sss..'],
           'shrug': ['..hhHh.', '.hhhhHh', '.hmshHh', '.seshhh', 'nssshhh', '.smsshh', '..sss..'],
           'up': ['..hhHh..', '..hhhHh.', '.nsshHhh', '.sesshhh', '.mssshhh', '..ssshhh', '..sss...'],
           'away': ['..hhHh.', '.hhhhHh', '.hhhhHh', '.shhhhh', 'nshhhhh', '.shhhhh', '..shh..']}
LEGS = ['TTttt', '.Tttt', '.TTtt', '.TTtt', '.TTtt', '.TTtt', '.TTtt', 'KKkk.']
STRIDE = ['TTttt', '.Tttt', '.TTtt', 'TT.tt', 'TT.tt', 'TT..tt', 'TT..tt', 'KK.kk.']


def friend(T, q):
    body, x, foot = at_pose(WALK, q)
    look, mood = at_pose(LOOK, q), at_pose(MOOD, q)
    w = {'h': ('sv_hair', 1.4), 'H': (GREY, 6.4), 's': ('sv_skinolive', 5.8), 'n': ('sv_skinolive', 5.4), 'm': ('sv_skinolive', 3.4), 'w': ('sv_cloth_white', 8.4), 'M': ('sv_skinolive', .6), 'e': ('sv_hair', .4), 'y': ('sv_cloth_yellow', 6.4), 'Y': ('sv_cloth_yellow', 5), 'u': ('sv_cloth_yellow', 4),
         't': ('sv_denim', 3.4), 'T': ('sv_denim', 2.4), 'k': ('sv_hair', 2), 'K': ('sv_hair', 3)}
    s = -1 if body == 'L' else 1
    sip, up = mood == 'sip', int(mood == 'laugh' and q == 17)
    X = lambda i: x + i if s < 0 else x + 4 - i          # column i counted from her front
    T.sprite(STRIDE if q in (4, 26) else LEGS, x, foot, w, flip=s > 0)
    T.sprite(['.yyyy', 'yyyyy', 'yyyyy', 'yyyyY', 'yyyyY', 'YYYYu'], x, foot - 8 + up, w, flip=s > 0)
    T.sprite(HERHEAD[mood if mood in HERHEAD and mood else look if look in HERHEAD else ''], x - 1, foot - 14 + up, w, flip=look in ('right', 'away'))
    if mood == 'shrug':      # both shoulders up beside the neck
        for i in (0, 1, 4):
            T.dot(X(i), foot - 14, *w['y'])
    sh, ty = foot - 13 + up, foot - 11
    far = path((X(0), sh + 1), (X(-4), ty + 2), 8) if not up else [(X(0), y) for y in range(sh + 1, ty + 3)] + [(X(-i), ty + 2) for i in range(1, 5)]
    near = path((X(1), sh), (X(-1), sh - 1), 8) if sip else [(X(2), y) for y in range(sh, ty + 2)] + [(X(i), ty + 1) for i in (1, 0, -1)]
    for i, c in enumerate(far):
        T.dot(*c, *w['s' if i > len(far) - 3 else 'u'])
    tx = X(-11 if s < 0 else -2) if not sip else x - 10
    tray(T, tx, ty, (not 16 < q < 21, not sip), s > 0)
    if sip:
        mug(T, x - 4, sh - 3, False)
    for i, c in enumerate(near):
        T.dot(*c, *w['s' if i > len(near) - 2 else 'Y'])
    # the thumb: over the tray's short side, or on the mug
    T.dot(*((x - 2, sh - 1) if sip else (X(-1), ty)), *w['s'])


def scene(p, art):
    q = (p + OPEN) % BEATS
    T = Tones()
    ground(T, art)
    birch(T, art)
    meadow(T)
    house(T, art)
    tin(T)
    painter(T, q)
    if at_pose(WALK, q):
        friend(T, q)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'coffee is ready')


if __name__ == '__main__':
    skies = {'the shaded wall': [(y, pk.shade(RED, s)) for y, s in ((0, 2.7), (26, 3.25))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
