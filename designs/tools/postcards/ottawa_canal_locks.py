"""ottawa-canal-locks: small boats step down the staircase of old stone locks beside Parliament Hill in Ottawa, gates opening, gold trees, a cyclist; Ontario, on a 64x64 LED panel.

The picture. An October afternoon on the Rideau Canal in Ottawa, seen from above the foot of the flight of eight locks that lifts it from the Ottawa River, looking up the flight. The locks climb
away from us as a staircase: each chamber a level pool of water, a shade different from the next, between walls of pale coursed limestone with a darker coping edge, the wall tops stepping up
with each lock. Each pool is closed at its upper end by a pair of wooden gates over a riser of dark wet limestone blocks, the step down to the pool below. At the head of the flight the canal runs
on under a bridge. Beside the flight the lawns and a path slope evenly up, and beyond them the banks rise in gold, orange and scarlet trees with a few dark spruces. Far off over the trees on the
right is only the roofline of Parliament Hill: steep copper roofs gone green, a plain stone tower with a copper pyramid, the cone of the round library. Small white launches wait in the chambers,
turned a little so their bows point down and to the left, varnished wooden sides under a pale deck, two people in orange life jackets seated behind each windscreen. On the path on the right a cyclist has stopped astride the bike, one foot down,
to watch.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Every boat steps down one lock. Frame 0: all the chambers full, a boat in each. The lowest chamber lets its water out to
the river below us, a wet dark band growing on its walls and the riser under its upper gates standing taller, and its boat goes out under our feet. Then the chamber above drains into the empty
one, its gates swing open, its boat comes down into the lowest chamber, and the gates shut behind it; then the third chamber does the same into the second, and the boats in the far chambers slip
down one place each, too small for their gates to show. Last, a new boat comes in under the bridge at the head. The boats are alike, so the flight ends the loop as it began, each boat one lock
lower. The cyclist waves once to the boat coming down. The boats, gates and water move; nothing else does.

The face. The sky holds the clock and the date; the trees keep to row 23 and below between the side columns, the flight's first changes are at row 35, and the roofline stands at the right edge,
x 52 and on.

Scale (a person is 1.7 m). The eye is 36 m over the river, the horizon on row 13 (the face: row 27). Width keeps 260 / D px a metre at D m away (the face 170 / D); heights of the ground (the
lifts, the walls, the banks) are drawn at a third of that, so the 3 m lifts read as shallow steps. Boats, people and trees keep the width scale both ways and stand on that ground. Each chamber is
41 m long and 9 m wide. The nearest boat waits 63 m off, 4.1 px a metre: its beam of 2.4 m is 10 px; one chamber up, at 107 m, it is 6 px. The seated people are 3 rows over the gunwale (0.8 m).
At the nearest step the riser is 3 rows and the gates over it 2. The cyclist is 68 m off on the right path, 3.8 px a metre: the bike is drawn 11 px long with open wheels 4 px across, and the
rider 10 rows from tyres to hair, about one and a half times their size so the wheels read as rings. Parliament is drawn where it would show, not to scale.

Ramps (on_*) and helpers are the opener's (algonquin-canoe-maples), with four ramps added: on_ottawa_stone, on_ottawa_canal, on_ottawa_copper, on_ottawa_lawn. Helpers in the picture: `terrain`
(a ray march over the stepped ground), `lay_flight` (the pools and walls), `gate` (a pair of mitre gates, one leaf drawn and mirrored), `lay_trees`, `beyond` (the canal above the head and the
bridge), `parliament`, `boat`, `cyclist`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ottawa-canal-locks'
FRAMES, SPEED = 48, 200
META = {"title": "The Locks", "category": "creative",
        "description": "Small boats step down the staircase of old stone locks on the Rideau Canal below Parliament Hill in Ottawa, the gates swinging open between gold October trees as a cyclist "
                       "stops to watch. #ontario #ottawa #pixelart"}
# the series' text pairs: dark for pale skies, light for dusk, rain and night
TEXT = ('#0A1E4C', '#4E1248')
TEXT_LIGHT = ('#FFF8EC', '#FFD266')

pk.register_ramps({
    # ---- skies
    # clear autumn blue: deep blue (0-2), blue (3-5), pale blue (6-8), haze (9-10)
    'on_day': pk.make_ramp(['#163A98', '#2858BA', '#4A84D4', '#88B4E6', '#C6DEF2', '#F4F2EA']),
    # soft overcast and cloud-broken day: slate (0-3), grey lilac (4-6), pearl (7-10)
    'on_overcast': pk.make_ramp(['#2C3252', '#4E5676', '#7A829E', '#A8AEC4', '#D2D4E0', '#F6F4F0']),
    # sunset and dusk to blue hour: indigo (0-2), violet (3-4), rose (5-6), coral (7-8), gold (9-10)
    'on_dusk': pk.make_ramp(['#121848', '#302E70', '#644488', '#BC5E80', '#F49870', '#FFDCA2']),
    # rain at dusk: ink (0-2), slate (3-5), wet grey (6-8), pale (9-10)
    'on_rain': pk.make_ramp(['#0C1224', '#1C263E', '#323E5A', '#545E7A', '#8A90A6', '#C8C8D0']),
    # starry night: ink (0-2), night blue (3-5), stars and the moon (8-10)
    'on_night': pk.make_ramp(['#04061A', '#0A1236', '#162652', '#30467C', '#7A8CBC', '#EEF0FF']),
    # far hills in haze: blue (0-3), mauve (4-6), pale haze (7-10)
    'on_haze': pk.make_ramp(['#2A3468', '#4A5486', '#76739C', '#A496AE', '#CCBCC6', '#EEE4E6']),
    # ---- trees
    # scarlet maple: crimson shade (0-2), red (3-4), scarlet (5-6), vermilion lit (7-8), coral (9-10)
    'on_scarlet': pk.make_ramp(['#2C0C28', '#64142E', '#A8202C', '#E0382A', '#FF7A4C', '#FFD0AE']),
    # orange maple: brown shade (0-2), rust (3-4), orange (5-6), amber lit (7-8), cream (9-10)
    'on_ember': pk.make_ramp(['#34122A', '#782A28', '#C04E20', '#F2841E', '#FFB64E', '#FFE8B2']),
    # gold maple, birch and aspen gold: olive shade (0-2), ochre (3-4), gold (5-6), lemon lit (7-10)
    'on_gold': pk.make_ramp(['#382A28', '#785424', '#BC8A1C', '#ECBC2A', '#FFE07A', '#FFF6D2']),
    # dark spruce: blue black (0-2), dark green (3-5), lit needles (6-8), frost (9-10)
    'on_spruce': pk.make_ramp(['#08121E', '#0E2430', '#1A3C40', '#2C5A4E', '#5A8670', '#A8C8A8']),
    # cedar and white pine, greener: (0-2) shade, (3-5) green, (6-10) lit
    'on_pine': pk.make_ramp(['#0E1A16', '#1C3224', '#2E5030', '#4C743A', '#84A458', '#D0E0A0']),
    # birch bark, white paint: blue grey (0-3), grey (4-6), white (7-10)
    'on_birch': pk.make_ramp(['#2A2C3E', '#585C72', '#9294A8', '#C8C8D2', '#ECEAE6', '#FFFFFA']),
    # blueberry scrub, sumac: deep wine (0-2), crimson (3-5), rose lit (6-10)
    'on_scrub': pk.make_ramp(['#200C22', '#4A1430', '#7E1E36', '#B23440', '#E46C5C', '#FFC0A4']),
    # ---- water
    # deep lake blue: ink (0-2), deep blue (3-5), blue (6-7), pale shine (8-10)
    'on_lake': pk.make_ramp(['#060C26', '#0C1C44', '#183264', '#2C528C', '#6A90C0', '#C8DCF0']),
    # turquoise shallows: deep teal (0-2), teal (3-5), turquoise (6-8), foam (9-10)
    'on_shallows': pk.make_ramp(['#0C283C', '#125866', '#1C8C90', '#4CBEB2', '#A0E6D6', '#EEFFF6']),
    # ---- rock
    # pink granite, with grey blue in its cracks and shade: blue grey (0-2), mauve (3-4), pink (5-7), pale (8-10)
    'on_granite': pk.make_ramp(['#1E2236', '#464A64', '#80707E', '#B88A88', '#E0B4A4', '#FAE2D4']),
    # grey granite and slate: (0-2) shade, (3-6) grey, (7-10) lit
    'on_greystone': pk.make_ramp(['#1A1E2E', '#3C4256', '#666E86', '#96A0B2', '#C8CED8', '#F2F4F6']),
    # white quartzite (Killarney): blue shade (0-3), pale grey (4-6), white (7-10)
    'on_quartzite': pk.make_ramp(['#383C5A', '#747A98', '#AEB4CA', '#DCE0EA', '#F4F4F6', '#FFFFFF']),
    # white limestone (Niagara escarpment, Bruce): warm grey shade (0-3), buff (4-6), cream (7-10)
    'on_limestone': pk.make_ramp(['#383230', '#6C6258', '#9E9482', '#CCC2AC', '#ECE4CE', '#FFFAEE']),
    # ---- town
    # wet street at dusk: ink (0-2), slate (3-5), sheen (6-10)
    'on_wet': pk.make_ramp(['#0A0C16', '#1A1E2E', '#2E3446', '#4C5266', '#7E8296', '#C4C6D0']),
    # red brick: shade (0-2), brick (3-5), lit (6-10)
    'on_brick': pk.make_ramp(['#24101A', '#5A1E22', '#8E3428', '#BE5A3A', '#E08E64', '#F8CCA8']),
    # warm lamplight, lit windows: dim (0-3), amber (4-6), bright (7-10)
    'on_lamp': pk.make_ramp(['#3A1E24', '#8A4422', '#D88A2A', '#FFC24E', '#FFE69A', '#FFFCE8']),
    # mist, steam, spray (laid as a veil toward one pale step)
    'on_mist': pk.make_ramp(['#5A6890', '#8A96B4', '#B6BED2', '#DCE0EA', '#F2F2F4', '#FFFFFF']),
    # ---- things and people (cloth, skin, wood, steel), copied from Idaho's opener with their names changed
    'on_yellow': pk.make_ramp(['#66304A', '#B46A38', '#EEA632', '#FFD446', '#FFEC92', '#FFFCDC']),
    'on_orange': pk.make_ramp(['#4A1640', '#9E2E3E', '#EA5C30', '#FF923E', '#FFC484', '#FFEED2']),
    'on_red': pk.make_ramp(['#3E0C38', '#7E1036', '#C01C30', '#F04030', '#FF8A66', '#FFDCC4']),
    'on_denim': pk.make_ramp(['#101C56', '#20448A', '#3A70BE', '#6EA4E0', '#AED2F2', '#F0F6F8']),
    'on_teal': pk.make_ramp(['#10305C', '#126C86', '#20A4A2', '#5ED2C0', '#AEEEDA', '#F2FEF0']),
    'on_plum': pk.make_ramp(['#24145A', '#522C86', '#8650B4', '#B88AD4', '#E2C2EC', '#FAF0F8']),
    'on_white': pk.make_ramp(['#4C66B0', '#8AA0D6', '#C6CEE8', '#F2EAE0', '#FFF6E4', '#FFFFFA']),
    'on_skin': pk.make_ramp(['#34162E', '#6A3436', '#A45E3E', '#DC9666', '#FAC49E', '#FFEAD6']),
    'on_fur': pk.make_ramp(['#1A1020', '#3E2230', '#6E3A30', '#A45E3C', '#D89A64', '#FFE6C4']),
    'on_wood': pk.make_ramp(['#1C1424', '#3E2C34', '#6A4A40', '#9A7054', '#C8A07C', '#F0D6B4']),
    'on_steel': pk.make_ramp(['#0A0C20', '#1A2040', '#343E66', '#5C6C94', '#9CAACC', '#E4ECF6']),
    # ---- this design's own
    # the locks' grey limestone: violet shade (0-2), grey (3-5), buff grey (6-8), sunlit cream (9-10)
    'on_ottawa_stone': pk.make_ramp(['#24243A', '#46465A', '#726E74', '#A09A92', '#CEC6B2', '#F6EEDA']),
    # the canal's water: deep green ink (0-2), teal green (3-5), the sky's blue in it (6-8), shine (9-10)
    'on_ottawa_canal': pk.make_ramp(['#0A1C2E', '#14384A', '#22586A', '#3C7E92', '#78AECA', '#CCE4F2']),
    # the copper roofs of Parliament Hill, green with age: dark verdigris (0-3), copper green (4-6), pale (7-10)
    'on_ottawa_copper': pk.make_ramp(['#1A3234', '#285048', '#3E7464', '#62A08A', '#9CC8B2', '#E0F0E6']),
    # October lawn: dark green (0-2), green (3-5), straw lit (6-10)
    'on_ottawa_lawn': pk.make_ramp(['#1A2A20', '#2C4628', '#466630', '#6E8A3A', '#A6B45E', '#E8E6A8']),
})
FINE = ('on_day', 'on_overcast', 'on_dusk', 'on_rain', 'on_night', 'on_haze', 'on_lake', 'on_ottawa_canal')      # ramps laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and mirrors follow each material's own ramp. A step of -1: nothing."""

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
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4, keep=None):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. keep: a mask of pixels never changed."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        hits = [(y, x) for y, x in zip(*np.where((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum))) if keep is None or not keep[y + 1, x]]
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, float(i)) for i, ch in enumerate('jklmnopqrs')}, **more)


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def veil(im, thick, ramp='on_mist', step=8.0, most=0.85, levels=6):
    """Lay mist over a coloured picture as a veil: each pixel mixed toward one pale step of its ramp by its thickness, in a few fixed levels so nothing shimmers."""
    a = np.round(np.clip(thick, 0, 1) * most * (levels - 1)) / (levels - 1)
    col = colours(ramp, np.full((N, N), step))
    return im + (col - im) * a[..., None]


# ---- sky and far hills

def sky(T, stops, ramp='on_day', glow=None):
    """The sky from (row, step) stops, in quarter steps; glow: (column, row, reach, lift) round the low sun's side."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / r) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def far_hills(T, ridges, foot):
    """Far rounded hills in haze, each a skyline of (x, row) points and a step: the farthest palest; each ridge darkens a little toward its foot and carries a faint warm wash of autumn on its crown."""
    for i, (line, step) in enumerate(ridges):
        top = curve(line, XX) + 0.8 * (vn(XX / 2.0, 0 * XX + i, 1.0, 30 + i) - 0.5)
        on = (YY >= np.round(top)) & (YY <= foot)
        dd = YY - top
        wash = vn(XX / 3.0, YY / 1.5, 1.0, 34 + i) > 0.62
        T.put(on, 'on_haze', whole(step - 0.08 * dd + 0.5 * wash, 4))



# ---- the camera: a pinhole camera above the foot of the locks, looking south up the flight to the bridge at its head. Across, a point X m to the right and D m ahead lies fx X / D columns
# from the middle; down, heights are pressed by fy / fx so that each step's water shows over the gates below it (the lifts drawn shallow). Things standing on the ground (boats, people, trees,
# roofs) keep fx px a metre both ways from the point where they stand.
CAM = {True: dict(fx=260.0, fy=87.0, E=36.0, H=13.0),
       False: dict(fx=170.0, fy=52.0, E=36.0, H=27.0)}

HALF = 4.55              # half the chamber's width (9.1 m)
COPE = 1.0               # the coping's width
LIFT = 3.0               # each lock's lift
LEN = 41.0               # each chamber's length
GATES = [40.0 + LEN * k for k in range(9)]          # the foot gates into the river (under the panel), the seven pairs between the chambers, the head gates under the bridge
FULL = [LIFT * (k + 1) for k in range(8)]            # each chamber's water when full, in metres over the river
COPING = [z + 1.8 for z in FULL]
TOP = [z + 1.2 for z in FULL]                        # the top of the gates at the foot of each chamber
SILL = [z - 0.4 for z in FULL]                       # the gates' sill: under it the stone riser of the step
CANAL = FULL[7]                                      # the canal above the head gates
TERRACE = {-1: 1.8, 1: 4.4}                          # flat ground beside the coping: lawn on the east (left), the path and lawn on the west (right)
PATH = (HALF + COPE + 0.2, HALF + COPE + 2.8)        # the path on the west side
SLOPE = {-1: 0.9, 1: 1.2}                            # the wooded banks rising to the hill tops
PLATEAU = {-1: 22.0, 1: 24.0}                        # Major's Hill on the east, Parliament Hill on the west
HEAD = GATES[8] + 14.0                               # the bridge over the head of the locks
INF = 1e9


def rays(art):
    c = CAM[art]
    return (XX - 31.5) / c['fx'], (YY - c['H']) / c['fy']


def at(art, X, Z, D):
    """Where a point falls on the panel: (column, row)."""
    c = CAM[art]
    return 31.5 + c['fx'] * X / D, c['H'] + c['fy'] * (c['E'] - Z) / D


def px(art, D):
    """Pixels a metre for a thing standing D m away."""
    return CAM[art]['fx'] / D


def chamber(D):
    return np.clip(np.searchsorted(np.array(GATES), D, side='right') - 1, 0, 7)


class Scene(Tones):
    """Tones with a distance for each pixel: a surface is laid only where it is nearer than what is there."""

    def __init__(self):
        super().__init__()
        self.D = np.full((N, N), INF)

    def offer(self, D, ok, name, step):
        on = ok & (D < self.D)
        self.put(on, name, step)
        self.D[on] = D[on]

    def dot_at(self, x, y, D, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N and D < self.D[y, x]:
            self.step[y, x], self.name[y, x], self.D[y, x] = min(10, max(0, step)), self.index(name), D

    def sprite_at(self, rows, x0, foot, legend, D):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot_at(x0 + i, foot - len(rows) + 1 + j, D, legend[ch][0], legend[ch][1])

    def copy(self):
        out = Scene()
        out.step, out.name, out.names, out.D = self.step.copy(), self.name.copy(), list(self.names), self.D.copy()
        return out


# ---- the ground: the copings, the terraces beside them stepping up at each pair of gates, and the wooded banks rising to the hill tops

def ground(X, D):
    """The height of the ground beside the flight at (X, D), in metres over the river: the coping and the terrace beside it step up at each pair of gates; the bank beyond rises smoothly from them
    to the hill top."""
    k = chamber(D)
    step_ = np.where(D < GATES[0], FULL[0] - 1.6, np.where(D > GATES[8], CANAL + 1.4, np.array(COPING)[k]))
    smooth = np.interp(D, [GATES[0], GATES[8]], [COPING[0] - 1.5, COPING[7]])
    side = np.where(X < 0, -1, 1)
    ter = np.where(side < 0, TERRACE[-1], TERRACE[1])
    u = np.abs(X) - (HALF + COPE) - ter
    # the ground beside the copings slopes evenly up the flight: only the copings step
    step_ = np.where(np.abs(X) <= HALF + COPE, step_, np.maximum(smooth, step_ - 2.0))
    rise = np.where(side < 0, SLOPE[-1], SLOPE[1]) * np.clip(u, 0, None)
    top = np.where(side < 0, PLATEAU[-1], PLATEAU[1])
    bank = np.minimum(smooth + rise, top)
    blend = np.clip(u / 2.0, 0, 1)
    return np.where(u <= 0, step_, step_ * (1 - blend) + bank * blend)


def terrain(art):
    """March each ray out over the ground beside the flight: the first sample under the ground. Returns the distance, whether it struck, and whether what it struck is a riser (an upright step)."""
    a, b = rays(art)
    E = CAM[art]['E']
    Ds = np.geomspace(20.0, 2000.0, 1400)
    X = a[..., None] * Ds
    Z = E - b[..., None] * Ds
    g = ground(X, Ds)
    out = (np.abs(X) >= HALF) & (Z <= g)
    first = np.argmax(out, axis=-1)
    hit = out.any(axis=-1)
    i0 = np.clip(first - 1, 0, len(Ds) - 1)
    Dh = np.where(hit, Ds[first], INF)
    zprev = np.take_along_axis(g, i0[..., None], -1)[..., 0]
    zhere = np.take_along_axis(g, first[..., None], -1)[..., 0]
    riser = hit & (zhere > zprev + 0.4)
    return Dh, hit, riser


def lay_ground(S, art):
    a, b = rays(art)
    E = CAM[art]['E']
    Dh, hit, riser = terrain(art)
    X = a * Dh
    Z = E - b * Dh
    k = chamber(Dh)
    cop = np.array(COPING)[k]
    ax = np.abs(X)
    left = X < 0
    flat = hit & ~riser & (np.abs(Z - ground(X, Dh)) < 0.6) & (Z < cop + 0.6)
    on_cope = flat & (ax <= HALF + COPE)
    on_path = flat & ~left & (ax > PATH[0]) & (ax <= PATH[1])
    on_ter = flat & ~on_cope & ~on_path
    on_bank = hit & ~riser & ~flat
    # the risers: the retaining walls of the terraces where they step up, in courses, lit from the high sun at the right
    S.offer(Dh, riser, 'on_ottawa_stone', whole(4.4 + 0.6 * (vn(XX, YY, 2.0, 3) - 0.5), 2))
    # the copings: pale dressed limestone, darker along the edge over the water
    S.offer(Dh, on_cope, 'on_ottawa_stone', np.where(ax < HALF + 0.3, 4.6, np.where(left, 7.4, 6.6)))
    S.offer(Dh, on_path, 'on_ottawa_stone', whole(5.4 + 0.4 * (vn(XX / 2.0, YY, 1.0, 5) - 0.5), 2))
    S.offer(Dh, on_ter, 'on_ottawa_lawn', whole(np.where(left, 5.6, 4.8) + 0.8 * (vn(XX / 2.0, YY, 1.0, 7) - 0.5), 2))
    # the banks: the west one (Parliament Hill, right) a grey limestone cliff in level beds where the trees leave it bare; the east one (left) lawn and leaves under the trees
    beds = (np.floor(Z / 1.6) % 2) == 0
    S.offer(Dh, on_bank & ~left, 'on_ottawa_stone', whole(np.where(beds, 4.2, 3.4) + 0.6 * (vn(XX, YY / 2.0, 1.0, 9) - 0.5), 2))
    S.offer(Dh, on_bank & left, 'on_ottawa_lawn', whole(4.4 + 0.8 * (vn(XX / 2.0, YY, 1.0, 11) - 0.5), 2))


# ---- the trees on the banks: maples gold, orange and a few scarlet, with dark pines among them, standing on the ground and drawn at their own size from the point they stand on

TREE_RAMP = ('on_gold', 'on_gold', 'on_ember', 'on_gold', 'on_scarlet', 'on_ember', 'on_gold', 'on_spruce')


def crowns(art):
    """The trees on both banks, far to near: (column, row of the crown's middle, radius in px, ramp, distance, foot row, trunk column). Laid on a staggered grid jittered by hash; none on the
    terraces or the path, fewer near the copings so the walls show."""
    out = []
    for side in (-1, 1):
        j = 0
        for D in np.arange(46.0, GATES[8] + 30.0, 4.5):
            j += 1
            edge = HALF + COPE + TERRACE[side] + 1.2
            off = (j % 2) * 2.6
            X = edge + off
            while X < 0.9 * D:
                h = _hash(X * side, D, 61)
                jx, jd = (h - 0.5) * 3.0, (_hash(X, D * side, 62) - 0.5) * 3.0
                x_, d_ = side * (X + jx), D + jd
                if abs(x_) > edge and h > 0.12:
                    g = float(ground(np.array([x_]), np.array([d_]))[0])
                    r = 2.0 + 1.6 * _hash(x_, d_, 63)
                    kind = TREE_RAMP[int(_hash(d_, x_, 64) * len(TREE_RAMP))]
                    cx, gy = at(art, x_, g, d_)
                    s = px(art, d_)
                    trunk = 1.4 if kind != 'on_spruce' else 0.4
                    out.append((cx, gy - (trunk + r) * s, r * s, kind, d_, gy, cx))
                X += 5.2
    out.sort(key=lambda c: -c[4])
    return out


def lay_trees(S, art):
    for cx, cy, R, kind, D, gy, tx in crowns(art):
        if R < 0.6 or cx < -R - 2 or cx > N + R + 2 or cy > N + R:
            continue
        if kind == 'on_spruce' and R > 2.6:
            continue
        if kind == 'on_spruce':
            # a narrow dark pine: a cone with a lit edge on the right
            tall = 2.6 * R
            top = cy - 0.8 * R
            for y in range(int(np.ceil(top)), int(gy) + 1):
                w = (y - top) / max(1.0, tall) * R * 0.9
                for dx in range(-int(w), int(w) + 1):
                    S.dot_at(cx + dx, y, D, 'on_spruce', 3.4 if dx > 0 else 1.6 if dx < 0 else 2.4)
            continue
        if R >= 2.0:
            for y in range(int(cy + 0.6 * R), int(gy) + 1):
                S.dot_at(tx, y, D + 0.5, 'on_wood', 1.6)
        u, v = (XX - cx) / (R * 1.1), (YY - cy) / R
        turn = np.arctan2(v, u)
        d = np.hypot(u, v) - 0.10 * np.sin(5 * turn + 2.3 * cx) - 0.06 * np.sin(8 * turn + cy)
        here = d < 1
        lit = np.hypot(u - 0.45, v + 0.50)
        tone = np.select([lit < 0.55, lit < 0.95, lit < 1.35], [7.0, 5.6, 4.4], 3.2) + 0.4 * (_hash(cx, cy, 65) - 0.5) - (0.6 if kind == 'on_gold' else 0.0)
        S.offer(np.full((N, N), D), here, kind, whole(tone, 2))


# ---- Parliament Hill: only its roofline, far off over the trees on the right: steep copper roofs green with age, a plain stone tower with a copper pyramid, the round library's cone. No flag,
# no clock face. c C p copper (shade, lit, pale ridge), t a finial, s S stone (lit, shade)
PARLIAMENT = {
    True: ['..........cc..........',
           '.........cCCc.........',
           '.........sSSs.....t...',
           '.........sSSs....cCc..',
           '...pp....sSSs...cCCc..',
           '..cCCc...sSSs..ccCCCc.',
           '.cCCCCcppsSSsppccCCCCc',
           'cCCCCCCCCCCCCCCcSSsssS',
           'ssssSsssssssssssSSsssS',
           'sssssSssssssssssSSssss'],
    False: ['....cc......',
            '...cCCc.....',
            '...sSSs..cc.',
            '.cCsSSsccCCc',
            'cCCCCCCCcSss',
            'ssssSsssssSs'],
}
PARL_INK = dict(c=('on_ottawa_copper', 3.2), C=('on_ottawa_copper', 4.8), p=('on_ottawa_copper', 6.4), t=('on_ottawa_copper', 2.4),
                s=('on_ottawa_stone', 6.6), S=('on_ottawa_stone', 4.8))
PARL_AT = {True: (42, 12), False: (52, 25)}


def parliament(S, art):
    x0, foot = PARL_AT[art]
    S.sprite_at(PARLIAMENT[art], x0, foot, PARL_INK, 1500.0)


# ---- the flight: water, walls and gates

def lay_flight(S, art, levels):
    """Each chamber's water at its level, flat from wall to wall, and the walls' inner faces from the water up to the coping in even courses, darker and wet where a drained chamber shows them.
    The sun stands high in the south-west, ahead and to the right: the east wall's face (left) is lit, the west wall's (right) in shade, and its shadow lies along the west side of the water."""
    a, b = rays(art)
    E = CAM[art]['E']
    fy = CAM[art]['fy']
    for k in range(8):
        d0, d1 = GATES[k], GATES[k + 1]
        L = levels[k]
        with np.errstate(divide='ignore', invalid='ignore'):
            Dw = np.where(b > 0, (E - L) / b, INF)
        X = a * Dw
        vee = MITRE * np.clip(1 - np.abs(X) / HALF, 0, 1)     # the shut leaves point upstream: the pool below runs into the V between them
        ok = (Dw >= d0 + (vee if k > 0 else 0)) & (Dw < d1 + vee) & (np.abs(X) < HALF)
        shade = X > HALF - 2.4 - 0.5 * (FULL[k] - L)
        far = np.clip((Dw - 60.0) / 300.0, 0, 1)
        step = 5.8 + (0.5 if k % 2 else -0.1) + 1.0 * far - 1.4 * shade - 0.6 * (np.abs(X) > HALF - 0.5) - 0.5 * (Dw - d0 < 4.0)
        S.offer(Dw, ok, 'on_ottawa_canal', whole(step, 4))
        for side in (-1, 1):
            with np.errstate(divide='ignore', invalid='ignore'):
                Dv = np.where(side * a > 0, side * HALF / a, INF)
            Z = E - b * Dv
            okw = (Dv >= d0) & (Dv < d1) & (Z >= L - 0.05) & (Z <= COPING[k])
            dz = Dv / fy
            depth = COPING[k] - Z
            course = np.floor(depth / 0.6)
            joint = ((depth % 0.6) < dz) & (dz < 0.3) & (depth > 0.3)
            lit = 5.4 if side < 0 else 3.6
            st = lit + 0.5 * (_hash(course, np.floor(Dv / 2.4), 13 + k) - 0.5) - 1.2 * joint
            wet = Z < FULL[k] - 0.15
            st = np.where(wet, (2.6 if side < 0 else 1.8) + 0.4 * (_hash(course, np.floor(Dv / 3.0), 17) - 0.5), st)
            S.offer(Dv, okw, 'on_ottawa_stone', whole(st, 2))


def leaf_hits(art, hinge, end, z0, z1, thick=0.45):
    """Where the rays strike a gate leaf, an upright slab from hinge to end (X, D) between heights z0 and z1: its face (toward us) and its walkway on top."""
    a, b = rays(art)
    E = CAM[art]['E']
    (x0, d0), (x1, d1) = hinge, end
    dx, dd = x1 - x0, d1 - d0
    with np.errstate(divide='ignore', invalid='ignore'):
        u = (a * d0 - x0) / (dx - a * dd)
    D = d0 + u * dd
    Z = E - b * D
    face = (u >= 0) & (u <= 1) & (D > 1) & (Z >= z0) & (Z <= z1)
    with np.errstate(divide='ignore', invalid='ignore'):
        Dt = np.where(b > 0, (E - z1) / b, INF)
    Xt = a * Dt
    t = np.clip(((Xt - x0) * dx + (Dt - d0) * dd) / (dx * dx + dd * dd), 0, 1)
    dist = np.hypot(Xt - (x0 + t * dx), Dt - (d0 + t * dd))
    top = (dist < thick) & (Dt < INF)
    return np.where(face, D, INF), face, Z, np.where(top, Dt, INF), top, u


MITRE = 1.6              # the shut leaves meet this far upstream of their hinges
LEAF = float(np.hypot(HALF, MITRE))


def gate(S, art, k, opening, levels):
    """The pair of gates at the foot of chamber k (k = 0 the lowest): two leaves hinged at the walls, meeting at a point upstream when shut, swinging back into chamber k against its walls as
    they open. The left leaf is laid out and the right one is its mirror, so the pair is always symmetrical. Their faces toward us are dark planks in shade, their walkways lit."""
    dg = GATES[k]
    shut = np.arctan2(MITRE, HALF)
    open_ = np.arctan2(1.0, 0.03)
    th = shut + (open_ - shut) * ease(opening)
    hinge = (-HALF + 0.05, dg)
    end = (hinge[0] + LEAF * np.cos(th), dg + LEAF * np.sin(th))
    low = levels[k - 1] if k > 0 else 0.0
    for sgn in (1, -1):
        h = (sgn * hinge[0], hinge[1])
        e = (sgn * end[0], end[1])
        D, face, Z, Dt, top, u = leaf_hits(art, h, e, low - 0.3, TOP[k])
        planks = (np.floor((TOP[k] - Z) / 0.55) % 2) == 0
        st = np.where(planks, 3.2, 2.6)
        S.offer(D, face, 'on_wood', st)
        S.offer(Dt, top, 'on_wood', 6.8)
    # the riser under the gates: the lock's breast wall of old limestone from the lower pool up to the gates' sill, in long blocks, dark and wet; it parts where the leaves swing back
    a, b = rays(art)
    E = CAM[art]['E']
    fy = CAM[art]['fy']
    Dr = dg - 0.15
    X = a * Dr
    Z = E - b * Dr
    gap = HALF - LEAF * np.cos(th) - 0.05
    on = (np.abs(X) < HALF) & (np.abs(X) >= gap) & (Z >= low - 0.3) & (Z <= SILL[k])
    depth = SILL[k] - Z
    dz = Dr / fy
    course = np.floor(depth / max(0.9, dz))
    block = np.floor((X + 1.3 * (course % 2)) / 2.6)
    st = 3.4 - 0.6 * (course % 2) - 0.9 * (Z < low + 0.5) + 0.6 * (_hash(course, block, 71 + k) - 0.5) - 0.6 * (X > HALF - 2.4)
    st = np.where(depth < dz, 5.4, st)
    S.offer(np.full((N, N), Dr), on, 'on_ottawa_stone', whole(st, 2))


# ---- what lies beyond the head of the locks: the bridge, the town's trees and the sky

def beyond(S, art):
    """The bridge over the head of the locks: a level stone deck on two piers, the canal going on under it in shadow; trees and low pale walls of the town over it."""
    a, b = rays(art)
    E = CAM[art]['E']
    # the canal water above the head gates
    with np.errstate(divide='ignore', invalid='ignore'):
        Dw = np.where(b > 0, (E - CANAL) / b, INF)
    ok = (Dw >= GATES[8]) & (Dw < HEAD + 30) & (np.abs(a * Dw) < HALF + 1.0)
    S.offer(Dw, ok, 'on_ottawa_canal', whole(np.where(Dw > HEAD, 3.0, 6.4), 4))
    # the bridge's face: an upright plane at D = HEAD from the canal up to its deck
    Z = E - b * HEAD
    X = a * HEAD
    deck = CANAL + 7.0
    face = (Z >= CANAL - 0.5) & (Z <= deck) & (np.abs(X) < 30)
    arch = (np.abs(X) < HALF + 0.6) & (Z < CANAL + 4.5)
    S.offer(np.full((N, N), HEAD), face & ~arch, 'on_ottawa_stone', whole(np.where(Z > deck - 0.9, 7.2, 5.2) + 0.4 * (vn(XX, YY, 1.5, 31) - 0.5), 2))
    S.offer(np.full((N, N), HEAD + 20), face & arch, 'on_ottawa_stone', 1.6)


def far_trees(S, art):
    """A low line of trees and pale stone walls of the town beyond the bridge, under the sky."""
    c = CAM[art]
    y0 = c['H'] + c['fy'] * (c['E'] - (CANAL + 7.0)) / HEAD
    top = y0 - (2.5 + 2.0 * vn(XX / 3.0, 0 * XX, 1.0, 41) if art else 1.0 + 1.2 * vn(XX / 3.0, 0 * XX, 1.0, 41))
    on = (YY >= np.round(top)) & (YY < y0 + 1)
    kind = vn(XX / 2.0, YY / 2.0, 1.0, 43)
    S.offer(np.full((N, N), 900.0), on & (kind < 0.55), 'on_gold', whole(4.0 + 1.6 * (vn(XX, YY, 1.2, 45) > 0.5), 2))
    S.offer(np.full((N, N), 900.0), on & (kind >= 0.55), 'on_ember', whole(3.6 + 1.6 * (vn(XX, YY, 1.2, 47) > 0.5), 2))


# ---- the boats: small cabin-less launches alike, coming down the flight bow first toward us, each with two people in life jackets sitting behind the windscreen. Drawn by hand at the sizes
# their distance gives (2.4 m across: 10 px at 66 m in the art), the nearest size picked as they come down. h H hair (black, brown), s c deep brown skin and its lit cheek, S C fair skin and its
# lit cheek, r R red jacket (shade, lit), o O orange jacket, g G the windscreen (glass, its glint), w W the white hull (lit, shade), v the white foredeck, n the navy stripe, d the dark at the
# waterline
BOATS = {
    13: ['.....hh..HH..',
         '.....sc..SC..',
         '....oOOooOOo.',
         '...gggggggGgv',
         '..vbbbbbbbbvW',
         '.vbbbbbbbbvWW',
         'vbbbbbbbbvWWw',
         '.wwwwwWWWWWW.',
         '..dddddddddd.',
         '....dddddd...'],
    10: ['....hh.HH.',
         '....sc.SC.',
         '...oOooOo.',
         '..ggggggGv',
         '.vbbbbbbvW',
         'vbbbbbbvWW',
         '.wwwWWWWW.',
         '..dddddd..',
         '...dddd...'],
    8: ['...h.H..',
        '...s.S..',
        '..oOoO..',
        '.ggggGv.',
        'vbbbbvWW',
        '.wwWWWW.',
        '..dddd..'],
    6: ['..h.H.',
        '.oOoO.',
        'ggggv.',
        'vbbvWW',
        '.dddd.'],
    4: ['.o..',
        'vvbW',
        'ddd.'],
    3: ['vvb',
        'dd.'],
    2: ['vv',
        'dd'],
}
# o O the crew's life jackets (orange, shade and lit), b the pale grey deck, v its white edge, w W the varnished wooden side (lit, shade), d the dark reflection under the boat
BOAT_INK = dict(h=('on_fur', 0.8), H=('on_fur', 3.0), s=('on_skin', 3.0), c=('on_skin', 4.4), S=('on_skin', 7.0), C=('on_skin', 8.4),
                o=('on_orange', 4.4), O=('on_orange', 6.0), g=('on_steel', 2.6), G=('on_steel', 7.0),
                b=('on_steel', 7.2), v=('on_white', 9.4), w=('on_wood', 5.6), W=('on_wood', 4.0), d=('on_ottawa_canal', 1.6))

def boat(S, art, D, Z, moving=False):
    """A boat coming down the flight bow first, turned a little so its bow points down and to the left and its starboard side shows; its waterline on the water at (0, Z, D), its dark
    reflection under it."""
    s = px(art, D)
    sizes = sorted(BOATS)
    size = min(sizes, key=lambda w: abs(w - 2.4 * s))
    rows = BOATS[size]
    x, y = at(art, 0.0, Z, D)
    x0 = int(round(x - (size - 1) / 2.0))
    foot = int(round(y)) + (1 if size >= 4 else 0)
    S.sprite_at(rows, x0, foot, BOAT_INK, D - 4.0)
    if moving and size >= 6:
        for dx in (-1, size):
            S.dot_at(x0 + dx, foot - 1, D - 1.0, 'on_ottawa_canal', 9.4)


# ---- the story: once a loop every boat steps down one lock. The lowest chamber empties into the river and its boat goes out under us; then each chamber above lets its water down into the one
# below, its gates open, its boat comes down into the chamber below and the gates shut behind it; last, the top chamber fills from the canal and a new boat comes in under the bridge.
REST = [GATES[0] + 23.0] + [GATES[k] + 26.0 for k in range(1, 8)]
# (start, drain, open, move, shut) in poses for each step k: 0 the lowest chamber out to the river; k = 1..7 chamber k down into chamber k-1; 8 a new boat in from the canal
OPS = [(2, 4, 1, 4, 1), (9, 3, 2, 5, 2), (21, 2, 2, 3, 2)] + [(28 + (k - 3) // 2, 0, 0, 2, 0) for k in range(3, 9)]
FAR = 3                  # from this step up the chambers are a row or two deep: their boats slip down without their gates or water being redrawn


def phases(k, p):
    """How far step k has got at pose p: (drained 0..1, open 0..1, moved 0..1)."""
    t0, dr, op, mv, sh = OPS[k]
    t = p - t0
    moved = np.clip((t - dr - op + 1) / mv, 0, 1)
    if k >= FAR:
        return 0.0, 0.0, float(moved)
    drained = np.clip((t + 1) / dr, 0, 1)
    opening = np.clip((t - dr + 1) / op, 0, 1) - np.clip((t - dr - op - mv + 1) / sh, 0, 1)
    return float(drained), float(np.clip(opening, 0, 1)), float(moved)


def state(p):
    """The water of each chamber, how far each pair of gates stands open, and where each boat is (distance, height, moving) at pose p."""
    levels = list(FULL)
    gates = [0.0] * 9
    boats = []
    for k in range(9):
        dr, op, mv = phases(k, p)
        gates[k] = op
        if k == 0:
            levels[0] = FULL[0] - LIFT * ease(dr)
            if mv < 1:
                D = REST[0] + (GATES[0] - 25.0 - REST[0]) * ease(mv)
                boats.append((D, levels[0], 0 < mv < 1))
        elif k < 8:
            if k < FAR:
                levels[k] = FULL[k] - LIFT * ease(dr)
                levels[k - 1] = levels[k - 1] + (FULL[k - 1] - levels[k - 1]) * ease(dr)
            D = REST[k] + (REST[k - 1] - REST[k]) * ease(mv)
            boats.append((D, levels[k] if mv < 0.5 else levels[k - 1], 0 < mv < 1))
        else:
            D = HEAD + 6.0 + (REST[7] - HEAD - 6.0) * ease(mv)
            if mv > 0:
                boats.append((D, CANAL, 0 < mv < 1))
    return levels, gates, boats


# ---- the cyclist: stopped on the path beside the lowest chamber, astride the bike and facing the flight to watch, side on to us. 3.8 px a metre at 68 m (the face 2.5): 1.75 m from the
# head to the tyres is 7 rows, the bike 1.75 m long is 8 px with wheels 3 px across. h hair, s skin, c the lit cheek, t T the shirt (teal, lit), j the jeans, k the bike's dark frame and tyres,
# a the arm
CYCLIST = {
    True: {'watch': ['....hh.....',
                     '...sch.....',
                     '....tT.....',
                     '..aatT.....',
                     '.kk..jJ.ee.',
                     '...kkjJkk..',
                     '.kk.kj.Jkk.',
                     'k..k.j.Jk.k',
                     'k..k.jpk..k',
                     '.kk..f..kk.'],
           'wave': ['.a..hh.....',
                    '..asch.....',
                    '...atT.....',
                    '....tT.....',
                    '.kk..jJ.ee.',
                    '...kkjJkk..',
                    '.kk.kj.Jkk.',
                    'k..k.j.Jk.k',
                    'k..k.jpk..k',
                    '.kk..f..kk.']},
    False: {'watch': ['....hh...',
                      '....sT...',
                      '..kaat...',
                      '..kkjkee.',
                      'kkk.j.kkk',
                      'k.k.jpk.k',
                      'kkk.f.kkk'],
            'wave': ['..a.hh...',
                     '...asT...',
                     '..k.at...',
                     '..kkjkee.',
                     'kkk.j.kkk',
                     'k.k.jpk.k',
                     'kkk.f.kkk']},
}
CYCLIST_INK = dict(h=('on_fur', 1.0), s=('on_skin', 6.4), c=('on_skin', 7.8), t=('on_teal', 3.6), T=('on_teal', 5.4), j=('on_denim', 2.2), J=('on_denim', 3.6), k=('on_steel', 1.2),
                   a=('on_skin', 6.4), e=('on_fur', 0.6), p=('on_steel', 5.0), f=('on_fur', 0.8))
RIDER = (6.1, 68.0)
WAVE = range(15, 19)


def cyclist(S, art, p):
    X, D = RIDER
    g = float(ground(np.array([X]), np.array([D]))[0])
    x, y = at(art, X, g, D)
    rows = CYCLIST[art]['wave' if p in WAVE else 'watch']
    S.sprite_at(rows, int(round(x)) - len(rows[0]) // 2, int(round(y)), CYCLIST_INK, D - 1.5)


# ---- the frame

_STILL = {}
SKY = {True: [(0, 5.2), (10, 6.6), (24, 7.8), (34, 8.4)], False: [(0, 4.2), (4, 4.7), (26, 5.7), (40, 6.3)]}


def still(art):
    if art not in _STILL:
        S = Scene()
        sky(S, SKY[art])
        far_trees(S, art)
        beyond(S, art)
        lay_ground(S, art)
        lay_trees(S, art)
        parliament(S, art)
        _STILL[art] = S
    return _STILL[art]


def scene(art, p):
    S = still(art).copy()
    levels, gates, boats = state(p)
    lay_flight(S, art, levels)
    for k in range(9):
        if k < 8:
            gate(S, art, k, gates[k], levels)
    for D, Z, moving in boats:
        boat(S, art, D, Z, moving)
    cyclist(S, art, p)
    return S


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'locks')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('on_day', i / 10))) for t in TEXT for i in range(50, 101)) >= 4.55
    skies = {'ottawa afternoon': [(y, pk.shade('on_day', s)) for y, s in SKY[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
