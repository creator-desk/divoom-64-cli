"""Dorm Room: a student's desk on a rainy night, with a lamp over an open book, a steaming mug and a loose string of fairy lights. Back to School, the spare.

The picture: the snug corner between the desk and the bed. A bent mint-green lamp throws a warm pool on the wood and on an open book with pale bars and one small picture; three plain books are stacked behind it, a plant stands on the sill and tea steams in a white mug. At the lower right is the bed's post, with a patchwork quilt thrown over the rail. The wall is plum, with two small picture cards. Outside, through the wet glass, are soft round lamps and the dark roof of the hall across the lawn. Nobody is in the room.

Scale: 64 px to the metre at the desk: the book 29 px (0.45 m), the mug 8 px without its handle (12 cm, a big one), the lamp 27 px high (0.42 m), the desk's top 0.6 m deep in 19 rows, seen from about 30 degrees above. The window stands further back, at about 50 px to the metre: its pane is 37 x 29 px, 0.74 x 0.58 m.

The story, one a loop: drops meet and run down the glass one pair after another; a window in the hall across the lawn comes on and goes out again; a breath of air lifts the book's right page, leans the steam, and lets both settle; each fairy light swells once, by turns.

How the rain closes the loop: a run is a function of the frames since it began (`run`). The upper drop lets go, reaches the lower one, both wait as one fat drop and run down; the wet track dries in two steps; then both places fill again, a size at a time, and are full before the same run starts again a loop later. No drop has to jump back.

The face: the window is wider and its still, dark glass holds the clock and the date. The lights' wire runs along the top edge and down the wall at the left; rain runs at the sides and below row 28, and the steam climbs right of column 54.

Helpers to reuse: run and drop (rain on glass that loops), steam, fairy, leaf and book (a page that lifts), lamp, quilt.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dorm-room'
FRAMES, SPEED = 48, 200
META = {"title": "Dorm Room", "category": "everyday",
        "description": "A dorm room on a rainy night: a desk lamp over an open textbook, a steaming mug, fairy lights round the window, and drops that meet and run down the glass. "
                       "#cozy #rainynight #pixelart"}
TEXT = ('#FFF0D2', '#FFC888')

pk.register_ramps({
    # the wall: night blue (0-2), plum (3-5), rose (6-7), lamplit (8-10)
    'bs_dorm_wall': pk.make_ramp(['#17143E', '#2A2058', '#46306E', '#70447A', '#A86674', '#E8AC80']),
    # the window's glass: night (0-3), blue (4-6), the light in a drop or in steam (7-10)
    'bs_dorm_glass': pk.make_ramp(['#0B1440', '#13265E', '#204284', '#3C6CAE', '#7CA8D4', '#E0F0F8']),
    # blurred lights outside, starting from the glass's own blue
    'bs_dorm_far': pk.make_ramp(['#13265E', '#3A3470', '#7A4878', '#C87060', '#F4AC60', '#FFE4A0']),
    'bs_dorm_desk': pk.make_ramp(['#20163C', '#3E2446', '#6C3A48', '#A86046', '#E09A54', '#FFDC98']),
    'bs_dorm_page': pk.make_ramp(['#3C305E', '#7A5E80', '#B89088', '#EAC8A0', '#FFEABC', '#FFFBE8']),
    'bs_dorm_frame': pk.make_ramp(['#262456', '#444078', '#706898', '#A698AE', '#DCC8BC', '#FFF2DC']),
    'bs_dorm_bulb': pk.make_ramp(['#5A2C50', '#A4504C', '#E88C40', '#FFC054', '#FFE28E', '#FFFADC']),
    'bs_dorm_mint': pk.make_ramp(['#0E2A4C', '#14506A', '#1E8480', '#4CB89C', '#98E0BC', '#E4FADC']),
    'bs_dorm_coral': pk.make_ramp(['#34163C', '#702244', '#B83A4C', '#EC6C58', '#FFA884', '#FFE0C8']),
    'bs_dorm_gold': pk.make_ramp(['#402640', '#84482E', '#C88430', '#F4BC4C', '#FFE08C', '#FFF6D4']),
    'bs_dorm_blue': pk.make_ramp(['#161A4C', '#263A84', '#3C68BC', '#6C9CDC', '#AED0F0', '#EEF8FC']),
    'bs_dorm_leaf': pk.make_ramp(['#0E2440', '#144840', '#267646', '#5EA64C', '#AACE64', '#EEF2AC']),
})
WALL, GLASS, FAR, DESK, PAGE, FRAME, BULB, MINT, CORAL, GOLD, BLUE, LEAF = ('bs_dorm_' + w for w in (
    'wall', 'glass', 'far', 'desk', 'page', 'frame', 'bulb', 'mint', 'coral', 'gold', 'blue', 'leaf'))
YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUB = 6                                # samples a pixel, each way, for the solids


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=2.0):
    """Round tones to parts of a step, so that shapes stay crisp."""
    return np.round(np.asarray(step) * per) / per


class Tones:
    """A painting kept as ramp and step for each pixel, so that light is laid on along each material's own ramp and never turns grey."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def box(self, x0, y0, x1, y1, name, step):
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def dot(self, x, y, name, step):
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def on(self, *names):
        return np.isin(self.name, [self.names.index(n) for n in names if n in self.names])

    def sprite(self, rows, x0, y0, legend):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def image(self):
        im = np.zeros((N, N, 3))
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, self.step)[on]
        return im


def beat(k):
    """The shared three-frame beat: two frames that may change and one that holds; 32 poses a loop."""
    k %= FRAMES
    return k // 3 * 2 + min(k % 3, 1)


# ---- the plan of each version

PLAN = {
    True: dict(pane=(24, 5, 60, 33), desk=39, dy=0, book=26, mug=(50, 37), plant=(41, 34), steam=8),
    False: dict(pane=(7, -1, 66, 37), desk=43, dy=4, book=26, mug=(54, 41), plant=(42, 38), steam=5),
}


# ---- the window: night, blurred lights, drops

# the blurred lights: (column, row, radius, step of FAR at the heart)
LIGHTS = {
    True: ((30.4, 25.4, 2.9, 6.6), (36.6, 20.6, 2.0, 5.2), (27.0, 15.6, 2.0, 4.0), (43.6, 15.2, 2.3, 5.4)),
    False: ((14.6, 34.0, 2.4, 4.6), (28.6, 33.2, 3.0, 6.8), (34.6, 34.4, 1.8, 4.4), (38.8, 31.8, 2.4, 5.8)),
}


# the hall across the lawn, behind the rain: (column of its ridge, row of its ridge), and its windows, (column, row, step); the last belongs to someone else who is up late
HALL = {True: (48, 21), False: (45, 27)}
PANES = {
    True: ((40, 30, 2.8), (36, 26, 0.0)),
    False: ((33, 31, 2.4), (54, 33, 2.6), (39, 30, 0.0)),
}


def night(T, P, art, k):
    x0, y0, x1, y1 = P['pane']
    T.box(x0, y0, x1, y1, GLASS, whole(np.interp(YY, [y0, y1 - 12, y1], [1.4, 2.4, 3.4]), 4))
    hx, hy = HALL[art]
    slope = np.abs(XX - hx)
    for soft, step in ((0.0, 1.6), (1.0, 0.9)):
        T.put(T.on(GLASS) & (YY >= hy + soft + np.floor(0.34 * slope)) & (slope <= 14 - soft), GLASS, step)
    for i, (x, y, step) in enumerate(PANES[art]):
        if step == 0:
            step = 1.4 + 4.6 * pk.bump(k / FRAMES - 0.22, 0.7)
        T.box(x, y, x + 1, y + 2, FAR, whole(step))
        T.box(x, y + 1, x + 1, y + 1, FAR, whole(step + 0.6))
    for x, y, r, s in LIGHTS[art]:
        d = np.hypot(XX - x, YY - y)
        level = s * np.clip((r + 1.6 - d) / (r * 0.6 + 1.6), 0, 1)
        was = np.where(T.on(FAR), T.step, 0)
        T.put(T.on(GLASS, FAR) & (level > 0.7) & (level > was), FAR, whole(level, 4))


DROP = {                               # letters: k the dark lip, a .. d from the body to its light
    1: ['a', 'b'],
    2: ['a', 'b', 'd'],
    3: ['ka', 'ac', 'cd'],
    4: ['ka.', 'aab', 'acd', '.cd'],
}
SHADES = dict(k=1.0, a=4.0, b=5.2, c=6.8, d=9.2)

# still drops, (column, row, size), and the runs: two drops that meet, (column, upper row, lower row, first frame, last row)
STILL = {
    True: ((25, 8, 2), (33, 14, 3), (25, 22, 1), (27, 29, 2), (41, 21, 1), (34, 27, 2), (49, 20, 1), (31, 19, 1), (59, 22, 1), (33, 22, 1)),
    False: ((10, 5, 1), (9, 25, 1), (62, 8, 2), (58, 6, 1), (18, 30, 2), (14, 34, 1), (32, 28, 1), (41, 29, 1), (51, 30, 2), (47, 33, 1), (22, 34, 1), (12, 30, 1)),
}
# wet tracks that stay the whole loop, (column, first row, last row)
TRACKS = {
    True: ((27, 19, 28), (33, 5, 13), (41, 11, 20), (47, 5, 11), (25, 5, 7), (34, 19, 26), (60, 8, 18)),
    False: ((9, 14, 24), (62, 0, 7), (58, 0, 5), (22, 25, 28), (32, 26, 27), (51, 26, 29), (62, 24, 33), (18, 27, 29), (47, 29, 32)),
}
RUNS = {
    True: ((38, 11, 17, 42, 34), (29, 10, 18, 6, 34), (46, 11, 18, 24, 34), (59, 11, 17, 15, 34)),
    False: ((7, 8, 15, 42, 38), (37, 28, 31, 6, 38), (25, 28, 31, 24, 38), (62, 17, 22, 15, 38)),
}


def drop(T, pane, x, y, size):
    rows = DROP[size]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            px, py = x + i, y + j
            if ch in SHADES and pane[0] <= px <= pane[2] and max(0, pane[1]) <= py <= pane[3]:
                T.dot(px, py, GLASS, SHADES[ch])


def run(T, pane, k, x, upper, lower, start, last):
    """One run of water, as a function of the frames since it began, so that it closes the loop by itself: the upper drop lets go, slides to the lower one, the two wait as one fat drop, then run down the pane in steps of 3 px. A few beads stay behind and dry. Both places then fill again, a size at a time, and are full before the next start."""
    s = beat(k - start)                # poses since the drop let go; 32 in a loop
    meet = lower - upper - 2
    steps = [min(meet, 2 * i) for i in range(1, 9) if 2 * (i - 1) < meet]
    path = [upper + d for d in steps] + [lower - 1] * 2
    y = lower + 2
    while y <= last + 3:
        path.append(y)
        y += 3
    gone = len(path)
    if s < gone:
        if s < len(steps) - 1:
            drop(T, pane, x, lower, 2)
        drop(T, pane, x, path[s], 3 if s < len(steps) - 1 else 4)
    for r in range(upper + 2, min(last, pane[3]) + 1):                 # the wet track, with beads, drying by steps
        born = next((p for p, q in enumerate(path) if q > r), gone)
        if born <= s < born + 12 and 0 <= r < N:
            bead = r % 5 == 3
            T.step[r, x] = min(9, T.step[r, x] + (3.6 if bead else 2.0) * (1 if s < born + 6 else 0.5))
    if s >= 18:
        drop(T, pane, x, upper + (s < 26), 1 if s < 22 else 2 if s < 26 else 3)
    if s >= 20:
        drop(T, pane, x, lower, 1 if s < 25 else 2)


def window(T, P, art, k):
    x0, y0, x1, y1 = P['pane']
    T.box(x0 - 2, y0 - 2, x1 + 2, y1 + 2, FRAME, 4.0)
    T.box(x0 - 2, y0 - 2, x0 - 2, y1 + 2, FRAME, 5.4)
    T.box(x0 - 2, y0 - 2, x1 + 2, y0 - 2, FRAME, 5.4)
    T.box(x0 - 1, y0 - 1, x1 + 1, y1 + 1, FRAME, 2.2)
    night(T, P, art, k)
    for x, a, b in TRACKS[art]:
        for y in range(a, b + 1):
            T.step[y, x] = min(9, T.step[y, x] + (1.4 if (y - a) % 5 == 4 else 2.2))
    for x, y, size in STILL[art]:
        drop(T, P['pane'], x, y, size)
    for r in RUNS[art]:
        run(T, P['pane'], k, *r)
    # the sill
    T.box(x0 - 4, y1 + 2, x1 + 2, y1 + 2, FRAME, 6.4)
    T.box(x0 - 4, y1 + 3, x1 + 2, y1 + 3, FRAME, 3.4)


# ---- fairy lights: one wire; (column, row) of its nails, with the sag between them, and the bulbs along it

WIRE = {
    True: (((-5, 2), (23, 1), 9.0), ((23, 1), (70, 0), 8.0)),
    False: (((-1, 40), (4, 0), 0.0), ((4, 0), (72, 0), 1.3)),
}


def wire(art):
    """The wire's pixels in order, one or more a column."""
    out = []
    for (x0, y0), (x1, y1), sag in WIRE[art]:
        n = 4 * max(abs(x1 - x0), abs(y1 - y0))
        for i in range(n + 1):
            t = i / n
            side = 1.6 * np.sin(5.2 * t + 0.6) if sag == 0 else 0      # a hanging end wanders a little
            p = (int(np.floor(x0 + (x1 - x0) * t + side + 0.5)), int(np.floor(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t) + 0.5)))
            if not out or out[-1] != p:
                out.append(p)
    return out


GAPS = (6, 7, 5, 8, 6, 5, 7, 8, 5, 6, 7, 6, 5)


def fairy(T, art, k):
    path = [p for p in wire(art) if 0 <= p[0] < N and 0 <= p[1] < N]
    i, places = 3, []
    n = 0
    while i < len(path):
        if abs(path[i][0] - 23) > 3 if art else path[i][1] < 31:       # none beside the nail or the lamp's elbow
            places.append(path[i])
        i += GAPS[n % len(GAPS)]
        n += 1
    for x, y in path:
        T.dot(x, y, WALL, 1.0)
    glow = np.zeros((N, N))
    lit = []
    for j, (x, y) in enumerate(places):
        still = not art and 8 <= x <= 56 and y < 30
        up = 0.4 if still else pk.bump(k / FRAMES - (j * 5 % len(places)) / len(places), 0.6)
        side = (1, 0, -1, 0)[j % 4]
        lit.append((x, y, up, side, j))
        d = np.hypot(XX - x - 0.3 * side, YY - y - 1)
        glow = np.maximum(glow, (1.9 + 1.0 * up) * np.exp(-(d / 2.5) ** 2))
    if not art:                                                        # no glow reaches the digits
        glow[4:26, 12:52] = 0
    on = T.on(WALL, GLASS, FRAME)
    T.step[on] = np.clip(T.step + whole(glow), 0, 9)[on]
    for x, y, up, side, j in lit:
        T.dot(x, y + 1, BULB, 7.6 + 1.8 * up)
        if j % 3 != 2:
            T.dot(x + (side if j % 3 else 0), y + (1 if side and j % 3 else 2), BULB, 5.2 + 1.8 * up)


# ---- steam

def breath(k):
    """The breath of air, 0 to 1: it lifts the page and leans the steam."""
    return pk.hold(k % FRAMES, FRAMES, (21, 28), (31, 41))


def steam(T, P, art, k):
    """Two unlike wisps, as steps on the glass's own ramp: their bends climb two lengths a loop, so they close by themselves."""
    mx, my = P['mug']
    phase = beat(k) / 32
    h = my - YY
    u = np.clip(h / (my - P['steam']), 0, 1)
    lean = 2.2 * breath(k // 3 * 3) * u ** 1.5
    a = np.zeros((N, N))
    for x0, amp, length, off, tall, wide in ((mx + 2.4, 1.5 if art else 1.3, 17.0, 0.0, 1.0, 1.0), (mx + 6.6, 0.8, 12.0, 0.1, 0.5, 0.8)):
        c = x0 + lean + (1.4 if art else 2.6) * np.minimum(1, h / 12) + amp * np.minimum(1, h / 6) * np.sin(2 * np.pi * (h / length - 2 * phase + off))
        v = np.exp(-((XX - c) / (wide + 0.07 * np.maximum(h, 0))) ** 2)
        v = v * np.clip((tall - u) / 0.45, 0, 1) * (0.78 + 0.22 * np.sin(2 * np.pi * (h / 11.0 - 2 * phase + 2 * off)))
        a = np.maximum(a, v * (h > 0))
    lift = np.where(a > 0.7, 4.2, np.where(a > 0.45, 3.0, np.where(a > 0.22, 1.6, 0)))
    lift = np.where(T.on(FRAME), lift * 0.4, lift)                     # faint across the pale sill, where two wisps would draw small crosses
    on = T.on(GLASS, FRAME, WALL) & (lift > 0) & (XX <= P['pane'][2])
    far = T.on(FAR) & (lift > 0)
    T.step[on] = np.maximum(T.step, np.minimum(8, T.step + lift))[on]
    T.step[far] = np.minimum(8, T.step + lift * 0.6)[far]


# ---- the room

def solid(T, inside, name, tone):
    """Paint where a shape covers at least half of a pixel. inside(x, y) -> mask, tone(x, y) -> step."""
    o = (np.arange(SUB) + 0.5) / SUB - 0.5
    c = sum(inside(XX + a, YY + b) for a in o for b in o) / SUB ** 2
    T.put(c >= 0.5, name, whole(tone(XX, YY) if callable(tone) else tone))


def rod(x0, y0, x1, y1, r):
    def inside(x, y):
        t = np.clip(((x - x0) * (x1 - x0) + (y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1)
        return np.hypot(x - x0 - t * (x1 - x0), y - y0 - t * (y1 - y0)) <= r
    return inside


def lamp(T, P):
    d = P['dy']
    solid(T, lambda x, y: ((x - 9) / 6.2) ** 2 + ((y - 48.5 - d) / 2.3) ** 2 <= 1, MINT, 2.0)
    solid(T, lambda x, y: ((x - 9) / 5.8) ** 2 + ((y - 47.5 - d) / 1.8) ** 2 <= 1, MINT, lambda x, y: 4.4 + 0.25 * (x - 9))
    solid(T, rod(8.5, 46.5 + d, 4, 31 + d, 0.85), MINT, lambda x, y: 5.0)
    solid(T, rod(4, 31 + d, 12.5, 25.5 + d, 0.85), MINT, lambda x, y: 5.6)
    solid(T, lambda x, y: np.hypot(x - 4, y - 31 - d) <= 1.5, GOLD, 5.6)
    ax, ay, bx, by = 12.0, 24.5 + d, 18.5, 31.0 + d
    ln = np.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / ln, (by - ay) / ln

    def along(x, y):
        return (x - ax) * ux + (y - ay) * uy, -(x - ax) * uy + (y - ay) * ux

    def shade(x, y):
        a, c = along(x, y)
        return (a >= -0.5) & (a <= ln) & (np.abs(c) <= 2.3 + 4.2 * np.clip(a / ln, 0, 1) ** 0.8)

    def mouth(x, y):
        a, c = along(x, y)
        return ((a - ln) / 2.2) ** 2 + (c / 6.5) ** 2 <= 1

    solid(T, shade, MINT, lambda x, y: 5.4 - 0.45 * along(x, y)[1])
    solid(T, mouth, BULB, lambda x, y: 9.6 - 0.35 * np.abs(along(x, y)[1]))


def wood(T, P, art):
    t, d = P['desk'], P['dy']
    cx, cy = 26.0, 49.0 + d
    glow = np.exp(-(((XX - cx) / 23) ** 2 + ((YY - cy) / 9.5) ** 2) ** 1.4)
    grain = np.array([[0.5 * (pk.vnoise(x, y * 5, 9.0, 4) > 0.62) for x in range(N)] for y in range(N)])
    T.put(YY >= t, DESK, whole(2.4 + 5.6 * glow - grain))
    T.box(0, t, 63, t, DESK, 2.0)
    T.put(YY >= 58 + d // 2, DESK, whole(np.interp(np.abs(XX - 22), [0, 34], [5.0, 2.4])))
    T.put(YY >= 59 + d // 2, DESK, whole(np.interp(np.abs(XX - 22), [0, 34], [2.6, 1.4])))


STACK = [
    '...tttttttttttttt.',
    '..tTTTTTTTTTTTTTTt',
    '..cCCcCCCCCCCcCCCc',
    '..cccccccccccccccc',
    'gGGGgGGGGGGGgGGG..',
    'gGGGgGGGGGGGgGGG..',
    'gggggggggggggggg..',
    '.bBBBbBBBBBBbBBBBb',
    '.bBBBbBBBBBBbBBBBb',
    '.bbbbbbbbbbbbbbbbb']
MUG = [
    '..rrrrr...',
    '.rttttTr..',
    'rttttttTr.',
    'lrrrrrrrd.',
    'lllmmmmddd',
    'lllmmmmd.d',
    'bbbbbbbe.d',
    'lllmmmmddd',
    'lllmmmmd..',
    '.llmmmd...']
PLANT = [
    '...f......',
    '..ff...l..',
    'l..fl.ll..',
    'll.ffllf..',
    '.lf.flf.ll',
    '..lfflffl.',
    '...lfff...',
    '..pppppp..',
    '..pPPqqq..',
    '...PPqq...',
    '...pqqq...']
CARDS = ((2, 17, ['wwwwwww', 'wbbbbbw', 'wbbgbbw', 'wbmbbbw', 'wmmmnbw', 'wmmnnnw', 'wwwwwww']),
         (11, 14, ['wwwwww', 'wccccw', 'wcgccw', 'wccccw', 'wccucw', 'wcuutw', 'wuuttw', 'wwwwww']))


def things(T, P, art, k):
    d = P['dy']
    if art:
        for x, y, rows in CARDS:
            T.sprite(rows, x, y, dict(w=(PAGE, 6.0), b=(BLUE, 5.0), g=(GOLD, 6.0), m=(MINT, 4.0), n=(MINT, 2.8), c=(CORAL, 5.4), t=(WALL, 2.6), u=(WALL, 4.4)))
    x, y = P['plant']
    T.sprite(PLANT, x, y - 10, dict(f=(LEAF, 3.4), l=(LEAF, 5.6), p=(CORAL, 4.0), P=(CORAL, 5.6), q=(CORAL, 3.2)))
    T.sprite(STACK, 21, 33 + d, dict(t=(MINT, 4.6), T=(MINT, 5.6), C=(CORAL, 6.0), c=(CORAL, 4.2), G=(GOLD, 6.4), g=(GOLD, 4.4), B=(BLUE, 5.0), b=(BLUE, 3.4)))


QUILT = ['jlmj', 'mjnl', 'lmjm']        # the squares' coloured halves: j coral, l blue, m gold, n mint; the other half is cream
HEM = (52, 51, 51, 51, 51, 52, 52, 51, 51, 51, 50, 50, 51, 51, 51, 52, 51, 51)      # its upper edge, from column 46


def quilt(T, P):
    """The end of the bed beside the desk: a post with a round knob, the rail, and a patchwork quilt thrown over it, hanging in soft upright folds."""
    d = P['dy'] // 2
    T.box(43, 53 + d, 47, 55 + d, DESK, 4.0)
    T.box(43, 53 + d, 47, 53 + d, DESK, 6.0)
    for x, up in ((42, 2.4), (43, 1.0), (44, -1.2)):
        T.box(x, 51 + d, x, 63, DESK, 5.0 + up)
    T.sprite(['aab', 'abb', 'abc', '.c.'], 42, 48 + d, dict(a=(DESK, 8.8), b=(DESK, 6.8), c=(DESK, 4.4)))
    legend = dict(j=(CORAL, 4.8), l=(BLUE, 4.2), m=(GOLD, 5.2), n=(MINT, 4.4))
    for i, top in enumerate(HEM):
        for y in range(top + d, N):
            down = y - top - d
            row, u, w = QUILT[min(2, down // 5)], i % 5, down % 5
            name, step = legend[row[i // 5]] if u <= w else (PAGE, 6.2)
            fold = min(abs(i - f - 0.4 * down) for f in (5.5, 12.5))    # two slanting folds
            edge = 1.0 if down == 0 else 0.0
            T.dot(46 + i, y, name, whole(step + edge - (1.3 if fold < 0.8 else 0) - 0.07 * i - 0.04 * down))


# ---- the open book

# the pages' bars, (row of the page, where each side's begins and ends): pale level strokes, nobody's words
BARS = {-1: ((6, 0.2, 0.86), (8, 0.2, 0.6)), 1: ((2, 0.22, 0.84), (4, 0.22, 0.88), (6, 0.22, 0.7))}
PLATE = ['bbgbb', 'bbbbb', 'mbbmm', 'mmmmm']   # a small picture: a sun over hills


def leaf(u, v, lift):
    """Where a point of a page lies: u from the gutter (0) to its outer edge (1), v from the far edge (0) to the near one (1)."""
    hump = 2.3 * (u / 0.25) * np.exp(1 - u / 0.25)
    if lift <= 0:
        return u, hump
    turn = lift * (0.2 + 0.75 * u ** 1.5) * (0.85 + 0.15 * v)          # the sheet curls up toward its free edge
    return u * np.cos(turn), hump + u * 10.5 * np.sin(turn)


def book(T, P, lift=0.0):
    cx, y0 = P['book'], 45.0 + P['dy']
    far, near, deep = 11.4, 13.8, 9.5
    side = np.abs(XX - cx) <= 12.4 + 0.2 * (YY - y0)
    T.put(side & (YY >= y0 + 1) & (YY <= y0 + deep + 1), CORAL, 3.4)
    T.put(side & (YY >= y0 + 6) & (YY <= y0 + deep) & (np.abs(XX - cx) <= 13.4), PAGE, 5.0)
    n = 26
    count, total = np.zeros((N, N)), np.zeros((N, N))

    def sheet(side, lift):
        count[:], total[:] = 0, 0
        for a in (np.arange(n * 8) + 0.5) / (n * 8):
            for b in (np.arange(n * 5) + 0.5) / (n * 5):
                x, h = leaf(a, b, lift)
                px = cx + 0.5 + side * x * (far + (near - far) * b)
                py = y0 + deep * b - h
                i, j = int(np.floor(px)), int(np.floor(py))
                if 0 <= i < N and 0 <= j < N:
                    count[j, i] += 1
                    total[j, i] += tone(side, a, b, lift)
        on = count >= 10
        T.put(on, PAGE, whole(np.where(on, total / np.maximum(count, 1), 0)))

    def tone(side, a, b, lift):
        s = 8.0 + 0.5 * side - 3.2 * np.exp(-a / 0.09) - 0.9 * a * (side > 0)
        for r, i, j in BARS[side]:
            if lift <= 0.4 and int(b * deep) == r and i <= a <= j:
                s -= 1.5
        if lift > 0:
            s += lift * (1.2 - 0.6 * (a > 0.9))
        return s

    sheet(-1, 0)
    T.sprite(PLATE, cx - 9, int(y0) + 1, dict(b=(BLUE, 6.0), g=(GOLD, 6.6), m=(MINT, 5.4)))
    sheet(1, 0)
    if lift > 0:                                                       # the raised sheet's shadow, then the sheet
        under = T.on(PAGE) & (XX >= cx + 4) & (XX <= cx + 14) & (YY >= y0 - 1) & (YY <= y0 + deep)
        T.step[under] -= whole(2.2 * lift * np.clip((XX - cx - 2) / 8, 0, 1))[under]
        sheet(1, lift)


def lifted(k):
    """How far the right page has curled up: five poses on the way up and six down, held on the beat."""
    return round(breath(k // 3 * 3 + min(k % 3, 1)) * 5) / 5


def picture(art, k=0):
    P = PLAN[art]
    T = Tones()
    lampy = np.exp(-(((XX - 12) / 13) ** 2 + ((YY - 34 - P['dy']) / 12) ** 2))
    T.put(YY < N, WALL, whole(np.interp(YY, [0, 40], [2.4, 3.2]) + 3.2 * lampy))
    window(T, P, art, k)
    fairy(T, art, k)
    steam(T, P, art, k)
    wood(T, P, art)
    things(T, P, art, k)
    lamp(T, P)
    book(T, P, lifted(k))
    T.sprite(MUG, *P['mug'], dict(r=(FRAME, 8.6), t=(CORAL, 2.0), T=(CORAL, 3.4), l=(FRAME, 8.8), m=(FRAME, 7.2), d=(FRAME, 5.0), b=(BLUE, 5.8), e=(BLUE, 3.8)))
    quilt(T, P)
    return T.image()


def paint_version(v):
    frames = []
    for k in range(FRAMES):
        im = picture(v.art, k)
        frames.append({(x, y): hexc(tuple(int(c + 0.5) for c in im[y, x])) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'evening')


def ground():
    """The face's window as stops of (row, colour), for the check of the text."""
    im = picture(False)
    return [(y, hexc(tuple(int(c + 0.5) for c in im[y, 31]))) for y in range(26)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'night': ground()})
    pk.finish(problems, code)
