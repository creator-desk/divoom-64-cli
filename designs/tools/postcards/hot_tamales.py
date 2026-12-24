"""hot-tamales: a cook lifts tied bundles of corn-husk tamales out of a steaming pot at a roadside window, a customer unties one on wax paper, and a dog waits below; the Mississippi Delta, for 23 February 2028, on a 64x64 LED panel.

The picture. A grey afternoon. A grey-green plank wall with one wide open window, honey-coloured light inside. In it the cook, about sixty, grey hair, blue shirt and cream apron, holds a bundle in tongs over a deep steel pot; orange-brown broth runs back into it. Outside, a customer with black hair and a plum jacket stands at the ledge with a bundle on wax paper. Below, a spotted dog with a red collar sits and looks up. Past the corner of the wall: brown fields, a line of trees, grey sky. No writing anywhere.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The customer pulls the string off; the top tamale rolls over the front of the ledge and hangs there, right above the dog, who stretches after it. A hand claps down on it just in time, and the dog sinks back. The cook dips the bundle once more. The customer finds a biscuit in the jacket pocket and bends down with it; then both eat, the dog the biscuit, the customer the tamale.

How the loop closes, in view. The rest is folded into its paper and goes into the bag at the hip. The cook slides a new sheet along the ledge, lays the hanging bundle on it, the customer draws it near and takes hold of the string, and the tongs bring the next bundle up out of the pot.

The face. The same people and the same dog under a lower window, with shorter legs and arms; clock and date stand on the plain planks above it with the dark text pair, and nothing changes above row 28.

Facts, each from a page that was read. Southern Foodways Alliance: Delta tamales are smaller than Latin-style ones and are simmered, not steamed; many cooks season the water too; they are served with the juice; most are wrapped in corn shucks, and bundles are sold from pushcarts and stands. Mississippi Free Press: they come tied in bundles of three. Food Network, a recipe of a restaurant in Greenville: filling about 4 inches long, three tied into a bundle, simmered three hours in water with salt, cumin, cayenne and garlic. America's Test Kitchen ties six, and lifts the bundles out with tongs and a slotted spoon. PetMD: corn husks are hard for a dog to digest and can block its gut, so this dog gets a biscuit and no tamale.

Sizes. The customer is 50 px tall on the art version; at 1.61 m, the average for women given by the health statistics centre of the CDC, that is 31 px to the metre. The ledge is 25 px or 0.81 m high, under the 36 inches (0.915 m) at most of the ADA standards for a counter. The pot is 16 px across: 0.52 m where a 32-quart stockpot is 15 inches (0.38 m). The dog is a small to medium one, 17 px or 0.55 m to the top of its head as it sits, its collar at 0.35 m; the United Kennel Club's beagle is at most 15 inches (0.38 m) at the withers.

Where it departs from them. A bundle is 12 px long, about three and a half times its size beside the bodies and two and a half times beside the heads, or string and husks would not show; the pot is a third too wide to hold it. Heads are larger than life. On the face version bodies are 33 px tall, so the same things are larger still beside them.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hot-tamales'
FRAMES, SPEED = 48, 200
META = {"title": "Delta Hot Tamales", "category": "creative",
        "description": "A grey afternoon in the Mississippi Delta and one warm window. The cook lifts tied bundles of corn-husk tamales out of the steaming pot, a customer unties one on wax paper, and a tamale rolls for the edge right above a very hopeful dog. It is caught just in time, but there is a biscuit in that jacket pocket. "
                       "#tamales #mississippi #pixelart"}
# the series' text pair for a light wall on a grey day
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'ms_greygold': pk.make_ramp(['#5E6C86', '#8A96A2', '#B4B6AE', '#D8CAA4', '#F0DEAC', '#FFF4D4']),
    'ms_deltafield': pk.make_ramp(['#2C2034', '#54403E', '#82644A', '#B08E60', '#D8BC88', '#F6E6BE']),
    'ms_darkpine': pk.make_ramp(['#0A1A26', '#14323A', '#28504A', '#4E7658', '#92A270', '#E2DCA6']),
    'ms_rainlight': pk.make_ramp(['#263A40', '#48625F', '#7A928A', '#AABCAE', '#D4DECC', '#F6F8E8']),
    'ms_husk': pk.make_ramp(['#402A30', '#78583C', '#B28E54', '#DCBE7C', '#F4E2AE', '#FFFAE0']),
    'ms_tamalebroth': pk.make_ramp(['#3A140E', '#7A2C10', '#BE5618', '#E88A30', '#FBC46C', '#FFF0C0']),
    'ms_friedgold': pk.make_ramp(['#44200E', '#8A4A16', '#C88028', '#ECB050', '#FCDC96', '#FFF6D6']),
    'ms_shelfwarm': pk.make_ramp(['#321A28', '#6A3A2E', '#AA6C38', '#DEA452', '#FAD88E', '#FFF6D2']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'ms_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ms_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'ms_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ms_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ms_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ms_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ms_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ms_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ms_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ms_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ms_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ms_gravel': pk.make_ramp(['#4C4660', '#76687A', '#A28E88', '#C8B09A', '#E6D2B4', '#FCF0D8']),
})
# drawn in quarter steps
FINE = ('ms_greygold', 'ms_rainlight',)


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

# ledge: top row of the serving ledge; ground: row where wall and gravel meet; feet: row of the soles; win: left column, top row and right column of the opening;
# cook, guest: row of the collar; rim: row of the pot's rim; up: middle of the bundle when it hangs in the tongs; bone: upper arm, and forearm to the middle of the hand; dog: extra rows of leg
PLAN = {
    True: dict(ledge=37, ground=58, feet=62, win=(20, 5, 61), cook=20, guest=23, rim=28, up=(33, 18), bone=dict(cook=9.0, guest=10.6), dog=2),
    False: dict(ledge=47, ground=59, feet=62, win=(20, 28, 61), cook=39, guest=40, rim=41, up=(33, 32), bone=dict(cook=7.4, guest=7.4), dog=0),
}
CORNER = 7                                                                    # column of the wall's corner; left of it the fields
_CACHE, _STILL = {}, {}
ARMS = []                                                                     # reach and length of every arm drawn, for the report


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def edge(T, on, up, down):
    """Light along the upper edge of a shape and shade along its lower one, in runs, never a lone dot."""
    a, b = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(a & (shifted(a, 1, 0) | shifted(a, -1, 0)), up)
    T.lift(b & (shifted(b, 1, 0) | shifted(b, -1, 0)), down)


# ---- the wall, the window, the ground
WALL = 4.4


def outside(T, art):
    P = PLAN[art]
    L, G = P['ledge'], P['ground']
    # fields and grey sky past the corner
    T.put(YY < G, 'ms_greygold', whole(sky_steps([(0, 2.0), (30, 3.4), (46, 4.6)], YY), 4))
    far = G - 12
    T.put((YY >= far - 3 + (XX % 5 == 1) - (XX % 7 == 3)) & (YY < G), 'ms_darkpine', 3.4)
    T.put((YY >= far) & (YY < G + 1), 'ms_deltafield', whole(4.6 - .12 * (YY - far) + .5 * ((YY - far) % 3 == 1), 2))
    # painted planks, one calm tone; the joints begin under the date on the face
    wall = (XX >= CORNER) & (YY < G)
    T.put(wall, 'ms_rainlight', WALL)
    joint = wall & (YY % 6 == 3)
    T.put(joint, 'ms_rainlight', WALL - (.5 if art else .25))
    T.put(joint & (YY > 27), 'ms_rainlight', WALL - .8)
    T.put(wall & (YY > L + 1), 'ms_rainlight', 2.8)                            # under the ledge the wall stands in shade
    T.put(joint & (YY > L + 1), 'ms_rainlight', 2.2)
    T.put(wall & (YY >= L + 2) & (YY <= L + 3) & (XX > 13), 'ms_rainlight', 1.8)
    T.put((XX == CORNER) & (YY < G), 'ms_paint_cream', 5.4)
    # gravel, damp
    n = vn(XX / 3.0, YY / 1.3, 1.0, 4)
    T.put(YY >= G, 'ms_gravel', whole(3.4 + 1.1 * (n - .5) - .7 * (YY == G) * (XX > CORNER), 2))


def room(T, art):
    """The kitchen behind the window: honey light from a lamp above the cook's work, a shelf with dry husks."""
    P = PLAN[art]
    x0, y0, x1 = P['win']
    L = P['ledge']
    on = box(x0, y0, x1, L - 1)
    glow = np.clip(1 - np.hypot((XX - 34) / 26, (YY - y0 + 2) / (26 if art else 20)), 0, 1)
    T.put(on, 'ms_shelfwarm', whole(3.8 + 2.6 * glow, 2))
    if art:
        T.put(box(x0, 13, 42, 13), 'ms_shelfwarm', 3.0)
        T.put(box(x0, 14, 42, 14), 'ms_shelfwarm', 4.4)
        for x, w, h in ((22, 5, 5), (36, 4, 4)):                                # two plain tins
            T.put(box(x, 13 - h, x + w - 1, 12), 'ms_cloth_teal', 3.4)
            T.put(box(x, 13 - h, x, 12), 'ms_cloth_teal', 5.0)
            T.put(box(x, 13 - h, x + w - 1, 13 - h), 'ms_steel', 7.0)
        for i in range(3):                                                    # a stack of dry husks
            T.put(box(29 - i % 2, 12 - i, 33 + i % 2, 12 - i), 'ms_husk', (5.0, 7.0)[i % 2])


def frame(T, art):
    """Trim round the opening, the ledge in front."""
    P = PLAN[art]
    x0, y0, x1 = P['win']
    L = P['ledge']
    T.put(box(x0 - 2, y0 - 2, x1 + 2, y0 - 1), 'ms_paint_cream', 7.0)
    T.put(box(x0 - 2, y0 - 1, x1 + 2, y0 - 1), 'ms_paint_cream', 5.0)
    T.put(box(x0 - 2, y0, x0 - 1, L - 1), 'ms_paint_cream', 6.4)
    T.put(box(x0 - 1, y0, x0 - 1, L - 1), 'ms_paint_cream', 4.6)
    T.put(box(x1 + 1, y0, x1 + 2, L - 1), 'ms_paint_cream', 7.0)
    T.put(box(x0 - 5, L - 1, x1 + 2, L - 1), 'ms_haywood', 7.4)
    T.put(box(x0 - 5, L, x1 + 2, L), 'ms_haywood', 8.4)
    T.put(box(x0 - 5, L + 1, x1 + 2, L + 1), 'ms_haywood', 4.0)


# ---- the pot
POT = (28, 43)


def pot_back(T, art):
    """The far rim and the broth in it."""
    r = PLAN[art]['rim']
    a, b = POT
    T.put(box(a + 1, r - 2, b - 1, r - 2), 'ms_steel', 5.4)
    T.put(box(a, r - 1, b, r), 'ms_steel', 3.0)
    T.put(box(a + 1, r - 1, b - 1, r), 'ms_tamalebroth', 4.6)
    T.put(box(a + 3, r - 1, a + 6, r - 1) | box(b - 5, r, b - 3, r), 'ms_tamalebroth', 6.6)


def pot_front(T, art):
    P = PLAN[art]
    r, f = P['rim'], P['ledge'] - 2
    a, b = POT
    u = (XX - a) / (b - a)
    T.put(box(a, r + 1, b, f), 'ms_steel', whole(np.interp(u, [0, .12, .3, .5, .8, 1], [3.4, 5.6, 8.0, 6.0, 4.4, 3.0]), 2))
    T.put(box(a - 1, r + 1, b + 1, r + 1), 'ms_steel', 8.4)
    T.put(box(a, r + 2, b, r + 2), 'ms_steel', 3.6)


def steam(im, art, p):
    """Two slow soft columns from the pot, thinning as they rise; they stay between the two heads."""
    P = PLAN[art]
    foot, top = P['rim'] - 1, P['win'][1]
    tall = 30.0 if art else 15.0
    t = 2 * np.pi * p / BEATS
    u = (foot - YY) / tall
    k = np.zeros((N, N))
    for x, s, w in ((31.0, 0.0, 2.6), (39.0, 2.1, 2.2)):
        mid = x - 3.0 * u + (.5 + 1.6 * u) * np.sin(5.0 * u - t + s)
        k = np.maximum(k, np.clip(1.4 - np.abs(XX - mid) / (w + 2.4 * u), 0, 1) * (.75 + .25 * np.sin(9 * u - 2 * t + s)))
    k *= np.clip(u * 6, 0, 1) * np.clip(1.15 - u, 0, 1) * (YY >= top) * np.clip((YY - top + 1) / 3.0, 0, 1)
    k = np.round(np.clip(k, 0, 1) * 6) / 6 * .7
    im += (np.array(rgb('#FFF4DC'), float) - im) * k[..., None]


# ---- tamales
def roll(T, x, y, long=10, tilt=0):
    """One tamale lying level, its left end at (x, y): a narrow roll two rows deep, folded under at the left, the husk's loose tips at the right."""
    x, y = int(round(x)), int(round(y))
    if tilt:                                                                  # lying askew: the right part a row lower
        roll(T, x, y, long // 2)
        T.put(box(x + long // 2, y, x + long // 2, y), 'ms_husk', 8.0)
        roll(T, x + long // 2, y + tilt, long - long // 2)
        T.put(box(x + long // 2, y + tilt, x + long // 2 + 3, y + tilt), 'ms_husk', 8.0)
        return
    T.put(box(x, y, x + long - 1, y), 'ms_husk', 8.0)
    T.put(box(x, y + 1, x + long - 1, y + 1), 'ms_husk', 5.0)
    T.put(box(x + 2, y, x + 3, y), 'ms_husk', 9.6)                             # wet
    T.dot(x, y, 'ms_husk', 6.0)
    T.dot(x + long, y, 'ms_husk', 7.0)


def bundle(T, x, y):
    """Three tamales tied together with two turns of string; (x, y) is the middle of the top one."""
    x, y = int(round(x)), int(round(y))
    roll(T, x - 5, y + 4)
    roll(T, x - 6, y + 2, 11)
    roll(T, x - 5, y)
    for q in (x - 3, x + 1):                                                   # the string lies a little askew
        for j in range(6):
            T.dot(q + j // 2, y + j, 'ms_husk', 1.6)


def paper(T, x, L, half=8):
    """A sheet of plain wax paper on the ledge, one corner up."""
    x = int(round(x))
    T.put(box(x - half, L - 1, x + half, L), 'ms_cloth_white', 8.6)
    T.put(box(x - half, L, x + half, L), 'ms_cloth_white', 7.0)
    T.put(box(x - half - 1, L - 2, x - half, L - 2), 'ms_cloth_white', 8.0)
    T.put(box(x - half, L + 1, x + half, L + 1), 'ms_cloth_white', 5.6)
    T.put(box(x + half - 5, L + 2, x + half - 1, L + 2), 'ms_cloth_white', 5.0)


def parcel(T, x, y):
    """The rest folded into the paper."""
    x, y = int(round(x)), int(round(y))
    T.put(box(x - 4, y - 3, x + 4, y), 'ms_cloth_white', 8.4)
    T.put(box(x - 4, y, x + 4, y), 'ms_cloth_white', 5.4)
    T.put(box(x - 1, y - 3, x + 4, y - 3), 'ms_cloth_white', 9.6)
    T.put(thick((x - 3, y - 2), (x + 2, y - 1), .5, .5), 'ms_cloth_white', 6.0)


# ---- arms and hands
def arm(T, who, a, c, bone, cloth, bare, side=1, dim=0.0, long=False, over=None):
    """An arm of two equal bones from the shoulder a to the hand c, the elbow solved between them; the build stops when a hand is out of reach. long: the sleeve goes to the wrist."""
    a, c = np.array(a, float), np.array(c, float)
    d = float(np.hypot(*(c - a)))
    assert d <= 2 * bone, (who, 'out of reach', a, c, round(d, 1), 2 * bone)
    out = side * np.sqrt(bone ** 2 - d * d / 4) / max(d, .1)
    e = np.array([(a[0] + c[0]) / 2 - (c[1] - a[1]) * out, (a[1] + c[1]) / 2 + (c[0] - a[0]) * out])
    ARMS.append((who, round(d, 1), round(float(np.hypot(*(e - a)) + np.hypot(*(c - e))), 1)))
    v = (c - e) / bone
    wrist = c - v * 1.6
    up, low = thick(a, e, 1.9, 1.5), thick(e, wrist, 1.45, 1.1)
    if over:                                                                   # lies on the clothes: a line of shade parts them
        T.lift((thick(a, e, 2.8, 2.4) | thick(e, wrist, 2.3, 2.0)) & T.isa(*over), -1.0)
    if long:
        T.put(low, cloth[0], cloth[1] + .2 - dim)
        edge(T, low, .8, -.8)
    else:
        T.put(low, 'ms_skin', bare - dim)
        edge(T, low, .5, -.6)
    T.put(up, cloth[0], cloth[1] + .3 - dim)
    edge(T, up, .8, -1.0)
    q = wrist if long else e + v * 1.0
    T.put(thick(q - v * .3, q, 1.5, 1.5), cloth[0], cloth[1] + 2.0 - dim)
    return c


def hand(T, x, y, bare, way, kind='fist', dim=0.0):
    """A hand round (x, y). way: 1 fingers to the right, -1 to the left."""
    v = bare + .4 - dim
    K = dict(s=('ms_skin', v), l=('ms_skin', v + .6), S=('ms_skin', v - .7))
    rows = {'fist': ['.ll.', 'ssss', 'ssss', '.SS.'], 'flat': ['.sll..', 'ssssll', '.S.SSs'], 'pinch': ['.ll..', 'sssll', 'sssS.', '.S...']}[kind]
    w = len(rows[0])
    x0 = round(x) - 1 if way > 0 else round(x) - w + 2
    T.sprite(rows, x0, round(y) + len(rows) - 2, K, way < 0)


def ink(bare, hair, lid):
    return dict(h=('ms_hair', hair), H=('ms_hair', hair + 1.4), s=('ms_skin', bare), S=('ms_skin', bare - .6), n=('ms_skin', bare + .7), m=('ms_skin', bare - .9), o=('ms_skin', bare - 1.9), e=('ms_hair', 0), k=lid)


# ---- the cook, about sixty, short grey hair, looking left (drawn looking right)
COOK_HEAD = ['..hhhhh..',
             '.hHHhhhh.',
             '.hHhhhss.',
             'hhhhssss.',
             'hhhSssss.',
             '.hsSsses.',
             '.hssssssn',
             '..ssssss.',
             '..sssmms.',
             '..ssssss.']
GUEST_HEAD = ['...hhhhh..',
              '..hHHhhhh.',
              '.hhHhhhhh.',
              '.hhhhhhss.',
              '.hhhhhsss.',
              'hhhhhsses.',
              'hhhhssssn.',
              'hh.hsssss.',
              'hh..ssmms.',
              '.h..sssss.']
COOK_SKIN, GUEST_SKIN = 3.7, 6.0
COOK, GUEST = ink(COOK_SKIN, 7.4, ('ms_skin', 2.1)), ink(GUEST_SKIN, .5, ('ms_hair', 3.0))
SHIRT, APRON = ('ms_denim', 4.0), ('ms_paint_cream', 7.0)
JACKET, JEANS, BAG = ('ms_cloth_plum', 3.6), ('ms_denim', 2.4), ('ms_haywood', 5.4)


def face_of(rows, mood):
    """mood: open, down (eyes on the work), oh (mouth open), chew, glad (chewing with lowered eyes)."""
    r = [list(q) for q in rows]
    i = r[5].index('e')
    m = [j for j, c in enumerate(r[8]) if c == 'm']
    if mood in ('down', 'glad'):
        r[5][i] = 'k'
    if mood == 'chew':
        r[8][m[1]] = 's'
    if mood == 'oh':
        for j in m:
            r[8][j] = 'o'
    return [''.join(q) for q in r]


# ---- the tale, by pose
TONGS = {0: 'up', 12: 'low', 13: 'dip', 15: 'low', 16: 'up', 24: 'mid', 25: 'over', 26: 'laid', 27: 'away', 28: 'dip', 30: 'low', 31: 'up'}
LOADED = {0: True, 27: False, 28: None, 30: True}                              # None: under the broth
COOK_FACE = {0: 'open', 7: 'oh', 10: 'open', 12: 'down', 16: 'open', 25: 'down', 27: 'open', 28: 'down', 31: 'open'}
GUEST_NEAR = {0: 'pull0', 2: 'pull1', 4: 'pull2', 6: 'hold', 7: 'start', 9: 'clap', 11: 'back', 12: 'paper', 13: 'pocket', 15: 'show', 16: 'offer', 17: 'give', 19: 'paper', 20: 'half', 21: 'mouth', 23: 'paper', 24: 'lift', 26: 'bag', 28: 'paper', 30: 'grab'}
GUEST_FACE = {0: 'down', 6: 'open', 7: 'oh', 10: 'open', 15: 'down', 19: 'open', 22: 'chew', 23: 'glad', 24: 'chew', 25: 'down', 27: 'open', 29: 'down'}
LOOSE = {4: (0, 0), 6: (2, 1), 7: (4, 3), 8: (5, 4), 11: (2, 1), 12: (0, 0)}       # the tamale that rolls: right and down from its place
FRESH = {24: 9, 25: 6, 27: 4, 28: 2, 29: 0}                                           # how far right the new sheet still lies
PAPER_X = 25
LEAN = {0: 0, 24: 1, 25: 2, 28: 1, 29: 0}
STOOP = {0: 0, 15: 1, 16: 3, 17: 5, 19: 2, 20: 0}                              # the guest bends to the dog (art)


def cook(T, art, p):
    P = PLAN[art]
    n, L = P['cook'], P['ledge']
    far = at_pose(TONGS, p)
    lean = at_pose(LEAN, p)
    x = 47 - lean
    on = poly([(x - 1.6, L), (x - 1.8, n + 6), (x - 1, n + 2), (x + 1.5, n), (x + 8, n), (x + 11.5, n + 1.6), (x + 13.4, n + 6), (x + 14, L)])
    T.put(on, SHIRT[0], whole(SHIRT[1] - .9 * (XX > x + 10) + .7 * (on & ~shifted(on, 0, 1)), 2))
    bib = poly([(x - 1.6, n + 5), (x + 6.5, n + 5), (x + 8, n + 10), (x + 12, n + 13), (x + 13, L), (x - 1.6, L)])
    T.put(on & bib, *APRON)
    T.put(box(x + 3, n, x + 3, n + 5), *APRON)
    T.sprite(face_of(COOK_HEAD, at_pose(COOK_FACE, p)), x - 1, n - 1, COOK, True)
    ux, uy = P['up']
    mx, my = {'up': (ux, uy), 'low': (ux, uy + 3), 'mid': (ux - 1, uy + (4 if art else 2)), 'dip': (ux + 1, P['rim'] + 1), 'over': (PAPER_X + 7, P['ledge'] - (10 if art else 9)), 'laid': (PAPER_X + 6, P['ledge'] - 6), 'away': (ux, uy)}[far]
    c = (mx + 8, min(my - (4 if art else 2), P['rim'] - 5))                    # the fist stays clear of the hot broth
    pot_back(T, art)
    above = far in ('over', 'laid')
    if above:
        pot_front(T, art)
    arm(T, 'cook far', (x + 1, n + 3), c, P['bone']['cook'], SHIRT, COOK_SKIN, -1, .3)
    load = at_pose(LOADED, p)
    if load and far != 'laid':
        bundle(T, mx, my)
    if load and far in ('up', 'low'):
        drip(T, art, p, mx, my + 6)
    gap = 0 if load else 1
    T.put(thick((c[0] - 1, c[1]), (mx + 1, my - gap), .55, .4), 'ms_steel', 7.6)
    T.put(thick((c[0] - 1, c[1] + 1), (mx + 3, my + 1 + gap), .55, .4), 'ms_steel', 2.6)
    hand(T, c[0], c[1], COOK_SKIN, -1)
    if not above:
        pot_front(T, art)
    c = (47 - lean, L - 2)                                                     # the near hand rests on the ledge, and pushes the new sheet along
    arm(T, 'cook near', (x + 9, n + 4), c, P['bone']['cook'], SHIRT, COOK_SKIN, -1, 0, False, (SHIRT[0], APRON[0]))
    hand(T, c[0], c[1], COOK_SKIN, -1, 'flat')


DRIPS = ((-3, 0), (2, 3), (-1, 5), (4, 7))


def drip(T, art, p, x, y):
    """Broth running back: drops from the underside of the bundle into the pot."""
    end = PLAN[art]['rim']
    T.put(box(x - 4, y - 1, x - 3, y - 1) | box(x + 1, y - 1, x + 2, y - 1), 'ms_tamalebroth', 5.6)
    for dx, ph in DRIPS:
        v = y + ((p + ph) % 8) * (1 if art else .5)
        if v < end:
            T.put(box(x + dx, v, x + dx, v + 1) & (YY < end), 'ms_tamalebroth', 6.0)


def far_arm(T, art, p):
    """The guest's far arm: its hand keeps the near corner of the paper down, and draws the new sheet in."""
    P = PLAN[art]
    c = (17 + (at_pose(FRESH, p) - 2 if 25 <= p < 28 else 0), P['ledge'] - (5 if 9 <= p < 11 else 2))              # up out of the way of the hand that catches
    arm(T, 'guest far', (11, P['guest'] + 3.5 + at_pose(STOOP, p) * art), c, P['bone']['guest'], JACKET, GUEST_SKIN, 1, 1.0, True)
    hand(T, c[0], c[1], GUEST_SKIN, 1, 'flat', .8)


def guest(T, art, p):
    P = PLAN[art]
    n, f = P['guest'], P['feet']
    hem = n + (17 if art else 12)
    n += at_pose(STOOP, p) * art
    x = 3
    # legs, shoes, jacket
    for u, d in ((x + 5.5, -.7), (x + 1.5, .2)):
        T.put(box(u, hem, u + 3.4, f - 2), JEANS[0], JEANS[1] + d)
    T.put(box(8, f - 1, 9, f), JEANS[0], JEANS[1] - 2.0)                       # the shadow between the shoes
    for u, d in ((10, -1.0), (5, 0)):                                         # two shoes: heel under the leg, toe to the front
        T.put(box(u, f - 1, u + 2, f - 1), 'ms_cloth_white', 7.0 + d)
        T.put(box(u, f, u + 3, f), 'ms_cloth_white', 5.0 + d)
    on = poly([(x - .4, hem + 1), (x - .6, n + 7), (x, n + 2), (x + 2, n), (x + 7, n), (x + 9.6, n + 1.6), (x + 10.4, n + 6), (x + 10, hem + 1)])
    T.put(on, JACKET[0], whole(JACKET[1] - .8 * (XX < x + 2) + .8 * (on & ~shifted(on, -1, 0)), 2))
    T.put(on & (YY >= hem), JACKET[0], JACKET[1] - 1.2)
    T.put(box(x + 2, n, x + 8, n), JACKET[0], JACKET[1] + 2.0)
    T.sprite(face_of(GUEST_HEAD, at_pose(GUEST_FACE, p)), x, n - 1, GUEST)


BAG_ROWS = ['.llllll.',
            'lfffffff',
            'ffffffff',
            'effffffe',
            'beekeeeb',
            'bbbbbbbs',
            'bbbbbbbs',
            'bbbbbbbs',
            '.ssssss.']


def strap(T, art, p):
    """The bag's strap: over the shoulder and down the back edge of the jacket, behind the near arm."""
    n = PLAN[art]['guest']
    top = n + at_pose(STOOP, p) * art
    T.put(box(4, top, 4, top + 1) | box(3, top + 2, 3, n + (18 if art else 10)), BAG[0], BAG[1] - 2.0)


def bag(T, art, p):
    """The guest's soft bag at the hip: a flap with a darker edge and a buckle, round lower corners."""
    b, s = BAG
    rows = BAG_ROWS if art else BAG_ROWS[:2] + BAG_ROWS[3:7] + BAG_ROWS[8:]
    T.sprite(rows, 1, PLAN[art]['guest'] + (26 if art else 16), dict(l=(b, s + .8), f=(b, s), e=(b, s - 2.2), k=('ms_paint_yellow', 3.4), b=(b, s - .8), s=(b, s - 1.8)))


def table(T, art, p):
    """What lies on the ledge."""
    L = PLAN[art]['ledge']
    if p < 23:
        paper(T, PAPER_X, L)
    if p >= 24:
        s = at_pose(FRESH, p)
        paper(T, PAPER_X + s, L)
        if p >= 26:
            bundle(T, PAPER_X + s, L - 5)
        return
    if p < 4:
        bundle(T, PAPER_X, L - 5)
        return
    if p >= 23:
        parcel(T, PAPER_X, L)
        return
    dx, dy = at_pose(LOOSE, p)
    dx = dx if art else dx * .6
    roll(T, PAPER_X - 7, L - 3)
    roll(T, PAPER_X - 5, L - 1)
    if p < 20:
        roll(T, PAPER_X - 5 + dx, L - 5 + dy + (dy > 0), 10, int(6 <= p < 12))


def string(T, x0, y0, x1, y1):
    T.put(thick((x0, y0), (x1, y1), .5, .5), 'ms_husk', 1.6)


def guest_hand(T, art, p):
    """The near arm and what it does."""
    P = PLAN[art]
    n, L = P['guest'] + at_pose(STOOP, p) * art, P['ledge']
    B = P['bone']['guest']
    do = at_pose(GUEST_NEAR, p)
    dog_y = P['feet'] - (12 if art else 10)
    c = {'pull0': (18, L - 7), 'pull1': (17, L - 9), 'pull2': (15, L - 10), 'hold': (15, L - 8), 'start': (17, L - 7), 'clap': ((22, 20)[not art], L - 1), 'back': (19, L - 5), 'paper': (19, L - 5),
         'pocket': (11, n + (20 if art else 11)), 'show': (14 if art else 11, n + (18 if art else 10)), 'offer': (13 if art else 12, dog_y - (3 if art else 1)), 'give': (13, dog_y), 'half': (16, n + (7 if art else 4)), 'mouth': (14.4, n + .4), 'lift': (17, L - 5),
         'bag': (11, n + (19 if art else 10)), 'grab': (18, L - 6)}[do]
    if do == 'pull2' or p == 6:
        string(T, c[0] + 1, c[1] + 1, c[0] + 3, c[1] + 5)
    elif do in ('pull0', 'pull1', 'grab'):
        string(T, c[0] + 2, c[1], PAPER_X - 3, L - 5)
    if do in ('half', 'mouth'):                                               # the husk is peeled back at the near end, the corn dough shows
        q, v = round(c[0]) - (3 if do == 'half' else 2), round(c[1]) - (3 if do == 'half' else 2)
        T.put(box(q + 1, v, q + 5, v + 1), 'ms_husk', 7.6)
        T.put(box(q + 1, v + 1, q + 5, v + 1), 'ms_husk', 5.0)
        T.put(box(q - 1 + (p > 21), v, q + 1, v + 1), 'ms_paint_yellow', 6.6)
    if do == 'lift':
        parcel(T, c[0] + 5, c[1])
    if do in ('show', 'offer', 'give') and p < 18:
        biscuit(T, round(c[0]) + 3, round(c[1]))
    arm(T, 'guest near', (6, n + 4), c, B, JACKET, GUEST_SKIN, 1 if do != 'bag' else 1, 0, True, (JACKET[0],))
    if do == 'bag':                                                           # into the bag with it
        parcel(T, 5, c[1] + (0 if p == 26 else 2))
        bag(T, art, p)
    hand(T, c[0], c[1], GUEST_SKIN, 1, 'flat' if do in ('clap', 'paper', 'back') else 'fist' if do in ('pocket',) else 'pinch')


def biscuit(T, x, y):
    T.sprite(['b..b', 'bbbb', 'd..d'], x, y + 1, dict(b=('ms_friedgold', 6.4), d=('ms_friedgold', 4.4)))


# ---- the dog, spotted, sitting, looking left
SIT = ['...cccc......',
       '..wwbbb......',
       '.wwwbbbb.....',
       '.wwwwbbbb....',
       '.wwwwwbbbb...',
       '..wwwwwbbbb..',
       '..ww.wwWwbbb.',
       '..ww.wWwwwbb.',
       '.www.www.wwww']
HEADS = {'up': ['.n........',
                'nww.......',
                '.wwwbb....',
                '..wwebbd..',
                '...wbbddd.',
                '...wwbbddd',
                '....wwb.dd'],
         'level': ['...bbbb..',
                   '..wbbbdd.',
                   '..webbddd',
                   'nwwwbbddd',
                   'wwwwwb.dd',
                   '.WWWwb.d.'],
         'chew': ['...bbbb..',
                  '..wbbbdd.',
                  '..wkbbddd',
                  'nwwwbbddd',
                  '.wwwwb.dd',
                  '.WWwwb.d.']}
FUR = dict(w=('ms_cloth_white', 8.4), W=('ms_cloth_white', 5.4), b=('ms_dog', 4.6), d=('ms_dog', 2.8), n=('ms_hair', .4), e=('ms_hair', .2), k=('ms_dog', 3.0), c=('ms_cloth_red', 4.6))
DOG_HEAD = {0: 'up', 11: 'level', 19: 'chew', 20: 'level', 21: 'chew', 22: 'level', 23: 'chew', 24: 'level', 28: 'up'}
TAIL = {0: ((13, -1), (14, -2), (15, -3)), 1: ((13, -1), (14, -1), (15, -2))}


def dog(T, art, p):
    f = PLAN[art]['feet'] + 1
    x = 21
    rows = SIT[:4] + SIT[3:4] * PLAN[art]['dog'] + SIT[4:]
    still = 5 <= p < 15
    for u, v in TAIL[1 if still else p % 2]:
        T.put(box(x + u, f + v, x + u, f + v + 1), 'ms_cloth_white' if u == 15 else 'ms_dog', 8.4 if u == 15 else 4.6)
    T.lift(box(x, f, x + 13, f + 1) & T.isa('ms_gravel'), -1.4)
    T.sprite(rows, x, f, FUR)
    k = at_pose(DOG_HEAD, p)
    top = f - len(rows) + 1 - (7 <= p < 11)                                   # it stretches after the tamale
    T.sprite(HEADS[k], x - (1 if k == 'up' else 2), top + 1, FUR)


# ---- a frame
def still(art):
    if art not in _STILL:
        T = Tones()
        outside(T, art)
        room(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    still(art).lay(im)
    steam(im, art, p)
    T = Tones()
    cook(T, art, p)
    T.step[PLAN[art]['ledge']:], T.name[PLAN[art]['ledge']:] = -1, -1             # nothing of the kitchen shows below the ledge
    frame(T, art)
    # the ledge, then the far arm over the paper's corner, the body, the bag and the near arm
    table(T, art, p)
    far_arm(T, art, p)
    guest(T, art, p)
    strap(T, art, p)
    bag(T, art, p)
    guest_hand(T, art, p)
    B = still(art)
    dog(B, art, p)
    d = (B.step != still(art).step) | (B.name != still(art).name)
    for i, name in enumerate(B.names):
        on = d & (B.name == i)
        if on.any():
            T.put(on, name, B.step)
    T.lay(im)
    return im


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'delta hot tamales')


if __name__ == '__main__':
    walls = {'painted planks': [(0, pk.shade('ms_rainlight', WALL - .25)), (25, pk.shade('ms_rainlight', WALL))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=walls)
    pk.finish(problems, code)
