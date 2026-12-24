"""rose-monday: a Carnival float with a huge laughing paper head in a narrow street in Cologne, below the cathedral's twin spires; Germany, on a 64x64 LED panel.

The picture. Midday on Rose Monday, cold and bright: the sun reaches the gables, the street lies in blue shade. A low flatbed dressed in stripes of two reds, a yellow fringe and a garland of paper flowers
carries one papier-mache jester's head: strips the colour of parchment with their seams showing, round pink cheeks, squeezed laughing eyes, and a slipped cap of three stuffed points in blue, yellow and green, each
with a gold bell. It is nobody. Three riders in bright jackets, bobble hats and scarves throw wrapped sweets and small bouquets. In front, near us, the crowd: a strawberry seen from behind, a child dressed
as a bee and somebody in a frog's hood, two umbrellas held upside down by the handle. Two people lean out of windows, and over the roofs at the end of the street stand the spires, pale with distance.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The riders wind up and throw a first handful, then a bigger one. The head laughs and nods, its bells swing. Sweets fall on real
arcs, a size larger as they come nearer, and the bee's pink umbrella fills. The child cheers with one arm up, then takes the sweets out of the umbrella by the handful; the head closes its mouth and smiles,
the bells sway, the riders bob, and the next handful is on its way. Frame 0 is the thick of the second shower.

How the loop closes. The float does not cross the panel: it stands at one of the parade's many halts, so nothing has to leave and come back. The umbrella is emptied by the child's hand, every sweet lands
or drops behind the crowd, and the head is back at rest.

The face. Plain sky holds the clock. The float is drawn again, smaller, from row 28 down; a tall house at the left edge and the spires at the right edge stand clear of the clock, and nothing moves at columns 10
to 54 above row 28.

The place, from written sources: the cathedral's towers are about 157 m high, the spires a little over a third of that, the west front some sixty across. Houses, float and light are invented.

Scale. Art: float and riders 6 to 6.5 px a metre: a rider 11 rows, the flatbed 53 columns (about 8.5 m), the paper head with its cap 31 rows, 2.8 times a rider. The people in front are about three times
nearer. The towers at 0.2 px a metre (31 rows, about 350 m off). Face: float and riders about 5 px a metre, the head 20 rows and a rider 9.

New here: `SPIRE`, `front` (a tall painted house front with a sun line across it), `stamp` (a stuffed, tapering, shaded curve), `paper_head`, `flatbed`, `garland`, `RIDER`, `umbrella` (upside down, with ribs, a
hooked handle and a heap of sweets), `BEE`, `BERRY`, `FROG`, `limb`, `flights` and `shower`. The de_* ramps and the text pair are the opener's (`rhine_castle.py`)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rose-monday'
FRAMES, SPEED = 48, 200
META = {"title": "Rose Monday", "category": "holiday",
        "description": "Rose Monday in Cologne: a Carnival float with a huge laughing paper head comes by below the twin spires, sweets rain down, and the crowd catches them in umbrellas held upside down. "
                       "#germany #carnival #pixelart"}
# the series' text pair for pale skies
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({
    # clear pale winter blue (2-6) going to cream at the horizon (8-10)
    'de_day': pk.make_ramp(['#3A6090', '#6594BE', '#92B9D3', '#BBD2DA', '#E4DFCB', '#FFF2DA']),
    # dusk: blue-violet overhead (0-5), plum rose (6), coral at the horizon (8-9)
    'de_dusk': pk.make_ramp(['#151B40', '#26315F', '#454B7E', '#79648E', '#CB7F82', '#FAB98E']),
    'de_cobble': pk.make_ramp(['#1C2236', '#3A4258', '#646A78', '#92928E', '#C2B8A2', '#EEE0C2']),
    # slate roofs: blue-black (0-2), slate (3-5), silver in the sun (7-9)
    'de_slate': pk.make_ramp(['#141A2E', '#2A3248', '#485268', '#727E90', '#A6AEB2', '#DEDCCC']),
    # white plaster: pale blue shade (3-5), honey cream in the sun (7-9)
    'de_plaster': pk.make_ramp(['#42547E', '#7288B0', '#A2B4CE', '#D2D0CC', '#F6E3BC', '#FFF5DE']),
    # fresh carving wood
    'de_limewood': pk.make_ramp(['#3C2830', '#745040', '#AC7E54', '#D8AE74', '#F4D6A2', '#FFF2D4']),
    'de_iron': pk.make_ramp(['#0C1020', '#1E2434', '#363E4E', '#5A626C', '#8E9090', '#D0C8B4']),
    'de_steel': pk.make_ramp(['#182234', '#364458', '#5E6E80', '#8E9CA6', '#C0C6C4', '#F0ECDC']),
    # lamps and lit windows: dim rose (0-2), amber (4-6), bright (7-10)
    'de_lamp': pk.make_ramp(['#3A2234', '#7E4434', '#C87C34', '#F8B44A', '#FFDC8C', '#FFF7DC']),
    'de_torch': pk.make_ramp(['#3A1626', '#86282A', '#D4502A', '#FA9234', '#FFCF62', '#FFF6C8']),
    'de_paint_red': pk.make_ramp(['#320E28', '#701830', '#B02A34', '#E04A3E', '#FA8C6C', '#FFD4BA']),
    'de_paint_yellow': pk.make_ramp(['#4E3038', '#966430', '#DA9C2C', '#FCCB46', '#FFE78C', '#FFF9D4']),
    'de_paint_blue': pk.make_ramp(['#121C46', '#1E3A78', '#3464AC', '#6494CC', '#A6C6E0', '#E8F0F0']),
    'de_paint_green': pk.make_ramp(['#0C2830', '#14503E', '#287C4A', '#58A85A', '#A2D084', '#E6F4CA']),
    'de_paint_violet': pk.make_ramp(['#20123E', '#44286C', '#744896', '#A67CBE', '#D6B6DE', '#F8ECF4']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    # this design's own: the cathedral's stone pale with distance; papier-mache the colour of parchment, nobody's skin; painted fronts with a cool shade end; the pink of cheeks and paper flowers
    'de_haze': pk.make_ramp(['#4C6488', '#6A86A8', '#88A4C0', '#A6BECE', '#C6D2D2', '#E6E4D6']),
    'de_papier': pk.make_ramp(['#54486A', '#8A7C8C', '#BEA892', '#E2CE9E', '#F6E8BC', '#FFF8E0']),
    'de_front_rose': pk.make_ramp(['#33315A', '#5C5078', '#8E6E86', '#C48C88', '#ECB89C', '#FFE4C6']),
    'de_front_ochre': pk.make_ramp(['#33345A', '#5E5A74', '#947E74', '#CCA262', '#F0CA82', '#FFECC0']),
    'de_front_mint': pk.make_ramp(['#283A5C', '#486484', '#6C8E96', '#9AB698', '#CCD8AE', '#F4F2D2']),
    'de_front_blue': pk.make_ramp(['#263260', '#44588C', '#6886B0', '#96B0C6', '#D0D8D0', '#FCF2DC']),
    'de_pink': pk.make_ramp(['#4A1C46', '#8A3460', '#D0587C', '#F48C9A', '#FFC0BE', '#FFE8E0']),
})
FINE = ('de_day', 'de_haze')      # quarter steps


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


# ---- the plan of each version: rows and columns on the panel

PLAN = {
    True: dict(sky=[(0, 1.8), (6, 2.3), (14, 3.5), (24, 5.2)], deck=39, head=(23, 27.0, 1.0)),
    False: dict(sky=[(0, 2.1), (4, 2.1), (12, 2.3), (25, 2.6), (31, 3.4), (42, 5.2)], deck=47, head=(24, 40.0, 0.68)),
}


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the town

# one of the cathedral's towers, pale with distance: a slim openwork spire to a plain point, sky through its tracery, on a tower of tall dark openings; sun from the right
SPIRE = ['...L...', '...L...', '...L...', '..dL...', '..dL...', '..dLL..', '..doL..', '..dLL..', '.ddoL..', '..dLLL.', '.dmoLL.', '.dmLoL.', '.doLLL.', 'ddmoLLL', '.dmLoL.', 'ddoLLLL', 'dmmLLLL',
         'dmmmLLL', 'dkmkLkL', 'dkmkLkL', 'dkmkLkL', 'dkmkLkL', 'dmmLLLL', 'dmmmLLL', 'dkmkLkL', 'dkmkLkL', 'dkmkLkL', 'dkmkLkL', 'dmmLLLL', 'dmmmLLL', 'dmmLLLL']
SPIRE_SMALL = ['..L.', '..L.', '..L.', '.dL.', '.dL.', '.dL.', '.doL', '.dLL', 'ddLL', 'dmoL', 'dmLL', 'doLL', 'dmLL', 'dmLL', 'dkLL', 'dkLL', 'dkLL', 'dmLL', 'dmLL', 'dkLL', 'dkLL', 'dkLL', 'dmLL', 'dmLL',
               'dkLL', 'dkLL', 'dkLL', 'dmLL', 'dmLL', 'dmLL']
SPIRE_INK = dict(d=('de_haze', 1.0), m=('de_haze', 3.0), L=('de_haze', 7.6), k=('de_haze', 0.8), o=('de_haze', 5.0))


def cathedral(T, art):
    """The two west towers over the roofs at the end of the street, and the gable between them."""
    if art:
        for x in (41, 50):
            T.sprite(SPIRE, x, 30, SPIRE_INK)
        T.put(box(48, 21, 49, 31), 'de_haze', 3.0)
        T.put(box(48, 20, 48, 20), 'de_haze', 4.4)
    else:
        for x in (55, 60):
            T.sprite(SPIRE_SMALL, x, 34, SPIRE_INK)
        T.put(box(59, 20, 59, 34), 'de_haze', 2.6)


def front(T, x0, x1, eave, foot, paint, gable, sun, rows, cols, roof='de_slate', step=2.6, warm=()):
    """A tall narrow house front: a gable ('step', 'point' or 'hip'), windows in uneven columns, blue shade below the line `sun` (row at the left edge, row at the right edge) and sun above it.
    rows: the top row of each floor's windows; cols: (column, width) of the windows; warm: the (column, floor) of windows with a lamp on."""
    cx = (x0 + x1) / 2
    on = box(x0, eave, x1, foot)
    half = (x1 - x0) / 2
    if gable == 'point':
        tall = half * 1.25
        on |= (YY < eave) & (YY >= eave - tall) & (np.abs(XX - cx) <= half * (1 - (eave - YY) / (tall + 0.6)))
    elif gable == 'step':
        for i in range(1, int(half / 1.5) + 1):
            on |= box(x0 + 1.5 * i, eave - 2 * i, x1 - 1.5 * i, eave)
    else:
        T.put((YY < eave) & (YY >= eave - 4) & (XX >= x0 + (eave - YY) * 0.6) & (XX <= x1 - (eave - YY) * 0.6), roof, 4.4)
    line = sun[0] + (sun[1] - sun[0]) * (XX - x0) / max(1, x1 - x0)
    lit = on & (YY < line)
    grain = 0.7 * (vn(XX / 2.4, YY / 2.0, 1.0, int(x0) + 60) - 0.5)
    T.put(on, paint, whole(step + grain - 0.5 * (XX == x0), 2))
    T.put(lit, paint, whole(5.7 + grain - 0.8 * (XX == x0), 2))
    if gable != 'hip':                                          # the coping of the gable
        top = on & ~shifted(on, 0, 1)
        T.put(top & (YY < line), paint, 8.6)
        T.put(top & (YY >= line), paint, step + 1.4)
    for f, y in enumerate(rows):
        for i, (x, w) in enumerate(cols):
            if not on[min(N - 1, max(0, y)), min(N - 1, max(0, x))]:
                continue
            h = 4 if w > 1 else 3
            glass = ('de_lamp', 6.0) if (i, f) in warm else ('de_slate', 2.0)
            T.put(box(x, y, x + w - 1, y + h - 1), *glass)
            T.put(box(x, y + h, x + w - 1, y + h) & on, paint, 8.6 if y + h < sun[0] else step + 1.8)
    return on


LOOKERS = {                       # people leaning out of open windows; the wave: one arm out
    0: ['.hhh.', '.hSS.', '.sSS.', 'CCCCc'],
    1: ['.hhhS', '.hSSC', '.sSSC', 'CCCC.'],
}


def looker(T, x, foot, wave, hair, skin, cloth, flip=False):
    T.sprite(LOOKERS[wave], x, foot, dict(h=('de_hair', hair), S=('de_skin', skin), s=('de_skin', skin - 1.2), C=(cloth, 5.8), c=(cloth, 4.2)), flip)


# column, sill row, wave from pose to pose of the story, hair, skin, jacket, facing left
WINDOWS = {
    True: [(0, 15, (6, 12), 2.0, 5.2, 'de_paint_yellow', False), (59, 27, (14, 21), 5.0, 8.0, 'de_pink', True)],
    False: [(0, 18, (6, 12), 2.0, 5.2, 'de_paint_yellow', False), (57, 38, (14, 21), 5.0, 8.0, 'de_pink', True)],
}


_STILL = {}


def town(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY < N, 'de_day', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        cathedral(T, art)
        if art:
            # low roofs at the end of the street, then the fronts coming toward us on both sides
            front(T, 47, 58, 29, 41, 'de_front_ochre', 'hip', (30, 29), (32,), ((49, 1), (54, 1)))
            front(T, 41, 47, 27, 41, 'de_front_rose', 'point', (30, 28), (30,), ((42, 1), (45, 1)))
            front(T, 32, 40, 20, 41, 'de_front_blue', 'step', (12, 12), (30,), ((37, 2),))
            front(T, 20, 31, 20, 41, 'de_front_ochre', 'point', (22, 17), (), ())
            front(T, 9, 19, 4, 41, 'de_front_mint', 'step', (18, 13), (4, 31), ((14, 3),))
            front(T, -5, 8, -4, 41, 'de_front_rose', 'hip', (14, 9), (1, 11, 21, 31), ((1, 3), (6, 2)))
            front(T, 58, 70, 13, 41, 'de_front_mint', 'step', (24, 20), (14, 23, 32), ((60, 3),))
        else:
            front(T, 46, 54, 37, 48, 'de_front_ochre', 'hip', (38, 37), (39,), ((48, 1), (52, 1)))
            front(T, 39, 46, 35, 48, 'de_front_rose', 'point', (37, 36), (37,), ((41, 1), (44, 1)))
            front(T, 30, 38, 37, 48, 'de_front_blue', 'step', (31, 31), (40,), ((36, 2),))
            front(T, 20, 29, 33, 48, 'de_front_ochre', 'point', (37, 34), (), ())
            front(T, 8, 19, 32, 48, 'de_front_mint', 'step', (37, 34), (32, 39), ((12, 2),))
            front(T, -5, 8, 12, 48, 'de_front_rose', 'point', (26, 22), (14, 24, 34), ((1, 3), (6, 1)))
            front(T, 55, 68, 33, 48, 'de_front_mint', 'hip', (36, 34), (34, 42), ((58, 3),))
        foot = 42 if art else 49
        g = vn(XX / 2.6, YY / 1.2, 1.0, 31) - 0.5
        T.put(YY >= foot, 'de_cobble', whole(2.6 + 1.3 * g + 0.05 * (YY - foot), 2))
        for y in range(foot + 1, N, 2):                          # joints, each course cut at its own places
            for x in range(-3, N, 5):
                T.lift(box(x + int(4 * _hash(x, y, 3)), y, x + 1 + int(4 * _hash(x, y, 3)) + (y > foot + 8), y), -0.9)
        _STILL[art] = T
    return _STILL[art].copy()


# ---- the float

def stamp(T, pts, r0, r1, name, step, lit=0.0):
    """A thick tapering curve through three points (a quadratic Bezier), radius r0 to r1, shaded round: lit on the upper right."""
    (ax, ay), (bx, by), (cx, cy) = pts
    best = np.full((N, N), 9.0)
    tone = np.zeros((N, N))
    for t in np.linspace(0, 1, 41):
        x = (1 - t) ** 2 * ax + 2 * t * (1 - t) * bx + t * t * cx
        y = (1 - t) ** 2 * ay + 2 * t * (1 - t) * by + t * t * cy
        r = r0 + (r1 - r0) * t
        dx, dy = XX - x, YY - y
        d = np.hypot(dx, dy) / r
        new = d < best
        best = np.where(new, d, best)
        tone = np.where(new, (0.55 * dx - 0.75 * dy) / r, tone)
    on = best <= 1.0
    T.put(on, name, whole(step + 1.7 * tone + lit, 2))
    return on


def bell(T, x, y, big):
    x, y = int(round(x)), int(round(y))
    if big:
        for dx, dy, s in ((0, 0, 5.0), (1, 0, 8.8), (2, 0, 6.4), (0, 1, 3.8), (1, 1, 5.4), (2, 1, 6.0), (0, 2, 2.6), (1, 2, 0.8), (2, 2, 3.4)):
            T.dot(x - 1 + dx, y - 1 + dy, 'de_paint_yellow', s)
    else:
        for dx, dy, s in ((0, 0, 7.4), (1, 0, 8.4), (0, 1, 3.4), (1, 1, 5.4)):
            T.dot(x + dx, y + dy, 'de_paint_yellow', s)


FACE = {   # painted features, left column at the head's middle minus 8
    'smile': ['...KKK.....KK....',
              '..K...K...K..K...',
              '.................',
              '........nNN......',
              '.PPP....dnn...PP.',
              'PPPPP.........PPP',
              'PPPPP.M.....M.PPP',
              '.PPP...MMMMM...P.'],
    'laugh': ['...KKK.....KK....',
              '..K...K...K..K...',
              '........nNN......',
              '.PPP....dnn...PP.',
              'PPPPPM.......MPPP',
              'PPPPPMMMMMMMMMPPP',
              '.PPP..MMMMMMM..P.',
              '.......RRRRM.....',
              '........RRR......'],
}
FACE_SMALL = {
    'smile': ['.K.....K.', 'K.K...K.K', '....nN...', 'PP..d..PP', 'PPM...MPP', '...MMM...'],
    'laugh': ['.K.....K.', 'K.K...K.K', '....nN...', 'PPM...MPP', 'PPMMMMMPP', '...RRM...'],
}
FACE_INK = dict(K=('de_paint_violet', 1.0), n=('de_papier', 8.4), N=('de_papier', 9.4), d=('de_papier', 4.4), P=('de_pink', 6.4), M=('de_paint_red', 1.4), R=('de_pink', 5.0))


def paper_head(T, art, dx, dy, laugh, swing):
    """The huge papier-mache jester's head: pasted strips with their seams, cheeks painted in rounds, squeezed laughing eyes, a cap of three stuffed points that has slipped a little to one side."""
    cx, cy, k = PLAN[art]['head']
    cx, cy = cx + dx, cy + dy
    # the cap's back points go behind the head's own band; blue to the left, yellow up, green to the right, each with a gold bell
    s = swing
    if art:
        a = stamp(T, ((cx - 5, cy - 7), (cx - 15, cy - 19), (cx - 16 + s, cy - 5 + 0.3 * s)), 5.0, 1.5, 'de_paint_blue', 4.6)
        b = stamp(T, ((cx + 5, cy - 8), (cx + 15, cy - 19), (cx + 17 + s, cy - 7 - 0.3 * s)), 5.0, 1.5, 'de_paint_green', 4.8)
        c = stamp(T, ((cx, cy - 8), (cx - 2, cy - 21), (cx + 7 + 1.2 * s, cy - 20 + 0.6 * s)), 5.4, 1.4, 'de_paint_yellow', 5.2)
        bell(T, cx - 16 + s, cy - 2 + 0.3 * s, True)
        bell(T, cx + 17 + s, cy - 4 - 0.3 * s, True)
        bell(T, cx + 9 + 1.2 * s, cy - 18 + 0.6 * s, True)
    else:
        a = stamp(T, ((cx - 4, cy - 5), (cx - 11, cy - 12), (cx - 11 + s, cy - 3)), 3.2, 1.0, 'de_paint_blue', 4.6)
        b = stamp(T, ((cx + 4, cy - 5), (cx + 11, cy - 12), (cx + 12 + s, cy - 4)), 3.2, 1.0, 'de_paint_green', 4.8)
        c = stamp(T, ((cx, cy - 5), (cx - 1, cy - 12), (cx + 4 + s, cy - 10)), 3.2, 1.0, 'de_paint_yellow', 5.2)
        bell(T, cx - 12 + s, cy - 1, False)
        bell(T, cx + 12 + s, cy - 2, False)
        bell(T, cx + 5 + s, cy - 9, False)
    # the head
    rx, ry = (11.2, 10.4) if art else (7.9, 6.9)
    u, v = (XX - cx) / rx, (YY - cy) / ry
    wide = 1 + 0.07 * np.clip(v, -1, 1)
    on = (np.abs(u) / wide) ** 2.2 + np.abs(v) ** (2.3 if art else 2.0) < 1
    tone = 6.7 + 1.5 * (0.75 * u - 0.55 * v) - 1.6 * np.clip(np.hypot(u + 0.25, v - 0.1) - 0.72, 0, 1) * 2.2
    # strips of paper, each pasted a little differently, a seam where some of them end
    q = 6.0 if art else 4.0
    row = np.floor((YY - cy + 0.35 * (XX - cx) + 60) / (q * 0.8))
    col = np.floor((XX - cx - 0.3 * (YY - cy) + 60 + 2.7 * row) / q)
    patch = _hash(col, row, 5)
    tone = tone + 1.3 * (patch - 0.5)
    seam = (patch != shifted(patch, 1, 0)) & (_hash(col, row, 9) > 0.45)
    tone = tone - 1.2 * seam
    T.put(on, 'de_papier', whole(tone, 2))
    # the cap's band, slipped down to the right
    line = cy + (-6.2 if art else -3.6) + 0.16 * (XX - cx) - 0.02 * k * (XX - cx) ** 2 * -0.6
    w = 2.0 if art else 1.0
    band = on & (YY <= line) & (YY > line - w)
    crown = on & (YY <= line - w)
    piece = np.where(XX < cx - 0.32 * rx, 0, np.where(XX < cx + 0.36 * rx, 1, 2))
    for i, (n, st) in enumerate((('de_paint_blue', 4.6), ('de_paint_yellow', 5.4), ('de_paint_green', 4.8))):
        T.put(crown & (piece == i), n, whole(st + 1.2 * (0.6 * u - 0.5 * v) - 0.4, 2))
    T.put(band, 'de_paint_red', whole(4.4 + 1.2 * u, 2))
    f = (FACE if art else FACE_SMALL)['laugh' if laugh else 'smile']
    ox = int(round(cx)) - (7 if art else 4)
    T.sprite(f, ox, int(round(cy)) + (len(f) - 3 if art else len(f) - 3), FACE_INK)
    return on | a | b | c


FLOWERS = (('de_pink', 7.0), ('de_paint_yellow', 6.6), ('de_paint_blue', 6.6), ('de_pink', 8.4))


def flatbed(T, art):
    """The low flatbed, dressed to the ground: slanting stripes of two reds, a fringe, two wheels under it."""
    d = PLAN[art]['deck']
    x0, x1, h = (3, 55, 7) if art else (6, 50, 5)
    for wx in ((13, 40) if art else (13, 39)):
        T.put((np.hypot(XX - wx, YY - d - h) < (3.3 if art else 2.4)), 'de_iron', 2.0)
        T.put((np.hypot(XX - wx, YY - d - h) < 1.2), 'de_steel', 5.0)
    on = box(x0, d, x1, d + h)
    stripe = np.floor((XX + 0.5 * (YY - d)) / (5 if art else 4)) % 2
    T.put(on, 'de_paint_red', whole(np.where(stripe > 0, 5.0, 3.2) - 0.09 * (YY - d) + 0.014 * (XX - 28), 2))
    T.put(on & (YY == d + h) & (XX % 3 != 1), 'de_paint_yellow', 5.0)
    T.put(on & (YY == d + h) & (XX % 3 == 1), 'de_paint_red', 2.2)
    T.put(on & (YY == d + h - 1), 'de_paint_yellow', 6.0)


def garland(T, art):
    """Green twigs and paper flowers along the deck's edge, in front of the riders' feet and the head's chin."""
    d = PLAN[art]['deck']
    x0, x1 = (3, 55) if art else (6, 50)
    T.put(box(x0 - 1, d - 1, x1 + 1, d), 'de_paint_green', whole(4.0 + 1.6 * (vn(XX, YY, 1.2, 41) - 0.5), 2))
    step = 5 if art else 4
    for i, x in enumerate(range(x0, x1, step)):
        n, s = FLOWERS[i * 3 % 4 if i % 3 else (i + 1) % 4]
        y = d - 1 + (i % 2) * (1 if art else 0)
        T.dot(x, y, n, s)
        T.dot(x + 1, y, n, s)
        if art:
            T.dot(x, y + 1, n, s - 1.6)
            T.dot(x + 1, y + 1, n, s - 1.0)


# the arms are one length: hanging, their hands are behind the garland; the throwing arm is drawn back bent and flung up
RIDER = {    # facing right, two columns of room on either side for the arms; seen to the knee behind the garland
    'rest': ['....pp......', '...GGGGg....', '...wwwww....', '...hhSSS....', '...hSSkS....', '...hSSSS....', '....CWWw....', '..aCCCCcA...', '..aCCCCc.A..', '..aCCCCc.A..', '..aCCCCcA...', '...qqqqq....'],
    'wind': ['....pp......', '...GGGGg....', '...wwwww....', '...hhSSS....', '...hSSkS....', '...hSSSS..SS', '....CWWw..A.', '..aCCCCcA.A.', '..aCCCCc.AA.', '..aCCCCc....', '..aCCCCc....', '...qqqqq....'],
    'throw': ['....pp......', '...GGGGg....', '...wwwww....', '...hhSSS..SS', '...hSSkS..A.', '...hSSSS..A.', '....CWWw.A..', '..aCCCCcA...', '..aCCCCc....', '..aCCCCc....', '..aCCCCc....', '...qqqqq....'],
}
RIDER_SMALL = {
    'rest': ['....pp....', '...GGGg...', '...hSSS...', '...hSkS...', '...hSSS...', '...WWw....', '..aCCcA...', '..aCCc.A..', '..aCCcA...', '...qqq....'],
    'wind': ['....pp....', '...GGGg...', '...hSSS...', '...hSkS...', '...hSSS...', '...WWw..SS', '..aCCcA.A.', '..aCCc.A..', '..aCCc....', '...qqq....'],
    'throw': ['....pp....', '...GGGg...', '...hSSS...', '...hSkS.SS', '...hSSS.A.', '...WWw.A..', '..aCCcA...', '..aCCc....', '..aCCc....', '...qqq....'],
}


def rider_ink(skin, hat, coat, scarf, hair):
    return dict(p=(hat, 8.0), g=(hat, 4.0), G=(hat, 5.4), h=('de_hair', hair), S=('de_skin', skin), k=('de_hair', 0.2), w=(hat, 7.4), W=(scarf, 6.4), C=(coat, 5.6), c=(coat, 4.0),
                a=(coat, 3.6), A=(coat, 6.4), q=('de_denim', 2.8))


# column, facing left, colours, and the pose at which each lets go
RIDERS = {
    True: [(1, False, rider_ink(3.8, 'de_pink', 'de_cloth_teal', 'de_paint_yellow', 0.6), 3), (38, True, rider_ink(8.2, 'de_paint_green', 'de_paint_violet', 'de_paint_yellow', 5.0), 5),
           (47, False, rider_ink(5.4, 'de_paint_red', 'de_paint_yellow', 'de_paint_blue', 1.6), 7)],
    False: [(8, False, rider_ink(3.8, 'de_pink', 'de_cloth_teal', 'de_paint_yellow', 0.6), 3), (36, True, rider_ink(8.2, 'de_paint_green', 'de_paint_violet', 'de_paint_yellow', 5.0), 5),
            (43, False, rider_ink(5.4, 'de_paint_red', 'de_paint_yellow', 'de_paint_blue', 1.6), 7)],
}


def rider_pose(s, go):
    for g in (go, go + 9):
        if g - 2 <= s < g:
            return 'wind'
        if g <= s < g + 3:
            return 'throw'
    return 'rest'


# ---- the crowd

def umbrella(T, cx, rim, rx, ry, deep, inks, top, hook=1, fill=0.0, seed=0):
    """An umbrella held upside down: its wide opening tilted toward us with the panels and ribs running down to the hub, the bowl under it to the ferrule, the shaft standing up out of it to a hooked handle.
    fill: how full of sweets, 0 to 1."""
    name, st = inks
    u = (XX - cx) / rx
    low = rim + deep * np.clip(1 - np.abs(u) ** 1.7, 0, 1) ** 0.75
    k = np.floor((np.arcsin(np.clip(u, -1, 1)) / np.pi + 0.5) * 4.999)
    T.put((np.abs(u) <= 1) & (YY >= rim) & (YY <= low), name, whole(st - 1.0 - 1.3 * (k % 2) + 0.8 * u, 2))
    T.dot(cx, rim + deep + 1, 'de_iron', 3.0)
    hub = rim + 0.45 * ry
    hole = u ** 2 + ((YY - rim) / ry) ** 2 <= 1.0
    T.put(hole, name, whole(st + 1.6 - 0.9 * (YY < rim - 0.4 * ry), 2))
    for m in (-158, -122, -58, -22, 35, 145):                   # the ribs, from the hub up the panels
        for r in np.linspace(0.2, 1.0, 14):
            x, y = int(round(cx + rx * r * np.cos(np.radians(m)))), int(round(hub + ry * r * np.sin(np.radians(m)) * (1.4 if m < 0 else 0.8)))
            if 0 <= y < N and hole[y, x]:
                T.dot(x, y, name, st - 1.2)
    T.put(hole & ~shifted(hole, 0, -1), name, st + 3.2)         # the near edge
    for m in (-158, -122, -90, -58, -22):                       # the ribs' tips stand out past the cloth
        T.dot(cx + (rx + 0.4) * np.cos(np.radians(m)), rim + (ry + 0.7) * np.sin(np.radians(m)), 'de_steel', 8.4)
    if fill > 0:
        for i in range(int(round(fill * 13))):
            x, y = HEAP[i]
            n, st = SWEETS[(i * 2 + seed) % len(SWEETS)]
            x, y = int(np.floor(cx + x * rx / 9.0 + 0.5)), int(np.floor(hub + 1.5 - y * ry / 3.6))
            T.dot(x, y, n, st)
            T.dot(x + 1, y, n, st - 1.6)
    for y in range(int(top), int(round(hub)) + 1 - int(round(2 * fill))):
        T.dot(cx, y, 'de_iron', 2.4)
    for dx, dy in ((0, -1), (0, -2), (hook, -3), (2 * hook, -2)):
        T.dot(cx + dx, top + dy, 'de_limewood', 7.6)


HEAP = ((-1, 0), (1, 0), (-3, 0), (3, 0), (0, 1), (-2, 1), (2, 1), (-4, 1), (1, 2), (-1, 2), (4, 1), (0, 3), (-3, 2))
SWEETS = (('de_pink', 5.8), ('de_paint_yellow', 6.6), ('de_cloth_teal', 7.4), ('de_torch', 5.8), ('de_paint_green', 7.0), ('de_paint_yellow', 8.4))

# the child in the bee costume, turned to us in three-quarter view, looking up to the left
BEE = {
    'look': ['.y....y.....',
             '..k..k......',
             '..hhhhhh....',
             '.hhhhhhhh...',
             '.hNNNNShh...',
             '.NeNNeSShh..',
             '.NNnNSSEhh..',
             '.NNmmSSSh...',
             '..NNNSs.....',
             '..YYYYYy.wW.',
             '.YYYYYYYywWW',
             '.bbbbbbbbwWw',
             '.bbbbbbbbWw.',
             '.YYYYYYYy...',
             '.YYYYYYYy...',
             '.bbbbbbbb...',
             '.bbbbbbbb...'],
}
BEE['cheer'] = BEE['look'][:7] + ['.NMMMMSSh...', '..NRRSs.....'] + BEE['look'][9:]
BEE_SMALL = {
    'look': ['.y..y...', '.hhhhh..', 'hhhhhhh.', 'NNNNShh.', 'NeNeNSh.', 'NNNNSEh.', '.NmmSh..', '.YYYYyw.', '.bbbbbWw', '.YYYYyw.', '.bbbbb..', '.YYYYy..'],
}
BEE_SMALL['cheer'] = BEE_SMALL['look'][:5] + ['NNNNSEh.', '.MRMSh..'] + BEE_SMALL['look'][7:]
BEE_INK = dict(y=('de_paint_yellow', 7.0), k=('de_paint_yellow', 3.6), h=('de_hair', 0.8), N=('de_skin', 4.0), n=('de_skin', 5.0), S=('de_skin', 3.0), s=('de_skin', 2.0), E=('de_skin', 3.4), e=('de_hair', 0.0), M=('de_paint_red', 1.0), R=('de_pink', 5.6), m=('de_skin', 1.2),
               Y=('de_paint_yellow', 5.8), b=('de_hair', 1.4), w=('de_plaster', 5.6), W=('de_plaster', 7.4))
# the grown-up strawberry, seen from behind and a little from the right
BERRY = ['.....g.......',
         '...gGGg......',
         '..gGGGGG.....',
         '.gGgGGgGG....',
         '.hghhghgS....',
         '.hhhhhhSN....',
         '.hhhhESSN....',
         '..hhhhSSS....',
         '..hhhsSS.....',
         '.gGgGgGgGg...',
         'RgRGRgRGRRr..',
         'RRRRRRRRRRRr.',
         'RRoRRRRoRRRr.',
         'RRRRRRRRRRRRr',
         'RRRRoRRRRoRRr',
         'RRRRRRRRRRRRr',
         'RoRRRRoRRRRRr',
         'RRRRRRRRRRRr.',
         'RRRoRRRRoRRr.',
         'RRRRRRRRRRRr.']
BERRY_SMALL = ['..g......', '.gGGg....', 'gGgGgG...', 'hhhhhS...', 'hhhESN...', '.hhhSS...', 'gGgGgGg..', 'RRRRRRRr.', 'RoRRRoRr.', 'RRRRRRRRr', 'RRRoRRRRr', 'RoRRRRoRr', 'RRRRRRRr.']
BERRY_INK = dict(g=('de_paint_green', 3.6), G=('de_paint_green', 5.6), h=('de_hair', 3.4), S=('de_skin', 6.0), N=('de_skin', 7.0), s=('de_skin', 4.8), E=('de_skin', 6.6), R=('de_paint_red', 5.0), r=('de_paint_red', 6.2), o=('de_paint_yellow', 7.6))
# somebody in a frog's hood, looking up to the left
FROG = ['.GG...GG..',
        'GwkG.GwkG.',
        'GGGGGGGGGg',
        'GNNNNNSGGg',
        'NeNNeNSGGg',
        'NNnNNNSGGg',
        'NNNNMSSGg.',
        '.NMMSSGGg.',
        '.GGGGGGGgg',
        'GGGGGGGGGg',
        'GGLLLGGGGg',
        'GLLLLLGGGg',
        'GLLLLLGGGg',
        'GLLLLLGGGg',
        'GLLLLLGGGg',
        'GLLLLLGGGg',
        'GLLLLLGGGg',
        'GLLLLLGGGg']
FROG_SMALL = ['GG..GG..', 'wkG.wkG.', 'GGGGGGGg', 'GNNNNGGg', 'NeNeNSGg', 'NNNNNSGg', '.NMMSGg.', 'GGGGGGGg', 'GLLLGGGg', 'GLLLGGGg', 'GLLLGGGg', 'GLLLGGGg', 'GLLLGGGg']
FROG_INK = dict(G=('de_paint_green', 5.2), g=('de_paint_green', 3.8), w=('de_plaster', 8.0), k=('de_hair', 0.6), N=('de_skin', 8.6), S=('de_skin', 7.6), n=('de_skin', 9.6), e=('de_hair', 0.4), M=('de_skin', 4.4), L=('de_paint_green', 7.6))

BONE = {True: 5.45, False: 5.05}    # half an arm in the crowd, shoulder to elbow and elbow to hand, the same in every pose


def limb(T, a, b, side, bone, name, step, skin, edge=1.2):
    """An arm two pixels thick from the shoulder a over its elbow to the hand b, its sleeve in the costume's colour; the elbow is on the clockwise side of the way from a to b for side 1; `edge` is how
    much darker its lower side is. The build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * bone + 0.05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    pts = [a, ((a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out), b]
    path = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(np.floor(x0 + (x1 - x0) * i / n + 0.5), np.floor(y0 + (y1 - y0) * i / n + 0.5), abs(y1 - y0) > abs(x1 - x0)) for i in range(n + 1)]
    for x, y, steep in path:                                    # the second pixel lies beside a steep part and under a level one
        T.dot(x + steep, y + (not steep), name, step - edge)
    for x, y, _ in path:
        T.dot(x, y, name, step)
    for i in range(2):
        for j in range(2):
            T.dot(b[0] - 1 + i + (dx > 0), b[1] - 1 + j, 'de_skin', skin - 0.8 * j)


# ---- the story

OFFSET = 18                         # the pose of the story that frame 0 shows
CROWD = {
    True: dict(berry=(-1, 63, (9, 54)), berry_umb=(18, 55, 7.6, 3.9, 6.6, 50), bee=(44, 64, (44, 57)), bee_umb=(34, 56, 8.6, 4.2, 6.6, 50), frog=(56, 62)),
    False: dict(berry=(-1, 63, (6, 58)), berry_umb=(14, 57, 5.6, 2.9, 5.0, 53), bee=(42, 64, (42, 60)), bee_umb=(33, 58, 6.6, 3.1, 5.0, 54), frog=(56, 63)),
}


def nod(s):
    """The paper head's move at story pose s: (right, down, laughing, how far the bells swing)."""
    if 4 <= s < 22:
        i = (s - 4) % 6
        return 0, int(i in (2, 3, 4)), True, (0, 0, 0, 1, 1, 0)[i]
    return 0, 0, False, (0, 0, -1, -1)[(s // 2) % 4]


def filled(s):
    """How full the bee child's umbrella is: sweets land in it from both volleys, then a hand takes them out again."""
    return float(np.interp(s, [10, 13, 18, 22, 26, 31], [0.0, 0.4, 0.5, 1.0, 1.0, 0.0]))


def flights(art):
    """Every sweet: the pose it is thrown, where from, where to, how high it goes, poses in the air, its colour; the last few are small bouquets."""
    out = []
    ux, ur = CROWD[art]['bee_umb'][:2]
    bx, br = CROWD[art]['berry_umb'][:2]
    deck = PLAN[art]['deck']
    for r, (x, _, _, go) in enumerate(RIDERS[art]):
        hand = (x + ((7 if art else 5), 0, (7 if art else 5))[r], deck - (10 if art else 7))
        for volley in (0, 9):
            if r == 0:
                aims = [(bx - 1, br, 9), (bx + 3, br, 13), (13, 63, 6), (10, 63, 12)]
            elif r == 1:
                aims = [(ux + 1, ur, 15), (ux - 2, ur, 10), (ux + 3, ur, 20), (ux + 8, 63, 18), (ux + 12, 63, 24)]
            else:
                aims = [(ux + 4, ur, 22), (60, 63, 13), (54, 63, 20), (47, 63, 17), (50, 63, 25)]
            if volley:                                          # the second handful is the bigger one
                aims += [[(bx, br, 17)], [(ux - 1, ur, 26)], [(ux + 6, ur, 28), (57, 63, 27)]][r]
            for i, (tx, ty, up) in enumerate(aims):
                out.append((go + volley + i * 0.7, hand, (tx, ty), up * (1.0 if art else 0.45), 8 + i * 0.6, (r * 3 + i + volley) % len(SWEETS), False))
        out.append((go + 4.3, hand, ((13, 44, 57)[r], 63), 14 if art else 7, 9, r, True))
    return out


def shower(T, art, s, behind):
    for go, (x0, y0), (x1, y1), up, n, c, posy in flights(art):
        t = ((s - go) % BEATS) / n
        if not 0 <= t < 1:
            continue
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - 4 * up * t * (1 - t)
        x, y = int(np.floor(x + 0.5)), int(np.floor(y + 0.5))
        name, st = SWEETS[c]
        xi, yi = min(N - 2, x), min(N - 1, max(0, y))
        if behind[yi, xi] or behind[yi, xi + 1]:
            continue                                            # it passes behind the paper head and the riders
        if posy:
            for dx, dy, q, w in ((0, 0, 'de_pink', 6.0), (1, 0, 'de_paint_yellow', 7.4), (0, 1, 'de_paint_yellow', 6.0), (1, 1, 'de_pink', 7.4), (2, 2, 'de_paint_green', 5.6), (3, 3, 'de_paint_green', 4.4))[:6 if art else 5]:
                T.dot(x + dx - 1, y + dy, q, w)
        else:
            T.dot(x, y, name, st)
            T.dot(x + 1, y, name, st + 1.2)
            if t > 0.5 and art:                                 # nearer us, a size larger
                T.dot(x, y + 1, name, st - 1.4)
                T.dot(x + 1, y + 1, name, st)


def crowd(T, art, s):
    P = CROWD[art]
    cheer = 18 <= s < 25
    x, foot, a = P['berry']
    ux, rim, rx, ry, deep, top = P['berry_umb']
    umbrella(T, ux, rim, rx, ry, deep, ('de_paint_blue', 5.0), top, 1, 0.4, 3)
    T.sprite(BERRY if art else BERRY_SMALL, x, foot, BERRY_INK)
    limb(T, a, (ux, top + 1), 1, BONE[art], 'de_paint_red', 6.0, 6.4)
    x, foot, a = P['bee']
    ux, rim, rx, ry, deep, top = P['bee_umb']
    umbrella(T, ux, rim, rx, ry, deep, ('de_pink', 4.6), top, -1, filled(s), 5)
    T.sprite(FROG if art else FROG_SMALL, *P['frog'], FROG_INK)
    T.sprite((BEE if art else BEE_SMALL)['cheer' if cheer else 'look'], x, foot, BEE_INK)
    free = (x + 7, 57) if art else (x + 5, 60)                  # the shoulder of the arm that does not hold the umbrella
    if 17 <= s < 25:                                            # it goes up, clear of the face
        to, side = (free[0] + (3 if 20 <= s < 23 else 2), 47 if art else 51), 1
    elif 26 <= s < 31:                                          # and then across into the umbrella, for the bag
        free = free[0] - 1, free[1] + 1
        to, side = ((40 if art else 37) + (s % 2), rim + 2), -1
    else:                                                       # it hangs, the hand below the picture
        to, side = (free[0] + 1, free[1] + 9), -1
    limb(T, a, (ux + 1, top + 1), -1, BONE[art], 'de_paint_yellow', 6.0, 3.6)
    limb(T, free, to, side, BONE[art], 'de_paint_yellow', 6.6, 3.6, 3.2 if 26 <= s < 31 else 1.2)


def scene(art, p=0):
    s = (p + OFFSET) % BEATS
    T = town(art)
    for x, y, (a, b), hair, skin, cloth, flip in WINDOWS[art]:
        looker(T, x, y, int(a <= s < b and (s - a) % 4 < 2), hair, skin, cloth, flip)
    flatbed(T, art)
    deck = PLAN[art]['deck']
    dx, dy, laugh, swing = nod(s)
    head = paper_head(T, art, dx, dy, laugh, swing)
    for x, flip, ink, go in RIDERS[art]:
        head |= T.sprite((RIDER if art else RIDER_SMALL)[rider_pose(s, go)], x - 2, deck + 1 - int((s < 2 or s > 21) and (s + go) % 8 in (3, 4)), ink, flip)
    garland(T, art)
    shower(T, art, s, head)
    crowd(T, art, s)
    out = np.zeros((N, N, 3))
    T.lay(out)
    return out


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'parade')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('de_day', i / 10))) for t in TEXT for i in range(20, 101)) >= 4.55
    skies = {'midday': [(y, pk.shade('de_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
