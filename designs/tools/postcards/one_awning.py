"""one-awning: in a sudden shower everybody squeezes under the one awning of a chip stall, and with one more at the near end the stallkeeper at the far end stands out in the rain; one of the Delaware series, for 30 May 2028, on a 64x64 LED panel.

The picture. Late afternoon on the boardwalk at Rehoboth Beach, a grey shower, dull boards that shine where the sky and the stall's light lie in the wet. In the middle the one warm thing: a chip stall with a lemon and white awning, a scalloped edge and a row of drops along it. Under it people stand shoulder to shoulder, eight with the one outside, all different: a young man with an orange beach bag, a tall woman with a coral bow in her hair, a stout man with a cup of chips, a small girl in red, an old man in plum, a woman with a towel round her shoulders, a lanky one in a green jacket, and at the far end, nearest the fryer, a broad woman of forty in a white apron over a red-brown shirt, her black hair in a knot, her arms folded. It is her stall.

The story (48 frames at 200 ms, rain and water on a three-frame beat, 32 poses; the people on every frame). The young man stands in the rain at the left with the bag over his head, takes it down and leans in. The row moves up one place, one after another from his end to the far one, two columns at a time and each neighbour a column behind the last, and there the woman in the apron is moved out into the rain. It runs off her hair and her shoulders. She looks up into it. She looks along the row, with a drop at the tip of her nose. One after another, from her end on, they all turn their heads and happen to look the other way. So she leans in from her side, the row moves up again, the other way round, and at the left the young man is out in the rain again, where he puts the bag over his head; and the row happens to look the other way.

How the loop closes. There are eight people and room for seven. Whoever is out leans in, and whoever stands at the other end drops out, so the last frame has everybody exactly where the first one had them. A ring in which she walks round and comes in at the other end would need eight such moves before all are back in their places, and there is time for two.

The face. The light text pair stands on the grey of the cloud. Rain is drawn only beside the stall, up to the top edge at columns 0 to 8 and 55 to 63; above the awning the sky stays still, and nothing at columns 10 to 54 above row 28 ever changes. The awning begins at row 28. In the art version it hangs fifteen rows higher, rain falls across the whole sky, and the back of the stall shows paper cups on a shelf and a full fryer basket hung up to drain.

Facts, each from a page that was read. National Geographic: the boardwalk at Rehoboth Beach is about a mile long, of yellow pine laid in a herringbone. University of Delaware, the state climate office: in Delaware June, July and August have the most reports of strong wind, usually with thunderstorms, and June the most hail. NASA's Global Precipitation Measurement mission: large raindrops fall at up to about 10 m a second. The Daily Meal and Food Republic: fries at the beaches of this coast are cut thick, fried twice, served in large paper cups and eaten with vinegar and salt, not with ketchup. The City of Titusville's rules for awnings: at least 8 feet clear above the pavement.

Sizes, at about 9 px to the metre. The tallest are 15 rows, about 1.7 m, the girl 12 rows, 1.3 m. The edge of the awning hangs 20 rows above the boards, 2.3 m, a little under those 8 feet; it is 45 columns wide, 5 m. A stroke of rain moves 4 or 6 rows from one pose to the next, where a large drop would fall some 18 rows in the 200 ms of one frame: at least three times too slow, on purpose. A cup of chips is 3 columns wide at the top and 2 at the foot, about twice life size, and each chip many times too thick, or nobody would see one.

Where it departs from them. The boards run level along the picture and not in a herringbone, which at this size would be a field of crosses. The stall is nobody's: no name, no sign, no prices. Rain falls straight down though such showers come with wind. The row looks away together; in life one of them would have moved over.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'one-awning'
FRAMES, SPEED = 48, 200
META = {"title": "Room for One More", "category": "creative",
        "description": "A sudden shower on the boardwalk at Rehoboth Beach, Delaware. Everybody squeezes under the one lemon and white awning of a chip stall. One more comes in at the left with a bag over the head, the row moves up, place by place, and at the far end somebody in an apron is standing out in the rain. It is her stall. She looks up into the rain, she looks along the row, and the whole row happens to be looking the other way. So she leans in, and the row moves up the other way. "
                       "#delaware #rehobothbeach #rain #boardwalk #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_bridgeboards': pk.make_ramp(['#221E20', '#484040', '#746A60', '#A0968A', '#CCC4B4', '#F4F0E2']),
    'dl_rowbrick': pk.make_ramp(['#44201E', '#7C3A2C', '#B05C40', '#D4865E', '#EEB690', '#FFE8D0']),
    'dl_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'dl_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'dl_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'dl_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'dl_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'dl_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'dl_brownsugar': pk.make_ramp(['#42201A', '#80421C', '#C07A24', '#EEB040', '#FFDC84', '#FFF8D4']),
    'dl_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'dl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'dl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'dl_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'dl_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'dl_friedgold': pk.make_ramp(['#44200E', '#8A4A16', '#C88028', '#ECB050', '#FCDC96', '#FFF6D6']),
    'dl_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'dl_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'dl_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'dl_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'dl_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'dl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'dl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'dl_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'dl_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('dl_hardstone', 'dl_bridgeboards')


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


def at_frame(table, k):
    """What a table of (first frame: state) says at frame k."""
    return table[max(q for q in table if q <= k)]


# ---- the plan: rows of the awning's upper edge, of its hem, of the counter, of the back edge of the boards, and of the row's shoes
TOP = {False: 28, True: 13}
HEM = {False: 34, True: 21}
FLOOR = {False: 51, True: 47}
FEET = {False: 55, True: 51}
LEFT, RIGHT = 9, 53                                                      # the awning's first and last columns

SKY = {False: ((0, .4), (12, .8), (25, 1.4), (31, 2.4), (38, 3.2), (50, 4.0)), True: ((0, 1.4), (12, 2.4), (25, 3.2), (44, 4.0))}


def sky(T, p, art):
    T.put(YY >= 0, 'dl_hardstone', whole(np.interp(YY, *zip(*SKY[art])), 4))


# ---- rain. Upright strokes two to four rows long, near ones brighter; each column keeps its own pace, four or six rows a pose, and comes round after 32
def rain(T, p, art, on):
    for x in range(N):
        if x % 2 == 0 and not (x == 54 and 14 <= p < 20):              # the gap between her and the row, while she is out
            continue
        near = _hash(x, 3, 5) < .5
        n, fall = 2 + int(_hash(x, 2, 5) * 2) + near, 6 if near else 4
        y = (int(_hash(x, 4, 5) * 32) + fall * p) % 32
        T.lift(on & (YY < FLOOR[art] + 2) & (XX == x) & (((YY - y) % 32 < n) | ((YY - y - 17 - x % 5) % 32 < 2)), 2.0 if near else 1.5)


def boards(T, p, art):
    f = FLOOR[art]
    # planks that run along the picture, narrow at the back and wider in front
    y, i = f, 0
    while y < N:
        h = 2 if i < 2 else 3
        on = (YY >= y) & (YY < y + h)
        T.put(on, 'dl_bridgeboards', whole(3.4 + .25 * (vn(XX / 11.0, 0 * YY + i * 7.0, 1.0, 2) > .5) + .1 * i, 4))
        # the grey sky lies in the wet at both sides, the stall's gold light in the middle, both in level pieces that thin out toward us
        c = np.abs(XX - 31) / 24
        a = vn(XX / 4.0, YY * 1.7, 1.0, 9)
        T.put(on & (a > 1.2 - .6 * c), 'dl_hardstone', 5.0)
        T.put(on & (a > 1.35 - .6 * c), 'dl_hardstone', 6.0)
        if y > FEET[art] - 2:
            g = np.clip(1.25 - c - .04 * i, 0, 1)
            T.put(on & (a < .5 * g), 'dl_friedgold', 3.0)
            T.put(on & (a < .38 * g), 'dl_friedgold', 4.0)
            T.put(on & (a < .22 * g), 'dl_friedgold', 5.5)
        T.put(YY == y + h - 1, 'dl_bridgeboards', 2.5)
        y, i = y + h, i + 1
    # rings where drops land: a short pale line, then a longer dull one
    for i in range(14):
        x, y, q = int(_hash(i, 1, 8) * 62), f + 2 + int(_hash(i, 2, 8) * (N - f - 2)), (p + int(_hash(i, 3, 8) * 8)) % 8
        if y <= FEET[art] and LEFT < x < RIGHT:
            continue
        if q < 3:
            T.lift((YY == y) & (np.abs(XX - x) <= (0, 1, 2)[q]), (2.0, 1.25, .75)[q])


def stall(T, p, art):
    t, m, f = TOP[art], HEM[art], FLOOR[art]
    # the back wall in the awning's shade, the lit opening under the hem, the counter behind the row
    T.put((XX >= LEFT + 2) & (XX <= RIGHT - 2) & (YY >= m) & (YY < f), 'dl_brownsugar', 1.4)
    T.put((XX >= LEFT + 4) & (XX <= RIGHT - 4) & (YY >= m) & (YY < f - 5), 'dl_friedgold', whole(np.interp(YY - m, (0, 3, 6, 9, 13), (7.0, 6.0, 3.5, 2.5, 2.0)), 2))
    T.put((XX >= LEFT + 2) & (XX <= RIGHT - 2) & (YY == f - 5), 'dl_brownsugar', 3.6)
    if art:
        # on a shelf: stacks of paper cups; at the right the fryer's basket hung up to drain, full
        T.put((YY == m + 10) & (XX >= LEFT + 6) & (XX <= LEFT + 24), 'dl_brownsugar', 4.4)
        for x, h in ((17, 5), (21, 3), (25, 4), (29, 2)):
            T.put((YY < m + 10) & (YY >= m + 10 - h) & (XX >= x) & (XX < x + 3), 'dl_fencewhite', whole(6.6 - .5 * ((m + 9 - YY) % 2) - .5 * (XX == x + 2), 2))
        T.sprite(['s.......', 's.yYyyY.', 'sttttttt', '.tgtgtgt', '.gtgtgt.', '.tttttt.'], 40, m + 10, {'s': ('dl_steel', 7), 't': ('dl_steel', 6), 'g': ('dl_steel', 3), 'y': ('dl_straw', 7.6), 'Y': ('dl_straw', 6)})
    # the awning: nine broad stripes that open toward the hem, a paler ridge and a scalloped edge
    for y in range(t, m + 2):
        d = min(1, (y - t) / (m - t))
        x0, x1 = LEFT + 3 * (1 - d), RIGHT - 3 * (1 - d)
        k = np.floor((XX + .5 - x0) / (x1 + 1 - x0) * 9)
        row = (YY == y) & (k >= 0) & (k < 9)
        s = 0 if y == t else -1.0 if y >= m else -.5 * (y > t + 3)
        if y == m + 1:
            c = (XX + .5 - LEFT) / (RIGHT + 1 - LEFT) * 9
            row = row & (np.abs(c - np.floor(c) - .5) < .3)
        T.put(row & (k % 2 == 0), 'dl_cloth_yellow', 6.6 + s)
        T.put(row & (k % 2 == 1), 'dl_fencewhite', 7.2 + s)
    # a row of drops along the edge, each scallop in its own time: it hangs, lets go, and is gone two rows further down
    for i in range(9):
        q = (p + 3 * i) % 8
        if q < 6:
            T.dot(LEFT + 2 + 5 * i, m + 2 + max(0, q - 3), 'dl_fencewhite', 7.0 if q < 5 else 5.0)


# ---- the people. Heads in profile, looking right: h hair, o a knot of hair, s skin with the nose one pixel out, e eye, n neck; no mouths at this size
def skin(ramp, a):
    return {'s': (ramp, a), 'n': (ramp, a - 1.0), 'e': ('dl_hair', .4), 'z': (ramp, a + .4)}


HEAD = {'N': ['.hhhh.', 'hhhss.', 'hhses.', 'hhssss', '.ssss.', '..nn..'],
        'A': ['.hhh.', 'bbhh.', 'bsss.', 'hses.', 'hssss', '.sss.', '.nn..'],
        'B': ['.hhhh.', 'hhhss.', 'hhses.', 'hsssss', '.ssss.', '.nnn..'],
        'C': ['.hhh.', 'hhss.', 'hses.', 'hssss', 'hsss.', '.nn..'],
        'D': ['.hh..', 'hsss.', 'hses.', 'hssss', '.sss.', '.nn..'],
        'E': ['.hhh.', 'hhss.', 'hses.', 'hssss', 'hsss.', 'hnn..'],
        'F': ['..hh.', 'hhhh.', 'hhss.', 'hses.', '.ssss', '.sss.', '..n..'],
        'W': ['.oo.hhh.', 'ooohhss.', '.oohses.', '...hssss', '....sss.', '....nn..'],
        'up': ['....hhs.', '.oo.hses', 'ooohsss.', '.oohsss.', '....nn..', '....nn..']}
LEG = {7: {'stand': ['.qq.QQ.', '.qq.QQ.', '.kk.KK.'], 'step': ['.qqQQ..', '.qq.QQ.', '.kk..KK']},
       6: {'stand': ['.q..Q.', '.q..Q.', '.kk.KK'], 'step': ['.qqQ..', '.q.QQ.', '.kk.KK']},
       8: {'stand': ['.qq..QQ.', '.qq..QQ.', '.kk..KK.'], 'step': ['.qq.QQ..', '.qq..QQ.', '.kk...KK']},
       5: {'stand': ['.q.Q.', '.k.K.'], 'step': ['.qQ..', '.k..K']},
       'W': {'stand': ['.qq..QQ.', '.kk..KK.'], 'step': ['.qq.QQ..', '.kk...KK']}}
WHO = {
    'N': {**skin('dl_skinchestnut', 5.4), 'h': ('dl_hair', 2.6), 'c': ('dl_cloth_teal', 4.6), 'a': ('dl_cloth_teal', 3.0), 'q': ('dl_denim', 3.4), 'Q': ('dl_denim', 2.4), 'k': ('dl_fencewhite', 6.4), 'K': ('dl_fencewhite', 5.0), 'b': ('dl_tangerine', 6.0), 'B': ('dl_tangerine', 4.4), 'd': ('dl_tangerine', 7.4), 'f': ('dl_cloth_teal', 5.8)},
    'A': {**skin('dl_skincoffee', 5.4), 'h': ('dl_hair', .6), 'b': ('dl_coral', 5.4), 'c': ('dl_violetshade', 6.6), 'a': ('dl_violetshade', 4.6), 'd': ('dl_violetshade', 3.4), 'q': ('dl_denim', 2.0), 'Q': ('dl_denim', 1.2), 'k': ('dl_paint_red', 4.4), 'K': ('dl_paint_red', 3.4)},
    'B': {**skin('dl_skinlight', 5.4), 'h': ('dl_hair', 4.4), 'c': ('dl_shirtblue', 4.0), 'a': ('dl_shirtblue', 2.4), 'q': ('dl_dog', 3.0), 'Q': ('dl_dog', 2.0), 'k': ('dl_hair', 1.6), 'K': ('dl_hair', 1.0)},
    'C': {**skin('dl_skinolive', 5.4), 'n': ('dl_skinolive', 4.9), 'h': ('dl_straw', 7.0), 'c': ('dl_paint_red', 5.6), 'a': ('dl_paint_red', 4.2), 'q': ('dl_denim', 4.0), 'Q': ('dl_denim', 3.0), 'k': ('dl_fencewhite', 7), 'K': ('dl_fencewhite', 5.6)},
    'D': {**skin('dl_skinlight', 5.0), 'h': ('dl_hair', 9.2), 'c': ('dl_cloth_plum', 4.4), 'a': ('dl_cloth_plum', 2.8), 'q': ('dl_greystone', 3.4), 'Q': ('dl_greystone', 2.4), 'k': ('dl_hair', 2.0), 'K': ('dl_hair', 1.2)},
    'E': {**skin('dl_skinchestnut', 6.0), 'h': ('dl_hair', .8), 'c': ('dl_coral', 6.0), 'a': ('dl_coral', 4.0), 't': ('dl_seaglaze', 7.4), 'd': ('dl_seaglaze', 5.4), 'u': ('dl_cloth_teal', 2.0), 'q': ('dl_skinchestnut', 5.4), 'Q': ('dl_skinchestnut', 4.4), 'k': ('dl_cloth_teal', 5), 'K': ('dl_cloth_teal', 4)},
    'F': {**skin('dl_skinolive', 5.4), 'h': ('dl_hair', 3.4), 'c': ('dl_paint_green', 5.4), 'a': ('dl_paint_green', 3.6), 'l': ('dl_paint_green', 6.8), 'q': ('dl_hair', 1.6), 'Q': ('dl_hair', 1.0), 'k': ('dl_fencewhite', 7), 'K': ('dl_fencewhite', 5.6)},
    'W': {**skin('dl_skinwheat', 5.8), 'h': ('dl_hair', .8), 'o': ('dl_hair', 1.8), 'c': ('dl_rowbrick', 3.8), 'a': ('dl_rowbrick', 3.0), 'd': ('dl_rowbrick', 1.8), 'w': ('dl_fencewhite', 7.0), 'v': ('dl_fencewhite', 5.4), 'q': ('dl_denim', 2.4), 'Q': ('dl_denim', 1.6), 'k': ('dl_hair', 1.8), 'K': ('dl_hair', 1.0)}}
for _w in WHO.values():
    _w.update({'P': ('dl_fencewhite', 7.8), 'y': ('dl_straw', 7.0), 'Y': ('dl_straw', 5.4)})
BODY = {'N': ['.acccca.', 'accBBcca', 'abbbbbba', 'afzbbzfa', '.bbbbbb.'],
        'over': ['.cccccc.', '.cccccc.', '.cccccc.', '.cccccc.', '.cccccc.'],
        'down': ['azbBBbza', 'afbbbbfa', 'afbbbbfa', '.cccccc.', '.cccccc.'],
        'A': ['.cccc.', 'acccca', 'aaaazd', 'ccdddd', '.cccc.'],
        'B': ['acyccca', 'acyYyca', 'acPPPca', 'azPPPza', 'ccPPccc', '.ccccc.'],
        'C': ['accca', 'accca', 'accca', 'zcccz'],
        'D': ['acycya', 'acyYya', 'acPPPa', 'acPPPa', 'czPPzc'],
        'E': ['.tcct.', 'ttcctt', 'ddzzdd', 'ttcctt', '.uuuu.'],
        'F': ['.cclc.', 'acclca', 'acclca', 'acclca', 'aaclaa'],
        'W': ['.cwccwc.', 'acwwwwcd', 'aaaaazwd', 'ccwddddd', 'wcwwwwcc', 'vwwwwww.', '.vwwwwv.']}
# the beach bag over the head: a loop of handles, a slack middle clear of the hair, ends that hang down past a hand each; then the raised sleeves
BAG = ['...BBBB...', '...B..B...', '.dddddddd.', 'bbbbbbbbbb', 'bbBBBBBBbb', 'bB......Bb', 'Bz......zB', *['.a......a.'] * 5]


def person(T, who, x, foot, look=1, legs='stand', do=None):
    body, L = BODY[do if do in BODY else who], WHO[who]
    w = len(body[0])
    leg = LEG['W' if who == 'W' else w][legs]
    T.sprite(leg, x, foot, L)
    # the stallkeeper's apron string is at her back, whichever way she looks
    T.sprite(body, x, foot - len(leg), L, flip=who == 'W' and look < 0)
    head = HEAD['up' if do == 'up' else who]
    h = len(head[0])
    neck = foot - len(leg) - len(body)
    # a column of air stays in front of every nose
    T.sprite(head, x + (w - h + (look < 0)) // 2, neck, L, flip=look < 0)
    if do == 'over':
        T.sprite(BAG, x - 1, neck, L)


# ---- the story. S0: the newcomer N stands in the rain at the left, A to F and the stallkeeper W under the awning. S1: everybody one place to the right, and W out
ORDER = 'NABCDEFW'
PLACE = {'N': 1, 'A': 10, 'B': 16, 'C': 23, 'D': 28, 'E': 34, 'F': 40, 'W': 46}
SHIFT = {**dict.fromkeys(ORDER, 8), 'N': 9, 'W': 9}
PUSH, BACK = 6, 31                                                       # the frames in which the newcomer and the stallkeeper lean in
#        first frame: which way each one looks. Whoever stands in the rain looks at the row, and the row looks the other way
LOOK = {'N': {0: 1, 30: -1}, 'A': {0: 1, 28: -1}, 'B': {0: 1, 28: -1}, 'C': {0: -1, 1: 1, 27: -1}, 'D': {0: -1, 1: 1, 27: -1}, 'E': {0: -1, 3: 1, 26: -1}, 'F': {0: -1, 3: 1, 26: -1}, 'W': {0: -1, 3: 1, 25: -1}}
DO = {'N': {0: 'over', 4: 'down', 6: None, 46: 'down'}, 'W': {0: None, 22: 'up', 25: None}}


def along(who, k):
    """Columns from the first place at frame k. Two columns every second frame, the half of the row by the pusher on one frame and the far half on
    the next, each neighbour one column behind the last: two people never overlap by more than one column, and no place is held for one frame only."""
    i, s, t = ORDER.index(who), SHIFT[who], k - PUSH + 1
    if k >= BACK:
        i, t = 7 - i, k - BACK + 1
    d = min(s, max(0, (t - t % 2 if i < 4 else t + t % 2) - i))
    return s - d if k >= BACK else d


def row(T, k, p, art):
    foot = FEET[art]
    # whoever pushes stands in front of the one who is pushed; the child is in front of both neighbours
    for who in sorted(ORDER if k >= BACK else reversed(ORDER), key=lambda w: w == 'C'):
        d = along(who, k)
        # a step with every other move, neighbours out of time with each other
        step = 0 < d < SHIFT[who] and (d // 2 + ORDER.index(who)) % 2 == 0
        person(T, who, PLACE[who] + d, foot, at_frame(LOOK[who], k), 'step' if step else 'stand', at_frame(DO[who], k) if who in DO else None)
    # rain that ends on the bag, and on her knot of hair and her shoulders: a stroke, then a splash beside it
    for x, y, first, last, q in ((2, 18, 0, 2, 0), (7, 18, 0, 2, 1), (61, 16, 14, 16, 2), (55, 9, 14, 21, 1), (62, 9, 14, 21, 3), (58, 15, 16, 21, 2)):
        if first <= p < last:
            c = (p - q) % 4
            if c == 0:
                T.put((XX == x) & (YY > foot - y - 4) & (YY <= foot - y), 'dl_hardstone', 6.6)
            elif c == 1:
                T.dot(x + (1 if x in (2, 7, 61) else -1), foot - y, 'dl_hardstone', 7.6)
    # one drop leaves the tip of her nose
    if 18 <= p < 21:
        T.dot(PLACE['W'] + SHIFT['W'], foot - 9 - 2 + (p - 18), 'dl_hardstone', 7.6)


def scene(k, art):
    # rain, water and drops keep the three-frame beat; people move on every frame
    k %= FRAMES
    p = beat(k)
    T = Tones()
    sky(T, p, art)
    boards(T, p, art)
    rain(T, p, art, (XX < LEFT) | (XX > RIGHT) & ((YY > HEM[art]) | (XX > 54)) | art & (YY < TOP[art] - 1))
    stall(T, p, art)
    row(T, k, p, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'room for one more')


if __name__ == '__main__':
    skies = {'the shower over the boardwalk': [(y, pk.shade('dl_hardstone', s)) for y, s in ((0, .4), (25, 1.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
