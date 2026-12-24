"""opal-town: a home cut into the rock at Coober Pedy, South Australia, a miner turning an opal under a lamp and a dog after its glint; Australia, on a 64x64 LED panel.

The picture. A room dug out of a hillside. The far wall shows the beds of the rock side on, pale sandstone, ochre and a rose seam, each of its own thickness and all gently bent, with one small slip across them; the ceiling comes over us in the same beds, broader and darker.
Sets of short bowed marks were left by the tunnelling machine. A hole dug in the wall serves as a shelf for a kettle and jars. A tin-shaded lamp hangs over a table. At the left a square doorway goes out through the thickness of the rock to red ground, pale spoil heaps and a white-hot
sky; its light stops short on the floor. The miner sits at the table in a dusty blue shirt with the sleeves rolled, grey haired, and holds a rough stone. A cattle dog lies on the bare floor, which is cooler than the rug.

The story, once a loop (48 frames at 200 ms, on a three-frame beat). The miner turns the stone; its opal side comes round to the lamp and flashes green, and a green glint slides over the wall. The dog lifts its head, follows the glint with its nose, gets up and puts a paw on it. The stone turns on
to blue, with one spark of orange, and the glint is gone from under the paw. The dog looks at the wall, then up at the miner, who looks back and smiles. It lies down again, and as soon as it is asleep the green comes round once more.

How the loop closes. The stone makes one whole turn a loop, slower while it flashes and quicker past its dull side, so its last pose is one step before its first. The glint is as strong as the green in the stone and pales with it over four poses. The dog goes out and comes back by the same drawings.

The stone. A lump of grey crust with a window of opal on one side, turned about its upright axis: each pixel has a longitude on the stone, and the crust, the opal and its patches of colour are fixed to it. Colour changes over three to five poses. The green is the only green in the room.

The face. The clock and date lie on the shaded ceiling; the lamp's cable runs under the date to the right. The art brings the table, the miner and a taller doorway closer, gives the wall a second shelf and hangs the lamp from the ceiling.

Facts, from written sources (Wikipedia, "Coober Pedy"; outback-australia-travel-secrets.com, "Coober Pedy Underground Homes"). Homes are dug level into the hillsides, the entrance at street level. Tunnelling machines leave a pattern on the walls, and the sandstone has maroon and rose
swirls. For another shelf people dig a hole in the wall. Indoors it stays about the same all year, while January days average 36.7 degrees and can pass 45. The room, the people's things and the view from the door are invented.

Scale. The far wall is about 2.6 m to the turn of the ceiling. The doorway, 20 rows on the face, stands for 2 m, so about 10 px a metre there; the dog, nearer, is 24 px long for about 1 m, the miner's head 12 rows, drawn large as in the library's other small rooms. The stone, 7 to 9 px wide,
stands for 5 cm and is drawn about five times too large, so that its colours can be seen.

New here: the ramps au_creambed, au_ochrebed, au_rosebed, au_hotsky, au_mullock, au_crust, au_opalblue, au_opalfire, au_heeler, au_heelertan, au_silver, au_stubble, au_moleskin, au_dustyblue; the helpers wall, scrapes, lamplight, opal, glint.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'opal-town'
FRAMES, SPEED = 48, 200
META = {"title": "The Opal Town", "category": "creative",
        "description": "A cool home cut into banded rock at Coober Pedy, South Australia. Under a work lamp a miner slowly turns a rough opal that flashes green, then blue, then a spark of orange. The dog tries to catch the green glint on the wall. "
                       "#australia #opal #pixelart"}
# the series' light text pair, for a shaded ceiling
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    'au_dust': pk.make_ramp(['#5A2C44', '#944A48', '#CC7650', '#EEA264', '#FFCF92', '#FFF0CC']),
    'au_redearth': pk.make_ramp(['#341636', '#682838', '#A23E30', '#CE6034', '#EE9250', '#FFCE8E']),
    'au_timber': pk.make_ramp(['#1E1628', '#3E2C36', '#6A4A40', '#9A7054', '#CAA076', '#F0D4A6']),
    'au_iron': pk.make_ramp(['#1E2438', '#3E485A', '#6C7880', '#9CA4A0', '#CECAB6', '#F8EED2']),
    'au_lamp': pk.make_ramp(['#381A36', '#7A3638', '#C26C34', '#F2A648', '#FFD684', '#FFF5D6']),
    'au_opal': pk.make_ramp(['#101A4C', '#14487E', '#128A8E', '#3CC88A', '#A2F0A8', '#F2FFE0']),
    'au_paint_red': pk.make_ramp(['#340E2E', '#6E1A34', '#AC2E34', '#DC5040', '#F69470', '#FFD8B8']),
    'au_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'au_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'au_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'au_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'au_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'au_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'au_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'au_glass': pk.make_ramp(['#101C36', '#22385A', '#426484', '#749AB0', '#B2CCCE', '#ECF4EA']),
    # ---- new here
    'au_creambed': pk.make_ramp(['#2A1A2E', '#725044', '#B08666', '#C8A07A', '#ECCB9C', '#FFEFD0']),       # pale sandstone beds by lamplight
    'au_ochrebed': pk.make_ramp(['#2A162C', '#66342A', '#A25C32', '#CC8A4C', '#EFBE7C', '#FFE8B8']),       # ochre beds
    'au_rosebed': pk.make_ramp(['#28142E', '#5C2438', '#944848', '#BE7468', '#E6AC92', '#FFDEC6']),        # rose and maroon seams
    'au_hotsky': pk.make_ramp(['#5C86AC', '#8CB0C4', '#BCD2D0', '#E6E6D2', '#FFF6DC', '#FFFDF2']),         # white-hot day seen from a dark room
    'au_mullock': pk.make_ramp(['#6E4A54', '#A07468', '#CCA488', '#EACBA8', '#FAE8CA', '#FFFAEA']),        # spoil heaps
    'au_crust': pk.make_ramp(['#1C1626', '#3A303C', '#62545A', '#90807E', '#C2B4A6', '#F0E4CE']),          # the dull side of a rough stone
    'au_heeler': pk.make_ramp(['#15121F', '#2B2A3A', '#4C4E5E', '#787A84', '#AEACA8', '#F2E8D8']),         # a cattle dog: black mask, mottled slate, cream
    'au_heelertan': pk.make_ramp(['#2A1626', '#5C3230', '#965A38', '#C68850', '#E8B880', '#FFE6BE']),      # its cheeks and legs
    'au_stubble': pk.make_ramp(['#2A1A2C', '#54383C', '#7E5E56', '#A88A7A', '#D0B8A4', '#F2E4D4']),
    'au_opalblue': pk.make_ramp(['#0E1444', '#1A2E7E', '#2456B4', '#3E8AD8', '#8CC8F0', '#E4F6FF']),      # the opal's blue
    'au_opalfire': pk.make_ramp(['#4A1830', '#8E2C34', '#D8542E', '#FA8A38', '#FFC078', '#FFF0CC']),      # its spark of orange
    'au_silver': pk.make_ramp(['#1E1A2C', '#403C4C', '#6C6870', '#9C9894', '#CEC8BC', '#FAF4E6']),        # grey hair by lamplight
    'au_moleskin': pk.make_ramp(['#1E1828', '#40363C', '#6E5E52', '#9C8A70', '#CCBA98', '#F2E6C8']),      # work trousers
    'au_dustyblue': pk.make_ramp(['#1E1E36', '#3C4256', '#686C78', '#949088', '#C4B8A0', '#F0E4C8']),    # rock dust on a blue work shirt
})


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
            im[on] = colours(name, whole(self.step, 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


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


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))


# ---- drawn by hand, in letters

HEAD = {                                            # the miner in profile, looking down to the left, lit by the lamp in front
    False: ['....HHHHh..',
            '..HHHHhhhh.',
            '..HHhhhhhhg',
            '..SShhhhhgg',
            '.SSSSshhhgg',
            '.bbSssEEgg.',
            '.SeSssEdgg.',
            'nSSSSssdg..',
            '.SSStttdd..',
            '.mMttttd...',
            '.ttttttd...',
            '..ttt.dd...'],
    True: ['.....HHHHh...',
           '...HHHHhhhhh.',
           '..HHHhhhhhhhg',
           '..HHhhhhhhhgg',
           '..SSShhhhhhgg',
           '.SSSSSshhhhgg',
           '.bbbSSsEEhgg.',
           '.SSeSSsEDEgg.',
           '.SSSSSssEEg..',
           'nSSSSSssdgg..',
           '.SSStsttdd...',
           '.SmMtttttd...',
           '.ttttttttd...',
           '..tttttdd....',
           '...tt.ddd....'],
}
SMILE = {False: {5: '.bbbssEgg..', 6: '.eSSssEdgg.', 8: '.SSSdttdd..', 9: '.mmtttd...'}, True: {6: '.bbbSSsEEhgg.', 7: '.eSSSSsEDEgg.', 10: '.SSSdsttdd...', 11: '.SmmttttD....'}}      # rows that change when the miner looks up and smiles

DOG = {                                             # a stocky cattle dog facing right; its last row stands on the floor
    'sleep': ['.....ggggggg............',
              '...ggGgGggGggggg..k..k..',
              '..dgGggGggGgggggggkkkkg.',
              '.dggGGgggggGgggggkkkdkgg',
              '.dgGggdgggGggggggdkkkdgGG',
              'dddgtttdggggggggdggttttn',
              'ddd.dttttdgddddtttttwww.'],
    'half': ['..................k..k..',
             '..................kkkk..',
             '.....ggggggg.....gkkkkg.',
             '...ggGgGggGggggggkkekgGG',
             '..dgGggGggGggggGggkkgGGn',
             '.dggGGgggggGggggGgttttt.',
             '.dgGggdgggGggggggggtw...',
             'dddgtttdgggggggddtttw...',
             'ddd.dttttdgdddddtttttww.'],
    'up': ['..................k.k....',
           '..................kkkk...',
           '.................gkkkkg..',
           '.................gkkekgGG',
           '................gggkkgGGn',
           '...............ggGgttttt.',
           '.....ggggggg..ggGgggtw...',
           '...ggGgGggGgggggGgggww...',
           '..dgGggGggGggggGgggww....',
           '.dggGGgggggGgggggggww....',
           '.dgGggdgggGggggggdtt.....',
           'dddgtttdggggdddggdtt.....',
           'ddd.dttttdgdd..ddtttttw..'],
    'nose': ['...................k.k...',
             '...................kkk..n',
             '..................gkkkgGG',
             '..................gkekGGg',
             '.................gggkgttt',
             '................ggGgttt..',
             '.....ggggggg...ggGggtw...',
             '...ggGgGggGgggggGgggww...',
             '..dgGggGggGggggGgggww....',
             '.dggGGgggggGgggggggww....',
             '.dgGggdgggGggggggdtt.....',
             'dddgtttdggggdddggdtt.....',
             'ddd.dttttdgdd..ddtttttw..'],
    'sit': ['...................k.k...',
            '...................kkk..n',
            '..................gkkkgGG',
            '..................gkekGGg',
            '.................gggkgttt',
            '................ggGgttt..',
            '.............gggGgggtw...',
            '..........gggGggGggww....',
            '.......gggGggGggGggww....',
            '.....ggGggGgggGggggwt....',
            '....ggGggGggdgggggdtt....',
            '...dgGgttgddd..ggddtt....',
            '...dggttttd.....udtt.....',
            'dd.ddgttttd.....udtt.....',
            '.ddddddttttt....uudttt...'],
    'stand': ['...................k.k......',
              '...................kkkk.....',
              '..................gkkkkg....',
              '..................gkkekgGG..',
              '.................gggkkgGGn..',
              '.................ggGgtttt...',
              '...gggggg....ggggggggtw.....',
              '.dggGggGgggggGgGgggGgww.....',
              'ddgGggGggggGggggGggggww.....',
              'd.ggggGgggggggggggggtt......',
              'd.gGggggddddddddggggdt......',
              'd.tggu..........gudtt.......',
              '.ttduu...........udtt.......',
              '.tt..uu..........udtt.......',
              '.ttt.uuu........uudttt......'],
    'reach': ['...................k.k......',
              '...................kkkk.....',
              '..................gkkkkg....',
              '..................gkkekgGG..',
              '.................gggkkgGGn..',
              '.................ggGgtttt...',
              '...gggggg....ggggggggtw.....',
              '.dggGggGgggggGgGgggGgww.....',
              'ddgGggGggggGggggGggggwt.....',
              'd.ggggGgggggggggggggtttt....',
              'd.gGggggddddddddgggg.dttt...',
              'd.tggu..........gguu...www..',
              '.ttduu...........uu.........',
              '.tt..uu..........uu.........',
              '.ttt.uuu.........uuu........'],
    'paw': ['...................k.k......',
            '...................kkkk.....',
            '..................gkkkkg....',
            '..................gkkekgGG..',
            '.................gggkkgGGn..',
            '.................ggGgtttt...',
            '...gggggg....ggggggggtw.....',
            '.dggGggGgggggGgGgggGgww.....',
            'ddgGggGggggGggggGgggwtttttw.',
            'd.ggggGgggggggggggggtttttwww',
            'd.gGggggddddddddggggd.......',
            'd.tggu..........gguu........',
            '.ttduu...........uu.........',
            '.tt..uu..........uu.........',
            '.ttt.uuu.........uuu........'],
}
DOG['look'] = DOG['nose'][:5] + ['................ggGgttt..'] + DOG['stand'][6:]
FACE = {'H': ('au_silver', 8.2), 'h': ('au_silver', 6.6), 'g': ('au_silver', 4.8), 'S': ('au_skin', 6.6), 's': ('au_skin', 5.6), 'd': ('au_skin', 4.2), 'D': ('au_skin', 3.4), 'E': ('au_skin', 5.0), 'n': ('au_skin', 7.2),
        'b': ('au_silver', 6.0), 'e': ('au_silver', 0.2), 't': ('au_stubble', 5.4), 'm': ('au_skin', 2.6), 'M': ('au_skin', 3.6)}
COAT = {'k': ('au_heeler', 0.6), 'g': ('au_heeler', 4.4), 'G': ('au_heeler', 6.2), 'd': ('au_heeler', 2.6), 't': ('au_heelertan', 5.2), 'w': ('au_heeler', 9.0), 'n': ('au_heeler', 0.0), 'e': ('au_heelertan', 6.2), 'u': ('au_heelertan', 3.0)}
# ---- the plan of each version: rows and columns on the panel

# foot: the wall's lowest row + 1; arch: the end wall's top row at its middle, and how far it falls to the sides; door: left, right, top, bottom of the opening; niche: the hole dug for a shelf; lamp: middle and lowest row of its shade;
# stone: middle and radius; head: corner of the drawing; table: its left end, first and last row of the top; dog: column and row of its feet lying, then standing; glint: its path over the wall at poses 29, 0, 4, 6, 7 and 9
PLAN = {
    False: dict(foot=52, arch=(24.5, 5.5), door=(0, 10, 32, 51), niche=(16, 32, 28, 36), lamp=(40, 31), stone=(41, 44, 3.7, 3.3), head=(47, 29), table=(37, 52, 54), dog=(8, 60, 7, 56), glint=[(20, 41.4), (27.4, 41.8), (30.8, 42), (32.6, 41.6), (33.4, 44.4), (34.4, 49.2)]),
    True: dict(foot=49, arch=(9, 7.5), door=(0, 10, 20, 48), niche=(16, 32, 13, 30), lamp=(39, 21), stone=(40.5, 36, 4.7, 4.2), head=(47, 17), table=(35, 47, 49), dog=(8, 58, 6, 53), glint=[(20, 36), (27.2, 37.2), (30.4, 38.2), (32, 38.4), (32.8, 41.4), (33.4, 46.2)]),
}


# ---- the room

BEDS = [(0, 'au_ochrebed', 0.1), (5, 'au_creambed', 0.8), (10.5, 'au_rosebed', 0.0), (12.5, 'au_creambed', 0.7), (18, 'au_ochrebed', 0.1), (20.5, 'au_rosebed', 0.1), (24, 'au_creambed', 0.8), (28.5, 'au_ochrebed', 0.2), (31.5, 'au_creambed', 0.4),
        (36.5, 'au_rosebed', 0.1), (38.5, 'au_ochrebed', 0.1), (42, 'au_creambed', 0.4), (48, 'au_rosebed', 0.0)]     # (height over the floor in rows, ramp, step added)


def lamplight(art):
    """What the lamp adds at each pixel: a pool under the shade, little above it, where the ceiling stays dark."""
    x, y = PLAN[art]['lamp']
    d = np.hypot((XX - x) / 1.15, YY - y - 6)
    under = 1 / (1 + np.exp(-(YY - y + 0.10 * np.abs(XX - x)) / 2.2))
    return 2.9 * np.exp(-(d / 17.0) ** 2) * (0.22 + 0.78 * under)


def scrapes(art):
    """The cutter's marks: sets of two or three short bows side by side, each set a little askew from the last, none closing to a ring. Returns how dark and how pale they make each pixel."""
    dark, pale = np.zeros((N, N)), np.zeros((N, N))
    for j in range(-1, 6):
        for i in range(-1, 5):
            h = [float(_hash(i, j, s)) for s in range(51, 56)]
            x, y = 17 * i + 8.5 * (j % 2) + 5 * h[0], 12 * j + 4 * h[1] + (4 if art else 0)
            lean = 0.5 * (h[2] - 0.5) + (0.5 if y < PLAN[art]['arch'][0] else 0)
            long = 5.0 + 2.5 * h[3]
            for k in range(2 + int(h[4] > 0.4) if h[2] + h[3] > 0.55 else 0):
                v = YY - y - 0.8 * k
                at = x + 4.6 * k + lean * v - 0.055 * v * v                    # one bow
                on = np.abs(v) < long - 0.7 * k
                end = np.clip((long - np.abs(v)) / 2.5, 0, 1)
                dark = np.maximum(dark, on * (np.round(at) == XX) * end)
                pale = np.maximum(pale, on * (np.round(at) + 1 == XX) * end * (dark == 0))
    return dark, pale


def wall(T, art):
    """Banded rock with the marks of the tunnelling machine. On the wall the beds lie level; from `arch` up the rock curves over us, so there they grow broader, bow with the vault and go into the shade.
    The cutter's bowed marks cross them."""
    P = PLAN[art]
    top, fall = P['arch']
    arch = top + fall * ((XX - 33) / 32.0) ** 2
    up = P['foot'] - YY
    over = np.maximum(arch - YY, 0)
    wave = 1.3 * np.sin(XX / 12.0 + 0.6) + 1.8 * (vn(XX / 10.0, YY / 8.0, 1.0, 4) - 0.5) + 1.6 * (XX > 52 - 0.35 * up)
    high = np.where(over > 0, P['foot'] - arch + 14 * np.log1p(over / 14.0), up) + wave
    on = YY < P['foot']
    light = lamplight(art)
    st = (0.86 if art else 0.92) + 0.86 * light + 0.4 * (vn(XX / 3.4, YY / 1.7, 1.0, 21) - 0.5) * (over == 0) - 0.55 * np.exp(-(np.abs(over - 0.8) / 1.5) ** 2) + np.where(over > 0, (0.40 if art else 0.20) - 0.026 * over, 0)
    dark, pale = scrapes(art)
    st = st - 0.5 * dark + 0.34 * pale
    for i, (lo, name, add) in enumerate(BEDS):
        hi = BEDS[i + 1][0] if i + 1 < len(BEDS) else 99
        T.put(on & (high >= (lo if i else -9)) & (high < hi), name, st + add)


def outside(T, art):
    """The doorway: square headed, cut through thick rock, and beyond it red ground, pale spoil heaps and a white-hot sky."""
    x0, x1, top, low = PLAN[art]['door']
    hole = box(x0, top, x1, low)
    h = low - 10 if art else low - 7                                          # the horizon
    T.put(hole, 'au_hotsky', 3.5 + 4.3 * (YY - top) / (h - top))
    T.put(hole & (YY >= h), 'au_redearth', 5.9 - 0.12 * (YY - h) + 1.0 * (vn(XX / 3.0, YY, 1.0, 3) - 0.5))
    for x, w, t, add in ((11.0, 5.0, 2.0, -0.3), (5.4, 5.6, 4.0, 0.0)) if not art else ((11.0, 5.0, 3.0, -0.3), (5.4, 6.0, 5.4, 0.0)):
        heap = hole & (YY < h) & (h - YY <= np.round(t * np.clip(1.08 - np.abs(XX - x) / w, 0, 1) ** 1.2))
        T.put(heap, 'au_mullock', 5.8 + add - 1.6 * (XX > x + 0.2 * (h - YY)))
    T.put(hole & (XX <= x0 + 1), 'au_creambed', 5.6 - 0.05 * (YY - top))        # the thickness of the wall, lit by the day
    T.put(box(x1 + 1, top - 1, x1 + 2, low), 'au_timber', 3.0)
    T.put(box(x1 + 1, top - 1, x1 + 1, low), 'au_timber', 6.0)
    T.put(box(x0, top - 2, x1 + 2, top - 1), 'au_timber', 3.4)
    T.put(box(x0, top - 1, x1 + 1, top - 1), 'au_timber', 5.4)


def floor(T, art):
    """The swept rock floor: lamplight, and a patch of day that comes in at the door and stops short of the dog."""
    P = PLAN[art]
    x1, f = P['door'][1], P['foot']
    on = YY >= f
    d = np.hypot((XX - P['lamp'][0]) / 1.5, YY - f - 4)
    st = 0.75 + 1.45 * np.exp(-(d / 14.0) ** 2) + 0.7 * (vn(XX / 7.0, YY / 1.5, 1.0, 31) - 0.5)
    T.put(on, 'au_creambed', st)
    T.put(on & (YY == f), 'au_ochrebed', 0.9 + 0.5 * lamplight(art))
    T.put(on & (YY - f < 6) & (XX < x1 + 1 - 1.5 * (YY - f)), 'au_creambed', 6.2 - 0.35 * (YY - f))


def rug(T, art):
    """A woven rug under the table: plain stripes, seen flat on the floor."""
    f = PLAN[art]['foot']
    r = YY - f - 4
    x0 = np.round(35 - 0.8 * r)
    on = (r >= 0) & (r <= 6) & (XX >= x0)
    T.put(on, 'au_cloth_rust', 3.0)
    T.put(on & (r >= 2) & (r <= 3), 'au_ochrebed', 4.6)
    T.put(on & (r == 5), 'au_rosebed', 1.4)
    T.put(on & (XX < x0 + 1), 'au_creambed', 4.4)


def niche(T, art):
    """A hole dug in the wall for a shelf: rounded corners, dark behind, its sill lit; in it a kettle and jars."""
    x0, x1, top, low = PLAN[art]['niche']
    ragged = np.round(0.9 * (_hash(XX, 0 * XX, 62) > 0.6) + 2.2 * np.clip(1 - np.minimum(XX - x0, x1 - XX) / 2.0, 0, 1))
    on = box(x0, top, x1, low) & (YY >= top + ragged)
    lit = 0.45 * lamplight(art)
    T.put(shifted(on, 0, -1) & ~on, 'au_rosebed', 0.3 + lit)                    # the brow over the hole, in its own shade
    T.put(on, 'au_ochrebed', 0.6 + lit)
    T.put(on & ~shifted(on, 0, 2), 'au_rosebed', 0.0 + 0.6 * lit)
    T.put(on & ~shifted(on, 1, 0), 'au_ochrebed', 2.0 + lit)
    shelves = [low] if not art else [top + 9, low]
    for y in shelves:
        T.put(on & (YY == y), 'au_creambed', 3.9 + lit + 0.8 * (vn(XX / 3.0, YY * 1.0, 1.0, 63) - 0.5))
        T.put(shifted(on & (YY == y), 0, 1), 'au_ochrebed', 0.9 + lit)
    K = {'r': ('au_paint_red', 4.2), 'R': ('au_paint_red', 6.0), 'd': ('au_paint_red', 2.6), 'i': ('au_iron', 2.6), 'I': ('au_iron', 6.4), 'y': ('au_paint_yellow', 3.6), 'Y': ('au_paint_yellow', 5.4), 'c': ('au_paint_cream', 4.4), 'C': ('au_paint_cream', 6.4),
         'p': ('au_cloth_plum', 3.4), 'P': ('au_cloth_plum', 5.2), 'b': ('au_glass', 3.6), 'B': ('au_glass', 5.6), 't': ('au_timber', 4.6), 'T': ('au_timber', 6.0)}
    kettle = ['..iii...', '.i...i..', '..ddd...', '.drrRR.R', '.drrrRRr', '.drrrrR.', '.ddrrrr.']
    T.sprite(kettle, x0 + 1, shelves[-1] - 1, K)
    T.sprite(['tT.', 'yYY', 'yyY', 'yyY'], x0 + 10, shelves[-1] - 1, K)
    T.sprite(['.iI', 'pPP', 'ppP'], x0 + 14, shelves[-1] - 1, K)
    if art:
        T.sprite(['iI.', 'cCC', 'ccC', 'ccC', 'ccC'], x0 + 2, shelves[0] - 1, K)
        T.sprite(['tTT', 'bBB', 'bbB'], x0 + 6, shelves[0] - 1, K)
        T.sprite(['..tt.', 'tTTTT', 'tTTTt', '.ttt.'], x0 + 11, shelves[0] - 1, K)


def lamp(T, art):
    x, y = PLAN[art]['lamp']
    if art:
        T.put(box(x, 0, x, y - 5), 'au_timber', 1.0)
    else:
        T.put((YY == np.round(np.interp(XX, [40, 47, 56, 63], [26, 27.2, 26.2, 23]))) & (XX >= 40), 'au_timber', 1.3)
    T.put(box(x, y - 5, x, y - 4), 'au_iron', 3.0)
    for r, w in ((3, 1), (2, 2), (1, 3), (0, 4)) if not art else ((4, 1), (3, 2), (2, 3), (1, 4), (0, 5)):
        T.put(box(x - w, y - r, x + w, y - r), 'au_paint_red', 3.4)
        T.put(box(x - w, y - r, x - w + max(1, w // 2), y - r), 'au_paint_red', 5.2)
    w = 5 if art else 4
    T.put(box(x - w, y, x + w, y), 'au_paint_cream', 7.0)
    T.put(box(x - w + 1, y + 1, x + w - 1, y + 1), 'au_lamp', 9.0)
    T.put(box(x - 1, y + 2, x + 1, y + 2), 'au_lamp', 10)


def table(T, art):
    x0, a, b = PLAN[art]['table']
    below = (YY > b) & (XX >= x0 + 1)
    T.lift(below, -1.5)
    # the miner's legs, a stool and the table's own legs, in the shade
    for x, d in ((56, -0.8), (49, 0)):
        T.put(below & box(x, b, x + 3, 60), 'au_moleskin', 3.2 + d - 0.6 * (XX > x + 1))
        T.put(below & (box(x - 1, 61, x + 3, 62) | box(x - 3, 62, x + 3, 62)), 'au_ochrebed', 2.4 + d)
        T.put(below & box(x - 3, 63, x + 3, 63), 'au_timber', 0.4)
    T.put(below & box(x0 + 3, b, x0 + 4, 62), 'au_timber', 3.6 - 1.2 * (XX > x0 + 3))
    top = (YY >= a) & (YY <= b) & (XX >= x0 + 0.6 * (b - YY))
    glow = np.exp(-(np.abs(XX - PLAN[art]['lamp'][0]) / 13.0) ** 2)
    T.put(top, 'au_timber', 3.7 + 2.1 * glow + 0.6 * (vn(XX / 9.0, YY * 1.0, 1.0, 14) - 0.5))
    T.put(box(x0, b + 1, 63, b + 2), 'au_timber', 2.6)
    T.put(box(x0, b + 1, 63, b + 1), 'au_timber', 5.4 + glow)
    y = a + 1                                       # a small hammer and chips of stone on the table
    T.put(box(52, y, 57, y), 'au_paint_yellow', 3.2)
    T.put(box(58, y - 1, 59, y + 1), 'au_iron', 4.4)
    T.put(box(58, y - 1, 58, y), 'au_iron', 6.0)
    for x, dy in ((44, 1), (48, 0)):
        T.put(box(x, y + dy, x + 1, y + dy), 'au_crust', 2.6)
        T.dot(x + 1, y + dy, 'au_opalblue', 3.0)


# ---- the stone

TURN = [(0, 28), (10, -4), (14, -28), (17, -52), (20, -98), (23, -170), (26, -246), (28, -276), (32, -332)]     # pose, degrees: slowly while it flashes, faster past its dull side; one whole turn a loop


def angle(p):
    return float(np.interp(p, [a for a, _ in TURN], [b for _, b in TURN]))


def opal(T, art, p):
    """The rough stone: a lump of crust with a window of opal on one side, turned about its upright axis. The colour goes with the angle: green, then blue, then one spark of orange."""
    cx, cy, rx, ry = PLAN[art]['stone']
    turn = angle(p)
    t = np.deg2rad(turn)
    rx = rx * (1 + 0.07 * np.cos(2 * t + 0.5))
    ny = (YY - cy) / ry
    u = (XX - cx - 0.3 * np.sin(t)) / (rx * np.sqrt(np.clip(1 - 0.75 * ny ** 2, 0.05, 1)) * (1 + 0.10 * np.sin(3 * ny + t)))
    on = (np.abs(u) < 1) & (np.abs(ny) <= 1.02)
    lon = np.rad2deg(np.arcsin(np.clip(u, -1, 1))) - turn
    lon = (lon + 180) % 360 - 180
    chip = vn(lon / 38.0 + 9, ny * 2.1 + 4, 1.0, 6)
    T.put(on, 'au_crust', 4.0 - 2.4 * ny - 1.0 * u + 3.4 * (chip - 0.5))
    show = on & (np.abs(lon + (8 * np.sin(4 * ny) if art else 7 * ny)) < 50) & (np.abs(ny + 0.05) < 0.74)
    green = ease((p - 26) / 4.0) if p > 16 else 1 - ease((p - 9) / 5.0)
    fleck = vn(lon / 30.0 + 3, ny * 1.7 + 3, 1.0, 17)
    T.put(show, 'au_opalblue', 4.6 - 1.2 * ny + 3.2 * (fleck - 0.5))
    T.put(show & (fleck + 1.1 * green > 0.85), 'au_opal', 5.4 + 1.8 * green - 0.9 * ny + 2.0 * (fleck - 0.5))
    fire = float(ease((p - 13) / 3.0) * (1 - ease((p - 18) / 2.0)))
    if fire > 0.2:
        at = cx + rx * np.sin(np.deg2rad(turn + 14))
        at = at if art else np.floor(at) + 0.5              # on the face the spark is a plain block of four
        spot = on & (np.hypot(XX - at, YY - cy + (0.6 if art else 0.5)) < (1.5 if art else 1.1))
        T.put(spot, 'au_opalfire', 2.6 + 4.6 * fire)
    return on


SKIN = {'S': ('au_skin', 7.0), 's': ('au_skin', 6.0), 'd': ('au_skin', 4.4), 'D': ('au_skin', 3.4)}
GRIP = {                                            # the hands that hold it: the far hand's fingertips over the top, the near hand under it with its thumb in front
    False: [['...sSss...', '..ssdssd..', '..........', '..........', '.......ss.', '......sSSs', '......dsSss', '.......dsSss', '...Ss.sSsSss', '..dsssdssssd', '....dd.dddd.'],
            ['..sSss....', '.ssdssd...', '..........', '..........', '..........', '........ss.', '......sSSss', '........sSss', '..Ss.sS.sSss', '.dsssdssssd', '...dd.dddd..']],
    True: [['....sSSss...', '...sSdSssd..', '...d..d.....', '............', '............', '.........ss..', '.......sSSSs.', '..........SSss', '..........sSSss', '...SS.sSs.sSSss', '..dSssSsssSsssd', '...dssdssssssd', '.....dd.ddddd'],
           ['...sSSss....', '..sSdSssd...', '..d..d......', '............', '............', '............', '.........sss.', '.......sSSSss', '..........sSSss', '..SS.sSs..sSSss', '.dSssSsssSsssd', '..dssdssssssd', '....dd.ddddd'],
           ]}


def shirt(T, on, tone):
    T.put(on, 'au_denim', tone)


def miner(T, art, p):
    """The miner at the table: dusty work shirt, sleeves rolled, both forearms on the table's edge, the stone between the hands."""
    P = PLAN[art]
    hx, hy = P['head']
    if not art:
        body = poly([(48, 54), (48, 45), (50, 41.4), (54, 40), (59, 40.4), (63, 43), (65, 48), (65, 54)])
        far = poly([(50, 43), (51, 48), (46, 47), (46, 43)])
        up, fore = [(58, 44), (57, 48), (54, 51)], [(53, 50.6), (49, 49.6), (46, 47.4)]
    else:
        body = poly([(47, 50), (47, 38), (49, 33.6), (54, 31.6), (60, 32), (65, 35), (67, 41), (67, 50)])
        far = poly([(49, 35), (50, 42), (46, 41), (45, 36)])
        up, fore = [(60, 36), (59, 41), (55.4, 45)], [(54, 44.6), (50, 43), (47, 40)]
    shirt(T, body, 4.6 - 0.13 * (XX - hx) - 0.06 * (YY - hy - 12) + 0.8 * (vn(XX / 3.0, YY / 4.0, 1.0, 41) - 0.5))
    shirt(T, far, 3.0)
    T.put(seg((49, 45), (45, 41.6), 1.3) < 1 if not art else seg((49, 38.4), (45.4, 34), 1.6) < 1, 'au_skin', 4.6)
    dust = body & (vn(XX / 3.5, YY / 3.0, 1.0, 44) > 0.66)
    T.put(dust, 'au_dustyblue', T.step)
    limb = lambda pts, r: np.min([seg(q, w, r) for q, w in zip(pts, pts[1:])], axis=0)      # noqa: E731
    r = 3.0 if art else 2.4
    d = limb(up, r)
    shirt(T, (d < 1.3) & body, 2.6)
    shirt(T, d < 1, 5.0 - 0.9 * ((XX - up[1][0]) / r) - 0.4 * d)
    d = limb(fore, r * 0.62)
    T.put(d < 1, 'au_skin', 6.4 - 1.6 * (YY - np.interp(XX, [q[0] for q in fore[::-1]], [q[1] for q in fore[::-1]])) / r)


def seg(q, w, r):
    """Distance from the line q to w, in radii."""
    (x0, y0), (x1, y1) = q, w
    dx, dy = x1 - x0, y1 - y0
    s = np.clip(((XX - x0) * dx + (YY - y0) * dy) / (dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - x0 - s * dx, YY - y0 - s * dy) / r


def head(T, art, p):
    x, y = PLAN[art]['head']
    rows = list(HEAD[art])
    if 15 <= p <= 23:                               # a look up from the stone at the dog, and a smile
        for j, row in SMILE[art].items():
            rows[j] = row
        if p < 22:
            rows, y = rows + ['......ddd..'], y - 1
    T.sprite(rows, x, y + len(rows) - 1, FACE)
    T.sprite(['...cc', 'cccc.'] if art else ['..cc', 'ccc.'], x + (5 if art else 4), y + len(rows) + 1, {'c': ('au_denim', 6.6)})


def hands(T, art, p):
    cx, cy, rx, ry = PLAN[art]['stone']
    T.sprite(GRIP[art][p in (4, 5, 6, 7, 12, 13, 14, 15, 20, 21, 24, 25, 28, 29)], round(cx) - (5 if art else 4), cy + (8 if art else 6), SKIN)


# ---- the dog and the glint

ACT = {p: 'sleep' for p in range(BEATS)}            # pose by pose: it follows the glint with its nose, gets up, puts a paw on it, looks at the bare wall, then at the miner, and lies down again
ACT.update({0: 'nose', 1: 'nose', 2: 'nose', 3: 'nose', 4: 'nose', 5: 'nose', 6: 'sit', 7: 'stand', 8: 'reach', 9: 'paw', 10: 'paw', 11: 'paw', 12: 'paw', 13: 'reach', 14: 'stand', 15: 'stand', 16: 'look', 17: 'look', 18: 'look', 19: 'look',
            20: 'sit', 21: 'up', 30: 'half', 31: 'up'})
LYING = ('sleep', 'half', 'up', 'nose')


def dog(T, art, p):
    kind = ACT[p]
    x, y, xs, ys = PLAN[art]['dog']
    if kind not in LYING:
        x, y = (xs, ys) if kind != 'sit' else (x, (y + ys + 1) // 2)
    rows = DOG[kind]
    w = 24
    T.lift((np.hypot((XX - x - w / 2) / (w / 2 + 1), (YY - y) / 1.6) < 1) & (YY >= y), -0.9)
    T.sprite(rows, x, y, COAT)


GLOW = {29: 0.25, 30: 0.6, 31: 0.9, 11: 0.9, 12: 0.6, 13: 0.3, 14: 0.12}        # how strong the glint is; full from pose 0 to 10


def glint(im, art, p, rock, coat):
    """The green fleck the stone throws on the wall: it slides as the stone turns, falls on the paw that catches it, and pales as the green goes."""
    g = GLOW.get(p, 1.0 if p < 11 else 0.0)
    if g:
        path = PLAN[art]['glint']
        x, y = (np.interp(p if p < 20 else p - BEATS, [-3, 0, 4, 6, 7, 9], [q[i] for q in path]) for i in (0, 1))
        d = np.hypot((XX - x) / 2.5, (YY - y - 0.25 * (XX - x)) / 1.35)
        k = (g * np.clip(1.35 - d, 0, 0.85) / 0.85 * 0.85)[..., None]
        k = k * (rock | (ACT[p] == 'paw') & coat & (XX >= PLAN[art]['dog'][2] + 24))[..., None]
        im[:] = im * (1 - k) + np.array([92, 224, 150.0]) * k


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        wall(T, art)
        floor(T, art)
        outside(T, art)
        niche(T, art)
        rug(T, art)
        lamp(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    T = still(art).copy()
    miner(T, art, p)
    head(T, art, p)
    table(T, art)
    opal(T, art, p)
    hands(T, art, p)
    dog(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    glint(im, art, p, T.isa('au_creambed', 'au_ochrebed', 'au_rosebed'), T.isa('au_heeler', 'au_heelertan'))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'glint')


if __name__ == '__main__':
    ceiling = {'ceiling': [(y, pk.shade('au_creambed', s)) for y, s in ((0, 1.4), (25, 2.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=ceiling)
    pk.finish(problems, code)
