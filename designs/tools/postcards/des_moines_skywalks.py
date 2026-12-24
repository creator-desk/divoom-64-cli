"""des-moines-skywalks: a gust takes a red hat, and it sticks to the glass of the bridge above, just where it fits somebody else; Iowa, for 12 February 2028, on a 64x64 LED panel.

The picture. Blue hour in a snowy street of Des Moines between plain buildings. One large glass bridge crosses it near us, level from wall to wall at the second floor, bright as an aquarium; a second and a third, smaller, cross further down the street. In the near one people stroll in short sleeves: one with an ice cream, one with a paper cup, and an older man who looks out. Below, in the cold, somebody in a sea-green coat leans into the wind with a yellow scarf flying.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The one below fights for every step while the two above stroll past with ease. A gust lifts the red hat off; it sails up and slaps against the pane, right in front of the head with the ice cream, which now seems to wear it. The wind pushes the bareheaded one back until both stand one above the other. The one below pats an empty head and looks up. Two knocks on the pane.

How the loop closes. The knocks loosen the hat and it drops straight back on the head it came from, a little too deep; a mitten pushes it up. The gust had blown the walker back exactly as far as the walker had come, the two above stroll back the way they came, and everybody stands where they stood. Nobody leaves the picture.

The face. The bridge lies below row 28, shows its people from head to waist, and the sky above it is plain for the clock and date in the light text pair. Nothing changes at x 10-54 above row 28.

Facts. The skywalks are enclosed bridges and corridors, about four miles in all, that link offices, hotels and car parks over the streets; the city owns 52 bridges and pays for their roofs, heating, cooling and lamps (Skyway Governance, page on the Des Moines skywalk system, which puts them on the second floor; Wikipedia, Downtown Des Moines, which says the third). No building or bridge here is a real one.

Sizes. The strollers stand 16 rows in a bridge 27 rows high, 9 px to the metre: 1.75 m, and 3 m from roof to underside (true 3.5-4). The walker is nearer, 11 px to the metre: about 20 rows without the hat. The hat is 8 px wide.

Where it departs from them. The street is 6 m wide here and some 20-25 m in truth, so the bridge has four panes instead of a dozen. Its underside hangs about 3.5 m above the snow, not 4.5-5. All heads are larger than life. A knock inside a pane would hardly free a hat, and a woollen hat needs a stronger wind than this to climb a floor. There are no signs, lit words, traffic lights or cars.

Set here for the series: the ramp ia_streetwall; ia_glasswarm proven; `nearness`, `street`, `bridge`, `bridge_far`, `posts`, `stroller` with `SIDE`, `FRONT` and `BODY`, `walker` with `COAT`, `hat`, `gust`, `flakes`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'des-moines-skywalks'
FRAMES, SPEED = 48, 200
META = {"title": "Skywalks", "category": "creative",
        "description": "Blue hour in Des Moines. Up in the warm glass bridge people stroll in shirtsleeves with an ice cream; down in the snow somebody leans into the wind. Then a gust takes the red hat, and it sticks to the glass just where it fits. "
                       "#winter #iowa #pixelart"}
# the series' light text pair, for walls and skies in the dark
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ia_glasswarm': pk.make_ramp(['#2A2046', '#6A4450', '#B87A4C', '#ECB45C', '#FCDC98', '#FFF8E0']),
    'ia_moonsnow': pk.make_ramp(['#0E1A44', '#20366E', '#3E5C98', '#7090BE', '#B0C0D4', '#F6EACE']),
    'ia_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'ia_raspberry': pk.make_ramp(['#36103E', '#7A1C58', '#BC2C6C', '#E65C8E', '#F8A6BC', '#FFE6E2']),
    'ia_streetwall': pk.make_ramp(['#10143A', '#202450', '#34386A', '#5A587E', '#9C8088', '#E8C89C']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'ia_iron': pk.make_ramp(['#1C1626', '#3C2A34', '#6A4238', '#9E6444', '#D09468', '#F6D2A2']),
    'ia_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ia_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'ia_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ia_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ia_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ia_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'ia_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ia_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ia_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ia_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ia_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ia_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'ia_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
})
# drawn in quarter steps
FINE = ('ia_glasswarm', 'ia_moonsnow', 'ia_streetwall', 'ia_bluehour',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version
# roof: the row of the snow on the near bridge; pane: first and last row of its glass; belly: its lowest row; hor: the row of the horizon; gone: the vanishing point's column
# head: the top row of the strollers' heads; foot: the row of the walker's soles; hat: the hat's top row on the glass
PLAN = {
    True: dict(roof=6, pane=(10, 26), belly=32, hor=54, gone=45, head=11, foot=62, hat=9, sky=[(0, 1.0), (10, 1.8), (32, 3.4), (44, 4.8), (54, 6.6)], far=(.36, .17)),
    False: dict(roof=26, pane=(29, 41), belly=45, hor=58, gone=45, head=31, foot=63, hat=29, sky=[(0, 1.0), (12, 1.7), (25, 2.6), (40, 3.8), (50, 5.2), (57, 6.6)], far=(.34, .14)),
}
ENDS = (6, 58)                                                                # the near bridge's first and last post
POSTS = (6, 19, 32, 45, 58)
WALL, SNOW, GLASS = 'ia_streetwall', 'ia_moonsnow', 'ia_glasswarm'


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the street. k: how large a thing is drawn against the near bridge; 1 at the bridge, 0 at the vanishing point
def nearness(P):
    g = P['gone']
    left, right = XX < g, XX >= g
    return np.where(left, (g - XX - .5) / (g - ENDS[0]), (XX + .5 - g) / (ENDS[1] + 1 - g)), left, right


GROUND = {True: 7.0, False: 3.6}                                              # rows from the horizon down to the street at the near bridge
# blocks along the street: from nearness to nearness, rows above the horizon at the near bridge, wall and tone
BLOCKS = {'left': [(.56, 9, 70, 'ia_brickshade', 1.9), (.34, .56, 46, WALL, 3.3), (.19, .34, 40, WALL, 4.4), (.10, .19, 36, WALL, 5.2)],
          'right': [(.50, 9, 74, WALL, 2.8), (.28, .50, 50, 'ia_brickshade', 2.8), (.14, .28, 40, WALL, 4.8)]}


def street(T, art):
    P = PLAN[art]
    H = P['hor']
    T.put(YY < 64, 'ia_bluehour', whole(sky_steps(P['sky'], YY), 4))
    k, left, right = nearness(P)
    for side, on in (('left', left), ('right', right)):
        for a, b, high, wall, tone in reversed(BLOCKS[side]):
            m = on & (k >= a) & (k < b) & (YY >= np.round(H - high * k)) & (YY < H + GROUND[art] * k)
            m &= art | (YY > P['roof'])                                        # on the face nothing stands above the bridge behind the clock
            T.put(m, wall, whole(tone + .7 * (YY - H + 20) / 40.0, 4))
            T.put(m & ~(shifted(m, 0, 1) & shifted(m, 1 if side == 'right' else -1, 0)) & (YY < H - high * a + 1), SNOW, 4.4)
            for up in (12, 27) if side == 'left' else ():                                                # a ledge with snow on it at every other storey, all running to one point
                e = m & (YY + .5 >= H - up * k) & (YY - .5 < H - up * k)
                T.put(e, wall, tone + 1.5)
            T.lift(m & (k >= a) & (k < a + .03), -.6)
    ground = YY >= H + np.maximum(GROUND[art] * np.minimum(k, 1.4 if art else 1.1), .5)
    d = np.clip((YY - H) / 9.0, 0, 1)
    T.put(ground, SNOW, whole(5.6 + .9 * np.clip(1 - np.hypot((XX - 34) / 26.0, (YY - H - 6) / 4.0), 0, 1) - .5 * d + .8 * (vn(XX / 9.0, YY / 1.4, 1.0, 5) - .5), 4))
    edge = ground & ~shifted(ground, 0, 1)
    T.lift(edge, 1.0)                                                          # snow swept up along the walls
    for x in (-30, -17, 9):                                                    # wheel tracks that run to the same point
        t = P['gone'] + (x * 1.0) * (YY - H) / 9.0
        T.lift(ground & ~edge & (np.abs(XX - t) < .5 + .055 * abs(x)) & (YY > H + 1), -1.0)


def bridge_far(T, art, k, tone):
    """The bridges further down the street: the same bridge, smaller."""
    P = PLAN[art]
    H, g = P['hor'], P['gone']
    X = lambda x: int(round(g + (x - g) * k))
    Y = lambda y: int(round(H + (y - H) * k))
    x0, x1 = X(ENDS[0]), X(ENDS[1])
    top, a, b, low = Y(P['roof']), Y(P['pane'][0]), Y(P['pane'][1]), Y(P['belly'] - 1)
    T.put(box(x0, top, x1, low), WALL, 2.0)
    T.put(box(x0, top, x1, top), SNOW, 6.0)
    T.put(box(x0, a, x1, b), GLASS, whole(tone + .8 * (b - YY) / max(1, b - a), 4))
    if k > .3:
        w = (x1 - x0 + 1) // 4
        for x in (x0 - 1 + w, x0 - 1 + 2 * w, x0 - 1 + 3 * w):                 # evenly spaced
            T.put(box(x, a, x, b), GLASS, 4.4)
    T.put(box(x0, low + 1, x1, low + 1), WALL, 1.2)


def bridge(T, art):
    """The near bridge: a roof under snow, one band of glass, a deep sill and the shaded underside, level from wall to wall."""
    P = PLAN[art]
    x0, x1 = ENDS
    r, (a, b), low = P['roof'], P['pane'], P['belly']
    T.put(box(x0, r + 1, x1, low), WALL, 2.6)
    T.put(box(x0, r + 1, x1, r + 1), WALL, 4.2)
    T.put(box(x0, r, x1, r), SNOW, 7.4)
    T.put(box(x0 + 9, r - 1, x0 + 23, r - 1) | box(x0 + 34, r - 1, x0 + 45, r - 1), SNOW, 8.0)
    d = (YY - a) / float(b - a)
    T.put(box(x0, a, x1, b), GLASS, whole(8.4 - 2.2 * d, 4))
    T.put(box(x0, a, x1, a), GLASS, 9.4)                                       # the lamps in its ceiling
    if art:
        T.put(box(x0, b, x1, b), GLASS, 4.6)                                   # its floor
    T.put(box(x0, b + 1, x1, b + 1), WALL, 5.4)
    T.put(box(x0, low - 1, x1, low), WALL, 1.4)
    T.put(box(x0 + 1, low - 1, x1 - 1, low - 1), GLASS, 1.6)                   # a little light on its underside


def posts(T, art):
    P = PLAN[art]
    a, b = P['pane']
    for x in POSTS:
        T.put(box(x, a, x, b), GLASS, 1.4)


def walls(T, art):
    """The two plain buildings the near bridge joins."""
    r, low = PLAN[art]['roof'], PLAN[art]['belly']
    for x0, x1, wall, tone in ((0, ENDS[0] - 1, 'ia_brickshade', 3.0), (ENDS[1] + 1, 63, WALL, 4.0)):
        m = box(x0, 0, x1, 63)
        T.put(m, wall, whole(tone + .6 * np.exp(-((YY - (r + low) / 2.0) / 12.0) ** 2), 4))
        for y in (r - 6, low + 5) if art else (low + 5,):
            T.put(box(x0, y, x1, y), SNOW, 5.6)
            T.put(box(x0, y + 1, x1, y + 1), wall, tone - 1.0)
    T.put(box(ENDS[0] - 1, 0, ENDS[0] - 1, 63), 'ia_brickshade', 4.2)          # their corners toward the street
    T.put(box(ENDS[1] + 1, 0, ENDS[1] + 1, 63), WALL, 5.2)


# ---- the strollers, about thirty: S deep brown skin, black hair, blue shirt, an ice cream; O brown skin, long black hair, a green shirt
def skin(v):
    return dict(s=('ia_skin', v), l=('ia_skin', v + .6), S=('ia_skin', v - .7), n=('ia_skin', v + 1.0), m=('ia_skin', max(v - 1.7, .8)), e=('ia_hair', 0), d=('ia_skin', max(v - 1.4, .2)))


SIDE = {'short': ['..hhhh.', '.hhhhhh', '.sshhhh', '.seshhh', 'nssshh.', '.msss..', '..sss..'],
        'long': ['..hhhh.', '.hhhhhh', '.sshhhh', '.seshhh', 'nssshhh', '.msshhh', '..sshhh'],
        'grey': ['..hhhh.', '.hhhhhh', '.ssshhh', '.sesshh', 'nssssh.', '.msss..', '..sss..']}
FRONT = {'grey': ['.hhhhh.', 'hhhhhhh', 'hsssssh', 'ssesess', 'sssnsss', 'sssdsss', '.sssss.'],
         'short': ['.hhhhh.', 'hhhhhhh', 'hsssssh', 'ssesess', 'sssnsss', 'sssmsss', '.sssss.']}
BODY = {'walk1': ['..ccc..', '.cccCC.', '.ccccC.', '.ccCcC.', '..ccC..', '..ppp..', '..pppp.', '.pp..pp', '.kk..kk'],
        'walk2': ['..ccc..', '.cccCC.', '.ccccC.', '.ccCcC.', '..ccC..', '..ppp..', '..ppp..', '..ppP..', '.kkk...'],
        'knock': ['..SSS..', '.cccccc', '.cccccs', '.cccccs', '..ccC.s', '..ppp..', '..ppp..', '..p.p..', '..k.k..'],
        'front': ['..SSS..', 'ccccccc', 'scccccs', 'scccccs', 's.ccC.s', '..ppp..', '..ppp..', '..p.p..', '..k.k..']}
WHO = {'S': dict(skin(2.8), h=('ia_hair', .4), c=('ia_paint_blue', 6.6), C=('ia_paint_blue', 5.4), p=('ia_denim', 5.0), P=('ia_denim', 4.0), k=('ia_cloth_red', 3.8), hair='short'),
       'O': dict(skin(4.8), h=('ia_hair', 1.0), c=('ia_cloth_green', 6.6), C=('ia_cloth_green', 5.4), p=('ia_cloth_plum', 5.4), P=('ia_cloth_plum', 4.4), k=('ia_wool', 7.4), hair='long'),
       'P': dict(skin(3.8), h=('ia_hair', 7.8), c=('ia_cloth_plum', 5.4), C=('ia_cloth_plum', 4.0), p=('ia_darkwood', 2.4), P=('ia_darkwood', 1.6), k=('ia_iron', 1.4), hair='grey')}
# column, view (-1 left, 0 front, 1 right), what they do. One large thing moves at a pose, and no face ever stands behind a post
S_WAY = {0: (23, -1, 'walk1'), 1: (20, -1, 'walk2'), 4: (15, -1, 'walk1'), 7: (12, -1, 'walk2'), 9: (9, -1, 'look'), 13: (9, 0, 'front'), 20: (9, 0, 'knock'), 22: (9, 0, 'front'),
         26: (12, 1, 'walk1'), 28: (17, 1, 'walk2'), 31: (20, 1, 'walk1')}
O_WAY = {0: (36, -1, 'look'), 3: (33, -1, 'walk1'), 5: (28, -1, 'walk2'), 8: (25, -1, 'walk1'), 10: (22, -1, 'look'),
         25: (25, 1, 'walk1'), 27: (30, 1, 'walk2'), 30: (36, 1, 'walk1')}
P_WAY = {0: (48, 0, 'front'), 14: (48, -1, 'look'), 29: (48, 0, 'front')}
WAYS = {'S': S_WAY, 'O': O_WAY, 'P': P_WAY}
CONE = ['.r.', 'rrR', 'rrR', 'ooo', 'ooo', '.o.']
CUP = ['vv', 'ww', 'ww', 'ww']


def stroller(T, art, who, p):
    P = PLAN[art]
    ink = WHO[who]
    x, view, act = at_pose(WAYS[who], p)
    y = P['head']
    was = T.copy()
    if view:
        head, body = SIDE[ink['hair']], BODY['walk2' if act == 'look' else act]
    else:
        head, body = FRONT[ink['hair']], BODY[act]
    flip = view > 0
    T.sprite(body, x, y + 7 + len(body) - 1, ink, flip)
    T.sprite(head, x, y + 6, dict(ink, E=ink['e']), flip)
    if view and who == 'O':                                                    # a paper cup
        for i in range(3):
            T.dot(x + (3 - i if not flip else 3 + i), y + 10, *ink['s'])
        T.sprite(CUP, x - 1 if not flip else x + 6, y + 11, dict(w=('ia_wool', 9.0), v=('ia_cloth_plum', 2.4)), flip)
        T.dot(x + 1 if not flip else x + 5, y + 10, *ink['s'])
    if who == 'S':
        cone = dict(r=('ia_raspberry', 7.0), R=('ia_raspberry', 5.8), o=('ia_cloth_rust', 5.2))
        if view:                                                               # a bare forearm held out, the cone upright in the hand
            for i in range(3):
                T.dot(x + (3 - i if not flip else 3 + i), y + 10, *ink['s'])
            T.sprite(CONE, x - 3 if not flip else x + 7, y + 11, cone)
            T.dot(x if not flip else x + 6, y + 10, *ink['s'])
            T.dot(x - 1 if not flip else x + 7, y + 10, *ink['l'])
        else:
            T.sprite(CONE, x + 7, y + 11, cone)
            T.dot(x + 6, y + 10, *ink['s'])
            T.dot(x + 7, y + 10, *ink['l'])
            if act == 'knock':
                down = p % 2                                                  # the hand slaps the pane and the hat slips with it
                T.put(box(x - 1, y + 8, x, y + 9), *ink['c'])                  # a short sleeve out from the shoulder
                T.put(box(x - 2, y + 2 + down, x - 2, y + 8), *ink['s'])       # one bend, and the forearm straight up
                T.put(box(x - 2, y + down, x - 1, y + 1 + down), *ink['l'])
    if who == 'P' and view:                                                             # a hand that hangs out of a rolled sleeve
        T.dot(x + 3, y + 11, *ink['s'])
        T.dot(x + 3, y + 12, *ink['s'])
    if True:                                                                   # the sill hides whatever is below the glass, the wall whoever has gone in
        low = (YY > P['pane'][1]) | (XX > ENDS[1])
        for n in range(len(was.names)):
            on = low & (was.name == n)
            T.put(on, was.names[n], was.step)


# ---- the walker, looking right, fair skin and ginger hair, a sea-green coat, a yellow scarf, violet trousers
W_INK = dict(skin(7.6), h=('ia_ginger', 3.8), H=('ia_ginger', 5.4), r=('ia_raspberry', 4.0), R=('ia_raspberry', 5.6), q=('ia_raspberry', 2.6), w=('ia_wool', 8.4), c=('ia_raspberry', 6.6),
             t=('ia_cloth_teal', 5.0), T=('ia_cloth_teal', 6.4), D=('ia_cloth_teal', 3.4), g=('ia_raspberry', 4.6), y=('ia_cloth_yellow', 6.0), p=('ia_cloth_plum', 3.0), P=('ia_cloth_plum', 2.0), k=('ia_iron', 1.6))
HAT = ['ww......', 'wwRrr...', '.rRrrrr.', '.rrrrrrq', '.ccccccc']
FACE = {'on': ['.hssels', '.hSsssn', '..Sssm.', '...SS..'],
        'shut': ['.hssdls', '.hSsssn', '..Sssm.', '...SS..']}
HAIR = {'blow': ['H.hh....', '.hhHhh..', 'H.hhhhh.', '.hhhhss.'], 'calm': ['........', '..hHhh..', '.hHhhhh.', '.hhhhss.']}
FACEUP = ['.hhsesls', '.hhssssn', '..hssss.', '...Sss..']
LOOKUP = ['...hhhs.', '..hHhses', '.hHhssss', '.hhhsssn', '.hhhssm.', '..hhsss.', '...SSS..']
COAT = {
    'step1': ['.......yyyyy....', '.....tttttyyy...', '....DttttTTyy...', '...DtttttttTgg..', '...DttDDDDDtgg..', '..DtttttttTT....', '..DtttttttT.....', '.DtttttttT......', 'DttttttttT......', '.pppp.ppp.......', 'ppp....ppp......', 'pp......pp......', 'kk......kkk.....'],
    'step2': ['.......yyyyy....', '.....tttttyyy...', '....DttttTTyy...', '...DtttttttTgg..', '...DttDDDDDtgg..', '..DtttttttTT....', '..DtttttttT.....', '.DtttttttT......', 'DttttttttT......', '..pppppp........', '..PP.ppp........', '.PP...pp........', '.kk...kkk.......'],
    'stand': ['....yyyyy.....', '...ttttyyt....', '..DttttTyyt...', '..DttttttTT...', '..DttttttTT...', '..DtDttttTT...', '..DtDttttTT...', '..DtDttttTT...', '..DggttttTT...', '...ppppppp....', '...PPP.ppp....', '...PPP.ppp....', '...kkk.kkkk...'],
}
# left column of the coat, the coat's drawing, head: its shift against the coat, which head
STEP = 3
W_WAY = {0: (7, 'step1', 'hat'), 2: (10, 'step2', 'hat'), 6: (13, 'step1', 'hat'), 10: (13, 'step1', 'lift'), 11: (13, 'step1', 'bare'), 14: (11, 'step1', 'bare'), 15: (9, 'step1', 'bare'), 16: (7, 'step1', 'bare'),
         17: (6, 'stand', 'up'), 18: (6, 'stand', 'pat'), 22: (6, 'stand', 'up'), 24: (6, 'stand', 'over'), 25: (6, 'stand', 'pull'), 27: (6, 'stand', 'on'), 29: (7, 'step1', 'hat')}
# the hat by itself: left column, its top row counted from the hat's place on the glass, or None on the head
FLY = {True: {11: (17, 24), 12: (14, 15), 13: (8, 0), 21: (8, 1), 22: (8, 17), 23: (8, 24)}, False: {11: (17, 12), 12: (15, 9), 13: (8, 0), 21: (8, 1), 22: (8, 9), 23: (8, 13)}}


def hat(T, x, y):
    T.sprite(HAT, x, y + 4, W_INK)


def walker(T, art, p):
    x, coat, how = at_pose(W_WAY, p)
    f = PLAN[art]['foot']
    rows = COAT[coat]
    lean = coat != 'stand'
    if how in ('pat', 'pull'):                                                 # the sleeve that is up does not hang down as well
        rows = [q.replace('tDt', 'ttt').replace('Dggt', 'Dttt') for q in rows]
    top = f - len(rows) + 1
    # the scarf's ends, out behind
    fl = p % 4 // 2 if lean else 0
    if lean:
        for i in range(7):
            T.put(box(x + 6 - i, top + round(.9 * np.sin(i * .9 + fl * 2.0)), x + 6 - i, top + 1 + round(.9 * np.sin(i * .9 + fl * 2.0))), 'ia_cloth_yellow', 6.0 if i % 4 else 4.8)
    T.sprite(rows, x, f, W_INK)
    hx, hy = (x + 7, top - 7) if lean else (x + 2, top - 6)
    if how in ('up', 'pat'):
        T.sprite(LOOKUP, hx, hy + 6, W_INK)
    elif how in ('hat', 'lift', 'on', 'over', 'pull'):
        if how == 'lift':
            T.sprite(HAIR['calm'], hx, hy + 4, W_INK)
        T.sprite(FACE['on'], hx, hy + 8 - (0 if lean else 2), W_INK)
        hat(T, hx, hy - (2 if how == 'lift' else 0) - (0 if lean else 2) + (1 if how in ('over', 'pull') else 0))
    else:
        T.sprite(HAIR['blow'], hx, hy + 4, W_INK)
        T.sprite(FACE['shut'], hx, hy + 8, W_INK)
    if how in ('pat', 'pull'):                                                 # a hand on the bare head, or at the hat
        up = 0 if how == 'pat' else 1
        arm = thick((x + 4, top + 3), (x + 1, top + 1), 1.2, 1.1) | thick((x + 1, top + 1), (x + 1.4, top - 3 + up), 1.1, .9)
        T.put(arm, 'ia_cloth_teal', 5.8)
        T.lift(arm & ~shifted(arm, 1, 0), -1.4)
        T.put(box(x + 1, top - 5 + up, x + 3, top - 4 + up), *W_INK['g'])
    if 11 <= p < 24:
        c, r = at_pose(FLY[art], p)
        hat(T, c, PLAN[art]['hat'] + r)


# ---- the falling snow, slanting with the wind: one column of flakes a lane, each a pixel or two a pose
FLAKES = [(3, 2), (11, 19), (17, 8), (24, 27), (31, 14), (37, 4), (43, 22), (50, 11), (56, 29), (61, 17)]


def flakes(T, art, p):
    P = PLAN[art]
    y0 = P['belly'] + 1
    rows = 32 if art else 16
    for i, (x, y) in enumerate(FLAKES):
        if not art and i > 7:
            break
        X = (x - 2 * p) % 64
        Y = y0 + (y + p) % rows
        if Y < 62 and X not in (4, 5, 6, 58, 59, 60) and not T.isa(GLASS)[Y, X]:
            T.dot(X, Y, SNOW, 7.6 if i % 3 else 6.4)


# the gust: threads of loose snow, (pose it comes in, row under the bridge, length)
GUST = [(8, 5, 9), (9, 16, 11), (12, 10, 9)]


def gust(T, art, p):
    y0 = PLAN[art]['belly']
    for p0, r, long in GUST:
        if 0 <= p - p0 < 8:
            x0 = 60 - 9 * (p - p0)
            y = y0 + (r if art else r * .62)
            for i in range(long):
                r_ = int(round(y + 1.2 * np.sin((x0 + i) / 4.0)))
                if i % 5 != 3 and 7 <= x0 + i <= 57 and not T.isa(GLASS)[r_, x0 + i]:
                    T.dot(x0 + i, r_, SNOW, 6.2 if 1 < i < long - 2 else 4.8)


def still(art):
    """Everything that never moves, painted once."""
    if art not in _STILL:
        T = Tones()
        street(T, art)
        for k, tone in zip(reversed(PLAN[art]['far']), (5.4, 5.8)):
            bridge_far(T, art, k, tone)
        walls(T, art)
        bridge(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art)
    stroller(T, art, 'P', p)
    stroller(T, art, 'O', p)
    stroller(T, art, 'S', p)
    posts(T, art)
    flakes(T, art, p)
    gust(T, art, p)
    shade = np.hypot((XX - at_pose(W_WAY, p)[0] - 7) / 9.0, (YY - PLAN[art]['foot'] - .3) / 1.5) < 1
    T.lift(shade & T.isa(SNOW), -1.6)
    walker(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'skywalks')


if __name__ == '__main__':
    skies = {'blue hour': [(y, pk.shade('ia_bluehour', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
