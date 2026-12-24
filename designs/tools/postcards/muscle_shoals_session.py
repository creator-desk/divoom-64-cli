"""muscle-shoals-session: after midnight in a small worn recording studio by the Tennessee River, a band of four plays a slow soul groove round an upright piano while the tape turns; Alabama, on a 64x64 LED
panel.

The picture. We stand behind the tape machine and look over it at the band. The walls are dark boards with burlap panels, a floor lamp with a rust-gold shade burns at the left, and a window holds blue night and one
bare branch. An older pianist in a mustard cardigan plays an upright that is seen from its near end, the keys running away from us. A bearded bass player in a denim shirt stands behind the piano, a drummer in a plum
shirt sits at a snare, a kick drum and one low ride, and a singer in a blue-green shirt stands at a large microphone with a hand to a red headphone. They face in toward one another. On the deck near us lie two reels,
one nearly full and one low; two rows of small lamps swell with the bar. A coffee steams on the piano and a red cup stands on the machine.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 9.6 s, sixteen beats or four bars at a hundred a minute, the tempo of the tune). The heads nod one pixel in time, the pianist and the drummer on
one pose, the bass player and the singer on the next, so that the nod passes round the band. The hands move on the keys, the strings and the snare. The loop begins on the line the singer leans in for, eyes closed. The
singer sways back upright, takes the red cup, drinks, and puts it down on the first beat of the fourth bar; the hand goes back to the headphone and the singer leans in again. Each player listens for a moment with closed
eyes.

How the loop closes. Every nod, hand and lamp runs whole periods, and the singer and the cup are back where they began. The steam runs two whole waves. In one loop the full reel makes one whole turn and the low
one two, so both end as they began. The tape on them never changes: no tape passes from reel to reel, and in a real 9.6 s the change would be too small to see here. The reels turn slowly on purpose: a full reel of this kind, at the
usual studio speed, goes round in about 2.2 s.

The face. The same band is drawn again, smaller and lower, in front of a burlap band under a wooden rail, so that the clock and date have plain dark boards. Nothing changes above row 28 between columns 10 and 54.

The place, from written sources. Muscle Shoals stands on the Tennessee River in northwest Alabama; more than a dozen recording studios worked in the Shoals in the second half of the twentieth century, and blues, soul and
country were all cut there. This room, the band, the instruments and the tune are invented: they stand for no real studio, player or record.

Scale. About 21 px a metre at the piano in the art: the upright, 1.2 m high, is 27 rows, a little tall; its end, 0.6 m deep, is 11 px and the key shelf 8 more, deeper than true. The seated pianist is 29 rows from hair to shoe. Heads
are drawn larger than life so that faces read. The tape machine is much nearer: 0.6 m comes to 29 px and a reel of 27 cm to 14 px. On the face the piano is 17 rows and the heads 9.

Set here: `reel`, `machine`, `microphone`, `piano`, `drum`, `cup`, `steam`, `lamp`, and the four players in two sizes.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'muscle-shoals-session'
FRAMES, SPEED = 48, 200
META = {"title": "Session Night", "category": "creative",
        "description": "After midnight in a small recording studio in Alabama: a singer leans in to the microphone, piano, bass and drums listen and nod in time, the tape turns and the coffee steams. "
                       "#alabama #recordingstudio #pixelart"}
# the series' text pairs: dark for dawn, day and fog skies; light for sunset, dusk, night and lamplight
TEXT = ('#0A1744', '#520E2C')
TEXT_LIGHT = ('#FFF6E8', '#FFD98C')

pk.register_ramps({
    # night over lamps: ink (0-2), blue (3-6), the last light (8-10)
    'al_night': pk.make_ramp(['#0C1030', '#161E4A', '#273468', '#445286', '#7E7EA6', '#D2BEC0']),
    # foam and rings: mauve in shade, cream in the light
    'al_foam': pk.make_ramp(['#5A5682', '#8C82A6', '#C0AEBC', '#EACEC0', '#FFE8C8', '#FFF8E4']),
    'al_iron': pk.make_ramp(['#10122A', '#24263E', '#424458', '#6A6A74', '#A09A94', '#DACCB6']),
    'al_steel': pk.make_ramp(['#1C2640', '#3C4A62', '#66788A', '#96A4A8', '#C8CCC0', '#F4ECD6']),
    'al_brick': pk.make_ramp(['#281630', '#542838', '#8C403A', '#B86448', '#DE9A70', '#FAD2A8']),
    'al_timber': pk.make_ramp(['#241830', '#48303C', '#785040', '#AA7A50', '#DAAC74', '#FADCA8']),
    # polished piano wood
    'al_piano': pk.make_ramp(['#1A0E22', '#381A2A', '#64302A', '#96522E', '#CE8A4C', '#FFD494']),
    'al_brass': pk.make_ramp(['#3A2236', '#74482E', '#B07C2C', '#E2AC42', '#FFD97C', '#FFF6CE']),
    'al_burlap': pk.make_ramp(['#362838', '#645044', '#967A54', '#C2A472', '#E2CA9C', '#FAECCA']),
    'al_canvas': pk.make_ramp(['#4A4668', '#807A92', '#B8AAA8', '#E2D0B8', '#FAEBCE', '#FFFAE8']),
    # lamps and lit windows: rose (0-2), amber (4-6), bright (8-10)
    'al_lamp': pk.make_ramp(['#42223E', '#86423A', '#CE7C36', '#FAB44E', '#FFDC8E', '#FFF8DE']),
    # welders' and grinding sparks: ember (0-3), orange (4-6), white-gold (8-10)
    'al_spark': pk.make_ramp(['#401832', '#90302E', '#DC5C2C', '#FF9C3C', '#FFD878', '#FFFADC']),
    'al_paint_red': pk.make_ramp(['#3A1030', '#781C32', '#B83032', '#E45242', '#FB9270', '#FFD6BA']),
    'al_paint_green': pk.make_ramp(['#0E2A36', '#18543F', '#307E4C', '#62A85C', '#A8D088', '#E8F4CC']),
    'al_paint_cream': pk.make_ramp(['#4C4464', '#867A90', '#C0AE9E', '#EAD6B0', '#FDEECA', '#FFFBE8']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'al_skin': pk.make_ramp(['#32162E', '#683630', '#A4603C', '#D89662', '#F8C69A', '#FFEAD2']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), fair (6-8), grey white (9-10)
    'al_hair': pk.make_ramp(['#140E1E', '#2E1E28', '#583828', '#8A5C3A', '#C2945E', '#EEDAB4']),
    'al_denim': pk.make_ramp(['#181E3C', '#2C3C60', '#486088', '#748CA8', '#A8B8C0', '#E2E6DC']),
    'al_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'al_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'al_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'al_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
FINE = ('al_night', 'al_foam',)   # quarter steps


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




# ---- helpers of this picture

def limb(T, pts, w, name, step, lit=1.2, side=(-1, -1)):
    """An arm, a leg or a tube: a thick line through (x, row) points, `w` pixels across, lighter along the edge toward `side`."""
    d, u = np.full((N, N), 99.0), np.zeros((N, N))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = x1 - x0, y1 - y0
        q = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-9), 0, 1)
        ex, ey = XX - x0 - q * dx, YY - y0 - q * dy
        r = np.hypot(ex, ey)
        near = r < d
        d, u = np.where(near, r, d), np.where(near, (ex * side[0] + ey * side[1]) / (w / 2.0) / 1.41, u)
    on = d <= w / 2.0 + 0.05
    T.put(on, name, whole(step + lit * u, 2))
    return on


def cloth(T, pts, name, step, lit, seed, folds=0.8):
    """A shirt or trousers as one polygon: lighter toward the side `lit` (-1 left, 1 right), with a few soft folds."""
    on = poly(pts)
    xs = [p[0] for p in pts]
    u = (XX + 0.5 - (min(xs) + max(xs)) / 2) / max((max(xs) - min(xs)) / 2, 1)
    f = vn((XX + 0.5 * YY) / 2.4, YY / 5.0, 1.0, seed) - 0.5
    T.put(on, name, whole(step + 1.3 * lit * u + folds * 2 * f, 1))
    edge = on & ~shifted(on, -int(lit), 0)
    T.lift(edge, 0.8)
    return on


def ellipse(cx, cy, rx, ry):
    return ((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2 <= 1.0


# ---- the plan of each version

PLAN = {
    True: dict(floor=43, rug=49, lozenges=[(1, 53), (8, 57), (17, 54), (23, 58), (0, 60), (36, 55)], lights=[(3, 14, 26, 2.3), (36, 26, 24, 0.8)]),
    False: dict(floor=50, rug=54, lozenges=[(1, 57), (9, 60), (18, 58), (24, 61)], lights=[(3, 27, 20, 2.6), (34, 40, 26, 0.9)]),
}


# ---- the room

def room(art):
    P = PLAN[art]
    T = Tones()
    glow = 0 * XX
    for x, y, r, s in P['lights']:
        glow = np.maximum(glow, s * np.clip(1 - np.hypot(XX - x, (YY - y) * 0.9) / r, 0, 1) ** 1.1)
    # boards
    seam = np.isin(XX, [5, 12, 18, 25, 31, 38, 45, 51, 58])
    grain = vn(XX / 1.2, YY / 9.0, 1.0, 3) - 0.5
    T.put(YY >= 0, 'al_timber', whole(1.1 + 0.7 * grain + glow - 0.7 * seam, 2))
    if art:
        for x0, y0, x1, y1 in ((32, 3, 45, 34), (48, 3, 66, 34)):
            T.put(box(x0, y0, x1, y1), 'al_timber', whole(3.2 + 0.8 * glow, 2))
            weave = _hash(XX // 1, YY // 1, 7) - 0.5
            T.put(box(x0 + 1, y0 + 1, x1 - 1, y1 - 1), 'al_burlap', whole(0.6 + 0.8 * glow + 0.5 * weave + 0.25 * ((XX + YY) % 2), 2))
            T.put(box(x0 + 1, y0 + 1, x1 - 1, y0 + 1), 'al_burlap', 0.8)
    # floor and rug
    f = P['floor']
    t = np.clip((YY - f) / (63.0 - f), 0, 1)
    plank = np.floor((XX - 32) / (0.55 + 0.75 * t) / 7.0)
    T.put(YY >= f, 'al_timber', whole(2.2 + 1.0 * (_hash(plank, 0 * XX, 9) - 0.5) + 0.7 * t + 0.35 * glow, 2))
    # the rug under the band, seen flat: a dark red field, a blue-green border, unlike lozenges
    r = P['rug']
    on = (YY >= r) & (XX < 40 + 0.8 * (YY - r))
    T.put(on, 'al_cloth_red', whole(1.2 + 0.4 * t + 0.25 * glow, 2))
    for x, y in P['lozenges']:
        T.put(on & (np.abs(XX - x) / 4.0 + np.abs(YY - y) / 1.7 < 1.0), 'al_cloth_yellow', whole(1.9 + 0.2 * glow, 2))
        T.put(on & (np.abs(XX - x) <= 1) & (YY == y), 'al_cloth_teal', 1.8)
    T.put(on & (YY <= r + 1), 'al_cloth_teal', whole(1.4 + 0.15 * glow, 2))
    T.put(on & (YY == r), 'al_cloth_yellow', whole(1.8 + 0.2 * glow, 2))
    for x in range(0, 40 if art else 0):               # a cable, lying slack along the rug's edge
        T.dot(x, 62.2 + 0.9 * np.sin(x / 9.0), 'al_timber', 4.0)
    gap = np.clip(np.abs(XX - 46) - 1, 0, 4) / 4.0            # the skirting is lost in shade behind the microphone's stand, so that nothing crosses it
    T.put(YY == f - 2, 'al_timber', whole(1.8 + 1.2 * gap, 2))
    T.put(YY == f - 1, 'al_timber', whole(1.8 - 0.8 * gap, 2))
    if not art:                                    # a band of burlap behind the players, under a wooden rail
        on = box(0, 28, 63, 46)
        T.put(on, 'al_burlap', whole(1.0 + 0.8 * glow + 0.5 * (_hash(XX, YY, 7) - 0.5) + 0.25 * ((XX + YY) % 2), 2))
        T.put(box(0, 27, 63, 27), 'al_timber', whole(3.0 + 0.6 * glow, 2))
        T.put(on & (YY == 28), 'al_burlap', whole(0.6 + 0.5 * glow, 2))
        for x in (17, 47):
            T.put(on & (XX == x), 'al_timber', whole(2.8 + 0.6 * glow, 2))
    return T


def window(T, x0, y0, x1, y1):
    """A dark window with a blue night in it and one bare branch; a single bar across."""
    T.put(box(x0, y0, x1, y1), 'al_timber', 4.2)
    T.put(box(x0, y0, x1, y0), 'al_timber', 5.2)
    q = (YY - y0) / (y1 - y0)
    T.put(box(x0 + 1, y0 + 1, x1 - 1, y1 - 1), 'al_night', whole(3.0 + 2.6 * q, 4))
    ym = (y0 + y1) // 2 + 1
    for pts in ([(x1 - 1, ym - 1), (x1 - 4, ym - 3), (x0 + 4, y0 + 3), (x0 + 1, y0 + 2)], [(x1 - 5, ym - 4), (x1 - 4, y0 + 1)]):
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            for i in range(9):
                T.dot(ax + (bx - ax) * i / 8, ay + (by - ay) * i / 8, 'al_night', 0.6)
    T.put(box(x0, ym, x1, ym), 'al_timber', 4.2)
    T.put(box(x0 - 1, y1 + 1, x1 + 1, y1 + 1), 'al_timber', 6.0)


def lamp(T, x, top, foot):
    """A floor lamp with a rust-gold shade, lit."""
    T.put((XX == x) & (YY > top + 5) & (YY <= foot), 'al_brass', 2.6)
    for j in range(6):
        w = 2 + (j + 1) // 2
        on = box(x - w, top + j, x + w, top + j)
        T.put(on, 'al_lamp', whole(5.0 + 0.45 * j - 0.45 * np.abs(XX - x), 2))
    T.put(box(x - 5, top + 6, x + 5, top + 6), 'al_lamp', 8.4)


# ---- the people

SHUT = {'piano': (8, 9, 10, 11, 24, 25, 26, 27), 'bass': (12, 13, 14, 15, 28, 29), 'drums': (4, 5, 20, 21)}      # the poses in which each of them listens with closed eyes


def listening(rows, who, p):
    return [r.replace('e', 'c') for r in rows] if p in SHUT[who] else rows


SKIN_P = dict(s=('al_skin', 3.4), m=('al_skin', 2.6), S=('al_skin', 1.7), n=('al_skin', 4.4), e=('al_hair', 0.0), o=('al_skin', 1.6), q=('al_skin', 2.4), c=('al_skin', 0.6), w=('al_canvas', 6),
              g=('al_canvas', 2.6), G=('al_canvas', 4.4), H=('al_canvas', 5.6))
PIANIST = ['...gGGG....',
           '..gGGGGHG..',
           '.gGGGGGHHn.',
           '.ggGGGsssn.',
           '.gggmssssn.',
           '.ggSmssesn.',
           '.gmSmsssssn',
           '..mmmqssss.',
           '...mmsoon..',
           '...Smssss..',
           '....Smm....']
SKIN_S = dict(s=('al_skin', 5.4), m=('al_skin', 4.4), S=('al_skin', 3.2), n=('al_skin', 6.4), e=('al_hair', 0.0), l=('al_hair', 0.4), o=('al_skin', 0.8), q=('al_skin', 3.0),
              h=('al_hair', 0.7), H=('al_hair', 2.6), k=('al_steel', 4.6), K=('al_cloth_red', 6.0), J=('al_cloth_red', 4.2))
SINGER = {'sing': ['......hhh..',
                   '....hhhhHh.',
                   '..hhHhhhhh.',
                   '.hhHhhkkhh.',
                   '.sshhhhkkh.',
                   '.ssshhhkkh.',
                   '.sssmhJKKK.',
                   '.sllmmJKKK.',
                   'nsssmmJKKK.',
                   '.ssssmmKK..',
                   '.oosmmmSh..',
                   '..sssmmS...',
                   '..ssmmS....',
                   '....mmS....',
                   '....mmS....'],
          'hum': {10: '.sssmmmSh..', 11: '.qqssmmS...'},
          'look': {7: '.sesmmJKKK.', 10: '.sssqmmSh..', 11: '.sqqmmmS...'}}


SKIN_B = dict(s=('al_skin', 7.2), m=('al_skin', 6.0), S=('al_skin', 4.8), n=('al_skin', 8.0), e=('al_hair', 0.4), o=('al_skin', 3.4), c=('al_skin', 3.4), h=('al_hair', 1.0), H=('al_hair', 2.6), b=('al_hair', 2.0), k=('al_hair', 4.4))
BASSIST = ['..hhhhh..',
           '.hhHHhhh.',
           'hhHhhhhh.',
           'hhhsssss.',
           'hhmsesse.',
           'hSmsssnn.',
           '.mmsssss.',
           '.bbbbbbb.',
           '.bbmoobb.',
           '..bbbbb..',
           '...SS....']
SKIN_D = dict(s=('al_skin', 8.4), m=('al_skin', 7.0), S=('al_skin', 5.6), n=('al_skin', 8.4), e=('al_hair', 0.6), o=('al_skin', 5.0), q=('al_skin', 6.4), c=('al_skin', 4.4), h=('al_brick', 4.0), H=('al_brick', 5.6), d=('al_brick', 2.8))
DRUMMER = ['...hhhd...',
           '.hhHHhhd..',
           'hhHHhhhhd.',
           'hhshhhhhd.',
           'hsssssmhd.',
           'hsessemSdd',
           'hsssssmmdd',
           'nsssqmmhdd',
           '.soosm.hdd',
           'h.sssm.hd.',
           'hh..mSShd.']


def cup(T, x, foot, name='al_paint_cream', wide=4):
    """A plain coffee cup, its handle on the right."""
    T.put(box(x, foot - 3, x + wide - 1, foot), name, whole(7.6 - 1.1 * (XX - x), 2))
    T.put(box(x, foot - 3, x + wide - 1, foot - 3), 'al_piano', 2.4)
    T.dot(x, foot - 3, name, 8.0)
    T.dot(x + wide, foot - 2, name, 4.6)
    T.dot(x + wide, foot - 1, name, 4.0)


def steam(im, x, foot, p, high=8):
    """One thin wisp of steam off the hot cup, always there, swaying and thinning out as it climbs."""
    for j in range(high):
        q = x + 1.1 * np.sin(2 * np.pi * (p / BEATS * 2 - j / 9.0)) * min(1, (j + 1) / 3) + 0.2 * j
        w = np.clip(1.25 - np.abs(XX - q), 0, 1) * (YY == foot - j) * (0.62 - 0.45 * j / high)
        w = np.round(w * 6)[..., None] / 6
        im[:] = im * (1 - w) + colours('al_foam', np.full((N, N), 6.0)) * w


def piano(T, art, p):
    """An upright seen from its near end and a little from the front: the keys run away from us, the end panel is square to us."""
    x0, x1, xf = 24, 34, 14                       # the near front edge, the back edge, the far front edge
    top, rise, keys, foot = 34, 6, 47, 60
    T.put(poly([(x0, top), (x1 + 1, top), (x1 - 8, top - rise), (xf, top - rise)]), 'al_piano', whole(6.0 - 0.10 * (XX - xf), 2))
    T.put(poly([(xf, top - rise), (x0, top), (x0, foot + 1), (xf, foot - 8)]), 'al_piano', whole(2.4 + 0.12 * (XX - xf), 2))
    T.put(poly([(xf + 1, top - rise + 3), (x0 - 2, top + 3), (x0 - 2, keys - 5), (xf + 1, keys - 11)]), 'al_piano', whole(4.0 + 0.1 * (XX - xf), 2))   # the panel over the keys
    T.put(box(x0, top, x1, foot), 'al_piano', whole(3.8 - 0.05 * (YY - top) + 0.7 * (vn(XX / 1.3, YY / 9, 1.0, 5) - 0.5), 2))
    T.put(box(x0, top, x1, top), 'al_piano', 7.4)
    T.put(box(x0, top + 1, x0, foot), 'al_piano', 5.6)
    T.put(box(x0 + 3, top + 4, x1 - 2, foot - 5), 'al_piano', whole(3.0 - 0.04 * (YY - top) + 0.7 * (vn(XX / 1.3, YY / 9, 1.0, 6) - 0.5), 2))
    T.put(box(x0 + 3, foot - 5, x1 - 2, foot - 5), 'al_piano', 4.8)
    # the keys: each lies level in the picture, the next one a row further off and a little to the left
    for j in range(9):
        y = keys - 1 - j
        a = x0 - 8 - round(j * 1.15)
        T.put(box(a, y, a + 7, y), 'al_paint_cream', 7.0 - 0.15 * j)
        if j in (1, 3, 6, 8):
            T.put(box(a + 3, y, a + 7, y), 'al_iron', 0.8)
    T.put(box(x0 - 8, keys, x0 - 1, keys), 'al_piano', 6.4)
    T.put(box(x0 - 8, keys + 1, x0 - 1, keys + 2), 'al_piano', 4.2)
    T.put(box(x0 - 7, keys + 3, x0 - 6, foot), 'al_piano', 3.6)
    T.put(box(x0 - 9, foot, x0 - 5, foot), 'al_piano', 4.6)


HANDS = [((0, 0), (0, 0)), ((1, -1), (0, 0)), ((0, 0), (-1, -1)), ((-1, 0), (0, 0))]      # where the near and the far hand stand on the keys


def pianist(T, art, p):
    a, b = HANDS[p % 4]
    # stool, legs
    T.put(box(2, 49, 13, 50), 'al_cloth_red', 2.8)
    T.put(box(4, 51, 5, 61), 'al_iron', 2.0)
    limb(T, [(8, 47), (14, 48.5), (14, 58)], 3.4, 'al_denim', 2.2, 0.9, (1, -1))
    T.put(box(12, 60, 17, 61), 'al_iron', 1.4)
    limb(T, [(9, 36), (13, 41), (15 + b[0], 40 + b[1])], 2.4, 'al_cloth_yellow', 3.0, 0.8, (1, -1))
    T.put(box(16 + b[0], 39 + b[1], 18 + b[0], 40 + b[1]), 'al_skin', 3.6)
    cloth(T, [(4, 33.5), (8, 33), (11, 35), (12.6, 49), (2, 49), (2, 38)], 'al_cloth_yellow', 3.0, 1, 11)
    limb(T, [(6, 37), (7.4, 43.6), (14 + a[0], 43.6 + a[1])], 3.0, 'al_cloth_yellow', 4.2, 1.0, (0.4, -1.3))
    T.put(box(16 + a[0], 43 + a[1], 19 + a[0], 44 + a[1]), 'al_skin', 3.6)
    T.put(box(18 + a[0], 45 + a[1], 19 + a[0], 45 + a[1]), 'al_skin', 2.4)
    T.sprite(listening(PIANIST, 'piano', p), 3, 33 + (p % 4 < 2), SKIN_P)


BASS = ['.....ll........',
        '....lccl.......',
        '....lcccl......',
        '....lcccccc.l..',
        '...lcccccccccd.',
        '..lccccccccccc.',
        '..lcccccppcccd.',
        '..lccccwppcccd.',
        '..lcccccccccd..',
        '..dcccccccdd...']
BASS_INK = dict(l=('al_cloth_red', 6.4), c=('al_cloth_red', 4.4), d=('al_cloth_red', 2.8), p=('al_iron', 1.4), w=('al_iron', 1.4))


def bassist(T, art, p):
    nod = int(p % 4 in (1, 2))
    h = int(p % 4 in (1, 2))
    cloth(T, [(22, 15), (29, 15), (32, 18), (32, 34), (19, 34), (19, 18)], 'al_denim', 3.0, 1, 17)
    # the bass: an invented body with two unlike horns, a pale neck rising steeply to the right
    T.sprite(BASS, 16, 28, BASS_INK)
    limb(T, [(26.4, 21.2), (36, 7.6)], 1.5, 'al_timber', 6.2, 0.6)
    T.put(box(36, 4, 37, 7), 'al_piano', 5.0)
    for x, y in ((35, 5), (38, 6), (38, 4)):
        T.dot(x, y, 'al_brass', 5.6)
    limb(T, [(34, 19.4), (33.6, 13)], 2.2, 'al_skin', 6.0, 0.8)
    limb(T, [(31, 17.6), (34, 20)], 2.8, 'al_denim', 3.8, 0.9)
    T.put(box(32, 11 + h, 34, 13 + h), 'al_skin', 6.4)
    T.dot(31, 12 + h, 'al_skin', 5.0)
    limb(T, [(20.0, 17.6), (17.6, 22.4), (20.4, 24.4)], 2.4, 'al_denim', 4.2, 1.0)
    T.put(box(21, 24, 23, 25 + h), 'al_skin', 6.0)
    T.dot(24, 25 + h, 'al_skin', 5.0)
    T.dot(23, 26 + h, 'al_skin', 5.0)
    T.sprite(listening(BASSIST, 'bass', p), 21, 15 + nod, SKIN_B)


def drum(T, x0, x1, top, deep, name):
    """A shallow drum seen from a little above: a pale head, a bright hoop, a coloured shell."""
    cx, rx = (x0 + x1) / 2, (x1 - x0) / 2 + 0.3
    T.put(box(x0, top, x1, top + deep), name, whole(3.8 - 0.30 * (XX - x0), 2))
    T.put(box(x0, top + deep, x1, top + deep), 'al_steel', whole(5.0 - 0.3 * (XX - x0), 2))
    T.put(ellipse(cx, top, rx, 1.4), 'al_steel', 6.0)
    T.put(ellipse(cx, top, rx - 0.8, 0.8), 'al_canvas', 5.6)


def drummer(T, art, p):
    nod = int(p % 4 < 2)
    hit = p % 4 in (2, 3)
    cloth(T, [(38, 26), (43, 26), (46, 29), (46, 42), (36, 42), (35, 30)], 'al_cloth_plum', 4.0, -1, 13)
    on = ellipse(43, 46, 6.6, 7.4)
    T.put(on, 'al_timber', 6.0)
    T.put(ellipse(43, 46, 5.4, 6.2), 'al_canvas', whole(1.8 - 0.12 * (XX - 40) - 0.1 * (YY - 41), 2))
    T.put(ellipse(41, 43, 1.6, 1.6), 'al_canvas', 1.0)
    drum(T, 38, 45, 37, 2, 'al_paint_green')
    # the ride, low at the piano's corner, tilted
    T.put(box(35, 36, 35, 50), 'al_steel', 3.0)
    for i, x in enumerate(range(34, 40)):
        T.dot(x, 33 + (i > 2), 'al_brass', 7.0 - 0.6 * i)
        T.dot(x, 34 + (i > 2), 'al_brass', 3.6)
    T.sprite(listening(DRUMMER, 'drums', p), 35, 25 + nod, SKIN_D)
    # sticks and hands: the left falls on the second and fourth beats, the right keeps the ride
    y = 0 if hit else -2
    for i in range(5):
        T.dot(41 - i * 0.7, 35 + y + (i * 0.35 if hit else -i * 0.2), 'al_timber', 7.4)
    limb(T, [(44.4, 30), (45, 34), (43, 35 + y)], 2.2, 'al_cloth_plum', 4.8, 0.8)
    T.put(box(41, 34 + y, 42, 35 + y), 'al_skin', 8.0)
    z = 0 if p % 2 == 0 else -1
    limb(T, [(37, 29), (36, 32)], 2.2, 'al_cloth_plum', 5.0, 0.8)
    T.put(box(35, 31 + z, 36, 32 + z), 'al_skin', 8.0)


LEAN = [2] * 10 + [1] * 2 + [0] * 16 + [1] * 2 + [2] * 2
# the near hand: at the headphone, on its way, on the cup at the machine, lifting it, at the chin
ARM = ['phone'] * 12 + ['half'] * 2 + ['cup'] * 2 + ['lift'] * 2 + ['sip'] * 4 + ['lift'] * 2 + ['cup'] * 2 + ['half'] * 1 + ['phone'] * 5
ARMS = {'phone': [(60, 26), (62.4, 30.5), (60, 21)], 'half': [(60, 26), (61, 34), (56, 30)], 'cup': [(60, 26), (61, 34), (57, 41)], 'lift': [(60, 26), (61, 34), (55, 34)], 'sip': [(60, 26), (60, 33), (54, 27)]}
CUP = {'lift': (52, 34), 'sip': (51, 26)}


def singer(T, art, p):
    x = -LEAN[p]
    nod = int(p % 4 in (1, 2))
    face = ('sing' if p % 4 in (0, 1) else 'hum') if p < 10 or p > 30 else 'look' if LEAN[p] < 2 else 'hum'
    x2 = x * 0.5
    cloth(T, [(53 + x, 23), (59 + x2, 23), (62, 26), (61, 33), (62, 39), (52, 39), (53, 33), (51.5 + x2, 27)], 'al_cloth_teal', 2.9, -1, 19)
    cloth(T, [(52, 39), (62, 39), (63, 50), (51, 50)], 'al_denim', 1.8, -1, 23)
    rows = list(SINGER['sing'])
    if face != 'sing':
        for j, r in SINGER[face].items():
            rows[j] = r
    T.sprite(rows, 51 + x, 23 + nod * (LEAN[p] < 2), SKIN_S)
    (ax, ay), (bx, by), (cx, cy) = ARMS[ARM[p]]
    if ARM[p] == 'phone':
        cx += x
    if ARM[p] in CUP:
        q, r = CUP[ARM[p]]
        cup(T, q, r, 'al_paint_red')
    limb(T, [(bx, by), (cx, cy)], 2.4, 'al_skin', 4.4, 0.8)
    limb(T, [(ax, ay), (bx, by)], 3.0, 'al_cloth_teal', 4.0, 0.9)
    T.put(box(cx - 1, cy - 1, cx, cy + 1), 'al_skin', 5.6)
    if ARM[p] == 'phone':
        T.put(box(cx - 1, cy - 3, cx, cy - 2), 'al_skin', 5.6)
        T.dot(cx - 2, cy - 1, 'al_skin', 5.0)


MIC = ['.wgd.', 'wgwgd', 'gwgdg', 'wgwgd', 'gwgdg', 'bbbbB', 'sssSS', 'sssSS', '.sSS.']
MIC_INK = dict(w=('al_steel', 8.0), g=('al_steel', 6.4), d=('al_steel', 4.8), b=('al_brass', 6.0), B=('al_brass', 4.4), s=('al_steel', 5.0), S=('al_steel', 3.4))


def microphone(T, low, foot, rows):
    """The large microphone on its stand: a round mesh top, a band, a plain body; the pole meets nothing level."""
    T.put((XX == 46) & (YY > low) & (YY < foot), 'al_iron', 4.6)
    T.sprite(rows, 44, low, MIC_INK)


def reel(im, cx, cy, rx, ry, full, turn, wide):
    """A tape reel lying on the deck: a metal rim, three broad arms at unlike angles, brown tape in the openings as far out as it is wound. Drawn at four times the size and averaged, so that it turns without crawling."""
    q = 4
    g = (np.arange(N * q) + 0.5) / q - 0.5
    X, Y = np.meshgrid(g, g)
    u, v = (X - cx) / rx, (Y - cy) / ry
    r, th = np.hypot(u, v), np.arctan2(v, u)
    step = 6.4 - 1.4 * u - 0.8 * v
    col = colours('al_steel', step)
    a = (th - turn) % (2 * np.pi)
    arm = np.minimum.reduce([np.abs(np.angle(np.exp(1j * (a - c)))) * r for c in (0.0, 2.45, 4.0)]) < wide       # three broad arms at unlike angles
    hole = (r > 0.34) & (r < 0.84) & ~arm
    col[hole] = colours('al_iron', np.full(X.shape, 1.6))[hole]
    tape = hole & (r < full)
    col[tape] = colours('al_piano', 3.6 + 0 * X - 0.8 * u)[tape]
    on = (r <= 1.0).astype(float)
    a = on.reshape(N, q, N, q).mean((1, 3))[..., None]
    c = (col * on[..., None]).reshape(N, q, N, q, 3).mean((1, 3)) / np.maximum(a, 1e-6)
    low = ellipse(cx, cy + 1.2, rx, ry) & (a[..., 0] < 0.5)
    im[low] = colours('al_steel', np.full((N, N), 0.8))[low]
    im[:] = np.where(a > 0.4, c, im)


LEVEL = [7, 6, 5, 5, 6, 5, 4, 5]          # how many of the lamps are lit through one bar


def machine(T, p, top, front, low):
    """The tape machine near us: a steel deck seen from above, a wooden front with two rows of little lamps that swell with the music, and knobs."""
    T.put(poly([(35, front), (64, front), (64, top), (40, top)]), 'al_steel', whole(2.0 + 0.04 * (front - YY), 2))
    T.put(box(40, top, 63, top), 'al_steel', 3.4)
    T.put(box(35, front, 63, front), 'al_steel', 5.0)
    T.put(box(35, front + 1, 63, low), 'al_timber', whole(3.6 - 0.2 * (YY - front) + 0.6 * (vn(XX / 6, YY, 1.0, 8) - 0.5), 2))
    T.put(box(38, front + 1, 47, low), 'al_iron', 1.4)
    for j, (y, up) in enumerate(((front + 2, 0), (front + 4, 3))):
        n = LEVEL[(p + up) % 8] - j
        for i in range(8 if y <= 63 else 0):
            T.dot(39 + i, y, 'al_lamp' if i < 6 else 'al_spark', (6.0 if i < 6 else 4.0) if i < n else 1.6)
    for x, st in ((52, 5.0), (55, 4.0), (60, 5.0)):
        T.put(box(x, front + 2, x + 1, min(front + 3, 63)), 'al_iron', 1.6)
        T.dot(x, front + 2, 'al_steel', st)
    T.put(box(47, front - 3, 53, front - 2), 'al_steel', 4.4)            # the head block between the reels
    T.put(box(47, front - 1, 53, front - 1), 'al_steel', 0.8)


# ---- the same people, smaller, for the face

PIANIST_F = ['..ggGG...',
             '.gGGGGHs.',
             'ggGGGssn.',
             'gggmsssn.',
             'gmSmssen.',
             '.mSmssssn',
             '..mmsqon.',
             '..Smsss..',
             '...Smm...']
BASSIST_F = ['.hhhhh..',
             'hhHhhhh.',
             'hhhssss.',
             'hhsesse.',
             'hSmssnn.',
             '.bbssbb.',
             '.bbmobb.',
             '..bbbb..']
DRUMMER_F = ['..hhhd..',
             '.hHHhhd.',
             'hhHhhhhd',
             'hsshshhd',
             'hesssehd'[:1] + 'sessehd',
             'nsssqmhd',
             '.soosmdd',
             'h.ssm.hd',
             'h..mS.d.']
SINGER_F = {'sing': ['.....hhh.',
                     '...hhhHh.',
                     '.hhHhkhh.',
                     '.shhhkkh.',
                     '.ssshJKK.',
                     '.sllmJKK.',
                     'nsssmJKK.',
                     '.oosmmK..',
                     '.qssmS...',
                     '..smmS...',
                     '...mmS...'],
            'hum': {7: '.sssmmK..', 8: '.qqsmS...'},
            'look': {5: '.sesmJKK.', 7: '.ssqmmK..', 8: '.qqsmS...'}}


def piano_f(T, p):
    x0, x1, xf = 24, 34, 15
    top, rise, keys, foot = 46, 4, 54, 62
    T.put(poly([(x0, top), (x1 + 1, top), (x1 - 8, top - rise), (xf, top - rise)]), 'al_piano', whole(5.8 - 0.08 * (XX - xf), 2))
    T.put(poly([(xf, top - rise), (x0, top), (x0, foot + 1), (xf, foot - 5)]), 'al_piano', whole(2.6 + 0.12 * (XX - xf), 2))
    T.put(box(x0, top, x1, foot), 'al_piano', whole(3.6 - 0.06 * (YY - top) + 0.7 * (vn(XX / 1.3, YY / 9, 1.0, 5) - 0.5), 2))
    T.put(box(x0, top, x1, top), 'al_piano', 7.2)
    T.put(box(x0, top + 1, x0, foot), 'al_piano', 5.4)
    T.put(box(x0 + 3, top + 3, x1 - 2, foot - 3), 'al_piano', 2.6)
    T.put(box(x0 + 3, foot - 3, x1 - 2, foot - 3), 'al_piano', 4.6)
    for j in range(6):
        y = keys - 1 - j
        a = x0 - 7 - round(j * 1.3)
        T.put(box(a, y, a + 6, y), 'al_paint_cream', 6.6 - 0.15 * j)
        if j in (1, 3, 5):
            T.put(box(a + 3, y, a + 6, y), 'al_iron', 0.8)
    T.put(box(x0 - 7, keys, x0 - 1, keys), 'al_piano', 6.0)
    T.put(box(x0 - 7, keys + 1, x0 - 1, keys + 1), 'al_piano', 4.0)
    T.put(box(x0 - 6, keys + 2, x0 - 5, foot), 'al_piano', 3.4)


def pianist_f(T, p):
    a, b = HANDS[p % 4]
    T.put(box(3, 56, 12, 56), 'al_cloth_red', 2.8)
    T.put(box(4, 57, 5, 63), 'al_iron', 1.8)
    limb(T, [(8, 54.6), (13, 55.6), (13, 62)], 2.8, 'al_denim', 2.2, 0.9, (1, -1))
    T.put(box(12, 62, 16, 63), 'al_iron', 1.4)
    limb(T, [(9, 47), (12, 50), (14 + b[0], 49.6 + b[1])], 2.0, 'al_cloth_yellow', 2.8, 0.8, (1, -1))
    T.put(box(15 + b[0], 49 + b[1], 17 + b[0], 49 + b[1]), 'al_skin', 3.4)
    cloth(T, [(4, 45), (8, 44.6), (10.5, 46.6), (11.6, 56), (3, 56), (2.6, 48.6)], 'al_cloth_yellow', 3.4, 1, 11)
    limb(T, [(6, 48), (7.4, 52), (14 + a[0], 51.8 + a[1])], 2.4, 'al_cloth_yellow', 4.2, 1.0, (0.4, -1.3))
    T.put(box(15 + a[0], 51 + a[1], 18 + a[0], 52 + a[1]), 'al_skin', 3.6)
    T.sprite(listening(PIANIST_F, 'piano', p), 3, 44 + (p % 4 < 2), SKIN_P)


def bassist_f(T, p):
    h = int(p % 4 in (1, 2))
    cloth(T, [(22, 36), (28, 36), (31, 38), (31, 48), (19, 48), (19, 38)], 'al_denim', 3.0, 1, 17)
    T.sprite([r[2:] for r in BASS[2:]], 17, 44, BASS_INK)
    limb(T, [(26, 37.6), (35, 27)], 1.4, 'al_timber', 6.0, 0.6)
    T.put(box(35, 25, 36, 27), 'al_piano', 5.0)
    limb(T, [(33, 37), (33, 32)], 2.0, 'al_skin', 6.0, 0.8)
    limb(T, [(30, 37), (33, 38)], 2.2, 'al_denim', 3.8, 0.9)
    T.put(box(31, 30 + h, 33, 31 + h), 'al_skin', 6.4)
    limb(T, [(20, 38.4), (18.4, 41), (21, 42)], 2.0, 'al_denim', 4.0, 1.0)
    T.put(box(22, 41 + h, 24, 42 + h), 'al_skin', 6.2)
    T.sprite(listening(BASSIST_F, 'bass', p), 21, 35 + h, SKIN_B)


def drummer_f(T, p):
    nod = int(p % 4 < 2)
    hit = p % 4 in (2, 3)
    cloth(T, [(38, 42), (42, 42), (45, 44), (45, 52), (36, 52), (36, 44)], 'al_cloth_plum', 4.0, -1, 13)
    on = ellipse(43, 54, 5.6, 5.0)
    T.put(on, 'al_timber', 5.4)
    T.put(ellipse(43, 54, 4.4, 3.8), 'al_canvas', whole(2.0 - 0.12 * (XX - 40), 2))
    drum(T, 38, 45, 48, 2, 'al_paint_green')
    for i, x in enumerate(range(34, 39)):
        T.dot(x, 45 + (i > 1), 'al_brass', 7.0 - 0.6 * i)
    T.sprite(listening(DRUMMER_F, 'drums', p), 35, 41 + nod, SKIN_D)
    y = 0 if hit else -1
    for i in range(4):
        T.dot(41 - i, 47 + y, 'al_timber', 7.4)
    limb(T, [(44, 44), (44.6, 46), (43, 46 + y)], 2.0, 'al_cloth_plum', 4.8, 0.8)
    T.put(box(41, 46 + y, 42, 47 + y), 'al_skin', 8.0)
    z = 0 if p % 2 == 0 else -1
    T.put(box(35, 44 + z, 36, 44 + z), 'al_skin', 8.0)


ARMS_F = {'phone': [(58, 42), (60.6, 44.4), (58.6, 37.2)], 'half': [(58, 42), (59.6, 47), (55, 45)], 'cup': [(58, 42), (59.6, 47), (57, 50)], 'lift': [(58, 42), (59.6, 47), (55, 46)], 'sip': [(58, 42), (59, 46), (54, 42)]}
CUP_F = {'lift': (52, 46), 'sip': (51, 42)}


def singer_f(T, p):
    x = -LEAN[p]
    nod = int(p % 4 in (1, 2))
    face = ('sing' if p % 4 in (0, 1) else 'hum') if p < 10 or p > 30 else 'look' if LEAN[p] < 2 else 'hum'
    x2 = x * 0.5
    cloth(T, [(53 + x, 39), (57 + x2, 39), (60, 41.4), (59, 46), (60, 50), (52, 50), (52.6, 46), (51.6 + x2, 42)], 'al_cloth_teal', 3.4, -1, 19)
    cloth(T, [(52, 50), (60, 50), (61, 56), (51, 56)], 'al_denim', 1.8, -1, 23)
    rows = list(SINGER_F['sing'])
    if face != 'sing':
        for j, r in SINGER_F[face].items():
            rows[j] = r
    T.sprite(rows, 51 + x, 39 + nod * (LEAN[p] < 2), SKIN_S)
    (ax, ay), (bx, by), (cx, cy) = ARMS_F[ARM[p]]
    if ARM[p] == 'phone':
        cx += x
    if ARM[p] in CUP_F:
        cup(T, *CUP_F[ARM[p]], 'al_paint_red', 3)
    limb(T, [(bx, by), (cx, cy)], 2.0, 'al_skin', 4.4, 0.8)
    limb(T, [(ax, ay), (bx, by)], 2.4, 'al_cloth_teal', 4.0, 0.9)
    T.put(box(cx - 1, cy - 1, cx, cy), 'al_skin', 5.6)
    if ARM[p] == 'phone':
        T.put(box(cx, cy - 2, cx, cy - 1), 'al_skin', 5.6)


def scene(p, art):
    T = room(art)
    a = 2 * np.pi * p / BEATS
    if art:
        window(T, 9, 1, 18, 13)
        lamp(T, 3, 7, 60)
        drummer(T, art, p)
        bassist(T, art, p)
        piano(T, art, p)
        cup(T, 30, 33)
        pianist(T, art, p)
        singer(T, art, p)
        microphone(T, 24, 50, MIC)
        machine(T, p, 45, 58, 63)
    else:
        window(T, 55, 5, 62, 17)
        lamp(T, 3, 20, 62)
        drummer_f(T, p)
        bassist_f(T, p)
        piano_f(T, p)
        cup(T, 30, 45, wide=3)
        pianist_f(T, p)
        singer_f(T, p)
        microphone(T, 40, 55, MIC[:3] + MIC[5:7] + MIC[8:])
        machine(T, p, 51, 60, 63)
    im = np.zeros((N, N, 3))
    T.lay(im)
    steam(im, *(31.0, 29) if art else (31.0, 41), p, 8 if art else 7)
    if art:
        reel(im, 43.2, 51.8, 6.8, 4.9, 0.86, a, 0.17)
        reel(im, 56.0, 51.0, 5.4, 3.8, 0.55, 2 * a + 1, 0.19)
    else:
        reel(im, 43.0, 55.2, 6.2, 3.4, 0.86, a, 0.17)
        reel(im, 55.5, 55.2, 4.9, 2.9, 0.55, 2 * a + 1, 0.19)
    T = Tones()
    if ARM[p] not in CUP:
        cup(T, 59, 46 if art else 52, 'al_paint_red', 4 if art else 3)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'session')


if __name__ == '__main__':
    skies = {'boards': [(y, pk.shade('al_timber', s)) for y, s in ((0, 0.8), (14, 1.5), (27, 2.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
