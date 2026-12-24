"""sweet-maker: a small sweet shop's counter by day, where a maker presses pink rice cakes round red bean paste and wraps each in a salted cherry leaf; Japan, on a 64x64 LED panel.

The picture. We stand in front of the counter. The maker is behind it, seen from the waist up, in a plain apron with rolled sleeves and a headscarf; the hands are the subject and are drawn a little large, as they are nearer to us.
A dark timber wall with plain boxes and jars stands behind. At the right a sliding door is pushed open on cool spring daylight: a cherry branch, a house over the way, a strip of paving. The light falls across the counter from there and
fades toward the dim far corner, where an iron kettle steams on a small ring. In the doorway stand a grown-up and, chin at the counter's end, a child, well away from the ring.

The sweet. Sakura-mochi as Kansai makes it: domyoji-ko, glutinous rice steamed, dried and coarsely ground, is tinted pink and steamed, so its surface is grainy. A lump is flattened on a wet palm, a ball of bean paste is laid in, the rice is closed
round it and rolled, and a salt-pickled cherry leaf goes round, its veins to the outside.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The maker holds the finished sweet, then sets it on the tray as the fourth. A gust brings petals in at the door and one lands on the child's nose. Everybody laughs,
and the maker takes the fourth sweet up again and gives it to the child, who eats it bite by bite. Meanwhile the hands fetch rice from the tub, press it, lay the bean paste in, close it, roll it and wrap it in a leaf.

How the loop closes. The tray holds three sweets, then four, then three: the one put down is the one given away. The child's is eaten before the next is wrapped, and the next one is the finished sweet of the first frame. The petal falls from the
child's nose down past the counter; the others sink behind the counter. The tub, the bean paste and the leaves do not show the small helping taken from them. The steam goes round once.

The hands. `BOTH` holds a drawing of both hands together for each stage of the work, `REST`, `GRIP` and `OFFER` one hand alone; `arm` joins each to a sleeve in every pose.

The face. The same scene lower down, with a smaller drawing of the maker's head: it starts at row 28, so that the clock and the date have plain dark boards. The door's paper panel is pushed farther aside there. Nothing changes above row 28 between
columns 10 and 54.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sweet-maker'
FRAMES, SPEED = 48, 200
META = {"title": "The Sweet Maker", "category": "creative",
        "description": "In a small sweet shop in Japan a maker presses pink rice around red bean paste and wraps it in a salted cherry leaf. The kettle steams, petals blow in at the door, and a child is given the finished sweet. "
                       "#japan #sakuramochi #pixelart"}
# the series' text pairs: dark for pearl, day, dawn, mist and snow skies; light for dusk, night, dark sea and lamplit rooms
TEXT = ('#0B1A46', '#4C0C2C')
TEXT_LIGHT = ('#FFF7EC', '#FFDB96')

pk.register_ramps({
    # clear spring blue (1-4), pale at the horizon (7-9)
    'jp_day': pk.make_ramp(['#34669E', '#6098C6', '#90BCD8', '#BCD8DE', '#E2E5D8', '#FBF4E2']),
    # someiyoshino: violet shade (0-2), lilac (3-5), pale pink (6-8), nearly white (10)
    'jp_sakura': pk.make_ramp(['#4E4468', '#7A6A92', '#A690B0', '#D0B2C4', '#F0D4D8', '#FFF1EC']),
    'jp_cherrybark': pk.make_ramp(['#1A1626', '#332838', '#55424A', '#7E665F', '#AC9082', '#DAC4B0']),
    # young leaves: copper (2-4) to fresh green (6-10)
    'jp_youngleaf': pk.make_ramp(['#382A30', '#6E4838', '#A06E46', '#B2A254', '#CED47E', '#F2F6C0']),
    # a cherry leaf in salt
    'jp_saltleaf': pk.make_ramp(['#14241E', '#26402C', '#42602F', '#6C823E', '#9CA660', '#D0D09A']),
    'jp_paving': pk.make_ramp(['#282A3E', '#4A4C60', '#74747E', '#A09C98', '#CAC2B2', '#EEE6D2']),
    # white plaster: violet (0-2), lilac shade (3-5), pearl (6), cream in the light (8-10)
    'jp_plaster': pk.make_ramp(['#4C5078', '#7A7CA2', '#A8A4BE', '#D4C8CC', '#F5E7D6', '#FFF9EA']),
    # grey roof tiles
    'jp_tile': pk.make_ramp(['#182034', '#2E3A50', '#4E5C70', '#76838E', '#A6AEB0', '#D8D8CE']),
    # dark inn wood
    'jp_timber': pk.make_ramp(['#160F1E', '#2E2028', '#4E3632', '#785442', '#A87E5E', '#DCB88E']),
    # pale counter wood, bamboo
    'jp_wood': pk.make_ramp(['#3A2230', '#704840', '#A87652', '#D4A470', '#F0CC98', '#FFEECA']),
    'jp_lamp': pk.make_ramp(['#3E1E3C', '#823A3C', '#D07434', '#FAB048', '#FFDC88', '#FFF8DC']),
    'jp_steel': pk.make_ramp(['#1A2640', '#384A64', '#627890', '#94A6B0', '#C8D0CC', '#F4F0DE']),
    'jp_steam': pk.make_ramp(['#4C5672', '#7E889E', '#AEB2BE', '#D4D0D0', '#F0E8DE', '#FFFBF2']),
    'jp_paint_cream': pk.make_ramp(['#4C4464', '#867A90', '#C0AE9E', '#EAD6B0', '#FDEECA', '#FFFBE8']),
    'jp_mochi': pk.make_ramp(['#6A3458', '#A45A7A', '#D48A9E', '#F0B4BA', '#FCD8D4', '#FFF4EE']),
    'jp_bean': pk.make_ramp(['#1E0C1C', '#421A28', '#6E3034', '#9C5248', '#C88468', '#F0C09C']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'jp_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'jp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B2A49C', '#ECE6E0']),
    'jp_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'jp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'jp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'jp_cloth_blue': pk.make_ramp(['#141A46', '#22356E', '#345A9C', '#6088BE', '#9CB8D6', '#E2ECEE']),
    'jp_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'jp_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
FINE = ('jp_day', 'jp_steam')          # quarter steps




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


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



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


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))
# ---- the plan of each version

# back, lip: rows of the counter's far and near edges; head: the first row of the maker's scarf; hands: the row of the hands' middle
PLAN = {True: dict(back=42, lip=60, head=6, hands=37, near=57, child=45, grown=13),
        False: dict(back=52, lip=62, head=28, hands=47, near=61, child=55, grown=29)}
DOOR = 48                                                 # the first column of daylight
END = 47                                                  # the counter's last column
MID = 24                                                  # the maker's middle column


# ---- the shop

def wall(T, art):
    """Dark boards standing side by side, warm and dim at the far corner and a little lighter toward the door."""
    near = np.clip(XX / 46.0, 0, 1)
    s = 2.7 + 1.0 * near ** 1.5
    T.put(YY >= 0, 'jp_timber', whole(s, 2))
    for i, x in enumerate((5, 13, 22, 30, 39)):
        T.lift(box(x, 0, x, 63), -0.7)
    b = PLAN[art]['back']
    T.lift(box(0, b - 6, DOOR, b), -0.5)


# boxes and jars on a shelf, drawn by hand. b, B, d box paper light, shaded, lid; c, C a clay jar; g, G a glass jar with something pale in it; w lid
WARES = {'boxes': ['.......ddddd..',
                   'dddddd.bbbbB..',
                   'bbbbbBdddddddd',
                   'bbbbbBbbbbbbbB'],
         'jars': ['...ww......',
                  '..wwww..kk.',
                  '..gggG.cccC',
                  '..gppGccccC',
                  '..gppG.ccC.'],
         'tall': ['.ddd..',
                  '.bbB..',
                  '.bbBww',
                  '.bbBgG',
                  '.bbBpG'],
         'low': ['...dddd', '.kkbbbB', 'cccbbbB', 'ccCbbbB']}
WARE_INK = dict(b=('jp_paint_cream', 3.2), B=('jp_paint_cream', 2.0), d=('jp_cloth_plum', 3.0), c=('jp_bean', 4.4), C=('jp_bean', 3.0), k=('jp_timber', 5.4), g=('jp_steel', 4.4), G=('jp_steel', 3.0),
                p=('jp_mochi', 3.4), w=('jp_wood', 4.0))


def shelf(T, x0, x1, y):
    T.put(box(x0, y, x1, y), 'jp_timber', 6.0)
    T.put(box(x0, y + 1, x1, y + 1), 'jp_timber', 1.4)


def shelves(T, art):
    def ware(name, x, y, **ink):
        T.sprite(WARES[name], x, y - 1, dict(WARE_INK, **ink))
    if art:
        shelf(T, 0, 13, 10)
        ware('boxes', 0, 10)
        shelf(T, 0, 13, 22)
        ware('jars', 1, 22)
        shelf(T, 35, 43, 14)
        ware('tall', 35, 14, d=('jp_cloth_teal', 3.0))
        shelf(T, 35, 43, 25)
        ware('low', 36, 25, d=('jp_cloth_yellow', 3.0))
    else:
        shelf(T, 0, 8, 12)
        ware('low', 1, 12, d=('jp_cloth_teal', 3.0))
        shelf(T, 0, 12, 35)
        ware('jars', 1, 35)
        shelf(T, 34, 43, 38)
        ware('low', 36, 38)


def street(T, art):
    """What the open door shows: spring sky, a house over the way, the paving, and a cherry branch hanging in from the right."""
    d = DOOR
    foot = 27 if art else 40
    T.put(box(d, 0, 63, 63), 'jp_day', whole(2.8 + 2.4 * np.clip(YY / foot, 0, 1), 4))
    # the house: plaster under a low tiled roof
    top = foot - 13
    T.put(poly([(d, top + 1), (59, top + 1), (62, top + 5), (d, top + 5)]), 'jp_tile', 5.0)
    T.lift(box(d, top + 1, 60, top + 1), 1.0)
    T.put(box(d, top + 5, 59, foot), 'jp_plaster', 4.0)
    T.put(box(d, top + 5, 59, top + 5), 'jp_plaster', 2.8)
    T.put(box(d + 2, top + 8, d + 4, foot), 'jp_timber', 5.0)
    T.put(box(d + 7, top + 8, d + 9, top + 9), 'jp_timber', 4.6)
    T.put(box(60, top + 5, 63, foot), 'jp_youngleaf', 5.0)
    # the paving
    T.put(box(d, foot + 1, 63, 63), 'jp_paving', whole(6.0 - 0.05 * (YY - foot), 2))
    # the branch
    lift = 0 if art else 3
    for i, (cx, cy, rr) in enumerate(((51, 7, 1.9), (54, 9, 2.0), (55, 4, 2.4), (59, 8, 2.5), (59, 2, 2.6), (63, 4, 3.0), (62, 10, 2.0))):
        dx, dy = XX - cx, YY - cy - lift
        on = (np.hypot(dx, dy) < rr + 1.0 * (_hash(XX, YY, 11 + i) - 0.5)) & (XX >= d + 1)
        T.put(on, 'jp_sakura', whole(5.3 - 0.6 * dy + 0.4 * dx - 1.0 * (_hash(XX, YY, 31 + i) > 0.75), 2))
    for x in range(50, 64):
        y = 6.6 + lift - 0.36 * (x - 50) + 0.7 * np.sin((x - 50) / 2.0)
        if _hash(x, 3, 8) > 0.25:
            T.dot(x, y, 'jp_cherrybark', 3.0)
    for x, y in ((57, 6), (58, 7), (61, 5), (61, 6)):
        T.dot(x, y + lift, 'jp_cherrybark', 3.4)


def frame(T, art):
    """The door's post, and the sliding door pushed aside against the wall: pale paper behind upright bars."""
    x = DOOR
    wide = 6 if art else 3                                # on the face it is pushed farther behind the wall, clear of the clock
    T.put(box(x - wide + 1, 0, x - 2, 63), 'jp_plaster', 4.4)
    T.lift(box(x - 2, 0, x - 2, 63), 0.8)
    if art:
        T.put(box(x - 4, 0, x - 4, 63), 'jp_timber', 4.4)
    T.put(box(x - wide, 0, x - wide, 63), 'jp_timber', 4.8)
    T.put(box(x - 1, 0, x - 1, 63), 'jp_timber', 5.6)
    T.put(box(x, 0, x, 63), 'jp_timber', 7.6)
    if art:
        T.put(box(x - 6, 0, 63, 0), 'jp_timber', 4.0)


# ---- the counter and what stands on it

def counter(T, art):
    P = PLAN[art]
    a, b = P['back'], P['lip']
    # light from the door lies across the boards and fades toward the far corner
    u = (YY - a) / (b - a)
    lit = np.clip((XX - 8 - 6 * u) / 34.0, 0, 1)
    s = 2.7 + 2.3 * lit ** 0.9
    top = box(0, a, END, b - 1)
    T.put(top, 'jp_wood', whole(s, 2))
    T.lift(top & (XX > 41 - (1.0 if art else 1.8) * (YY - a)), 0.7)
    T.lift(top & (XX >= 43 + (YY - a) // 7), -2.7)                        # the child stands in the light there
    for r in ((a + 5, a + 11) if art else (a + 4,)):      # seams between the boards
        T.lift(box(0, r, END, r), -0.5)
    T.lift(box(0, a, END, a), 0.8)
    T.put(box(0, b, END, b), 'jp_wood', whole(4.4 + 1.8 * XX / 46.0, 2))
    T.put(box(0, b + 1, END, 63), 'jp_timber', 3.6)
    if not art:                                           # its far corner is cut off, so that no patch of wood stands at the child's mouth like a mug
        cut = box(43, a, END, a + 3) & (XX >= 43 + (YY - a) // 2)
        T.step[cut] = -1
        T.name[cut] = -1
    # the floor beyond the counter's end
    T.put(box(END + 2, 60 if art else 62, 63, 63), 'jp_paving', 4.0)


TUB = ['....pqpppp.....',
       '..ppppPpppqp...',
       '.pqppppppPpppp.',
       'rppPppqppppppPr',
       'wrrpppppPpqprrW',
       'wvwrrrrrrrrrvwW',
       'wwwwwwwwwwwwwwW',
       'hhhhhhhhhhhhhhH',
       'wwwwwwwwwwwwwwW',
       '.wwwvwwvwwvwwW.',
       '..WWWWWWWWWWW..']
RICE = dict(p=('jp_mochi', 5.0), P=('jp_mochi', 4.0), q=('jp_mochi', 6.0))
TUB_INK = dict(RICE, r=('jp_wood', 6.4), w=('jp_wood', 4.6), v=('jp_wood', 3.4), W=('jp_wood', 3.0), h=('jp_timber', 5.4), H=('jp_timber', 4.0))
KETTLE = ['...hhhhh....',
          '..h.....h...',
          '.h...k...h..',
          '.h..lll..h..',
          'n..lllllh...',
          'nn.kkkkkkk..',
          '.nkaakkkkkK.',
          '..kakkkkkkK.',
          '..kkkkkkkkK.',
          '...kkkkkKK..',
          '..rrrrrrrr..',
          '..R.oOoO.R..',
          '..RRRRRRRR..']
KETTLE_INK = dict(h=('jp_timber', 6.0), k=('jp_tile', 3.4), a=('jp_tile', 5.6), K=('jp_tile', 1.8), l=('jp_tile', 4.6), n=('jp_tile', 4.6), r=('jp_steel', 5.0), R=('jp_steel', 2.8), o=('jp_lamp', 5.0), O=('jp_lamp', 3.8))
DISH = ['..bbhbb..',
        '.bbbbbbB.',
        'wwbbbbBwW',
        '.WwwwwwW.']
DISH_INK = dict(b=('jp_bean', 3.8), h=('jp_bean', 5.6), B=('jp_bean', 2.4), w=('jp_paint_cream', 5.0), W=('jp_paint_cream', 3.2))
LEAVES = ['...gGgg....',
          '.GggvvvgG..',
          'ggvvggggvgG',
          '.DGgGgvvggg',
          '..gGDGgGgD.',
          'wwDDGDDGDww',
          '.WwwwwwwwW.']
LEAF = dict(g=('jp_saltleaf', 4.4), G=('jp_saltleaf', 3.2), v=('jp_saltleaf', 6.4), D=('jp_saltleaf', 1.6))
# finished sweets for the tray, each a little unlike the others
SWEETS = [['..pqpp.',
           '.pppppq',
           'pqpPgPG',
           'PgGgggG',
           'gvvvvgG',
           '.GgggG.'],
          ['.ppqp..',
           'pqppppp',
           'gPgpPqp',
           'GgggGgP',
           'GgvvvvG',
           '.GGggG.'],
          ['..ppp..',
           'ppqpppp',
           'ppPgPgG',
           'PgGgggg',
           'ggvvvgG',
           '.GggGG.']]


def small_things(T, art, p):
    P = PLAN[art]
    a = P['back']
    T.sprite(KETTLE, 0, a + (3 if art else 2), KETTLE_INK)
    T.sprite(DISH, 15 if art else 14, a + (7 if art else 4), DISH_INK)
    T.sprite(LEAVES, 31 if art else 33, a + (8 if art else 4), dict(LEAF, w=('jp_paint_cream', 5.0), W=('jp_paint_cream', 3.2)))
    # the tub of rice stands nearest to us
    T.sprite(TUB if art else TUB[:-3] + TUB[-1:], 0, P['near'] + (2 if art else 1), TUB_INK)


def tray(T, art, n):
    """The long tray with its sweets, `n` of them (three or four): the fourth place, nearest the child, is filled and emptied once a loop."""
    y, x = PLAN[art]['near'], 15
    T.put(box(x + 1, y - 2, x + 30, y - 2), 'jp_bean', 3.0)
    T.put(box(x, y - 1, x + 30, y), 'jp_bean', 4.0)
    T.put(box(x, y + 1, x + 30, y + 1), 'jp_bean', 2.0)
    for i in range(n):
        T.sprite(SWEETS[i % 3], x + 1 + i * 7 + (i > 1), y - (i % 2 == 1) * 0, dict(RICE, **LEAF), flip=i == 3)


# ---- the maker

# seen from the front. y, Y scarf; h, H grey hair; s, l, S skin in half light, lit from the door, in shade; e eye; b brow; n nose; m, M mouth; c cheek
FACES = {'on': ['.....yyyyy......',
                '...yyyyyYyyy....',
                '..yyyyyyyYyyy...',
                '.Yyyyyyyyyyyy...',
                '.YyyyyyyyyyyykKk',
                '.aaaaaaaaaaaakkY',
                'hhhsssslllllhhkY',
                'hhsbbssslbblhh.k',
                'hSssssssllllLh..',
                '.Sssessssellll..',
                '.Sssscsnnlclll..',
                '..ssssSnnlllL...',
                '..scmssssmclL...',
                '..SSsmMMmlll....',
                '...SSssslll.....',
                '....SSSsss......'],
         'down': ['................',
                  '.....yyyyy......',
                  '...yyyyyYyyy....',
                  '..yyyyyyyYyyy...',
                  '.Yyyyyyyyyyyy...',
                  '.YyyyyyyyyyyykKk',
                  '.aaaaaaaaaaaakkY',
                  'hhhsssslllllhhkY',
                  'hhsbbssslbblhh.k',
                  'hSssssssllllLh..',
                  '.Sssessssellll..',
                  '..ssscsnnlclL...',
                  '..scssSnnlclL...',
                  '..SSssMMslll....',
                  '...SSssslll.....',
                  '....SSSsss......'],
         'glad': ['.....yyyyy......',
                  '...yyyyyYyyy....',
                  '..yyyyyyyYyyy...',
                  '.Yyyyyyyyyyyy...',
                  '.YyyyyyyyyyyykKk',
                  '.aaaaaaaaaaaakkY',
                  'hhsbbssslbblhhkY',
                  'hhsssssslllllh.k',
                  'hSssessssellLh..',
                  '.Sssscsnnlclll..',
                  '.SsccsSnnlccll..',
                  '..ssmsssssmlL...',
                  '..SsmtttttmlL...',
                  '..SSsmMMmlll....',
                  '...SSssslll.....',
                  '....SSSsss......']}
SMALL = {'on': ['....yyyy.....',
                '..yyyyYyyy...',
                '.yyyyyyYyyy..',
                '.Yyyyyyyyykk.',
                '.aaaaaaaaaakK',
                'hhsbsslblhhkY',
                'hSssssslllh.k',
                '.Ssessslell..',
                '.SsscsnnclL..',
                '..scmssmcl...',
                '..SssMMlll...',
                '...SSssll....'],
         'down': ['.............',
                  '....yyyy.....',
                  '..yyyyYyyy...',
                  '.yyyyyyYyyy..',
                  '.Yyyyyyyyykk.',
                  '.aaaaaaaaaakK',
                  'hhsbsslblhhkY',
                  'hSsessslelh.k',
                  '.SsscsnnclL..',
                  '..sssssnll...',
                  '..SssMMlll...',
                  '...SSssll....'],
         'glad': ['....yyyy.....',
                  '..yyyyYyyy...',
                  '.yyyyyyYyyy..',
                  '.Yyyyyyyyykk.',
                  '.aaaaaaaaaakK',
                  'hhsbsslblhhkY',
                  'hSsessslelh.k',
                  '.SsscsnnclL..',
                  '..sssssnll...',
                  '..Smttttml...',
                  '..SSsMMsll...',
                  '...SSssll....']}
MAKER = dict(a=('jp_cloth_plum', 7.0), y=('jp_cloth_plum', 6.0), Y=('jp_cloth_plum', 4.4), k=('jp_cloth_plum', 5.0), K=('jp_cloth_plum', 7.0), h=('jp_hair', 7.6), b=('jp_hair', 7.0), s=('jp_skin', 6.6), l=('jp_skin', 7.6), L=('jp_skin', 8.2),
             S=('jp_skin', 5.2), n=('jp_skin', 7.0), c=('jp_skin', 5.8), e=('jp_hair', 0.0), m=('jp_skin', 4.2), M=('jp_skin', 3.6), t=('jp_paint_cream', 6.6))


def body(T, art):
    P = PLAN[art]
    top = P['head'] + (15 if art else 11)
    b = P['back']
    m = MID
    w = 12 if art else 11
    # shoulders and shirt
    T.put(poly([(m - 3, top - 1), (m + 3, top - 1), (m + w - 3, top + 1), (m + w, top + 4), (m + w + 1, b), (m - w - 1, b), (m - w, top + 4), (m - w + 3, top + 1)]), 'jp_cloth_white', whole(2.8 + 1.5 * (XX - m + w) / (2 * w), 2))
    # neck and the shirt's opening
    T.put(poly([(m - 3, top - 2), (m + 3, top - 2), (m, top + 3)]), 'jp_skin', 5.2)
    # the apron, a bib on two bands
    T.put(poly([(m - 7, top + 4), (m + 7, top + 4), (m + 9, b), (m - 9, b)]), 'jp_cloth_blue', whole(2.0 + 0.9 * (XX > m + 2), 2))
    T.put(box(m - 7, top + 4, m + 6, top + 4), 'jp_cloth_blue', 3.8)
    T.lift(box(m - 9, b - 9, m + 9, b - 9) & T.isa('jp_cloth_blue'), 0.7)
    for i in range(5):
        T.dot(m - 6 + 0.4 * i, top + 3 - i, 'jp_cloth_blue', 2.6)
        T.dot(m + 5 - 0.4 * i, top + 3 - i, 'jp_cloth_blue', 3.8)


def head(T, art, look):
    P = PLAN[art]
    rows = (FACES if art else SMALL)[look]
    T.sprite(rows, MID - (7 if art else 6), P['head'] + len(rows) - 1 - (1 if art else 0), MAKER)


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# half an arm, shoulder to elbow and elbow to wrist, in the art and on the face; and how long the forearm is drawn for a wrist so far from the shoulder:
# one that comes over the counter toward us up to a quarter shorter, one that reaches far across it, or folds up in front of the chest, at full length
BONES = {True: (10.5, 10.0, ((16, 7.6), (19, 10.0))),
         False: (6.4, 6.4, ((2.6, 6.4), (3.4, 5.0), (8.6, 5.0), (10.0, 6.0)))}


def elbow(art, sh, wrist, turn, level=False):
    """The elbow, from bones of one length. turn: which side of the line from shoulder to wrist it is on. The build stops when the wrist is out of reach."""
    upper, fore, drawn = BONES[art]
    d = np.array(wrist, float) - sh
    far = float(np.hypot(*d))
    fore = fore if level else min(fore, float(np.interp(far, *zip(*drawn))))
    assert upper - fore < far <= upper + fore, ('out of reach', wrist, round(far, 1))
    along = (far * far + upper * upper - fore * fore) / (2 * far)
    out = (upper * upper - along * along) ** 0.5
    return sh + d / far * along + turn * np.array((d[1], -d[0])) / far * out


def arm(T, art, side, wrist, dip=0.0, tucked=False, level=False):
    """One arm: the sleeve rolled above the elbow, and the bare forearm to the wrist. dip: how far the shoulder goes down after a long reach;
    tucked: the elbow at the waist, for a hand held out sideways; level: the forearm at full length across the chest, in front of the sleeve."""
    P = PLAN[art]
    m = MID + (0.5 if side > 0 else -0.5)
    sh = np.array((m + side * (10 if art else 9.5), P['head'] + (20 if art else 14.5)))
    sh = sh + (side * dip / 2, dip)
    el = elbow(art, sh, wrist, -side if tucked else side, level)
    roll = sh + (el - sh) * 0.62
    fore = thick(tuple(el), wrist, 2.2, 1.7) | thick(tuple(roll), tuple(el), 2.0, 2.2)
    T.put(fore, 'jp_skin', 6.4)
    T.lift(fore & ~shifted(fore, 0, 1), 1.2)
    T.lift(fore & ~shifted(fore, 0, -1), -1.0)
    sl = thick(tuple(sh), tuple(roll), 2.6, 2.7)
    T.put(sl, 'jp_cloth_white', 4.4 if side > 0 else 3.2)
    T.lift(sl & ~shifted(sl, -side, 0), -0.9)
    T.lift(sl & ~shifted(sl, 0, -2), 0.9)
    if level:
        fore = thick(tuple(el), wrist, 1.9, 1.7)
        T.put(fore, 'jp_skin', 6.4)
        T.lift(fore & ~shifted(fore, 0, 1), 1.2)
        T.lift(fore & ~shifted(fore, 0, -1), -1.0)


# the hands in every pose, drawn by hand. s, l, S skin, lit and shaded; d the crease between fingers; p, P, q rice; g, G, v, D leaf; b, B, h bean paste
SKIN = dict(s=('jp_skin', 6.8), l=('jp_skin', 8.0), S=('jp_skin', 5.6), d=('jp_skin', 4.8))
STUFF = dict(SKIN, b=('jp_bean', 3.4), B=('jp_bean', 2.4), h=('jp_bean', 5.0), **RICE, **LEAF)
CUP = ['..sssslSSSSSSSSSSslllss.',
       '..sssllllllllSSSslllsss.',
       '..sssdddlllllldSsllssss.',
       '...ssslllllldddSsllsssS.',
       '...SsdddlllllldSsllssS..',
       '....SsslllldddSSsssSS...',
       '.....SSSSSSSS.SSSSSS....']
PALM = ['..sslssssSSSSSSSsllll...',
        '..sssllllllllllllllllS..',
        '..SssssdddddllllllllS...',
        '...SSssllllldddddSSS....',
        '.....SSSSSSSSSSS........']
BOTH = {
    'show': ['.........pqppp..........',
             '.......pppqpppqp........',
             '....ll.pqppppPpgG.ll....',
             '....lllpppPgPgGggGlll...',
             '...ssllPpGgggggvgGllss..',
             '...sssSGgvvvvvvggGlsss..',
             '...sssSGGggggggGGSlsss..'] + CUP[1:],
    'wrap': ['..........pqpp..........',
             '........ppppqppp........',
             '....ll.pqpppPppppG.ll...',
             '....lllGppPpqppPgGglll..',
             '...sslGgGPpPppPGggGllss.',
             '...ssSGggGPPPPGggvGlsss.',
             '...sssSGggvvvvvggGSsss..'] + CUP[1:],
    'close': ['.........pp.hpp.........',
              '.......pqpbbhBpqp.......',
              '....ll.ppppbBBpppp.ll...',
              '....lllpqppppppqpPlll...',
              '...ssllppPpqpppppPllss..',
              '...sssSPppppPpqpPPlsss..'] + CUP,
    'ball': ['..........pqpp..........',
             '........ppppqppp........',
             '....ll.pqpppppppP.ll....',
             '....lll.ppPpqppppPlll...',
             '...sslldpppppPpqpPllss..',
             '...sssSdPppqpppPPSlsss..'] + CUP,
    'press': ['................sss.....',
              '...........lllllssss....',
              '.........lllllllsssss...',
              '.......lllslllslssssss..',
              '......lldlldlldllsss....',
              '..ll.pldpldqldplspqp....',
              '.slllppqpppqpppqppppP...',
              '.ssll.PPpPPpPPpPPPPP....'] + PALM,
    'lift': ['.................sss....',
             '............lllllssss...',
             '..........lllllllsssss..',
             '........lllslllslssssss.',
             '.......lldlldlldllsss...',
             '........ld.ld.ld........',
             '..ll..pqppppqpppqpp.....',
             '.slll.ppppqpppppppqpP...',
             '.ssll..PPpPPpPPpPPPP....'] + PALM,
    'paste': ['...............ssss.....',
              '............sllsssss....',
              '...........llllsssss....',
              '...........lsldsss......',
              '..........lld.ls........',
              '..........lbhbl.........',
              '..ll..pqppbbbBbppqp.....',
              '.slll.ppppqBBBpppppqP...',
              '.ssll..PPpPPpPPpPPPP....'] + PALM,
    'roll': ['.........sssss..........',
             '......lllllllsssss......',
             '.....lllllllllsssssss...',
             '....lldlldlldlllssss....',
             '....ld.ld.ld.ddsss......',
             '......pqpppqpp..........',
             '.....ppppqppppP.........',
             '..ll.pqppppPpPP.........',
             '.slll.PPpPPpPP..........',
             '.ssllssSSSSSSSsll.......'] + PALM[1:],
    'back': ['...........sssss........',
             '........lllllllsssss....',
             '.......lllllllllsssssss.',
             '......lldlldlldlllssss..',
             '......ld.ld.ld.ddsss....',
             '.......ppqpppqp.........',
             '......qppppqpppP........',
             '..ll..pppqpppPPP........',
             '.slll..PPpPPpPP.........',
             '.ssllssSSSSSSSSsll......'] + PALM[1:],
    'leaf': ['.................sss....',
             '...............llssss...',
             '...............lllssss..',
             '.......pqpp....ldlsss...',
             '.....pppppqpp..GdlG.....',
             '.....pqpppppP.GgvgG.....',
             '..ll.pppPpqpPGgvgvgg....',
             '.slll.PPpPPP.gggvvgvG...',
             '.ssllssSSSSSs.gvgvvggg..',
             '..sslllllllllGggvvgvG...',
             '..Sssddddddll.Ggvgvgg...',
             '...SSssllllS...ggvgG....',
             '.....SSSSSS.....GvG.....',
             '.................g......'],
}
# one hand alone: laid on the counter; reaching down with bent fingers, its wrist above and behind; held out flat, palm up
REST = ['...sss...',
        '..sllls..',
        '.sllllls.',
        '.lllllll.',
        'slSlSlSl.',
        '.lSlSlSl.']
GRIP = ['.sss.....',
        'sssslll..',
        'ssslllll.',
        '.ssldldll',
        '..sld.dll',
        '..ll....l']
OFFER = ['sslllll.',
         'ssssdddl',
         '.SSssS..']


def alone(T, rows, x, foot, flip=False, extra=None):
    T.sprite(rows, x, foot, STUFF if extra is None else extra, flip)


# which drawing of both hands each pose shows; the poses left out move one hand at a time
STORY = {0: 'show', 1: 'show', 2: 'show', 17: 'ball', 18: 'ball', 19: 'press', 20: 'press', 21: 'lift', 22: 'paste', 23: 'paste', 24: 'close', 25: 'roll', 26: 'back', 27: 'roll', 28: 'leaf', 29: 'leaf', 30: 'wrap', 31: 'show'}


def hands(T, art, p):
    P = PLAN[art]
    h, a = P['hands'], P['back']
    if p in STORY:
        rows = BOTH[STORY[p]]
        arm(T, art, -1, (MID - 9, h + 2))
        up = STORY[p] in ('press', 'lift', 'paste', 'roll', 'back', 'leaf')
        arm(T, art, 1, (MID + 8, h - 3) if up else (MID + 8.5, h + 2))
        T.sprite(rows, MID - 12, h + 6, STUFF)
        return
    # the hand at the left: at rest, or fetching rice from the tub
    if p in (15, 16):
        # on the way back the fingers point to the other hand
        x, y = (6, P['near'] - (7 if art else 6)) if p == 15 else (15, h + 2) if art else (16, h + 4)
        arm(T, art, -1, (x + 5 * (p == 15), y - 5), level=p == 16 and not art)
        T.sprite(['.pqp.', 'ppppq', 'Pppp.'], x + 1, y + 1, STUFF)
        alone(T, GRIP, x - 1, y, p == 15)
    elif p == 3:                                          # still open as the sweet leaves it
        arm(T, art, -1, (MID - 9, h + 2))
        T.sprite(['....ll', '....lll', '...ssll', '...ssllSSS'] + [row[:n] for row, n in zip(CUP, (12, 13, 14, 13, 14, 12, 11))], MID - 12, h + 6, SKIN)
    else:
        arm(T, art, -1, (MID - 10, a - 1))
        alone(T, REST, MID - 13, a + 4)
    # the hand at the right: sets the sweet on the tray, later holds it out to the child
    fx, fy = 39, P['near']                                # the fourth place on the tray
    if p in (3, 4, 5, 10, 11):
        up = {3: 7, 4: 1, 5: 5, 10: 5, 11: 1}[p]
        x = {3: 34}.get(p, fx)
        if not art and up == 5:                           # nearer the maker, whose arms are shorter there
            up, x = 3, 35
        held = p in (3, 4, 11)
        arm(T, art, 1, (x - 1, fy - up - 8), (2 if up == 1 else 1) * (1 if art else 0.5))
        if held:
            T.sprite(SWEETS[1], x, fy - up + 1, STUFF)
        alone(T, GRIP, x - 1, fy - up - 3)
    elif p in (12, 13):                                   # the elbow at the waist
        x, y = {12: (38, h + 3), 13: (39, P['child'] - 3)}[p]
        arm(T, art, 1, (x + 1, y - 0.5), 1, True)
        alone(T, OFFER, x, y + 1)
        T.sprite(SWEETS[1], x + 1, y - 2, STUFF)
    else:
        arm(T, art, 1, (MID + 10, a - 1))
        alone(T, REST, MID + 5, a + 4, True)


# ---- the customers

CHILD = {'on': ['....hihhi..',
                '..hhhhhhhh.',
                '.hhhihhhhhh',
                '.lsshhhhhih',
                '.lssshhhhhh',
                '.lesssEhhh.',
                'nlssssSshh.',
                '.lssssSSh..',
                '.lmsssSS...',
                '..lssSS....'],
         'glad': ['....hihhi..',
                  '..hhhhhhhh.',
                  '.hhhihhhhhh',
                  '.lsshhhhhih',
                  '.lesshhhhhh',
                  'nlssssEhhh.',
                  '.lsscsSshh.',
                  '.MMMscSSh..',
                  '.lMsssSS...',
                  '..lssSS....'],
         'nose': ['....hihhi..',
                  '..hhhhhhhh.',
                  '.lhhihhhhhh',
                  '.lsshhhhhih',
                  '.lessshhhhh',
                  '.lssssEhhh.',
                  'nlssssSshh.',
                  '.lssssSSh..',
                  '.MMsssSS...',
                  '..lssSS....'],
         'bite': ['....hihhi..',
                  '..hhhhhhhh.',
                  '.hhhihhhhhh',
                  '.lsshhhhhih',
                  '.lssshhhhhh',
                  '.lesssEhhh.',
                  'nlsscsSshh.',
                  '.llcccSSh..',
                  '.mmsssSS...',
                  '..lssSS....']}
CHILD_INK = dict(h=('jp_hair', 1.8), i=('jp_hair', 3.6), s=('jp_skin', 4.8), l=('jp_skin', 5.6), S=('jp_skin', 3.6), E=('jp_skin', 4.0), n=('jp_skin', 6.0), e=('jp_hair', 0.0), m=('jp_skin', 3.0), M=('jp_bean', 2.0),
                 c=('jp_skin', 5.4))
GROWN = {'on': ['...hhhhh...',
                '..hhihhhhh.',
                '.lhhhhihhhh',
                '.llshhhhhhh',
                '.lssshhhhhh',
                '.lesssEhhh.',
                'nlssssShhh.',
                '.lssssSSh..',
                '.lmsssSS...',
                '..llsSS....',
                '....sSSS...'],
         'glad': ['...hhhhh...',
                  '..hhihhhhh.',
                  '.lhhhhihhhh',
                  '.llshhhhhhh',
                  '.lssshhhhhh',
                  '.lesssEhhh.',
                  'nllsssShhh.',
                  '.lssllSSh..',
                  '.MMmssSS...',
                  '..llsSS....',
                  '....sSSS...'],
         'down': ['...hhhhh...',
                  '..hhihhhhh.',
                  '..hhhhihhhh',
                  '.lhhhhhhhhh',
                  '.llshhhhhhh',
                  '.lssshhhhh.',
                  '.lesssEhhh.',
                  '.lssssShh..',
                  'nlssssSS...',
                  '..mmssSS...',
                  '....sSSS...']}
GROWN_INK = dict(h=('jp_hair', 0.6), i=('jp_hair', 3.0), s=('jp_skin', 2.6), l=('jp_skin', 3.6), S=('jp_skin', 1.6), E=('jp_skin', 3.2), n=('jp_skin', 4.2), e=('jp_hair', 0.0), m=('jp_skin', 1.2), M=('jp_bean', 1.6))
# the child's sweet as it gets smaller
BITES = {'whole': SWEETS[1], 'most': ['.pqp.', 'ppppB', 'GgpbB', 'GvvgP', '.GgG.'], 'half': ['.pB.', 'qpbB', 'GggP', '.GG.'], 'last': ['pq', 'Gg']}
KID = dict(s=('jp_skin', 4.8), l=('jp_skin', 5.8), S=('jp_skin', 3.6))


def customers(T, art, p):
    P = PLAN[art]
    g, c = P['grown'], P['child']
    look = 'glad' if 8 <= p <= 12 else 'down' if 13 <= p <= 19 else 'on'
    T.put(poly([(57, g + 11), (62, g + 11), (64, g + 13), (64, 64), (55, 64), (54, g + 15)]), 'jp_cloth_red', 4.4)
    T.lift(box(61, 0, 63, 63) & T.isa('jp_cloth_red'), -0.9)
    T.lift(box(54, 0, 55, 63) & T.isa('jp_cloth_red'), 0.9)
    T.sprite(['wwww', '.wWWw'], 57, g + 12, dict(w=('jp_cloth_yellow', 4.6), W=('jp_cloth_yellow', 3.2)))
    T.sprite(GROWN[look], 53, g + 10, GROWN_INK)
    # the child, chin at the counter's end
    T.put(poly([(50, c + 1), (55, c + 1), (57.5, c + 4), (57.5, 64), (47.5, 64), (47.5, c + 3)]), 'jp_cloth_teal', 4.6)
    T.lift(box(55, 0, 58, 63) & T.isa('jp_cloth_teal'), -1.0)
    T.lift(box(47, 0, 48, 63) & T.isa('jp_cloth_teal'), 1.0)
    face = 'nose' if 7 <= p <= 8 else 'glad' if 9 <= p <= 14 or p in (19, 20) else 'bite' if 16 <= p <= 18 or 21 <= p <= 28 else 'on'
    T.sprite(CHILD[face], 47 - (p in (12, 13, 14)), c + (p in (21, 24)), CHILD_INK)
    # the grown-up's hand on the child's shoulder
    T.put(thick((59, g + 17), (59.5, c + 1), 1.6, 1.5), 'jp_cloth_red', 5.2)
    T.put(thick((60.6, g + 18), (61, c + 1), 0.6, 0.6), 'jp_cloth_red', 2.6)
    T.sprite(['lls', 'ssl', '.s.'], 56, c + 4, GROWN_INK)
    # the child's hands: on the counter's edge, or round the sweet
    got = 'whole' if p in (14, 15) else 'most' if 16 <= p <= 18 else 'half' if 19 <= p <= 21 else 'last' if 22 <= p <= 23 else None
    if got:
        rows = BITES[got]
        y = c + (3 if p in (14, 15, 19, 20) else 1)
        x = 46 - len(rows[0]) + (1 if p in (16, 17, 21, 22) else 0)
        T.put(thick((49, c + 5), (46, y + 1), 1.3, 1.2), 'jp_cloth_teal', 5.6)
        T.sprite(rows, x, y, STUFF)
        T.sprite(['.ll', 'lss', 'sS.'], 44, y + 1, KID)
    elif p in (12, 13):
        T.put(thick((49, c + 4), (47, c + 1), 1.3, 1.2), 'jp_cloth_teal', 5.6)
        T.sprite(['ll.', 'sss'], 45 - (p == 13), c + 1, KID)
    else:
        T.sprite(['lls', 'sSS'], 45, c + 2, KID)
        T.dot(48, c + 2, 'jp_cloth_teal', 5.6)


# ---- the air

# petals that come in with the gust: the pose it enters, and its places (column, rows below the child's chin) pose by pose
GUST = [(4, [(60, -27), (57, -21), (52, -15), (48, -9), (46, -4)]),
        (4, [(55, -33), (50, -27), (44, -24), (37, -20), (31, -14), (26, -9), (21, -4)]),
        (5, [(58, -20), (52, -18), (45, -12), (39, -9), (34, -4)]),
        (6, [(60, -30), (53, -28), (46, -25), (41, -18), (37, -11), (32, -6)])]


def petals(T, art, p):
    c = PLAN[art]['child']
    for i, (start, way) in enumerate(GUST):
        if start <= p < start + len(way) and i:
            x, y = way[p - start]
            if art or c + y > 28 or x > 54:
                T.dot(x, c + y, 'jp_sakura', 7.6)
                T.dot(x + 1, c + y + (p + i) % 2, 'jp_sakura', 6.4)


def nose_petal(T, art, p):
    """The petal that lands on the child's nose, stays while everybody laughs, and falls when the child reaches for the sweet."""
    c = PLAN[art]['child']
    start, way = GUST[0]
    x, y = None, None
    if start <= p < 8:
        x, y = way[p - start]
    elif 8 <= p <= 11:
        x, y = 46, -4 - (p >= 9)
    elif 12 <= p <= 15:
        x, y = 48 + (p % 2), {12: 3, 13: 7, 14: 12, 15: 17}[p]
    if x is not None:
        T.dot(x, c + y, 'jp_sakura', 8.4)
        T.dot(x + 1, c + y - (8 <= p <= 11 or p % 2), 'jp_sakura', 7.2)


def steam(im, art, p):
    """Steam from the spout climbs slowly in the dim corner, one round a loop."""
    f = PLAN[art]['back'] - (6 if art else 7)
    up = f - YY
    n = pvn((YY + 12 * p / BEATS) / 4.0, (XX + 0.4 * up) / 3.0, 3, 41)
    mid = 1.0 + 0.10 * up + 0.9 * np.sin(up / 3.4 + 2 * np.pi * p / BEATS)
    a = np.exp(-((XX - mid) / (1.2 + 0.12 * np.clip(up, 0, 20))) ** 2) * (0.25 + 0.95 * n) * np.clip((up + 1) / 1.5, 0, 1) * np.clip((25.0 - up) / 14.0, 0, 1)
    a = np.round(np.clip(a, 0, 0.7) * 8) / 8
    a[(up < 0) | (XX > 8)] = 0
    im += (colours('jp_steam', 6.0 + 0 * XX) - im) * (0.8 * a)[..., None]


def scene(p, art):
    im = np.zeros((N, N, 3))
    T = Tones()
    wall(T, art)
    shelves(T, art)
    street(T, art)
    frame(T, art)
    T.lay(im)
    T = Tones()
    petals(T, art, p)
    body(T, art)
    look = 'on' if p <= 2 or 6 <= p <= 8 or p >= 30 else 'glad' if 9 <= p <= 14 else 'down'
    head(T, art, look)
    counter(T, art)
    small_things(T, art, p)
    T.lay(im)
    steam(im, art, p)
    T = Tones()
    if p < 7:                                             # it comes in behind the grown-up
        nose_petal(T, art, p)
    tray(T, art, 4 if 5 <= p <= 10 else 3)
    if 12 <= p <= 14:
        customers(T, art, p)
        hands(T, art, p)
    else:
        hands(T, art, p)
        customers(T, art, p)
    if p >= 7:
        nose_petal(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'shop')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('jp_timber', i / 10))) for t in TEXT_LIGHT for i in range(0, 60)) >= 4.55
    skies = {'wall': [(0, pk.shade('jp_timber', 3.5)), (28, pk.shade('jp_timber', 3.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
