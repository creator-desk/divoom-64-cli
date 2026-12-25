"""snowball-stand: The First Snowball. A small wooden stand beside a road in Baltimore County, Maryland, opens for the year, and egg custard with marshmallow turns out to be the one flavour that leaves no colour; held for 30 April 2029, on a 64x64 LED panel.

The picture. A warm hazy afternoon at the beginning of May. At the right, under a tree, a blue-green wooden stand with a red shingle roof and an open hatch, dark inside; a young woman with her braids tied up stands at a hand-cranked ice shaver. At the left the line: a boy with a green snowball, a girl with a blue one, and on a wooden step at the hatch a boy who has nothing yet. A girl in a wheelchair has parked before the stand with a berry one. Three mouths have the colour of what is in the hand below them. The seller's says nothing.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The crank goes round and ice heaps up in a paper cup. Yellow syrup sinks into it from the top, a great spoon of marshmallow lands on it and slumps to one side, and the boy takes it, bites, and is pleased. Then the others show what theirs has done, one after another: a blue tongue, a green one, a berry one. He puts out his own: plain pink. The seller, quite serious, turns and shows hers: bright blue. She closes her mouth and is as serious as before; nobody could have known. He looks down for a moment, and then he knows what to do.

How the loop closes. He eats up, in three bites, and hands the empty cup back for another one. She sets it under the shaver. It will be egg custard again, of course, and that is why it goes on. Nothing vanishes: ice and syrup go into the cup in view and are eaten in view.

The mouths. Three ways were drawn: colour on lip and chin (a goatee, or a wound when it is red), a coloured moustache (a mask), and a tongue below an open mouth. The tongue was taken for the moment of showing, two pixels with chin on both sides and a row below; between times only the two pixels of the lips keep the colour, and the seller's keep none, so that hers is a surprise. It reads because the snowball of the same colour is held beside it. The red is a berry pink, no blood red.

The face. The light text pair stands on deep dusty blue haze; roof, trees and people begin below the date, and only one still tree stands beside it, clear of the digits. The art version stands eight rows higher and opens the top (crowns of trees, a pale warm sky) and the front (the edge line and the asphalt).

Facts, each from a page that was read. Preservation Maryland: shaved ice has been sold in Baltimore since the 1800s, when children ran after the ice wagons for shavings; eggs, vanilla and sugar were the early flavour, today a vanilla syrup stands for it; some stands put marshmallow in the middle or on top; home-made stands are a familiar sight. Visit Baltimore: egg custard is the most popular flavour, and a dollop of marshmallow on top makes it a true Baltimore snowball; the stands opening again is the sign that summer comes. Maryland Association of Counties: shaved or finely chopped ice with sweet flavourings, called a penny sundae in the Depression, something for spring and summer. Howard County, next door, Department of Planning and Zoning, the two application forms: a stand may be 50 or 100 square feet at a home, by district, and 200 elsewhere. A wheelchair guide on the site of the California Department of Social Services: the common chair has rear wheels of 24 inches and casters of 8; smaller seats exist for children.

Sizes, at about 11 px to the metre. The stand shows 24 px, 2.2 m, and is cut by the edge of the picture: 50 square feet is a square of 2.15 m. The large wheel is 7 px for 0.61 m (6.7 at that scale), the small one 2 px for 0.2 m. The children are 15, 16 and 15 px, 1.36 to 1.45 m, heads eight rows, about twice as large as in life, or no mouth could be seen; the girl in the chair is 14 px with it, a little more than life for the same reason, and one clear row lies between her hair and the counter. The counter is 16 px above the ground, 1.45 m, which is why there is a step. A snowball is 7 px high with its cup and 7 px wide, about 0.17 m in life by estimate, not from a page, and 2 px at that scale: nearly four times too large, because it is what the picture is about.

Where it departs from them. No page read names the day a stand opens; the plan puts it in the first week of May. A stand of today mostly has an electric shaver; the crank shows what is being done. That egg custard leaves the tongue plain is our joke, drawn from its pale yellow, and no source says it.

New here: `Figure`, a small person on a sheet of its own with heads from the side and from the front, a mouth that takes a colour and shows a tongue, and two bones of one length in the arm, which is held before the chest and never before the hips; `snowball`, a dome of ice on the whole rim of a cup that narrows to its foot, with syrup that leaves some ice white at the rim, marshmallow and bites by the row.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'snowball-stand'
FRAMES, SPEED = 48, 200
META = {"title": "The First Snowball", "category": "creative",
        "description": "Early May beside a road in Baltimore County, Maryland, and the little wooden snowball stand has opened for the year. Shaved ice is heaped into a paper cup, egg custard syrup runs in from the top, and a great spoon of marshmallow slumps over one side. The friends in the line show what theirs has done: one mouth is blue, one is green, one is berry red. Egg custard, it turns out, leaves nothing at all. There is only one thing to do: eat up and hand the cup back for another. "
                       "#maryland #baltimore #snowball #summer #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')


pk.register_ramps({
    # ---- new in this series
    'md_haze': pk.make_ramp(['#20446A', '#4A6E90', '#88A0AE', '#C4C4B8', '#F0DDBE', '#FFF9EA']),
    # ---- carried over through Missouri's opener from earlier series, colours unchanged
    'md_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'md_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'md_fountainnoon': pk.make_ramp(['#0A3C94', '#1A5EC0', '#4488DC', '#88B8EE', '#CCE2F8', '#FAFEFF']),
    'md_chairred': pk.make_ramp(['#3C0E14', '#84200E', '#C23C1C', '#EA6A3C', '#FCA67C', '#FFEAD2']),
    'md_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'md_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'md_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'md_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'md_skinumber': pk.make_ramp(['#120C16', '#281A1E', '#483028', '#74523A', '#AC825E', '#E6C8A2']),
    'md_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'md_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'md_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'md_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'md_bank': pk.make_ramp(['#241A2C', '#4C3838', '#7E6248', '#B49266', '#E0C48E', '#FCEEC4']),
    'md_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'md_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'md_shingle': pk.make_ramp(['#1C2032', '#383E50', '#5E6672', '#8C9290', '#BEBCA8', '#F0E6C6']),
    'md_limestone': pk.make_ramp(['#34526A', '#6A8A90', '#B0B8A8', '#D8CEB2', '#F0E4C6', '#FFFAEA']),
    'md_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'md_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'md_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'md_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'md_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'md_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'md_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'md_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'md_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'md_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('md_haze', 'md_hollowshade', 'md_fountainnoon',)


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

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- the plan, in the rows of the face version; the art version stands UP rows higher
UP = {False: 0, True: 8}
SHELF = 47                                                                   # the upper row of the counter
FIRST = 22                                                                   # the pose of the story with which the loop begins


# ---- the afternoon, the trees, the verge
def crown(T, x, y, a, b, s, seed, ramp='md_youngleaf'):
    e = ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2
    T.put(e <= 1 + .5 * (vn(XX / 1.9, YY / 1.6, 1.0, seed) - .5), ramp, whole(s - .26 * (YY - y + b) + 1.4 * (vn(XX / 2.2, YY / 1.6, 1.0, seed + 1) - .5), 2))


def behind(T, art, u):
    y = YY + u
    stops = ((0, 2.0), (10, 3.0), (18, 5.0), (26, 6.4), (34, 7.5)) if art else ((0, 0), (12, 0), (25, .2), (31, 3.4), (37, 6.0))
    T.put(YY >= 0, 'md_haze', whole(sky_steps(stops, YY), 4))
    clump = vn(XX / 4.4, y / 3.2, 1.0, 9) - .5
    ridge = np.round(np.interp(XX, (0, 9, 20, 30, 42, 63), (31, 33, 36, 34, 31, 29)) + 3.0 * (vn(XX / 3.4, 0 * XX, 1.0, 5) - .5))
    T.put(y >= ridge - 3, 'md_hollowshade', whole(5.8 + .6 * clump, 4))
    T.put(y >= ridge, 'md_youngleaf', whole(np.clip(5.0 - .4 * (y - ridge), 2, 9) + 1.6 * clump, 2))
    T.put(y >= ridge + 6 + 4 * clump, 'md_hollowshade', whole(4.4 + 1.2 * clump, 2))
    T.put(y >= 43 + 3 * clump, 'md_hollowshade', 3.5)
    if art:
        crown(T, 55, 7, 14, 8, 5.6, 31)
        crown(T, 42, 4, 9, 5, 5.0, 33)
        crown(T, 4, 13, 9, 7, 4.8, 35)
        crown(T, 14, 19, 7, 5, 4.4, 37)
    else:
        crown(T, 62, 21, 8, 7, 4.0, 31)


def ground(T, art, u):
    y = YY + u
    T.put(y >= 58, 'md_youngleaf', whole(4.8 + .8 * (vn(XX / 2.6, y / 1.2, 1.0, 21) - .5), 2))
    T.put(y >= 60 + (XX < 30) + np.round(.8 * np.sin(XX / 5.0)), 'md_bank', whole(7.0 + .6 * (vn(XX / 3.0, y / 1.0, 1.0, 23) - .5), 2))
    if art:
        T.put(y >= 66, 'md_limestone', 6.6)
        T.put(y >= 67, 'md_shingle', whole(4.0 + .6 * (vn(XX / 4.0, y / 1.2, 1.0, 25) - .5), 2))


# ---- the stand
WALL = 'md_seaglaze'
LEFT = 40


def stand(T, u):
    T.put(box(LEFT + 1, 29 - u, 63, 62 - u), WALL, 5.8)
    for x in range(LEFT + 1, 64, 4):                                         # upright boards
        T.put(box(x, SHELF - u, x, 61 - u), WALL, 5.0)
    T.put(box(LEFT + 1, 62 - u, 63, 62 - u), WALL, 3.0)
    T.put(box(LEFT + 2, 29 - u, 61, SHELF - 1 - u), 'md_hollowshade', 1.0)   # the dark inside
    T.put(box(LEFT + 2, 29 - u, 61, 29 - u), 'md_hollowshade', .2)
    T.put(box(LEFT, 29 - u, LEFT + 1, 62 - u), WALL, 6.8)                    # the corner post
    T.put(box(LEFT + 1, 29 - u, LEFT + 1, 62 - u), WALL, 5.8)
    for j, (x, s) in enumerate(((41, 6.4), (40, 5.4), (39, 4.8), (38, 4.2))):   # a low roof of shingles
        T.put(box(x - 1, 25 + j - u, 63, 25 + j - u), 'md_chairred', s - .5 * ((XX + 2 * j) % 5 == 0))
    T.put(box(37, 28 - u, 63, 28 - u), 'md_chairred', 2.0)


def shelf(T, u):
    T.put(box(LEFT - 1, SHELF - u, 63, SHELF - u), 'md_honeywood', 7.0)
    T.put(box(LEFT - 1, SHELF + 1 - u, 63, SHELF + 1 - u), 'md_honeywood', 4.0)


def machine(T, u, q):
    """The ice shaver: a round-shouldered enamel head on a column at the back, a spout, and at the side a crank wheel whose grip goes round. The seller hides the wheel while the cup is dressed."""
    c = {'r': ('md_chairred', 4.4), 'R': ('md_chairred', 6.0), 'd': ('md_chairred', 3.0), 'k': ('md_steel', 7.0)}
    T.sprite(['.RRRrr.', 'Rrrrrrd', 'rrrrrdd', 'rrrrrdd', '.kkk.dd', '.....dd', '.....dd', '.....dd', '.....dd', '.....dd', '.....dd', '.dddddd'], 55, SHELF - 1 - u, c)
    if 6 <= q < 14:
        return
    T.sprite(['.kk.', 'k..k', 'k..k', '.kk.'], 51, 40 - u, {'k': ('md_steel', 5.0)})
    T.dot(54, 38 - u, 'md_steel', 7.0)
    if q > 13:                                                               # while it turns, a hand is on the grip
        T.dot(51, 38 - u, 'md_honeywood', 6.0)


# ---- a snowball: a smooth dome of ice on the whole rim of a paper cup that narrows to its foot, seven columns by seven rows
DOME = {1: ['.wwwww.'], 2: ['..ccc..', '.wccww.'], 3: ['..ccc..', '.clccc.', '.wccww.'], 4: ['.ccccc.', 'cclcccc', 'ccccccc', '.wccww.']}
CUP = ['.bbbbB.', '.ppppP.', '..ppP..']
CAP = {'on': ['..www..', '.wwwww.', '.wwwww.'], 'slid': ['...www.', '..wwwww', '...wwww', '....www', '.....vv']}       # the marshmallow, from the row above the dome
SYRUP = {'yellow': ('md_cloth_yellow', 6.0), 'blue': ('md_fountainnoon', 3.4), 'green': ('md_youngleaf', 5.6), 'berry': ('md_wallpink', 2.6)}


def snowball(T, x, foot, kind, ice=4, sunk=4, cap=None):
    """x: the dome's left column; foot: the cup's last row; ice: rows of the heap; sunk: how many rows the syrup has coloured (at the rim it leaves some ice white); cap: the marshmallow, 'on' or 'slid'."""
    ramp, s = SYRUP[kind]
    T.sprite(CUP, x, foot, {'p': ('md_paint_cream', 8.0), 'P': ('md_paint_cream', 6.4), 'b': ('md_cloth_teal', 5.0), 'B': ('md_cloth_teal', 4.0)})
    white = ('md_fencewhite', 9.0)
    for j, row in enumerate(DOME.get(ice, [])):
        T.sprite([row], x, foot - 2 - ice + j, {'w': white, 'c': (ramp, s) if j < sunk else white, 'l': (ramp, s + 2.4) if j < sunk else white})
    if cap:
        T.sprite(CAP[cap], x, foot - 9 + len(CAP[cap]), {'w': ('md_fencewhite', 9.6), 'v': ('md_fencewhite', 8.0)})


# ---- people, 11 pixels to the metre. All are drawn looking to the right on a sheet of their own
def person(**k):
    s, v = k['s']
    k.update(m=(s, v - .8), n=(s, v - .4), e=('md_hair', 0), S=(s, v - 1.0), t=('md_coral', 6.0), O=(s, v - 2.2))
    k.setdefault('F', (k['f'][0], k['f'][1] - 1.4))
    return k


WHO = {'first': person(s=('md_skincoffee', 5.0), h=('md_hair', .6), H=('md_hair', 2.0), c=('md_cloth_plum', 5.4), C=('md_cloth_plum', 4.4), a=('md_cloth_plum', 6.6), j=('md_denim', 4.4), J=('md_denim', 3.4), f=('md_cloth_white', 7.6)),
       'blue': person(s=('md_skinlight', 5.8), h=('md_straw', 4.4), H=('md_straw', 5.6), b=('md_cloth_teal', 5.0), c=('md_tangerine', 5.4), C=('md_tangerine', 4.4), a=('md_tangerine', 6.4), j=('md_denim', 2.6), J=('md_denim', 1.8), f=('md_cloth_white', 8.0)),
       'green': person(s=('md_skinolive', 5.2), h=('md_hair', 3.0), H=('md_hair', 4.2), c=('md_shirtblue', 5.0), C=('md_shirtblue', 4.0), a=('md_shirtblue', 6.2), j=('md_bank', 5.0), J=('md_bank', 4.0), f=('md_chairred', 5.0)),
       'berry': person(s=('md_skinumber', 5.2), h=('md_hair', .4), H=('md_hair', 1.6), b=('md_coral', 6.0), c=('md_cloth_yellow', 6.4), C=('md_cloth_yellow', 5.2), a=('md_cloth_yellow', 7.4), j=('md_cloth_plum', 3.4), J=('md_cloth_plum', 2.6), f=('md_cloth_white', 7.6)),
       'seller': person(s=('md_skinchestnut', 5.2), h=('md_hair', .8), H=('md_hair', 2.2), b=('md_cloth_yellow', 6.0), c=('md_coral', 5.6), C=('md_coral', 4.6), a=('md_coral', 6.8), j=('md_denim', 3.0), J=('md_denim', 2.0), f=('md_denim', 1.0))}
# heads, eight rows: from the side and from the front; L is the lip, T the row below it, each skin or a colour
SIDE = {'first': ['.hHhh..', 'hhhHhh.', 'hhhsss.', 'hhsses.', '.hsssss', '.ssLLs.', '.ssTss.', '.ssss..'],
        'blue': ['.hhhh..', 'hhHhhh.', 'hhhhss.', 'bhsses.', 'hhsssss', 'h.sLLs.', 'h.sTss.', '..sss..'],
        'green': ['..hhhh.', '.hhHhhh', 'hhhhsh.', 'hhsses.', 'hhsssss', 'hhsLLs.', 'hhsTss.', '.hsss..'],
        'berry': ['.hhhh..', 'hhhsss.', 'hhsses.', '.hsssss', '.ssLLs.', '.ssTss.', '.ssss..'],
        'seller': ['.hhHh..', 'hhhhhh.', 'hhhsss.', 'hhsses.', '.hsssss', '.ssLLs.', '.ssTss.', '..sss..']}
FRONT = {'first': ['.hHhh..', 'hhhHhhh', 'hhsssss', 'hsesses', '.ssnsss', '.ssLLs.', '.ssTUs.', '..sss..'],
         'blue': ['.hhhhh.', 'hhHhhhh', 'hhhhsss', 'hsesses', 'hssnsss', 'hssLLs.', 'hssTUs.', '..sss..'],
         'green': ['..hhhh.', '.hhHhhh', 'hhshhss', 'hsesses', 'hssnsss', '.ssLLs.', '.ssTUs.', '..sss..'],
         'berry': ['.hhhhh.', 'hsssssh', 'hsesses', '.ssnsss', '.ssLLs.', '.ssTUs.', '..sss..'],
         'seller': ['.hhHhh.', 'hhhhhhh', 'hhsssss', 'hsesses', '.ssnsss', '.ssLLs.', '.ssTUs.', '..sss..']}
OVER = {'seller': ['..hHh..', '.hbbh..']}   # what stands above the head: puffs, braids tied up
TRUNK = {'first': 4, 'blue': 4, 'green': 4, 'berry': 3, 'seller': 7}
LEGS = {'first': ['.jjJJ', '.ssSS', '.ffFF'], 'blue': ['.jjJJ', '.ssSS', '.ssSS', '.ffFF'], 'green': ['.jjJJ', '.ssSS', '.ffFF'], 'berry': [], 'seller': []}
BONE = {'first': 2.6, 'blue': 2.7, 'green': 2.6, 'berry': 2.6, 'seller': 3.9}


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 below the way to a hand on the right, -1 above it."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


ARMS = []
class Figure:
    """One person on a sheet of their own, looking right with the back of the head on column 20 and the shoes on row 40; then set down, turned round if need be."""

    def __init__(self, who, front=False, dye=None, mouth='plain', shut=False, legs=None):
        self.who, self.C, self.S = who, dict(WHO[who]), Tones()
        C, S = self.C, self.S
        self.hem = 40 - len(legs if legs is not None else LEGS[who])
        self.top = self.hem - TRUNK[who] + 1
        self.front = front
        skin = C['s']
        dyed = SYRUP[dye] if dye else None
        C['L'] = dyed or C['m']
        C['T'] = C['U'] = skin
        if mouth == 'tongue':
            C['L'], C['T'], C['U'] = C['O'], dyed or C['t'], dyed or C['t']
        if shut:
            C['e'] = skin[0], skin[1] - 2.4
        S.sprite(legs if legs is not None else LEGS[who], 20, 40, C)
        self.a = (23.0, self.top + 1.0)

    def body(self):
        n, wide = TRUNK[self.who], self.who == 'seller'
        for j in range(n):
            row = ('.cccc.' if j == 0 else 'Cccccc') if wide else '.cccc' if j else '.Cccc'
            self.S.sprite([row], 20, self.top + j, self.C)
        head = (FRONT if self.front else SIDE)[self.who]
        self.S.sprite(OVER.get(self.who, []) + head, 20, self.top - 1, self.C)

    def arm(self, dx, dy, side=1, hand=((0, 0), (1, 0))):
        """A short sleeve to the elbow, a bare forearm to the wrist at (dx, dy) from the shoulder, a hand."""
        C, S, a = self.C, self.S, self.a
        wrist = a[0] + dx, a[1] + dy
        e = joint(a, wrist, side, BONE[self.who])
        ARMS.append((self.who, a, e, wrist))
        s = C['s']
        S.put(along(e, wrist, .7 if self.who != 'seller' else .8), *s)
        S.put(along(a, ((a[0] + 2 * e[0]) / 3, (a[1] + 2 * e[1]) / 3), .62 if self.who != 'seller' else .9), *C['a'])
        x, y = int(np.floor(wrist[0] + .5)), int(np.floor(wrist[1] + .5))
        for i, j in hand:
            S.dot(x + i, y + j, *s)

    def bent(self, dx, dy, sleeve, skin):
        """The same arm bent before the chest, set down pixel by pixel (column on the sheet, row of the shirt), well clear of the hips; the wrist at (dx, dy) from the shoulder."""
        a = 22.4, self.top + .5
        wrist = a[0] + dx, a[1] + dy
        ARMS.append((self.who, a, joint(a, wrist, 1, BONE[self.who]), wrist))
        for cells, ink in ((sleeve, 'C'), (skin, 's')):
            for i, j in cells:
                self.S.dot(i, self.top + j, *self.C[ink])

    def hold(self, up=0):
        """A cup held before the chest, or `up` rows higher to eat: the forearm leaves the shirt at its second row and rises to the cup."""
        self.bent(4.2, .5 - up, ((22, 1), (22, 2), (23, 2)), ((24, 1), (25, 1 - up), (26, 1 - up), (27, 1 - up), (27, -up)))

    def set(self, T, x, y, turn=False):
        """Down on the picture with the left edge of the head on column x and the shoes on row y."""
        S = self.S
        for v, h in zip(*np.nonzero(S.step >= 0)):
            T.dot(x + (26 - h if turn else h - 20), y + v - 40, S.names[S.name[v, h]], S.step[v, h])


# ---- the story, by its pose: 0 is the empty cup under the shaver
GRIP = ((51, 38), (51, 37), (52, 39), (51, 40))                              # where the hand is on the crank wheel, a quarter turn a pose
ICE = {0: 0, 1: 1, 2: 2, 3: 2, 4: 3, 5: 4}
FLAKES = {1: ((55, 41), (58, 40)), 2: ((55, 40), (59, 40)), 3: ((56, 40), (60, 41)), 4: ((55, 40), (60, 40))}   # loose, never one above the middle
SUNK = {7: 1, 8: 2, 9: 3, 10: 4, 11: 4, 12: 4, 13: 4}                                   # rows of ice in the cup
SHOWS = {'blue': (18, 27), 'green': (19, 27), 'berry': (20, 27), 'first': (22, 25), 'seller': (24, 28)}      # from and until when each one shows a tongue
TASTES = {'blue': (4, 5), 'green': (8, 9), 'berry': (12, 13)}                # and when they eat


def shows(who, q):
    a, b = SHOWS[who]
    return a <= q < b


def friend(T, who, x, y, q, legs=None, turn=False):
    """One of those who have been served: holds the cup before the chest, eats from it, or turns to us with the tongue out."""
    out, eats = shows(who, q), q in TASTES[who]
    f = Figure(who, out, who, 'tongue' if out else 'lips', shut=eats, legs=legs)
    up = int(eats)
    f.body()
    f.hold(up)
    if who == 'berry':                                                       # her two puffs, each with its tie
        for i, j, c in ((-1, 0, 'h'), (-1, 1, 'h'), (-2, 0, 'h'), (-2, 1, 'h'), (-2, 2, 'h'), (0, 1, 'b'), (7, 0, 'h'), (7, 1, 'h'), (8, 0, 'h'), (8, 1, 'h'), (8, 2, 'h'), (6, 1, 'b')):
            if out or i < 6:
                f.S.dot(20 + i, f.top - 7 + j, *f.C[c])
    f.set(T, x, y, turn)
    top = y - 40 + f.top
    snowball(T, x - 7 if turn else x + 7, top + 2 - up, who)
    T.dot(x - 2 if turn else x + 8, top + 1 - up, *f.C['s'])                 # a finger lies on the cup


def scene(p, art):
    q, u = (p + FIRST) % BEATS, UP[art]
    T = Tones()
    behind(T, art, u)
    ground(T, art, u)
    stand(T, u)
    machine(T, u, q)
    inside(T, q, u)
    shelf(T, u)
    if q in (15, 30):                                                        # over the edge of the counter, from hand to hand
        handed(T, q, 37, SHELF + 2 - u)
        for x, y in ((42, 46), (41, 47), (42, 47)):
            T.dot(x, y - u, *WHO['seller']['s'])
    first(T, q, u)
    friend(T, 'blue', 15, 60 - u, q)
    friend(T, 'green', 0, 61 - u, q)
    rider(T, q, u)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def rider(T, q, u):
    """She has parked before the stand, facing the others. The wheelchair from the side: seat, back with its push handle, the large wheel under it, a small one in front, a footrest."""
    x, y, c = 51, 63 - u, WHO['berry']
    k = {'k': ('md_denim', .8), 'w': (WALL, 7.8), 'b': ('md_steel', 4.0)}
    T.sprite(['.kk', 'b..', 'b..', 'b..', 'b..'], x + 7, y - 4, k)
    friend(T, 'berry', x, y - 3, q, ['jjjj.'], True)
    T.sprite(['.kk', '.kk'], x, y, k)
    T.sprite(['jjjjj', 'ss.bb', 'ff.b.'], x, y - 1, {**c, 'b': k['b']})
    T.sprite(['bb'], x - 1, y, k)
    T.sprite(['..kkk..', '.kwwwk.', 'kwwwwwk', 'kwwbwwk', 'kwwwwwk', '.kwwwk.', '..kkk..'], x + 5, y, k)


def first(T, q, u):
    """The one who has the custard: waits on the box, reaches up, eats, shows, eats up, hands the cup back."""
    x, y = 30, 58 - u - (q in (3, 9, 10))                                    # on tiptoe to see better
    T.sprite(['LLLLLLL', 'ooOOOoo', 'ooooooo'], 29, 61 - u, {'L': ('md_honeywood', 6.4), 'o': ('md_honeywood', 4.4), 'O': ('md_honeywood', 3.0)})
    out = shows('first', q)
    sad = q in (25, 26)
    f = Figure('first', out or sad, None, 'tongue' if out else 'plain', shut=sad or q in (17, 27, 28))
    top = y - 40 + f.top
    f.body()
    if sad:                                                                  # the corners of the mouth go down
        for i in (22, 25):
            f.S.dot(i, f.top - 2, *f.C['m'])
    if q in (15, 30):                                                        # hand to hand, on tiptoe
        y -= 1
        f.arm(4.3, -2.9, hand=((0, 0), (1, 0)))
    elif q == 14:
        f.arm(3.8, -2.0, hand=((0, 0), (1, 0), (0, -1)))
    elif 16 <= q < 30:
        up = int(q in (17, 27, 28))
        f.hold(up)
    else:                                                                    # nothing yet: the arm folded across the chest
        f.bent(.9, .6, ((21, 1), (21, 2), (22, 2), (23, 2)), ((23, 1), (24, 1)))
    f.set(T, x, y)
    if 16 <= q < 30:
        left = 4 if q < 27 else {27: 3, 28: 2, 29: 0}[q]
        snowball(T, x + 7, top + 2 - up, 'yellow', left, cap='slid' if q < 27 else None)
        T.dot(x + 8, top + 1 - up, *f.C['s'])


BOTTLE = ['ttt', 'yyY', 'yyY', '.p.', '.y.']
SPOON = {'full': ['.www..', 'wwwww.', 'kkkkkk'], 'empty': ['kk...', '.kk..']}


def handed(T, q, x, foot):
    """The cup between two people: full on its way down to him, empty on its way back."""
    ice = 4 if q < 20 else 0
    snowball(T, x, foot, 'yellow', ice, cap='slid' if ice else None)


def inside(T, q, u):
    """The seller behind the counter, the cup on its way from the shaver to the end of the shelf."""
    foot = SHELF - 1 - u
    grip = GRIP[q % 4]
    if q < 6:                                                                # at the shaver
        f = Figure('seller')
        f.body()
        x = 42
        f.arm(grip[0] - .5 - (x + 3), grip[1] - (foot + u - 40 + f.a[1]), hand=((0, 0), (1, 0), (1, 1)))
        f.set(T, x, foot)
        snowball(T, 54, foot, 'yellow', ICE[q], 0)
        for i, j in FLAKES.get(q, ()):                                       # the shavings fall
            T.dot(i, j - u, 'md_fencewhite', 8.4)
    elif q < 14:                                                             # before the cup: syrup, then the spoon
        x = 51
        f = Figure('seller')
        f.body()
        tool = q in (7, 8, 9, 10) and 'bottle' or q in (11, 12) and 'spoon'
        hy = {'bottle': -3.6, 'spoon': -1.4 if q == 11 else -2.6}.get(tool, 4.0)
        hx = 6.0 if tool else 6.2
        f.arm(hx, hy, hand=((0, 0), (1, 0), (0, 1)))
        snowball(T, 42, foot, 'yellow', 4, SUNK.get(q, 0), 'on' if q == 12 else 'slid' if q == 13 else None)
        if tool == 'bottle':
            T.sprite(BOTTLE if q > 7 else BOTTLE[:4], 44, foot - 7 - (q == 7), {'y': ('md_cloth_yellow', 6.4), 'Y': ('md_cloth_yellow', 5.0), 'p': ('md_paint_cream', 8.0), 't': ('md_cloth_teal', 5.0)})
        elif tool:                                                           # a heaped spoon, then the empty one tipped away
            T.sprite(SPOON['full' if q == 11 else 'empty'], 42 if q == 11 else 46, foot - 8 + (q == 11), {'w': ('md_fencewhite', 9.6), 'k': ('md_steel', 7.6)})
        f.set(T, x, foot, True)
    else:                                                                    # at the end of the shelf
        x = 43
        f = Figure('seller', True, 'blue', 'tongue') if shows('seller', q) else Figure('seller')       # the secret: nobody sees it before
        f.body()
        if q in (14, 15, 30, 31):
            low = q in (15, 30)
            f.arm(5.0, 5.4 if low else 3.8, hand=((0, 0), (1, 0)))
            if not low:
                handed(T, q, 37, foot)
        else:
            f.arm(3.4, 4.6, hand=((0, 0), (1, 0)))
        f.set(T, x, foot, True)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the first snowball')


if __name__ == '__main__':
    skies = {'the deep haze': [(y, pk.shade('md_haze', s)) for y, s in ((0, 0), (24, .25))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
