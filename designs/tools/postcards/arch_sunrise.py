"""arch-sunrise: the great steel arch of St. Louis turning from slate to rose to gold at sunrise, an early runner and four Canada geese; the second design of the Missouri series, for 19 April 2028, on a 64x64 LED panel.

The picture. One tall slim arch of stainless steel stands with both feet on the grass. Behind it lie a wide calm river, a low far bank and a bank of violet cloud; the sky goes from slate through violet to dusty rose. A pale path crosses the lawn in front. We stand on the city side and look east over the Mississippi, a little to the right of the sunrise, so the sun itself stays outside the left edge.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The arch is slate. The light gets over the cloud and touches the crown: rose, then gold. It comes down both legs one short piece after another. A runner comes along the path, but a line of geese is crossing it, so she jogs on the spot. The last goose stops half way: the first patch of sun has reached the grass exactly there. It stretches its neck, row by row, and stands still (its eye, open or shut, is black in black at this size and is left out). The runner looks at the goose, then up the arch, and forgets to jog; the sun spreads over the whole lawn and the shadow of the arch lies on it as two soft dark legs that lean together. Then the cloud climbs again.

How the loop closes. The same bank of cloud explains both ways of the light: what stands high sees over it first and loses the sun last. So the gold comes from the crown down, and the grey comes from the feet up. When the patch on the grass goes out, the goose has no more reason to stand there and waddles after the others, and the runner can run on. While she leaves at the right the next geese come in at the left, and the arch is slate again. Pose 0 of the loop is in the middle of the story, with the gold half way down and everybody in the picture.

The face. The light text pair stands on the sky before dawn, deep slate down to row 24. The whole arch stands below it, 30 px high and wide, from row 28 to row 57. At 34 px its feet reach row 61 and leave no lawn for the shadow, and the runner and the geese then walk through the steel; at 28 px it is the smallest thing one remembers. The art version has it 48 px high with four rows of sky above the crown.

Facts, each from a page that was read. National Park Service, Gateway Arch National Park, fact sheet: 192 m high and 192 m wide from outside to outside; the section is an equilateral triangle with sides of 16.46 m at the foot and 5.18 m at the crown. The curve through the middle of the sections is a weighted catenary; its formula, with the constants 68.7672 and 3.0022, is given in Wikipedia's article on the Gateway Arch, and the generator computes it with the triangle's own depth at every height. The left half is computed and the right half is its mirror image. The arch stands on the west bank of the river, so the sun rises across the water and shadows fall toward the city, toward us. US Naval Observatory: sunrise in St. Louis on 18 April 2028 at 6:19 daylight time; by the formulae of NOAA's solar calculator the sun comes up 14 degrees north of east. National Park Service, birds of the park: Canada geese are among the birds that probably nest in or near the grounds. Missouri Department of Conservation: 61 to 122 cm long, black head and neck, a white patch along the cheeks, the giant subspecies resident in the state.

Sizes. The arch: 4 m to a pixel in the art, so its legs come to 3.6 px at the foot (drawn 4) and 1.1 px at the crown (drawn 2, one lit and one shaded). On the face 6.4 m to a pixel: 2.2 px at the foot (drawn 2), 0.7 px at the crown (drawn 1), with 2 to 3 px in a row where the leg slants. The people of the foreground have a scale of their own, 8.5 px to the metre: the runner 14 px, 1.65 m; a goose 7 px from bill to tail, 82 cm, and 7 px high.

Where it departs from them. Seen from where a runner is 14 px tall, the feet of an arch 48 px high would stand almost on the horizon; the lawn is tipped toward us so that grass, shadow and river all show. In life the side toward the city is in shade at sunrise and only its edges catch the sun; here the outer flank is drawn gold and the inner edge rose. The sun needs a good deal longer than ten seconds to come down 192 m. The patch of sun on the lawn is a storyteller's; the light would come to the whole lawn at much the same time.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'arch-sunrise'
FRAMES, SPEED = 48, 200
META = {"title": "The Arch", "category": "creative",
        "description": "First light at the great steel arch of St. Louis, on the west bank of the Mississippi. The crown turns rose, then gold, and the light slides down both legs to the grass. An early runner has to wait for a line of geese, and the last goose stops right in the first patch of sun. "
                       "#missouri #stlouis #sunrise #running #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'mo_dawnsteel': pk.make_ramp(['#28324A', '#4E5C74', '#8A90A0', '#D0A09C', '#FFC878', '#FFFBE0']),
    'mo_dawnriver': pk.make_ramp(['#1C2A44', '#36466A', '#6E6E90', '#C08A94', '#F8BE88', '#FFF0C0']),
    'mo_chertbar': pk.make_ramp(['#44485A', '#7A7878', '#AEA494', '#D4C6AC', '#EFE4CA', '#FFFAEC']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'mo_blackslab': pk.make_ramp(['#0A0C12', '#1C2028', '#363C46', '#626870', '#A2A6A6', '#EAEAE2']),
    'mo_hornblack': pk.make_ramp(['#0C1020', '#262C3C', '#565C68', '#98988E', '#DEDAC2', '#FFFCEC']),
    'mo_henbrown': pk.make_ramp(['#22162A', '#503428', '#865C3A', '#BC9060', '#E6C89C', '#FEF2DA']),
    'mo_wetmeadow': pk.make_ramp(['#142C30', '#2C5440', '#5A8248', '#98AE64', '#D4CC94', '#F8F0CC']),
    'mo_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_gravel': pk.make_ramp(['#4C4660', '#76687A', '#A28E88', '#C8B09A', '#E6D2B4', '#FCF0D8']),
})
# drawn in quarter steps
FINE = ('mo_hollowshade', 'mo_dawnriver', 'mo_dawnsteel',)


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


# ---- the plan of each version: crown row, height and width of the arch in pixels, its first column, the row where the far bank meets the river, the first row of grass, how far the actors stand to the right
PLAN = {False: dict(crown=28, size=30, left=20, bank=46, lawn=51, dx=0), True: dict(crown=4, size=48, left=8, bank=41, lawn=47, dx=11)}


# ---- the arch: the weighted catenary of its centre line in feet, a section that narrows from 54 ft at the foot to 17 ft at the crown; seen square on, its depth is the triangle's height
def steel(size, left, crown):
    """Two masks, the lit outer flank and the shaded inner edge. The left half is computed, the right half is its mirror."""
    x = np.linspace(-299.2239, 0, 1500)
    k = 3.0022 / 299.2239
    y = 625.0925 - 68.7672 * (np.cosh(k * x) - 1)
    slope = -68.7672 * k * np.sinh(k * x)
    q = 125.1406 + (1262.6651 - 125.1406) * (np.cosh(k * x) - 1) / (np.cosh(3.0022) - 1)
    deep = np.sqrt(q * 4 / np.sqrt(3)) * np.sqrt(3) / 2                       # the height of the triangle
    nx, ny = -slope / np.hypot(1, slope), 1 / np.hypot(1, slope)              # the way out
    f = size / 630.0
    on, lit = np.zeros((N, N)), np.zeros((N, N))
    for u in np.linspace(0, 1, 25):                                          # 0 the inner edge, 1 the outer flank
        d = (u - 2 / 3) * deep
        px, py = left + (x + nx * d + 315) * f, crown + (630 - y - ny * d) * f
        i, j = np.floor(px).astype(int), np.floor(py).astype(int)
        ok = (i >= 0) & (i < N) & (j >= 0) & (j < N)
        np.add.at(on, (j[ok], i[ok]), deep[ok])
        np.add.at(lit, (j[ok], i[ok]), (u * deep)[ok])
    # a pixel belongs to the steel when the curve covers enough of it, and each stretch keeps at least one
    half = left + size // 2
    m = on > .30 * on[crown + size // 2:crown + size].max()
    out = on > 0
    for r in range(crown, crown + size):                                      # the outermost pixel of every row, the topmost of every column
        c = np.nonzero(out[r, left:half])[0]
        if len(c):
            m[r, left + c[0]] = True
    for c in range(left, half):
        r = np.nonzero(out[:, c])[0]
        if len(r):
            m[r[0], c] = True
    u = np.where(on > 0, lit / np.maximum(on, 1e-9), 1)
    top = np.zeros((N, N), bool)                                              # the outer edge is always the lit one, also where the steel is one pixel thin
    for c in range(left, half):
        r = np.nonzero(m[:, c])[0]
        if len(r):
            top[r[0], c] = True
    for r in range(crown, crown + size):
        c = np.nonzero(m[r, left:half])[0]
        if len(c):
            top[r, left + c[0]] = True
    a, b = m & ((u >= .5) | top), m & (u < .5) & ~top
    for z in (a, b):
        z[:, half:] = False
        z[:, half:half + size // 2] = z[:, left:half][:, ::-1]
        z[crown + size:] = False
    return a, b


STEEL = {art: steel(v['size'], v['left'], v['crown']) for art, v in PLAN.items()}

# ---- the light, by the pose of the story: how far the gold has come down the steel (0 the crown, 1 the foot), how much sun lies on the grass, how high the bank of cloud stands
#          pose, gold, sun, cloud
LIGHT = ((5, -.33, 0, 5.8), (7, -.5, 0, 5.4), (12, .01, 0, 4.4), (13, .14, 0, 4.2), (20, .95, .2, 3), (21, 1.08, .4, 3), (22, 1.2, .6, 2.8), (23, 1.34, .8, 2.6), (24, 1.45, 1, 2.4), (25, 1.45, 1, 2.4), (26, 1.35, .75, 2.6), (27, 1.22, .5, 2.8), (28, 1.08, .3, 3), (29, .94, 0, 3.4), (37, -.33, 0, 5.8))


def light(s):
    s = s % BEATS if s % BEATS >= 5 else s % BEATS + BEATS
    t = [v[0] for v in LIGHT]
    return [float(np.interp(s, t, [v[i] for v in LIGHT])) for i in (1, 2, 3)]


def arch(T, art, gold):
    v = PLAN[art]
    r = (YY - v['crown']) / v['size']
    t = np.clip((gold - r) / .16 + .5, 0, 3.3)                                   # 0 slate, 1 rose, 2 gold, 3 blinding
    a, b = STEEL[art]
    T.put(a, 'mo_dawnsteel', whole(np.interp(t, (0, 2.1, 2.9, 3.3), (1.0, 5.4, 8.0, 9.2)), 4))
    T.put(b, 'mo_dawnsteel', whole(np.interp(t, (0, 2.1, 2.9, 3.3), (0.2, 3.4, 5.4, 6.4)), 4))


# ---- sky, cloud, far bank, river
def back(T, art, gold, sun, cloud):
    v = PLAN[art]
    h = v['bank']
    warm = np.clip(gold + .1, 0, 1)
    if art:
        s = np.interp(YY, (0, 12, 26, 34, 40), (3.6, 3.8, 4.4, 5.2, 6.0))
        low = np.interp(YY, (22, 40), (0, 1.2))
    else:
        s = np.interp(YY, (0, 12, 24, 28, 34, 44), (.2, .8, 1.7, 3.9, 5.0, 6.0))
        low = np.interp(YY, (28, 44), (0, 1.2))
    T.put(YY >= 0, 'mo_dawnriver', whole(s + warm * low, 4))
    top = h - 2 - cloud + 1.6 * np.sin(XX / 7.0 + 1) * np.sin(XX / 17.0) + 1.2 * (vn(XX / 5.0, 0 * XX, 1.0, 3) - .5)
    T.put((YY >= top) & (YY < h), 'mo_dawnriver', whole(4.2 + .5 * warm - .1 * (YY - top), 4))
    T.put((YY >= top) & (YY < top + 1), 'mo_dawnriver', whole(5.4 + 1.2 * warm + .6 * (vn(XX / 6.0, 0 * XX, 1.0, 19) - .5), 4))
    trees = h - .6 - 2.4 * vn(XX / 3.6, 0 * XX, 1.0, 7) * (.4 + .6 * vn(XX / 11.0, 0 * XX, 1.0, 8))
    T.put((YY >= trees) & (YY < h + 1), 'mo_hollowshade', 3.0)
    wet = YY >= h + 1
    # calm water: lighter under the far bank, long level strokes one step apart
    k = np.interp(YY - h, (1, 6), (4.9, 3.7)) + .4 * warm
    T.put(wet, 'mo_dawnriver', whole(k, 4))
    T.put(wet & (vn(XX / 9.0, YY * 1.3, 1.0, 11) > .64), 'mo_dawnriver', whole(k + .7, 4))
    T.put(wet & (vn(XX / 8.0, YY * 1.3, 1.0, 13) > .70), 'mo_dawnriver', whole(k - .6, 4))


# ---- the lawn, the path and the shadow of the arch on both
def path_row(x):
    """The row on which the runner's shoes stand."""
    return 60 + np.clip(np.asarray(x, float) - 14, 0, 60) * .035


def patch(art, sun):
    """How much sun lies on each pixel of the lawn (0 to 1): first a small patch round the last goose, then all of it in small steps."""
    x, y = STOP[0] + PLAN[art]['dx'] + 3, STOP[1] - 1
    e = np.hypot((XX - x) / 8.0, (YY - y) / 2.8) + .25 * (vn(XX / 2.6, YY / 1.3, 1.0, 21) - .5)
    spot = np.clip((1.3 - e) * 2.5, 0, 1) * min(1, sun / .4)
    return np.maximum(spot, np.clip((sun - .4) / .6, 0, 1)), spot


def lawn(T, art, sun):
    v = PLAN[art]
    edge = v['lawn'] + .9 * np.sin(XX / 10.0 + 2)
    on = YY >= edge
    T.put(on, 'mo_hollowshade', whole(np.interp(YY, (v['lawn'], 63), (5.0, 5.8)) + .9 * (vn(XX / 4.5, YY / 1.3, 1.0, 17) - .5), 2))
    p = path_row(XX - v['dx'])
    T.put(on & (np.abs(YY - p) <= 1.4), 'mo_gravel', 3.6)
    g, spot = patch(art, sun)
    grass = on & T.isa('mo_hollowshade')
    T.lift(on, whole(1.6 * np.where(grass, np.minimum(g, .5), g), 4))
    T.put(grass & (g > .5), 'mo_wetmeadow', whole(np.clip(T.step, 0, 10) - 2.4 + 2.2 * g + .8 * spot, 2))
    # the shadow: two legs that lean together toward us
    foot = v['crown'] + v['size'] - 1
    for x0, lean, w in ((v['left'] + 1, .62, 1.5), (v['left'] + v['size'] - 2, -.30, 1.5)):
        x = x0 + lean * (YY - foot)
        m = (YY > foot) & (np.abs(XX - x) <= w + .04 * (YY - foot))
        T.lift(m, -whole(.5 + 1.9 * g, 2))


# ---- the geese: Canada geese, 7 px from bill to tail; three walking poses and one that has found the sun
COAT = {'k': ('mo_hornblack', .6), 'w': ('mo_hornblack', 8.8), 'b': ('mo_henbrown', 3.0), 'B': ('mo_henbrown', 4.4), 'd': ('mo_henbrown', 2.0), 'p': ('mo_henbrown', 6.4), 'l': ('mo_hornblack', 1.6)}
BIRD = {'a': ['....kk.', '....kwk', '....k..', '.BBbkp.', 'dbBbbp.', '.wbbpp.', '..l..l.'],
        'b': ['.....kk.', '.....kwk', '....kk..', '.BBbkp..', 'dbBbbp..', '.wbbpp..', '...ll...'],
        'c': ['....kk.', '....kwk', '....k..', '.BBbkp.', 'dbBbbp.', '.wbbpp.', '..l.l..'],
        'up': ['....kk.', '....kwk', '....k..', '....k..', '.BBbkp.', 'dbBbbp.', '.wbbpp.', '..l.l..'],
        'sun': ['....kk.', '....kwk', '....k..', '....k..', '....k..', '.BBbkp.', 'dbBbbp.', '.wbbpp.', '..l.l..']}


def goose(T, x, foot, pose, sun):
    c = {k: (n, min(10, s + (.8 * sun if k != 'k' else 0))) for k, (n, s) in COAT.items()}
    T.put((YY == foot + 1) & (XX >= x + 1) & (XX <= x + 5) & (YY < N), 'mo_hollowshade', 4.0)
    T.sprite(BIRD[pose], x, foot, c)


# ---- the runner, 14 px: drawn facing right on a sheet of her own, the middle of the body on column 32, the shoes on row 60
BONE = 2.1
HER = dict(h=('mo_hair', 1.2), s=('mo_skinwheat', 6.0), m=('mo_skinwheat', 5.2), e=('mo_hair', 0), c=('mo_coral', 5.6), C=('mo_coral', 6.8), D=('mo_coral', 5.0),
           j=('mo_blackslab', 1.6), J=('mo_blackslab', 2.8), b=('mo_chertbar', 8.6))
FACE = {'run': ['..hhh..', 'hhhhss.', 'h.hses.', '..hssss', '...ssm.'],
        'on': ['..hhh..', '.hhhss.', 'hhhses.', 'h.hssss', 'h..ssm.'],
        'hop': ['..hhh..', 'hhhhss.', 'h.hses.', 'h.hssss', '...ssm.'],
        'low': ['..hhh..', '.hhhhs.', 'hhhsss.', 'h.hsess', 'h..ssm.'],
        'up': ['..hhs..', '.hhses.', 'hhhssss', 'h.hssm.', 'h..ss..']}
LEGS = {'reach': (['.jjJ..', 'jj.JJ.', 'j...J.', 'b....J', '.....bb'], 29), 'pass': (['.jJJ.', '.jJJ.', 'jj.J.', 'b..J.', '...bb'], 29), 'push': (['.jjJJ.', '.j..JJ', 'jj..J.', 'j...J.', 'bb..bb'], 29),
        'hopa': (['.jJJ.', '.jjJJ', '..jJ.', '..jbb', '..bb.'], 29), 'hopb': (['.jJJ.', '.jJJ.', '.jjJ.', 'bb.J.', '...bb'], 29), 'stand': (['.jJJ.', '.jJJ.', '.j.J.', '.j.J.', '.bbbb'], 29)}


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


ARMS = []


def arm(S, a, off, far):
    """A sleeve from shoulder a over a bent elbow behind it to the fist at a + off."""
    c = a[0] + off[0], a[1] + off[1]
    e = joint(a, c, 1, BONE)
    ARMS.append(('far' if far else 'near', a, e, c))
    for u, w in ((a, e), (e, c)):
        S.put(along(u, w, .55), *HER['D' if far else 'C'])
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    for i, j in ((0, 0), (0, -1)):
        S.dot(x + i, y + j, HER['s'][0], HER['s'][1] - .5 * far)


#       near fist, far fist from the shoulder; legs; lean; head; how far off the ground
RUN = {'r1': ((.5, 1.8), (3.4, .3), 'reach', 1, 'run', 0), 'r2': ((1.8, 1.4), (2.9, .8), 'pass', 1, 'run', 1), 'r3': ((3.4, .3), (.5, 1.8), 'push', 1, 'run', 0),
       'h1': ((2.9, .5), (.6, 1.8), 'hopa', 0, 'on', 0), 'h2': ((.6, 1.8), (2.9, .5), 'hopb', 0, 'hop', 0),
       'goose': ((2.0, 1.2), (.2, 1.8), 'stand', 0, 'low', 0), 'arch': ((2.0, 1.2), (.2, 1.8), 'stand', 0, 'up', 0)}


def runner(T, x, foot, pose, sun):
    S = Tones()
    near, far, legs, lean, face, off = RUN[pose]
    rows, u = LEGS[legs]
    S.sprite(rows, u, 60, HER)
    hem = 60 - len(rows)
    arm(S, (32.6 + lean, hem - 2.6), far, True)
    for j, row in enumerate(('.ccC', 'cccC', '.ccC', '.ccc')):
        S.sprite([row], 30 + (lean if j < 2 else 0), hem - 3 + j, HER)
    S.sprite(FACE[face], 28 + lean, hem - 4, HER)
    arm(S, (31.4 + lean, hem - 2.6), near, False)
    T.put((YY == foot + 1) & (XX >= x - 2) & (XX <= x + 3), 'mo_gravel', 2.4)
    S.lift(S.step >= 0, .6 * sun)
    ys, xs = np.nonzero(S.step >= 0)
    for y, u in zip(ys, xs):
        T.dot(x + u - 32, foot - off + y - 60, S.names[S.name[y, u]], S.step[y, u])


# ---- what happens, pose by pose. Pose 0 of the loop is pose START of the story
START = 18
STOP = (28, 61)                                                               # where the last goose finds the sun: its first column and the row of its feet
GAIT = ('a', 'b', 'c', 'b')


def goose_at(n, s, dx):
    """First column, row of the feet and pose of goose n (0 the first in line, 3 the last)."""
    x = STOP[0] + 3 * (s - 20) + 9 * (3 - n)
    if n == 3 and s >= 20:
        x = STOP[0] + (3.6 * (s - 26) if s > 26 else 0)
    x += dx
    y = np.interp(x - dx, (0, 28, 64), (63, 61, 57))
    if n == 3 and 20 <= s <= 26:
        return x, y, {20: 'a', 21: 'c', 22: 'up', 26: 'up'}.get(s, 'sun')
    return x, y, GAIT[(s + n * 3) % 4]


def runner_at(s, dx):
    if s < 17:
        return 12 - 5 * (17 - s) + dx, ('r1', 'r2', 'r3', 'r2')[s % 4]
    if s < 22:
        return 12 + dx, 'h1' if s % 2 else 'h2'
    if s < 30:
        return 12 + dx, 'goose' if s < 24 or s >= 27 else 'arch'
    return 12 + 5.5 * (s - 29) + dx, ('r1', 'r2', 'r3', 'r2')[s % 4]


def scene(p, art):
    s = (p + START) % BEATS
    v = PLAN[art]
    gold, sun, cloud = light(s)
    T = Tones()
    back(T, art, gold, sun, cloud)
    lawn(T, art, sun)
    arch(T, art, gold)
    g = patch(art, sun)[0]
    out = []
    for t in (s - BEATS, s, s + BEATS):
        for n in range(4):
            x, y, pose = goose_at(n, t, v['dx'])
            if -5 < x < N - 1:
                out.append((round(float(y)), 0, int(round(x)), pose))
        x, pose = runner_at(t, v['dx'])
        if 2 < x < N + 2:
            out.append((round(float(path_row(x - v['dx']))), 1, int(round(x)), pose))
    for y, who, x, pose in sorted(out):
        lit = float(g[min(63, y), min(63, max(0, x + 2))])
        (runner if who else goose)(T, x, y, pose, lit)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the arch')


if __name__ == '__main__':
    skies = {'the river sky before dawn': [(y, pk.shade('mo_dawnriver', s)) for y, s in ((0, .2), (12, .8), (24, 1.7))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
