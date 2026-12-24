"""skyline-from-the-point: a walker on a lakefront point makes the towers of Chicago light up by pointing at them, and the dog does it better; Illinois, held for 2028, on a 64x64 LED panel.

The picture. Blue hour, looking north-west over the frozen lake from a point of land south of the city. The skyline fills the whole width in ink blue against the last apricot light, blocks of no known outline. The lake is ice: wide pale plates with slanting cracks, the lights hanging in it as dull broken dashes. In front lie the pale stone blocks of the shore, stepping down at the left,
with a heap of shelf ice at the right. A walker in a long ink blue coat, seen from behind, and a brown dog with a white muzzle are the only dark figures; a violet hat, a yellow scarf and a red lead are their colours.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Loop start: the city is lit, the dog holds up a paw and the walker looks down at it, delighted, and shakes the paw. But the paw was the switch: from the first shake the lights go out, floor by floor from the top. The walker turns to a dark city. So once more: the finger goes out, and the tower at the right edge lights up; it goes up higher,
and the tall one beside it follows. The dog has watched the finger and the towers. It sits down and lifts a paw, and all the rest of the city comes on. The walker looks at the dog.

How the loop closes. Nothing is hidden: every light that comes on goes out in view, when the paw goes down in the walker's hand, and that is why the walker starts again. A few windows and the lamps along the shore burn all the time. Everybody ends in the drawing and the place in which they began, and nothing drifts.

The face. The horizon lies eight rows lower than in the art and the towers are shorter, save the one at the right edge, so that the clock and date have clear cobalt sky and the light text pair; nothing changes at x 10-54 above row 28. The figures and the tale are the same.

Facts, from written sources. Limestone blocks were laid along a point on the South Side in four steps down to a promenade 16 feet wide (Wikipedia, Apple Maps' listing); guides praise its view of the skyline over the water. Lake Michigan's shelf ice is built by wind and waves out of floating pieces, is uneven and hollow, and the fire department warns people to keep off all of it (Wikipedia, WNDU, NBC Chicago):
the two stay up on the blocks.

Sizes. The walker is 23 rows with the hat for about 1.75 m, 13 px to the metre; the dog stands 0.6 m at the back and 0.9 m long, a middling to large dog.

Where it departs from them. A tower of 440 m some 11 km off would be 4 to 5 rows beside a walker of this size 8 m away; the tallest here is 25, as through a long lens, since the skyline is the subject. No block follows a real building, and the plates of ice are wider and cleaner than the lake makes them. Lights do not obey paws.

New here: the ramps il_afterglow, il_bluetower, il_duskice, il_bluestone, il_icegold and il_inkcoat; `city` with `windows` and `lit`, `plates` and `ice`, `shine`, `heap`, `stone`, `limb`, `walker`, `dog` and `lead`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'skyline-from-the-point'
FRAMES, SPEED = 48, 200
META = {"title": "From the Point", "category": "creative",
        "description": "Blue hour over the frozen lake at Chicago. A walker points at the dark towers and their lights come on one by one, until the dog lifts a paw. "
                       "#chicago #winter #pixelart"}
# the series' text pairs: light for deep blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    'il_afterglow': pk.make_ramp(['#0E1A4C', '#18317A', '#2A549C', '#5F86AC', '#C49E90', '#F0BC7C']),
    'il_bluetower': pk.make_ramp(['#121A40', '#1E2C5E', '#324880', '#5870A0', '#94A0BA', '#DCC8B8']),
    'il_duskice': pk.make_ramp(['#223C6C', '#4A6C9C', '#7E9EC0', '#A8C2D4', '#CAD8DC', '#F0EADC']),
    'il_bluestone': pk.make_ramp(['#20264A', '#434C70', '#747C98', '#A4A8B2', '#CCC8C0', '#EEE2CC']),
    'il_icegold': pk.make_ramp(['#42669A', '#7C8CA0', '#A89484', '#CC9E68', '#E6BE80', '#F8E0B0']),
    'il_inkcoat': pk.make_ramp(['#0A0E24', '#18203E', '#2C3A60', '#4C6088', '#8294AE', '#C8CCD0']),
    'il_dusk': pk.make_ramp(['#1C2448', '#303C66', '#535684', '#8C6E92', '#D0909A', '#FCCAA8']),
    'il_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'il_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'il_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'il_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'il_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'il_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'il_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'il_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'il_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'il_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
FINE = ('il_afterglow', 'il_duskice', 'il_dusk', 'il_ice')   # quarter steps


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

# hor: the first row of the ice; stone: the row of the near blocks' edge; feet: the row the walker and the dog stand on
PLAN = {
    True: dict(hor=34, stone=57, feet=61, sky=[(0, 0.8), (7, 2.0), (13, 3.2), (18, 4.6), (22, 6.8), (26, 9.0), (33, 9.8)]),
    False: dict(hor=42, stone=58, feet=62, sky=[(0, 0.8), (14, 1.8), (25, 3.0), (28, 4.4), (32, 6.2), (35, 8.0), (38, 9.2), (41, 9.8)]),
}


AT, SITS = 40, 19                                                           # the middle columns of the walker and of the sitting dog


# ---- the city: blocks of no known outline

# column, width, height in the art and on the face, tone, roof (columns of the raised part, its height), and whose light it is: 0 the first lamps, 1 and 2 the walker's two towers, 3 the dog's
BLOCKS = [
    (3, 5, 13, 11, 3.6, None, 3), (26, 3, 11, 8, 3.4, None, 3), (45, 5, 19, 12, 3.8, (0, 2, 1), 3),       # the row behind, paler
    (0, 4, 9, 9, 2.0, None, 0), (6, 6, 11, 8, 1.6, (3, 2, 1), 3), (12, 4, 17, 12, 2.2, None, 3), (16, 5, 9, 7, 1.4, None, 3),
    (21, 5, 21, 14, 1.9, (0, 3, 2), 3), (28, 7, 25, 15, 1.5, (4, 2, 1), 3), (35, 3, 9, 7, 2.3, None, 3), (38, 4, 20, 13, 1.8, None, 3), (42, 4, 9, 7, 1.3, (1, 2, 1), 3),
    (50, 6, 22, 15, 1.7, (0, 4, 2), 2), (56, 3, 9, 9, 1.3, None, 0), (59, 5, 17, 20, 2.0, None, 1),
]
LOW = [3, 3, 2, 2, 4, 4, 4, 3, 3, 2, 3, 3, 5, 5, 5, 2, 2, 3, 3, 4, 4, 2, 2, 2, 3, 3, 3, 5, 5, 4, 4, 2, 2, 3, 3, 3, 4, 4, 2, 2, 5, 5, 5, 3, 3, 2, 2, 4, 4, 3, 3, 3, 2, 4, 4, 4, 5, 5, 3, 3, 2, 2, 3, 3]


def city(T, art):
    H = PLAN[art]['hor']
    for x, w_, a, f, tone, roof, _ in BLOCKS:
        h = a if art else f
        glow = 0.9 * np.clip(1 - (YY - (H - h)) / (h + 0.0), 0, 1)                    # the haze swallows the feet a little, the tops keep the sky
        T.put(box(x, H - h, x + w_ - 1, H - 1), 'il_bluetower', whole(tone + 0.9 - glow, 2))
        if roof:
            T.put(box(x + roof[0], H - h - roof[2], x + roof[0] + roof[1] - 1, H - h - 1), 'il_bluetower', tone)
        T.put(box(x, H - h, x, H - 1), 'il_bluetower', whole(tone + 2.6 - glow, 2))      # the side toward the afterglow
    for x, h in enumerate(LOW):
        T.put(box(x, H - (h if art else max(2, h - 1)), x, H - 1), 'il_bluetower', 1.0 if (x // 3) % 2 else 1.5)


def windows(art):
    """Every lit window: (column, row, block, share of the way up its block, brightness). Runs of unlike length on some floors, whole faces dark."""
    H = PLAN[art]['hor']
    own = np.full((N, N), -1)
    for i, b in enumerate(BLOCKS):
        h = b[2] if art else b[3]
        own[H - h:H, b[0]:b[0] + b[1]] = i
    for x, h in enumerate(LOW):
        own[H - (h if art else max(2, h - 1)):H, x] = -2
    out = []
    for i, (x, w_, a, f, tone, roof, g) in enumerate(BLOCKS):
        h, last = a if art else f, -1
        for j, y in enumerate(range(H - h + 2, H - 3, 2)):
            r = float(_hash(i, j, 5))
            n = 0 if r < 0.24 else 1 if r < 0.5 else 2 if r < 0.8 else 3
            n = min(n, w_ - 2)
            if n == 0:
                continue
            at = x + 1 + int(float(_hash(i, j, 6)) * (w_ - 1 - n))
            if at == last:                                                                    # two floors never begin in one column: bars on one edge are a letter
                at = at + 1 if at + n < x + w_ - 1 else max(x + 1, at - 1)
            last = at
            for c in range(at, at + n):
                if own[y, c] == i and (art or y >= 29 or not 10 <= c <= 54):
                    out.append((c, y, i, (H - y) / h, 6.6 + 1.6 * float(_hash(i, j, 7))))
    return out


# ---- when each light comes on and goes out

def lit(p, g, up, x):
    """How far on a window is at pose p (0 to 1): up its block floor by floor when it comes on, from the top down when it goes out."""
    out = 5.5 + 7.0 * (1 - up) + 1.5 * float(_hash(x, 3, 9))
    on = {0: -99, 1: 15.8 + 2.5 * up, 2: 20.0 + 2.5 * up, 3: 26.0 + 2.0 * up + 0.10 * abs(x - 28)}[g]
    if g == 0:
        return 1.0
    p = p if p > 1.5 else p + BEATS
    if p >= on:
        return min(1.0, 0.5 + 0.5 * int(p - on))
    return max(0.0, 1.0 - 0.5 * int(max(0.0, p - out + 1)))


def lights(T, art, p):
    for x, up in ((2, 2), (11, 1), (19, 2), (32, 1), (47, 2), (54, 1), (61, 2)):                  # lamps along the shore, on all evening
        T.dot(x, PLAN[art]['hor'] - up, 'il_window', 5.4)
    for c, y, i, up, tone in windows(art):
        a = lit(p, BLOCKS[i][6], up, c)
        if a > 0:
            T.dot(c, y, 'il_window', tone if a > 0.9 else 4.2)


# ---- the frozen lake

# the cracks between the plates: (column, rows below the horizon) on the art's 23 rows of ice
CRACKS = [[(-2, 8), (9, 5), (20, 8), (32, 5), (47, 9), (66, 6)], [(20, 8), (13, 15), (-2, 18)], [(13, 15), (17, 25)], [(47, 9), (52, 16), (66, 20)], [(9, 5), (27, 2), (32, 5)], [(27, 2), (46, 3), (66, 2)]]


def plates(art):
    """Which of the large flat plates of ice each pixel belongs to, and the cracks between them."""
    P = PLAN[art]
    H, k = P['hor'], (P['stone'] - P['hor']) / 23.0
    line = np.zeros((N, N), bool)
    for pts in CRACKS:
        for (x0, d0), (x1, d1) in zip(pts, pts[1:]):
            for t in np.linspace(0, 1, 160):
                x, y = int(np.floor(x0 + (x1 - x0) * t)), int(np.floor(H + k * (d0 + (d1 - d0) * t)))
                if 0 <= x < N and H <= y < N:
                    line[y, x] = True
    who = np.where(line | (YY < H), 0, -1)
    n = 0
    for y0, x0 in np.argwhere(who == -1):
        if who[y0, x0] == -1:
            n += 1
            todo = [(y0, x0)]
            while todo:
                y, x = todo.pop()
                if 0 <= y < N and 0 <= x < N and who[y, x] == -1:
                    who[y, x] = n
                    todo += [(y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)]
    return who, line


def ice(T, art):
    P = PLAN[art]
    d = YY - P['hor']
    on = d >= 0
    who, line = plates(art)
    snow = vn(XX / 13.0 + YY / 9.0, YY / 4.0, 1.0, 57)                                  # thin wind-packed snow in a few wide patches
    tone = np.interp(d, [0, 3, 9, 24], [5.1, 4.6, 4.3, 4.0]) + 0.9 * (_hash(who, 1, 51) - 0.5) + 0.8 * np.exp(-(XX / 22.0) ** 2) + 1.0 * (snow > 0.66)
    T.put(on, 'il_duskice', whole(tone, 2))
    line = line & ~((abs(XX - AT) < 15) & (abs(YY - P['feet'] + 13) < 5))                # and none runs up to the walker's face
    T.lift(on & line & (vn(XX / 3.0, YY / 2.0, 1.0, 52) > 0.22), np.where(d > 5, -2.0, -1.0))
    T.lift(shifted(line, 0, 1) & ~line & (d > 6), 1.3)                                  # the edge of the near plate catches the sky


def shine(T, art, p):
    """The towers and their lights in the ice: under each tower one broken column of level dashes, dull, and only where its windows are lit."""
    P = PLAN[art]
    H = P['hor']
    ups = {}
    for c, y, i, up, tone in windows(art):
        ups.setdefault(i, []).append((c, up))
    for i, b in enumerate(BLOCKS):
        h = b[2] if art else b[3]
        if b[4] < 3:
            T.lift(box(b[0], H, b[0] + b[1] - 1, H + 0.42 * h) & (_hash(np.floor(XX / 4), YY, 60) > 0.30), -0.5)
    for i, ws in ups.items():
        b = BLOCKS[i]
        a = float(np.mean([lit(p, b[6], up, c) for c, up in ws]))
        h = b[2] if art else b[3]
        if a < 0.15:
            continue
        mid = b[0] + (b[1] - 1) / 2.0
        for k in range(0, int(0.62 * h), 2):
            if _hash(i, k, 61) < 0.12 + 0.35 * k / (0.62 * h):
                continue
            n = (3 if b[1] > 4 else 2) - (k > 0.35 * h) + (k == 0 and b[1] > 5)
            x0 = int(np.floor(mid - n / 2.0 + 0.5 + 2.4 * (_hash(i, k, 62) - 0.5)))
            for x in range(x0, min(N, x0 + n)):
                y = H + 1 + k + i % 2
                if y <= P['feet'] - 15 or not (4 < abs(x - AT) < 8 or abs(x - SITS - 3) < 8):        # nothing bright close to the two heads
                    T.dot(x, y, 'il_icegold', np.interp(a, [0.15, 1], [2.4, 8.4]) - 2.2 * k / (0.62 * h))


# ---- the point: pale blocks of stone, stepping down to the ice at the left

# heaps of ice against the blocks at the right: middle column, rows over the edge, half width, half height
HEAPS = [(53, -1.5, 5, 3.4), (61, -2.5, 6, 5.0), (47, 0.5, 4, 2.2), (57, 0.5, 5, 2.8)]


def heap(T, art):
    s = PLAN[art]['stone']
    for i, (cx, up, rx, ry) in enumerate(HEAPS):
        dx, dy = (XX + 0.5 - cx) / rx, (YY + 0.5 - s - up) / ry
        ang = np.arctan2(dy, dx)
        r = (abs(dx) ** 2.6 + abs(dy) ** 2.6) ** (1 / 2.6) * (1 + 0.08 * np.sin(3 * ang + i) + 0.06 * np.sin(5 * ang + 2 * i))
        T.put((r >= 1) & (r < 1.0 + 1.5 / min(rx, ry)) & (YY < s), 'il_duskice', 4.0)
        lit_ = -0.62 * dx - 0.78 * dy + 0.22 * np.sqrt(np.clip(1 - r * r, 0, 1))
        T.put((r < 1) & (YY < s), 'il_duskice', whole(6.0 + 2.4 * lit_ + 1.0 * (vn(XX / 2.2, YY / 1.8, 1.0, 80 + i) - 0.5), 2))


def stone(T, art):
    P = PLAN[art]
    s = P['stone']
    for k, (x1, up) in enumerate(((15, 2), (9, 5), (3, 8))):                                  # the steps, seen from the side
        T.put(box(0, s - up, x1, s), 'il_bluestone', whole(6.4 - 0.4 * k + 0.8 * (vn(XX / 3, YY / 2, 1.0, 70 + k) - 0.5), 2))
        T.put(box(0, s - up, x1, s - up), 'il_duskice', 8.4)
        T.put(box(x1, s - up + 1, x1, s), 'il_bluestone', 3.0)
    heap(T, art)
    on = YY >= s
    T.put(on, 'il_bluestone', whole(np.interp(YY - s, [0, 1, 6], [6.6, 5.4, 4.4]) + 0.9 * (vn(XX / 5, YY / 1.5, 1.0, 71) - 0.5), 2))
    T.put(on & (YY == s), 'il_duskice', 8.6)
    for x in (9, 28, 47, 58):
        T.put(on & (np.floor(x + (YY - s) * 0.5 * (x - 30) / 30.0) == XX) & (YY > s), 'il_bluestone', 2.4)


# ---- the walker, seen from behind; the head turns

HEAD = {
    'away': ['...HH....', '.hihihih.', '.hihihih.', '.hihihih.', '.HHHHHHH.', '.aaaaaaa.', 'raaaaaaar', 'raaaaaaar', '..aaaaa..', '..rrrrr..'],
    'left': ['....HH...', '.hihihih.', '.hihihih.', '.hihihih.', '.HHHHHHH.', '.ffffaaa.', '.fefffaa.', 'nffffraa.', '.mffffa..', '.fffff...'],
}
HEAD['glad'] = HEAD['left'][:8] + ['.mmfffa..'] + HEAD['left'][9:]
HEAD['right'] = [r[::-1] for r in HEAD['left']]
BODY = ['.ggggggg.', '.cGGgGGc.', 'CcccgGccc', 'CccccgGcc', 'CccccgGcc', 'Ccccccccc', 'Ccccccccc', 'Ccccdcccc', 'Ccccdcccc', '..pp.pp..', '..pp.pp..', '..bb.bb..', '.bbb.bbb.']
INK = dict(h=('il_cloth_plum', 6.4), H=('il_cloth_plum', 4.4), i=('il_cloth_plum', 5.4), a=('il_hair', 1.6), f=('il_skin', 4.6), r=('il_skin', 3.4), n=('il_skin', 5.0), m=('il_skin', 3.0), e=('il_hair', 0.0), g=('il_paint_yellow', 5.0), G=('il_paint_yellow', 3.6),
           c=('il_inkcoat', 2.4), C=('il_inkcoat', 4.6), d=('il_inkcoat', 1.0), p=('il_denim', 2.2), b=('il_shutter_black', 1.2))


def limb(T, pts, name, tone, thick=2):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for t in np.linspace(0, 1, n):
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            for k in range(thick):
                T.dot(x, y + k, name, tone)


BONE = 3.4                                                                  # half an arm, shoulder to elbow and elbow to the middle of the mitten, the same in every pose; a straight reach may add up to a pixel


def elbow(a, b, side):
    """The elbow between shoulder a and mitten b, always on the outer side (side -1: the arm on the left as we see it); the build stops when the mitten is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE + 1, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(0.0, BONE ** 2 - far ** 2 / 4)) / far
    return (a[0] + b[0]) / 2 + dy * out, (a[1] + b[1]) / 2 - dx * out


def walker(T, F, head, nod, left, right):
    """F: the row under the boots; left, right: where the mittens are, from the walker's middle column and the ground."""
    T.sprite(BODY, AT - 4, F, INK)
    for side, hand in ((-1, left), (1, right)):
        sx, sy = AT + side * 4, F - 11
        hx, hy = AT + hand[0], F - hand[1]
        if hand[1] < 6 and abs(hand[0]) < 8:
            T.dot(sx + side, F - 7, 'il_inkcoat', 2.4)                       # no lone light pixel between a hanging sleeve and the coat
        limb(T, [(sx, sy), elbow((sx, sy), (hx + side / 2, hy), side), (hx - side, hy)], 'il_inkcoat', 4.0 if side < 0 else 3.4)
        T.put(box(min(hx, hx + side), hy, max(hx, hx + side), hy + 1), 'il_cloth_plum', 5.6)
        if side > 0 and hand[1] > 9:
            T.dot(hx + 2, hy - (hand[1] > 14), 'il_cloth_plum', 6.6)
    T.sprite(HEAD[head], AT - 4 - nod, F - 13 + nod, INK)


# ---- the dog, looking right

DOG = {
    'sit': ['.....kkkk....', '....kkkkkk...', '...kkkkkkw...', '...kkkkkkw...', '..kkkkkkww...', '..kkkkkkww...', 't.kkkkkk.k...', 'tkkkkkkk.k...', '.tkkkkk.ww...'],
    'low': ['.....kkkk.......', '....kkkkkk......', '...kkkkkkkk.....', '...kkkkkkwkkkk..', '..kkkkkkw...kww.', '..kkkkkkw....ww.', 't.kkkkkk.....', 'tkkkkkkk.....', '.tkkkkk.ww...'],
    'shake': ['.....kkkk.......', '....kkkkkk......', '...kkkkkkkk..kww', '...kkkkkkwkkkkww', '..kkkkkkw.......', '..kkkkkkw.......', 't.kkkkkk........', 'tkkkkkkk........', '.tkkkkk.ww......'],
    'paw': ['.....kkkk.....ww.', '....kkkkkk...kww.', '...kkkkkkkkkkk...', '...kkkkkkwkk.....', '..kkkkkkw....', '..kkkkkkw....', 't.kkkkkk.....', 'tkkkkkkk.....', '.tkkkkk.ww...'],
    'stand': ['t.....kkkk...', 'tk...kkkkk...', '.kkkkkkkkkw..', '..kkkkkkkkw..', '..kkkkkkkww..', '..kkk..kkk...', '.kk.k..k.k...', '.k..k..k.k...', '.w..w..w.w...'],
}
DOGHEAD = {
    'on': ['....kk....', '...kkkkk..', '..Kkkkekw.', '..KKkkwwwn', '..KKkkww..', '....rrr...'],
    'up': ['....kk..wn', '...kkkeww.', '..Kkkkwww.', '..KKkkkw..', '..KKkkk...', '....rrr...'],
    'away': ['...kkkk...', '..KkkkkK..', '..KkkkkK..', '..KkkkkK..', '...kkkk...', '....rrr...'],
}
DINK = dict(k=('il_dog', 2.0), K=('il_dog', 1.0), w=('il_dog', 8.4), t=('il_dog', 2.6), n=('il_hair', 0.4), e=('il_hair', 0.0), r=('il_cloth_red', 5.0))


def dog(T, F, body, head, wag=0):
    rows = DOG[body]
    if wag:
        rows = rows[:-3] + ['.' + rows[-3][1:], '.' + rows[-2][1:], 'tt' + rows[-1][2:]]
    T.sprite(rows, SITS - 6, F, DINK)
    T.sprite(DOGHEAD[head], SITS - 2 + (body == 'stand'), F - 8, DINK)


# pose by pose: walker's head, nod, left mitten, right mitten; the dog's body and head
DOWN_L, DOWN_R = (-6, 5), (5, 5)
SHAKE_HI, SHAKE_LO = (-10, 9), (-10, 7)


def act(p):
    w = ('glad', 1, DOWN_L, DOWN_R)
    d = ('paw', 'on')
    if 3 <= p <= 9:
        w = ('glad', 1, SHAKE_LO if p in (5, 6, 9) else SHAKE_HI, DOWN_R)
        d = ('shake' if p in (5, 6, 9) else 'paw', 'on')
    elif 10 <= p <= 11:
        w, d = ('glad', 0, DOWN_L, DOWN_R), ('sit' if p == 10 else 'stand', 'on')
    elif 12 <= p <= 14:
        w, d = ('away', 0, DOWN_L, DOWN_R), ('stand', 'on' if p == 12 else 'away')
    elif p == 15:
        w, d = ('right', 0, DOWN_L, (8, 6)), ('stand', 'away')
    elif 16 <= p <= 19:
        w, d = ('right', 0, DOWN_L, (11, 12)), ('stand', 'up')
    elif 20 <= p <= 23:
        w, d = ('right', 0, DOWN_L, (9, 16)), ('stand', 'up' if p < 22 else 'away')
    elif 24 <= p <= 25:
        w, d = ('away', 0, DOWN_L, (8, 6) if p == 24 else DOWN_R), ('sit' if p == 24 else 'low', 'away')
    elif 26 <= p <= 29:
        w, d = ('away', 0, DOWN_L, DOWN_R), ('paw', 'away' if p < 28 else 'on')
    elif p == 30:
        w = ('left', 0, DOWN_L, DOWN_R)
    return w, d


def lead(T, a, b):
    """One unbroken line that hangs between the collar and the hand."""
    y0 = None
    for x in range(a[0], b[0] + 1):
        t = (x - a[0]) / max(1, b[0] - a[0])
        y = int(round(a[1] + (b[1] - a[1]) * t + 14.0 * t * (1 - t)))
        for r in range(min(y, y if y0 is None else y0 + 1), max(y, y if y0 is None else y0 - 1) + 1):
            T.dot(x, r, 'il_cloth_red', 5.0)
        y0 = y


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        P = PLAN[art]
        T.put(YY >= 0, 'il_afterglow', whole(sky_steps(P['sky'], YY) + (0.5 - XX / 80.0) * np.clip((YY - (12 if art else 27)) / 14.0, 0, 1), 4))
        city(T, art)
        ice(T, art)
        S = Tones()
        stone(S, art)
        _STILL[art] = T, S
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    T, S = (t.copy() for t in still(art))
    lights(T, art, p)
    shine(T, art, p)
    F = PLAN[art]['feet']
    w, d = act(p)
    lead(S, (SITS + 4, F - 7), (AT + w[2][0], F - w[2][1]))
    dog(S, F, *d, wag=d[0] in ('paw', 'low', 'shake') and p in (0, 1, 4, 5, 8, 9, 28, 29))
    walker(S, F, *w)
    im = np.zeros((N, N, 3))
    T.lay(im)
    S.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'from the point')


if __name__ == '__main__':
    skies = {'blue hour': [(y, pk.shade('il_afterglow', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
