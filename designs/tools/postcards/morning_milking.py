"""morning-milking: a farmer pours milk for the barn cats, one is missing, and the cow brings the kitten down to the dish on its own head and up to bed again; Wisconsin, for Saturday 29 January 2028, on a 64x64 LED panel.

The picture. A low wooden barn before dawn. Hay lies on the loft beam and hangs over its edge; an electric lamp under a green enamel shade lights old boards and straw. At the left stands an open door: deep blue snow, a fence with snow on its rail, a line of woods and the first pale streak of day. Two black and white cows stand side by side and look to the left. The near one has a black head with a white blaze and a white belt; the other, white in the face and black in the neck, looks over its neighbour's back. A farmer in a green jacket, plum hat, blue trousers and brown rubber boots holds a tin pail. Three cats wait round a flat pan: a grey tabby, a white one with rust patches, a black one with its tail up. The fourth, an apricot kitten, lies asleep on the near cow's back and rises and sinks with its breathing.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; even poses show one frame, odd poses two). The farmer pours (2-5) and the tabby and the white cat drink (5-8). One is missing: the farmer looks into the pail (10-11) and up at the loft (12-14), the white cat looks up at the cow (9-10). The kitten has woken from the splash (8), walks along the cow's back (9-11) and sits down between its ears (12). The cow lowers its head like a lift (13-17), the farmer's mouth falls open, and the kitten leans over the cow's nose and drinks (18-20) while the cow holds its breath.

How the loop closes. The cow lifts its head with the kitten on it (22-27), and the kitten breathes out a cloud as big as itself. It walks back, turns round and curls up where it lay (27-31). The cats empty the pan in view (20-25) and sit up again, and the farmer still has the pail: the next round is poured. The black cat has only watched and is first in line for that one.

The face. The loft beam lies on row 24 instead of 7, so clock and date stand on the dark boards of the loft with the light text pair; the stable stands 9 rows lower, the pan and the cats 3. Nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts, from written sources (Holstein Association USA, fact sheet; Wikipedia on the Holstein Friesian and on the Wisconsin dairy barn; Michigan State University Extension on barns in winter). A grown Holstein stands about 1.47 m at the shoulder. The cows' own warmth heats a winter barn, and each gives off some 14 litres of water vapour a day, so their breath shows.

Sizes. About 18 px to the metre. The near cow is 26 px at the shoulder without its hooves, which stand in straw, for 1.47 m; the farmer 35 px with hat and boots, about 1.85 m; the pail 6 px, 0.3 m. The cats sit 12 px high, about a third too large, and the kitten is 9 px long, about 0.4 m, or neither would read.

Where it departs from them. The cows stand loose, without stanchions, rails or milking gear. A cow that let a kitten ride on its head would be a patient one. Grown barn cats live on more than milk. No real farm is meant: no name, no mark, no ear tag number.

Helpers: `at_pose`, `thick`, `round_off`, `barn`, `loft`, `door`, `cow_head`, `low`, `cow`, `other`, `cats`, `kitten`, `dish`, `limb`, `farmer`, `stream`, `puff`, `breath`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'morning-milking'
FRAMES, SPEED = 48, 200
META = {"title": "Morning Milking", "category": "creative",
        "description": "Before dawn in a warm Wisconsin barn: black and white cows steam in the lamplight, blue snow lies past the open door, and a farmer pours milk for the barn cats. One is missing, until the cow brings the kitten down on its head. "
                       "#dairyfarm #barncats #pixelart"}
# the series' light text pair, here on dark loft boards
TEXT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- made for this design
    'wi_apricotcat': pk.make_ramp(['#3E1E28', '#84482E', '#C67E40', '#EDAE68', '#FBD8A2', '#FFF4DC']),
    'wi_barnboard': pk.make_ramp(['#1C1024', '#40262E', '#6C463A', '#A0724E', '#CEA270', '#F2DAAA']),
    'wi_bedding': pk.make_ramp(['#2A1A30', '#5C4038', '#977044', '#CC9E58', '#EECB88', '#FFF2CC']),
    'wi_breath': pk.make_ramp(['#3A3A58', '#62627E', '#908EA2', '#BCB6BC', '#E2DACF', '#FFF8EA']),
    'wi_cownose': pk.make_ramp(['#2C1C30', '#5E4452', '#94707A', '#C49C9C', '#E6C8C0', '#FFF4EC']),
    'wi_tabby': pk.make_ramp(['#1C1A28', '#3C3A48', '#66626C', '#96908E', '#C8C0B2', '#F4ECDC']),
    # ---- from the opener of the series
    'wi_beforedawn': pk.make_ramp(['#0C1430', '#1A2A5A', '#2E4C86', '#5478AC', '#8EAACA', '#D2DAE0']),
    'wi_chocolate': pk.make_ramp(['#140A10', '#2C161A', '#4C2822', '#74422E', '#A87450', '#E0B894']),
    'wi_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'wi_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'wi_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'wi_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'wi_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'wi_holstein': pk.make_ramp(['#100E1A', '#2C2834', '#6C5E62', '#B4A296', '#E8DAC4', '#FFF8E8']),
    'wi_lampamber': pk.make_ramp(['#241026', '#5A2A2A', '#A05A2A', '#DC9438', '#FACA74', '#FFF4CC']),
    'wi_nightsnow': pk.make_ramp(['#101A3C', '#20305A', '#384E7C', '#5C76A0', '#92A6C2', '#D4DCE4']),
    'wi_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'wi_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'wi_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'wi_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'wi_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'wi_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'wi_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
})
# drawn in quarter steps
FINE = ('wi_beforedawn', 'wi_lampamber', 'wi_nightsnow',)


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


# ---- the plan of each version, in rows: up is how much lower the stable stands on the face, near how much lower the dish and the cats; beam: the loft beam's first row; door: the top of the open door
PLAN = {True: dict(up=0, near=0, beam=7, door=13),
        False: dict(up=9, near=3, beam=24, door=28)}
FOOT = 46          # the foot of the wall in the art


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def round_off(T, on, up=.7, down=.8):
    """A lit upper edge and a shaded lower one for the shape `on`, one pixel each."""
    T.lift(on & ~shifted(on, 0, 1), up)
    T.lift(on & ~shifted(on, 0, -1), -down)


# ---- the barn
BOARDS = [-4, 4, 12, 21, 28, 36, 43, 51, 58, 66]
LAMP = 23          # the column of the lamp


def barn(T, art):
    P = PLAN[art]
    d, b = P['up'], P['beam']
    k = np.searchsorted(BOARDS, XX, 'right')
    start = np.array([-9] + BOARDS)[k]
    grain = .5 * (vn(XX + 9 * k, YY / 9.0, 1.6, 8) - .5) + .5 * (_hash(k, 0 * k, 5) - .5)
    r = np.hypot((XX - LAMP - 6) * .62, YY - (b + 16))
    T.put(YY >= 0, 'wi_barnboard', 2.3 + 2.7 * np.exp(-(r / 19.0) ** 2) + grain - .8 * (XX == start))
    # the loft over the beam: boards in the dark
    T.put(YY < b, 'wi_barnboard', 2.0 + .5 * grain - .45 * (XX == start) + (0 if art else .03 * YY))
    # floor: concrete with straw
    f = YY >= FOOT + d
    s = 3.5 + 1.6 * np.exp(-(((XX - 30) / 26.0) ** 2 + ((YY - 59 - P['near']) / 9.0) ** 2)) + 1.6 * (vn(XX, YY, 2.2, 21) - .5) + 1.2 * (vn(XX / 2.6, YY, 1.3, 4) - .5)
    T.put(f, 'wi_bedding', whole(s, 1))
    T.put(YY == FOOT + d, 'wi_bedding', 1.6)
    T.put(YY == FOOT + d - 1, 'wi_barnboard', 1.4)


def loft(T, art):
    """The beam with hay hanging over its edge, and the electric lamp under it."""
    b = PLAN[art]['beam']
    T.put(box(0, b, 63, b + 3), 'wi_barnboard', whole(3.4 + .8 * (vn(XX / 5.0, YY, 1.4, 12) - .5), 2))
    T.put(box(0, b, 63, b), 'wi_barnboard', 5.0)
    T.put(box(0, b + 3, 63, b + 3), 'wi_barnboard', 1.6)
    top = 2.4 + 3.4 * vn(XX, 0 * XX, 7.0, 3) if art else b - .4 - 9.0 * np.clip((XX - 57) / 6.0, 0, 1) - 5.0 * np.clip((5 - XX) / 5.0, 0, 1)
    on = (YY >= top) & (YY < b)
    T.put(on, 'wi_bedding', 3.4 if art else whole(4.4 + 3.4 * (vn(XX - YY, YY, 1.5, 6) - .5), 1))
    for n in range(170):                                                  # single straws, one shade each, lying every way
        x, y, v = _hash(n, 1, 3) * 64, _hash(n, 2, 3) * (b + (1.6 if art else .6)), _hash(n, 3, 3)
        if not art and 8 < x < 56:                                         # nothing stands up behind the date
            y = b + 1.0
        if art or b - y < 10:
            dx, dy = 1.4 + 1.6 * _hash(n, 4, 3), 1.5 * (_hash(n, 5, 3) - .5)
            near = shifted(on, 0, -1) | shifted(on, 0, 1) | on if art else on | (YY >= b)
            T.put(thick((x - dx, y - dy), (x + dx, y + dy), .55, .4) & near, 'wi_bedding', whole(3.0 + 4.0 * v, 1))
    for x, n, w in ((9, 3, 1), (30, 2, -1), (44, 4, 1), (57, 3, -1)):          # a few hang over the edge, aslant
        for j in range(n):
            T.dot(x + w * (j // 2), b + j, 'wi_bedding', 6.4 - .6 * j)
    y = b + 4
    T.put(box(LAMP, y, LAMP + 1, y), 'wi_steel', 2.0)
    T.put(box(LAMP - 1, y + 1, LAMP + 2, y + 1), 'wi_shutter_green', 5.6)
    T.put(box(LAMP - 3, y + 2, LAMP + 4, y + 2), 'wi_shutter_green', 4.6)
    T.put(box(LAMP - 4, y + 3, LAMP + 5, y + 3), 'wi_shutter_green', 3.4)
    T.put(box(LAMP - 1, y + 4, LAMP + 2, y + 4), 'wi_lampamber', 10.0)
    T.put(box(LAMP, y + 5, LAMP + 1, y + 5), 'wi_lampamber', 9.0)


def door(T, art):
    """Deep blue snow, a fence and the first pale line of day."""
    P = PLAN[art]
    d, y0 = P['up'], P['door']
    y1 = FOOT + d + 1
    h = 32 + d          # the far line of the snow
    on = box(0, y0, 17, y1)
    T.put(on, 'wi_beforedawn', np.interp(YY, [y0, h - 9, h - 5, h - 3], [2.4, 3.4, 5.4, 9.0]))
    T.put(on & (YY >= h - 1 - np.round(1.3 * vn(XX, 0 * XX, 2.4, 5))) & (YY < h), 'wi_spruce', 3.6)          # far woods
    T.put(on & (YY >= h), 'wi_nightsnow', whole(6.0 + .06 * (YY - h) + .8 * (vn(XX / 2.4, YY, 2.6, 7) - .5), 2))
    rail = h + 3.4 - .14 * XX                                                 # a fence that comes nearer to the left: one rail along the tops of the posts, snow on it
    for x, n in ((1, 7),):
        T.put(on & box(x, 0, x, 63) & (YY >= rail) & (YY < rail + n), 'wi_barnboard', 3.4)
    T.put(on & (np.abs(YY - rail) < .5), 'wi_barnboard', 3.0)
    T.put(on & (np.abs(YY + 1 - rail) < .5), 'wi_nightsnow', 9.0)
    T.put(on & (YY >= y1 - 1), 'wi_nightsnow', 7.4)
    T.put(box(18, y0 - 2, 20, y1), 'wi_barnboard', whole(4.6 - 1.0 * (XX - 18), 2))
    T.put(box(0, y0 - 2, 20, y0 - 1), 'wi_barnboard', whole(4.6 - 1.6 * (YY - y0 + 2), 2))
    T.put(box(0, y1, 20, y1), 'wi_barnboard', 2.0)


# ---- the cows
FRONT = ['.........KK....',
         '...FFF.KKKKK...',
         '....FwKKkkkKEEE',
         '....wwKkkkkEfEE',
         '...wwKegkkkjEE.',
         '...wwKkkkkkkj..',
         '..wwwKkkkkkkj..',
         '..wwwKkkkkkkj..',
         '.pwwwwKkkkkj...',
         'pPPwwwKkkkj....',
         'pnPpwwKkkj.....',
         'pppPPwKjj......',
         '.mmPp..........']
BACK = ['.........Kk....',
        '...FFF.wKkkk...',
        '....FwwKkkkkEEE',
        '....wwwkkkkEfEE',
        '...wwwKkekkkEE.',
        '...wwwKkkkkk...',
        '..wwwwwkkkk....',
        '..wwwwwwkk.....',
        '.pwwwwwwWk.....',
        'pPPwwwwWW......',
        'pnPpwwWW.......',
        'pppPPWW........',
        '.mmPp..........']
COAT = dict(k=('wi_holstein', 1.9), K=('wi_holstein', 3.2), j=('wi_holstein', .2), w=('wi_holstein', 7.8), W=('wi_holstein', 6.2), E=('wi_holstein', 4.2), F=('wi_holstein', 2.6), f=('wi_cownose', 4.6), p=('wi_cownose', 5.8), P=('wi_cownose', 4.4), n=('wi_cownose', 1.2),
            m=('wi_cownose', 2.6), e=('wi_holstein', 0), g=('wi_holstein', 5.6))
HEAD = {0: 0, 13: .12, 14: .35, 15: .62, 16: .86, 17: 1, 22: .93, 23: .77, 24: .55, 25: .32, 26: .12, 27: 0}          # how far down the head of the near cow is


def cow_head(T, rows, x, y, eye='on', ear=0):
    r = [list(q) for q in rows]
    i, j = next((i, j) for j, q in enumerate(r) for i, a in enumerate(q) if a == 'e')
    if eye == 'shut':
        r[j][i] = 'K'
        if rows is FRONT:
            r[j][i + 1] = 'K'
    elif rows is BACK:                                        # its eye lies in a black patch and shows by its light
        r[j][i] = 'g'
    elif eye == 'back':
        r[j][i], r[j][i + 1] = 'g', 'e'
    if ear:                                                   # an ear flicks up by a row
        for q in (r[2], r[3], r[4]):
            for i in range(11, 15):
                q[i] = '.' if q[i] in 'Ef' else q[i]
        r[1][12:15], r[2][11:15], r[3][11:13] = list('.EE'), list('EfEE'), list('EE')
    T.sprite([''.join(q) for q in r], x, y + len(r) - 1, COAT)


def low(p, art):
    """Where the near cow's head is drawn: the first column and row of FRONT."""
    k = at_pose(HEAD, p)
    d = PLAN[art]['up']
    end = 43 + PLAN[art]['near']
    return int(round(23 + 5 * k)), int(round(25 + d + (end - 25 - d) * k))


def cow(T, art, p):
    """The near cow, its rump beyond the panel's edge."""
    d = PLAN[art]['up']
    b = 1 if p % 8 in (3, 4, 5, 6) else 0          # its back rises by a pixel as it breathes
    foot = 54 + d
    for x0, x1, v in ((47, 50, 5.0), (57, 60, 4.6)):          # the far legs
        T.put(box(x0, 42 + d, x1, foot - 1), 'wi_holstein', v)
    for x0, x1 in ((42, 45), (61, 65)):
        T.put(box(x0, 41 + d, x1, foot), 'wi_holstein', whole(7.4 - .7 * (XX - x0), 2))
    straw = foot - 1 - np.round(1.6 * vn(XX, 0 * XX, 1.5, 31))          # deep straw over the hooves
    T.put((YY >= straw) & (YY <= foot + 1) & (XX >= 40), 'wi_bedding', whole(4.6 + 2.4 * (vn(XX + YY, YY, 1.4, 17) - .5) + .9 * (YY == straw), 1))
    on = poly([(40, 29.4 + d), (43, 28 + d), (52, 28.6 + d), (66, 28 + d), (66, 44 + d), (58, 46.4 + d), (50, 45.6 + d), (43, 44 + d), (39, 41 + d), (37.4, 36 + d)])
    if b:
        on |= shifted(on & (XX >= 39), 0, -1)
    T.put(on, 'wi_holstein', whole(8.2 - .16 * (YY - 28 - d) - .4 * (XX > 58), 2))
    w = XX + 1.7 * np.sin((YY - d) * .42 + .6)
    black = on & ((w < 55.5 - .75 * (YY - 28 - d)) & (YY < 41 + d) | (w > 58.5) & (YY < 38 + d + 1.6 * np.sin(XX * .7 + 1)))
    T.put(black, 'wi_holstein', whole(1.2 + 1.6 * np.exp(-(YY - 27 - d) / 2.6) + .8 * np.exp(-((XX - 45) ** 2 / 9.0 + (YY - 35 - d) ** 2 / 26.0)), 2))
    T.lift(on & ~shifted(on, 0, 1), .8)
    T.lift(on & ~shifted(on, 0, -1), -1.2)
    x, y = low(p, art)
    neck = poly([(x + 10, y + .5), (x + 13, y + 4), (43, 28 + d), (47, 33 + d), (41, 42.4 + d), (37.4, 37 + d), (x + 8, y + 9.5)])
    neck |= thick((x + 9, y + 5), (42, 35 + d), 3.8, 5.4)
    neck &= (YY >= min(28 + d, y)) & ~(box(0, 0, 63, 27 + d))
    n1 = np.array([x + 10, y + 1.0]); n2 = np.array([43.0, 28 + d]); t = n2 - n1; t = t / np.hypot(*t)
    deep = (YY - n1[1]) * t[0] - (XX - n1[0]) * t[1]          # how far below the crest of the neck
    T.put(neck, 'wi_holstein', whole(1.0 + 2.0 * np.exp(-np.clip(deep, 0, 40) / 1.7), 2))
    cow_head(T, FRONT, x, y, 'back' if p in (10, 11, 12, 27, 28) else 'shut' if p in (3, 21, 30) else 'on')


def other(T, art, p):
    """The next cow in the row looks over the near one's back."""
    d = PLAN[art]['up']
    T.put(poly([(57, 18 + d), (66, 14 + d), (66, 32 + d), (56, 32 + d)]) & (YY >= 19 + d - (0 if not art else 4)), 'wi_holstein', 1.6)
    T.lift(box(50, 29 + d, 57, 29 + d) & T.isa('wi_holstein'), -1.0)
    cow_head(T, BACK, 49, 17 + d, 'shut' if p in (6, 19) else 'on', ear=p in (14, 15))


# ---- the cats. Letters: a coat, b its bars, w its pale parts, e eye, n nose, t tail
SIT = ['..a..c.....',
       '..ac.cc....',
       '.aaaccc....',
       '.aeabaa....',
       'naaaaa.....',
       '..waaaa....',
       '..wwaaabc..',
       '..wwaaabcc.',
       '..wwaabacct',
       '..wwaabacct',
       '..wbwaaaat.',
       '..wwwaattt.']
UP = ['...a..c....',
      '.a.ac.cc...',
      'naaaaccc...',
      '.aaeabaa...',
      '..waaaa....'] + SIT[5:]
LAP = ['...........tt',
       '..........t..',
       '.a..c..cccb..',
       '.aa.ccacccba.',
       '.aaaacbabccaa',
       '.aeabaaabaaaa',
       'naaaawaabaaaa',
       '.wwww.wwbbaaa']
STAND = ['..........t',
         '..........t',
         '..a.c.....t',
         '..aacc....t',
         '.aaaca...bt',
         '.aeabaccbab',
         'naaaaaccbaa',
         '..awaaabbaa',
         '...waaaaaaa',
         '...a.b...ab',
         '...a.b...ab',
         '...a.b...ab']
TABBY = dict(a=('wi_tabby', 5.0), b=('wi_tabby', 2.6), c=('wi_tabby', 4.4), w=('wi_tabby', 8.6), e=('wi_hair', 0), n=('wi_cownose', 5.0), t=('wi_tabby', 2.6))
SOOT = dict(a=('wi_holstein', 1.0), b=('wi_holstein', .4), c=('wi_holstein', 1.8), w=('wi_holstein', 1.4), e=('wi_paint_yellow', 7.0), n=('wi_holstein', 3.4), t=('wi_holstein', .6))
PATCH = dict(a=('wi_wool', 8.0), b=('wi_wool', 7.0), c=('wi_cloth_rust', 4.2), w=('wi_wool', 9.0), e=('wi_hair', 0), n=('wi_cownose', 4.6), t=('wi_cloth_rust', 3.4))
KIT = dict(d=('wi_apricotcat', 2.4), a=('wi_apricotcat', 6.2), b=('wi_apricotcat', 4.0), w=('wi_apricotcat', 9.0), e=('wi_hair', 0), n=('wi_cownose', 5.0), t=('wi_apricotcat', 3.4))
CATS = {'tabby': {0: 'up', 4: 'sit', 5: 'lap', 18: 'up', 21: 'lap', 27: 'sit', 29: 'up'},
        'patch': {0: 'up', 3: 'sit', 6: 'lap', 9: 'up', 11: 'sit', 12: 'lap', 28: 'sit', 30: 'up'},
        'soot': {0: 'stand', 8: 'sit', 16: 'up', 24: 'sit', 31: 'stand'}}
FORM = {'sit': SIT, 'up': UP, 'lap': LAP, 'stand': STAND}


def cats(T, art, p):
    n = PLAN[art]['near']
    for who, ink, x, foot, right in (('soot', SOOT, 52, 58, False), ('tabby', TABBY, 9, 60, True), ('patch', PATCH, 38, 60, False)):
        f = at_pose(CATS[who], p)
        lap = f == 'lap'                                     # to drink, a cat steps up to the dish, so that its nose is at the milk
        dx = (3 if right else -2) * lap
        y = foot + n - 2 * lap
        T.lift(box(x + dx - 1, y, x + dx + 10, y), -1.6)
        T.sprite(FORM[f], x + dx - 2 * (right and f == 'lap'), y, ink, flip=right)


NAP = ['a.a.aaa..',
       'aaaabaab.',
       'dadaabaab',
       'nwaattttb']
WAKE = ['a.a......',
        'aaa......',
        'eaaabaa..',
        'naaabaab.',
        '.waattttb']
KSIT = ['a.a....',
        'aaaa...',
        'eaaa...',
        'nwaaa..',
        '.waaba.',
        '.waaaat',
        '.w.aatt']
WALK = [['.......t',
         'a.a....t',
         'aaa....t',
         'eaaabaa.',
         'nwaaaba.',
         '..a.a.a.'],
        ['.......t',
         'a.a...t.',
         'aaa...t.',
         'eaaabaa.',
         'nwaaaba.',
         '..aa.aa.']]
SIP = ['.......tt',
       '.....aat.',
       '....abaa.',
       'a.aabaa..',
       'aaaaaa...',
       'eaaa.....',
       'nw.......']
# the kitten: which drawing, and how far left of its bed it stands (None: it rides on the cow's head)
KITTEN = {0: ('nap', 0), 8: ('wake', 0), 9: ('walk', 0), 10: ('walk', 3), 11: ('walk', 6), 12: ('ride', 0), 17: ('sip', 0), 18: ('sip', 4), 21: ('sip', 0), 22: ('ride', 0), 27: ('back', 7), 28: ('back', 4), 29: ('back', 1), 30: ('wake', 0), 31: ('nap', 0)}


def kitten(T, art, p):
    d = PLAN[art]['up']
    b = 1 if p % 8 in (3, 4, 5, 6) else 0
    what, off = at_pose(KITTEN, p)
    x, y = low(p, art)
    if what == 'ride':
        T.sprite(KSIT, x + 7, y + 1, KIT)
    elif what == 'sip':
        T.sprite(SIP, x + 1 - off, y + 7 + off + (p % 2 if off else 0), KIT)
    else:
        rows = {'nap': NAP, 'wake': WAKE}.get(what) or WALK[p % 2]
        T.sprite(rows, 38 - off, 27 + d - b, KIT, flip=what == 'back')


# ---- the dish, the pail and the farmer
MILK = {0: 0, 3: 1, 4: 2, 5: 3, 14: 2, 20: 1, 25: 0}


def dish(T, art, p):
    n = PLAN[art]['near']
    y = 56 + n
    T.lift(box(20, y + 3, 35, y + 3), -1.6)
    for j, (x0, x1) in enumerate(((22, 33), (20, 35), (21, 34))):
        T.put(box(x0, y + j, x1, y + j), 'wi_tin', whole((4.0, 7.0, 3.4)[j] - .8 * (XX > 31), 2))
    m = at_pose(MILK, p)
    T.put(box(22, y, 33, y), 'wi_tin', 2.4)
    if m:
        T.put(box(27 - 2 * m + (m == 3), y, 28 + 2 * m - (m == 3), y), 'wi_cloth_white', 8.4)


TIN = dict(r=('wi_tin', 8.0), a=('wi_tin', 5.4), b=('wi_tin', 6.8), c=('wi_tin', 3.6), d=('wi_tin', 1.6), h=('wi_steel', 2.0), m=('wi_cloth_white', 8.4))
PAIL = {'hang': ['rrrrrrr', 'abbaacc', 'abbaacc', '.baacc.', '.baacc.', '.cccc..'],
        'tip': ['...rr..', '..abrr.', '.abbarr', 'abbaamr', 'caaacm.', '.ccc...'],
        'look': ['rrrrrrr', 'abbaacc', 'abbaacc', '.baacc.', '.baacc.', '.cccc..']}


def skin(v):
    return dict(s=('wi_skin', v), l=('wi_skin', v + .7), S=('wi_skin', v - .8), n=('wi_skin', v + .9), m=('wi_skin', v - 1.8), c=('wi_skin', v - .8), d=('wi_skin', v - 1.7), e=('wi_hair', 0))


FARMER = ['...hhhh...',
          '..hhHHhh..',
          '.hhhhhHhh.',
          '.hhhhhhhh.',
          '.bbbbbbbb.',
          '.kkssssl..',
          '.kkSsesl..',
          '.kkssssnn.',
          '..kssssl..',
          '...ssssl..',
          '...Ssss...']
INK = dict(skin(5.6), h=('wi_cloth_plum', 4.2), H=('wi_cloth_plum', 5.4), b=('wi_cloth_white', 6.8), k=('wi_hair', 1.8))
JACKET, CUFF, HAND = ('wi_shutter_green', 4.8), ('wi_cloth_white', 6.4), ('wi_skin', 5.6)
ACT = {0: ('hang', 'down', 'flat'), 2: ('swing', 'down', 'flat'), 3: ('pour', 'down', 'glad'), 6: ('hang', 'down', 'glad'), 8: ('hang', 'on', 'flat'), 10: ('look', 'down', 'flat'), 12: ('look', 'up', 'flat'), 14: ('hang', 'up', 'flat'), 15: ('hang', 'on', 'gape'), 18: ('hang', 'down', 'glad'), 25: ('hang', 'on', 'glad'), 29: ('hang', 'down', 'flat')}


def limb(T, a, b, c, wide=2.0):
    """An arm from shoulder a over elbow b to wrist c: sleeve, cuff and hand."""
    a, b, c = (np.array(q, float) for q in (a, b, c))
    on = thick(a, b, wide, wide * .9) | thick(b, c, wide * .9, wide * .75)
    T.put(on, *JACKET)
    round_off(T, on, .9, 1.2)
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    T.put(thick(c - d * .6, c, wide * .75, wide * .75), *CUFF)
    q = c + d * 1.9
    T.put(thick(q - d * .4, q + d * .4, 1.2, 1.2), *HAND)


def farmer(T, art, p):
    d = PLAN[art]['up']
    act, eye, mood = at_pose(ACT, p)
    y = 21 + d
    # boots and trousers
    for x0, x1, v in ((7, 10, 3.0), (3, 6, 4.0)):
        T.put(box(x0, y + 22, x1, y + 30), 'wi_denim', v)
        T.put(box(x0, y + 28, x1 + 1, y + 33), 'wi_chocolate', v + .2)
        T.put(box(x0, y + 33, x1 + 2, y + 34), 'wi_chocolate', v - 1.4)
        T.put(box(x0, y + 28, x1 + 1, y + 28), 'wi_chocolate', v + 1.8)
    T.put(box(6, y + 26, 6, y + 34) & T.isa('wi_denim', 'wi_chocolate'), 'wi_chocolate', .4)
    on = poly([(3, y + 12.5), (5, y + 11), (10, y + 11), (12, y + 13), (12.4, y + 24), (2, y + 24), (1.6, y + 16)])
    T.put(on, JACKET[0], whole(JACKET[1] - .8 * (XX < 4) - .5 * ((YY - y) % 4 == 0), 2))
    round_off(T, on)
    T.put(box(4, y + 11, 10, y + 11), 'wi_cloth_white', 6.6)
    T.put(box(10, y + 12, 10, y + 23), JACKET[0], 3.4)
    r = [list(q) for q in FARMER]
    if eye == 'down':
        r[6][5], r[7][5] = 'd', 'e'
        r[6][5] = 's'
    elif eye == 'up':
        r[6][5], r[5][6] = 's', 'e'
    if mood == 'glad':
        r[8][7], r[8][6] = 'm', 'm'
    elif mood == 'gape':
        r[8][7], r[9][7] = 'd', 'm'
    else:
        r[8][7] = 'm'
    T.sprite([''.join(q) for q in r], 3, y + 10, INK)
    sh = (7, y + 14)
    if act == 'hang':
        c = 0 if art else 4                                    # on the face the pail is held higher, clear of the grey cat
        q, e, w, at = 'hang', (6, y + 19 - c * .3), (12, y + 17.4 - c), (13, y + 21 - c)
        for i, j in ((13, 20), (14, 19), (15, 18), (16, 18), (17, 19), (18, 20), (19, 20)):
            T.dot(i, y + j - c, 'wi_steel', 6.0)
    elif act == 'look':
        q, e, w, at = 'look', (7, y + 18.5), (12, y + 16), (13, y + 9)
    else:
        k = act == 'pour'
        q, e, w, at = ('tip' if k else 'hang'), (11, y + 17), (16, y + 15.4), (19, y + 16)
    T.sprite(PAIL[q], at[0], at[1] + 5, TIN)
    limb(T, sh, e, w)


def stream(T, art, p):
    if 3 <= p <= 5:
        y0, y1 = 41 + PLAN[art]['up'], 55 + PLAN[art]['near']
        T.put(box(26, y0, 26, y1), 'wi_cloth_white', 8.4)
        T.put(box(27, y0 + 1, 27, y1), 'wi_cloth_white', 6.6)


# ---- breath
def puff(im, x, y, age, size=1.0):
    """A small cloud of breath, `age` 0 to 1: it grows, drifts left and up and thins."""
    if not 0 <= age < 1:
        return
    x, y = x - 4.0 * age * size, y - 2.4 * age * size
    rx, ry = (1.2 + 2.6 * age) * size, (.9 + 1.7 * age) * size
    q = np.maximum(np.maximum(1 - ((XX - x) / rx) ** 2 - ((YY - y) / ry) ** 2, .8 * (1 - ((XX - x - rx * .8) / rx / .7) ** 2 - ((YY - y - .8) / ry / .8) ** 2)), 0)
    a = (.8 * np.sin(np.pi * (age * .82 + .18)) * np.clip(q * 2.2, 0, 1))[..., None]
    im[:] = im * (1 - a) + np.array(rgb(pk.shade('wi_breath', 7.6))) * a


def breath(im, art, p):
    d = PLAN[art]['up']
    x, y = low(p, art)
    if not 17 <= p <= 21:                                    # it holds its breath while the kitten drinks
        puff(im, x - 1, y + 10, ((p - 6) % 8) / 7.0)
    if 12 <= p <= 26:                                        # the other one's breath, while nobody sleeps under its nose
        puff(im, 47.5, 27.4 + d, ((p - 2) % 8) / 7.0, .75)
    x, y = low(23, art)
    puff(im, x + 1, y - 4, (p - 23) / 5.0, 1.25)          # the kitten's, as big as itself; it stays where it was breathed while the head goes up


def scene(p, art):
    p %= BEATS
    T = Tones()
    barn(T, art)
    door(T, art)
    loft(T, art)
    other(T, art, p)
    farmer(T, art, p)
    cow(T, art, p)
    kitten(T, art, p) if at_pose(KITTEN, p)[0] != 'sip' else None
    dish(T, art, p)
    kitten(T, art, p) if at_pose(KITTEN, p)[0] == 'sip' else None
    stream(T, art, p)
    cats(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    breath(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the barn')


if __name__ == '__main__':
    skies = {'dark loft boards': [(y, pk.shade('wi_barnboard', s)) for y, s in ((4, 1.2), (12, 1.8), (24, 2.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
