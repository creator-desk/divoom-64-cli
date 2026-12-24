"""murray-red-gums: a small wooden paddle steamer rounds a bend of the Murray under ochre cliffs and huge old river red gums at evening; Australia, held for 2029, on a 64x64 LED panel.

The picture. We sit on a low bank and look east over a slow brown green river. The sun is low behind our right shoulder: it lights the cliffs across the water honey and ochre, while the trees on our own bank already throw their shade over the foot of them. At the left, a little way
off, stands one enormous old river red gum, its bark shed in patches of grey, cream and rust, a hollow in its trunk, its roots in the bank and a limb out over the water. Smaller gums stand far off below the cliffs. At the right a wooded point hides the bend. In front of us is a small camp:
a low tent, two people on folding chairs, a kettle over a little fire in a ring of stones. Three pelicans float in the slack water.

The story, once a loop (48 frames at 200 ms, on a three-frame beat, 32 poses). The steamer comes out from behind the point and lets go one soft puff; the campers wave. Its wash spreads out behind it, reaches the pelicans one after another and lifts them. The last of them is asleep with its
bill along its back. It wakes, stretches its bill wide and glares after the boat. The same wash runs up the mud round a camper's bare feet, and the camper lifts them, dripping, too late; the other one laughs. The steamer goes behind the great trunk. The pelican's head sinks and it has just gone back
to sleep when the next steamer comes round the bend.

How the loop closes. Two steamers built alike follow each other 96 columns apart, 32 steps of three: when the loop begins again the second stands exactly where the first stood. Both come and go behind the point and the trunk. The wash is a function of the time since a paddle wheel passed each column, and each
billow of smoke of the time since it left the funnel, so neither has a seam. The slow strokes on the water repeat every 32 columns and drift 32 columns a loop.

The face. The clock and date have deep blue evening sky opposite the sun. The cliffs are lower there and climb only at the right of the date, the trunk keeps to the left edge, and the smoke stays below row 28. The art brings the cliffs up to about twice that height and the crown across the top.

Facts, from written sources. Wooden side-wheel steamers of the river were about 22 to 40 m long, flat bottomed and broad, with two decks. The cliffs of the lower river stand 30 to 40 m above it, in ochre and pale beds. River red gums are often 20 m tall and can pass 45 m; the largest trunks are more than
3 m through; their bark is smooth, white to grey with pink, cream and brown patches, and rough at the foot. They drop limbs without warning, so the tent stands clear of the crown. The boat, the bend and the cliff's outline are invented; no real vessel or lookout is shown.

Scale. Our eye is about 4 m above the water. The steamer is 40 columns in the art and 36 on the face, about 25 m, so 1.6 and 1.4 px a metre. The cliffs are 27 rows in the art, about 25 m on a slightly farther line, and 12 to 23 rows on the face. The far gums are 10 to 17 rows in the art, 10 to 17 m. The trunk is 12 columns, about 2.8 m, at 4 to 5 px a metre. The
campers sit nearer, 14 rows for 1.3 m, so 10 px a metre; heads are drawn a little large. The pelicans are 9, 11 and 14 columns, each about 1.7 m at its own distance.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'murray-red-gums'
FRAMES, SPEED = 48, 200
META = {"title": "River Red Gums", "category": "nature",
        "description": "An old wooden paddle steamer rounds a bend of the Murray below ochre cliffs in the last sun. The campers under the river red gums wave, its wash lifts the pelicans one by one, wakes the one that was asleep and wets somebody's feet. "
                       "#australia #river #pixelart"}
# the series' light text pair: here it stands on the deep blue of the evening sky
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- water
    'au_foam': pk.make_ramp(['#5C5A8C', '#9084AC', '#C4AABC', '#EACBC0', '#FCE6CC', '#FFF9EC']),
    # ---- ground
    'au_darkrock': pk.make_ramp(['#121630', '#262A44', '#42465A', '#6C6A72', '#A49688', '#E0CCAA']),
    'au_dolerite': pk.make_ramp(['#181C38', '#30364E', '#525A6C', '#7E8288', '#B2ACA2', '#E8DAC2']),
    'au_ochre': pk.make_ramp(['#3E2440', '#764446', '#B4703C', '#DC9C4C', '#F6CA7E', '#FFEEC0']),
    'au_drygrass': pk.make_ramp(['#3A2C3C', '#6C5442', '#A6854C', '#D4B264', '#F0D690', '#FEF2C8']),
    # ---- plants
    'au_gum': pk.make_ramp(['#1C2636', '#36443E', '#5C6A4C', '#8A9266', '#BEBE8E', '#EEE8C4']),
    'au_gumbark': pk.make_ramp(['#342C4A', '#665468', '#A08482', '#CEB2A0', '#EED8BC', '#FFF6E0']),
    # ---- made things
    'au_timber': pk.make_ramp(['#1E1628', '#3E2C36', '#6A4A40', '#9A7054', '#CAA076', '#F0D4A6']),
    'au_iron': pk.make_ramp(['#1E2438', '#3E485A', '#6C7880', '#9CA4A0', '#CECAB6', '#F8EED2']),
    'au_glass': pk.make_ramp(['#101C36', '#22385A', '#426484', '#749AB0', '#B2CCCE', '#ECF4EA']),
    'au_lamp': pk.make_ramp(['#381A36', '#7A3638', '#C26C34', '#F2A648', '#FFD684', '#FFF5D6']),
    'au_paint_red': pk.make_ramp(['#340E2E', '#6E1A34', '#AC2E34', '#DC5040', '#F69470', '#FFD8B8']),
    'au_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'au_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'au_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'au_paint_rose': pk.make_ramp(['#42204C', '#82406A', '#C06882', '#E896A0', '#FAC4BC', '#FFEADC']),
    'au_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    # ---- living things
    'au_pelican': pk.make_ramp(['#12142C', '#3A3C58', '#787C98', '#B4B4BE', '#E6DED0', '#FFFAEA']),
    'au_pod': pk.make_ramp(['#1E1A2C', '#3E3A34', '#6A6A3A', '#A09244', '#D8BE6C', '#FBEAB0']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'au_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'au_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'au_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'au_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'au_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'au_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'au_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    # ---- new here
    'au_eastglow': pk.make_ramp(['#1E2C5E', '#36467E', '#6E669A', '#BC8A9C', '#F0B690', '#FFE4B4']),
    'au_murray': pk.make_ramp(['#20282E', '#40463C', '#6A694A', '#9E8A58', '#D8B474', '#FFE4AE']),
    'au_rustbark': pk.make_ramp(['#321C34', '#6A3440', '#A65A44', '#D68E62', '#F2C294', '#FFE8CA']),
    'au_steamsmoke': pk.make_ramp(['#4A3E5C', '#75657E', '#A08C94', '#C8B2A8', '#EAD4BC', '#FFF4DE']),
})
FINE = ('au_eastglow', 'au_murray')   # quarter steps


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

    def put_step(self, on, step):
        """New tones under the mask `on`, each pixel keeping its ramp."""
        self.step[on] = np.clip(np.broadcast_to(step, (N, N)), 0, 10)[on]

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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the paddle steamer, bow to the left, in letters. The deck posts and windows stand three columns apart, the length of one step, so that they do not flicker as it moves
BOAT = {
    False: ['............kk......................',
            '............fF......................',
            '............fF......................',
            '.....rrrrrr.fF......................',
            '.....wggggw.fF......................',
            '...rrrrrrrrrrrrrrrrrrrrrrrrrrrrr....',
            '....wgwwgwwwwwqqqqqwwwwgwwgwwgw.....',
            '....wwwwwwwqqbbqbbqbqqwwwwwwwww.....',
            '..dddddddddqqbbqbbqbbqdddddddddddd..',
            '...piiCiipiqbbbbbbbbbqipiiCiipiCip..',
            '...piiciipiqqqqqqqqqqqipiiciipicip..',
            'HHHHHHHHHHHxxxxxxxxxxxHHHHHHHHHHHHH',
            '.hhhhhhhhhhx1230123012xhhhhhhhhhhhh.',
            '..tttttttttt.x.x.x.x.tttttttttttttt.'],
    True: ['.............kk.........................',
           '.............kk.........................',
           '.............fF.........................',
           '.............fF.........................',
           '.....rrrrrrr.fF.........................',
           '.....wgggggw.fF.........................',
           '.....wwwwwww.fF.........................',
           '...rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr...',
           '....wwwwwwwwwwwwwqqqqqwwwwwwwwwwwwww....',
           '....wgwwgwwgwwgqqbbbbbqqwgwwgwwgwwgw....',
           '....wgwwgwwgwwqbbqbbqbbqqgwwgwwgwwgw....',
           '..ddddddddddddqbbqbbqbbqqddddddddddddddd',
           '...piipiiCiipqbbbbbbbbbbbqiipiiCiipiCip.',
           '...piipiiciipqbbbbbbbbbbbqiipiiciipicip.',
           '...piipiiiiipqqqqqqqqqqqqqiipiiiiipiiip.',
           'HHHHHHHHHHHHHxxxxxxxxxxxxxHHHHHHHHHHHHHH',
           '.hhhhhhhhhhhhx12301230123xhhhhhhhhhhhhh.',
           '..ttttttttttttx.x.x.x.x.xttttttttttttt..'],
}
PAINT = {'k': ('au_hair', 1.2), 'f': ('au_darkrock', 1.8), 'F': ('au_darkrock', 4.4), 'C': ('au_skin', 6.0), 'c': ('au_cloth_teal', 5.0), 'r': ('au_paint_cream', 8.6), 'w': ('au_paint_cream', 7.0), 'g': ('au_glass', 1.8), 'd': ('au_paint_cream', 8.0), 'p': ('au_paint_cream', 6.4), 'i': ('au_timber', 1.6),
         'B': ('au_paint_cream', 7.8), 'b': ('au_paint_red', 4.4), 'q': ('au_paint_red', 2.8), 'H': ('au_paint_green', 3.0), 'h': ('au_paint_green', 1.2), 't': ('au_paint_red', 2.6), 'x': ('au_timber', 0.6)}


# ---- the pelicans, afloat, facing left. w white in the light, s in shade, S deeper, K black wing, k black with sheen, W the wing's white panel, b bill, B its lit ridge, o pouch, y the ring round the eye, e eye, x the closed eye
FEATHER = {'w': ('au_pelican', 8.8), 'W': ('au_pelican', 8.2), 's': ('au_pelican', 6.6), 'S': ('au_pelican', 4.8), 'K': ('au_pelican', 0.5), 'k': ('au_pelican', 2.0), 'b': ('au_paint_rose', 6.6), 'B': ('au_paint_rose', 8.6), 'o': ('au_paint_rose', 5.0),
           'y': ('au_paint_yellow', 6.4), 'e': ('au_pelican', 0.0), 'x': ('au_pelican', 3.0)}
FLOCK = {
    'far': ['....ww....',
            '.bbbew....',
            'bbbbww....',
            '.oo.w.....',
            '....wwKKK.',
            '...wwWKKKK',
            '...wwsssS.'],
    'mid': ['......www....',
            '...BByewww...',
            'BBbbbbwwwS...',
            '.bbooowws....',
            '..ooo.wws....',
            '......wwsKKK.',
            '.....wwsWKKKK',
            '....wwwsWWKKk',
            '....wwwwsKKk.',
            '.....wwsssS..'],
    'midback': ['......www....',
                '.....wwweyBB.',
                '.....Swwwbbbb',
                '......wws.oob',
                '......wws..o.',
                '......wwsKKK.',
                '.....wwsWKKKK',
                '....wwwsWWKKk',
                '....wwwwsKKk.',
                '.....wwsssS..'],
    'sleep': ['........wwww......',
              '.......wwxxwBB....',
              '.......wwwwbbbbBBB',
              '.......Swwsoobbbbb',
              '.....wwwSsWKKKKKKK',
              '....wwwwwsWWKKKKK.',
              '....wwwwssWWKKKk..',
              '.....wwsssssSS....'],
    'start': ['........wwww......',
              '.......yywwww.....',
              '..BBBBByewwww...KK',
              '...bbbbbwwww...KKK',
              '..ooooo..wws..KKK.',
              '.ooooo.wwwsWWKKKKK',
              '.....wwwwwsWWKKKK.',
              '....wwwwwssWWKKk..',
              '.....wwsssssSS....'],
    'glare': ['........wwww......',
              '.......kkwwww.....',
              '..BBBBByewwww.....',
              'BBbbbbbbbwwwS.....',
              '..ooooooo.wws.....',
              '....oooo.wwwsKKKK.',
              '......wwwwsWWKKKKK',
              '.....wwwwwsWWKKKK.',
              '.....wwsssssSS....'],
    'huff': ['........wwww......',
             '.......kkwwww.....',
             '.BBBBBByewwww.....',
             'Bbbbbbbb.wwwS.....',
             '.......bo.wws.....',
             '.oooooooowwwsKKKK.',
             '...ooowwwwsWWKKKKK',
             '.....wwwwwsWWKKKK.',
             '.....wwsssssSS....'],
    'drowse': ['........www.......',
               '.......wwwww......',
               '....BBwxxwwww.....',
               '..BBbbbbwwwwS.....',
               '.Bbbboooo.wws.....',
               '...ooooowwwsKKKK..',
               '......wwwsWWKKKKK.',
               '.....wwwwwsWWKKKK.',
               '.....wwsssssSS....'],
}

# ---- the campers, in letters, facing right. h hair, H its lit edge, l brow, s skin, S skin in shade, n nose, e eye, M mouth, m its corner, c shirt, C shirt in shade, d trousers, D in shade, b shoe, k chair frame, K its canvas
HEADS = {
    'aunt': {'on': ['..HHhhh..',
                    '.Hhhhhhh.',
                    'Hhhhsssl.',
                    'hhhhssel.',
                    '.hhssssln',
                    '..Ssssms.',
                    '...SSSS..'],
             'glad': ['..HHhhh..',
                      '.Hhhhhhh.',
                      'Hhhhsssl.',
                      'hhhhssel.',
                      '.hhssssln',
                      '..Sssoms.',
                      '...SSSS..']},
    'uncle': {'on': ['..hhhhh..',
                     '.hhhhhhh.',
                     '.Hhhssss.',
                     '.Hhhsses.',
                     '..Hssssss',
                     '..Hhhhhm.',
                     '...Shhh..'],
              'glad': ['..hhhhh..',
                       '.hhhhhhh.',
                       '.Hhhssss.',
                       '.Hhhsses.',
                       '..Hssssss',
                       '..HhhMhh.',
                       '...Shhh..'],
              'down': ['..hhhhh..',
                       '.hhhhhhh.',
                       '.Hhhhsss.',
                       '.HHhhsss.',
                       '..Hhsses.',
                       '..Hhsssss',
                       '...Shhhh.']},
}
CHAIR = ['...cccc......',
         'k.Ccccccc....',
         'kKCcccccc....',
         'kKCcccccddd..',
         'kKKKddddddd..',
         'kkkkkkkkDdd..',
         '.k....k.Ddd..',
         '.k....k.bbbb.']
STRETCH = ['...cccc..........',
           'k.Ccccccc........',
           'kKCcccccc........',
           'kKCccccccddd.....',
           'kKKKdddddddddd...',
           'kkkkkkkk..Dddds..',
           '.k....k.....DSsf.',
           '.k....k.......fff']
LIFTED = ['...cccc..........',
          'k.Ccccccc.....ff.',
          'kKCcccccc...sssf.',
          'kKCcccdddddddss..',
          'kKKKddddDD.......',
          'kkkkkkkk.........',
          '.k....k..........',
          '.k....k..........']
INK = {
    'aunt': dict(h=('au_hair', 0.8), H=('au_hair', 3.0), l=('au_skin', 4.0), s=('au_skin', 3.5), S=('au_skin', 2.9), n=('au_skin', 4.0), e=('au_hair', 0.0), m=('au_hair', 4.0), o=('au_skin', 2.9),
                 c=('au_cloth_teal', 4.8), C=('au_cloth_teal', 3.0), d=('au_denim', 5.6), D=('au_denim', 4.0), b=('au_cloth_white', 6.0), k=('au_iron', 2.0), K=('au_cloth_plum', 4.0)),
    'uncle': dict(h=('au_hair', 9.2), H=('au_hair', 7.6), s=('au_skin', 7.6), S=('au_skin', 5.8), n=('au_skin', 8.0), e=('au_hair', 0.0), m=('au_skin', 5.0), M=('au_skin', 2.4), f=('au_skin', 8.0),
                  c=('au_cloth_red', 4.8), C=('au_cloth_red', 3.2), d=('au_denim', 3.6), D=('au_denim', 2.4), k=('au_iron', 2.0), K=('au_paint_blue', 4.6)),
}
# ---- the plan of each version. Rows and columns on the panel: hor, the level of our eye; water, the row where the steamer floats
PLAN = {
    True: dict(hor=31, water=41, sky=[(0, 0.8), (8, 2.4), (15, 4.6), (22, 7.0)],
               top=[(0, 21), (13, 19), (17, 17.5), (20, 15), (24, 14.4), (27, 12), (33, 11.4), (36, 9.4), (43, 9), (47, 7.4), (54, 8), (58, 6.4), (64, 6)],
               foot=[(0, 34), (16, 34.4), (32, 35.4), (48, 36.4), (64, 37.6)],
               shade=[(0, 28), (20, 29), (30, 27.6), (40, 29.4), (50, 28), (64, 29)],
               bank=[(0, 47), (10, 48), (18, 49.4), (26, 50.4), (33, 53), (39, 56), (43, 59.2), (46, 61.6), (48, 64)]),
    False: dict(hor=37, water=45, sky=[(0, 0.4), (14, 1.2), (25, 2.2), (29, 4.4), (34, 6.4)],
                top=[(0, 34), (12, 32.6), (16, 32), (20, 30.6), (25, 30.2), (28, 29), (40, 28.6), (46, 28.4), (49, 26.6), (52, 25.4), (55, 22), (59, 20.6), (61, 18.4), (64, 18)],
                foot=[(0, 39), (16, 39.2), (32, 40), (48, 41), (64, 42)],
                shade=[(0, 37), (20, 37), (30, 36), (40, 37.4), (50, 36), (64, 36)],
                bank=[(0, 48), (10, 49), (18, 50), (26, 51), (33, 53.4), (39, 56), (43, 59.2), (46, 61.6), (48, 64)]),
}
# the cliff's buttresses: columns where one ends and the next begins, at unlike distances
RIBS = [-4, 5, 11, 17, 20, 26, 29, 37, 41, 45, 53, 56, 63, 70]
# its beds from the top down: (how deep the bed ends, 0 to 1; ramp; step)
BEDS = [(0.08, 'au_ochre', 7.9), (0.15, 'au_rustbark', 4.6), (0.31, 'au_ochre', 6.7), (0.37, 'au_ochre', 4.2), (0.43, 'au_ochre', 7.4), (0.56, 'au_ochre', 5.7), (0.63, 'au_rustbark', 4.2), (0.82, 'au_ochre', 5.4), (1.2, 'au_ochre', 4.8)]


def sky(T, art):
    P = PLAN[art]
    T.put(YY < 45, 'au_eastglow', whole(sky_steps(P['sky'], YY), 4))
    if art:
        for i, (x, y, a, b) in enumerate([(59, 2.6, 9, 0.8), (54, 4.8, 6, 0.6)]):
            u = (XX - x) / a
            on = np.abs(YY - y) < b * np.sqrt(np.clip(1 - u * u, 0, 1)) * (0.6 + 0.9 * vn(XX / 3.0, 0 * XX, 1.0, 40 + i))
            T.put(on, 'au_eastglow', whole(sky_steps(P['sky'], YY) + 2.4, 4))


def cliffs(T, art):
    """The river cliffs: buttresses of unlike width with runnels between them, crooked beds that break off at the runnels, fans of scree at the foot. The sun is low behind us on the right; the trees on our own bank throw their shade over the foot."""
    P = PLAN[art]
    crest = curve(P['top'], XX + 0.5) + 1.3 * (_hash(np.floor(XX / 2), 0 * XX, 5) - 0.5)
    foot = curve(P['foot'], XX + 0.5)
    on = (YY + 0.5 > crest) & (YY < foot)
    deep = np.clip((YY + 0.5 - crest) / (foot - crest), 0, 1)
    u = XX + 0.5 + 2.6 * (vn(XX / 9.0, YY / 6.0, 1.0, 21) - 0.5) + 0.10 * (YY - foot)
    edges = np.array(RIBS, float)
    k = np.clip(np.searchsorted(edges, u, side='right') - 1, 0, len(edges) - 2)
    wide = edges[k + 1] - edges[k]
    part = (u - edges[k]) / wide
    q = deep + 0.16 * (_hash(k, 0 * k, 8) - 0.5) + 0.05 * (vn(XX / 3.0, 0 * YY, 1.0, 9) - 0.5)
    step = np.zeros((N, N))
    low = -1.0
    for i, (end, ramp, st) in enumerate(BEDS):
        bed = on & (q >= low) & (q < end)
        whole_bed = _hash(k, 0 * k + i, 12) > 0.34                         # a thin bed is missing from some of the buttresses
        step = np.where(bed, st if end - low > 0.1 else np.where(whole_bed, st, 5.8), step)
        T.put(bed & (whole_bed | (ramp == 'au_ochre')), ramp, 5)
        T.put(bed & ~(whole_bed | (ramp == 'au_ochre')), 'au_ochre', 5)
        low = end
    step = step + 1.7 * (part - 0.5) + 0.9 * (vn(XX / 1.6, YY / 3.4, 1.0, 14) - 0.5)
    step = np.where(part * wide < 1.1, step - 2.0, step)                    # the runnel, in its own shade
    small = vn((XX + 0.2 * YY) / 1.4, YY / 7.0, 1.0, 15)                    # thin runnels down the broad faces
    step = np.where((small < 0.20) & (wide > 5) & (deep > 0.12), step - 0.9, step)
    T.put_step(on, step)
    fan = foot - (0.26 * (foot - crest)) * np.clip(1.1 - np.abs(((u - edges[k]) / wide) - 0.1) * 1.5, 0, 1) * (0.5 + 0.9 * _hash(k, 0 * k, 17))
    T.put(on & (YY + 0.5 > fan), 'au_ochre', whole(5.2 + 1.0 * (vn(XX / 2.0, YY / 1.5, 1.0, 18) - 0.5) + 0.7 * (part - 0.5), 2))
    line = curve(P['shade'], XX) + 2.2 * (vn(XX / 2.6, 0 * XX, 1.0, 19) - 0.5)
    T.lift(on & (YY > line), -2.3)
    T.lift(on & (XX < 24), -0.03 * np.clip(24 - XX, 0, 24))
    # dry scrub and small trees along the top
    grow = crest - 1.0 - 1.3 * (vn(XX / 1.7, 0 * XX, 1.0, 23) > 0.55) - 1.0 * (vn(XX / 1.2, 0 * XX, 1.0, 24) > 0.74)
    T.put((YY + 0.5 > grow) & (YY + 0.5 <= crest) & (vn(XX / 3.0, 0 * XX, 1.0, 25) > 0.30), 'au_gum', whole(3.4 + 1.6 * _hash(XX, YY, 26), 2))


def far_trees(T, art):
    """The strip of flat under the cliffs with its gums: 25 to 30 m tall, they show how high the cliffs are."""
    P = PLAN[art]
    foot = curve(P['foot'], XX + 0.5)
    m = foot[0]
    big = 1.0 if art else 0.62
    for x, tall, seed in [(18, 10, 1), (22, 14, 2), (46, 12, 4), (53, 17, 6)]:
        small_gum(T, x, m[min(63, x)], tall * big, seed)
    rim = (YY < foot + 0.6) & (YY > foot - 1.0 - 1.4 * vn(XX / 2.0, 0 * XX, 1.0, 31))
    T.put(rim, 'au_gum', whole(1.6 + 1.8 * _hash(XX, YY, 32), 2))


def small_gum(T, x, foot, tall, seed):
    """A gum far off: a thin pale trunk that forks, and three or four flat clumps of leaves with gaps."""
    fork = foot - 0.45 * tall
    lean = 0.14 * tall * (1 if seed % 2 else -1)
    for (x0, y0), (x1, y1) in (((x, foot), (x + 0.4 * lean, fork)), ((x + 0.4 * lean, fork), (x + 1.6 * lean, foot - 0.85 * tall)), ((x + 0.4 * lean, fork), (x - 1.2 * lean, foot - 0.74 * tall))):
        for px, py in pk.line(x0, y0, x1, y1):
            T.dot(px, py, 'au_gumbark', 5.4)
    for i, (dx, dy, a, b) in enumerate(((1.6, 0.90, 0.24, 0.12), (-1.2, 0.76, 0.20, 0.11), (0.3, 1.0, 0.18, 0.10), (2.4, 0.70, 0.15, 0.09))):
        cx, cy = x + dx * lean, foot - dy * tall
        d = np.hypot((XX - cx) / (a * tall), (YY - cy) / (b * tall)) + 0.7 * (vn(XX / 1.5, YY / 1.5, 1.0, seed * 7 + i) - 0.5)
        T.put(d < 1, 'au_gum', whole(3.4 + 1.5 * (XX - cx) / (a * tall) - 1.0 * (YY - cy) / (b * tall), 2))


LONG = {True: 40, False: 36}                                                # the steamer's length in columns
WHEEL = {True: 18, False: 16}                                              # the column of its paddle wheel
AWAY = 96                                                                   # columns to the next one: 32 poses of three


def bows(p):
    """The bows of the two steamers that can be in sight: this one, and the next, a whole loop behind."""
    return 17 - 3 * p, 17 - 3 * p + AWAY


def since(p, x, art):
    """Poses since a paddle wheel last passed column x (an array)."""
    return (p - (17 + WHEEL[art] - x) / 3.0) % 32


def reach(t):
    """How many rows below the steamer its wash has come after t poses: it comes toward us, so it seems to gather speed."""
    return 1.2 + 0.72 * t + 0.016 * t * t


def river(T, art, p):
    """Slow brown green water: the cliffs' gold lies in it far out, our own bank's shade near us; long level strokes drift one repeat a loop."""
    P = PLAN[art]
    foot = curve(P['foot'], XX + 0.5)
    d = np.maximum(YY - foot, 0)
    far = 64 - P['foot'][0][1]
    base = np.interp(d / far, [0, 0.10, 0.24, 0.42, 1.0], [3.6, 5.0, 5.6, 4.4, 2.7])
    n = pvn((XX + p) * 3 / 32.0, YY * 1.0, 3, 3) - 0.5                      # repeats every 32 columns and drifts 32 in 32 poses, so the loop closes
    st = base + (1.3 - 0.6 * d / far) * n * 2.0
    t = since(p, XX, art)
    row = P['water'] + reach(t)
    on = YY >= foot
    calm = 1 - ease((t - 17) / 8.0)                                         # the wash spends itself
    for back, high in ((0, 1.6), (3.4, 1.0)):                               # the first swell and a smaller one behind it: a lit crest and a dark hollow
        gap = YY - (row - back)
        broken = vn(XX / 3.0 + 9 * back, YY * 1.0, 1.0, 37) > 0.22
        st = st + on * calm * (YY > P['water'] + 1) * (high * broken * (np.abs(gap + 0.5) < 0.62) - 0.6 * high * (np.abs(gap - 0.6) < 0.62))
    T.put(on, 'au_murray', whole(st, 4))
    # churned water behind the wheel, on the steamer's own line
    foam = on & (YY > P['water']) & (YY <= P['water'] + 2) & (t < 9) & (vn(XX / 1.9, YY * 1.0, 1.0, 38) > 0.36 + 0.06 * t)
    foam &= art | (XX < 25) | (XX > 38)                                     # on the face none behind the silver head, where it would be a tuft of hair
    T.put(foam, 'au_foam', whole(6.4 - 0.5 * t, 2))
    return on


def image(T, art, bow):
    """The steamer's image: its own drawing turned over and shortened, in the tones of the river, broken by ripples."""
    rows, w = BOAT[art], PLAN[art]['water']
    tone = {'r': 5.8, 'w': 5.6, 'd': 5.6, 'p': 5.0, 'g': 4.0, 'i': 3.0, 'k': 2.4, 'f': 2.4, 'F': 2.8, 'H': 2.6, 'h': 2.2}
    for r in range(1, int(len(rows) * 0.62)):
        src = rows[max(0, len(rows) - 1 - int(r / 0.62))]
        aside = int(_hash(r, 2, 44) * 3) - 1 if r > 2 else 0
        for i, ch in enumerate(src):
            x, y = bow + i + aside, w + r
            if ch != '.' and 0 <= x < N and y < N and T.name[y, x] == T.index('au_murray') and _hash(np.floor((x + 5 * r) / 4), r, 45) > 0.10 + 0.05 * r:
                red = ch in 'bqt'
                T.dot(x, y, 'au_murray', 2.8 if red else tone.get(ch, 2.0))


def tube(pts, r0, r1, per=6):
    """A thick line through (x, row) points, tapering from radius r0 to r1: for each pixel how far along it lies, how far off its middle and whether it is inside (below 1)."""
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
        d_ = np.hypot(ex, ey) / (r1 + (r0 - r1) * (1 - s) ** 0.8)
        new = d_ < best
        best, along = np.where(new, d_, best), np.where(new, s * run[-1], along)
        off = np.where(new, np.where(ey * -dx + ex * dy >= 0, 1, -1) * d_, off)
    return along, off, best


# ---- the old river red gum on our own bank. left and right: its outline as (row, column); limbs: (points, radius at the root, radius at the tip); leaves: hanging clumps as (column, row, half width, half height)
TREE = {
    True: dict(left=[(0, 1.5), (14, 0.5), (30, -1), (44, -3), (50, -8)], right=[(0, 10.5), (8, 11.6), (14, 12.6), (24, 12.0), (34, 12.6), (42, 14.2), (47, 15.2), (50, 15.4)],
               limbs=[([(9, 11), (15, 6.5), (24, 5), (34, 2.6), (44, 2.4)], 2.6, 0.5), ([(22, 5.4), (28, 1), (31, -3)], 1.2, 0.8), ([(6, 3), (5, -4)], 4.0, 3.0)],
               leaves=[(3, 1, 6, 3.2), (17, 1, 6, 3.0), (25, 8.5, 4.2, 2.6), (30, 1, 6.5, 2.6), (37, 5.6, 4.6, 2.5), (44, 0.6, 6, 2.6), (48, 4.4, 4.2, 2.2), (14, 10.4, 2.6, 2.2)], hollow=(4.6, 24.0)),
    False: dict(left=[(0, -1), (30, -3), (46, -4), (51, -8)], right=[(0, 6.4), (8, 7.4), (14, 7.8), (24, 8.0), (34, 9.4), (42, 11.4), (48, 14.6), (51, 18)],
                limbs=[([(5, 8), (9, 3.6), (17, 2.0), (26, 0.6), (33, -1)], 1.9, 0.6), ([(3, 3), (2, -4)], 3.0, 2.0)],
                leaves=[(2, 0, 5, 2.6), (12, 0.4, 5, 2.0), (12, 6.6, 3.0, 2.4), (22, 0, 6, 1.9), (33, -0.6, 6, 1.8), (57, -0.6, 7, 2.4), (62, 3.6, 4, 2.6)], hollow=(2.8, 26.0)),
}


def bark(T, on, off, seed, base=0.0):
    """Shed bark: large long patches of smooth grey, cream and rust, lit from the right. off: -1 at the shaded edge, 1 at the lit one."""
    a = vn(XX / 2.6, YY / 7.0, 1.0, seed)
    b = vn(XX / 2.0, YY / 5.0, 1.0, seed + 1)
    light = 1.9 * off - 0.5 * off ** 2 + 0.5 * (vn(XX / 1.3, YY / 6.0, 1.0, seed + 2) - 0.5) + base
    T.put(on, 'au_gumbark', whole(4.2 + light, 2))
    T.put(on & (a > 0.57), 'au_gumbark', whole(6.2 + light, 2))
    T.put(on & (b > 0.62), 'au_rustbark', whole(4.8 + light, 2))


def old_gum(T, art):
    P, B = TREE[art], PLAN[art]
    for i, (pts, r0, r1) in enumerate(P['limbs']):
        _, off, near = tube(pts, r0, r1)
        bark(T, near < 1, np.clip(-off, -1, 1) * (0.6 if i == 0 else 0.3), 60 + i, -0.3)
    left, right = curve(P['left'], YY + 0.5), curve(P['right'], YY + 0.5)
    on = (XX + 0.5 > left) & (XX + 0.5 < right) & (YY < curve(B['bank'], XX) + 2)
    mid, half = (left + right) / 2, (right - left) / 2
    off = (XX + 0.5 - mid) / half
    bark(T, on, off, 51)
    foot = curve(B['bank'], XX)
    T.lift(on & (YY > foot - 7 + 4 * vn(XX / 2.0, 0 * XX, 1.0, 55)), -1.0)       # rough old bark that stays on at the foot
    # one hollow, off the middle, taller than wide, with a rolled lip on its lit side
    hx, hy = P['hollow']
    h = np.hypot((XX + 0.25 * (YY - hy) - hx) / 1.45, (YY - hy) / 2.8)
    T.put(on & (h < 1.45) & (XX > hx - 0.5), 'au_gumbark', 7.0)
    T.put(on & (h < 1.45) & (XX <= hx - 0.5), 'au_gumbark', 3.0)
    T.put(on & (h < 1.0), 'au_hair', 1.8)
    for i, (cx, cy, a, b) in enumerate(P['leaves']):
        u, v = (XX - cx) / a, (YY - cy) / b
        rag = 1.0 * (vn(XX / 1.5, YY / 2.4, 1.0, 70 + i) - 0.5)
        m = np.hypot(u, np.where(v > 0, v * 0.75, v)) + rag < 0.95
        m &= shifted(m, 1, 0) | shifted(m, -1, 0) | shifted(m, 0, 1) | shifted(m, 0, -1)      # no leaf by itself in the sky
        T.put(m, 'au_gum', whole(3.0 + 1.3 * u + 0.8 * v + 2.4 * (vn(XX / 1.3, YY / 1.8, 1.0, 80 + i) - 0.5), 2))


ROOTS = {True: [([(12, 43), (13.6, 45), (14, 47), (14, 49)], 1.9, 0.6), ([(9, 45), (11.4, 48), (13, 51)], 1.8, 0.6)],
         False: [([(11, 45), (13, 46.4), (14, 48), (14, 50)], 1.8, 0.6), ([(8, 46), (11, 49), (13, 51)], 1.6, 0.6)]}


def bank(T, art):
    """The near bank: trodden earth and dry grass, a crumbling edge with a dark undercut, and mud where it runs into the water."""
    P = PLAN[art]
    edge = curve(P['bank'], XX + 0.5) + 0.9 * (vn(XX / 1.8, 0 * XX, 1.0, 90) - 0.5)
    on = YY + 0.5 > edge
    T.put(shifted(on, 0, -1) & ~on, 'au_murray', 1.2)
    T.put(on, 'au_drygrass', whole(3.4 + 1.5 * (vn(XX / 5.0, YY / 1.6, 1.0, 91) - 0.5) + 0.02 * (XX - 10), 2))
    T.put(on & (vn(XX / 6.0, YY / 1.5, 1.0, 93) > 0.70), 'au_drygrass', 2.4)
    T.put(on & (YY + 0.5 <= edge + 1), 'au_drygrass', 5.4)
    T.put(on & (XX > 38) & (YY + 0.5 <= edge + 2.2), 'au_ochre', 2.6)


def roots(T, art):
    for i, (pts, r0, r1) in enumerate(ROOTS[art]):
        _, off, near = tube(pts, r0, r1)
        on = near < 1
        T.put(shifted(on, 0, 1) & ~on & (XX < 9), 'au_gumbark', 1.4)        # its shade on the earth; none behind the dark hair
        T.put(on, 'au_gumbark', whole(4.4 + 1.6 * (vn(XX / 1.6, YY / 1.6, 1.0, 58 + i) - 0.5), 2))
        T.put(on & ~shifted(on, 0, 1), 'au_gumbark', whole(6.0 + 2.0 * (vn(XX / 1.8, 0 * XX, 1.0, 59 + i) - 0.5), 2))                   # light along the top


def spit(T, art):
    """The wooded point the river comes round, at the right: reeds and young gums, tall enough to hide a hull, with their dark image in the water."""
    w = PLAN[art]['water']
    dark = (YY > w + 1) & (YY < w + 1 + 5.5 * ease((XX - 54) / 5.0) + 1.5 * vn(XX / 2.0, 0 * XX, 1.0, 97)) & (vn(XX / 3.0, YY * 1.0, 1.0, 99) > 0.18) & (XX > 53 + 2 * _hash(0 * XX, YY, 94)) & T.isa('au_murray')
    T.lift(dark, -1.4)
    lumps = [(64, -11, 5, 5), (59.6, -6.4, 3.6, 4.4), (64, -5, 5, 4), (57.6, -2.4, 3.2, 3.0), (62, -2, 4, 3), (55.0, 0.6, 4.4, 1.8)]
    tops = np.full((N, N), 99.0)
    for i, (x, y, a, b) in enumerate(lumps):
        d = np.hypot((XX - x) / a, (YY - w - y) / b) + 0.8 * (vn(XX / 1.7, YY / 1.7, 1.0, 95 + i) - 0.5)
        tops = np.minimum(tops, np.where(d < 1, YY, 99.0).min(0)[None, :])
    T.put((YY >= tops) & (YY <= w + 1), 'au_gum', 2.4)                      # no gap for a hull to show through
    for i, (x, y, a, b) in enumerate(lumps):
        d = np.hypot((XX - x) / a, (YY - w - y) / b) + 0.8 * (vn(XX / 1.7, YY / 1.7, 1.0, 95 + i) - 0.5)
        T.put((d < 1) & (YY <= w + 1), 'au_gum', whole(2.6 - 1.5 * (YY - w - y) / b + 0.8 * (XX - x) / a + 1.6 * (vn(XX / 1.3, YY / 1.3, 1.0, 105 + i) - 0.5), 2))
    T.put((YY >= w) & (YY <= w + 1) & (XX > 54.6 + 2 * (YY - w)), 'au_pod', whole(2.0 + 1.6 * vn(XX / 1.5, YY, 1.0, 98), 2))


def boat(T, art, bow, turn=0):
    rows = BOAT[art]
    legend = dict(PAINT)
    for i in range(4):                                                      # four paddles in turn: one wet and lit, one in shade
        legend[str(i)] = ('au_timber', (5.2, 3.8, 2.6, 1.4)[(i + turn) % 4])
    return T.sprite(rows, bow, PLAN[art]['water'], legend)


# ---- smoke. The steamer leaves a billow at each pose; each drifts back, climbs a little, widens and thins, and is gone after AGE poses
AGE = 11
PUFF = (28, 29, 30)                                                         # the poses of the one soft puff of steam


def smoke(im, art, p):
    top = PLAN[art]['water'] - len(BOAT[art]) + 1
    fx = 13.5 if art else 12.5
    for a in range(AGE - 1, -1, -1):
        q = (p - a) % 32
        for bow in bows(p - a):
            x = bow + fx + 0.9 * a
            if x > 75:
                continue
            big = q in PUFF
            y = top - 1.0 - (1.05 * a ** 0.8 if art else 0.42 * a ** 0.7) - (1.2 if big and art else 0)
            r = (0.9 + 0.20 * a + 1.0 * big) * (1.0 if art else 0.82)
            d = np.hypot(XX + 0.5 - x, (YY + 0.5 - y) * (1.15 if art else 1.5)) / r + 0.5 * (vn(XX / 1.6, YY / 1.6, 1.0, 120 + q) - 0.5)
            k = np.clip((1.12 - d) / 0.3, 0, 1) * (0.95 if big else 0.72) * (1 - a / AGE) ** 0.6
            if not art:
                k = k * (YY >= 28)
            tone = colours('au_steamsmoke', np.clip((7.6 if big else 3.4) - 2.0 * (YY + 0.5 - y) / r, 0, 10))
            im[:] = im * (1 - k[..., None]) + tone * k[..., None]


# ---- the near things, the same in both versions but for a row or two
SPOT = {
    True: dict(far=(54, 48), mid=(41, 53), big=(46, 63), aunt=(9, 62), uncle=(27, 62), fire=(21, 61)),
    False: dict(far=(54, 50), mid=(41, 55), big=(46, 63), aunt=(9, 62), uncle=(27, 62), fire=(21, 61)),
}
HEAVE = {-1: 1, 0: 2, 1: 2, 2: 1, 3: 0, 4: -1}                               # rows a floating bird is lifted, by poses since the wash reached it


def arrives(art, x, y):
    """The pose at which the wash reaches a place on the water."""
    t = next(t for t in np.arange(0, 32, 0.25) if PLAN[art]['water'] + reach(t) >= y)
    return int(round((t + (17 + WHEEL[art] - x) / 3.0) % 32))


def lifted(art, x, y, p):
    k = (p - arrives(art, x, y) + 4) % 32 - 4
    return HEAVE.get(k, 0), k


def bird(T, rows, x, y, flip=False):
    """A pelican afloat, its image under it: a pale broken patch."""
    w = max(map(len, rows))
    body = rows[-1]
    for i, ch in enumerate(body):
        if ch != '.' and (i + y) % 5 and 0 <= x + i < N:
            for r, s in ((1, 1.6), (2, 5.4), (3, 4.4)):
                if (i * 2 + r) % 7 > (r > 1) * 2:
                    T.dot(x + i, y + r, 'au_murray', s)
    T.sprite([r.ljust(w, '.') for r in rows], x, y, FEATHER, flip)


def pelicans(T, art, p):
    S = SPOT[art]
    x, y = S['far']
    up = 0 <= lifted(art, x + 5, y, p)[1] <= 4
    bird(T, FLOCK['far'], x, y - up)
    x, y = S['mid']
    up, k = lifted(art, x + 8, y, p)
    bird(T, FLOCK['midback' if 2 <= k <= 9 else 'mid'], x, y - up)
    x, y = S['big']
    up, k = lifted(art, x + 10, y, p)
    kind = 'sleep' if k < 1 or k > 13 else 'start' if k < 4 else 'huff' if k in (6, 7) else 'glare' if k < 10 else 'drowse'
    bird(T, FLOCK[kind], x, y - up)


def tent(T):
    """A low ridge tent at the edge of the picture: its open end to us, one side running back."""
    T.put(poly([(5.6, 52), (-1, 63), (-8, 61), (-3, 51.4)]), 'au_paint_blue', 3.0)
    T.put(poly([(5.6, 51.6), (11.4, 63), (-0.4, 63)]), 'au_paint_blue', 4.8)
    T.put(poly([(5.8, 55.4), (8.0, 63), (3.4, 63)]), 'au_paint_blue', 1.0)
    T.put(poly([(5.6, 51.6), (7.0, 51.6), (12.4, 63), (11.0, 63)]), 'au_paint_blue', 6.4)


def fire(T, art, p):
    """A kettle over a small fire in a ring of stones. The flames keep their shape; their light rises and falls once a loop."""
    x, y = SPOT[art]['fire']
    b = 0.5 - 0.5 * np.cos(2 * np.pi * p / 32)
    for i, s in ((0, 4.6), (1, 3.0), (2, 4.0), (3, 5.0), (4, 3.4), (5, 5.4), (6, 4.2)):
        T.dot(x + i, y + (i not in (0, 6)), 'au_dolerite', s)
    for i, j, s in ((1, 0, 3.6), (2, 0, 6.4), (3, 0, 7.6), (4, 0, 6.0), (5, 0, 3.4), (2, -1, 4.6), (3, -1, 6.6), (4, -1, 4.4)):
        T.dot(x + i, y + j, 'au_lamp', s + 0.8 * b)
    T.sprite(['..kkk..', '.k...k.', '..kKk.s', '.kKKKs.', '.kkKKk.', 'ggggggg'], x, y - 2, {'k': ('au_iron', 2.2), 'K': ('au_iron', 5.0), 's': ('au_iron', 3.4), 'g': ('au_iron', 1.6)})


WAVE = {28: 0, 29: 1, 30: 1, 31: 0, 0: 0, 1: 1, 2: 1, 3: 0, 4: 0, 5: 1}      # poses in which the campers wave: arm in, arm out


BONE = 3.5                                                                # half an arm, shoulder to elbow and elbow to the middle of the hand, the same for both campers and in every pose
WAVING = (11.5, -10.5), (12.5, -9.5)                                      # the hand held up, arm in and arm out, clear of the face and of the bird beyond


def elbow(a, b, side):
    """The elbow between shoulder a and hand b for an arm that goes to `side` (1 right, -1 left): below a hand held out, behind one held low; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE + 0.05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(BONE ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def arm(T, x, y, hand, who, long=False):
    """The near arm: a sleeve to the elbow, or down to the wrist when `long`, a forearm two pixels thick and one at the wrist, and a hand of two by two whose middle lies between pixels."""
    (shirt, c), (skin, s), (_, light) = (INK[who][q] for q in 'csn')
    a, b = (x + 7, y - 6), (x + hand[0], y + hand[1])
    pts, path = [a, elbow(a, b, 1), b], []
    for k, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n)), abs(y1 - y0) > abs(x1 - x0), (skin, s) if k and i and not long else (shirt, c - 0.8)) for i in range(n + 1)]
    hx, hy = int(np.floor(b[0])), int(np.floor(b[1]))
    path = [q for q in path if not (0 <= q[0] - hx <= 1 and 0 <= q[1] - hy <= 1)]
    for u, v, steep, (ramp, step) in path[:-1]:                           # the second pixel lies in front of a steep part and under a level one
        T.dot(u + steep, v + (not steep), ramp, step - 0.9)
    for u, v, _, ink in path:
        T.dot(u, v, *ink)
    if not (0 <= u - hx <= 1 or 0 <= v - hy <= 1):                        # a wrist that would touch the hand by a corner only
        T.dot(min(max(u, hx), hx + 1), v, *((shirt, c - 0.8) if long else (skin, s - 0.4)))
    for i in range(4):
        T.dot(hx + i % 2, hy + i // 2, skin, light)


def person(T, who, x, foot, head, body, dx=2, dy=0):
    ink = INK[who]
    T.sprite(body, x, foot, ink)
    T.sprite(HEADS[who][head], x + dx, foot - len(body) + dy, ink)


def camp(T, art, p):
    S = SPOT[art]
    wet = arrives(art, 45, 60)
    k = (p - wet + 8) % 32 - 8                                              # poses since the wash reached the feet
    tent(T)
    x, y = S['aunt']
    person(T, 'aunt', x, y, 'glad' if p in WAVE or 3 <= k <= 11 else 'on', CHAIR, 1)
    if p in WAVE:
        arm(T, x, y, WAVING[WAVE[p]], 'aunt')
    else:
        arm(T, x, y, (10.5, -4.5), 'aunt', long=True)
    fire(T, art, p)
    x, y = S['uncle']
    up = 1 <= k <= 9
    person(T, 'uncle', x, y, 'down' if 0 <= k <= 8 else 'glad' if p in WAVE or 9 <= k <= 12 else 'on', LIFTED if up else STRETCH, 1)
    if 1 <= k <= 5:                                                         # the feet drip
        for dx, dy in ((14, 3 - k % 2), (16, 2 + k % 2)):
            T.dot(x + dx, y - dy, 'au_foam', 7.0)
    if p in WAVE:
        arm(T, x, y, WAVING[1 - WAVE[p]], 'uncle')
    elif not up:
        arm(T, x, y, (12.5, -4.5), 'uncle', long=True)
    else:
        arm(T, x, y, (10.5, -2.5), 'uncle', long=True)


def lap(T, art, p):
    """The wash on the mud: it runs up round the outstretched feet and drains back."""
    k = (p - arrives(art, 45, 60) + 8) % 32 - 8
    up = {-1: 2, 0: 6, 1: 8, 2: 7, 3: 5, 4: 3, 5: 1.4}.get(k, 0)
    if up:
        edge = curve(PLAN[art]['bank'], XX + 0.5 + up)
        on = (YY + 0.5 < edge) & (XX > 37) & (YY > 50) & (T.step >= 0) & ~T.isa('au_murray')
        T.put(on, 'au_murray', whole(3.4 + 1.2 * (vn(XX / 3.0, YY * 1.0, 1.0, 130) - 0.5), 4))
        T.put(on & ~shifted(on, 0, -1), 'au_foam', 6.4)


_STILL = {}


def still(art):
    if art not in _STILL:
        A = Tones()
        sky(A, art)
        cliffs(A, art)
        B = Tones()
        bank(B, art)
        old_gum(B, art)
        roots(B, art)
        _STILL[art] = A, B
    return _STILL[art]


def scene(p, art):
    A, B = still(art)
    T, F = A.copy(), B.copy()
    river(T, art, p)
    far_trees(T, art)
    for bow in bows(p):
        image(T, art, bow)
        boat(T, art, bow, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    smoke(im, art, p)
    G = Tones()
    G.name, G.step, G.names = np.where(T.isa('au_murray'), T.name, -1), T.step.copy(), list(T.names)
    spit(G, art)
    pelicans(G, art, p)
    G.lay(im)
    lap(F, art, p)
    camp(F, art, p)
    F.lay(im)
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1280 0E80 2080 1280 1480 2C80 1480 3780 3780 1980 2E80 6380 1980 7780 8880 1C80 1E80 3780 1F80 1780 2880 2280 3880 5A80 2480 3280 6680 2680 1C80 2C80 2680 2A80 4480 2680 2FD5 3480 2680 5F80 4680 2780 3680 6A80 2980 3580 3A80 2A80 3980 6E80 2C80 2080 3080 2D80 3C80 7280 2D80 5680 9580 3080 3C80 3C80 3080 4080 7680 3180 4380 6880 3380 4380 7A80 3480 3B80 3780 3680 2680 3280 3680 4680 7E80 3681 4480 3E82 3780 AB80 A780 3897 3E7B 3878 3A58 3C9D 5844 3D80 4A80 8280 3E80 2480 4080 3E91 4880 5A91 3F80 5580 7C80 4080 2280 3780 4080 2C80 2E80 4080 4680 3C80 4080 4E80 4281 4580 4A80 3E80 4680 5E80 8680 4680 7880 B480 4980 3480 3880 4980 4680 3680 4980 577D 4583 49C7 5184 87C3 4A80 4F80 4080 4C80 2C80 4280 4C98 4F9B 605B 5080 5480 4180 5280 5A80 6C80 5282 6080 4885 5380 8480 BB80 5480 3880 2C80 5480 5280 3780 5580 5880 4380 5812 59AF 8FAF 58D6 6054 53DB 5980 5C80 7880 5A80 4A80 6080 5A80 5C80 4580 5AB3 3485 4388 5C80 2E80 3D80 5C87 6A80 4C8A 6080 6080 4680 622A 6A80 76D5 6506 6715 5FDD 6580 6580 4880 65FA 54CD 6805 6763 6270 9673 6780 7F80 9E80 6878 7466 52A1 687C 3C84 44D1 6A80 4A80 4080 6A80 6980 4A80 6A81 3484 4086 6E04 7232 608B 6EC4 66E2 99A3 7064 4702 5302 7080 6D80 4C80 7129 639B 6DD2 7380 7880 8180 7389 7E77 599A 7482 7018 6EA0 7580 3E80 3380 768B 447D 4683 7780 7280 4E80 7850 79D3 6810 7869 6B34 99DB 7A80 6080 4480 7ABD 5370 5C47 7C80 4880 9080 7C80 A880 CD80 7E80 1F80 3480 7E80 7680 4F80 7EA4 86F1 625B 826E 7F2E 72A7 827D 6FE0 9A38 8280 5D80 4A80 83F0 6C1D 7496 8480 4980 3680 8480 7A80 5180 8480 8E80 9080 8680 4F80 4480 8765 7442 9385 8880 4780 4280 8980 6C80 4780 8A80 7E80 5380 8B63 7506 9AEC 8C0C 63E9 624D 8D5A 85AA 7CB5 8D88 2482 3482 9080 8480 AC80 9180 8280 5480 92C6 789A 7C30 9380 5480 3980 9480 9780 7980 9572 795F 9AAF 957E 5A80 4184 9680 9880 AB80 9772 7176 6EC0 9780 5088 4388 9810 62A0 5060 9880 7880 4A80 9880 8680 5680 9D80 8E80 B080 9E34 70B5 625B 9E80 8A80 5880 9ED6 7D0A 9AE8 A0BD 84B0 81DA A0DB 7AB0 6F46 A280 5E80 3C80 A32C 6AA5 53B6 A42A 854A 99B5 A47F 6581 3E84 A580 8F80 5C80 A675 5A85 4493 A680 8580 4C80 A78B 7548 5C27 A8B9 81D3 730C A9BA 7CE0 676D AA80 9780 B480 AC29 9106 8AA3 AC2D 7004 4796 AC80 9480 5F80 ADE9 8E52 79A4 B080 5E80 3580 B135 7B4A 5C4D B275 678A 4C95 B280 9080 5280 B28D 870A 9C80 B2C2 8875 6EA6 B2E2 78AD 4D5F B420 A7C0 96A0 B47F 7083 3C88 B480 9A80 6280 B5B4 94AC 7F97 B780 A080 B880 B784 9B7C 9118 B7FD 8697 5F6E B880 3680 3780 BB80 9F80 6680 BB8D 92EA 7267 BDB6 8CCC 67FC BE4F 74B0 5370 BE79 7B7F 4089 BF2D 8371 4E13 BFBC 9FEA 85E7 C080 BE80 C280 C0AB 9AF1 7A87 C280 6C80 3480 C280 A480 6A80 C283 A680 987A C2D5 B7D5 A02A C3AA 8F0D 5CA0 C480 AA80 BC80 C84A 9CA5 710A C87E 8680 4484 C880 A780 5E80 C976 9766 6419 CA17 A9D1 8A45 CA57 817C 5AA7 CA80 4380 3C80 CB5D A525 7D07 CE80 7A80 3980 CE80 B280 BD80 CED8 94FE 5517 D074 B343 9EE1 D07E A1D2 6D03 D27C 917F 4884 D280 C380 B680 D480 7F80 9180 D49D B194 8EC3 D4DF AAD3 75B8 D656 938F 6299 D769 BCE4 A726 D780 BA80 BE80 D791 A162 6098 DA0A B1C2 811B DA80 8980 3E80 DABA A887 68BA DC79 9C81 4C8D DCA8 BAEC 978C DD80 9B80 6E80 DEDA C537 AD46 DFCD AE6C 6DC0 E019 BA5D 8B10 E080 C280 BF80 E279 A87A 588A E2D1 B5C8 7799 E3FE C3A4 9D5B E680 9880 4380 E680 DE80 D080 E743 CEE1 B4C4 E8E6 BF72 81EA E979 B37D 6587 EA80 CB80 C080 EAD9 C691 9064 EB76 CD91 A5BB EBC0 D84A B260 EC80 A280 A780 EE4B D284 C3A2 EE80 B880 8C80 F06C BE79 728A F081 DE76 B984 F280 A680 4880 F280 EC80 DD80 F328 D8ED C66A F580 B280 5780 F662 CA6B 7E93 F665 C4A3 9A7E F853 D358 8E9B F880 BE80 6680 F9C5 DBBA 9F6A FA80 CE80 5980 FA80 EA80 C680 FB80 CE80 C480 FB80 EE80 CE80 FC80 CA80 7580 FF80 D680 8480 FF80 DE80 9880'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(scene(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('au_eastglow', s)) for y, s in PLAN[False]['sky'] if y <= 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
