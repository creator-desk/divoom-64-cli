"""cremona-violin: a violin maker draws a curl of wood exactly as long as the apprentice draws the bow, and the cat in the shavings gets it; Italy, for 23 May 2028, on a 64x64 LED panel.

The picture. A workshop in Cremona on a sunny afternoon. Along the window violins in amber and red varnish hang by their scrolls from a cord and turn slowly: front, three-quarter, edge, back. Slanting sun falls through the brown air of the room. On the left an apprentice with short black curls and a blue jumper plays a violin in dark amber varnish, chin on it, one hand round its neck and the bow in the other. On the right, behind the bench, the maker, silver haired, in a sea green shirt and a plum apron, holds the neck of a violin without varnish and moves a small plane over its belly, away from the holding hand. Two bottles of varnish stand on a shelf. Under the end of the bench a black and white cat sleeps in a heap of shavings. On the face the plaster stands plain behind the clock and two of the violins turn at the sides.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Bow and plane start together, and for as long as the note lasts a curl of pale wood climbs out of the plane, winding higher and higher. The bow comes to its end, the note stops, and the curl breaks off, tips over and lands on the sleeping cat. The cat rises out of the shavings with yellow eyes, in a wig of long ringlets. The apprentice and the maker smile.

How the loop closes. The cat hooks the wig off with a paw, pulls it under its chin, lies down on it and presses it into the heap, which is made of nothing but such curls. Bow and plane go back to where they began, lifted, and the next note draws the next curl.

Facts and sources, for shape and habit only. Violin making in Cremona is on UNESCO's list of living heritage since 2012 and is handed down from maker to apprentice (ich.unesco.org, 00719). A violin's body is about 354 to 358 mm long and 206 to 208 mm across the lower half, 111 to 113 at the waist, 162 to 169 at the top (measurements in dealers' listings, fiddlershop.com; Yamaha gives 14 inches for a full size). From general knowledge: 59 cm with neck and scroll, a bow of about 75 cm, new violins hung up in light and air. Departures: a belly is planed before the body is closed, here the violin already has its neck, or nobody would know it; the curl is far longer than a thumb plane's.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cremona-violin'
FRAMES, SPEED = 48, 200
META = {"title": "The Violin Maker", "category": "creative",
        "description": "Afternoon sun falls into a violin maker's workshop in Cremona, where varnished violins turn on a line in the window. An apprentice draws the bow, the maker draws a curl of pale wood just as long, and a cat asleep in the shavings gets it. "
                       "#violin #cremona #pixelart"}
# the series' text pairs: light for evening, dusk, night and lamplight; dark for gold skies, pale mornings and lit walls
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new for this design
    'it_amberwall': pk.make_ramp(['#38222E', '#744830', '#B47838', '#DCA052', '#F6CE82', '#FFF0C4']),
    'it_redvarnish': pk.make_ramp(['#2C1024', '#6A2024', '#A83E20', '#DC7428', '#F8B04C', '#FFE49C']),
    'it_whitewood': pk.make_ramp(['#6A4650', '#A67A62', '#D8AE78', '#F2D49C', '#FDEBC4', '#FFFAE8']),
    'it_duskcat': pk.make_ramp(['#140E1E', '#261E34', '#443A54', '#7C6E84', '#CFC2C4', '#FFF8EC']),
    # ---- from the opener of Italy, unchanged
    'it_afternoon': pk.make_ramp(['#2C6690', '#5493B0', '#86BCC6', '#B6D6CE', '#E4E4CA', '#FFF0CE']),
    'it_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'it_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'it_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'it_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'it_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'it_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'it_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'it_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'it_seagreen': pk.make_ramp(['#0A2C40', '#14505C', '#2C7E7C', '#66AC98', '#ACD4B4', '#F0F6D6']),
    'it_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'it_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
})
# drawn in quarter steps
FINE = ('it_seagreen', 'it_afternoon', 'it_amberwall',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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


# ---- the plan of each version

# o: rows by which people, bench and cat stand lower than in the art; hang: middle column, row of the scroll and place in the turn of each violin on the line
PLAN = {
    True: dict(o=0, hang=[(5, 3, 0), (16, 4, 5), (27, 4, 0), (37, 4, 6), (48, 4, 2), (59, 3, 0)]),
    False: dict(o=5, hang=[(4, 3, 0), (59, 3, 1)]),
}


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


# ---- the room

def beams(art):
    """How much sun falls through the air at each pixel: slanting shafts from the window at the upper left."""
    o = PLAN[art]['o']
    u = XX - .9 * (YY - 24 - o)
    out = np.zeros((N, N))
    for a, b, s in ((-14, -4, .8), (2, 12, 1.0), (17, 24, .7)):
        out = np.maximum(out, s * np.clip(np.minimum(u - a, b - u) / 2.0, 0, 1))
    return whole(out * np.clip((YY - (24 if art else 26)) / 3.0, 0, 1), 4)


def room(im, T, art):
    """The window with its sill, and the plaster under it; on the face the plaster also stands between two windows, plain behind the clock."""
    im[:] = colours('it_afternoon', whole(np.interp(YY, [2, 10, 22], [1.5, 2.5, 4.9]), 4))
    low = 2.3 - .7 * ease((XX - 30) / 34.0) - .02 * np.abs(YY - 24)
    if art:
        T.put(YY >= 23, 'it_amberwall', whole(low + 1.3 * beams(art), 4))
        T.put(box(0, 0, 63, 0), 'it_honeywood', 1.4)
        T.put(box(0, 23, 63, 23), 'it_honeywood', 7.0)
        T.put(box(0, 24, 63, 24), 'it_honeywood', 3.8)
        T.put(box(0, 25, 63, 25), 'it_amberwall', 1.6)
        return
    k = ease((YY - 22) / 14.0)
    u = XX - .9 * YY                                            # the same sun, faint on the plaster behind the clock
    glow = np.maximum(np.clip(np.minimum(u + 8, 7 - u) / 5.0, 0, 1), .7 * np.clip(np.minimum(u - 14, 27 - u) / 5.0, 0, 1))
    T.put((YY >= 25) | ((XX >= 10) & (XX <= 53)), 'it_amberwall', whole((2.1 + .5 * glow) * (1 - k) + (low + 1.3 * beams(art)) * k, 4))
    for a, b, x in ((0, 9, 9), (54, 63, 54)):
        T.put(box(x, 0, x, 24), 'it_honeywood', 5.6 if x == 54 else 3.0)
        T.put(box(a, 0, b, 0), 'it_honeywood', 1.4)
        T.put(box(a, 25, b, 25), 'it_honeywood', 7.0)
        T.put(box(a, 26, b, 26), 'it_honeywood', 3.8)


# ---- the violins on the line, in eight views of a turn. s scroll, S its shade, p peg, k black wood, a varnish, l lit, d shaded, f sound hole, b bridge, w neck
FRONT = ['...s...', '..sSs..', '..pS...', '...Sp..', '...k...', '...k...', '...k...', '..lka..', '.llkaa.', '.llkaa.', '.lakad.', '..laa..', '..faf..', '.llaaa.', 'lllaaaa', 'llataad', 'laataad', '.aatdd.', '..add..']
QUART = ['...s...', '..sSs..', '..pS...', '...Sp..', '...k...', '...kw..', '...kw..', '..lkad.', '.llkad.', '.llkad.', '..akdd.', '..lad..', '..faf..', '.llaad.', 'lllaadd', 'laataad', 'laatadd', '.aatdd.', '..add..']
EDGE = ['..ss...', '..sSs..', '...S...', '...Sp..', '...kw..', '...kw..', '...kw..', '..lkdw.', '..lad..', '..lad..', '..lad..', '..lad..', '..lad..', '..lad..', '..lad..', '..lad..', '..lad..', '..lad..', '...d...']
BQUART = ['...s...', '..sSs..', '..pS...', '...Sp..', '...w...', '...w...', '...w...', '..lwad.', '.llaad.', '.lladd.', '..lad..', '..lad..', '..lad..', '.llaad.', 'lllaad.', 'llaaadd', 'llaaadd', '.laadd.', '..add..']
BACK = ['...s...', '..sSs..', '..pS...', '...Sp..', '...w...', '...w...', '...w...', '..lwa..', '.llcaa.', '.llcaa.', '.lacad.', '..lca..', '..lca..', '.llcaa.', 'lllcaaa', 'llacaad', 'laacaad', '.aacdd.', '..add..']
VIEWS = [(FRONT, 0), (QUART, 0), (EDGE, 0), (BQUART, 0), (BACK, 0), (BQUART, 1), (EDGE, 1), (QUART, 1)]
HUES = ['it_varnish', 'it_redvarnish', 'it_varnish', 'it_redvarnish', 'it_varnish', 'it_redvarnish']


def varnished(name, up=0.0):
    return dict(s=(name, 4.6 + up), S=(name, 3.0 + up), p=('it_hair', .8), k=('it_hair', 1.0), a=(name, 6.0 + up), l=(name, 7.4 + up), d=(name, 4.4 + up), f=(name, 4.9 + up), w=(name, 5.4 + up), c=(name, 4.8 + up), t=(name, 2.2))


def line(T, art, p):
    """The cord, and the violins that hang from it by their scrolls and turn."""
    H = PLAN[art]['hang']
    for x in range(N):
        if art or not 9 <= x <= 54:
            T.dot(x, 1 if x < 10 or x > 53 else 2, 'it_haywood', 2.6)
    for x, y, _ in H:
        T.put(box(x, 2, x, y - 1), 'it_haywood', 2.0)
    for i, (x, y, at) in enumerate(H):
        rows, flip = VIEWS[(at + (p + 3 * i) // 4) % 8]
        T.sprite(rows, x - 3, y + len(rows) - 1, varnished(HUES[i]), flip=bool(flip))


# ---- the bench, the violin in the white
WHITE = ['..lllll....................',
         '.lmmmmml....lllll..........',
         'lmmmmmmmlllmmmmmml.........',
         'lmmmmmmffffmmmmmmm......oo.',
         'mccccccccccccccccnnnnnnoOo.',
         'mmmmmmmffffmmmmmmddddddoo..',
         'mmmmmmmdddmmmmmmd..........',
         'rmmmmmdrrrrmmmmdr..........',
         '.rdddrr...rrdddr...........',
         '..rrr.......rrr............']


def bench(T, art):
    o = PLAN[art]['o']
    top = poly([(23, 56 + o), (27, 46 + o), (64, 46 + o), (64, 56 + o)])
    T.put(top, 'it_honeywood', whole(2.7 - .5 * ((YY - o) % 4 == 1) + 1.4 * beams(art), 2))
    T.put(top & (YY == 46 + o), 'it_honeywood', 4.4)
    T.put(box(23, 56 + o, 63, 57 + o), 'it_honeywood', whole(5.6 - 1.6 * (YY == 57 + o), 2))
    T.put(box(25, 58 + o, 63, 63), 'it_honeywood', whole(1.2 + .4 * (XX % 13 == 0), 2))
    for x in (30, 46):                                          # drawers
        T.put(box(x, 59 + o, x + 13, 62 + o), 'it_honeywood', whole(2.0 + .7 * (YY == 59 + o), 2))
        T.put(box(x + 6, 60 + o, x + 7, 60 + o), 'it_lamp', 4.0)
    T.put(box(25, 58 + o, 27, 63), 'it_honeywood', whole(3.4 - (XX - 25) * .7, 2))


def white_violin(T, art):
    o = PLAN[art]['o']
    ink = dict(l=('it_whitewood', 8.0), m=('it_whitewood', 6.2), c=('it_whitewood', 5.4), n=('it_whitewood', 7.6), o=('it_whitewood', 7.8), O=('it_whitewood', 4.4), f=('it_whitewood', 1.4), d=('it_whitewood', 5.6), r=('it_whitewood', 2.6))
    on = T.copy().sprite(WHITE, 25, 54 + o, ink)
    T.lift((shifted(on, -1, 1) | shifted(on, 0, 1)) & ~on & (YY < 56 + o), -1.4)
    T.sprite(WHITE, 25, 54 + o, ink)


# ---- people. s skin, S its shade, l lit; h hair, H its light; e eye; n nose; m mouth; c its corner; d a shut eye; b brow
def skin(v):
    return dict(s=('it_skin', v), l=('it_skin', v + .7), S=('it_skin', v - .8), n=('it_skin', v + 1.0), m=('it_skin', v - (2.2 if v > 5.5 else 1.7)), c=('it_skin', v - .8), d=('it_skin', v - 1.7), e=('it_hair', 0.0))


MAKER = ['...hhhhh...',
         '..hhhhhhhh.',
         '.hHhhhhhhh.',
         '.hHHHhhhhh.',
         '.hhhhHHsss.',
         '.HhhHsbbsl.',
         '.hHhssssss.',
         '.hHhSsssel.',
         '.hhSsssssss',
         '..hssssssn.',
         '...sssssss.',
         '...ssssssl.',
         '....sssss..']
YOUNG = ['...hhhhhh..',
         '..hhHhhhhh.',
         '.hhhhhHhhhh',
         '.hHhhhhhhhh',
         '.hhhhhhhss.',
         '.hhhssbbsl.',
         '.hhsssssll.',
         '..hSSsssel.',
         '...Sssssssn',
         '...ssssssl.',
         '...sssssss.',
         '...ssssssl.',
         '....sssss..']
MINK = dict(skin(7.2), h=('it_hair', 9.2), H=('it_hair', 8.2), b=('it_hair', 7.6))
YINK = dict(skin(4.3), h=('it_hair', .8), H=('it_hair', 2.2), b=('it_skin', 2.2))


def head(T, rows, ink, x, y, eye='on', mood='flat', left=False):
    """A head in profile with its first row at y. Eye: on, down, shut; mood: flat, glad."""
    r = [list(q) for q in rows]
    i, j = 8, 7
    if eye == 'down':
        r[j][i], r[j + 1][i] = 'S', 'e'
    elif eye == 'shut':
        r[j][i] = r[j][i - 1] = 'd'
    r[10][9] = 'm'
    if mood == 'glad':
        r[10][8] = 'm'
        r[10 if eye == 'down' else 9][7] = 'c'
    T.sprite([''.join(q) for q in r], x, y + len(r) - 1, ink, flip=left)


def limb(T, a, b, c, sleeve, cuff, hand, wide=2.0, bare=None):
    """An arm from shoulder a over elbow b to wrist c: sleeve, cuff and hand, each (ramp, step). bare: the skin of a forearm whose sleeve is rolled up; the cuff then sits at the elbow."""
    a, b, c = (np.array(q, float) for q in (a, b, c))
    name, v = sleeve
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    q = c + d * 1.9
    if bare:
        low = thick(b, c, wide * .75, wide * .6)
        T.put(low, *bare)
        T.lift(low & ~shifted(low, 0, 1), .7)
        T.lift(low & ~shifted(low, 0, -1), -.9)
        on = thick(a, b, wide, wide * .95)
    else:
        on = thick(a, b, wide, wide * .9) | thick(b, c, wide * .9, wide * .75)
    T.put(on, name, v)
    T.lift(on & ~shifted(on, 0, 1), .7)
    T.lift(on & ~shifted(on, 0, -1), -.9)
    e = b + d * wide * .9 if bare else c
    T.put(thick(e - d * .5, e, wide * .85, wide * .85), *cuff)
    on = thick(q - d * .5, q + d * .5, 1.4, 1.3)
    T.put(on, *hand)
    T.lift(on & ~shifted(on, 0, 1), .7)


def body(T, pts, name, v):
    on = poly(pts)
    T.put(on, name, whole(v - .7 * (on & (~shifted(on, -1, 0) | ~shifted(on, 1, 0))) + .7 * (on & ~shifted(on, 0, 1)), 2))
    return on


PLAYED = ['.lll....ll..............',
          'laaal..laal.........ss..',
          'aaaaalfaaaal......p.sSs.',
          'daaaaaaakkkkkkkkkkkkSSs.',
          'aaaaaafaaaadwwwwwwwwwS..',
          'daaad..daad........p....',
          '.ddd....dd..............']


def bow(T, x, y):
    """The bow with its frog at (x, y), rising to the right: the stick, the hair under it and the dark tip."""
    for i in range(26):
        u, v = x + .82 * i, y - .57 * i
        T.dot(u, v + 1, 'it_whitewood', 8.0)
        T.dot(u, v, 'it_varnish', 1.2)


def apprentice(T, art, p):
    o = min(PLAN[art]['o'], 4)
    s = at_pose(BOW, p)
    shirt, cuff, hand = ('it_paint_blue', 4.2), ('it_paint_blue', 6.6), ('it_skin', 4.8)
    T.put(box(3, 50 + o, 14, 63), 'it_denim', 2.0)
    body(T, [(1, 40 + o), (4, 37 + o), (13, 37 + o), (17, 40 + o), (16, 53 + o), (2, 53 + o)], *shirt)
    T.put(box(6, 35 + o, 10, 37 + o), 'it_skin', 3.4)
    head(T, YOUNG, YINK, 1, 23 + o, eye=at_pose(YEYE, p), mood=at_pose(YMOOD, p))
    limb(T, (15, 42 + o), (21, 48 + o), (26, 42 + o), shirt, cuff, hand)
    ink = dict(varnished('it_redvarnish', -.8), l=('it_redvarnish', 7.8), d=('it_redvarnish', 3.0), w=('it_redvarnish', 4.0), s=('it_redvarnish', 6.4), S=('it_redvarnish', 4.0))
    for i in range(24):
        T.sprite([r[i] for r in PLAYED], 10 + i, 42 + o - i // 7, ink)
    T.put(box(26, 38 + o, 27, 40 + o), *hand)
    fx, fy = 14.6 - 7.4 * s, 41.2 + o + 4.8 * s
    bow(T, fx, fy)
    limb(T, (3, 41 + o), (-1 - s, 46 + o + s), (fx - 2, fy + 1), ('it_paint_blue', 5.0), cuff, hand)


def shelf(T, art):
    """A shelf behind the maker with two bottles of varnish."""
    o = PLAN[art]['o']
    ink = dict(c=('it_whitewood', 3.0), g=('it_redvarnish', 5.0), G=('it_redvarnish', 7.4), v=('it_varnish', 5.4), V=('it_varnish', 7.8), d=('it_redvarnish', 3.0))
    T.sprite(['.c.', '.g.', 'Ggg', 'Ggd', 'Ggd'], 57, 34 + o, ink)
    T.sprite(['.c..', 'Vvv.', 'Vvvv', 'Vvvv'], 61, 34 + o, ink)
    T.put(box(56, 35 + o, 63, 35 + o), 'it_honeywood', 4.4)
    T.put(box(56, 36 + o, 63, 36 + o), 'it_amberwall', .8)


def maker(T, art, p):
    o = PLAN[art]['o']
    shirt = ('it_seagreen', 4.6)
    body(T, [(45, 47 + o), (46, 41 + o), (50, 38 + o), (59, 38 + o), (63, 41 + o), (64, 47 + o)], *shirt)
    T.put(poly([(48, 47 + o), (49, 41 + o), (57, 41 + o), (58, 47 + o)]), 'it_cloth_plum', whole(2.2 + 1.0 * (YY == 41 + o), 2))
    for a, b in (((50, 41 + o), (51, 38 + o)), ((56, 41 + o), (55, 38 + o))):
        T.put(thick(a, b, .7, .7), 'it_cloth_plum', 2.4)
    T.put(box(51, 45 + o, 55, 45 + o), 'it_cloth_plum', 3.4)
    T.put(box(49, 37 + o, 53, 39 + o), 'it_skin', 6.2)
    head(T, MAKER, MINK, 44, 26 + o - at_pose(MLIFT, p), eye=at_pose(MEYE, p), mood=at_pose(MMOOD, p), left=True)


def arms(T, art, p):
    """The far arm with the plane, the near one that holds the neck."""
    o = PLAN[art]['o']
    x = int(round(41 - 6 * at_pose(TOOL, p)))
    shirt, cuff, hand = ('it_seagreen', 4.2), ('it_seagreen', 6.6), ('it_skin', 7.2)
    T.sprite(['.kk..', 'gkkkk'], x - 2, 48 + o - at_pose(RAISED, p), dict(g=('it_lamp', 6.0), k=('it_hair', 2.6)))
    limb(T, (47, 42 + o), (45 - (41 - x) * .3, 44.5 + o), (x + 2, 45.4 + o - at_pose(RAISED, p)), shirt, cuff, hand, bare=('it_skin', 6.4), wide=1.8)
    limb(T, (61, 42 + o), (61, 50 + o), (49.5, 51.5 + o), ('it_seagreen', 5.0), cuff, ('it_skin', 7.6), bare=('it_skin', 6.8))


# ---- the shavings and the cat
def ringlet(T, pts, long=99, wide=1.5, turn=4.0, up=0.0):
    """A curl of wood that winds along a line through pts for `long` pixels, `wide` to each side, one turn in `turn` pixels: pale where it comes toward us, brown where it goes behind."""
    pts = np.array(pts, float)
    d = np.hypot(*(pts[1:] - pts[:-1]).T)
    at = np.concatenate([[0], np.cumsum(d)])
    for back in (True, False):
        for t in np.arange(0, min(long, at[-1]) + .01, .25):
            x, y = np.interp(t, at, pts[:, 0]), np.interp(t, at, pts[:, 1])
            i = min(len(d) - 1, int(np.searchsorted(at, t, 'right') - 1))
            n = np.array([-(pts[i + 1] - pts[i])[1], (pts[i + 1] - pts[i])[0]]) / d[i]
            a = t * 2 * np.pi / turn
            if (np.cos(a) < 0) == back:
                T.dot(x + wide * np.sin(a) * n[0], y + wide * np.sin(a) * n[1], 'it_whitewood', 4.4 + up if back else 8.6 + up)


# the heap: its top, the curls by letter (l lit, m, d turned away) and where each lies; the last ones lie before the cat
TOP = [(-1, 54), (3, 52), (8, 51), (15, 52), (19, 52), (23, 55), (26, 59), (29, 63)]
CURLS = {'long': ['.lll..lll.', 'lmmml.lmml', 'lm.dmlm.dm', 'md..dmm..d', '.d...d....'],
         'coil': ['.llll.', 'lmmmml', 'lm..dm', 'lm.l.m', 'dmmm.d', '.dd...'],
         'loop': ['..lll.', '.lmmml', 'lm...m', 'lm..md', '.mmm..'],
         'wave': ['lll....', '.mmll..', '...mmll', '.....md'],
         'hook': ['l....', 'lm...', '.lm.l', '.dmlm', '..md.'],
         'bent': ['.llll', 'lmmmd', 'lm...', 'dm...']}
HEAP = [('long', 3, 50), ('loop', -3, 52), ('hook', 14, 50), ('coil', 19, 50), ('hook', -2, 56), ('bent', 22, 59),
        ('coil', -3, 59), ('wave', 4, 60), ('loop', 9, 60), ('long', 15, 61)]


def heap(T, art, p, front=False):
    """The shavings: curls of pale wood, each with brown shade round it and in its windings."""
    o = min(PLAN[art]['o'], 3) + (not art and not front)
    if not front:
        T.put(YY >= np.interp(XX, [q[0] for q in TOP], [q[1] for q in TOP]) + o, 'it_whitewood', 1.6)
    ink = dict(l=('it_whitewood', 7.8), m=('it_whitewood', 5.8), d=('it_whitewood', 4.0))
    edge = dict.fromkeys('lmd', ('it_whitewood', 1.0))
    for kind, x, y in HEAP[6:] if front else HEAP[:6]:
        r = CURLS[kind]
        for dx, dy in ((0, 1), (1, 0), (-1, 0)):
            T.sprite(r, x + dx, y + o + len(r) - 1 + dy, edge)
        T.sprite(r, x, y + o + len(r) - 1, ink)


CAT = ['...lllll........',
       '.llggggglll.....',
       '.lgggggggggg....',
       'lggggggggggg....',
       'gggggggggggg....',
       'gggggggggggG....',
       'ggggggwwwwGG....',
       '.ggGGGwWwwG.....']
CATHEAD = {'sleep': ['.g.....g.', '.gg...gg.', 'lgggggggG', 'lgggggggG', 'gddgggddG', 'gggwpwggG', '.gwwwwwg.'],
           'twitch': ['.......g.', '.g....gg.', 'lgggggggG', 'lgggggggG', 'gddgggddG', 'gggwpwggG', '.gwwwwwg.'],
           'awake': ['.g.....g.', '.gg...gg.', 'lgggggggG', 'lgggggggG', 'gyegggyeG', 'gyygggyyG', 'gggwpwggG', '.gwwwwwg.', '..gwwwg..'],
           'up': ['.g.....g.', '.gg...gg.', 'lgggggggG', 'gyegggeyG', 'gyygggyyG', 'gggwpwggG', '.gwwwwwg.', '..gwwwg..'],
           'left': ['.g.....g.', '.gg...gg.', 'lgggggggG', 'leygggeyG', 'gyygggyyG', 'gggwpwggG', '.gwwwwwg.', '..gwwwg..']}


def cat(T, art, p):
    """The cat, and what becomes of the curl that falls on it. Awake it lifts its head out of the shavings."""
    f = 60 + min(PLAN[art]['o'], 3)
    ink = dict(g=('it_duskcat', 1.8), l=('it_duskcat', 4.4), G=('it_duskcat', .6), w=('it_duskcat', 8.6), W=('it_duskcat', 7.2), p=('it_flesh', 5.4), d=('it_duskcat', 5.6), y=('it_lamp', 6.4), e=('it_hair', 0.0))
    T.sprite(CAT, 1, f, ink)
    kind, up = at_pose(HEADS, p)
    head_ = CATHEAD[kind]
    top = f - 7 - up
    if up > 1:
        T.sprite(['lgwwwgG', 'lggwwgG', 'lgggggG', 'lgggggG', 'lgggggG', 'lgggggG', 'lgggggG', 'lgggggG'], 12, f, dict(ink, w=ink['W']))
    T.sprite(head_, 11, top + len(head_) - 1, ink)
    lies = at_pose(CURL, p)
    curl = dict(l=('it_whitewood', 9.0), m=('it_whitewood', 6.8), d=('it_whitewood', 4.4))
    if lies == 'wig':
        for dx, dy in ((1, 0), (-1, 0), (0, 1)):
            T.sprite([r if j > 2 else '' for j, r in enumerate(WIG)], 8 + dx, top + 8 + dy, dict.fromkeys('lm', ('it_whitewood', .6)))
        T.sprite(CATHEAD[kind], 11, top + len(CATHEAD[kind]) - 1, ink)
        T.sprite(WIG, 8, top + 8, curl)
    if lies in LIES:
        rows, x, y = LIES[lies]
        T.sprite(rows, x, f + y, curl)
    if at_pose(PAW, p):
        x, y = at_pose(PAW, p)
        T.sprite(['.ww', 'gww', 'gg.', 'gg.', 'gg.'], x, f + y, ink)


# where the curl lies on the cat, from its feet up: over its head, or pulled down, under its chin, sinking into the heap
ROLL = ['.lll.lll.lll.ll', 'lmmmlmmmlmmmlmm', 'dmddmmddmmddmmd']
LIES = {'slip': (['lm...........ml', '.lml.......lml.', '.dmllmlllmllmd.', '..ddmmddmmddm..'], 8, 0), 'under': (ROLL, 8, 2), 'sunk': (ROLL, 8, 3)}
AIR = {'cut': [(33, 42), (31, 27)], 'tilt': [(33, 40), (22, 30)], 'fly': [(31, 43), (17, 37)], 'drop': [(24, 47), (10, 44)]}


WIG = ['...ll.lll.ll...',
       '.lmmdlmmmlmmml.',
       'lmd.md.d.dm.dml',
       'md...........lm',
       '.ml..........md',
       'lm..........lm.',
       'md...........ml',
       '.ml.........lm.',
       'lmd..........m.']


def wound(T, pts, long, wide=1.7):
    """A curl with a dark edge, so that it stands out on wood and wool."""
    before = T.step.copy(), T.name.copy()
    ringlet(T, pts, long, wide, 4.4)
    on = (T.step != before[0]) | (T.name != before[1])
    T.lift((shifted(on, 0, 1) | shifted(on, 1, 0)) & ~on, -1.6)


def shaving(T, art, p):
    """The curl on the plane, taller the longer the stroke lasts; then loose in the air."""
    o = PLAN[art]['o']
    u, kind = at_pose(TOOL, p), at_pose(CURL, p)
    x = int(round(41 - 6 * u))
    if kind == 'grow' and u > 0:
        wound(T, [(x - 2, 46 + o), (x - 2.5, 40 + o), (x - 1, 33 + o), (x - 3, 26 + o)], 2 + 14 * u)
    if kind in AIR:
        (ringlet if kind == 'drop' else wound)(T, [(a, b + o) for a, b in AIR[kind]], 16, 1.7)


# ---- the tale, by pose
TOOL = {0: .3, 1: .4, 2: .5, 3: .6, 4: .7, 5: .8, 6: .9, 7: 1.0, 22: .85, 23: .65, 24: .45, 25: .25, 26: .1, 27: 0, 29: .075, 30: .15, 31: .225}
BOW = TOOL
RAISED = {0: 0, 21: 1, 28: 0}                                                   # the plane is carried back above the wood
CURL = {0: 'grow', 8: 'cut', 9: 'tilt', 10: 'fly', 11: 'drop', 12: 'wig', 18: 'slip', 19: 'under', 22: 'sunk', 24: 'gone', 28: 'grow'}
HEADS = {0: ('sleep', 0), 12: ('twitch', 0), 13: ('awake', 3), 14: ('awake', 7), 15: ('up', 7), 17: ('left', 7), 18: ('awake', 4), 19: ('sleep', 2), 21: ('sleep', 0)}
PAW = {0: None, 17: (8, -8), 18: (8, -5), 19: None}
YEYE = {0: 'on', 3: 'shut', 9: 'on', 12: 'down', 23: 'on'}
YMOOD = {0: 'flat', 13: 'glad', 24: 'flat'}
MEYE = {0: 'down', 9: 'on', 12: 'down', 25: 'down'}
MMOOD = {0: 'flat', 14: 'glad', 25: 'flat'}
MLIFT = {0: 0, 10: 1, 24: 0}


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    T = Tones()
    room(im, T, art)
    line(T, art, p)
    shelf(T, art)
    maker(T, art, p)
    bench(T, art)
    white_violin(T, art)
    arms(T, art, p)
    apprentice(T, art, p)
    heap(T, art, p)
    cat(T, art, p)
    heap(T, art, p, True)
    shaving(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'violins in the window')


if __name__ == '__main__':
    skies = {'plaster': [(4, pk.shade('it_amberwall', 2.5)), (25, pk.shade('it_amberwall', 2.5))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
