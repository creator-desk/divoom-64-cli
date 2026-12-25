"""dogwood-skipping-stones: a girl whose stone skips seven times over a green Ozark river, and her grandfather, whose stone does not; the opener of the Missouri series, for 17 April 2028, on a 64x64 LED panel.

The picture. A clear spring morning on a pale gravel bar of the Current River, under a dogwood in full bloom that leans in from the left in flat tiers of white, their undersides in blue-green shade. The river is deep green with a pale, pebbly edge; on the far bank stand young leaves and one last small redbud. A girl of nine with two black puffs of hair and a yellow shirt and her grandfather with short white hair and a green checked shirt stand on the gravel. A turtle basks on a log at the right.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The girl has just thrown. Seven flat rings lie on the water in a bent row, each smaller and closer to the next, right past the turtle, which has turned its head after the stone. The rings fade, the first one first. The grandfather weighs a flat stone of his own in his palm; she steps well aside. He takes a great swing, and the stone goes straight in at his feet: one tall splash, wet spots on his shins and one knee, one fat ring. The turtle pulls in its head and slides off the log. The girl looks about on the bar, picks up the best flat stone there is, carries it over and lays it on his palm. The turtle climbs up again. She bends for one for herself, winds up and throws side-arm; the rings open one after another, the last two in quick succession, and the turtle's head goes round with the stone.

How the loop closes. The seventh ring opens at the last pose, and the first pose shows all seven. The stone in the grandfather's palm at the start is the one she gave him at the end of the round before. So even the flattest stone on the bar goes plop, and that is why she has to look for another.

The face. The light text pair stands on a wooded slope in shade across the river, one calm deep green from the top down to row 25. The dogwood shows above it only as a fringe, at the left edge as twigs, and as one full tier below the date. The art version opens up: blue sky, a sunlit ridge and two tiers of blossom before the dark wood; people, river and turtle are the same, four rows higher.

Facts, each from a page that was read. Missouri Department of Conservation: flowering dogwood blooms from the middle of April to the middle of May, before its leaves are out, is commonest in the Ozarks and grows to about 12 m; the white bracts are 3 to 6 cm long. USDA Forest Service, Silvics of North America: flower heads 5 to 10 cm across, trees of 9 to 12 m. National Park Service, Ozark National Scenic Riverways: springs feed the Current with clear cold water, and people camp on its gravel bars. The Forest Service calls the river swift, clear and cool. Missouri Department of Conservation: the northern map turtle, the one most often seen from a boat on Ozark streams, basks on logs up to eight hours a day from late March; females have shells of 17 to 29 cm, brown to olive with a net of fine yellow lines, and a dark head with narrow yellow lines. American Journal of Physics: the hops of a skipping stone shorten slowly at first and fast at the end, and the last small ones are called pitty-pat; a stone at 8 m/s makes a first hop of about 2 m. Nature (2004): a stone skips best when it meets the water at about 20 degrees.

Sizes, at 12 px to the metre for the people. The girl is 16 px without her puffs, 1.33 m; the grandfather 20 px, 1.67 m. The turtle's shell is 11 px long, about three times life for the largest female, or nobody could see its head turn. The flat stones are 3 by 2 px, some 25 cm, about three times too large, or they could not be followed; at one row they were the blade of a knife. Blossoms are tufts of two to five pixels, two or three times too large; none is drawn as a flower with four bracts, because that is a cross at this size.

Where it departs from them. No page read calls the river itself green; Missouri's springs are described as blue, and the deep green here is the wooded slope in clear water. The first hops of seven would reach some 8 m out; here the row is drawn as far as the picture allows. Young leaves are a little further on than in some years at this date.

Set here for the series: the ramps `mo_*` listed below as new, both text pairs, the light pair on a slope in shade; `tier`, `twig` and `tree` for blossom in flat tiers, `ring` for rings on water, `turtle`, and `person` with `joint` and `arm` for people of 16 to 20 px.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dogwood-skipping-stones'
FRAMES, SPEED = 48, 200
META = {"title": "Seven Skips", "category": "nature",
        "description": "A clear spring morning on a gravel bar of the Current River in the Missouri Ozarks, under a dogwood full of white blossom. A girl's stone skips seven times over the green water, right past a turtle on its log. Her grandfather takes a great swing, and his goes straight in with a plop. So she looks for the flattest stone on the whole bar and lays it in his palm. "
                       "#missouri #ozarks #river #dogwood #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_springriver': pk.make_ramp(['#04323E', '#0A5C62', '#148A7C', '#52B69A', '#A8E0C2', '#F0FCE4']),
    'mo_dogwood': pk.make_ramp(['#1E4A58', '#4C8486', '#86B4A6', '#C0DCC2', '#F4F8E2', '#FFFFFA']),
    'mo_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'mo_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'mo_fountainnoon': pk.make_ramp(['#0A3C94', '#1A5EC0', '#4488DC', '#88B8EE', '#CCE2F8', '#FAFEFF']),
    'mo_moreltan': pk.make_ramp(['#3A2A1E', '#6A4C2A', '#A0793E', '#CCA862', '#ECD6A0', '#FEF8E0']),
    'mo_slickrock': pk.make_ramp(['#142C44', '#305878', '#5C86A4', '#92B2C4', '#CADCDC', '#FAFAEE']),
    'mo_chairred': pk.make_ramp(['#3C0E14', '#84200E', '#C23C1C', '#EA6A3C', '#FCA67C', '#FFEAD2']),
    'mo_chertbar': pk.make_ramp(['#44485A', '#7A7878', '#AEA494', '#D4C6AC', '#EFE4CA', '#FFFAEC']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_damask': pk.make_ramp(['#5A1644', '#9E2E68', '#DE5E92', '#F896B6', '#FFCAD4', '#FFF2EE']),
    'mo_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'mo_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'mo_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mo_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'mo_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'mo_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('mo_springriver', 'mo_hollowshade', 'mo_fountainnoon',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


# ---- the plan, in the rows of the face version; the art version lifts the river, the bar and everybody on it, and shows the ridge and the sky
LIFT = {False: 0, True: 4}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the wooded slope across the river; a redbud: two thin stems, a loose crown a little higher than wide, darker below
REDBUD = ['....lP..', '.lP.PPp.', '.PPpPPP.', 'lPpPpPPp', 'pPPdlPpd', '.pPPPpP.', 'pPdpPPpd', '.dppdpdp', '..d.pdd.', '...t.t..', '...t.t..', '....tt..', '....t...']


def slope(T, art):
    up = LIFT[art]
    if art:
        T.put(YY >= 0, 'mo_fountainnoon', whole(np.interp(YY, (0, 6, 12, 18), (4.6, 5.6, 6.8, 7.8)), 4))
        ridge = np.round(11 - 5.0 * np.exp(-((XX - 50) / 14.0) ** 2) + 2.6 * np.sin(XX / 9.0 + 1) + 2.6 * (vn(XX / 3.0, 0 * XX, 1.0, 5) - .5))
    else:
        ridge = 0 * XX - 1
    d = YY - ridge
    clump = vn(XX / 4.6, YY / 3.4, 1.0, 9) - .5
    if art:
        T.put(d >= 0, 'mo_youngleaf', whole(np.clip(4.8 - .22 * d, 1.2, 5) + 2.2 * clump + .8 * (d == 0), 2))
        T.put((d >= 7 + 3 * clump) | (XX < 40 - .5 * YY + 6 * clump), 'mo_hollowshade', whole(3.4 - .06 * np.maximum(d, 0) + 1.6 * clump, 2))
    else:
        T.put(YY >= 0, 'mo_hollowshade', whole(2.6 + .5 * (clump > .14) - .5 * (clump < -.2), 2))
    # the foot of the wood in the sun: young leaves in rounded crowns, and the redbud before them
    y = YY + up
    for x, r, top, s in ((60, 6.0, 25.6, 4.6), (49, 6.6, 26.6, 4.0), (38, 5.6, 27.2, 4.8), (28, 6.2, 26.8, 3.8), (17, 6.0, 26.4, 4.4), (6, 6.6, 26.0, 4.0)):
        e = ((XX - x) / r) ** 2 + ((y - top - 3.4) / 3.4) ** 2
        T.put((e <= 1.0 + .5 * (vn(XX / 1.7, YY / 1.5, 1.0, x) - .5)) & (y < 32), 'mo_youngleaf', whole(s + 1.6 - .62 * (y - top) + 1.4 * (vn(XX / 1.8, YY / 1.4, 1.0, x + 1) - .5), 2))
    T.sprite(REDBUD, 47, 30 - up, {'l': ('mo_damask', 7.2), 'P': ('mo_damask', 5.8), 'p': ('mo_damask', 4.4), 'd': ('mo_damask', 2.8), 't': ('mo_bark', 1.4)})
    T.put((y >= 31) & (y < 32), 'mo_hollowshade', 1.0)


# ---- the river: green depth under the far bank, clearer toward us, pebbles seen through it near the bar
def shore(x):
    """The row at which the gravel begins, seen from the left edge to the right."""
    return np.interp(x, (0, 12, 22, 30, 36, 42, 50, 64), (52.4, 52.6, 53.2, 54.4, 56.6, 59.6, 62.4, 64.6)) + .5 * np.sin(x / 2.3)


def river(T, art):
    up = LIFT[art]
    y = YY + up
    wet = y >= 32
    k = np.interp(y, (32, 36, 42, 50, 58, 64), (1.6, 2.2, 3.0, 3.6, 4.2, 4.6))
    band = np.sin(y * 1.9 + .9 * np.sin(XX / 11.0 + y * .7)) * .5
    T.put(wet, 'mo_springriver', whole(k + .5 * (vn(XX / 9.0, y * 1.3, 1.0, 31) - .5) * 2 + .3 * band, 2))
    # the lit crowns lie broken on the far water
    T.put(wet & (y < 38) & (vn(XX / 4.0, y * 1.1, 1.0, 33) > .62), 'mo_youngleaf', 2.6)
    near = y - shore(XX)
    T.put(wet & (near > -4.2 + 2 * vn(XX / 5.0, YY, 1.0, 35)), 'mo_springriver', whole(5.2 + .3 * band, 2))
    T.put(wet & (near > -4) & (near < 0) & (vn(XX / 1.7, YY / 1.1, 1.0, 37) > .66), 'mo_springriver', 6.4)
    T.put(wet & (near > -5) & (near < 0) & (vn(XX / 1.9, YY / 1.1, 1.0, 38) > .74), 'mo_springriver', 3.6)


def bar(T, art):
    """The gravel bar: pale chert, darker where it is wet, stones of unlike size."""
    up = LIFT[art]
    y = YY + up
    d = y - shore(XX)
    on = d >= 0
    T.put(on, 'mo_chertbar', whole(6.4 + 1.2 * (vn(XX / 2.1, YY / 1.2, 1.0, 41) - .5) - .05 * d, 2))
    T.put(on & (d < 1), 'mo_chertbar', 4.4)
    for x, v, w, s in STONES:
        T.put((YY == v - up) & (XX >= x) & (XX < x + w), 'mo_chertbar', s)
        T.put((YY == v - up + 1) & (XX >= x) & (XX < x + w), 'mo_chertbar', 4.0)


STONES = ((1, 61, 3, 8), (6, 63, 2, 7.6), (15, 56, 2, 7.6), (18, 60, 3, 8.4), (23, 63, 2, 7.6), (27, 61, 3, 8), (33, 62, 2, 7.6), (38, 63, 3, 8), (12, 65, 3, 8), (31, 65, 3, 7.6), (3, 66, 3, 8), (22, 66, 2, 8), (43, 66, 3, 8), (52, 66, 2, 8), (36, 67, 2, 8), (57, 67, 3, 7.6))


# ---- the dogwood: a leaning trunk at the left edge, limbs in flat tiers, white tufts of unlike shape on top of them
TUFT = [['.WW.', 'WWww', '.wsw'], ['WWw', 'wWs'], ['.Ww.', 'WWWw', 'sw..'], ['wWWW.', '.swws'], ['WW', 'ws'], ['..WWw', 'WWwws', '.ws..'], ['WWW', '.sw'], ['.Www', 'wWWs'], ['WWl', 'wws'], ['WW.', 'WgW', '.WW']]
BLOOM = {'W': ('mo_dogwood', 8.8), 'w': ('mo_dogwood', 7.4), 's': ('mo_dogwood', 5.0), 'l': ('mo_youngleaf', 5.0), 'g': ('mo_youngleaf', 6.0)}
SHADE = {'W': ('mo_dogwood', 7.0), 'w': ('mo_dogwood', 5.8), 's': ('mo_dogwood', 3.8), 'l': ('mo_youngleaf', 3.4), 'g': ('mo_youngleaf', 4.0)}


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


#        a tier: columns from the trunk to its tip, rows of its limb at both ends, and its pads of blossom, the hind ones first: first column, rows above the limb, width, height; those below 0 hang in front of the limb
LOW = ((8, 3, 8, 3), (21, 2, 7, 3), (-2, 1, 9, 4), (13, 1, 9, 4), (28, 1, 7, 3), (5, 0, 8, 3), (20, 0, 8, 3), (33, 0, 5, 2), (9, -3, 6, 3), (24, -2, 5, 3), (17, -2, 3, 2))
HIGH = ((5, 3, 8, 4), (14, 2, 7, 4), (-2, 1, 8, 4), (9, 0, 7, 3), (17, 0, 7, 3), (23, 0, 4, 2), (4, -2, 5, 3), (13, -3, 6, 3))
TIERS = {False: ((-2, 39, 33, 28, LOW),), True: ((-2, 39, 23, 17, LOW), (-2, 28, 12, 6, HIGH))}
#        the face's frame of twigs: the same, but only tufts
TWIGS = ((-2, 8, 21, 19, 4), (-2, 7, 11, 9, 4), (-2, 40, 2, 0, 4))


def tier(T, x0, x1, r0, r1, pads, seed):
    """One flat tier of a dogwood: pads of blossom of unlike size on a limb that runs from the trunk to near the tip; each pad is lit on its upper edge, a little darker below, blue-green underneath. Young leaves at the tip."""
    limb = np.round(r0 + (r1 - r0) * (XX - x0) / (x1 - x0))
    for i, (x, over, w, h) in enumerate(pads):
        y = limb - over - h
        if over < 0 <= pads[i - 1][1]:
            T.put((YY == limb) & (XX < x1 - 1), 'mo_bark', 2.4)
        t = np.clip((XX + .5 - x) / w, 0, 1) * 2 - 1
        bow = 1 - np.sqrt(1 - t * t)
        rag = vn(XX / 1.2, 0 * XX, 1.0, seed + 5 * i) - .5
        top, foot = np.round(y + bow * h * .7 + 2.2 * rag), np.round(y + h - 1 - bow * h * .3 + 1.2 * (vn(XX / 1.3, 0 * XX, 1.0, seed + 5 * i + 1) - .5))
        on = (XX >= x) & (XX < x + w) & (YY >= top) & (YY <= foot)
        T.put(on, 'mo_dogwood', whole(7.0 + 1.4 * (vn(XX / 1.3, YY / 1.1, 1.0, seed + 5 * i + 2) - .5), 2))
        T.put(on & (YY == foot) & (foot > top), 'mo_dogwood', whole(3.6 + 1.0 * (vn(XX / 1.7, YY / 1.1, 1.0, seed + 5 * i + 3) - .5), 2))
        T.put(on & (YY == top), 'mo_dogwood', 9.0)
        T.put(on & (YY > top) & (vn(XX / .9, YY / .9, 1.0, seed + 5 * i + 4) > .74), 'mo_youngleaf', 4.6)
    for u, v, s in ((-5, 2, 5.0), (-3, 1, 6.4), (-2, 0, 5.4), (-1, 1, 6.6), (0, 0, 6.0), (-4, -1, 4.4)):
        T.dot(x1 + u, r1 - v, 'mo_youngleaf', s)


def twig(T, x0, x1, r0, r1, thick, seed):
    """A twig from the edge of the picture with rows of white tufts of unlike shape, the lower ones in shade."""
    T.put(along((x0, r0), (x1 - 2, r1), .6), 'mo_bark', 2.4)
    deck = (thick + 1) // 2
    if x1 - x0 > 20:                                                          # the fringe along the top is closed
        T.put((XX >= x0) & (XX <= x1 - 1) & (YY < 2), 'mo_dogwood', whole(5.2 + 1.4 * (vn(XX / 1.6, YY / 1.2, 1.0, seed + 5) - .5), 2))
    k = 0
    for deep in range(deck, -1, -1):
        x = x0 + 1.5 * deep + 2.0 * _hash(seed, deep, 3)
        while x < x1 - 1.6 * deep:
            h, q = float(_hash(x, deep, seed)), float(_hash(x, deep, seed + 7))
            row = r0 + (r1 - r0) * (x - x0) / (x1 - x0) + 1.0 - 1.9 * (deck - deep) + (h > .6)
            if q > .13:
                T.sprite(TUFT[int(h * 97 + k) % len(TUFT)], x, row, SHADE if deep == deck else BLOOM)
            x += 2.6 + 2.2 * q
            k += 1


def tree(T, art):
    up = LIFT[art]
    T.put(along((-1.5, 60 - up), (1.0, 34 - up), 1.6) | along((1.0, 34 - up), (0, 0), 1.2), 'mo_bark', whole(3.0 + 1.6 * (vn(XX / 1.0, YY / 1.6, 1.0, 51) - .5) + .8 * (XX > 1), 2))
    for i, one in enumerate(TIERS[art]):
        tier(T, *one, 61 + 50 * i)
    for i, (x0, x1, r0, r1, thick) in enumerate(() if art else TWIGS):
        twig(T, x0, x1, r0, r1, thick, 62 + i)


# ---- the turtle and its log
def log(T, art):
    up = LIFT[art]
    T.put(along((49, 56.6 - up), (66, 54.6 - up), 1.7), 'mo_bark', whole(3.4 - .9 * (YY + up - 55), 2))
    T.put(along((49, 55.2 - up), (66, 53.2 - up), .5), 'mo_bark', 6.0)
    T.sprite(['kk', 'kk', '.k'], 45, 58 - up, {'k': ('mo_springriver', 1.6)})
    T.put((YY == 59 - up) & (XX >= 48), 'mo_springriver', 1.6)


# ---- the two of them, 12 pixels to the metre: each is drawn facing right on a sheet of its own, the middle of the body on column 32, the shoes on row 60
BONE = {'girl': 2.0, 'old': 2.75}
WHO = {'girl': dict(h=('mo_hair', .8), H=('mo_hair', 2.0), t=('mo_cloth_rust', 5.4), s=('mo_skincoffee', 5.0), m=('mo_skincoffee', 4.4), e=('mo_hair', 0), d=('mo_skincoffee', 3.0),
                    c=('mo_cloth_yellow', 5.4), C=('mo_cloth_yellow', 6.6), D=('mo_cloth_yellow', 4.0), j=('mo_denim', 4.4), J=('mo_denim', 5.4), k=('mo_denim', 3.4), b=('mo_chairred', 5.0), z=('mo_chertbar', 4.4)),
       'old': dict(h=('mo_hair', 9.2), H=('mo_hair', 8.2), v=('mo_hair', 9.0), s=('mo_skincoffee', 4.4), m=('mo_skincoffee', 3.6), e=('mo_hair', 0), d=('mo_skincoffee', 2.6),
                   c=('mo_cloth_green', 4.0), C=('mo_cloth_green', 5.6), D=('mo_cloth_green', 3.0), g=('mo_cloth_green', 4.7), j=('mo_slickrock', 3.4), k=('mo_slickrock', 2.4), b=('mo_hair', 1.6))}
HEAD = {'girl': ['..hhh....', '..hhh....', '...thHh..', 'hh.hhhhh.', 'hhhthsss.', 'hh.hhses.', '...hsssss', '....smms.', '....ssss.'],
        'old': ['..Hhhh..', '.Hhhsss.', '.Hssses.', '.sdsssss', '.ssvmms.', '..vvsss.', '...vvvv.']}
LEGS = {'girl': {'stand': (['jjkj.', 'jj.jj', 'JJ.JJ', 'ss.ss', 'bbzbbb'], 30), 'wide': (['.jjjj..', 'jj..jj.', 'JJ..JJ.', 'ss..ss.', 'bbb.bbb'], 29), 'step': (['jjjj.', '.jjj.', '.JJJ.', '.ss.s', '.bb.bb'], 30),
                 'squat': (['jjjjjj.', '.JJ.JJj', '.ss.ss.', '.bbbbbb'], 29)},
        'old': {'stand': (['jjjjj.', 'jjkjj.', 'jj.jj.', 'jj.jj.', 'jj.jj.', 'jj.jj.', 'bbbbbb'], 30), 'wide': (['.jjjjj..', '.jjjjjj.', 'jjj..jj.', 'jj...jj.', 'jj...jj.', 'jj...jj.', 'bbb..bbb'], 29)}}


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


ARMS = []


def arm(S, who, a, off, side, far, hand):
    """A sleeve from shoulder a to the wrist at a + off, and a hand beyond it; hand: 'r' reaching right, 'l' left, 'd' hanging, 'u' palm up under a stone, 'n' the same to the left, 'o' empty palm held out."""
    C, bone = WHO[who], BONE[who]
    c = a[0] + off[0], a[1] + off[1]
    e = joint(a, c, side, bone)
    ARMS.append((who, 'far' if far else 'near', a, e, c))
    w = (.75, .7) if who == 'old' else (.62, .55)
    S.put(along(a, e, w[0]), *C['D' if far else 'C'])
    if who == 'old':                                                         # sleeves rolled to the elbow
        S.put(along(e, c, w[1]), C['s'][0], C['s'][1] - .7 * far)
    else:
        S.put(along(e, c, w[1]), *C['D' if far else 'C'])
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    for i, j in {'r': ((0, 0), (1, 0), (1, -1)), 'l': ((0, 0), (-1, 0), (-1, -1)), 'd': ((0, 0), (0, 1), (1, 0)), 'b': ((0, 0), (-1, 0), (0, 1)), 'u': ((0, 0), (1, 0), (2, 0), (0, 1)), 'n': ((0, 0), (-1, 0), (-2, 0)), 'o': ((0, 0), (1, 0), (2, 0), (2, -1))}[hand]:
        S.dot(x + i, y + j, C['s'][0], C['s'][1] - .5 * far)
    return x, y


def person(T, who, x, foot, near, far, legs='stand', lean=0, turn=False, look=0, held=None):
    """One of the two. near, far: (wrist from the shoulder, side of the elbow, hand); lean: how far the shoulders are ahead of the hips; look: rows the head is bent by; held: where a stone lies from the near hand."""
    S, C = Tones(), WHO[who]
    n = 5 if who == 'girl' else 7                                             # rows of the trunk
    rows, u = LEGS[who][legs]
    S.sprite(rows, u, 60, C)
    hem = 60 - len(rows)
    top = hem - n + 1 + (abs(lean) > 1) + (abs(lean) > 2)
    a, b = (32.0 + lean, top + 1.0), (33.0 + lean, top + .8)
    if far:
        arm(S, who, b, far[0], far[1], True, far[2])
    for j in range(hem - top + 1):
        q = int(round(lean * (1 - j / (hem - top))))
        w = 'cccC' if who == 'girl' else 'DcgcgC' if (j // 2) % 2 else 'DgcgcC'
        S.sprite([w if j else '.' + w[1:]], (30 if who == 'girl' else 29) + q, top + j, C)
    S.sprite(HEAD[who], (27 if who == 'girl' else 28) + lean + (look > 0), top - 1 + look, C)
    if near:
        u, v = arm(S, who, a, near[0], near[1], False, near[2])
        if held:
            held = (u + held[0], v + held[1])
    T.put((YY == foot + 1) & (XX >= x - 5) & (XX <= x + 1), 'mo_chertbar', 4.6)
    ys, xs = np.nonzero(S.step >= 0)
    for y, u in zip(ys, xs):
        T.dot(x + (32 - u if turn else u - 32), foot + y - 60, S.names[S.name[y, u]], S.step[y, u])
    if held:                                                                 # the stone never turns with the one who holds it
        stone(T, x + (30 - held[0] if turn else held[0] - 32), foot + held[1] - 60)


#        the pebble, one drawing in every hand and in the air: buff, darker below, one corner gone
PEBBLE = ['ss.', 'dSS']
STONE = {'s': ('mo_chertbar', 7.0), 'S': ('mo_chertbar', 5.6), 'd': ('mo_chertbar', 3.6)}


def stone(T, x, y):
    T.sprite(PEBBLE, x, y, STONE)


# ---- the turtle: a domed shell with a net of fine lines, a striped neck; it raises one plain neck and turns only the head on it
SHELL = ['....kkkk...', '..kkcKKckk.', '.kKKckkcKKk', 'kkckKKKkckk', '.yyyyyyyyy.', '.ff.....ff.']
#       the head: rows, column from the shell's first, how many rows above the feet it ends
LOOK = {'left': (['.ggg..', 'gegggg', 'ggyyyg', '..gggy'], -5, 1), 'in': (['ggg', 'egy'], -2, 1),
        'high left': (['geg..', 'gyy..', '..yg.', '..yg.', '..ygg', '...gg'], -5, 1), 'high up': (['..gg.', '.geg.', '.gyy.', '..yg.', '..yg.', '..ygg', '...gg'], -5, 1),
        'high right': (['...geg', '...yyg', '..yg..', '..yg..', '..ygg.', '...gg.'], -5, 1)}
PEEP = ['.ggg.', 'geggg', 'wwwwww']
TINT = {'k': ('mo_moreltan', 2.4), 'K': ('mo_moreltan', 3.4), 'c': ('mo_moreltan', 5.0), 'y': ('mo_moreltan', 7.0), 'g': ('mo_mosswool', 1.4), 'e': ('mo_moreltan', 8.6), 'f': ('mo_mosswool', 1.0)}


def turtle(T, x, foot, look, water=99):
    """The turtle with its feet on row `foot`; what lies on row `water` or below is under water."""
    S = Tones()
    S.sprite(SHELL, x, foot, TINT)
    rows, u, v = LOOK[look]
    S.sprite(rows, x + u, foot - v, TINT)
    ys, xs = np.nonzero((S.step >= 0) & (YY < water))
    for y, u in zip(ys, xs):
        T.dot(u, y, S.names[S.name[y, u]], S.step[y, u])


# ---- the rings: flat ellipses on the water, a bright rim and dark inside, each smaller and closer than the last
#        column of the middle, row, sprite
ROW = ((37, 53), (42, 49), (47, 45), (51, 42), (54, 39), (57, 36), (59, 33))
RING = (['..bbbbb..', 'bbdddddbb', '..ccccc..'], ['..bbbb..', 'bbddddbb', '..cccc..'], ['..bbb..', 'bbdddbb', '..ccc..'], ['.bbbb.', 'bddddb'], ['.bbb.', 'bdddb'], ['.bb.', 'bddb'], ['bbb', '.d.'])


def ring(T, n, up, bright=1.0):
    x, v = ROW[n]
    rows = RING[n]
    T.sprite(rows, x - len(rows[0]) // 2, v + (len(rows) > 2) - up, {'b': ('mo_springriver', 4 + 4.4 * bright), 'c': ('mo_springriver', 4 + 2.8 * bright), 'd': ('mo_springriver', 3 - 1.2 * bright)})


# ---- what happens, pose by pose
OPENS = (27, 28, 29, 30, 31, 31, 32)                                          # the pose in which each ring opens
GONE = (3, 4, 4, 5, 5, 6, 6)                                                  # and the one in which it is gone again, after the seam
FLIGHT = {27: (39, 47), 28: (44, 43), 29: (49, 39), 30: (53, 36), 31: (58, 33)}
HANG = ((-.4, 3.6), 1, 'd')
GIRL = {'follow': dict(near=((3.7, -.4), 1, 'r'), far=((-2.4, 2.6), 1, 'l'), legs='wide', lean=1),
        'stand': dict(near=((-2.0, 3.2), 1, 'b'), far=None),
        'see': dict(near=((-2.0, 3.2), 1, 'b'), far=None, turn=True),
        'pick': dict(near=((1.0, 3.6), 1, 'd'), far=None, legs='squat', lean=3, look=1),
        'have': dict(near=((3.0, 1.0), 1, 'u'), far=None, turn=True, held=(0, -1)),
        'walk': dict(near=((3.0, 1.0), 1, 'u'), far=None, turn=True, held=(0, -1), legs='step'),
        'give': dict(near=((3.7, -.6), 1, 'r'), far=None, turn=True, held=(2, 0), lean=1),
        'gave': dict(near=((3.6, -.9), 1, 'r'), far=None, turn=True, lean=1),
        'back': dict(near=((-2.0, 3.2), 1, 'b'), far=None, legs='step'),
        'wind': dict(near=((-3.0, 2.4), 1, 'n'), far=None, legs='wide', held=(-2, -1)),
        'coil': dict(near=((-3.8, -.6), 1, 'n'), far=((2.6, 2.4), 1, 'r'), legs='wide', lean=-1, held=(-2, -1)),
        'whip': dict(near=((3.4, 1.8), 1, 'r'), far=((-2.4, 2.6), 1, 'l'), legs='wide', lean=2)}
GIRL_AT = {0: ('follow', 28), 3: ('stand', 28), 6: ('see', 30), 7: ('see', 32), 8: ('see', 33), 13: ('pick', 32), 15: ('have', 30), 16: ('walk', 28), 17: ('give', 25), 18: ('gave', 25), 19: ('see', 25), 20: ('back', 27), 21: ('stand', 28), 22: ('pick', 27), 24: ('wind', 28), 25: ('coil', 28), 26: ('whip', 28), 27: ('follow', 28)}
LOW = ((-.8, 5.2), 1, 'd')
OLD = {'hold': dict(near=((3.2, 3.2), 1, 'u'), far=None, held=(0, -1)),
       'weigh': dict(near=((3.8, 2.4), 1, 'u'), far=None, held=(0, -3)),
       'back': dict(near=((-4.0, 3.0), 1, 'n'), far=((4.0, 2.4), 1, 'r'), held=(-2, -1), legs='wide'),
       'high': dict(near=((-5.0, .6), -1, 'n'), far=((3.8, 1.2), 1, 'r'), held=(-2, -1), legs='wide'),
       'top': dict(near=((-4.9, -2.1), -1, 'n'), far=((4.4, 0), 1, 'r'), held=(-2, -1), legs='wide'),
       'whip': dict(near=((4.6, 1.4), 1, 'r'), far=((-3.4, 3.2), 1, 'l'), legs='wide', lean=2),
       'down': dict(near=((3.4, 4.2), 1, 'r'), far=((-3.4, 3.2), 1, 'l'), legs='wide', lean=2),
       'wet': dict(near=((3.6, 3.0), 1, 'r'), far=None, look=1),
       'open': dict(near=((3.6, 1.6), 1, 'o'), far=None),
       'take': dict(near=((4.5, 3.0), 1, 'o'), far=None),
       'has': dict(near=((4.5, 3.0), 1, 'u'), far=None, held=(0, -1), look=1)}
OLD_AT = {0: 'hold', 3: 'weigh', 4: 'hold', 5: 'weigh', 6: 'back', 7: 'high', 8: 'top', 9: 'whip', 10: 'down', 12: 'wet', 14: 'open', 16: 'take', 18: 'has', 21: 'hold'}
SPLASH = {10: ['.W....w.', '....W...', 'W..W..W.', '.W.WW..w', '.WWWW.W.', '..WWWWW.', '.wWWWWw.', 'wWWWWWWw'], 11: ['....w...', 'W.......', '..w...W.', 'w....w..', '..wW..w.', '.wWWWw..', 'wddddddw'], 12: ['.wwwwwww.', 'wdddddddw', '.ccccccc.'], 13: ['..wwwwwww..', 'wwdddddddww', '..ccccccc..'], 15: ['..ccccccc..', 'cc.......cc', '..ccccccc..'], 17: []}
#             first pose: shell's first column, feet from the log's top, head
TURTLE_AT = {0: (52, 0, 'high right'), 3: (52, 0, 'high up'), 4: (52, 0, 'left'), 10: (52, 0, 'in'), 11: (49, 1, 'left'), 12: (46, 4, 'left'), 13: None, 20: (47, 4, 'left'), 21: (50, 1, 'left'), 22: (52, 0, 'left'), 28: (52, 0, 'high left'), 29: (52, 0, 'high up'), 30: (52, 0, 'high right')}


def scene(p, art):
    p %= BEATS
    up = LIFT[art]
    T = Tones()
    slope(T, art)
    river(T, art)
    for n in range(7):
        if p >= OPENS[n] or p < GONE[n] or (n == 6 and p == 0):
            ring(T, n, up, .5 if GONE[n] - 1 == p else 1.0)
    if p in FLIGHT:
        stone(T, FLIGHT[p][0], FLIGHT[p][1] - up)
    bar(T, art)
    log(T, art)
    t = at_pose(TURTLE_AT, p)
    if t:
        turtle(T, t[0], 54 - up + t[1], t[2], 58 - up)
    if 18 <= p < 20:                                                         # back again: first only the head, beside the log
        T.sprite(PEEP, 43, 57 - up, {**TINT, 'w': ('mo_springriver', 7.0)})
    if 13 <= p < 16:
        T.sprite(['.ccccc.', 'cdddddc', '.ccccc.'], 43, 58 - up, {'c': ('mo_springriver', 7.4 - .6 * (p - 13)), 'd': ('mo_springriver', 2.4)})
    tree(T, art)
    if p == 9:
        stone(T, 20, 51 - up)
    if 10 <= p < 17:
        rows = at_pose(SPLASH, p)
        if rows:
            T.sprite(rows, 22 - len(rows[0]) // 2, 53 - up, {'W': ('mo_springriver', 9.6), 'w': ('mo_springriver', 7.6), 'c': ('mo_springriver', 6.4), 'd': ('mo_springriver', 1.8)})
    person(T, 'old', 11, 60 - up, **OLD[at_pose(OLD_AT, p)])
    if 11 <= p < 22:                                                         # the wet spots on one knee and both shins, drying one after another
        w = p < 12                                                            # his legs are still apart
        for x, y, dry in ((13 + w, 57, 19), (12 + w, 59, 22), (13 + w, 59, 22), (10 - w, 58, 17)):
            if p < dry:
                T.dot(x, y - up, 'mo_slickrock', 1.2)
    who, x = at_pose(GIRL_AT, p)
    person(T, 'girl', x, 59 - up, **GIRL[who])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'seven skips')


if __name__ == '__main__':
    skies = {'the slope in shade': [(y, pk.shade('mo_hollowshade', s)) for y, s in ((0, 3.1), (24, 3.1))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
