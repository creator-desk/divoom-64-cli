"""dulcimer-maker: in a workshop in Mountain View, Arkansas, a maker planes a long mountain dulcimer at the bench, others hang on the wall, copper oaks fill the window and a wren sits on its sill, on a 64x64 LED panel.

The picture. We stand across a heavy bench from the maker, who wears a chambray shirt with rolled sleeves and a green canvas apron. On the bench lies a dulcimer in honey-coloured maple: a slim hourglass
body, a walnut fretboard raised along its whole length, four short slanting sound holes, pegs and a scrolled head at the right. Two more hang by their heads from a rail: one finished in dark red wood, one still
in the white with only the line of its fretboard marked. A saw, two chisels and a mallet hang on the plank wall, boards of walnut, cherry and maple dry under the bench with the rings of their end grain
showing, and curls of shaving lie on the floor. Low sun comes in through the window on the left and falls across the planks; a lamp hangs over the bench.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Both hands push the plane along the far rim of the body, trimming the edge that stands proud of the sides, and a shaving
curls up out of it beside the hand, longer and longer, never more than 6 px across. At the end of the stroke it breaks off, tumbles over the end of the bench and drops among the curls on the floor. One hand draws the plane back; the maker leans in and
blows the dust away toward the window, plucks a string and listens with closed eyes while it shivers. Motes hang in the light and fade, the wren lifts its bill, and the hand goes back to the plane.

The loop closes without a jump: the shaving is grown from nothing in every stroke, falls past the loose curls and out past the panel's lower edge, so the floor never fills; the dust and the motes have
faded before the next stroke begins; the string is still again; and the plane, the hands and the maker are back where the stroke starts.

The face. The shaded upper planks hold the clock and date in the light pair; the window and the hanging dulcimers stand at its two sides, and nothing moves above row 29. The lamp is on an arm from the wall there.

Scale. Art: the maker 1.7 m tall, seen from the bench up, about 30 px a metre: 27 rows from hair to bench. The dulcimer 0.9 m long and 0.19 m wide, nearer to us: 40 px with its head and 11 rows, its bench
tipped toward us so that the outline shows. The hanging ones, on the wall behind, 24 rows. The wren, 0.13 m, is drawn 8 px, about twice its true size, so that its eyebrow and cocked tail read.

From the opener (`hawksbill_crag.py`): the ar_* ramps, the light text pair, `Tones` and the painting helpers. New here: `dulcimer`, `string`, `hanging`, `GROW` and `CURLS` (the shavings), `turned`, `limb`,
`elbow` and `arm` (arms bent to reach a hand's place), `HEADS`, `window`, `view`, `boards`, `lamp`, `WREN`, `dust`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dulcimer-maker'
FRAMES, SPEED = 48, 200
META = {"title": "The Dulcimer Maker", "category": "creative",
        "description": "A workshop in Mountain View, Arkansas: a maker planes a long mountain dulcimer at the bench, blows off the dust and plucks a string, with copper oaks and a wren at the window. "
                       "#arkansas #dulcimer #pixelart"}
# the series' light text pair: here it stands on a shaded plank wall
TEXT_LIGHT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    # the series' ramps, from its opener
    'ar_day': pk.make_ramp(['#33527A', '#5880A6', '#86AAC6', '#B6CBD2', '#E8DCC0', '#FFF1D2']),
    'ar_oak': pk.make_ramp(['#26203C', '#4E2E40', '#883F34', '#C0652F', '#EA9C48', '#FFDC92']),
    'ar_hickory': pk.make_ramp(['#2A2440', '#5C3E48', '#A06C38', '#D2A038', '#F2CC64', '#FFF0B4']),
    'ar_far': pk.make_ramp(['#3E5074', '#5F7494', '#8A93A4', '#B89C90', '#DEB68E', '#F8DEB4']),
    'ar_pine': pk.make_ramp(['#0E1C2A', '#183440', '#2A5048', '#4A6E4A', '#829258', '#C6C286']),
    'ar_bark': pk.make_ramp(['#191524', '#322A36', '#544642', '#7E6854', '#B0946E', '#E6CC9C']),
    'ar_leaf': pk.make_ramp(['#2C1C2A', '#5C3230', '#965030', '#CE8038', '#F0B45C', '#FFE6A6']),
    'ar_wood': pk.make_ramp(['#1A1622', '#382C32', '#5E4A40', '#8C6E50', '#BE9C6E', '#ECD4A2']),
    'ar_maple': pk.make_ramp(['#3A2028', '#743E2A', '#B06C34', '#DEA050', '#F6CE84', '#FFF0C8']),
    'ar_iron': pk.make_ramp(['#0C0E18', '#1E222E', '#363C46', '#585E64', '#8C8A82', '#CEC2A4']),
    'ar_lamp': pk.make_ramp(['#38202E', '#80442E', '#CC7C30', '#FAB648', '#FFDE8E', '#FFF8E0']),
    'ar_white': pk.make_ramp(['#38425E', '#6A7896', '#9EA8BA', '#CED0CE', '#F0E8D6', '#FFFAEC']),
    'ar_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'ar_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'ar_paint_blue': pk.make_ramp(['#162040', '#28426C', '#446C98', '#7498B4', '#AEC6CE', '#E8EEE4']),
    'ar_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'ar_hay': pk.make_ramp(['#30304A', '#625650', '#987C50', '#C8A45C', '#E8CC86', '#FFF0C0']),
    'ar_hawk': pk.make_ramp(['#181220', '#38262C', '#6C4632', '#A66E42', '#DCA668', '#FCE6B8']),
    'ar_brick': pk.make_ramp(['#28182C', '#542C3A', '#86463E', '#B26C50', '#D89C76', '#F6D2AC']),
})
FINE = ('ar_day', 'ar_far')               # quarter steps; the others in half steps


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


# ---- the plan of each version: rows and columns

PLAN = {
    True: dict(window=(1, 3, 21, 31), bench=(14, 39, 54), dul=(17, 46.5), maker=(35, 12), hang=[(50, 5, 'walnut'), (59, 3, 'white')], rail=(45, 63, 2), lamp=(40, 0, 6), wren=(6, 30),
               saw=(25, 3), chisels=(53, 33), floor=52, heap=(0, 62)),
    False: dict(window=(-6, 3, 12, 36), bench=(13, 50, 62), dul=(17, 55.0), maker=(35, 29), hang=[(51, 3, 'walnut'), (59, 2, 'white')], rail=(47, 63, 1), lamp=None, wren=(3, 35),
                saw=None, chisels=(53, 38), arm_lamp=(47, 29), floor=55, heap=(0, 62)),
}
LONG = 33                                  # the body of the dulcimer on the bench, in pixels
OFF = 6                                    # the pose of the story that frame 0 shows: the plane half way, its shaving well up


# ---- the room

def view(T, P):
    """What the window shows: a hazy morning sky, a far wooded ridge, copper oaks and a pine on the slope behind the shop."""
    x0, y0, x1, y1 = P['window']
    on = box(x0, y0, x1, y1)
    h = y1 - y0
    T.put(on, 'ar_day', whole(3.0 + 2.5 * (YY - y0) / h, 4))
    ridge = y0 + h * (0.44 + 0.10 * np.sin((XX - x0) / 6.0 + 1.0) + 0.05 * np.sin((XX - x0) / 2.3))
    T.put(on & (YY >= ridge), 'ar_far', whole(6.2 + 0.10 * (YY - ridge), 4))
    near = y0 + h * (0.66 - 0.012 * (XX - x0) + 0.05 * np.sin((XX - x0) / 3.1))
    T.put(on & (YY >= near), 'ar_oak', 3.6)
    T.put(on & (YY >= y1 - 5), 'ar_hay', whole(5.4 + 0.3 * (YY - y1 + 5), 2))
    if x0 + 19 <= x1:                                      # a trunk, clear of the wren
        T.put(box(x0 + 19, y1 - 8, x0 + 19, y1 - 5), 'ar_bark', 2.4)
    for cx, cy, r, name, s in OAKS:
        cx, cy = x0 + cx, y0 + cy * h
        leaf = vn(XX - x0, YY - y0, 1.7, 71)
        d = np.hypot((XX - cx) / r, (YY - cy) / (0.9 * r))
        light = -0.6 * (XX - cx) / r - 0.74 * (YY - cy) / r
        T.put(on & (d < 0.80 + 0.5 * (leaf - 0.35)), name, whole(s + 2.2 * light + 1.8 * (vn(XX - x0 + 5 * cx, YY - y0, 1.5, 73) - 0.5), 2))


# crowns behind the glass: (x, height down the window 0..1, radius, ramp, step)
OAKS = [(17, 0.52, 3.4, 'ar_hickory', 6.0), (12.5, 0.58, 3.0, 'ar_oak', 5.4), (20, 0.68, 3.4, 'ar_oak', 5.8), (7.5, 0.62, 2.6, 'ar_pine', 4.2), (3, 0.46, 4.2, 'ar_oak', 5.8), (1.5, 0.68, 3.4, 'ar_oak', 6.4),
        (14.5, 0.74, 3.0, 'ar_oak', 6.2), (9.8, 0.70, 2.4, 'ar_hickory', 5.4)]


def window(T, P):
    """One wide sash window: a frame, one level meeting bar, a deep sill inside."""
    x0, y0, x1, y1 = P['window']
    view(T, P)
    mid = (y0 + y1) // 2 - 3
    T.put(box(x0, mid, x1, mid), 'ar_wood', 6.4)
    T.put(box(x0 - 2, y0 - 2, x1 + 2, y0 - 1), 'ar_wood', 6.0)
    T.put(box(x0 - 2, y0 - 2, x1 + 2, y0 - 2), 'ar_wood', 7.2)
    T.put(box(x1 + 1, y0, x1 + 2, y1), 'ar_wood', 7.4)      # the reveal that faces the light
    T.put(box(x1 + 2, y0, x1 + 2, y1), 'ar_wood', 5.6)
    T.put(box(x0 - 2, y0, x0 - 1, y1), 'ar_wood', 3.6)
    T.put(box(x0 - 2, y1 + 1, x1 + 3, y1 + 1), 'ar_wood', 8.6)
    T.put(box(x0 - 2, y1 + 2, x1 + 3, y1 + 2), 'ar_wood', 5.6)
    T.put(box(x0 - 1, y1 + 3, x1 + 2, y1 + 3), 'ar_wood', 2.6)


def wall(T, P, art):
    """Upright planks of unlike widths, lit by the window along the left and by the lamp, in shade behind the clock."""
    seams = [0, 6, 14, 20, 29, 36, 41, 50, 56, 64]
    s = np.zeros((N, N))
    for i, (a, b) in enumerate(zip(seams, seams[1:])):
        on = (XX >= a) & (XX < b)
        s[on] = [4.2, 4.6, 4.3, 4.7, 4.2, 4.5, 4.8, 4.3, 4.6][i] - 1.7
        s[on & (XX == a)] -= 1.3
    s = s + 0.55 * (vn(XX / 1.6, YY / 11.0, 1.0, 5) - 0.5)
    if art:
        s += 1.2 * np.clip(1 - np.hypot((XX - P['lamp'][0]) / 20.0, (YY - 12) / 17.0), 0, 1) - 0.4 * np.clip((XX - 50) / 12, 0, 1)
    else:
        s += -0.5 + 1.6 * np.clip((YY - 25) / 9.0, 0, 1)
    T.put(YY < N, 'ar_wood', whole(s, 2))
    # the light from the window, falling to the right
    x1, y1 = P['window'][2], P['window'][3]
    on = (XX > x1) & (YY > (4 if art else 27) + 0.75 * (XX - x1)) & (YY < y1 + 0.95 * (XX - x1))
    T.lift(on, 1.0)


def floor(T, P):
    f = P['floor']
    T.put(YY >= f, 'ar_wood', whole(2.6 + 0.5 * (vn(XX / 7.0, YY, 1.0, 9) - 0.5) - 1.2 * ((YY - f) % 4 == 3), 2))
    T.put(box(0, f - 2, 63, f - 1), 'ar_wood', 5.4)
    T.put(box(0, f - 1, 63, f - 1), 'ar_wood', 2.4)


# ---- instruments

# half the width of an hourglass dulcimer along its body, from the tail (0) to the neck end (1), in pixels of the one on the bench
SHAPE = [(0, 2.0), (0.03, 3.2), (0.09, 4.6), (0.17, 5.2), (0.27, 4.9), (0.37, 3.2), (0.47, 2.0), (0.56, 2.0), (0.65, 3.2), (0.74, 4.1), (0.82, 4.1), (0.90, 3.0), (0.96, 2.0), (1, 1.6)]


def dulcimer(T, x0, cy):
    """The one on the bench: lying flat, its tail to the left and its scrolled head to the right, a walnut fretboard raised along its whole length."""
    u = (XX - x0 + 0.5) / LONG
    half = np.interp(u, [a for a, _ in SHAPE], [b for _, b in SHAPE])
    on = (u >= 0) & (u <= 1)
    far, near = np.round(cy - 0.5 - half), np.round(cy - 0.5 + half)
    T.lift(on & (YY > near) & (YY <= near + 4) & (XX > x0), -1.8)                           # its shadow on the bench
    T.put(on & (YY > near) & (YY <= near + 2), 'ar_maple', whole(4.0 - 0.7 * (YY - near - 1), 2))
    grain = vn(XX / 6.0, YY / 1.0, 1.0, 17) - 0.5
    top = on & (YY >= far) & (YY <= near)
    T.put(top, 'ar_maple', whole(6.5 + 1.3 * grain - 1.0 * (u - 0.4), 2))
    T.put(top & (YY == far), 'ar_maple', 8.4)
    T.put(top & (YY == near), 'ar_maple', 7.8)
    c = int(round(cy - 0.5))
    for dx, up in ((5, -4), (6, -3), (7, 4), (8, 3), (24, -3), (25, -2), (26, 3), (27, 2)):       # sound holes: short slanting slots
        T.dot(x0 + dx, c + up, 'ar_maple', 1.4)
    e = x0 + LONG + 1
    T.put(box(x0 + 1, c - 1, e, c - 1), 'ar_wood', 3.6)
    T.put(box(x0 + 1, c, e, c), 'ar_wood', 2.0)
    T.put(box(x0 + 1, c + 1, e, c + 1), 'ar_wood', 0.8)
    for dx in (10, 12, 14, 17, 20, 23, 27, 31):                                              # frets, wider apart toward the head
        T.dot(x0 + dx, c - 1, 'ar_iron', 7.0)
    # the head: a peg box that curls down into a scroll, two pegs showing
    T.sprite(['..p..p....', '.wWWWWWWw.', 'WWWWWWwwWw', 'wwwwwwwdWw', 'dddddd.wwd', '.p..p.....'], e, c + 3, dict(W=('ar_wood', 4.4), w=('ar_wood', 2.8), d=('ar_wood', 1.2), p=('ar_white', 7.0)))
    return c


def string(T, x0, c, wide):
    """The strings: a bright line down the fretboard; plucked, it swells to a blur between the tail and the first fret in use."""
    T.put(box(x0 + 2, c, x0 + LONG, c), 'ar_maple', 7.4)
    if wide > 0:
        a, b = x0 + 3, x0 + 27
        lens = np.sin(np.pi * np.clip((XX - a) / (b - a), 0, 1))
        s = whole(6.6 * np.clip(wide * lens * 1.15, 0, 1), 2)
        for r, k in ((c - 1, 0.95), (c + 1, 0.8)):
            T.put((YY == r) & (s * k > 3), 'ar_maple', s * k)


HANG = ['..www..',
        '..w.w..',
        '...f...',
        '..tfs..',
        '.ttfss.',
        '.ttfss.',
        '.ttfss.',
        '.ttfso.',
        '.ttfss.',
        '..tfs..',
        '..tfs..',
        '..tfs..',
        '..tfs..',
        '..tfs..',
        '.ttfss.',
        '.ttfss.',
        'tttfsss',
        'tttfsss',
        'totfsss',
        'tttfsos',
        'tttfsss',
        'tttfsss',
        '.ttfss.',
        '..tfs..']


def hanging(T, cx, top, kind):
    """One hung by its head from the rail: walnut and finished, or still in the white with no fretboard yet."""
    if kind == 'walnut':
        ink = dict(w=('ar_brick', 3.4), f=('ar_maple', 5.4), t=('ar_brick', 4.4), s=('ar_brick', 2.8), o=('ar_wood', 0.4))
        rows = HANG
    else:
        ink = dict(w=('ar_maple', 5.6), f=('ar_maple', 5.8), t=('ar_maple', 8.0), s=('ar_maple', 7.0), o=('ar_maple', 7.0))
        rows = [q.replace('o', 't' if i == 18 else 's') for i, q in enumerate(HANG)]
    x0 = cx - 3
    m = np.zeros((N, N), bool)
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != '.' and top + j < N and 0 <= x0 + i < N:
                m[top + j, x0 + i] = True
    T.lift(shifted(m, 2, 1) & ~m, -1.5)
    T.sprite(rows, x0, top + len(rows) - 1, ink)


# ---- the shop's things

def lamp(T, cx, top, row):
    T.put(box(cx, top, cx, row - 1), 'ar_iron', 1.6)
    T.sprite(['..iII..', '.iiIII.', 'iiiiIII', 'wWWWWWw'], cx - 3, row + 3, dict(i=('ar_iron', 3.0), I=('ar_iron', 5.0), w=('ar_lamp', 6.6), W=('ar_lamp', 9.0)))


def arm_lamp(T, x, y):
    """The same lamp on a swing arm from the wall at the right, below the clock's rows."""
    T.put(box(x, y, 63, y), 'ar_iron', 2.4)
    lamp(T, x, y, y + 2)


SAW = ['hh.........',
       'h.hSSS.....',
       'hhhssSSSS..',
       '..sssssssSS',
       '.....ssssss']


def tools(T, P):
    if P['saw']:
        x, y = P['saw']
        T.sprite(SAW, x, y + 4, dict(h=('ar_maple', 4.6), S=('ar_iron', 9.0), s=('ar_iron', 7.0)))
    if P['chisels']:
        rack(T, *P['chisels'])


def rack(T, x, y):
    """Small tools hanging on their own nails, no two of a size: two chisels, handle up, and a little mallet, head down."""
    for cx, h, n, st in ((x, 5, 3, 5.6), (x + 3, 4, 2, 4.6)):
        T.put(box(cx, y - h, cx + 1, y - 1), 'ar_maple', st)
        T.put(box(cx + 1, y - h, cx + 1, y - 1), 'ar_maple', st - 1.2)
        T.put(box(cx, y, cx + 1, y + n - 1), 'ar_iron', 7.0)
    T.put(box(x + 7, y - 5, x + 7, y), 'ar_wood', 6.6)
    T.put(box(x + 6, y + 1, x + 9, y + 3), 'ar_wood', 5.6)
    T.put(box(x + 6, y + 1, x + 9, y + 1), 'ar_wood', 7.6)


def bench(T, P):
    """A heavy bench: a beech top tipped toward us, its thick front edge, a leg, boards stored under it with their end grain showing."""
    x0, b, f = P['bench']
    g = vn(XX / 9.0, YY / 1.0, 1.0, 21) - 0.5
    T.put(box(x0, f + 4, 63, 63), 'ar_wood', 1.4)
    boards(T, x0 + 10, f + 5)
    on = (XX >= x0) & (YY >= b) & (YY <= f)
    T.put(on, 'ar_wood', whole((4.9 if P['lamp'] else 5.4) + 0.8 * g - 0.026 * (XX - x0), 2))
    T.put(on & (np.isin(YY, (b + 5, f - 2))), 'ar_wood', 5.2)
    T.put(on & (YY == b), 'ar_wood', 7.4)
    T.put(box(x0, f + 1, 63, f + 3), 'ar_wood', whole(4.8 + 0.8 * g, 2))
    T.put(box(x0, f, 63, f), 'ar_wood', 8.0)
    T.put(box(x0, f + 3, 63, f + 3), 'ar_wood', 2.2)
    T.put(box(x0 + 1, f + 4, x0 + 6, 63), 'ar_wood', 3.6)
    T.put(box(x0 + 1, f + 4, x0 + 1, 63), 'ar_wood', 5.4)
    T.put(box(x0 + 6, f + 4, x0 + 6, 63), 'ar_wood', 2.0)


def boards(T, x, y):
    """Boards drying under the bench, their ends toward us: walnut, cherry and maple, each with the arcs of its rings."""
    for dx, dy, w, name, s in ((0, 5, 12, 'ar_maple', 6.0), (14, 5, 10, 'ar_wood', 3.6), (26, 5, 13, 'ar_brick', 4.6), (1, 2, 9, 'ar_wood', 4.0), (11, 2, 14, 'ar_maple', 5.2), (27, 2, 11, 'ar_maple', 6.2),
                               (3, -1, 13, 'ar_brick', 4.4), (18, -1, 15, 'ar_wood', 4.4)):
        on = box(x + dx, y + dy, x + dx + w - 1, y + dy + 1)
        ring = np.round(np.hypot(XX - x - dx - w * 0.45, 2.2 * (YY - y - dy - 3))) % 3 == 0
        T.put(on, name, np.where(ring, s - 1.4, s))


def heap(T, P):
    """Shavings on the floor at the bench's end: loose curls, pale outside and honey inside."""
    x0, foot = P['heap']
    for kind, quarter, dx, up in HEAP[P['lamp'] is not None]:
        rows = turned(CURLS[kind], quarter)
        T.put(box(x0 + dx, foot - up + 1, x0 + dx + len(rows[0]) - 1, foot - up + 1), 'ar_wood', 1.0)
        T.sprite(rows, x0 + dx, foot - up, CURL_INK)


# the loose shavings, each apart from the others with floor between: which one, its quarter turns, its left column, how high it lies
HEAP = {True: [('crook', 0, 1, 7), ('hook', 0, 8, 6), ('coil', 0, 3, 0), ('wave', 0, 8, 0)],
        False: [('crook', 0, 0, 3), ('coil', 0, 7, 3), ('wave', 0, 3, 0)]}


# ---- the maker

# heads, three-quarter view, turned to the window on the left; 9 wide, the neck under the last row
HEADS = {
    'work': ['...hhhh..',
             '.hhHHHhh.',
             '.HhHhhhhh',
             '.HHhhhhhh',
             '.LLLSShhh',
             '.kLSkkShh',
             '.eLSeSSsh',
             'NLNSSSsk.',
             '.LSmmSs..',
             '..LSSs...'],
    'blow': ['...hhhh..',
             '.hhHHHhh.',
             '.HhHhhhhh',
             '.HHhhhhhh',
             '.LLLSShhh',
             '.LLSSSShh',
             '.uLSuuSsh',
             'NLNSLLsk.',
             'mmkSLLs..',
             '.SSSSs...'],
    'listen': ['....hhhh.',
               '..hhHHhhh',
               '..HhHhhhh',
               '..HHhhhhh',
               '.LLLSShhh',
               '.LLSSSShh',
               '.uLSuuSsh',
               'NLNSSmsk.',
               '.LSmmSs..',
               '..LSSs...'],
}
HEAD_INK = dict(h=('ar_hair', 2.0), H=('ar_hair', 3.6), S=('ar_skin', 6.4), L=('ar_skin', 7.6), s=('ar_skin', 5.2), k=('ar_skin', 4.2), N=('ar_skin', 7.0), e=('ar_hair', 1.0), u=('ar_skin', 1.6), m=('ar_skin', 4.2))


def limb(T, a, b, r0, r1, name, step):
    """A limb from a to b, tapering, lit on its upper left, with a dark edge where it crosses the body."""
    (ax, ay), (bx, by) = a, b
    dx, dy = bx - ax, by - ay
    n = max(1e-6, dx * dx + dy * dy)
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / n, 0, 1)
    ox, oy = XX - ax - t * dx, YY - ay - t * dy
    d, r = np.hypot(ox, oy), r0 + (r1 - r0) * t
    T.put((d < r + 0.7) & (oy + ox * 0.6 > 0.2), name, max(0.6, step - 2.4))
    lit = -0.6 * ox - 0.8 * oy
    T.put(d < r, name, whole(step + np.where(lit > 0.45, 1.2, np.where(lit < -0.6, -1.0, 0.0)), 2))


def elbow(s, h, up, fore, side):
    """Where the elbow is between shoulder s and hand h, bent out to `side` (-1 left, 1 right)."""
    dx, dy = h[0] - s[0], h[1] - s[1]
    d = float(np.clip(np.hypot(dx, dy), abs(up - fore) + 0.1, up + fore - 0.05))
    k = (up * up - fore * fore + d * d) / (2 * d)
    q = np.sqrt(max(0.0, up * up - k * k))
    ux, uy = dx / max(1e-6, np.hypot(dx, dy)), dy / max(1e-6, np.hypot(dx, dy))
    px, py = -uy, ux
    if px * side < 0:
        px, py = -px, -py
    return s[0] + ux * k + px * q, s[1] + uy * k + py * q


def arm(T, s, h, side, art, step):
    up = float(np.clip(0.59 * np.hypot(h[0] - s[0], h[1] - s[1]), 4.4, 9.0))          # shorter as the arm comes toward us
    fore = 0.95 * up
    e = elbow(s, h, up, fore, side)
    limb(T, e, h, 1.3, 1.0, 'ar_skin', 5.8 if side < 0 else 5.2)
    limb(T, s, e, 1.9, 1.7, 'ar_paint_blue', step)
    f = 0.22                                               # the rolled cuff, just past the elbow
    c = (e[0] + (h[0] - e[0]) * f, e[1] + (h[1] - e[1]) * f)
    limb(T, e, c, 1.6, 1.6, 'ar_paint_blue', step + 1.4)


def hand(T, x, y, kind):
    x, y = int(round(x)), int(round(y))
    rows = {'grip': ['LS.', 'LSs', '.Ss'], 'pluck': ['.LS', 'LSs', 'L.s']}[kind]
    T.sprite(rows, x - 1, y + 1, dict(L=('ar_skin', 7.6), S=('ar_skin', 6.4), s=('ar_skin', 4.6)))


def body(T, cx, sh, foot):
    """Shoulders, chambray shirt and a canvas apron, turned a little to the window; it goes down behind the bench."""
    y = YY - sh
    left = cx - np.interp(y, [0, 1, 2, 4, 30], [2, 4, 5.4, 6, 6])
    right = cx + np.interp(y, [0, 1, 2, 4, 30], [3, 5.4, 7, 7.6, 7.6])
    on = (y >= 0) & (YY <= foot) & (XX >= np.round(left)) & (XX <= np.round(right))
    T.put(on, 'ar_paint_blue', whole(5.2 - 0.16 * (XX - cx), 2))
    ap = on & (y >= 4) & (XX >= cx - 5) & (XX <= cx + 4)
    T.put(ap, 'ar_cloth_green', whole(3.6 - 0.14 * (XX - cx), 2))
    T.put(ap & (np.round(y) == 4), 'ar_cloth_green', 5.4)
    for dx, x2 in ((-3, -2), (3, 2)):
        for j in range(4):
            T.dot(cx + dx + (x2 - dx) * (1 - j / 3), sh + j, 'ar_cloth_green', 4.4)
    # the open collar and the neck
    T.sprite(['LSs', 'cSc', '.c.'], cx - 2, sh + 1, dict(L=('ar_skin', 5.6), S=('ar_skin', 5.0), s=('ar_skin', 4.0), c=('ar_paint_blue', 7.0)))


# ---- the plane and its shaving

PLANE = ['.......tt.',
         'oo..I..tT.',
         'oo..II.Tt.',
         'iIIIIIIIIi',
         'dddddddddd']
PLANE_INK = dict(t=('ar_maple', 4.0), T=('ar_maple', 2.8), o=('ar_maple', 4.0), I=('ar_iron', 8.6), i=('ar_iron', 6.8), d=('ar_iron', 2.6))


# shavings, drawn by hand, none over 6 px across: a thin light edge (L), honey (l, m), the shaded inside of the turn (d). `grow`: what stands out of the plane's throat, longer through the stroke
CURL_INK = dict(L=('ar_maple', 8.4), l=('ar_maple', 6.6), m=('ar_maple', 5.4), d=('ar_maple', 3.4))
GROW = [['l.', 'm.'],
        ['lL.', 'mdl', 'm..'],
        ['.lL.', 'mddL', 'md.m', 'm...'],
        ['.lLL.', 'mddmL', 'mdllm', 'm.mm.', 'm....']]
CURLS = {'coil': ['.Lll.', 'Lddmm', 'mdlm.', '.mm..', '...l.'],
         'hook': ['.LLl', 'Lddm', 'm..d'],
         'wave': ['.LL...', 'md.m.l', '...dm.'],
         'crook': ['LL..', '.dml', '..dm', '.lm.']}


def turned(rows, quarter):
    """A sprite turned by quarter turns to the left."""
    for _ in range(quarter % 4):
        rows = [''.join(q[i] for q in rows) for i in range(len(rows[0]) - 1, -1, -1)]
    return rows


# ---- the wren

WREN = {
    'sit': ['t...bb..', 'tt.bbbb.', '.tbbbwek', '.bBbbcc.', '.bBBccc.', '..bBcc..', '...l.l..'],
    'sing': ['t....bbk', 'tt.bbweb', '.tbbbbc.', '.bBbbcc.', '.bBBccc.', '..bBcc..', '...l.l..'],
    'dip': ['....bb..', '...bbbb.', 'tttbbwek', '.bBbbcc.', '.bBBccc.', '..bBcc..', '...l.l..'],
}
WREN_INK = dict(t=('ar_hawk', 2.8), b=('ar_hawk', 5.4), B=('ar_hawk', 4.0), h=('ar_hawk', 3.0), w=('ar_hawk', 9.0), e=('ar_hair', 0.2), k=('ar_hawk', 4.6), c=('ar_hawk', 7.8), l=('ar_wood', 2.0))


# ---- the story

def plan_at(q, P, art):
    """Everything that moves at pose q of the story: where the plane is, how far the maker leans, where the hands are."""
    x0, cy = P['dul']
    rim = int(round(cy - 0.5)) - 3                         # the far edge of the body, where the plane runs
    right, left = x0 + 23, x0 + 1
    if q < 10:
        t = q / 9.0
        px, lift = right + (left - right) * t, 0
    elif q < 12:
        px, lift = left, 0
    elif q < 17:
        t = (q - 11) / 6.0
        px, lift = left + (right - left) * t, (1 if q == 16 else 2)
    else:
        px, lift = right, 0
    px = int(round(px))
    lean = 0.36 * (px - right)
    drop, head = 0, 'work'
    front = (px + 1, rim - lift - 3, 'grip')
    rest = (x0 + 7, rim - 1, 'grip')
    if 12 <= q < 17:
        t = ease((q - 11) / 3.0)
        front = (front[0] * (1 - t) + rest[0] * t if q < 14 else rest[0], front[1] * (1 - t) + rest[1] * t if q < 14 else rest[1], 'grip')
        lean = -7.9 + 0.65 * (q - 11)
    if 17 <= q < 21:
        lean, drop, head, front = (-4, -5, -5, -4)[q - 17], (1, 2, 2, 1)[q - 17], 'blow', rest
    if 21 <= q < 29:
        lean, head = -3, 'listen'
        c = int(round(cy - 0.5))
        front = (x0 + 8, c - 3 - (0 if q in (21, 22) else 2), 'pluck')
        if q == 21:
            head = 'work'
    if q >= 29:
        t = (q - 28) / 4.0
        lean = -3 * (1 - t)
        front = (x0 + 8 + (px + 1 - x0 - 8) * t, rim - 4, 'grip')
    return dict(px=px, foot=rim - lift, lean=int(round(lean)), drop=drop, head=head, front=front, back=(px + 8, rim - lift - 3))


def maker(T, P, S, art):
    cx, top = P['maker']
    cx += S['lean']
    sh = top + 11 + S['drop'] // 2
    foot = P['bench'][1]
    body(T, cx, sh, foot + 1)
    lx = -1 if S['lean'] < -4 else 0
    T.sprite(HEADS[S['head']], cx - 6 + lx, top + 9 + S['drop'], HEAD_INK)
    return (cx - 4.5, sh + 3.5), (cx + 6, sh + 3.5)


def shaving(T, P, S, q, art):
    if q < 10:
        # out of the throat, back past the hand on the tote, over the sleeve's side
        T.sprite(GROW[min(3, (q + 1) // 2)], S['px'] + 9, S['foot'] - 4, CURL_INK)
    elif q < 17:
        # it breaks free, tumbles off the bench's end and drops past the loose curls, out below the panel's edge
        k = q - 10
        x, y = P['dul'][0] + 5 - 4.0 * k ** 0.70, S['foot'] - (6 if art else 4) + (0.92 if art else 0.66) * k * k
        rows = turned(CURLS['coil'], k)
        T.sprite(rows, round(x) - 3, round(y) + 2, CURL_INK)


def dust(out, P, q):
    """What the breath lifts off the wood: a puff along the top that thins as it goes, then single motes that hang in the window's light and fade."""
    x0, y0 = P['dul'][0] + 9, P['dul'][1] - 7
    if 18 <= q <= 22:
        k = q - 18
        cx, rx, ry = x0 - 3.2 * k, 2.6 + 1.5 * k, 1.5 + 0.8 * k
        d = np.hypot((XX - cx) / rx, (YY - y0 + 1.2 * k) / ry) + 0.9 * (vn(XX + 3 * k, YY + k, 2.0, 61) - 0.5)
        a = np.round(np.clip(1.15 - d, 0, 1) * (0.62, 0.62, 0.46, 0.30, 0.14)[k] * 8) / 8
        lay_tone(out, a, 'ar_maple', 8.8)
    for i, (sx, sy, vx, vy, start, life) in enumerate(MOTES):
        k = q - start
        if 0 <= k < life:
            x, y = x0 + sx + vx * k + 0.8 * np.sin(k * 0.7 + i), y0 + sy + vy * k
            a = np.zeros((N, N))
            c, r = int(round(x)), int(round(y))
            if 0 <= c < N and 28 < r + (28 if P['lamp'] else 0) and r < N:
                a[r, c] = round(0.9 * np.sin(np.pi * (k + 0.8) / (life + 0.6)) * 6) / 6
                lay_tone(out, a, 'ar_lamp', 8.6)


# motes: where each leaves the puff, how it drifts a pose, its first pose, its poses of life
MOTES = [(-4, -3, -0.7, -0.8, 20, 10), (1, -1, 0.4, -0.5, 20, 10), (-8, -2, -0.4, -0.5, 21, 9), (4, -7, 0.8, -0.8, 23, 8), (-3, -8, 0.3, -0.7, 22, 8), (-11, 1, -0.5, -0.9, 22, 9), (9, -3, 0.6, -0.4, 22, 8)]


def lay_tone(out, a, name, step):
    a = a[..., None]
    out[:] = out * (1 - a) + colours(name, np.array(step)) * a


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        wall(T, P, art)
        floor(T, P)
        window(T, P)
        a, b, r = P['rail']
        T.put(box(a, r, b, r), 'ar_wood', 6.2)
        T.put(box(a, r + 1, b, r + 1), 'ar_wood', 2.8)
        for h in P['hang']:
            hanging(T, *h)
        if P['lamp']:
            lamp(T, *P['lamp'])
        if not art:
            arm_lamp(T, *P['arm_lamp'])
        tools(T, P)
        B = Tones()                                         # what stands in front of the maker
        bench(B, P)
        dulcimer(B, *P['dul'])
        _STILL[art] = (T, B)
    return _STILL[art]


def lay_over(A, B):
    m = B.step >= 0
    for i, n in enumerate(B.names):
        on = m & (B.name == i)
        if on.any():
            A.put(on, n, B.step)


def scene(art, p=0):
    P = PLAN[art]
    q = (p + OFF) % BEATS
    S = plan_at(q, P, art)
    A, B = still(art)
    T = A.copy()
    wren = 'sing' if 23 <= q <= 26 else 'dip' if q in (13, 14) else 'sit'
    T.sprite(WREN[wren], P['wren'][0], P['wren'][1] + 1, WREN_INK)
    sl, sr = maker(T, P, S, art)
    lay_over(T, B)
    c = int(round(P['dul'][1] - 0.5))
    string(T, P['dul'][0], c, {22: 1.0, 23: 0.95, 24: 0.8, 25: 0.65, 26: 0.5}.get(q, 0))
    T.sprite(PLANE, S['px'], S['foot'], PLANE_INK)
    arm(T, sr, S['back'], 1, art, 4.2)
    if q < 10:
        shaving(T, P, S, q, art)
    hand(T, *S['back'], 'grip')
    arm(T, sl, S['front'][:2], -1, art, 5.4)
    hand(T, *S['front'])
    if q >= 10:
        shaving(T, P, S, q, art)
    heap(T, P)
    out = np.zeros((N, N, 3))
    T.lay(out)
    dust(out, P, q)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'bench')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ar_wood', i / 10))) for t in TEXT_LIGHT for i in range(0, 50)) >= 4.55
    skies = {'plank wall': [(0, pk.shade('ar_wood', 4.5)), (63, pk.shade('ar_wood', 4.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
