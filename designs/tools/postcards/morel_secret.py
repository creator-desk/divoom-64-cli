"""morel-secret: a family looks for morels where there are none, and a grandmother stands in the middle of the whole patch looking at the sky; Missouri, for 17 April 2028, on a 64x64 LED panel.

The picture. A wood after rain, soft light between the trunks. An old elm at the left, a slimmer one leaning at the right, and a dead one lying behind the patch, for that is where morels come up. Mayapple leaves stand like small flat umbrellas in a loose group at the left, last year's leaves lie thick on the ground, and pools of light fall between the trunks. A father with a black beard and a blue jacket, a mother with red-brown hair and a moss green jumper and a boy with dark curls and an orange jumper bend, kneel and squat over the litter, their backs to the grandmother. She stands upright in a rust jacket, a grey bob and dark blue boots, her straw hat held by the brim before her chest, with morels all round her.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The father lifts a mayapple leaf and looks under it, the mother parts the litter with her hand, the boy squats with his nose close to the leaves. Nothing. The boy straightens and turns round to his grandmother. Without looking down she sets the hat over the biggest morel, just as he looks, so that only its stem and the hem of its cap show under the brim, and turns her face a little higher. So he turns to see what is up there; the mother looks up, then the father, and for a moment all four look at the sky and nobody at the ground. A drop falls from the wet crowns straight onto the boy's nose. He squats again, then his mother bends down, then his father. She alone glances down, lifts the hat, sees that the big one is still there, and looks at the sky.

How the loop closes. The hat is back before her chest, the biggest morel stands in the open and her eyes are on the sky: the first pose again. Nothing was picked, so nothing has to come back.

The face. The light text pair stands on the deep shade of the wood, `mo_hollowshade`; far trunks run through it half a step to a step darker. The lit young leaves begin under the date. The art version lifts the ground by four rows and opens the crowns to a white sky after rain.

Facts, each from a page that was read. Missouri Department of Conservation: morels stand 2 to 12 inches (5 to 30 cm) high, with a somewhat conical cap of pits and ridges, in moist woods and river bottoms, often by dying elms, from late March through April; a good time to look is after a warm spring rain, and the bigger ones come a week or two after the first. Mayapple is 1 to 1.5 feet (30 to 45 cm) high with leaves up to a foot (30 cm) wide, grows in colonies in open woods and blooms from March to May. American elm has grey bark with deep grooves and flat ridges, and nearly all the large old ones have been lost to a disease. USDA Forest Service, Silvics of North America: on good sites 30 to 38 m high and 122 to 152 cm thick, 24 m common on medium ones.

Sizes, at 12.5 px to the metre for the people. The grandmother and the father, standing, are 21 px, 1.68 m; the boy, standing, 16 px, 1.28 m. The near elm is 11 px thick at breast height, 0.9 m, and partly outside the picture; the leaning one 5 px, 0.4 m; the fallen one 6 px, 0.5 m. Mayapples are 4 to 6 px high, 32 to 48 cm, true to life; their leaves are 6 to 8 px wide, 48 to 64 cm, up to twice too large, or the flat umbrella could not be seen.

Larger than life. Morels are 5 to 8 px high, 40 to 64 cm: about twice the largest the field guide gives, or their pits could not be seen. The hat is 9 px wide, some 70 cm, about twice life. The falling drop is two pixels.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'morel-secret'
FRAMES, SPEED = 48, 200
META = {"title": "The Secret Patch", "category": "nature",
        "description": "Under old elms in Missouri, after rain. A father lifts a mayapple leaf, a mother parts the litter, a boy squats with his nose close to the leaves, and there is not one morel. Behind them grandmother stands in the middle of a whole patch, hat in hand, looking at the sky. The boy turns round. She lowers the hat over the biggest one and looks a little higher. "
                       "#missouri #morels #woods #spring #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_dogwood': pk.make_ramp(['#1E4A58', '#4C8486', '#86B4A6', '#C0DCC2', '#F4F8E2', '#FFFFFA']),
    'mo_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'mo_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'mo_morelgrey': pk.make_ramp(['#2C2220', '#5A4432', '#8C6E4A', '#BEA070', '#E0CEA2', '#FAF4DE']),
    'mo_slickrock': pk.make_ramp(['#142C44', '#305878', '#5C86A4', '#92B2C4', '#CADCDC', '#FAFAEE']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'mo_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'mo_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'mo_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'mo_rampleaf': pk.make_ramp(['#12402C', '#22703A', '#4CA04A', '#8CC86A', '#C8E8A4', '#F6FEE4']),
    'mo_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'mo_leaflitter': pk.make_ramp(['#20162A', '#46323A', '#745448', '#A48060', '#D2B48C', '#F4E6C8']),
    'mo_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'mo_rainlight': pk.make_ramp(['#263A40', '#48625F', '#7A928A', '#AABCAE', '#D4DECC', '#F6F8E8']),
    'mo_corkbark': pk.make_ramp(['#2A1626', '#562C2E', '#8A4A38', '#B87454', '#D8A684', '#F2DAC0']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mo_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'mo_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'mo_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'mo_orange': pk.make_ramp(['#5A1E24', '#A63E1E', '#E0681C', '#F89028', '#FFBE5C', '#FFECB8']),
    'mo_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('mo_hollowshade', 'mo_rainlight',)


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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


# ---- the plan, in the rows of the face version; the art version lifts the ground and everybody on it, and opens the crowns to the sky
LIFT = {False: 0, True: 4}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b; r may be an array."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- the wood: deep shade behind the text, a lit glade under it, old elms of unlike width
def crowns(T, rows, low):
    """Young leaves in rounded crowns: column, half width, top row, step."""
    for x, r, top, s in rows:
        e = ((XX - x) / r) ** 2 + ((YY - top - low) / low) ** 2
        T.put((e <= 1.0 + .6 * (vn(XX / 1.7, YY / 1.5, 1.0, x) - .5)), 'mo_youngleaf', whole(s + 1.2 - .5 * (YY - top) + 1.8 * (vn(XX / 1.8, YY / 1.4, 1.0, x + 1) - .5), 2))


def elm(T, x0, x1, half0, half1, base, seed, tone):
    """An elm's trunk from the top of the picture to its foot: ridges that run up and lean, lit on the left, spreading roots."""
    t = np.clip(YY / base, 0, 1)
    mid, half = x1 + (x0 - x1) * t, half1 + (half0 - half1) * t + 2.2 * np.clip((YY - base + 5) / 5, 0, 1) ** 2
    u = (XX - mid) / half
    ridge = vn((XX - mid) / 1.25 + .9 * np.sin(YY / 5.0 + seed), YY / 6.5, 1.0, seed) - .5
    T.put((np.abs(u) <= 1) & (YY <= base + .8 * np.sin(XX * 1.7)), 'mo_elmbark', whole(tone - 1.3 * u + 3.0 * ridge, 2))


def wood(T, art):
    up = LIFT[art]
    clump = vn(XX / 4.6, YY / 3.4, 1.0, 9) - .5
    if art:
        T.put(YY >= 0, 'mo_dogwood', whole(np.interp(YY, (0, 10, 24), (8.6, 7.4, 6.4)), 2))
        T.put(YY > 17 + 7 * clump - np.where(XX < 24, 14, 6) * ((XX - 24) / 22) ** 2, 'mo_hollowshade', whole(np.interp(YY, (8, 24, 34), (4.6, 5.0, 7.0)) + 2.0 * clump, 4))
    else:
        T.put(YY >= 0, 'mo_hollowshade', whole(np.interp(YY, (0, 24, 28, 36), (1.8, 2.4, 4.0, 7.4)) + .4 * (clump > .16) - .4 * (clump < -.2), 4))
    # far trunks, only a little darker than the shade between them
    for x, lean, w, s in ((13, 1.0, 1.4, 1.2), (30, 1.5, 2.2, 1.3), (35.5, -5.0, .7, 1.8), (50, 2.5, 1.2, 1.4)):
        mid = x + lean * (40 - YY) / 40
        T.put(np.abs(XX - mid) <= w, 'mo_hollowshade', s + (2.4 if art else 0) + .5 * (XX < mid - w + 1))
    crowns(T, ((57, 8, 28 - up, 4.6), (46, 6, 32 - up, 5.8), (37, 5, 29.5 - up, 6.0), (23, 7, 26.5 - up, 6.0), (13, 5, 31 - up, 6.4), (6, 5, 28 - up, 5.0)), 5)
    if art:
        crowns(T, ((3, 12, -6, 5.0), (18, 7, -5, 6.0), (62, 11, -6, 5.0), (47, 9, -6, 5.8), (57, 7, 3, 4.6), (9, 6, 5, 5.2)), 5)
        shaft = np.maximum(np.exp(-((XX - 24 + .45 * YY) / 3.0) ** 2), np.exp(-((XX - 46 + .45 * YY) / 4.0) ** 2))
        T.lift(T.isa('mo_hollowshade'), np.round(1.8 * shaft, 1))


LITTER = (('mo_leaflitter', 6.8), ('mo_corkbark', 4.4), ('mo_elmbark', 4.6), ('mo_leaflitter', 5.8), ('mo_corkbark', 5.4), ('mo_elmbark', 5.6))


def ground(T, art):
    """Bare earth under last year's leaves: curled scraps of two or three pixels, thick where the three are searching, thin under the patch, with pools of light between the trunks."""
    y = YY + LIFT[art]
    d = y - (38.6 + .8 * np.sin(XX / 5.0) + .8 * (vn(XX / 2.2, 0 * XX, 1.0, 21) - .5))
    on = d >= 0
    patch = np.clip((XX - 31) / 5, 0, 1) * np.clip((d - 7) / 3, 0, 1)
    T.put(on, 'mo_leaflitter', whole(3.6 + 1.0 * (vn(XX / 3.2, y / 1.5, 1.0, 23) - .5) - .6 * patch, 2))
    for v in range(40, 68):
        for c in range(-1, 16):
            r = [float(_hash(c, v, q)) for q in (41, 42, 43, 44)]
            x = 4 * c + int(4 * r[0]) + 2 * (v % 2)
            if r[1] < (.5 if x < 33 or v < 47 else .2) and 0 <= x < N and v - LIFT[art] < N and on[v - LIFT[art], x]:
                ramp, step = LITTER[int(6 * r[2])]
                for q in range(2 + (r[3] > .55)):
                    T.dot(x + q, v - LIFT[art], ramp, step - .9 * (q == 0) - .8 * (x >= 33 and v >= 47))
    for x, v, a, b in ((22, 51.5, 8, 2.6), (5, 57, 6, 2.4), (30, 42.5, 6, 1.6)):
        T.lift(on & (((XX - x) / a) ** 2 + ((y - v) / b) ** 2 <= 1), 1.4)
    T.put(on & (d < 1), 'mo_mosswool', 4.0)


def fallen(T, art):
    """The dead elm, long down: a grey trunk lying across the back of the patch, its broken end toward us at the left."""
    up = LIFT[art]
    a, b = (35.5, 45.0 - up), (68, 41.6 - up)
    t = (XX - a[0]) / (b[0] - a[0])
    mid = a[1] + (b[1] - a[1]) * t
    u = (YY - mid) / 3.1
    on = (np.abs(u) <= 1) & (XX >= a[0] + 1.2 * np.sin(YY * 2.1))
    ridge = vn(XX / 5.5, (YY - mid) / 1.0, 1.0, 71) - .5
    T.put(on, 'mo_elmbark', whole(4.2 - 1.7 * u + 2.2 * ridge, 2))
    T.put(shifted(on, 0, 1) & ~on, 'mo_leaflitter', 1.6)
    T.put(on & (u < -.6) & (vn(XX / 2.6, 0 * XX, 1.0, 73) > .6), 'mo_mosswool', 5.0)


# ---- mayapples: flat umbrellas, drooping at both ends, cut into lobes, each on one thin stalk
LEAF = {'mid': ['.lGGGG.', 'GGdGGdG', '...t...', '...t...', '...t...'], 'wide': ['..lGGGG.', 'GGdGGGdG', '....t...', '....t...', '....t...', '....t...'], 'low': ['.lGGG.', 'GdGGdG', '..t...', '..t...'],
        'over': ['.....Gu', '...GGuu', '.GGuuu.', 'Guut...', '...t...', '...t...']}
GREEN = {'l': ('mo_rampleaf', 7.0), 'G': ('mo_rampleaf', 5.4), 'g': ('mo_rampleaf', 3.8), 'd': ('mo_rampleaf', 2.8), 't': ('mo_rampleaf', 6.4), 'u': ('mo_rampleaf', 8.2)}
MAYAPPLES = ((33, 43, 'low'), (27, 46, 'mid'), (3, 45, 'wide'), (0, 49, 'low'))

# ---- morels: pointed cones, taller than wide and widest low down, pits inside the outline, a short pale stem half in the litter
MOREL = {'king': ['..t..', '.tpt.', '.ttps', 'tptts', 'ttpts', '.tts.', '..ww.', '..ww.'], 'tall': ['..t..', '.tpt.', '.ttps', 'tptts', '.tps.', '..ww.', '..ww.'],
         'slim': ['.t..', 'tpt.', 'ttps', 'pts.', '.ww.', '.ww.'], 'mid': ['.t.', '.ps', 'tts', 'tps', 'pts', '.w.'], 'small': ['.t.', 'tts', 'tps', 'pts', '.w.']}
MTINT = {'t': ('mo_morelgrey', 6.0), 's': ('mo_morelgrey', 4.4), 'p': ('mo_morelgrey', 2.8), 'w': ('mo_morelgrey', 8.8)}
#         column, row of the foot, which, mirrored; the hind ones first; the art version shows more ground in front
KING = (40, 55)
PATCH = {False: ((58, 48, 'small', 0), (61, 54, 'mid', 1), (56, 54, 'small', 0), (60, 61, 'slim', 1), (37, 62, 'slim', 0), (43, 62, 'tall', 0), (54, 62, 'tall', 1)),
         True: ((58, 48, 'small', 0), (61, 53, 'mid', 1), (56, 54, 'small', 0), (60, 59, 'small', 0), (37, 59, 'mid', 0), (37, 66, 'slim', 1), (43, 66, 'tall', 0), (54, 63, 'tall', 1), (60, 66, 'slim', 1), (50, 66, 'small', 1))}


def morels(T, art, front):
    up = LIFT[art]
    for x, v, k, flip in PATCH[art]:
        if (v > 57) == front:
            w = len(MOREL[k][0])
            T.put((YY == v + 1 - up) & (XX >= x - 1) & (XX < x + w), 'mo_leaflitter', 2.4)
            T.sprite(MOREL[k], x, v - up, MTINT, bool(flip))


# ---- the four, 12.5 pixels to the metre: each is drawn facing left on a sheet of its own, the hips on column 32, the soles on row 60
BONE = {'gran': 3.1, 'dad': 2.75, 'mum': 3.0, 'boy': 2.5}
WHO = {'gran': dict(H=('mo_hair', 8.6), h=('mo_hair', 7.4), s=('mo_skinolive', 5.6), m=('mo_skinolive', 4.4), c=('mo_cloth_rust', 4.0), C=('mo_cloth_rust', 5.4), D=('mo_cloth_rust', 2.8), j=('mo_slickrock', 2.6), k=('mo_slickrock', 1.6), b=('mo_denim', 1.0)),
       'dad': dict(H=('mo_hair', 1.8), v=('mo_hair', 1.4), E=('mo_skinwheat', 4.6), s=('mo_skinwheat', 5.6), m=('mo_skinwheat', 4.6), c=('mo_shirtblue', 2.4), C=('mo_shirtblue', 3.8), D=('mo_shirtblue', 1.4), j=('mo_wool', 5.8), k=('mo_wool', 4.6), b=('mo_hair', 2.4)),
       'mum': dict(H=('mo_corkbark', 4.4), h=('mo_corkbark', 3.4), s=('mo_skinlight', 6.4), m=('mo_skinlight', 5.2), c=('mo_mosswool', 4.6), C=('mo_mosswool', 6.0), D=('mo_mosswool', 3.4), j=('mo_denim', 4.4), k=('mo_denim', 3.4), b=('mo_hair', 2.6)),
       'boy': dict(H=('mo_hair', 1.4), h=('mo_hair', 3.2), s=('mo_skinwheat', 5.4), m=('mo_skinwheat', 4.5), c=('mo_orange', 4.6), C=('mo_orange', 6.0), D=('mo_orange', 3.6), j=('mo_denim', 3.6), k=('mo_denim', 2.6), b=('mo_cloth_white', 6.4), B=('mo_cloth_white', 4.0))}
for _c in WHO.values():
    _c['e'] = ('mo_hair', 0)
HEAD = {'gran': {'sky': ['..HHHH..', '.sssHHH.', 'ssessHHH', '.sssshHH', '.mmsshHH', '.sssshHH', '...sshH.'], 'higher': ['..HHHHH.', 'ssssHHHH', '.sessHHH', '.sssshHH', '.mmsshHH', '.sssshHH', '...ssshh'], 'down': ['..HHHH..', '.sHHHHH.', '.ssssHHH', '.sesshHH', 'ssssshHH', '.smmshHh', '..ssshh.']},
        'dad': {'sky': ['..HHHHH.', '.ssssHHH', 'ssessHHH', '.sssvEHH', '.mmsvss.', '.ssvvss.', '.vvvss..'],
                'down': ['..HHHH..', '.HHHHHH.', '.ssHHHHH', '.sesvEHH', 'sssssvss', '.mmssvs.', '.sssvv..', '..vvv...']},
        'mum': {'sky': ['..HHHH..', '.sssHHH.', 'ssessHH.', '.ssssHh.', '.smmshH.', '.ssssHH.', '..sssHh.'],
                'down': ['..HHHH..', '.HHHHHHh', '.HssHHHh', '.sessHHh', 'sssssHhh', '.smsssh.', '...ssss.']},
        'boy': {'sky': ['..HHHHH.', '.ssHhHHH', 'ssessHhH', '.ssssHhH', '.smmsHH.', '.ssss...', '..sss...'], 'wet': ['..HHHHH.', '.ssHhHHH', 'ssmssHhH', '.ssssHhH', '.smmsHH.', '.ssss...', '..sss...'],
                'side': ['..HH.HH.', '.HHhHHHH', '.ssHHHhH', '.sesssHH', 'sssssHH.', '.smmss..', '..sss...'],
                'down': ['..HH.HH.', '.HHhHHHH', 'HHHHHhHH', '.ssHHHHH', '.sessHh.', 'sssssHH.', '.smss...']}}
#       trunk and legs: rows, first column
BODY = {'gran': (['CccccD'] * 8 + ['jjjjjj', '.jjkjj', '.jj.jj', '.jj.jj', '.bb.bb', 'bbbbbb'], 30),
        'dad': (['.ccccD'] + ['CccccD'] * 6 + ['.jjjjj', '.jjkjj', '.jj.jj', '.jj.jj', '.jj.jj', '.jj.jj', 'bbbbbb'], 29),
        'dadbent': (['.CCC......', 'CccCCC....', 'cccccCCC..', '.ccccccCC.', '.Dcccccccc', '..DDcccccc', '....Dccccc', '...jjjjjj.', '...kkkjjjj', '...kk..jjj', '...kk..jj.', '...kk..jj.', '...kk..jj.', '..bbb.bbb.'], 27),
        'mum': (['.CCC.....', '.CccC....', 'CccccD...', '.ccccD...', '.ccccD...', '.ccccD...', '..jjjjjj..', '.jjjjjkkkk.', '.jjjkkkkkbb'], 27),
        'mumbent': (['......CC.....', '.....cCCCC...', '.....ccccCC..', '.....cccccCC.', '......cccccCD', '......DcccccD', '......DccccDD', '....jjjjjjjjj', '...jjjjjjjkkk', '...kkkkkkkbbb'], 25),
        'boy': (['.ccD', 'CccD', 'CccD', 'CccD', 'CccD', 'jjjjj', 'jj.jj', 'jj.jj', 'bbb.BB'], 30),
        'squat': (['...cC..', '..cccC.', '..ccccC', '..ccccc', 'jjjjjcD', 'jjjjjjj', 'jj..jj.', 'bbbb...'], 26)}


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


ARMS = []
#       pixels of the hand from the wrist: down on the ground, on a crown or a brim, on a leaf, at the back, on a knee, in a pocket (k: its shaded edge)
HAND = {'down': ((0, 0, 's'), (-1, 1, 's'), (0, 1, 's')), 'crown': ((0, 0, 's'), (-1, 0, 's'), (0, 1, 's')), 'brim': ((0, 0, 's'), (0, 1, 's')), 'leaf': ((0, 0, 's'), (-1, 0, 's'), (0, 1, 's')),
        'back': ((0, 0, 's'), (-1, 0, 's'), (0, 1, 's')), 'knee': ((0, 0, 's'), (-1, 0, 's')), 'pocket': ((0, 0, 's'), (1, 0, 's'), (0, 1, 'k'), (1, 1, 'k'))}


def arm(S, who, a, off, side, hand, tone='C'):
    """A sleeve from shoulder a to the wrist at a + off, and the hand beyond it."""
    C, bone = WHO[who], BONE[who]
    c = a[0] + off[0], a[1] + off[1]
    e = joint(a, c, side, bone)
    ARMS.append((who, a, e, c))
    w = .62 if who == 'boy' else .75
    on = along(a, e, w) | along(e, c, w)
    if hand == 'down' and who == 'mum':                                       # a dark edge, so that the arm stands off the trunk behind it
        S.put(shifted(on, 1, 0) & ~on & (S.step >= 0), *C['D'])
    S.put(on, *C[tone])
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    for i, j, t in HAND[hand]:
        S.dot(x + i, y + j, *C[t])
    return x, y


# the hat, by the brim with its opening to her chest, and level with the crown up
HAT = {'held': ['.....b.', '.....bx', '.Ccgbbx', 'cCcgbDx', 'cccgbDx', '.ccgbDx', '...bbD.', '...b.D.', '...b.D.'], 'level': ['...ccC..', '..cccCC.', '..ccCcC.', '..ggggg.', 'bbbbbbbbb']}
STRAW = {'C': ('mo_straw', 4.4), 'c': ('mo_straw', 5.0), 'b': ('mo_straw', 7.2), 'g': ('mo_hollowshade', .8), 'D': ('mo_cloth_rust', 2.0), 'x': ('mo_cloth_rust', 3.0)}


def person(T, who, x, foot, body, head, arms, turn=False, hat=None):
    """One of the four. head: (which, first column, last row); arms: (shoulder, wrist from it, side of the elbow, hand), one that ends in 'D' is the far one."""
    S, C = Tones(), WHO[who]
    for a in arms:
        if a[-1] == 'D':
            arm(S, who, *a)
    S.sprite(BODY[body][0], BODY[body][1], 60, C)
    S.sprite(HEAD[who][head[0]], head[1], head[2], C)
    for a in arms:
        if a[-1] != 'D':
            X, Y = arm(S, who, *a)
    if hat:
        S.sprite(HAT[hat], *((X - 6, Y + 7) if hat == 'held' else (X - 6, Y + 4)), STRAW)
        for i, j, t in HAND['brim' if hat == 'held' else 'crown']:
            S.dot(X + i, Y + j, *C[t])
    ys, xs = np.nonzero(S.step >= 0)
    lo, hi = xs[ys >= 59].min(), xs[ys >= 59].max()
    lo, hi = (x + 32 - hi, x + 32 - lo) if turn else (x + lo - 32, x + hi - 32)
    T.put((YY == foot + 1) & (XX >= lo) & (XX <= hi + 1), 'mo_leaflitter', 2.4)
    for y, u in zip(ys, xs):
        T.dot(x + (32 - u if turn else u - 32), foot + y - 60, S.names[S.name[y, u]], S.step[y, u])


# ---- what happens, pose by pose
SHOULDER = (31.6, 48.0)
HELD, OVER, SET = (((32.6, 47.2), (-1.2, .2), -1, 'brim'),), ((SHOULDER, (-4.4, 1.2), -1, 'crown'),), ((SHOULDER, (-5.2, 3.0), -1, 'crown'),)
GRAN = {k: dict(body='gran', head=(h, 30, 46), arms=a, hat=t) for k, h, a, t in (('sky', 'sky', HELD, 'held'), ('cover', 'higher', OVER, 'level'), ('covered', 'higher', SET, 'level'), ('glance', 'down', SET, 'level'), ('seen', 'down', HELD, 'held'))}
GRAN_AT = {0: 'sky', 9: 'cover', 10: 'covered', 27: 'glance', 29: 'seen', 31: 'sky'}
DAD = {'reach': dict(body='dadbent', head=('down', 20, 53), arms=(((28.6, 49.0), (-1.4, 5.0), -1, 'leaf'),)), 'lift': dict(body='dadbent', head=('down', 20, 53), arms=(((28.6, 49.0), (-1.6, 3.8), -1, 'leaf'),)),
       'up': dict(body='dad', head=('sky', 28, 46), arms=(((32.4, 48.0), (1.8, 3.8), -1, 'back'),))}
DAD_AT = {0: 'reach', 2: 'lift', 5: 'reach', 7: 'lift', 9: 'reach', 16: 'up', 24: 'reach', 26: 'lift', 30: 'reach'}
MUM = {'part': dict(body='mumbent', head=('down', 23, 55), arms=(((31.4, 54.2), (-3.4, 4.8), -1, 'down'),)), 'sweep': dict(body='mumbent', head=('down', 23, 55), arms=(((31.4, 54.2), (-4.0, 4.4), -1, 'down'),)),
       'up': dict(body='mum', head=('sky', 26, 51), arms=(((29.6, 53.0), (-1.6, 4.4), -1, 'knee'),))}
MUM_AT = {0: 'part', 1: 'sweep', 4: 'part', 6: 'sweep', 8: 'part', 14: 'up', 22: 'part', 25: 'sweep', 28: 'part'}
POCKET = ((32.5, 52.6), (.3, 4.3), -1, 'pocket')
BOY = {'nose': (dict(body='squat', head=('down', 22, 55), arms=(((27.6, 55.8), (-3.2, 3.4), -1, 'down', 'D'), ((30.4, 55.4), (-3.8, 1.8), -1, 'knee'))), False)}
BOY.update({k: (dict(body='boy', head=(h, 28, 51), arms=(POCKET,)), t) for k, h, t in (('up', 'side', False), ('look', 'side', True), ('sky', 'sky', False), ('wet', 'wet', False))})
BOY_AT = {0: 'nose', 5: 'up', 7: 'look', 12: 'sky', 20: 'wet', 21: 'nose'}
DRIP = {13: 7, 14: 12, 15: 18, 16: 24, 17: 30, 18: 39, 19: 47}


def scene(p, art):
    p %= BEATS
    up = LIFT[art]
    T = Tones()
    wood(T, art)
    ground(T, art)
    elm(T, 58.5, 60.5, 2.6, 2.0, 43 - up, 5, 3.6)
    elm(T, 1.0, 2.0, 5.4, 4.4, 45 - up, 3, 3.8)
    fallen(T, art)
    for x, v, k in MAYAPPLES:
        T.sprite(LEAF[k], x, v - up, GREEN)
    d = at_pose(DAD_AT, p)
    T.sprite(LEAF['over' if d == 'lift' else 'mid'], 11, 46 - up, GREEN)
    person(T, 'dad', 22, 48 - up, **DAD[d])
    morels(T, art, False)
    T.sprite(MOREL['king'], KING[0], KING[1] - up, MTINT)
    person(T, 'gran', 50, 57 - up, **GRAN[at_pose(GRAN_AT, p)])
    b, turned = BOY[at_pose(BOY_AT, p)]
    person(T, 'boy', 32 - turned, 62 - up, turn=turned, **b)
    person(T, 'mum', 13, 62 - up, **MUM[at_pose(MUM_AT, p)])
    morels(T, art, True)
    if p in DRIP:                                                             # one drop from the wet crowns, straight onto the nose turned up to it
        for j in (0, 1):
            if DRIP[p] + j >= (up if art else 29):
                T.dot(28, DRIP[p] + j - up, 'mo_rainlight', 9.6 - 1.6 * j)
    if p == 20:
        for x, y in ((27, 47), (28, 45), (26, 50)):
            T.dot(x, y - up, 'mo_rainlight', 9.0)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the secret patch')


if __name__ == '__main__':
    skies = {'the wood in shade': [(y, pk.shade('mo_hollowshade', s)) for y, s in ((0, 2.2), (24, 2.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
