"""burano: brightly painted fishermen's houses along a canal on the island of Burano, with washing on a line and a small boat puttering past.

The picture. A clear summer morning, the sun high on the left under a deep blue sky. Five low houses stand wall to wall along a pale stone quay, violet, sunflower, cobalt, raspberry and leaf green, each with a low
terracotta roof, white-framed windows, shutters and a plain door; one door has a striped curtain. The fronts are in the sun. Where the row ends the green house turns its side away into cool shade and the canal bends off
past it to a few more houses in the distance. The canal runs along the front, green-blue, with every house's colour broken into level pieces in it. A line of washing hangs along the fronts, posts lean out of the water and
a small boat is moored at the quay.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, 32 poses). An open wooden motor boat with one person at the tiller goes by to the right and leaves; its wake spreads, shakes the reflections and
rocks the moored boat, and the water calms. One breath of air takes the washing, piece after piece. Someone opens a pair of shutters, leans out to look along the canal, and closes them. Then the boat's next round begins.

How the loop closes: the boat goes 4 px a pose round a lap of 128 px, so it is out of sight for 10 poses and there is never a second one; frame 0 finds it in the middle of the canal. Everything that its wake does depends
only on the poses since its stern went by.

The face. The roofs sit lower and the clock and date lie on plain sky; only the violet house rises beside them, at the left edge. Nothing at x 10-54 above row 28 changes.

Helpers of its own: house, window, shutters, curtain (a front from a table of parts), reflect and slip (level pieces of each house's colour, and how a wake shakes them), WASH with washing, BOAT with its wake, MOORED.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'burano'
FRAMES, SPEED = 48, 200
META = {"title": "Burano", "category": "creative",
        "description": "Brightly painted fishermen's houses line a canal on the Venetian lagoon, washing stirs on the line and a little wooden boat putters past. "
                       "#burano #italy #pixelart"}
TEXT = ('#FFF9E2', '#FFE27A')         # warm white and pale sun yellow on deep blue

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # deep summer sky, from the top of the panel (0) to the haze over the roofs (10)
    'is_burano_sky': pk.make_ramp(['#0C3C94', '#144CAA', '#1E60C0', '#3C86DC', '#7CB8F0', '#CCE8F8']),
    # the canal: deep blue-green (0-2), green-blue (3-5), clear aqua (6-8), foam (9-10)
    'is_burano_canal': pk.make_ramp(['#06304C', '#0A4C68', '#107088', '#2C9CA8', '#84D4CC', '#F4FFF4']),
    # house paints: cool shade (0-3), the colour in the sun (5-6), its bleached edge (8-10)
    'is_burano_violet': pk.make_ramp(['#281C68', '#4C34A0', '#8450D0', '#B488EC', '#E8D4FC']),
    'is_burano_sunflower': pk.make_ramp(['#7C4020', '#C87C18', '#FFC01C', '#FFDC60', '#FFF4B8']),
    'is_burano_cobalt': pk.make_ramp(['#101C64', '#183498', '#2454D4', '#5890F4', '#B4D4FC']),
    'is_burano_raspberry': pk.make_ramp(['#480C48', '#8C1858', '#DC2464', '#F86890', '#FFC4CC']),
    'is_burano_green': pk.make_ramp(['#0C3C50', '#146454', '#30A448', '#80D058', '#DCF4A8']),
    'is_burano_orange': pk.make_ramp(['#64203C', '#B0402C', '#F47820', '#FFAC54', '#FFE0A8']),
    # roof tiles
    'is_burano_tile': pk.make_ramp(['#501C38', '#90342C', '#CC5C38', '#F09060', '#FFD0A0']),
    # pale aqua linen
    'is_burano_linen': pk.make_ramp(['#1C5890', '#4898C0', '#90D4E0', '#D0F4F0', '#FFFFFC']),
    # quay stone: blue shade (0-3), warm grey to cream in the sun (5-10)
    'is_burano_stone': pk.make_ramp(['#3C4878', '#7880A8', '#C0B8BC', '#F0DEC4', '#FFF8E4']),
    # white paint and linen
    'is_burano_white': pk.make_ramp(['#5468B0', '#8CA4D8', '#C8D8F0', '#F8F4EC', '#FFFFF8']),
    # shutters and doors: bottle green; brown
    'is_burano_shutter': pk.make_ramp(['#06282C', '#0A4838', '#147048', '#44A460', '#A8DC90']),
    'is_burano_wood': pk.make_ramp(['#2C1830', '#583038', '#945038', '#D08C54', '#F8D094']),
    # window glass and dark rooms
    'is_burano_glass': pk.make_ramp(['#0C1440', '#182C64', '#2C5490', '#6498C8', '#C8E8F4']),
    'is_burano_skin': pk.make_ramp(['#4C2430', '#8C4C3C', '#CC8458', '#F4B484', '#FFE0C0']),
})
SKY, SEA, STONE, TILE, WHITE, GLASS = ('is_burano_' + n for n in ('sky', 'canal', 'stone', 'tile', 'white', 'glass'))
WOOD, SHUT, SKIN = 'is_burano_wood', 'is_burano_shutter', 'is_burano_skin'
PAINT = {c[0]: 'is_burano_' + c for c in ('violet', 'sunflower', 'cobalt', 'raspberry', 'green', 'orange')}


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


class Tones:
    """A painting kept as a ramp and a step for each pixel. A step of -1: nothing there."""

    def __init__(self, other=None):
        self.px = dict(other.px) if other else {}

    def dot(self, x, y, name, step):
        x, y = int(x), int(y)
        if 0 <= x < N and 0 <= y < N:
            self.px[(x, y)] = (name, min(10.0, max(0.0, step)))

    def box(self, x0, y0, w, h, name, step):
        for y in range(y0, y0 + h):
            for x in range(x0, x0 + w):
                self.dot(x, y, name, step)

    def sprite(self, rows, x0, y0, inks):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in inks:
                    self.dot(x0 + i, y0 + j, *inks[ch])

    def shade(self, x, y, by):
        if (x, y) in self.px:
            name, s = self.px[(x, y)]
            self.dot(x, y, name, s - by)


# ---- the houses

def window(T, x, y, w, h, shut=SHUT, leaf=1, frame=True):
    """A window: x, y its top left pane. White lintel, sill and sides, the glass lighter at its top left, and open shutters `leaf` px wide."""
    if frame:
        T.box(x - 1, y - 1, w + 2, h + 2, WHITE, 8.0)
        for i in range(-1, w + 1):
            T.dot(x + i, y + h, WHITE, 5.4)
    for j in range(h):
        for i in range(w):
            T.dot(x + i, y + j, GLASS, 5.6 if i == 0 and j < h - 2 else 2.0)
    for s in range(leaf):
        for j in range(-1, h + 1):
            T.dot(x - 2 - s, y + j, shut, 5.8 if j % 2 else 4.8)
            T.dot(x + w + 1 + s, y + j, shut, 5.0 if j % 2 else 4.0)


def closed(T, x, y, w, h, shut=SHUT):
    """The same window with its shutters closed: two leaves with a dark line between them."""
    T.box(x - 1, y - 1, w + 2, h + 2, WHITE, 8.0)
    for j in range(h):
        for i in range(w):
            T.dot(x + i, y + j, shut, 2.0 if i == w // 2 else 5.4 if i < w // 2 else 4.4)


def door(T, x, foot, w, h, name, step, curtain=None):
    """A plain door in a white frame, its last row on `foot`; curtain: the two colours of a striped one hung in front."""
    if not curtain:
        T.box(x - 1, foot - h, w + 2, h + 1, WHITE, 7.6)
    else:
        T.box(x, foot - h, w, 1, WOOD, 3.0)
    for j in range(h):
        for i in range(w):
            if curtain:
                T.dot(x + i, foot - j, *curtain[i % 2])
            else:
                T.dot(x + i, foot - j, name, step - (1.6 if i == w - 1 or j == h - 1 else 0))


def house(T, P, h):
    """One house. x, w: the columns of its front; eave: its first row of wall; roof: rows of tiles; paint; side: columns of shaded wall turned away at its right, clear above a lower neighbour or at the row's end."""
    x0, w, top, foot, name = h['x'], h['w'], h['eave'], P['foot'], PAINT[h['paint']]
    lit = h.get('lit', 5.4)
    for y in range(top, foot + 1):
        for x in range(x0, x0 + w):
            s = lit + (0.5 if x == x0 else 0)
            if y < top + 2:
                s = lit - (2.6 if y == top else 1.2)                      # the shadow under the eaves
            if y == foot:
                s = lit - 1.6                                             # the damp foot of the wall
            T.dot(x, y, name, s)
    for s in range(h.get('side', 0)):
        for y in range(top, h.get('to', foot) + 1):
            T.dot(x0 + w + s, y, name, h.get('dark', 2.2))
    side = h.get('side', 0)
    rows = h['roof']
    for j in range(rows):                                                 # the roof: a low slope of tiles, its ends drawn in as it rises
        a, b = x0 - (j == 0 and h.get('over', 0)) + j, x0 + w + side - 1 - j
        a = min(a, x0) if h.get('joined') else a
        for x in range(a, b + 1):
            s = 6.2 + (0.9 if (x - x0) % 3 == 0 else 0) + (0.8 if j == rows - 1 else 0)
            if j == 0:
                s = 3.2 if (x - x0) % 3 == 1 else 4.4                     # the ends of the gutter tiles
            if x > x0 + w - 1 - j // 2:
                s -= 2.4
            T.dot(x, top - 1 - j, TILE, s)
    for cx, cw, ch in h.get('chimney', ()):
        y1 = top - rows + 1
        for j in range(ch):
            for i in range(cw):
                T.dot(cx + i, y1 - j, WHITE if j < ch - 1 else TILE, (6.6 if i < cw - 1 else 2.6) if j < ch - 1 else (5.6 if i < cw - 1 else 3.2))
    for part in h['parts']:
        kind, a = part[0], part[1:]
        if kind == 'window':
            window(T, x0 + a[0], top + a[1], a[2], a[3], **(a[4] if len(a) > 4 else {}))
        elif kind == 'low':                                               # a ground-floor window, counted up from the foot
            window(T, x0 + a[0], foot - a[1], a[2], a[3], **(a[4] if len(a) > 4 else {}))
        elif kind == 'door':
            door(T, x0 + a[0], foot, a[1], a[2], a[3], a[4], a[5] if len(a) > 5 else None)


def pot(T, x, foot, w):
    """A clay pot of red geraniums standing on the quay against a wall."""
    T.box(x, foot - 1, w, 2, TILE, 4.6)
    T.dot(x + w - 1, foot, TILE, 2.8)
    for i, j, n, s in ((0, 2, SHUT, 5.6), (1, 2, SHUT, 4), (-1, 3, SHUT, 5), (0, 3, PAINT['r'], 6.2), (1, 3, SHUT, 5.4), (1, 4, PAINT['r'], 5.4)):
        T.dot(x + i, foot - j, n, s)


def cloud(T, x, y):
    """One small fair-weather cloud: unlike heads over a flat base."""
    for j, (a, b) in enumerate(((3, 5), (1, 7), (-1, 8), (-4, 10))):
        for i in range(a, b + 1):
            T.dot(x + i, y + j, WHITE, 8.2 - 1.2 * j - (1.2 if i > b - 2 else 0))


def far_side(T, P):
    """Past the end of the row: the canal bends away to a few more houses, small and hazy."""
    x0, foot = P['bend'], P['far']
    for x, w, up, c in P['farhouses']:
        for y in range(foot - up, foot):
            for i in range(w):
                T.dot(x + i, y, PAINT[c], 6.6 if i < w - 1 else 4.4)
        for i in range(w):
            T.dot(x + i, foot - up - 1, TILE, 6.8)
        T.dot(x + 1, foot - up + 2, GLASS, 3.6)
        T.dot(x + 1, foot - up + 3, GLASS, 3.6)
    for x in range(x0, N):
        T.dot(x, foot, STONE, 7.0)


def quay(T, P):
    """The quay: a pale level edge in the sun, a face of big stones in half shade and a dark wet line at the water."""
    y0, end = P['foot'] + 1, P['bend'] - 1
    for y in range(y0, P['water']):
        for x in range(0, end + 1):
            j = y - y0
            if j < P['walk']:
                s = 7.6 if j < P['walk'] - 1 else 9.2
            elif y == P['water'] - 1:
                s = 1.0
            else:
                s = 4.6 if (x * 7 + j * 5) % 11 else 3.6
            T.dot(x, y, STONE, s - (3.0 if x > end - 2 else 0) * (y < P['water'] - 1))


# ---- the water

def h01(*a):
    v = np.sin(sum(q * m for q, m in zip(a, (127.1, 311.7, 74.7)))) * 43758.5453
    return float(v - np.floor(v))


def reflect(P):
    """The still canal: {(x, y): (ramp, step)}. Level water in broad tones, and under each house level pieces of its colour, whole near the quay and more broken toward us."""
    T = Tones()
    top = P['water']
    for y in range(P['far'] + 1, N):
        for x in range(N + 8):
            j = y - top
            s = 3.4 + (0.5 if (y // 2) % 2 else 0) - 0.05 * max(0, j)
            T.px[(x, y)] = (SEA, s)
            T.px[(x - 8, y)] = T.px.get((x - 8, y), (SEA, s))
    for x, w, up, c in P['farhouses']:
        for y, a, b in ((P['far'] + 1, 0, w), (P['far'] + 3, 1, w), (P['far'] + 4, 0, w - 1)):
            for i in range(a, b):
                T.px[(x + i, y)] = (PAINT[c], 4.2)
    rows = range(top, N)
    for h in P['houses']:
        a0, a1 = h['x'], h['x'] + h['w'] - 1
        for y in rows:
            j = y - top
            if j < 1:
                continue
            gone = j / (N - top)
            # each row: the house's width drawn in or out at both ends, cut by one or two gaps of clear water
            a = a0 + round((h01(y, a0, 1) - 0.35) * 3.4)
            b = a1 - round((h01(y, a0, 2) - 0.35) * 3.4)
            if h01(y, a0, 3) < 0.12 + 0.34 * gone:
                cut = a + int(h01(y, a0, 4) * max(1, b - a - 2))
                if cut - a > b - cut:
                    b = cut
                else:
                    a = cut + 2
            if h01(y, a0, 6) < 0.5 * gone * gone:
                continue
            g = a + 2 + int(h01(y, a0, 5) * max(1, b - a - 4)) if h01(y, a0, 7) < 0.35 + 0.5 * gone and b - a > 6 else None
            for x in range(a, b + 1):
                if g is not None and g <= x < g + 2 + (gone > 0.5):
                    continue
                T.px[(x, y)] = (PAINT[h['paint']], h.get('glass', 3.9) - 0.5 * ((y // 2) % 2) - 0.5 * gone)
        for (wx, wj, wl) in h.get('gleam', ()):                             # its white frames, as short pale pieces
            for i in range(wl):
                T.px[(a0 + wx + i, top + wj)] = (WHITE, 4.6)
    for x in range(-8, P['bend']):                                          # the quay's own dark foot
        T.px[(x, top)] = (SEA, 1.2)
    return T.px


# ---- the passing boat: 128 px a lap, 4 px a pose

LAP, STEP = 128, 4
# w pale wooden rail, i the dark inside, t thwarts, b planks, B planks in shade, u a blue band, k the waterline, m motor, M its cowl
# h hair, f skin, r shirt, R its shaded side, q trousers, a the arm on the tiller
BOAT = ['......hhh.............',
        '......hff.............',
        '......hff.............',
        '.....rrrR.............',
        '....rrrrR.............',
        '...a.rrrR...........ww',
        '..ff.rrrRwwwwwwwwwwwiw',
        'MMwiiqqqqqiittiiittiw.',
        'MMwwwwwwwwwwwwwwwwwww.',
        '.mbbbbbbbbbbbbbbbbbb..',
        '.muuuuuuuuuuuuuuuuu...',
        '..BBBBBBBBBBBBBBBB....',
        '...kkkkkkkkkkkkk......']
INKS = dict(w=(WOOD, 9.0), i=(WOOD, 1.2), t=(WOOD, 7.4), b=(WOOD, 6.0), B=(WOOD, 3.4), u=('is_burano_cobalt', 3.0), k=(SEA, 0.0), m=(GLASS, 2.6), M=(WHITE, 4.6),
            h=(WOOD, 0.8), f=(SKIN, 6.8), r=(WHITE, 8.2), R=(WHITE, 4.0), q=(GLASS, 2.0), a=(WHITE, 6.0))
LONG = 22


def stern(P, p):
    """The column of the boat's stern at pose p; it runs from 64 on round to -LAP + 64 out of sight."""
    return (P['boat'][0] + STEP * p + 64) % LAP - 64


def since(P, p, x):
    """Poses since the boat's stern went by column x (0 or more), within one lap."""
    return ((P['boat'][0] + STEP * p - x) % LAP) / STEP


def slip(P, p, x, y):
    """How far the reflections at (x, y) are pushed aside: pairs of rows swing one way and back as the wake passes, less and less, and are still again."""
    far = abs(y - P['boat'][1]) * 0.35
    t = since(P, p, x) - far
    if t < 0 or t > 15:
        return 0
    return int(round(2.6 * ease(t / 2) * (1 - ease((t - 2) / 13)) * np.sin(t * 0.85 + (y // 2) * 2.1)))


def water(T, P, p, still):
    for y in range(P['far'] + 1, N):
        for x in range(N):
            if x < P['bend'] and y < P['water']:
                continue
            T.px[(x, y)] = still[(min(N + 7, max(-8, x + slip(P, p, x, y))), y)]


def wake(T, P, p):
    """Foam where the stern has been: two arms of short level dashes that part slowly and fade with age, and a little white at the motor."""
    y0 = P['boat'][1]
    for side in (-1, 1):
        for x in range(N):
            t = since(P, p, x)
            if t > 8:
                continue
            away = 0.2 + t * (0.52 if side > 0 else 0.46)
            y = int(round(y0 + side * away))
            if (x + (3 if side > 0 else 0)) % 8 < 5 - (t > 4) and y >= P['water'] + 1:
                T.dot(x, y, SEA, 9.4 - 0.45 * t)
    x = stern(P, p)
    for i, s in ((-1, 9.8), (-2, 9.2), (-3, 8.6)):
        T.dot(x + i, y0, SEA, s)
    for i in (0, 1, -1):
        T.dot(x + i, y0 + 1, SEA, 8.4)


def boat(T, P, p):
    x, y = stern(P, p), P['boat'][1]
    if x >= N or x <= -LONG:
        return
    for row, a, b, name, s in ((1, 3, 17, WOOD, 3.0), (2, 5, 12, WOOD, 2.6), (2, 14, 19, WHITE, 4.4), (3, 4, 9, WHITE, 3.0), (3, 11, 16, WOOD, 2.8)):
        for i in range(a, b):
            if y + row < N:
                T.dot(x + i, y + row, name, s)
    T.sprite(BOAT, x, y - len(BOAT) + 1, INKS)


# ---- the moored boat and the posts

MOORED = ['t...........',
          'tt.........t',
          'ttiiiiiiiitt',
          '.tttttttttt.',
          '.gggggggggg.',
          '..kkkkkkkk..']
MINKS = dict(t=(WHITE, 8.2), i=(WOOD, 1.4), g=('is_burano_raspberry', 4.6), k=(SEA, 0.4))


def moored(T, P, p):
    """The empty boat at the quay. The wake lifts one end a row, then the other, the middle still."""
    x0, y0 = P['moored']
    t = since(P, p, x0 + 6) - 2
    a = 2.0 * ease(t / 1.5) * (1 - ease((t - 2) / 11)) * np.sin(t * 1.05) if 0 <= t <= 13 else 0
    tip = int(round(np.clip(a, -1, 1)))
    for j, row in enumerate(MOORED):
        for i, ch in enumerate(row):
            if ch in MINKS:
                dy = -tip if i < 4 else tip if i > 7 else 0
                if j == len(MOORED) - 1:
                    dy = 0
                T.dot(x0 + i, y0 - len(MOORED) + 1 + j + dy, *MINKS[ch])


def posts(T, P):
    """Mooring posts: two px of old timber, each with its own lean and height, lit on the left, dark where it is wet."""
    for x, foot, up, lean in P['posts']:
        for j in range(up):
            q = x + int(round(lean * j))
            s = 2.0 if j < 3 else 5.8
            T.dot(q, foot - j, WOOD, s + (1.4 if j == up - 1 else 0))
            T.dot(q + 1, foot - j, WOOD, s - 2.6 + (1.8 if j == up - 1 else 0))
        for k in (1, 3):
            T.dot(x, foot + k, WOOD, 2.0)
            T.dot(x + 1, foot + k, WOOD, 2.0)


# ---- the washing, drawn by hand: l lit edge, m the cloth, d a fold
WASH = {'sheet': (WHITE, (9.6, 8.6, 6.0), ['lmmmdmm', 'lmmmdmm', 'lmmmdmm', 'lmmmdmm', 'lmmmdmm', 'lmmmdmm', 'ddddddd']),
        'shirt': (None, (7.4, 6.0, 4.0), ['.lmmmd.', 'llmmmdd', 'l.mmm.d', '..mmd..', '..mmd..', '..mmd..']),
        'cloth': (None, (7.6, 6.2, 4.2), ['lmmd', 'lmmd', 'lmmd', 'lmmd', 'dddd'])}


def washing(T, P, p):
    """The line along the fronts and what hangs on it. One breath of air passes from left to right: each piece's rows slide downwind, more toward the hem, and fall back."""
    a, b, row = P['line']
    for x in range(a, b + 1):
        T.shade(x, row, 2.4)                                                # a thin cord, dark against each wall
    for i, (kind, x0, c) in enumerate(P['wash']):
        ramp, tone, rows = WASH[kind]
        ramp = ramp or (PAINT[c] if c in PAINT else c)
        t = p - P['air'] - 1.6 * i
        push = (1.7 if kind == 'cloth' else 2.9) * ease(t / 3) * (1 - ease((t - 4) / 6))
        n = len(rows)
        cells = []
        for j, r in enumerate(rows):
            lee = int(push * (j / (n - 1)) ** 1.2 + 0.5)
            if push > 2.0 and j == n - 1 and n > 5:
                continue                                                    # blown out, it hangs a row shorter
            for q, ch in enumerate(r):
                if ch in 'lmd':
                    cells.append((x0 + q + lee, row + 1 + j, tone['lmd'.index(ch)]))
        on = {(x, y) for x, y, _ in cells}
        for x, y, _ in cells:
            if (x + 1, y + 1) not in on:
                T.shade(x + 1, y + 1, 1.8)                                  # its shadow on the wall
        for x, y, s in cells:
            T.dot(x, y, ramp, s)


# ---- the shutters that open once
# h hair, f skin, y a pale top
LEAN = {1: ['.hh..', '.hf..', '.hf..', '.yy..'],
        2: ['.hhh.', '.hff.', '.hff.', 'yyyy.', 'yyyyf']}
LINKS = dict(h=(WOOD, 2.6), f=(SKIN, 7.2), y=('is_burano_orange', 6.0))


def shutters(T, P, p):
    """The upper window of one house: closed; the leaves swing out, someone leans on the sill and looks along the canal, and they are drawn to again."""
    x, y, w, h = P['shutters']
    t = p - P['open']
    last = 17
    if t < 0 or t > last:
        closed(T, x, y, w, h)
        return
    if t in (0, last):                                                      # half way: a dark gap between the leaves
        closed(T, x, y, w, h)
        T.box(x + 1, y, w - 2, h, GLASS, 1.2)
        return
    window(T, x, y, w, h, leaf=1)
    T.box(x, y, w, h, GLASS, 1.2)
    rows = LEAN[1 if t in (1, 2, last - 1) else 2]
    T.sprite(rows, x, y + h - len(rows), LINKS)


# ---- the picture
STRIPES = ((WHITE, 8.2), (SEA, 4.4))
BROWN = dict(shut=WOOD)
PLAN = {
    True: dict(
        sky=[(0, 0.6), (8, 2.6), (16, 4.6), (24, 6.4), (38, 8.6)], foot=41, walk=3, water=48, bend=57, far=43,
        farhouses=[(57, 3, 6, 'o'), (60, 4, 8, 's')], cloud=(55, 3),
        houses=[dict(x=-2, w=12, eave=10, roof=3, paint='v', side=1, to=16, parts=[('window', 4, 4, 3, 6), ('low', 5, 14, 2, 3), ('door', 4, 3, 8, SHUT, 4.6)], gleam=[(5, 6, 3)]),
                dict(x=10, w=10, eave=19, roof=3, paint='s', parts=[('window', 3, 4, 3, 5, BROWN), ('door', 5, 3, 8, PAINT['c'], 4.0)], chimney=[(16, 3, 5)], pot=[(11, 2)], gleam=[(3, 8, 3)]),
                dict(x=20, w=16, eave=14, roof=3, paint='c', side=1, to=18, parts=[('window', 3, 5, 2, 6)], chimney=[(24, 2, 4)], gleam=[(9, 5, 3)]),
                dict(x=36, w=10, eave=20, roof=3, paint='r', parts=[('window', 3, 4, 3, 4)  , ('door', 5, 4, 8, None, 0, STRIPES)], gleam=[(5, 7, 3)]),
                dict(x=46, w=8, eave=13, roof=3, paint='g', side=3, parts=[('window', 3, 5, 2, 6, BROWN), ('door', 3, 3, 8, WOOD, 5.4)], gleam=[(3, 9, 3)])],
        line=(20, 45, 31), wash=[('sheet', 21, None), ('shirt', 29, 's'), ('cloth', 37, 'is_burano_linen')], air=8,
        shutters=(28, 19, 4, 6), open=11, boat=(27, 60), moored=(1, 53), posts=[(16, 53, 12, 0.12), (56, 53, 12, -0.09), (61, 56, 11, 0.1)]),
    False: dict(
        sky=[(0, 0.0), (10, 1.5), (20, 3.0), (25, 3.75), (32, 6.0), (44, 8.6)], foot=48, walk=2, water=52, bend=57, far=49,
        farhouses=[(57, 3, 5, 'o'), (60, 4, 7, 's')],
        houses=[dict(x=-2, w=12, eave=21, roof=3, paint='v', side=1, to=29, parts=[('window', 4, 4, 3, 6), ('low', 5, 12, 2, 2), ('door', 4, 3, 7, SHUT, 4.6)], gleam=[(5, 5, 3)]),
                dict(x=10, w=10, eave=32, roof=3, paint='s', parts=[('window', 3, 3, 3, 3, BROWN), ('door', 5, 3, 7, PAINT['c'], 4.0)], chimney=[(16, 3, 4)], pot=[(11, 2)], gleam=[(3, 6, 3)]),
                dict(x=20, w=16, eave=30, roof=3, paint='c', side=1, to=31, parts=[('window', 3, 4, 2, 4)], gleam=[(9, 4, 3)]),
                dict(x=36, w=10, eave=33, roof=3, paint='r', parts=[('window', 2, 3, 2, 2), ('door', 5, 4, 7, None, 0, STRIPES)], gleam=[(5, 6, 3)]),
                dict(x=46, w=8, eave=29, roof=3, paint='g', side=3, parts=[('window', 3, 4, 2, 4, BROWN), ('door', 3, 3, 7, WOOD, 5.4)], gleam=[(3, 7, 3)])],
        line=(20, 45, 39), wash=[('sheet', 21, None), ('shirt', 29, 's'), ('cloth', 37, 'is_burano_linen')], air=8,
        shutters=(28, 33, 4, 4), open=11, boat=(27, 62), moored=(1, 56), posts=[(16, 56, 10, 0.12), (56, 56, 10, -0.1), (61, 58, 9, 0.12)]),
}
_STILL = {}


def still(art):
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        for y in range(N):
            s = float(np.interp(y, [r for r, _ in P['sky']], [v for _, v in P['sky']]))
            for x in range(N):
                T.dot(x, y, SKY, round(s * 4) / 4)
        if 'cloud' in P:
            cloud(T, *P['cloud'])
        far_side(T, P)
        for h in sorted(P['houses'], key=lambda h: -h['eave']):
            house(T, P, h)
            for x, w in h.get('pot', ()):
                pot(T, x, P['foot'], w)
        quay(T, P)
        _STILL[art] = T, reflect(P)
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    base, glass = still(art)
    T = Tones(base)
    shutters(T, P, p)
    washing(T, P, p)
    water(T, P, p, glass)
    moored(T, P, p)
    posts(T, P)
    wake(T, P, p)
    boat(T, P, p)
    return {q: pk.shade(name, round(s * 4) / 4) for q, (name, s) in T.px.items() if 0 <= q[0] < N and 0 <= q[1] < N}


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [frame_at(p, art) for p in range(BEATS)]
        _CACHE[art] = [poses[beat(k)] for k in range(FRAMES)]
    return _CACHE[art]


def paint_version(v):
    pk.press(v, film(v.art), 'canal')


if __name__ == '__main__':
    skies = {'summer': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
